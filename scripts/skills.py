#!/usr/bin/env python3
"""Manage the base skill library: scaffold, validate, install into other repos, and track drift.

Standard library only, so it runs anywhere Python 3.9+ is installed.

    python3 scripts/skills.py list
    python3 scripts/skills.py new <skill-name>
    python3 scripts/skills.py validate
    python3 scripts/skills.py install --target ../my-app [--skills a,b] [--platforms claude,codex] [--copy] [--force]
    python3 scripts/skills.py install --user            # install into your home directory for every project
    python3 scripts/skills.py status  --target ../my-app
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
TEMPLATES_DIR = REPO / "templates"
PLATFORMS_FILE = REPO / "platforms.json"
LOCK_NAME = "skills-lock.json"

# Files that belong to the consuming repo, never to the base. Install never writes or overwrites them.
OVERLAY_FILES = {"PROJECT.md"}
OVERLAY_HOOK = "PROJECT.md"  # every base SKILL.md must tell the agent to read its overlay

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
MAX_BODY_LINES = 500


# --------------------------------------------------------------------------- frontmatter


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse the YAML subset this repo allows: `key: value` and one level of nested maps."""
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with '---' frontmatter")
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
        value = _unquote(value.strip())
        if indented:
            if current is None:
                raise ValueError(f"indented line without a parent key: {raw!r}")
            current[key] = value
        elif value == "":
            current = data[key] = {}
        else:
            data[key], current = value, None
    return data, body


def _unquote(v: str) -> str:
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


# --------------------------------------------------------------------------- helpers


def skill_dirs() -> list[Path]:
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))


def load_skill(path: Path) -> tuple[dict, str]:
    return parse_frontmatter((path / "SKILL.md").read_text(encoding="utf-8"))


