#!/usr/bin/env python3
"""{{name}}: portable agent hook.

Each platform sends a JSON event on stdin with slightly different field names. `normalize()`
maps them to one shape, so the check itself is written once. Exit codes follow the shared
convention: 0 = allow / ok, 2 = block (the stderr message is shown to the agent).
"""
from __future__ import annotations

import argparse
import json
import sys


def normalize(event: dict) -> dict:
    tool_input = event.get("tool_input") or event.get("toolInput") or {}
    return {
        "tool": event.get("tool_name") or event.get("toolName") or event.get("hook_event_name") or "",
        "file_path": tool_input.get("file_path") or tool_input.get("path") or event.get("file_path") or "",
        "command": tool_input.get("command") or event.get("command") or "",
        "cwd": event.get("cwd") or "",
    }


def check(e: dict) -> tuple[bool, str]:
    """Return (ok, message). Replace this with the rule from the learning this hook enforces."""
    return True, ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--platform", default="claude", choices=["claude", "codex", "gemini", "cursor"])
    args = parser.parse_args()
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        event = {}
    ok, message = check(normalize(event))
    if ok:
        return 0
    print(message, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
