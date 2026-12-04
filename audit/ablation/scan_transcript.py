"""Audit a JSONL agent transcript for file-open leaks."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PATH_RE = re.compile(
    r"(?:[A-Za-z]:[\\/][^\"'\s]+|"
    r"(?:skill|runs|\.git|audit|references|assets|review|docs)[\\/][^\"'\s]+|"
    r"(?:README|SKILL|AGENTS|CHANGELOG)\.md)"
)


def values(value: object):
    if isinstance(value, dict):
        for item in value.values():
            yield from values(item)
    elif isinstance(value, list):
        for item in value:
            yield from values(item)
    elif isinstance(value, str):
        yield value


def tool_values(value: object):
    """Yield strings from tool-call payloads, excluding ordinary prose."""

    if isinstance(value, dict):
        if value.get("type") in {"tool_use", "tool_call", "function_call"}:
            yield from values(value.get("input", value.get("arguments", {})))
        for item in value.values():
            yield from tool_values(item)
    elif isinstance(value, list):
        for item in value:
            yield from tool_values(item)


def scan(path: Path, run_root: Path) -> dict[str, object]:
    opened: set[str] = set()
    outside_run: set[str] = set()
    run_root = run_root.resolve()
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        for value in tool_values(payload):
            for match in PATH_RE.findall(value):
                match = match.rstrip(".,);")
                opened.add(match)
                candidate = Path(match)
                if not candidate.is_absolute():
                    candidate = run_root / candidate
                try:
                    candidate.resolve().relative_to(run_root)
                except ValueError:
                    outside_run.add(match)

    leaks = []
    lowered = " ".join(opened).lower()
    for marker in (".git", "condition-a", "condition-b", "condition-c", "runs/"):
        if marker in lowered:
            leaks.append(marker)
    if outside_run:
        leaks.append("outside-run")
    return {
        "transcript": str(path),
        "opened_paths": sorted(opened),
        "outside_run": sorted(outside_run),
        "leaks": sorted(set(leaks)),
    }


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: scan_transcript.py TRANSCRIPT RUN_DIRECTORY")
    result = scan(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(1 if result["leaks"] else 0)