def skill_files(path: Path) -> list[Path]:
    return sorted(
        p
        for p in path.rglob("*")
        if p.is_file() and p.name not in OVERLAY_FILES and not any(part.startswith(".") for part in p.relative_to(path).parts)
    )


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_commit() -> str | None:
    try:
        return subprocess.run(
            ["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def load_platforms() -> dict:
    return json.loads(PLATFORMS_FILE.read_text(encoding="utf-8"))


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


# --------------------------------------------------------------------------- validate


def validate_skill(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    skill_md = path / "SKILL.md"
    if not skill_md.exists():
        return [f"{path.name}: missing SKILL.md"], warnings
    try:
        meta, body = load_skill(path)
    except ValueError as e:
        return [f"{path.name}: {e}"], warnings

    name = meta.get("name", "")
    if not name:
        errors.append("missing 'name'")
    elif not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"name '{name}' must be 1-64 chars of lowercase letters, digits and single hyphens")
    elif name != path.name:
        errors.append(f"name '{name}' must match its folder name '{path.name}'")

    desc = meta.get("description", "")
    if not desc:
        errors.append("missing 'description'")
    elif len(desc) > 1024:
        errors.append(f"description is {len(desc)} chars (max 1024)")
    elif "use when" not in desc.lower():
        warnings.append("description should say when to use the skill ('Use when ...') so agents can trigger it")

    md = meta.get("metadata")
    if not isinstance(md, dict) or not SEMVER_RE.match(md.get("version", "")):
        errors.append("metadata.version must be a semantic version, e.g. \"0.1.0\"")

    if OVERLAY_HOOK not in body:
        errors.append(f"body must tell the agent to read {OVERLAY_HOOK} (copy the overlay note from templates/skill/SKILL.md)")
    if (path / "PROJECT.md").exists():
        errors.append("base skills must not ship a PROJECT.md; overlays live in consuming repos")

    lines = body.count("\n") + 1
    if lines > MAX_BODY_LINES:
        warnings.append(f"body is {lines} lines; move detail into references/ (aim for < {MAX_BODY_LINES})")

    for target in LINK_RE.findall(body):
        if re.match(r"^[a-z]+:", target) or target == OVERLAY_HOOK:
            continue
        if not (path / target).exists():
            errors.append(f"broken relative link: {target}")

    prefix = f"{path.name}: "
    return [prefix + e for e in errors], [prefix + w for w in warnings]


def cmd_validate(_args) -> None:
    all_errors, all_warnings = [], []
    dirs = skill_dirs()
    for d in dirs:
        e, w = validate_skill(d)
        all_errors += e
        all_warnings += w
    for w in all_warnings:
        print(f"warning: {w}")
    for e in all_errors:
        print(f"error:   {e}")
    print(f"\n{len(dirs)} skill(s) checked, {len(all_errors)} error(s), {len(all_warnings)} warning(s)")
    sys.exit(1 if all_errors else 0)


# --------------------------------------------------------------------------- list / new


def cmd_list(_args) -> None:
    for d in skill_dirs():
        try:
            meta, _ = load_skill(d)
        except (ValueError, FileNotFoundError) as e:
            print(f"{d.name:<28} (invalid: {e})")
            continue
        version = (meta.get("metadata") or {}).get("version", "?")
        desc = meta.get("description", "")
        print(f"{d.name:<28} {version:<8} {desc[:90]}{'...' if len(desc) > 90 else ''}")


def cmd_new(args) -> None:
    name = args.name
    if not NAME_RE.match(name) or len(name) > 64:
        fail("skill names are lowercase letters, digits and single hyphens (max 64), e.g. 'error-handling'")
    dest = SKILLS_DIR / name
    if dest.exists():
        fail(f"{dest.relative_to(REPO)} already exists")
    shutil.copytree(TEMPLATES_DIR / "skill", dest, ignore=shutil.ignore_patterns("PROJECT.md"))
    skill_md = dest / "SKILL.md"
    title = name.replace("-", " ").title()
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8").replace("{{name}}", name).replace("{{title}}", title).replace("{{date}}", date.today().isoformat()),
        encoding="utf-8",
    )
    print(f"created {dest.relative_to(REPO)}/ - fill in SKILL.md, then run: python3 scripts/skills.py validate")


# --------------------------------------------------------------------------- install / status


def resolve_dirs(root: Path, platforms: list[str], scope: str) -> list[Path]:
    config = load_platforms()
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


def read_lock(canonical: Path) -> dict:
    lock = canonical / LOCK_NAME
    return json.loads(lock.read_text(encoding="utf-8")) if lock.exists() else {"skills": {}}


def local_modifications(dest: Path, entry: dict) -> list[str]:
    changed = []
    for rel, digest in entry.get("files", {}).items():
        f = dest / rel
        if not f.exists():
            changed.append(f"{rel} (deleted)")
        elif sha256(f) != digest:
            changed.append(rel)
    return changed


def cmd_install(args) -> None:
    scope = "user" if args.user else "project"
    root = Path.home() if args.user else Path(args.target).expanduser().resolve()
    if not args.user and not root.is_dir():
        fail(f"target {root} is not a directory")
    if root == REPO:
        fail("this repo already exposes its skills via .claude/skills and .agents/skills; pass another --target")

    config = load_platforms()
    platforms = args.platforms.split(",") if args.platforms else config["default_platforms"]
    dirs = resolve_dirs(root, platforms, scope)
    canonical, mirrors = dirs[0], dirs[1:]

    available = {d.name: d for d in skill_dirs()}
    wanted = list(available) if args.skills in (None, "all") else args.skills.split(",")
    missing = [s for s in wanted if s not in available]
    if missing:
        fail(f"unknown skill(s): {', '.join(missing)}")

    lock = read_lock(canonical)
    lock["source"] = {"repo": _remote_url(), "commit": git_commit()}
    canonical.mkdir(parents=True, exist_ok=True)

    for name in wanted:
        src, dest = available[name], canonical / name
        entry = lock["skills"].get(name)
        if dest.exists() and entry and not args.force:
            mods = local_modifications(dest, entry)
            if mods:
                print(f"skip   {name}: base files were edited locally ({', '.join(mods)}).")
                print("         Move those edits into PROJECT.md, or rerun with --force to overwrite them.")
                continue
        if dest.exists() and not entry and not args.force:
            print(f"skip   {name}: {dest} exists and was not installed by this tool (use --force)")
            continue

        files = skill_files(src)
        if dest.exists():
            for old in skill_files(dest):  # remove stale base files, keep overlays
                old.unlink()
        for f in files:
            out = dest / f.relative_to(src)
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, out)
        meta, _ = load_skill(src)
        lock["skills"][name] = {
            "version": meta["metadata"]["version"],
            "commit": lock["source"]["commit"],
            "files": {str(f.relative_to(src)).replace(os.sep, "/"): sha256(f) for f in files},
        }
        overlay = " (keeps PROJECT.md)" if (dest / "PROJECT.md").exists() else ""
        print(f"install {name} {meta['metadata']['version']} -> {_display(dest, root)}{overlay}")

        for mirror in mirrors:
            _mirror(dest, mirror / name, copy=args.copy, force=args.force, root=root)

    (canonical / LOCK_NAME).write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nlockfile: {_display(canonical / LOCK_NAME, root)}")
    if not args.user:
        print("Commit these folders in the target repo. Add project-specific learnings in <skill>/PROJECT.md.")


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
    if copy:
        shutil.copytree(src, link)
        print(f"  copy -> {_display(link, root)}")
        return
    try:
        link.symlink_to(os.path.relpath(src, link.parent), target_is_directory=True)
        print(f"  link -> {_display(link, root)}")
    except OSError:  # e.g. Windows without developer mode
        shutil.copytree(src, link)
        print(f"  copy -> {_display(link, root)} (symlinks unavailable)")


