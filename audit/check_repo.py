"""Executable checks for the DevFlow documentation contract.

The playbook has no product runtime, so the highest-value enforceable rules are
repository invariants.  This checker keeps link validity, Skill metadata, and
acceptance-status consistency out of agent-facing prose.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
TABLE_RE = re.compile(r"^\s*\|.*\|\s*$")
POSITIVE_STATUS = re.compile(r"\b(?:accepted|通过|passed|pass)\b", re.I)
NEGATIVE_STATUS = re.compile(r"(?:未验证|待验|未通过|不通过|失败|blocked|unverified)", re.I)


def markdown_files(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*.md")
        if ".git" not in path.parts
        and "audit" not in path.parts
        and "assets" not in path.parts
    )


def check_links(root: Path) -> list[str]:
    """Return broken repository links outside templates and baseline assets."""

    errors: list[str] = []
    for path in markdown_files(root):
        text = path.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            target = match.group(1).split("#", 1)[0].strip()
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                line = text.count("\n", 0, match.start()) + 1
                errors.append(f"{path.relative_to(root)}:{line}: missing link target {target}")
    return errors


def check_skill_metadata(root: Path) -> list[str]:
    """Require the Skill entry point to expose its machine-readable metadata."""

    path = root / "SKILL.md"
    if not path.exists():
        return ["SKILL.md: missing Skill entry point"]
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return ["SKILL.md: missing YAML front matter"]
    front_matter = text.split("---\n", 2)
    if len(front_matter) < 3:
        return ["SKILL.md: unterminated YAML front matter"]
    header = front_matter[1]
    errors = []
    for key in ("name", "description"):
        if not re.search(rf"^{re.escape(key)}:\s*\S", header, re.MULTILINE):
            errors.append(f"SKILL.md: front matter requires {key}")
    return errors


def check_acceptance_tables(root: Path) -> list[str]:
    """Reject table rows that claim success and an unresolved result together."""

    errors: list[str] = []
    for path in markdown_files(root):
        if path.name.lower() not in {"acceptance.md", "plan.md", "current.md"}:
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines, 1):
            if not TABLE_RE.match(line) or line.lstrip().startswith("|---"):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) < 2:
                continue
            status = cells[-1]
            if POSITIVE_STATUS.search(status) and NEGATIVE_STATUS.search(status):
                errors.append(
                    f"{path.relative_to(root)}:{number}: status combines success and unresolved state"
                )
    return errors


def run_checks(root: Path) -> list[str]:
    errors: list[str] = []
    errors.extend(check_links(root))
    errors.extend(check_skill_metadata(root))
    errors.extend(check_acceptance_tables(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check DevFlow documentation invariants")
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    errors = run_checks(args.root.resolve())
    if errors:
        print("Documentation checks failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("Documentation checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
