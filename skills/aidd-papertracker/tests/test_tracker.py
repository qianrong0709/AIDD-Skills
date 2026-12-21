import json
import subprocess
import sys
import unittest
from pathlib import Path
from urllib.error import HTTPError, URLError

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))
from tracker import audit  # noqa: E402

DOI = "10.5555/aidd-demo-preprint"


class TrackerTests(unittest.TestCase):
    def test_cli_offline_fixture(self):
        output = subprocess.check_output(
            [sys.executable, str(SKILL / "scripts/tracker.py"), "https://doi.org/" + DOI,
             "--fixture", str(SKILL / "references/crossref-demo.json")], text=True)
        result = json.loads(output)
        self.assertEqual(result["mode"], "offline_fixture")
        self.assertEqual(result["publication_link"], "deposited_link_found")
        self.assertEqual(result["relations"][0]["relation"], "is-preprint-of")

    def test_title_matches_are_not_resolved_identities(self):
        response = {"status": "ok", "message": {"items": [
            {"DOI": DOI, "title": ["Test Paper"]},
            {"DOI": "10.5555/different", "title": ["Test Paper Extended"]},
        ]}}
        result = audit("test paper", lambda _: response)
        self.assertEqual([r["match"] for r in result["records"]], ["exact_title_text_only", "candidate"])
        self.assertEqual(result["publication_link"], "unknown")

    def test_missing_relation_not_negative_evidence(self):
        result = audit(DOI, lambda _: {"status": "ok", "message": {"DOI": DOI}})
        self.assertEqual(result["publication_link"], "no_supported_link_in_this_record")
        wrong = audit(DOI, lambda _: {"status": "ok", "message": {"DOI": "10.5555/wrong"}})
        self.assertEqual(wrong["status"], "invalid_provider_response")

    def test_provider_failure_is_distinct_from_doi_not_found(self):
        def missing(url):
            raise HTTPError(url, 404, "Not found", {}, None)

        def unavailable(_):
            raise URLError("Offline")

        self.assertEqual(audit(DOI, missing)["status"], "doi_not_found_in_crossref")
        self.assertEqual(audit(DOI, unavailable)["status"], "provider_unavailable")
        self.assertEqual(audit(DOI, unavailable)["publication_link"], "unknown")

    def test_doi_link_with_tracking_parameters(self):
        url = "https://doi.org/10.5555%2FAIDD-demo-Preprint?utm_source=news#link"
        result = audit(url, lambda _: {"status": "ok", "message": {"DOI": DOI}})
        self.assertEqual(result["status"], "exact_doi")
        self.assertNotIn("utm_source", json.dumps(result))

    def test_self_link_cannot_establish_publication(self):
        self_link = {"is-preprint-of": [{"id-type": "doi", "id": DOI}]}
        result = audit(DOI, lambda _: {"status": "ok", "message": {"DOI": DOI, "relation": self_link}})
        self.assertEqual(result["publication_link"], "no_supported_link_in_this_record")
        self.assertEqual(result["relations"], [])

    def test_title_identity_evidence(self):
        paper = {"title": ["Protein study"], "DOI": DOI, "author": [{"family": "Jones"}],
                 "container-title": ["Test journal"], "published": {"date-parts": [[2026, 1]]}}
        result = audit("Protein study", lambda _: {"status": "ok", "message": {"items": [paper]}})
        candidate = result["records"][0]
        self.assertEqual(candidate["match"], "exact_title_text_only")
        self.assertEqual(candidate["authors"], ["Jones"])
        self.assertEqual(candidate["venue"], "Test journal")
        self.assertEqual(candidate["date"], "2026-01")

    def test_malformed_deposited_doi_is_unverified(self):
        links = {"has-preprint": [{"id-type": "doi", "id": "missing-doi"}]}
        result = audit(DOI, lambda _: {"status": "ok", "message": {"DOI": DOI, "relation": links}})
        self.assertEqual(result["publication_link"], "unknown")
        self.assertEqual(result["status"], "invalid_provider_response")


if __name__ == "__main__":
    unittest.main()
