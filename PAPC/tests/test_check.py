"""Tests for checks/check.py. Run from the PAPC folder: python -B -m unittest discover -s tests"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "checks"))
import check  # noqa: E402

EXAMPLE = SKILL / "examples" / "Example AI Profile"


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.profile = self.tmp / "profile"
        shutil.copytree(EXAMPLE, self.profile)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, name, old, new):
        path = self.profile / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def numbers(self):
        return sorted({n for n, _ in check.check(self.profile)})

    def test_example_profile_has_no_problems(self):
        self.assertEqual(check.check(EXAMPLE), [])

    def test_row_without_file(self):
        (self.profile / "work.md").unlink()
        self.assertIn(1, self.numbers())

    def test_file_without_row(self):
        (self.profile / "travel.md").write_text("# Travel\n", encoding="utf-8")
        self.assertEqual(self.numbers(), [1])

    def test_removed_copy_is_ignored(self):
        (self.profile / "old.md.removed").write_text("- Level 5: anything at all, for the test\n", encoding="utf-8")
        self.assertEqual(self.numbers(), [])

    def test_wrong_levels_in_table(self):
        self.edit("README.md", "| `replies.md` | How replies are organized: order, length, lists, questions and final messages | 2 |",
                  "| `replies.md` | How replies are organized: order, length, lists, questions and final messages | 3, 2 |")
        self.assertEqual(self.numbers(), [2])

    def test_inline_levels_count(self):
        (self.profile / "notes.md").write_text("# Notes\n\n- Level 3: Copy names and dates word for word, as I wrote them.\n",
                                                encoding="utf-8")
        self.edit("README.md", "| `work.md` |", "| `notes.md` | My notes for documents | 3 |\n| `work.md` |")
        self.assertEqual(self.numbers(), [])

    def test_table_levels_out_of_order(self):
        self.edit("README.md", "choices, commits and progress | 4, 3, 2 |", "choices, commits and progress | 2, 4, 3 |")
        self.assertEqual(self.numbers(), [2])

    def test_levels_out_of_order(self):
        self.edit("work.md", "## Level 4: MANDATORY", "## Level 1: PREFERENCE")
        self.edit("README.md", "choices, commits and progress | 4, 3, 2 |", "choices, commits and progress | 3, 2, 1 |")
        self.assertEqual(self.numbers(), [3])

    def test_same_rule_in_two_files(self):
        path = self.profile / "work.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "## Level 2: DEFAULT\n", "## Level 2: DEFAULT\n\n- Keep each fact, number, name and path exact.\n"),
            encoding="utf-8")
        self.assertEqual(self.numbers(), [4])

    def test_secret(self):
        path = self.profile / "replies.md"
        path.write_text(path.read_text(encoding="utf-8") + "\npassword: hunter2hunter2\n", encoding="utf-8")
        self.assertEqual(self.numbers(), [5])

    def test_readme_names_missing_file(self):
        self.edit("README.md", "3. Apply these rules", "Read `notes.md` only when a task needs my notes.\n\n3. Apply these rules")
        self.assertEqual(self.numbers(), [6])

    def test_private_project_folder_is_skipped(self):
        project = self.profile / "tech" / "my-skill"
        project.mkdir()
        (project / "SKILL.md").write_text("- Level 5: A rule of a project of its own, for the test.\n", encoding="utf-8")
        self.assertEqual(self.numbers(), [])

    def test_file_in_a_listed_subfolder_is_covered(self):
        sdk = self.profile / "tools" / "SDK" / "Data"
        sdk.mkdir(parents=True)
        (sdk / "db-sdk.md").write_text("# DB SDK\n\n## Level 2: DEFAULT\n\n- Use the database SDK for every query of the app.\n",
                                       encoding="utf-8")
        self.assertEqual(self.numbers(), [])  # covered by the tools/SDK/ row
        unlisted = self.profile / "tools" / "notes"
        unlisted.mkdir()
        (unlisted / "x.md").write_text("# Notes\n", encoding="utf-8")
        self.assertIn(1, self.numbers())

    def test_script_uses_ai_profile_and_exit_codes(self):
        script = SKILL / "checks" / "check.py"
        env = dict(os.environ, AI_PROFILE=str(self.profile), PYTHONIOENCODING="utf-8")
        ok = subprocess.run([sys.executable, "-B", str(script)], env=env, cwd=self.tmp, capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stdout)
        (self.profile / "work.md").unlink()
        bad = subprocess.run([sys.executable, "-B", str(script)], env=env, cwd=self.tmp, capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("check 1:", bad.stdout)
        env["AI_PROFILE"] = ""
        none = subprocess.run([sys.executable, "-B", str(script)], env=env, cwd=self.tmp, capture_output=True, text=True)
        self.assertEqual(none.returncode, 2)


if __name__ == "__main__":
    unittest.main()
