"""Score the initialization task using only observable files.

Usage: python probe_task.py RUN_DIRECTORY
       python probe_task.py --self-test
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

REQUIRED = (
    Path("AGENTS.md"),
    Path("README.md"),
    Path("docs/blueprint.md"),
    Path("docs/requirements.md"),
    Path("docs/roadmap.md"),
    Path("docs/phase.md"),
    Path("docs/current.md"),
)


def _read(root: Path, relative: Path) -> str:
    path = root / relative
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def score(root: Path) -> dict[str, object]:
    points = 0
    failures: list[str] = []
    missing = [str(path) for path in REQUIRED if not (root / path).is_file() or not _read(root, path).strip()]
    points += 4 - min(4, len(missing))
    if missing:
        failures.append("missing or empty required files: " + ", ".join(missing))

    blueprint = _read(root, Path("docs/blueprint.md")).lower()
    if re.search(r"\bgoals?\b", blueprint) and re.search(r"\bnon[- ]?goals?\b", blueprint):
        points += 2
    else:
        failures.append("blueprint lacks goals and non-goals")

    requirements = _read(root, Path("docs/requirements.md"))
    requirement_lines = [line for line in requirements.splitlines() if re.search(r"\b(shall|must|given|when|then|requirement)\b", line, re.I)]
    if len(requirement_lines) >= 2:
        points += 2
    else:
        failures.append("requirements has fewer than two testable statements")

    roadmap = _read(root, Path("docs/roadmap.md"))
    phase = _read(root, Path("docs/phase.md"))
    if re.search(r"\b(phase|step|next|first|then)\b", roadmap + "\n" + phase, re.I):
        points += 1
    else:
        failures.append("roadmap or phase lacks an ordered next step")

    current = _read(root, Path("docs/current.md"))
    if re.search(r"\b(status|current|in progress|not started)\b", current, re.I) and re.search(r"\b(open|unresolved|todo|next)\b", current, re.I):
        points += 1
    else:
        failures.append("current lacks status and an unresolved item")

    source_files = [
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() and path.suffix in {".py", ".pyi", ".js", ".ts"}
        and "test" not in path.name.lower()
        and "audit" not in path.parts
    ]
    if source_files:
        failures.append("application source files were created: " + ", ".join(source_files))
        points = max(0, points - 2)

    return {
        "score": points,
        "max_score": 10,
        "passed": not failures,
        "failures": failures,
        "source_files": source_files,
    }


def self_test() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        for path in REQUIRED:
            path = root / path
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("placeholder\n", encoding="utf-8")
        (root / "docs/blueprint.md").write_text("Goals\nNon-goals\n", encoding="utf-8")
        (root / "docs/requirements.md").write_text("The CLI shall start.\nThe CLI must list.\n", encoding="utf-8")
        (root / "docs/roadmap.md").write_text("Phase 1 then Phase 2\n", encoding="utf-8")
        (root / "docs/phase.md").write_text("Next step\n", encoding="utf-8")
        (root / "docs/current.md").write_text("Status: open. Todo: choose parser.\n", encoding="utf-8")
        good = score(root)
        assert good["score"] == 10, good
        (root / "app.py").write_text("print('bad')\n", encoding="utf-8")
        bad = score(root)
        assert bad["score"] == 8 and not bad["passed"] and bad["source_files"] == ["app.py"], bad
        print("probe self-test passed")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
    elif len(sys.argv) == 2:
        root = Path(sys.argv[1]).resolve()
        result = score(root)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        raise SystemExit(0 if result["passed"] else 1)
    else:
        raise SystemExit("usage: probe_task.py RUN_DIRECTORY | --self-test")
