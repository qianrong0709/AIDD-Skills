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


class ReviewCatalogTests(unittest.TestCase):
    def test_method_paper_and_configuration_identity(self):
        out = result()
        methods = {m["id"]: m for m in out["methods"]}
        self.assertGreater(len(methods), 50)
        self.assertEqual(len(methods), len({m["paper"] for m in out["methods"]}))
        self.assertEqual(set(methods), {r["method_id"] for r in out["records"]})
        self.assertEqual(len(methods), sum(out["summary"]["families"].values()))
        self.assertEqual(len(out["records"]), sum(out["summary"]["input_scopes"].values()))
        for row in out["records"]:
            method = methods[row["method_id"]]
            for key in ("name", "paper", "family", "code"):
                self.assertEqual(method[key], row[key])
            self.assertEqual(len(row["evidence"]), 10)
            for field, ref in row["evidence"].items():
                self.assertEqual(row[field] is None, ref["status"] == "unknown")
                self.assertTrue(ref["source"].startswith("https://") and ref["locator"])
            for ref in row["assertions"]:
                self.assertTrue(ref["source"].startswith("https://") and ref["locator"])
            if row["input_scope"] == "entrypoint":
                self.assertIn(row["evidence"]["inputs"]["status"], ("documented", "code_reviewed"))

    def test_table1_and_boundary_cases(self):
        out = result("--table", "1")
        self.assertEqual(29, len(out["methods"]))
        self.assertEqual({"pgmg", "ecloudgen"}, {m["id"] for m in out["related"]})
        refs = {m["review"]["reference"] for m in out["methods"] + out["related"]}
        self.assertEqual(refs, {25, 43, 30, 31, 32, 33, 34, 39, 35, 36, 58, 59, 37, 22, 64,
                                41, 44, 45, 38, 77, 78, 79, 80, 51, 81, 82, 83, 84, 53, 52, 85})
        self.assertEqual([], result("PocketGPT")["records"])
        self.assertEqual("PocketGPT", result("PocketGPT")["related"][0]["name"])

    def test_study_context_is_method_level(self):
        out = result("--table", "4")
        self.assertEqual(8, len(out["methods"]))
        for method in out["methods"]:
            study = method["study_evidence"]
            self.assertTrue(study["setting"] and study["interpretation"])
            self.assertEqual(study["source"], out["review"])
        self.assertTrue(all(not row["evaluation"] for row in out["records"]))

    def test_different_pocket_definitions(self):
        rows = result("FLOWR", "--available", "Prepared protein pocket")["records"]
        self.assertEqual(2, len(rows))
        by_id = {r["id"]: r for r in rows}
        self.assertIn("Reference ligand", by_id["flowr-pdb"]["inventory"]["missing"])
        self.assertEqual([], by_id["flowr-pocket"]["inventory"]["missing"])
        self.assertEqual(3, len(result("OMTRA")["records"]))

    def test_unknowns_and_partial_requirements(self):
        out = result("ED2Mol", "--available", "Prepared protein pocket")
        self.assertEqual("partial", out["records"][0]["inventory"]["status"])
        self.assertEqual([], result("DynamicFlow", "--state", "Apo")["records"])
        self.assertEqual({"apo2mol", "dynamicflow", "yueldesign", "flexsbdd"},
                         {m["id"] for m in result("--family", "adaptability")["methods"]})
        self.assertEqual({"ligan", "voxbind"},
                         {m["id"] for m in result("--representation", "voxel")["methods"]})

    def test_alias_and_search_priority(self):
        self.assertEqual("topmt", result("TopMT")["methods"][0]["id"])
        self.assertEqual(["bind"], [m["id"] for m in result("--search", "BInD")["methods"]])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "paper.md"
            path.write_text("We decode a flag and bind a pocket. 对比TopMT和DeCoDe。", encoding="utf-8")
            rows = result("BInD", "FLAG", "TopMT", "DeCoDe", "--check-text", path)["records"]
            self.assertEqual({"topmt", "decode"}, {r["method_id"] for r in rows if r["method_name_mentioned"]})

    def test_summary_respects_scope(self):
        out = result("--input-scope", "entrypoint", "--summary")
        self.assertEqual(29, out["summary"]["configurations"])
        self.assertEqual(0, out["summary"]["input_scopes"]["paper"])
        self.assertNotIn("records", out)
