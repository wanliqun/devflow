import tempfile
import unittest
from pathlib import Path

try:
    from audit.check_repo import check_acceptance_tables, check_links, check_skill_metadata
except ModuleNotFoundError:  # Running this file directly from the audit directory.
    from check_repo import check_acceptance_tables, check_links, check_skill_metadata


class DocumentationChecksTests(unittest.TestCase):
    def test_links_fail_on_missing_target(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "SKILL.md").write_text("---\nname: x\ndescription: y\n---\n", encoding="utf-8")
            (root / "README.md").write_text("[missing](nope.md)\n", encoding="utf-8")
            errors = check_links(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("missing link target nope.md", errors[0])

    def test_skill_metadata_is_required(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "SKILL.md").write_text("# no metadata\n", encoding="utf-8")
            errors = check_skill_metadata(root)
            self.assertIn("missing YAML front matter", errors[0])

    def test_acceptance_row_cannot_mix_success_and_unresolved(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "acceptance.md").write_text(
                "| ID | Status |\n|---|---|\n| AC-1 | Accepted, 未验证 |\n",
                encoding="utf-8",
            )
            errors = check_acceptance_tables(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("success and unresolved", errors[0])


if __name__ == "__main__":
    unittest.main()
