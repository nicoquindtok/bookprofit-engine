import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools" / "editorial_quality"))
import analyze_manuscript as analyzer  # noqa: E402


EN_PROFILE = ROOT / "tools" / "editorial_quality" / "config" / "book-001-en-US.json"
ES_PROFILE = ROOT / "tools" / "editorial_quality" / "config" / "generic-es-practical-nonfiction.json"


class AnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def profile(self, source=EN_PROFILE, *, min_words=10, required=None, allowed=None):
        data = json.loads(source.read_text(encoding="utf-8"))
        data["thresholds"]["minimum_primary_words"] = min_words
        if required is not None:
            data["required_structure"] = required
        if allowed is not None:
            data["analysis"]["allowed_repeated_phrases"] = allowed
        path = self.base / f"profile-{len(list(self.base.glob('profile-*')))}.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def manuscript(self, text, name="sample.md"):
        path = self.base / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_exact_repeated_paragraph_is_detected(self):
        repeated = "This deliberately long paragraph contains enough distinct words to qualify for exact duplicate detection in the controlled editorial sample."
        source = self.manuscript(f"# Chapter 1\n\n{repeated}\n\nAnother bridge paragraph adds useful context and keeps the sample valid.\n\n{repeated}\n")
        result = analyzer.analyze(source, self.profile(required=[{"name": "chapter", "pattern": "^Chapter 1$", "min": 1, "max": 1}]))
        self.assertEqual(len(result["metrics"]["exact_duplicate_paragraphs"]), 1)
        self.assertIn("EXACT_PARAGRAPH_REPETITION", {item["id"] for item in result["signals"]})

    def test_term_saturation_is_detected(self):
        source = self.manuscript("# Chapter 1\n\n" + "Function " * 30 + "keeps the test concrete and deterministic.")
        result = analyzer.analyze(source, self.profile(required=[]))
        self.assertIn("TERM_SATURATION", {item["id"] for item in result["signals"]})

    def test_incomplete_structure_is_critical(self):
        source = self.manuscript("# Introduction\n\nA valid paragraph with enough words for the controlled sample.")
        result = analyzer.analyze(source, self.profile(required=[{"name": "chapter", "pattern": "^Chapter 1$", "min": 1, "max": 1}]))
        matches = [item for item in result["signals"] if item["id"] == "INCOMPLETE_STRUCTURE"]
        self.assertEqual(matches[0]["severity"], "critical")

    def test_empty_and_short_text_are_handled(self):
        empty = analyzer.analyze(self.manuscript("", "empty.md"), self.profile(min_words=10, required=[]))
        short = analyzer.analyze(self.manuscript("# Note\n\nOnly five short words here.", "short.md"), self.profile(min_words=20, required=[]))
        self.assertIn("TEXT_TOO_SHORT", {item["id"] for item in empty["signals"]})
        self.assertIn("TEXT_TOO_SHORT", {item["id"] for item in short["signals"]})

    def test_english_and_spanish_readability_profiles(self):
        en = analyzer.analyze(self.manuscript("# Chapter 1\n\nThe cup is clean. The table is ready for dinner.", "en.md"), self.profile(required=[]))
        es_config = self.profile(ES_PROFILE, required=[])
        es = analyzer.analyze(self.manuscript("# Capítulo 1\n\nLa taza está limpia. La mesa está lista para la cena.\n\n# Capítulo 2\n\nLa ropa está lista para mañana.", "es.md"), es_config)
        self.assertIn("Flesch", en["metrics"]["readability"]["indicator"])
        self.assertIn("Fernandez-Huerta", es["metrics"]["readability"]["indicator"])
        self.assertGreater(es["metrics"]["chapter_words"]["Capítulo 1"], 0)
        self.assertGreater(es["metrics"]["chapter_words"]["Capítulo 2"], 0)

    def test_allowed_legitimate_ngram_is_not_reported(self):
        phrase = "the functional home loop"
        text = "# Chapter 1\n\n" + ". ".join([phrase] * 8) + "."
        result = analyzer.analyze(self.manuscript(text), self.profile(required=[], allowed=[phrase]))
        self.assertEqual(result["metrics"]["repeated_ngrams"], [])

    def test_reference_and_glossary_regions_are_excluded_from_primary_repetition(self):
        repeated = "This long bibliographic annotation repeats by design and should stay outside narrative duplicate checks entirely."
        text = f"# Chapter 1\n\nA narrative paragraph carries the main useful content for readers.\n\n# References and Safety Resources\n\n{repeated}\n\n{repeated}\n\n## Quick index by situation\n\nA short index item.\n\n## Method glossary\n\n{repeated}\n"
        result = analyzer.analyze(self.manuscript(text), self.profile(required=[]))
        self.assertEqual(result["metrics"]["exact_duplicate_paragraphs"], [])
        self.assertGreater(result["scope"]["content_type_words"]["references"], 0)
        self.assertGreater(result["scope"]["content_type_words"]["index"], 0)
        self.assertGreater(result["scope"]["content_type_words"]["glossary"], 0)

    def test_genre_threshold_configuration_changes_signal(self):
        source = self.manuscript("# Chapter 1\n\n" + "Capacity " * 12 + "is measured in this artificial sample.")
        strict = json.loads(EN_PROFILE.read_text(encoding="utf-8"))
        lenient = copy.deepcopy(strict)
        strict["required_structure"] = []
        lenient["required_structure"] = []
        strict["thresholds"]["minimum_primary_words"] = 1
        lenient["thresholds"]["minimum_primary_words"] = 1
        next(item for item in strict["tracked_terms"] if item["term"] == "capacity")["max_per_1000"] = 1
        next(item for item in lenient["tracked_terms"] if item["term"] == "capacity")["max_per_1000"] = 1000
        strict_path = self.base / "strict.json"
        lenient_path = self.base / "lenient.json"
        strict_path.write_text(json.dumps(strict), encoding="utf-8")
        lenient_path.write_text(json.dumps(lenient), encoding="utf-8")
        self.assertGreater(len([x for x in analyzer.analyze(source, strict_path)["signals"] if x["id"] == "TERM_SATURATION"]), len([x for x in analyzer.analyze(source, lenient_path)["signals"] if x["id"] == "TERM_SATURATION"]))

    def test_missing_input_returns_controlled_cli_error(self):
        code = analyzer.main(["--input", str(self.base / "missing.md"), "--config", str(EN_PROFILE)])
        self.assertEqual(code, 2)

    def test_result_is_reproducible_for_same_inputs(self):
        source = self.manuscript("# Chapter 1\n\nA stable sample produces the same structured result on every run.")
        profile = self.profile(required=[])
        first = analyzer.analyze(source, profile)
        second = analyzer.analyze(source, profile)
        self.assertEqual(first, second)
        self.assertEqual(first["reproducibility_hash"], second["reproducibility_hash"])

    def test_terminology_variant_is_flagged(self):
        source = self.manuscript("# Chapter 1\n\nThe team calls this Maintenance Mode even though the configured name is different.")
        result = analyzer.analyze(source, self.profile(required=[]))
        self.assertIn("TERMINOLOGY_INCONSISTENCY", {item["id"] for item in result["signals"]})

    def test_reference_and_link_inconsistencies_are_reported(self):
        text = "# Chapter 1\n\nUse the [local note](notes.md) for this controlled example.\n\n# References and Safety Resources\n\nhttps://example https://example\n"
        result = analyzer.analyze(self.manuscript(text), self.profile(required=[]))
        references = result["metrics"]["references"]
        self.assertEqual(references["duplicate_urls"]["https://example"], 2)
        self.assertIn("https://example", references["possibly_malformed_urls"])
        self.assertIn("notes.md", references["relative_or_unrecognized_markdown_targets"])

    def test_ngrams_do_not_cross_paragraph_boundaries(self):
        text = "# Chapter 1\n\nalpha beta\n\ngamma delta\n\nalpha beta\n\ngamma delta\n\nalpha beta\n\ngamma delta\n\nalpha beta\n\ngamma delta\n\nalpha beta\n\ngamma delta\n"
        profile = json.loads(EN_PROFILE.read_text(encoding="utf-8"))
        profile["required_structure"] = []
        profile["thresholds"]["minimum_primary_words"] = 1
        profile["thresholds"]["ngram_min_count"] = 2
        path = self.base / "boundary-profile.json"
        path.write_text(json.dumps(profile), encoding="utf-8")
        result = analyzer.analyze(self.manuscript(text), path)
        self.assertNotIn("alpha beta gamma delta", {item["ngram"] for item in result["metrics"]["repeated_ngrams"]})

    def test_similarity_respects_configured_primary_content_types(self):
        paragraph = "Choose one practical action for the room and record the clear place where you can safely resume the work later today."
        text = f"# Chapter 1\n\n## Exercise: first\n\n{paragraph}\n\n# Chapter 2\n\n## Exercise: second\n\n{paragraph} with one small change.\n"
        profile = json.loads(EN_PROFILE.read_text(encoding="utf-8"))
        profile["required_structure"] = []
        profile["analysis"]["primary_content_types"] = ["exercise"]
        profile["thresholds"]["minimum_primary_words"] = 1
        profile["thresholds"]["similarity_min_words"] = 10
        path = self.base / "exercise-profile.json"
        path.write_text(json.dumps(profile), encoding="utf-8")
        result = analyzer.analyze(self.manuscript(text), path)
        self.assertEqual(len(result["metrics"]["similar_paragraphs"]), 1)

    def test_invalid_output_path_returns_controlled_cli_error(self):
        source = self.manuscript("# Chapter 1\n\nA controlled output error sample.")
        code = analyzer.main(["--input", str(source), "--config", str(self.profile(required=[])), "--output-json", str(self.base)])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
