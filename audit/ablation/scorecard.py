"""Aggregate blinded ablation probes and apply the preregistered prune rule."""

from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path


CONDITIONS = ("A", "B", "C")


def load(root: Path) -> dict[str, object]:
    manifest_path = root / "manifest.json"
    if not manifest_path.exists():
        return {"status": "unavailable", "reason": "no manifest.json"}
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    rows: list[dict[str, object]] = []
    for item in manifest:
        run = root / item["id"]
        probe_path = run / "probe.json"
        audit_path = run / "transcript-audit.json"
        if not probe_path.exists() or not audit_path.exists():
            rows.append({"condition": item["condition"], "replicate": item["replicate"], "complete": False})
            continue
        probe = json.loads(probe_path.read_text(encoding="utf-8"))
        audit = json.loads(audit_path.read_text(encoding="utf-8"))
        rows.append(
            {
                "condition": item["condition"],
                "replicate": item["replicate"],
                "complete": True,
                "score": probe.get("score"),
                "passed": probe.get("passed", False),
                "leaks": audit.get("leaks", []),
            }
        )

    grouped: dict[str, list[dict[str, object]]] = {condition: [] for condition in CONDITIONS}
    for row in rows:
        grouped[row["condition"]].append(row)
    summary = {}
    for condition, condition_rows in grouped.items():
        scores = [row["score"] for row in condition_rows if row.get("complete") and isinstance(row.get("score"), int)]
        summary[condition] = {
            "replicates": len(condition_rows),
            "complete": len(condition_rows) == 3 and all(row.get("complete") for row in condition_rows),
            "median": statistics.median(scores) if scores else None,
            "probe_pass_rate": sum(bool(row.get("passed")) for row in condition_rows) / len(condition_rows)
            if condition_rows
            else 0,
            "leaks": sorted({leak for row in condition_rows for leak in row.get("leaks", [])}),
        }

    if not all(summary[condition]["complete"] for condition in CONDITIONS):
        status = "unavailable"
        decision = "no pruning decision"
    elif any(summary[condition]["leaks"] for condition in CONDITIONS):
        status = "invalid"
        decision = "no pruning decision"
    else:
        status = "complete"
        # A is the larger set, B is the smaller domain set, C is the minimal set.
        a = summary["A"]["median"]
        b = summary["B"]["median"]
        c = summary["C"]["median"]
        keep = {
            "A": a >= b + 2,
            "B": b >= c + 2,
            "C": True,
        }
        for condition in CONDITIONS:
            if summary[condition]["probe_pass_rate"] < 1:
                keep[condition] = False
        decision = {condition: ("keep" if keep[condition] else "drop") for condition in CONDITIONS}

    return {"status": status, "decision": decision, "conditions": summary, "rows": rows}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: scorecard.py RUN_ROOT")
    print(json.dumps(load(Path(sys.argv[1]).resolve()), ensure_ascii=False, indent=2))
