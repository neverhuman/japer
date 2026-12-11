import subprocess
from tempfile import TemporaryDirectory
import unittest
from pathlib import Path

import release_operations as ops


class ReplayTest(unittest.TestCase):
    def test_scratch_ownership_on_failure(self):
        with TemporaryDirectory(dir=ops.BOOK) as parent:
            sentinel = Path(parent) / "before"
            sentinel.write_text("preserve")
            with self.assertRaisesRegex(ValueError, "simulated"):
                with ops.workspace(Path(parent)) as owned:
                    (owned / "run-file").touch()
                    raise ValueError("simulated failure")
            self.assertEqual(list(Path(parent).iterdir()), [sentinel])
            self.assertEqual(sentinel.read_text(), "preserve")

    def test_both_pinned_revision_and_unavailable_pin(self):
        with TemporaryDirectory(dir=ops.BOOK) as parent:
            with ops.workspace(Path(parent)) as work:
                origin = work / "origin"
                origin.mkdir()
                def git(*args):
                    return subprocess.check_output(
                        ["git", "-c", "user.name=fixture", "-c", "user.email=test@example.invalid",
                         "-c", "commit.gpgSign=false", *args], cwd=origin, text=True).strip()

                git("init", "-q")
                (origin / "Makefile").touch()
                git("add", "Makefile")
                git("commit", "-qm", "first")
                first = git("rev-parse", "HEAD")
                module = ops.load_protocol(work, ops.GAP, "run_scan")
                checks = module.scan_repository(origin, "Python")["checks"]
                git("rm", "-q", "Makefile")
                git("commit", "-qm", "changed default branch")
                repo = dict(id="test", language="Python", slug="fixture", url=origin.as_uri())
                historical = dict(repo, commit_sha=first, checks=checks)
                self.assertTrue(ops.scan_one(work, module, repo, historical)["checks_match"])
                historical["commit_sha"] = "0" * 40
                failed = ops.scan_one(work, module, repo, historical)
                self.assertIn("failure", failed)
                self.assertNotIn("score", failed)


if __name__ == "__main__":
    unittest.main()
