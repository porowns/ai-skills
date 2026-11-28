#!/usr/bin/env python3
"""Manage the library: scaffold, validate, privacy-scan, install into other repos, track drift.

Standard library only (Python 3.9+).

    python3 scripts/skills.py list [--domain coding]
    python3 scripts/skills.py new skill    coding-error-handling
    python3 scripts/skills.py new learning coding/error-handling/fail-fast
    python3 scripts/skills.py new source   author-short-title
    python3 scripts/skills.py new hook     coding-format-on-edit
    python3 scripts/skills.py index                    # regenerate learnings/INDEX.md
    python3 scripts/skills.py validate                 # structure, cross-links and privacy scan
    python3 scripts/skills.py install --target ../app [--domains coding,meta] [--skills a,b] [--hooks a|all]
    python3 scripts/skills.py install --user
    python3 scripts/skills.py status  --target ../app
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
LEARNINGS_DIR = REPO / "learnings"
SOURCES_DIR = REPO / "sources"
HOOKS_DIR = REPO / "hooks"
TEMPLATES_DIR = REPO / "templates"
LOCK_NAME = "skills-lock.json"
HOOKS_INSTALL_DIR = ".agents/hooks"

OVERLAY_FILES = {"PROJECT.md"}  # owned by consuming repos; never shipped, never overwritten
OVERLAY_HOOK = "PROJECT.md"
BUNDLED_LEARNINGS = "references/learnings"  # where install copies a skill's learnings

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LEARNING_ID_RE = re.compile(r"^[a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
MAX_SKILL_LINES = 500
MAX_LEARNING_LINES = 90
ORIGINS = {"source", "experience"}
ENFORCEMENT = {"skill", "hook", "check", "none"}

# ----------------------------------------------------------------------------- privacy scan
# This repo is public. These patterns catch the common ways private context leaks in.
# Silence a deliberate, safe match by putting "privacy:allow" on the same line.
PRIVACY_PATTERNS = [
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!example\.(?:com|org|net)\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("private IP address", re.compile(r"\b(?:10|127)\.\d{1,3}\.\d{1,3}\.\d{1,3}\b|\b192\.168\.\d{1,3}\.\d{1,3}\b|\b172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}\b")),
    ("internal hostname", re.compile(r"\b[\w-]+(?:\.[\w-]+)*\.(?:internal|corp|intranet|lan)\b", re.I)),
    ("personal home path", re.compile(r"(?:/Users/|/home/|C:\\Users\\)(?!user\b|you\b|me\b|name\b|<)[\w.-]+", re.I)),
    ("secret or token", re.compile(r"AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|xox[abpr]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("ticket reference", re.compile(r"\b(?!(?:SHA|ISO|RFC|UTF|PEP|CVE|WCAG|IEEE|ECMA|ES|HTTP|TLS|X)-)[A-Z]{2,10}-\d{2,6}\b")),
]
SCAN_SUFFIXES = {".md", ".json", ".py", ".sh", ".js", ".ts", ".toml", ".yaml", ".yml", ".txt", ""}
SCAN_SKIP = {".git", "__pycache__", ".claude", ".agents"}


def private_terms() -> list[str]:
    """Organization, project, product and people names that must never appear. Kept OUT of git."""
    files = [REPO / ".private-terms"]
    if os.environ.get("SKILLS_PRIVATE_TERMS"):
        files.append(Path(os.environ["SKILLS_PRIVATE_TERMS"]).expanduser())
    files.append(Path.home() / ".config" / "skills-library" / "private-terms")
    terms: list[str] = []
    for f in files:
        if f.is_file():
            terms += [t.strip() for t in f.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
    return terms


def privacy_scan() -> list[str]:
    terms = private_terms()
    term_res = [(t, re.compile(rf"(?<![A-Za-z0-9]){re.escape(t)}(?![A-Za-z0-9])", re.I)) for t in terms]
    findings = []
    for path in sorted(REPO.rglob("*")):
        rel = path.relative_to(REPO)
        if rel.parts[0] in SCAN_SKIP or any(p in SCAN_SKIP for p in rel.parts) or not path.is_file() or path.is_symlink():
            continue
        if path.suffix not in SCAN_SUFFIXES or path.name == ".private-terms":
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(lines, 1):
            if "privacy:allow" in line:
                continue
            for label, rx in PRIVACY_PATTERNS:
                if rx.search(line):
                    findings.append(f"{rel}:{n}: possible {label}: {rx.search(line).group(0)!r}")
            for term, rx in term_res:
                if rx.search(line):
                    findings.append(f"{rel}:{n}: private term {term!r}")
    return findings


# ----------------------------------------------------------------------------- frontmatter


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """YAML subset: `key: value`, inline `[a, b]` lists, trailing `# comments`, one level of nesting."""
    if not text.startswith("---\n"):
        raise ValueError("file must start with '---' frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter is not closed with '---'")
    block, body = text[4:end], text[end + 4 :].lstrip("\n")
    data: dict = {}
    current: dict | None = None
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indented = raw.startswith((" ", "\t"))
        key, sep, value = raw.strip().partition(":")
        if not sep:
            raise ValueError(f"cannot parse frontmatter line: {raw!r}")
        value = _value(value.strip())
        if indented:
            if current is None:
                raise ValueError(f"indented line without a parent key: {raw!r}")
            current[key.strip()] = value
        elif value == "":
            current = data[key.strip()] = {}
        else:
            data[key.strip()], current = value, None
    return data, body


def _value(v: str):
    if v[:1] in "\"'" and v[-1:] == v[:1] and len(v) >= 2:
        return v[1:-1]
    v = re.sub(r"\s+#.*$", "", v)
    if v.startswith("[") and v.endswith("]"):
        return [_value(x.strip()) for x in v[1:-1].split(",") if x.strip()]
    return v


def as_list(v) -> list[str]:
    if isinstance(v, list):
        return [str(x) for x in v if str(x)]
    return [x.strip() for x in str(v or "").split(",") if x.strip()]


def read_md(path: Path) -> tuple[dict, str]:
    return parse_frontmatter(path.read_text(encoding="utf-8"))


# ----------------------------------------------------------------------------- inventory


def load_json(name: str) -> dict:
    return json.loads((REPO / name).read_text(encoding="utf-8"))


def domains() -> dict:
    return load_json("domains.json")["domains"]


def domain_of(name: str) -> str:
    return name.split("-", 1)[0]


def skill_dirs() -> list[Path]:
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))


def learning_files() -> dict[str, Path]:
    if not LEARNINGS_DIR.exists():
        return {}
    return {str(p.relative_to(LEARNINGS_DIR).with_suffix("")).replace(os.sep, "/"): p
            for p in sorted(LEARNINGS_DIR.rglob("*.md")) if p.parent != LEARNINGS_DIR}


def source_files() -> dict[str, Path]:
    return {p.stem: p for p in sorted(SOURCES_DIR.glob("*.md")) if p.name != "README.md"}


def hook_dirs() -> dict[str, Path]:
    if not HOOKS_DIR.exists():
        return {}
    return {p.parent.name: p.parent for p in sorted(HOOKS_DIR.glob("*/*/HOOK.md"))}


def tree_files(path: Path) -> list[Path]:
    return sorted(p for p in path.rglob("*") if p.is_file() and p.name not in OVERLAY_FILES
                  and "__pycache__" not in p.parts
                  and not any(part.startswith(".") for part in p.relative_to(path).parts))


def skill_bundle(path: Path) -> dict[str, Path]:
    """Files a skill ships with: its own folder plus the learnings it cites, under references/learnings/."""
    files = {str(f.relative_to(path)).replace(os.sep, "/"): f for f in tree_files(path)}
    meta, _ = read_md(path / "SKILL.md")
    known = learning_files()
    for lid in as_list((meta.get("metadata") or {}).get("learnings")):
        if lid in known:
            files[f"{BUNDLED_LEARNINGS}/{lid}.md"] = known[lid]
    return files


def hook_bundle(path: Path) -> dict[str, Path]:
    return {str(f.relative_to(path)).replace(os.sep, "/"): f for f in tree_files(path)}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def _git(*args: str) -> str | None:
    try:
        return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


# ----------------------------------------------------------------------------- validate


class Report:
    def __init__(self):
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, where: str, msg: str):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str):
        self.warnings.append(f"{where}: {msg}")


def check_links(r: Report, where: str, base: Path, body: str, skip=()):
    body = re.sub(r"```.*?```", "", body, flags=re.S)  # links inside code are examples, not links
    body = re.sub(r"`[^`\n]*`", "", body)
    for target in LINK_RE.findall(body):
        if re.match(r"^[a-z]+:", target) or target in skip:
            continue
        if not (base / target).exists():
            r.err(where, f"broken relative link: {target}")


def validate_skills(r: Report, ctx: dict):
    for path in skill_dirs():
        where = f"skills/{path.name}"
        if not (path / "SKILL.md").exists():
            r.err(where, "missing SKILL.md")
            continue
        try:
            meta, body = read_md(path / "SKILL.md")
        except ValueError as e:
            r.err(where, str(e))
            continue
        name = meta.get("name", "")
        if not NAME_RE.match(name) or len(name) > 64:
            r.err(where, f"name '{name}' must be 1-64 chars of lowercase letters, digits and single hyphens")
        elif name != path.name:
            r.err(where, f"name '{name}' must match its folder name")
        elif domain_of(name) not in ctx["domains"]:
            r.err(where, f"name must start with a domain prefix ({', '.join(ctx['domains'])}-); add new domains to domains.json")
        desc = meta.get("description", "")
        if not desc:
            r.err(where, "missing 'description'")
        elif len(desc) > 1024:
            r.err(where, f"description is {len(desc)} chars (max 1024)")
        elif "use when" not in desc.lower():
            r.warn(where, "description should say when to use the skill ('Use when ...')")
        md = meta.get("metadata") if isinstance(meta.get("metadata"), dict) else {}
        if not SEMVER_RE.match(str(md.get("version", ""))):
            r.err(where, 'metadata.version must be a semantic version, e.g. "0.1.0"')
        for lid in as_list(md.get("learnings")):
            if lid not in ctx["learnings"]:
                r.err(where, f"metadata.learnings: unknown learning '{lid}'")
            elif path.name not in as_list(ctx["learning_meta"][lid].get("skills")):
                r.warn(where, f"learning '{lid}' doesn't list this skill in its 'skills:' (add the back-link)")
        if OVERLAY_HOOK not in body:
            r.err(where, f"body must tell the agent to read {OVERLAY_HOOK} (copy the overlay note from templates/skill/SKILL.md)")
        if (path / "PROJECT.md").exists():
            r.err(where, "base skills must not ship a PROJECT.md; overlays live in consuming repos")
        if (path / BUNDLED_LEARNINGS).exists():
            r.err(where, f"{BUNDLED_LEARNINGS}/ is generated at install time; cite learnings in metadata.learnings instead")
        if body.count("\n") + 1 > MAX_SKILL_LINES:
            r.warn(where, f"body is over {MAX_SKILL_LINES} lines; move detail into references/")
        check_links(r, where, path, body, skip=(OVERLAY_HOOK,))


def validate_learnings(r: Report, ctx: dict):
    for lid, path in ctx["learnings"].items():
        where = f"learnings/{lid}.md"
        meta = ctx["learning_meta"].get(lid)
        if meta is None:
            continue  # parse error already reported
        if not LEARNING_ID_RE.match(lid):
            r.err(where, "learnings live at learnings/<domain>/<topic>/<slug>.md (lowercase, hyphens)")
            continue
        if meta.get("id") != lid:
            r.err(where, f"id must equal its path: '{lid}'")
        if lid.split("/")[0] not in ctx["domains"]:
            r.err(where, f"unknown domain '{lid.split('/')[0]}' (see domains.json)")
        if not meta.get("title"):
            r.err(where, "missing 'title'")
        origin = meta.get("origin")
        if origin not in ORIGINS:
            r.err(where, f"origin must be one of {sorted(ORIGINS)}")
        srcs = as_list(meta.get("sources"))
        if origin == "source" and not srcs:
            r.err(where, "origin 'source' needs at least one entry in 'sources'")
        for s in srcs:
            if s not in ctx["sources"]:
                r.err(where, f"unknown source '{s}' (expected sources/{s}.md)")
        if meta.get("enforce") not in ENFORCEMENT:
            r.err(where, f"enforce must be one of {sorted(ENFORCEMENT)}")
        for s in as_list(meta.get("skills")):
            if s not in ctx["skills"]:
                r.err(where, f"unknown skill '{s}'")
        for h in as_list(meta.get("hooks")):
            if h not in ctx["hooks"]:
                r.err(where, f"unknown hook '{h}'")
        if meta.get("enforce") == "hook" and not as_list(meta.get("hooks")):
            r.warn(where, "enforce is 'hook' but no hook is listed yet")
        body = ctx["learning_body"][lid]
        if "**Rule:**" not in body:
            r.err(where, "body needs a '> **Rule:**' line (see templates/learning.md)")
        if not body.lstrip().startswith("# "):
            r.warn(where, "start the body with '# <title>' so it reads well on its own")
        check_links(r, where, path.parent, body)
        if body.count("\n") + 1 > MAX_LEARNING_LINES:
            r.warn(where, f"over {MAX_LEARNING_LINES} lines; a learning should be one atomic idea (split it?)")
        if not as_list(meta.get("skills")) and not as_list(meta.get("hooks")):
            r.warn(where, "not used by any skill or hook yet")


def validate_sources(r: Report, ctx: dict):
    for slug, path in ctx["sources"].items():
        where = f"sources/{slug}.md"
        try:
            meta, _ = read_md(path)
        except ValueError as e:
            r.err(where, str(e))
            continue
        if meta.get("slug") != slug:
            r.err(where, "slug must equal the file name")
        for lid in as_list(meta.get("learnings")):
            if lid not in ctx["learnings"]:
                r.err(where, f"unknown learning '{lid}'")


def validate_hooks(r: Report, ctx: dict):
    platforms = load_json("platforms.json")["platforms"]
    for name, path in ctx["hooks"].items():
        where = str(path.relative_to(REPO))
        try:
            meta, body = read_md(path / "HOOK.md")
        except ValueError as e:
            r.err(where, str(e))
            continue
        if meta.get("name") != name:
            r.err(where, "name must equal the folder name")
        if domain_of(name) != path.parent.name or path.parent.name not in ctx["domains"]:
            r.err(where, "hooks live at hooks/<domain>/<domain>-<name>/")
        if not SEMVER_RE.match(str(meta.get("version", ""))):
            r.err(where, 'version must be a semantic version, e.g. "0.1.0"')
        entry = meta.get("entry", "")
        if not entry or not (path / entry).is_file():
            r.err(where, f"entry script '{entry}' not found")
        for lid in as_list(meta.get("learnings")):
            if lid not in ctx["learnings"]:
                r.err(where, f"unknown learning '{lid}'")
        for p in as_list(meta.get("platforms")):
            snippet = path / "platforms" / f"{p}.json"
            if p not in platforms or "hooks" not in platforms[p]:
                r.err(where, f"platform '{p}' has no hooks entry in platforms.json")
            elif not snippet.is_file():
                r.err(where, f"missing platforms/{p}.json")
            else:
                try:
                    json.loads(snippet.read_text(encoding="utf-8"))
                except json.JSONDecodeError as e:
                    r.err(where, f"platforms/{p}.json is not valid JSON: {e}")
        check_links(r, where, path, body)


def build_context(r: Report) -> dict:
    ctx = {"domains": domains(), "skills": {p.name: p for p in skill_dirs()}, "learnings": learning_files(),
           "sources": source_files(), "hooks": hook_dirs(), "learning_meta": {}, "learning_body": {}}
    for lid, path in ctx["learnings"].items():
        try:
            ctx["learning_meta"][lid], ctx["learning_body"][lid] = read_md(path)
        except ValueError as e:
            r.err(f"learnings/{lid}.md", str(e))
    return ctx


def cmd_validate(args) -> None:
    r = Report()
    ctx = build_context(r)
    validate_skills(r, ctx)
    validate_learnings(r, ctx)
    validate_sources(r, ctx)
    validate_hooks(r, ctx)
    if not INDEX_FILE.exists() or INDEX_FILE.read_text(encoding="utf-8") != render_index(ctx):
        r.err("learnings/INDEX.md", "out of date; run `python3 scripts/skills.py index`")
    privacy = [] if args.no_privacy else privacy_scan()
    for w in r.warnings:
        print(f"warning: {w}")
    for e in r.errors:
        print(f"error:   {e}")
    for p in privacy:
        print(f"privacy: {p}")
    terms = len(private_terms())
    print(f"\n{len(ctx['skills'])} skills, {len(ctx['learnings'])} learnings, {len(ctx['sources'])} sources, "
          f"{len(ctx['hooks'])} hooks | {len(r.errors)} error(s), {len(r.warnings)} warning(s), "
          f"{len(privacy)} privacy finding(s) [{terms} private term(s) loaded]")
    if privacy:
        print("Privacy findings block commits: generalize the text (see skills/meta-generalizing-learnings), "
              "or add 'privacy:allow' to a line that is genuinely safe.")
    sys.exit(1 if r.errors or privacy else 0)


# ----------------------------------------------------------------------------- index

INDEX_FILE = LEARNINGS_DIR / "INDEX.md"


def render_index(ctx: dict) -> str:
    lines = ["# Learnings index", "",
             "Generated by `python3 scripts/skills.py index`. Do not edit by hand.", ""]
    by_domain: dict = {}
    for lid, meta in ctx["learning_meta"].items():
        dom, topic, _ = lid.split("/")
        by_domain.setdefault(dom, {}).setdefault(topic, []).append((lid, meta))
    for dom in sorted(by_domain):
        lines += [f"## {dom}", "", ctx["domains"].get(dom, ""), ""]
        for topic in sorted(by_domain[dom]):
            lines += [f"### {topic}", ""]
            for lid, meta in sorted(by_domain[dom][topic], key=lambda x: x[0]):
                skills = ", ".join(f"`{s}`" for s in as_list(meta.get("skills"))) or "-"
                lines.append(f"- [{meta.get('title', lid)}]({lid}.md) - {skills}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def cmd_index(_args) -> None:
    r = Report()
    ctx = build_context(r)
    INDEX_FILE.write_text(render_index(ctx), encoding="utf-8")
    print(f"wrote {INDEX_FILE.relative_to(REPO)} ({len(ctx['learnings'])} learnings)")


# ----------------------------------------------------------------------------- list / new


def cmd_list(args) -> None:
    want = set(as_list(args.domain)) if args.domain else None
    r = Report()
    ctx = build_context(r)
    print("SKILLS")
    for name, d in ctx["skills"].items():
        if want and domain_of(name) not in want:
            continue
        try:
            meta, _ = read_md(d / "SKILL.md")
            md = meta.get("metadata") or {}
            n = len(as_list(md.get("learnings")))
            print(f"  {name:<34} {md.get('version', '?'):<7} {n:>2} learnings")
        except (ValueError, FileNotFoundError) as e:
            print(f"  {name:<34} (invalid: {e})")
    print("LEARNINGS")
    for lid, meta in ctx["learning_meta"].items():
        if want and lid.split("/")[0] not in want:
            continue
        print(f"  {lid:<48} {meta.get('enforce', '?'):<6} {meta.get('title', '')}")
    print("HOOKS")
    for name in ctx["hooks"]:
        if not want or domain_of(name) in want:
            print(f"  {name}")


def render(text: str, **values: str) -> str:
    for k, v in values.items():
        text = text.replace("{{" + k + "}}", v)
    return text


def cmd_new(args) -> None:
    kind, name, today, doms = args.kind, args.name, date.today().isoformat(), domains()
    if kind == "learning":
        if not LEARNING_ID_RE.match(name):
            fail("learning ids look like <domain>/<topic>/<slug>, e.g. coding/error-handling/fail-fast")
        dom, topic, slug = name.split("/")
        if dom not in doms:
            fail(f"unknown domain '{dom}'; add it to domains.json first")
        dest = LEARNINGS_DIR / f"{name}.md"
        src = TEMPLATES_DIR / "learning.md"
        values = dict(id=name, domain=dom, topic=topic, title=slug.replace("-", " ").capitalize(), date=today)
    elif kind == "source":
        if not NAME_RE.match(name):
            fail("source slugs look like author-short-title")
        dest, src = SOURCES_DIR / f"{name}.md", TEMPLATES_DIR / "source.md"
        values = dict(slug=name, date=today)
    else:
        if not NAME_RE.match(name) or len(name) > 64:
            fail(f"{kind} names are lowercase letters, digits and single hyphens (max 64)")
        dom = domain_of(name)
        if dom not in doms or "-" not in name:
            fail(f"{kind} names start with a domain prefix: {', '.join(d + '-' for d in doms)}")
        dest = SKILLS_DIR / name if kind == "skill" else HOOKS_DIR / dom / name
        src = TEMPLATES_DIR / kind
        values = dict(name=name, domain=dom, title=name.split("-", 1)[1].replace("-", " ").title(), date=today)
    if dest.exists():
        fail(f"{dest.relative_to(REPO)} already exists")
    if src.is_dir():
        shutil.copytree(src, dest, ignore=shutil.ignore_patterns("PROJECT.md", "__pycache__"))
        targets = [p for p in dest.rglob("*") if p.is_file()]
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        targets = [dest]
    for t in targets:
        t.write_text(render(t.read_text(encoding="utf-8"), **values), encoding="utf-8")
    print(f"created {dest.relative_to(REPO)}  - fill it in, then run: python3 scripts/skills.py validate")


# ----------------------------------------------------------------------------- install / status


def resolve_dirs(root: Path, platforms: list[str], scope: str) -> list[Path]:
    config = load_json("platforms.json")
    rels = []
    for p in platforms:
        if p not in config["platforms"]:
            fail(f"unknown platform '{p}'. Known: {', '.join(config['platforms'])}")
        rel = config["platforms"][p][scope]
        if rel not in rels:
            rels.append(rel)
    order = config["install_order"]
    rels.sort(key=lambda r: order.index(r) if r in order else len(order))
    return [root / r for r in rels]


def find_lock(root: Path) -> Path | None:
    for rel in load_json("platforms.json")["install_order"]:
        if (root / rel / LOCK_NAME).is_file():
            return root / rel
    return None


def read_lock(canonical: Path) -> dict:
    lock_file = canonical / LOCK_NAME
    lock = json.loads(lock_file.read_text(encoding="utf-8")) if lock_file.exists() else {}
    lock.setdefault("skills", {})
    lock.setdefault("hooks", {})
    return lock


def local_modifications(dest: Path, entry: dict) -> list[str]:
    out = []
    for rel, digest in entry.get("files", {}).items():
        f = dest / rel
        if not f.exists():
            out.append(f"{rel} (deleted)")
        elif sha256(f) != digest:
            out.append(rel)
    return out


def copy_bundle(kind: str, name: str, bundle: dict[str, Path], dest: Path, entry: dict | None, force: bool,
                version: str, commit: str | None) -> dict | None:
    if dest.exists() and not force:
        if not entry:
            print(f"skip   {kind} {name}: {dest} exists and was not installed by this tool (use --force)")
            return None
        mods = local_modifications(dest, entry)
        if mods:
            print(f"skip   {kind} {name}: base files edited locally ({', '.join(mods)}). "
                  "Move the edits into PROJECT.md, or use --force.")
            return None
    if dest.exists() and entry:
        for rel in entry.get("files", {}):
            (dest / rel).unlink(missing_ok=True)
    for rel, src in bundle.items():
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, out)
    return {"version": version, "commit": commit, "files": {rel: sha256(src) for rel, src in bundle.items()}}


def cmd_install(args) -> None:
    scope = "user" if args.user else "project"
    root = Path.home() if args.user else Path(args.target).expanduser().resolve()
    if not args.user and not root.is_dir():
        fail(f"target {root} is not a directory")
    if root == REPO:
        fail("this repo already exposes its skills via .claude/skills and .agents/skills; pass another --target")

    r = Report()
    ctx = build_context(r)
    validate_skills(r, ctx)
    validate_learnings(r, ctx)
    validate_hooks(r, ctx)
    if r.errors:
        fail("the library has validation errors; run `python3 scripts/skills.py validate` and fix them first")

    config = load_json("platforms.json")
    platforms = as_list(args.platforms) or config["default_platforms"]
    dirs = resolve_dirs(root, platforms, scope)
    canonical, mirrors = dirs[0], dirs[1:]
    want_domains = set(as_list(args.domains)) or None
    unknown = (want_domains or set()) - set(domains())
    if unknown:
        fail(f"unknown domain(s): {', '.join(sorted(unknown))}")

    available = {d.name: d for d in skill_dirs()}
    if args.skills in (None, "all"):
        wanted = [n for n in available if not want_domains or domain_of(n) in want_domains]
    else:
        wanted = as_list(args.skills)
    missing = [s for s in wanted if s not in available]
    if missing:
        fail(f"unknown skill(s): {', '.join(missing)}")

    hooks = hook_dirs()
    if args.hooks == "all":
        wanted_hooks = [n for n in hooks if not want_domains or domain_of(n) in want_domains]
    else:
        wanted_hooks = as_list(args.hooks)
    missing = [h for h in wanted_hooks if h not in hooks]
    if missing:
        fail(f"unknown hook(s): {', '.join(missing)}")
    if not wanted and not wanted_hooks:
        fail("nothing matches those domains/skills/hooks yet")

    lock = read_lock(canonical)
    commit = _git("rev-parse", "--short", "HEAD")
    lock["source"] = {"repo": _git("remote", "get-url", "origin"), "commit": commit}
    canonical.mkdir(parents=True, exist_ok=True)

    for name in wanted:
        src, dest = available[name], canonical / name
        meta, _ = read_md(src / "SKILL.md")
        version = meta["metadata"]["version"]
        entry = copy_bundle("skill", name, skill_bundle(src), dest, lock["skills"].get(name), args.force, version, commit)
        if entry is None:
            continue
        lock["skills"][name] = entry
        overlay = " (kept PROJECT.md)" if (dest / "PROJECT.md").exists() else ""
        print(f"skill  {name} {version} -> {_display(dest, root)}{overlay}")
        for mirror in mirrors:
            _mirror(dest, mirror / name, copy=args.copy, force=args.force, root=root)

    for name in wanted_hooks:
        src, dest = hooks[name], root / HOOKS_INSTALL_DIR / name
        meta, _ = read_md(src / "HOOK.md")
        entry = copy_bundle("hook", name, hook_bundle(src), dest, lock["hooks"].get(name), args.force, meta["version"], commit)
        if entry is None:
            continue
        lock["hooks"][name] = entry
        print(f"hook   {name} {meta['version']} -> {_display(dest, root)}")
        for p in as_list(meta.get("platforms")):
            if p in platforms or (p == "cursor" and "cursor-native" in platforms):
                cfg = config["platforms"][p]["hooks"][scope]
                print(f"         merge {_display(dest / 'platforms' / (p + '.json'), root)} into {cfg}")

    (canonical / LOCK_NAME).write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nlockfile: {_display(canonical / LOCK_NAME, root)}")
    if wanted_hooks:
        print("Hooks run code on your machine: read each hook's HOOK.md before merging its config.")
    if not args.user:
        print("Commit the installed folders in the target repo. Add project-specific learnings in <skill>/PROJECT.md.")


def _mirror(src: Path, link: Path, *, copy: bool, force: bool, root: Path) -> None:
    link.parent.mkdir(parents=True, exist_ok=True)
    if link.is_symlink() or link.exists():
        if link.is_symlink() and link.resolve() == src.resolve():
            return
        if not force and not copy:
            print(f"skip   mirror {_display(link, root)} exists (use --force)")
            return
        if link.is_symlink() or link.is_file():
            link.unlink()
        else:
            shutil.rmtree(link)
    if not copy:
        try:
            link.symlink_to(os.path.relpath(src, link.parent), target_is_directory=True)
            print(f"         link -> {_display(link, root)}")
            return
        except OSError:  # e.g. Windows without developer mode
            pass
    shutil.copytree(src, link)
    print(f"         copy -> {_display(link, root)}")


def cmd_status(args) -> None:
    root = Path.home() if args.user else Path(args.target).expanduser().resolve()
    canonical = find_lock(root)
    if canonical is None:
        fail(f"no {LOCK_NAME} under {root}; nothing installed by this tool")
    lock = read_lock(canonical)
    skills = {d.name: d for d in skill_dirs()}
    hooks = hook_dirs()
    print(f"{'item':<40} {'installed':<10} {'base':<10} state")
    rows = [("skill", n, e, canonical / n, skills.get(n)) for n, e in sorted(lock["skills"].items())]
    rows += [("hook", n, e, root / HOOKS_INSTALL_DIR / n, hooks.get(n)) for n, e in sorted(lock["hooks"].items())]
    for kind, name, entry, dest, src in rows:
        states = []
        if src is None:
            base_version = "-"
            states.append("removed from base")
        elif kind == "skill":
            base_version = read_md(src / "SKILL.md")[0]["metadata"]["version"]
            current = {rel: sha256(p) for rel, p in skill_bundle(src).items()}
        else:
            base_version = read_md(src / "HOOK.md")[0]["version"]
            current = {rel: sha256(p) for rel, p in hook_bundle(src).items()}
        if not dest.exists():
            states.append("missing in target")
        else:
            if local_modifications(dest, entry):
                states.append("base files edited locally")
            if (dest / "PROJECT.md").exists():
                states.append("has PROJECT.md")
        if src is not None and current != entry["files"]:
            states.append("update available")
        print(f"{kind + ' ' + name:<40} {entry['version']:<10} {base_version:<10} {', '.join(states) or 'up to date'}")


def _display(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


# ----------------------------------------------------------------------------- main


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("list", help="list skills, learnings and hooks")
    p.add_argument("--domain", help="comma-separated domains to show")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("validate", help="check structure, cross-links and privacy")
    p.add_argument("--no-privacy", action="store_true", help="skip the privacy scan (never in CI)")
    p.set_defaults(func=cmd_validate)

    sub.add_parser("index", help="regenerate learnings/INDEX.md").set_defaults(func=cmd_index)

    p = sub.add_parser("new", help="scaffold a skill, learning, source or hook from templates/")
    p.add_argument("kind", choices=["skill", "learning", "source", "hook"])
    p.add_argument("name")
    p.set_defaults(func=cmd_new)

    for cmd, func, help_ in (("install", cmd_install, "copy skills (and optionally hooks) into another repo or ~"),
                             ("status", cmd_status, "compare an installed repo against this library")):
        p = sub.add_parser(cmd, help=help_)
        where = p.add_mutually_exclusive_group(required=True)
        where.add_argument("--target", help="path to the repo to install into")
        where.add_argument("--user", action="store_true", help="use your home directory (all projects)")
        if cmd == "install":
            p.add_argument("--domains", help="only install skills/hooks from these domains, e.g. coding,meta")
            p.add_argument("--skills", help="comma-separated skill names (default: all in the chosen domains)")
            p.add_argument("--hooks", help="comma-separated hook names, or 'all' (default: none; hooks are opt-in)")
            p.add_argument("--platforms", help="claude,codex,gemini,cursor,cursor-native (default: platforms.json)")
            p.add_argument("--copy", action="store_true", help="copy instead of symlinking extra platform folders")
            p.add_argument("--force", action="store_true", help="overwrite local edits to base files (PROJECT.md is kept)")
        p.set_defaults(func=func)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