def cmd_status(args) -> None:
    root = Path.home() if args.user else Path(args.target).expanduser().resolve()
    # The canonical folder depends on which platforms were installed, so find the lockfile wherever it is.
    candidates = [root / rel for rel in load_platforms()["install_order"]]
    canonical = next((c for c in candidates if (c / LOCK_NAME).is_file()), None)
    if canonical is None:
        fail(f"no {LOCK_NAME} under {root}; nothing installed by this tool")
    lock = read_lock(canonical)
    available = {d.name: d for d in skill_dirs()}
    print(f"{'skill':<28} {'installed':<10} {'base':<10} state")
    for name, entry in sorted(lock["skills"].items()):
        dest = canonical / name
        src = available.get(name)
        base_version = load_skill(src)[0]["metadata"]["version"] if src else "-"
        states = []
        if not dest.exists():
            states.append("missing in target")
        else:
            if local_modifications(dest, entry):
                states.append("base files edited locally")
            if (dest / "PROJECT.md").exists():
                states.append("has PROJECT.md")
        if src is None:
            states.append("removed from base")
        else:
            current = {str(f.relative_to(src)).replace(os.sep, "/"): sha256(f) for f in skill_files(src)}
            if current != entry["files"]:
                states.append("update available")
        print(f"{name:<28} {entry['version']:<10} {base_version:<10} {', '.join(states) or 'up to date'}")


def _remote_url() -> str | None:
    try:
        return subprocess.run(
            ["git", "-C", str(REPO), "remote", "get-url", "origin"], capture_output=True, text=True, check=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _display(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


# --------------------------------------------------------------------------- main


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="list base skills").set_defaults(func=cmd_list)
    sub.add_parser("validate", help="lint every skill against the spec and repo conventions").set_defaults(func=cmd_validate)

    p_new = sub.add_parser("new", help="scaffold a new skill from templates/skill")
    p_new.add_argument("name")
    p_new.set_defaults(func=cmd_new)

    for cmd, func, help_ in (("install", cmd_install, "copy skills into another repo (or ~) for every platform"),
                             ("status", cmd_status, "compare an installed repo against this base")):
        p = sub.add_parser(cmd, help=help_)
        where = p.add_mutually_exclusive_group(required=True)
        where.add_argument("--target", help="path to the repo to install into")
        where.add_argument("--user", action="store_true", help="use your home directory (applies to all projects)")
        if cmd == "install":
            p.add_argument("--skills", help="comma-separated skill names (default: all)")
            p.add_argument("--platforms", help="comma-separated: claude,codex,gemini,cursor,cursor-native (default: see platforms.json)")
            p.add_argument("--copy", action="store_true", help="copy instead of symlinking the extra platform folders")
            p.add_argument("--force", action="store_true", help="overwrite local edits to base files (PROJECT.md is always kept)")
        p.set_defaults(func=func)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
