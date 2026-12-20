import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/pocketlens.py"


def cli(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--json"],
        text=True, capture_output=True, check=False,
    )


def result(*args):
    completed = cli(*args)
    if completed.returncode:
        raise AssertionError(completed.stderr)
    return json.loads(completed.stdout)


class PocketLensTests(unittest.TestCase):
    def test_apo2mol_preserves_distinct_configuration_inputs(self):
        rows = result("Apo2Mol")["records"]
        self.assertEqual(2, len(rows))
        input_sets = [{i.casefold() for i in row["inputs"]} for row in rows]
        self.assertEqual(1, sum("reference ligand" in row for row in input_sets))
        self.assertTrue(all(row.get("paper", "").startswith("https://") for row in rows))

    def test_exact_state_excludes_unreported_state(self):
        rows = result("--state", "Apo")["records"]
        self.assertTrue(rows)
        self.assertTrue(all(row["state"].casefold() == "apo" for row in rows))

    def test_no_match_is_explicit(self):
        out = result("no-such-method")
        self.assertEqual([], out["records"])
        self.assertEqual(["no-such-method"], out["unmatched_requests"])

    def test_bad_inventory_labels_fail_loudly(self):
        response = cli("Apo2Mol", "--available", "impossible placeholder")
        self.assertNotEqual(0, response.returncode)
        self.assertIn("unknown input labels", response.stderr)

    def test_prepared_inventory_reports_reference_assisted_requirements(self):
        rows = result("Apo2Mol", "--available", "Prepared protein pocket,Ligand atom count")["records"]
        self.assertEqual({"listed_inputs_available", "missing"}, {r["inventory"]["status"] for r in rows})
        blocked = next(row for row in rows if row["inventory"]["status"] == "missing")
        self.assertIn("Reference ligand", blocked["inventory"]["missing"])
        self.assertTrue(blocked["evidence"]["inputs"]["source"].startswith("https://"))
        self.assertTrue(blocked["evidence"]["inputs"]["locator"])

    def test_exact_name_check_is_not_an_inference(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "text.txt"
            path.write_text("We included Apo2Mol, not a name like OtherApo2Mol.", encoding="utf-8")
            out = result("Apo2Mol", "--check-text", str(path))
            self.assertTrue(all(row.get("method_name_mentioned") for row in out["records"]))
            path.write_text("Only OtherApo2Mol appears.", encoding="utf-8")
            out = result("Apo2Mol", "--check-text", str(path))
            self.assertTrue(all(not row.get("method_name_mentioned") for row in out["records"]))
