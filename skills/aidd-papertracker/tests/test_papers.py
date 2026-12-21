"""Offline regression tests. No credentials or external requests."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlparse

TRACK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TRACK / "scripts"))

import aidd_sources as src
import papers as tracker


def run(script, *args, expected=0):
    result = subprocess.run([sys.executable, "-B", script, *args], text=True, capture_output=True)
    if result.returncode != expected:
        raise AssertionError(result.stderr)
    return result.stdout if not expected else result.stderr


class Literature(unittest.TestCase):
    script = TRACK / "scripts" / "papers.py"

    def test_scope(self):
        self.assertEqual(len(src.SCOPE["journals"]), 22)
        self.assertEqual(len(src.SCOPE["core_keywords"]), 48)

    def test_model_boundaries(self):
        self.assertIn("AlphaFold", tracker.hits({"title": "AlphaFold 3"}))
        self.assertNotIn("ESM", tracker.hits({"title": "desmosomes"}))
        self.assertIn("lead optimization", tracker.hits({"title": "Lead optimisation"}))

    def test_positive_and_negative(self):
        rows = [{"doi": "10.0000/1", "title": "AI-guided protein design"},
                {"doi": "10.0000/2", "title": "Correction: AI-guided protein design"},
                {"doi": "10.0000/3", "title": "Solar cell development"}]
        self.assertEqual([p["doi"] for p in tracker.shortlist(rows)], ["10.0000/1"])

    def test_tiers_and_topic(self):
        self.assertEqual(tracker.tier({"title": "Molecular design for solar cells"}), "review")
        self.assertEqual(tracker.tier({"title": "Deep learning for protein design"}), "focus")
        self.assertEqual(tracker.hits({"title": "Protein design"}, ["RNA"]), {})
        self.assertIn("RNA", tracker.hits({"title": "RNA folds"}, ["RNA"]))

    def test_merge(self):
        row = {"doi": "10.0000/PAPER", "title": "Original", "version": "2",
               "published": ["10.0000/a"]}
        current = {"doi": "https://doi.org/10.0000/paper", "title": "Changed", "version": "10",
                   "published": ["10.0000/b"]}
        for case in ([row, current], [current, row]):
            result = tracker.merge(case)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["title"], "Changed")
            self.assertEqual(result[0]["published"], ["10.0000/a", "10.0000/b"])

    def test_import_ignores_self_links_and_normalizes_evidence(self):
        own = "https://doi.org/10.0000/ITEM?utm_source=test"
        rec = {"doi": "10.0000/item", "title": "Study", "published": [own, "10.0000/B"],
               "version_of": own, "publication_evidence": {own: ["one"], "10.0000/B": ["two"]}}
        result = tracker.merge([rec])[0]
        self.assertEqual(result["published"], ["10.0000/b"])
        self.assertEqual(result["publication_evidence"], {"10.0000/b": ["two"]})
        self.assertNotIn("version_of", result)

    def test_preprint_versions_do_not_share_screening_text(self):
        first = {"doi": "10.0000/a", "title": "First", "version": "1",
                 "abstract": "Graph neural networks for protein design", "tier": "focus"}
        later = {"doi": "10.0000/a", "title": "Revision", "version": "2"}
        for seq in ([first, later], [later, first]):
            result = tracker.merge(seq)[0]
            self.assertNotIn("tier", result)
            self.assertNotIn("abstract", result)
            self.assertEqual(tracker.shortlist(seq), [])

    def test_empty_release_or_date_is_not_new_evidence(self):
        old = {"papers": [{"doi": "10.0000/a", "date": "2026-01-01"}],
               "repositories": [{"repo": "owner/test", "release": "v1"}]}
        new = {"papers": [{"doi": "10.0000/a", "date": ""}],
               "repositories": [{"repo": "owner/test", "release": None}]}
        self.assertEqual(tracker.changes(old, new), [])

    def test_title_not_identity(self):
        self.assertEqual(len(tracker.merge([{"doi": f"10.0000/{i}", "title": "Same"} for i in range(2)])), 2)

    def test_publication_sources(self):
        pre = "10.1101/12345"
        def api(url):
            if "crossref.org" in url:
                return {"message": {"DOI": pre, "title": ["Earlier"], "relation": {
                        "is-preprint-of": [{"id-type": "doi", "id": "10.0000/j"}]}}}
            return {"messages": [{"status": "ok"}], "collection": [
                    {"doi": pre, "version": "2", "title": "Revised", "published": "10.0000/j"}]}
        items, errors = src.find_paper(pre, api)
        self.assertFalse(errors)
        result = tracker.merge(items)[0]
        self.assertEqual(result["published"], ["10.0000/j"])
        self.assertEqual(len(result["publication_evidence"]["10.0000/j"]), 2)
        self.assertNotIn("published", src.biorxiv({"doi": pre, "title": "Test", "published": "NA"}))

    @patch("aidd_sources.time.sleep")
    def test_biorxiv_pages(self, sleep):
        calls = []
        def api(url):
            calls.append(url)
            return {"messages": [{"status": "ok", "total": "2"}], "collection": [
                {"doi": f"10.1101/{len(calls)}", "title": "Test"}]}
        chunks = list(src.pages("biorxiv", "2026-01-01", "2026-01-02", 3, api))
        self.assertTrue(calls[1].endswith("/1/json"))
        self.assertEqual([done for _, _, done in chunks], [False, True])

    def test_crossref_groups(self):
        for source in ["journals", "chemrxiv"]:
            def api(url):
                params = parse_qs(urlparse(url).query)
                self.assertIn("from-pub-date:2026-01-01", params["filter"][0])
                self.assertIn("issn:" if source == "journals" else "prefix:10.26434", params["filter"][0])
                return {"message": {"items": [], "total-results": 0}}
            self.assertEqual(list(src.pages(source, "2026-01-01", "2026-01-02", 1, api)), [([], 0, True)])

    def test_partial(self):
        with patch("papers.pages", return_value=[([], 0, False)]):
            report = tracker.discover("2026-01-01", "2026-01-01", ["journals"], 1, [])
            self.assertTrue(report["warnings"])
            self.assertFalse(report["coverage"]["journals"]["complete"])

    def test_missing_observation(self):
        old = {"papers": [{"doi": "10.0000/a", "version": "2"}], "repositories": []}
        self.assertEqual(tracker.changes(old, tracker.snapshot()), [])

    def test_demo_and_csv(self):
        demo = json.loads(run(self.script, "demo", "--format", "json"))
        self.assertEqual(len(demo["papers"]), 2)
        self.assertIn("release", {e["field"] for e in demo["changes"]})
        self.assertIn("published", {e["field"] for e in demo["changes"]})
        self.assertIn("matched", run(self.script, "demo", "--format", "csv"))
        self.assertIn("'=calc", tracker.export_csv({"papers": [{"title": "=calc"}]}))

    def test_local_io(self):
        with tempfile.TemporaryDirectory() as td:
            a, b, output = [Path(td)/n for n in ("a.txt", "b.txt", "snap.json")]
            a.write_text("Old\n", encoding="utf-8")
            b.write_text("New\n", encoding="utf-8")
            self.assertIn("+New", run(self.script, "diff", a, b))
            run(self.script, "demo", "--save", output)
            run(self.script, "demo", "--save", output, expected=2)
            self.assertIn("Synthetic", run(self.script, "import", output))

    def test_identifiers(self):
        for function, value in [(src.repo, "https://outside.test/owner/repo"),
                                (src.doi, "not a DOI"), (src.valid_url, "https://outside.test/")]:
            self.assertRaises(ValueError, function, value)

    def test_explicit_links_form_groups_without_using_title(self):
        rows = [{"doi": "10.0000/a", "published": ["10.0000/b", "10.0000/c"]},
                {"doi": "10.0000/b", "title": "Same"},
                {"doi": "10.0000/c", "preprints": ["10.0000/a"]},
                {"doi": "10.0000/d", "title": "Same"}]
        self.assertEqual(tracker.linked_records(rows), [["10.0000/a", "10.0000/b", "10.0000/c"]])

    def test_forged_demo_baseline_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            a, b = Path(td) / "a.json", Path(td) / "b.json"
            run(self.script, "demo", "--save", a)
            b.write_text(json.dumps(tracker.snapshot()), encoding="utf-8")
            message = run(self.script, "import", b, "--previous", a, expected=2)
            self.assertIn("synthetic", message)

    def test_release_changes_and_partial_responses(self):
        previous = tracker.snapshot()
        previous["repositories"] = [{"repo":"owner/test", "release":"one"}]
        current = tracker.snapshot()
        current["repositories"] = [{"repo":"owner/test"}]
        self.assertFalse(tracker.changes(previous, current))
        current["repositories"][0]["release"] = "two"
        self.assertEqual(tracker.changes(previous, current)[0]["field"], "release")


if __name__ == "__main__":
    unittest.main()
