"""Exercise the publication checks in disposable repositories with synthetic data."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "scripts" / "check_public_tree.py"


class TestPublicTree(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        # A local caller may be running in a Git hook. Never inherit its index.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.repo = self.root / "example"
        self.git("init", "-q", str(self.repo), cwd=self.root)

    def git(self, *args, cwd=None):
        subprocess.run(["git", *args], cwd=cwd or self.repo, env=self.env, check=True, capture_output=True)

    def check(self, cwd=None):
        return subprocess.run(
            [sys.executable, "-I", str(CHECK)], cwd=cwd or self.repo,
            env=self.env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )

    def test_only_staged_contents_are_checked(self):
        path = self.repo / "notes.md"
        path.write_text("Ready for review", encoding="utf-8")
        self.git("add", "notes.md")
        path.write_text("<" * 7 + " local", encoding="utf-8")
        (self.repo / "scratch.txt").write_text(">" * 7 + " draft", encoding="utf-8")
        self.assertEqual(self.check().returncode, 0)

    def test_credential_in_staged_markdown_is_not_logged(self):
        sample = "ghp_" + "A" * 36
        path = self.repo / "synthetic notes.md"
        path.write_text(sample, encoding="utf-8")
        self.git("add", path.name)
        path.write_text("clean working copy", encoding="utf-8")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("possible credential", result.stdout)
        self.assertNotIn(sample, result.stdout)
        self.assertNotIn(path.name, result.stdout)

    def test_conflict_marker_in_experiment_data(self):
        folder = self.repo / "tracks"
        folder.mkdir()
        (folder / "experiment.json").write_text("<" * 7 + " synthetic-label", encoding="utf-8")
        self.git("add", "tracks")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("merge conflict marker", result.stdout)
        self.assertNotIn("synthetic-label", result.stdout)

    def test_large_file_is_a_warning_only(self):
        (self.repo / "large.bin").write_bytes(bytes(1024 * 1024 + 1))
        self.git("add", "large.bin")
        result = self.check()
        self.assertEqual(result.returncode, 0)
        self.assertIn("::warning::1 tracked file", result.stdout)

    def test_missing_repository_is_an_error(self):
        result = self.check(cwd=self.root)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Could not inspect", result.stdout)
