"""Data integrity checks for repeatable Zotero imports."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

import build_publications as build


class PublicationImportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (build.ROOT / "publications.bib").read_text()
        cls.config = json.loads((build.ROOT / "publication-overrides.json").read_text())

    def load(self, text=None, config=None):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "export.bib"
            source.write_text(self.source if text is None else text)
            return build.load_publications(source, self.config if config is None else config)

    def test_whole_library_filters_and_preserves_verified_details(self):
        papers, _, _ = self.load()
        self.assertTrue(all(any(build.is_self(a) for a in p["authors"]) for p in papers))
        by_id = {p["id"]: p for p in papers}
        self.assertNotIn("austinStructuredDenoisingDiffusion2021", by_id)
        self.assertEqual(by_id["diamantMMD2026"]["venue"], "NeurIPS")
        self.assertEqual(by_id["schwammleSMFnetRevealsPrinciples2026"]["equal_contributors"], [0, 1])
        self.assertEqual(by_id["schwammleSMFnetRevealsPrinciples2026"]["authors"][0], "Schwämmle, Till")
        self.assertIn("V̇O₂", by_id["khurshidDeepLearnedRepresentations2024"]["title"])

    def test_citekey_change_keeps_correction(self):
        source = self.source.replace("schwammleSMFnetRevealsPrinciples2026", "newZoteroKey")
        papers, _, _ = self.load(source)
        paper = next(p for p in papers if p["id"] == "schwammleSMFnetRevealsPrinciples2026")
        self.assertEqual(paper["doi"], "10.64898/2026.10.30.762954")

    def test_supplement_merges_when_added_to_zotero(self):
        baseline, _, baseline_authored = self.load()
        extra = '''
@misc{zoteroMMD,
 title = {Calibrating Generative Models to Feature Distributions with MMD Finetuning},
 author = {Diamant, Nathaniel L. and Trippe, Brian L.},
 year = {2026},
 publisher = {arXiv},
 doi = {10.48550/arXiv.2606.19496}
}
'''
        papers, _, authored = self.load(self.source + extra)
        self.assertEqual((authored, len(papers)), (baseline_authored + 1, len(baseline)))
        self.assertEqual(next(p for p in papers if p["id"] == "diamantMMD2026")["venue"], "NeurIPS")

    def test_duplicate_work_stops_import(self):
        entries = build.parse_bibtex(self.source)
        paper = next(e for e in entries if e["id"] == "diamantPatientContrastiveLearning2022")
        duplicate = '\n@article{duplicate, title = {Another title}, author = {Diamant, Nathaniel}, year = 2022, doi = {' + paper["doi"] + '}}'
        with self.assertRaisesRegex(ValueError, "Duplicate work"):
            self.load(self.source + duplicate)

    def test_unmatched_correction_stops_import(self):
        config = copy.deepcopy(self.config)
        config["corrections"]["missing"] = {"match_title": "Not in export"}
        with self.assertRaisesRegex(ValueError, "no longer match"):
            self.load(config=config)

    def test_nested_braces_and_escaped_accents(self):
        entry = build.parse_bibtex(r'''@article{x, title = {A {DNA} model}, author = {Schw{\"a}mmle, Till}, year = "2026"}''')[0]
        self.assertEqual(build.plain(entry["title"]), "A DNA model")
        self.assertEqual(build.plain(entry["author"]), "Schwämmle, Till")
        # Some Zotero records escape the accent backslash itself multiple times.
        self.assertEqual(build.plain(r'''Bravo, H{\\\'e}ctor Corrada'''), "Bravo, Héctor Corrada")
        self.assertEqual(build.plain(r'''Eraslan, G{\\"o}kcen'''), "Eraslan, Gökcen")
        with self.assertRaisesRegex(ValueError, "Unsupported BibTeX"):
            build.parse_bibtex('@article{x, title = {A} # {B}}')

    def test_abstract_is_separate_without_losing_or_duplicating_records(self):
        papers, _, _ = self.load()
        rendered = build.render(papers, self.config, cv=True)
        main, abstracts = rendered.split('<h2 class="section">Conference Abstracts</h2>')
        title = "ECG deep learning predicts exercise peak V̇O₂, cardiovascular outcomes, and future death"
        self.assertNotIn(title, main)
        self.assertIn(title, abstracts)
        self.assertEqual(rendered.count('<article class="publication">'), len(papers))
        self.assertNotIn('Conference Abstracts', build.render(papers, self.config))

    def test_talks_preserve_copresenter_and_escape_content(self):
        rendered = build.render_cv_content({"talks": [{
            "title": "A < B", "venue": "Research & discussion", "date": "2026",
            "copresenter": "Henry Smith", "url": "https://example.org/talk"}]})
        self.assertIn("With Henry Smith", rendered)
        self.assertIn("A &lt; B", rendered)
        self.assertIn("Research &amp; discussion", rendered)
        self.assertEqual(build.render_cv_content({}), "")

    def test_committed_bibliography_omits_unrelated_records(self):
        unrelated = '\n@article{privateReading, title = {Unrelated reading}, author = {Other, Person}, year = 2026}\n'
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "library.bib"
            source.write_text(self.source + unrelated)
            snapshot = build.authored_bibtex(source)
            self.assertNotIn("privateReading", snapshot)
            self.assertEqual(len(build.parse_bibtex(snapshot)), len(build.parse_bibtex(self.source)))


if __name__ == "__main__":
    unittest.main()
