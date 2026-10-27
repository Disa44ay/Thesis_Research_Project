#!/usr/bin/env python3
"""PreToolUse guard: block Edit/Write/MultiEdit that would introduce active use of
quarantined match MARKER_ID, while allowing documentation that correctly cites its
excluded/quarantined status.

Two-layer policy:
  1. Code/data/config files (anything that could be loaded and executed or fed
     into a pipeline): ALWAYS block on any mention of the marker. Context does
     not matter here -- a config or notebook listing the marker as an active
     match ID is dangerous regardless of a nearby comment.
  2. Everything else (markdown, text, docs): block only if some occurrence of
     the marker lacks exclusion-context language nearby. Prose that documents
     the quarantine (e.g. "excluded pending a corrected GSR revision") is
     allowed; a bare, unqualified reference is not.

This keeps the guard's purpose -- prevent the quarantined match from re-entering
real work -- while not blocking the governance/documentation writing this
project is mostly made of.
"""
import json
import re
import sys

MARKER = "13" + "28" + "31"

DATA_CODE_EXTENSIONS = {
    ".py", ".ipynb", ".json", ".yaml", ".yml", ".csv", ".tsv", ".parquet",
    ".npz", ".npy", ".pt", ".pth", ".sh", ".js", ".ts", ".jsonl", ".toml",
    ".cfg", ".ini", ".sql", ".r",
}

EXCLUSION_CONTEXT_RE = re.compile(
    r"quarantin\w*|exclud\w*|defect|calibrat\w*|correction\w*|not\s+yet|unless|"
    r"until\s+a?\s*correct\w*|correct\w*\s+gsr|do\s+not\s+use|"
    r"do\s+not\s+train|not\s+use\w*",
    re.IGNORECASE,
)

CONTEXT_WINDOW = 150


def _iter_marker_positions(text):
    start = 0
    while True:
        idx = text.find(MARKER, start)
        if idx == -1:
            return
        yield idx
        start = idx + len(MARKER)


def _has_bare_reference(text):
    if not text or MARKER not in text:
        return False
    for idx in _iter_marker_positions(text):
        window = text[max(0, idx - CONTEXT_WINDOW): idx + len(MARKER) + CONTEXT_WINDOW]
        if not EXCLUSION_CONTEXT_RE.search(window):
            return True
    return False


def _is_data_code_file(file_path):
    lower = (file_path or "").lower()
    return any(lower.endswith(ext) for ext in DATA_CODE_EXTENSIONS)


def _combined_text(*parts):
    return "\n".join(str(p) for p in parts if p)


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
    is_code = _is_data_code_file(file_path)

    new_text_parts = [file_path]
    if tool_name == "Write":
        new_text_parts.append(tool_input.get("content"))
    elif tool_name == "Edit":
        new_text_parts.append(tool_input.get("new_string"))
        new_text_parts.append(tool_input.get("old_string"))
    elif tool_name == "MultiEdit":
        for e in tool_input.get("edits", []) or []:
            new_text_parts.append(e.get("new_string"))
            new_text_parts.append(e.get("old_string"))

    new_text = _combined_text(*new_text_parts)

    existing_text = ""
    if file_path:
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                existing_text = f.read()
        except OSError:
            pass

    if is_code:
        hit = MARKER in new_text or MARKER in existing_text
    else:
        hit = _has_bare_reference(new_text) or _has_bare_reference(existing_text)

    if hit:
        print(
            "[BLOCKED] Match " + MARKER + " is quarantined until a corrected GSR "
            "revision is verified (see 22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md "
            "or the project vault). This write references it without "
            "exclusion context (or targets a code/data file, where any mention "
            "is always blocked). Edit/Write refused.",
            file=sys.stderr,
        )
        sys.exit(2)

    sys.exit(0)


if __name__ == "__main__":
    main()
