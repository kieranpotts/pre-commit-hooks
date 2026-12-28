"""
Tests for the `validate-commit-message` hook, run as Git would run it.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "hooks/validate_commit_message.py"


class ValidateCommitMessageTest(unittest.TestCase):
    def run_hook(self, message, *args):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "COMMIT_EDITMSG"
            path.write_text(message, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(HOOK), *args, str(path)],
                capture_output=True,
                encoding="utf-8",
            )
        self.assertEqual(result.stderr, "")
        return result.returncode, result.stdout

    def assert_accepts(self, message, *args):
        code, output = self.run_hook(message, *args)
        self.assertEqual((code, output), (0, ""), message)

    def assert_rejects(self, message, reason, *args):
        code, output = self.run_hook(message, *args)
        self.assertEqual(code, 1, message)
        self.assertIn(reason, output)

    def test_accepts_plain_subjects(self):
        self.assert_accepts("fix: handle empty repository\n")
        self.assert_accepts("version: 1.2.0\n")
        self.assert_accepts("version: 1.0.0-RC.1\n")

    def test_accepts_common_punctuation(self):
        for description in (
            "review agents.md, readme.md",
            "rename `foo_bar` to `foo-bar`",
            'change "release:" commits to "version:"',
            "fix vs code's task (part 1/2)",
            "sync claude + zed settings #70",
        ):
            self.assert_accepts(f"chore: {description}\n")

    def test_rejects_other_characters(self):
        for description in ("use SSLyze", "add 📝 tags", "ship it!", "naïve fix"):
            self.assert_rejects(f"chore: {description}\n", "Characters not allowed")

    def test_rejects_bad_format(self):
        for subject in ("add a thing", "feature: add a thing", "fix:thing", "fix: Thing"):
            self.assert_rejects(subject, "Expected format")

    def test_rejects_conventional_commits_syntax(self):
        self.assert_rejects("fix(parser): handle nulls\n", 'Remove the scope "(parser)"')
        self.assert_rejects("fix!: handle nulls\n", 'Remove the "!"')

    def test_rejects_trailing_period(self):
        self.assert_rejects("fix: handle nulls.\n", "Remove the period")
        self.assert_rejects("fix: handle nulls. - WIP\n", "Remove the period")

    def test_flags(self):
        for flag in ("BREAKING", "INCOMPAT", "WIP", "TEMPORARY", "EXPERIMENT"):
            self.assert_accepts(f"step: wire up parser - {flag}\n")
        self.assert_rejects("step: wire up parser - DRAFT\n", 'Unknown flag "DRAFT"')
        self.assert_accepts("step: wire up parser - DRAFT\n", "--allow-flag=DRAFT")

    def test_subject_length(self):
        def subject(length):
            return "fix: ".ljust(length, "a") + "\n"

        self.assert_accepts(subject(50))
        for length in (51, 72):
            code, output = self.run_hook(subject(length))
            self.assertEqual(code, 0)
            self.assertIn(f"Warning: Subject is {length} characters", output)
        self.assert_rejects(subject(73), "The limit is 72")

    def test_body(self):
        self.assert_accepts("fix: handle nulls\n\nThe API may return null.\n")
        self.assert_rejects("fix: handle nulls\nThe API may.\n", "blank line")

    def test_rejects_trailers(self):
        self.assert_rejects("fix: a\n\nCloses: #1\n", 'Remove the trailer "Closes: #1"')
        self.assert_rejects(
            "fix: a\n\nWhy.\n\nCo-Authored-By: A <a@example.com>\n",
            'Remove the trailer "Co-Authored-By: A <a@example.com>"',
        )
        self.assert_rejects("fix: a\n\nWhy.\n---\n\nRefs: #1\n", "Remove the trailer")

    def test_ignores_what_git_discards(self):
        self.assert_accepts(
            "\nfix: a\n\nWhy.\n# Refs: #1\n"
            "# ------------------------ >8 ------------------------\n"
            "diff --git a/x b/x\n\nRefs: #1\n"
        )

    def test_checks_only_the_prefix_of_generated_messages(self):
        self.assert_accepts("merge: sync with Dev" + " x" * 40 + "\n")
        self.assert_accepts("revert: chore: tidy - DRAFT\n\nReverts: abc1234\n")

    def test_rejects_empty_message(self):
        self.assert_rejects("# Only a comment\n", "commit message is empty")


if __name__ == "__main__":
    unittest.main()
