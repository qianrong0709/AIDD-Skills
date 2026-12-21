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

    def test_bilingual_mentions_and_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "notes.md"
            path.write_text("比较Ａｐｏ２Ｍｏｌ与TargetDiff-based，非OtherMolCRAFT。", encoding="utf-8")
            rows = result("Apo2Mol", "TargetDiff", "MolCRAFT", "--check-text", path)["records"]
            names = {r["name"] for r in rows if r["method_name_mentioned"]}
            self.assertEqual(names, {"Apo2Mol", "TargetDiff"})

    def test_extended_catalog_traceability(self):
        rows = result()["records"]
        self.assertGreaterEqual(len({r["name"] for r in rows}), 16)
        self.assertGreaterEqual(len({r["id"] for r in rows}), 23)
        for row in rows:
            for key in ("inputs", "task", "framework", "adaptation", "state", "evaluation"):
                ref = row["evidence"][key]
                self.assertTrue(ref["source"].startswith("https://"))
                self.assertTrue(ref["locator"])
                if ref["status"] == "unknown":
                    self.assertIsNone(row[key])

    def test_entry_points_and_inventory(self):
        out = result("TargetDiff", "MolCRAFT", "DiffSBDD", "--available", "Prepared protein pocket")
        gaps = {r["id"]: r["inventory"]["missing"] for r in out["records"]}
        self.assertEqual(gaps["targetdiff-pocket"], [])
        self.assertIn("Reference ligand", gaps["molcraft-pdb"])
        self.assertIn("Pocket residue IDs", gaps["diffsbdd-residues"])
        self.assertIn("Reference ligand", gaps["diffsbdd-ref"])
        self.assertTrue(any("Scoring protocol" in msg for msg in out["checks"]))

    def test_task_and_filter_diagnostics(self):
        self.assertIn("Separate tasks", result("PMDM")["checks"][0])
        self.assertIn("molcraft-pdb", result("MolCRAFT", "--state", "Apo")["filtered_configurations"])
        self.assertEqual("targetdiff-pocket", result("TargetDiff", "--state", "Unknown")["records"][0]["id"])

    def test_markdown_has_source_links(self):
        md = subprocess.check_output([sys.executable, SCRIPT, "DiffSBDD", "--markdown"], text=True)
        self.assertIn("diffsbdd-residues", md)
        self.assertIn("[Inputs](https://github.com/", md)
