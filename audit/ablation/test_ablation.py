import json
import tempfile
import unittest
from pathlib import Path

from audit.ablation.probe_task import REQUIRED, score
from audit.ablation.scan_transcript import scan
from audit.ablation.scorecard import load


class AblationHarnessTests(unittest.TestCase):
    def test_probe_rejects_application_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative in REQUIRED:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("placeholder\n", encoding="utf-8")
            (root / "docs/blueprint.md").write_text("Goals\nNon-goals\n", encoding="utf-8")
            (root / "docs/requirements.md").write_text("The CLI shall start.\nThe CLI must list.\n", encoding="utf-8")
            (root / "docs/roadmap.md").write_text("Phase 1 then Phase 2\n", encoding="utf-8")
            (root / "docs/phase.md").write_text("Next step\n", encoding="utf-8")
            (root / "docs/current.md").write_text("Status: open. Todo: choose parser.\n", encoding="utf-8")
            (root / "app.py").write_text("print('bad')\n", encoding="utf-8")
            result = score(root)
            self.assertFalse(result["passed"])
            self.assertEqual(result["score"], 8)

    def test_scanner_reports_only_tool_payload_leaks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            transcript = root / "transcript.jsonl"
            transcript.write_text(
                json.dumps({"type": "message", "text": "C:/outside/secret.txt"}) + "\n"
                + json.dumps({"type": "tool_use", "input": {"path": "docs/current.md"}}) + "\n"
                + json.dumps({"type": "tool_use", "input": {"path": "C:/outside/secret.txt"}}) + "\n",
                encoding="utf-8",
            )
            result = scan(transcript, root)
            self.assertIn("docs/current.md", result["opened_paths"])
            self.assertIn("outside-run", result["leaks"])

    def test_scorecard_is_unavailable_without_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            result = load(Path(directory))
            self.assertEqual(result["status"], "unavailable")

    def test_scorecard_applies_two_point_rule(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = []
            for index, condition in enumerate(("A", "B", "C"), start=1):
                for replicate in range(1, 4):
                    run_id = f"run{index}{replicate}"
                    run = root / run_id
                    run.mkdir()
                    (run / "probe.json").write_text(
                        json.dumps({"score": 10, "passed": True}), encoding="utf-8"
                    )
                    (run / "transcript-audit.json").write_text(json.dumps({"leaks": []}), encoding="utf-8")
                    manifest.append({"id": run_id, "condition": condition, "replicate": replicate})
            (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            result = load(root)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(result["decision"], {"A": "drop", "B": "drop", "C": "keep"})


if __name__ == "__main__":
    unittest.main()
