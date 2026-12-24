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
        self.assertTrue(any("scoring protocol" in msg.lower() for msg in out["checks"]))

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
        # Study-level evidence alone cannot populate configuration-level docking modes.
        for row in out["records"]:
            if row["evaluation"]:
                self.assertIn("audit", row)
                self.assertIn(row["evidence"]["evaluation"]["source"],
                              {r["source"] for r in row["audit"]["protocol"]["sources"]})

    def test_different_pocket_definitions(self):
        rows = result("FLOWR", "--available", "Prepared protein pocket")["records"]
        self.assertEqual(2, len(rows))
        by_id = {r["id"]: r for r in rows}
        self.assertIn("Reference ligand", by_id["flowr-pdb"]["inventory"]["missing"])
        self.assertEqual(["Ligand heavy atom count"], by_id["flowr-pocket"]["inventory"]["missing"])
        self.assertEqual(3, len(result("OMTRA")["records"]))
        out = result("FLOWR", "--protocol", "code_reviewed")
        self.assertTrue(all(r["evaluation"] is None for r in out["records"]))
        self.assertTrue(any("Docking or affinity scoring protocol" in msg for msg in out["checks"]))

    def test_unknowns_and_partial_requirements(self):
        out = result("DeCoDe", "--available", "Prepared protein pocket")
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
        self.assertEqual(66, out["summary"]["configurations"])
        self.assertEqual(0, out["summary"]["input_scopes"]["paper"])
        self.assertNotIn("records", out)

    def test_four_part_evidence_is_scoped_and_linked(self):
        out = result("--audit")
        self.assertEqual(74, out["summary"]["audited"])
        self.assertEqual({"paper": 8, "entrypoint": 66, "atlas": 0}, out["summary"]["input_scopes"])
        self.assertEqual(59, len({r["method_id"] for r in out["records"]}))
        self.assertEqual({"entry", "weights", "split", "protocol"}, set(out["audit_fields"]))
        for row in out["records"]:
            audit = row["audit"]
            for field in out["audit_fields"]:
                note = audit[field]
                self.assertIn(note["status"], out["audit_levels"])
                self.assertTrue(note["detail"] and note["sources"])
                for src in note["sources"]:
                    self.assertTrue(src["locator"] and src["source"].startswith("https://"))
            self.assertEqual(audit["entry"]["status"] == "code_reviewed", row["input_scope"] == "entrypoint")
        self.assertEqual(56, result("--weights", "file_listed", "--summary")["summary"]["audited"])
        self.assertFalse(result("MolCRAFT", "--weights", "unverified")["records"])

    def test_evidence_gaps_by_configuration(self):
        rows = {r["id"]: r for r in result("--gap", "any", "--list")["records"]}
        self.assertEqual(29, len(rows))
        self.assertEqual(["weights"], rows["d3fg-groups"]["audit_gaps"])
        self.assertEqual(["weights", "protocol"], rows["voxbind-seed"]["audit_gaps"])
        self.assertNotIn("funcbind-small", rows)
        out = result("--audit", "--summary")["summary"]
        self.assertEqual({"entry": 8, "weights": 18, "split": 14, "protocol": 17}, out["audit_gaps"])
        for field, count in out["audit_gaps"].items():
            self.assertEqual(count, len(result("--gap", field)["records"]))
        self.assertFalse(result("--gap", "weights", "--weights", "file_listed")["records"])
        rows = result("--audit")["records"]
        self.assertEqual(38, sum(r["audit"]["checked"] == "2026-12-24" for r in rows))
        ep = next(r for r in rows if r["id"] == "epmolgen-electrostatics")
        self.assertEqual("reported", ep["evidence"]["evaluation"]["status"])
        self.assertEqual("code_reviewed", ep["audit"]["protocol"]["status"])

    def test_route_specific_exceptions(self):
        out = result("GraphBP", "FLAG", "ED2Mol", "--available", "Prepared protein pocket")
        missing = {r["name"]: r["inventory"]["missing"] for r in out["records"]}
        self.assertIn("Reference ligand", missing["GraphBP"])
        self.assertIn("Reference-derived ligand center", missing["FLAG"])
        self.assertIn("Pocket center", missing["ED2Mol"])
        self.assertNotIn("Reference ligand", missing["ED2Mol"])
        self.assertEqual(["dynamicflow"], [m["id"] for m in result("--search", "6SD9")["methods"]])
        self.assertEqual("unverified", result("MolCode")["records"][0]["audit"]["entry"]["status"])
        self.assertIsNone(result("DiffFBDD")["records"][0]["evaluation"])

    def test_combined_audit_filters(self):
        out = result("--entry", "code_reviewed", "--weights", "file_listed",
                     "--split", "code_reviewed", "--protocol", "code_reviewed", "--list")
        self.assertEqual(45, len(out["records"]))
        ids = {r["id"] for r in out["records"]}
        self.assertTrue({"molcraft-pdb", "irdiff-retrieval", "autofragdiff-pocket"} <= ids)
        self.assertTrue({"autofragdiff-scaffold", "targetdiff-pocket"}.isdisjoint(ids))
        self.assertEqual(["difffbdd"], [r["method_id"] for r in result("--split", "unverified")["records"]])
        self.assertEqual(14, result("--protocol", "reported", "--summary")["summary"]["audited"])

    def test_audit_markdown_links_and_missing_items(self):
        output = subprocess.check_output([sys.executable, SCRIPT, "IRDiff", "--audit", "--markdown"], text=True)
        self.assertIn("test_prompt_ligand_indices_top3.pt", output)
        self.assertIn("eval_split.py#L", output)
        self.assertIn("pretrained-IRDiff.pt", output)
        self.assertIn("sample_for_pocket.py#L", subprocess.check_output(
            [sys.executable, SCRIPT, "MolCRAFT", "--audit", "--markdown"], text=True))
        self.assertIn("No matching configurations", subprocess.check_output(
            [sys.executable, SCRIPT, "MolCRAFT", "--weights", "unverified"], text=True))

    def test_release_evidence_is_configuration_specific(self):
        rows = {r["id"]: r for r in result("--audit")["records"]}
        self.assertEqual(31, sum(r["audit"]["checked"] == "2026-12-23" for r in rows.values()))
        self.assertEqual(5, sum(r["audit"]["checked"] == "2026-12-21" for r in rows.values()))
        for key, file in (("dihedral", "dihedral_208.pt"), ("geomgnn", "cartesian_val_158.pt"),
                          ("geomopt", "freq0_val_90.pt")):
            row = rows["fraggen-" + key]
            self.assertIn(file, row["audit"]["weights"]["detail"])
            self.assertEqual("Reference ligand" in row["inputs"], key == "geomopt")
        for key in ("pidiff-denovo", "sculptdrug-denovo"):
            self.assertTrue(rows[key]["code"])
            self.assertEqual("unverified", rows[key]["audit"]["weights"]["status"])
        self.assertEqual("documented", rows["targetdiff-pocket"]["audit"]["weights"]["status"])

    def test_runtime_requirements_and_evaluator_branches(self):
        rows = {r["id"]: r for r in result("BInD", "Apo2Mol", "AutoFragDiff")["records"]}
        self.assertIn("Reference ligand", rows["bind-pocket"]["inputs"])
        self.assertIn("commented out", rows["apo2mol-prepared"]["audit"]["protocol"]["detail"])
        self.assertIsNone(rows["autofragdiff-scaffold"]["evaluation"])
        self.assertIn("QVina2", rows["autofragdiff-pocket"]["evaluation"])
