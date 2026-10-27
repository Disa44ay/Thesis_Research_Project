#!/usr/bin/env python3
"""PreToolUse guard: block Edit/Write/MultiEdit on any LinkedIn-related path."""
import json
import re
import sys

PATTERN = re.compile(r"linkedin", re.IGNORECASE)


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    tool_name = data.get("tool_name", "")
    if tool_name not in ("Edit", "Write", "MultiEdit"):
        sys.exit(0)

    tool_input = data.get("tool_input", {}) or {}
    file_path = tool_input.get("file_path", "")

    if file_path and PATTERN.search(file_path):
        print(
            "[BLOCKED] LinkedIn-related files are excluded from all "
            "modification during automated operations.",
            file=sys.stderr,
        )
        sys.exit(2)

    sys.exit(0)


if __name__ == "__main__":
    main()
