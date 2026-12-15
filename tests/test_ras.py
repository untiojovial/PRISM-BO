"""The Elsevier version of the manuscript meets the journal's formal requirements."""

import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ras_make", ROOT / "paper" / "ras" / "make.py")
make = importlib.util.module_from_spec(spec)
spec.loader.exec_module(make)


class ElsevierVersion(unittest.TestCase):
    def setUp(self):
        self.source = make.SOURCE.read_text()
        self.text = make.build(self.source)

    def test_highlights_and_keywords(self):
        self.assertTrue(3 <= len(make.HIGHLIGHTS) <= 5)
        self.assertTrue(all(len(h) <= 85 for h in make.HIGHLIGHTS))
        self.assertTrue(1 <= len(make.KEYWORDS) <= 7)
        self.assertFalse(any(re.search(r"\b(and|of)\b", k) for k in make.KEYWORDS))

    def test_abstract_within_250_words(self):
        abstract = make.abstract(self.source)
        words = re.sub(r"\\[a-zA-Z]+\{\}|\\begin\{abstract\}|\\end\{abstract\}", " ", abstract).split()
        self.assertLessEqual(len(words), 250)

    def test_declarations_and_body(self):
        for section in ("Declaration of competing interest", "Funding", "Data availability",
                        "CRediT authorship contribution statement",
                        "Declaration of generative AI and AI-assisted technologies"):
            self.assertIn(section, self.text)
        self.assertIn("Software and AI assistance", self.text)  # AI use in the research, in the methods
        self.assertNotIn("IEEE", re.sub(r"IEEE (Transactions|Conference|policy)", "", self.text.split("\\begin{document}")[1]))
        self.assertEqual(self.text.count(r"\resizebox{\linewidth}{!}{"), 2)
        self.assertIn(r"\section{Study 2: a prospective test of the geometric loss}", self.text)


if __name__ == "__main__":
    unittest.main()
