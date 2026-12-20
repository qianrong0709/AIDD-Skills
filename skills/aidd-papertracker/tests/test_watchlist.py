import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
SCRIPTS = SKILL / "scripts"
REFERENCES = SKILL / "references"


def cli(snapshot, fixture=None, save=False, watchlist=REFERENCES / "watchlist-demo.txt"):
    args = [sys.executable, str(SCRIPTS / "watchlist.py"), "--watchlist", str(watchlist),
            "--state", str(snapshot)]
    if fixture is not None:
        args.extend(["--fixture", str(fixture)])
    if save:
        args.append("--save")
    return subprocess.run(args, capture_output=True, text=True)


class WatchlistTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)
        self.snapshot = self.directory / "baseline.json"
        self.before = REFERENCES / "watchlist-before.json"
        self.after = REFERENCES / "watchlist-after.json"

    def read(self, fixture, save=False, status=0):
        result = cli(self.snapshot, fixture, save)
        self.assertEqual(result.returncode, status, result.stderr)
        return json.loads(result.stdout)

    def test_preview_does_not_create_baseline(self):
        result = self.read(self.before)
        self.assertFalse(result["changes"])
        self.assertEqual(len(result["baselined"]), 1)
        self.assertFalse(self.snapshot.exists())

    def test_baseline_then_change_preview_commit_and_repeat(self):
        initial = self.read(self.before, save=True)
        self.assertFalse(initial["changes"])
        self.assertTrue(initial["snapshot_saved"])
        state = self.snapshot.read_bytes()
        result = self.read(self.after)
        self.assertEqual(result["changes"][0]["new_relations"][0]["relation"], "is-preprint-of")
        self.assertEqual(self.snapshot.read_bytes(), state)
        self.assertTrue(self.read(self.after, save=True)["snapshot_saved"])
        self.assertFalse(self.read(self.after)["changes"])

    def test_missing_metadata_does_not_reset_or_duplicate_alert(self):
        self.read(self.after, save=True)
        state = self.snapshot.read_bytes()
        self.assertFalse(self.read(self.before, save=True)["changes"])
        self.assertEqual(state, self.snapshot.read_bytes())
        self.assertFalse(self.read(self.after)["changes"])

    def test_error_is_unverified_and_preserves_state(self):
        self.read(self.before, save=True)
        state = self.snapshot.read_bytes()
        bad = self.directory / "bad.json"
        bad.write_text("{}", encoding="utf-8")
        result = self.read(bad, save=True, status=1)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(len(result["unverified"]), 1)
        self.assertEqual(self.snapshot.read_bytes(), state)

    def test_invalid_state_cannot_be_overwritten(self):
        self.snapshot.write_text("{}", encoding="utf-8")
        result = cli(self.snapshot, self.after, save=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.snapshot.read_text(encoding="utf-8"), "{}")

    def test_fixture_snapshot_cannot_be_used_for_live_requests(self):
        self.read(self.before, save=True)
        result = cli(self.snapshot, save=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("separate snapshots", result.stderr)

    def test_normalization_and_dedup(self):
        path = self.directory / "papers.txt"
        path.write_text("# demo\n10.5555/AIDD-DEMO-PREPRINT\nhttps://doi.org/10.5555/aidd-demo-preprint\n")
        result = cli(self.snapshot, self.before, watchlist=path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["checked"], 1)


if __name__ == "__main__":
    unittest.main()
