import unittest
from prompt_lab.benchmark import CASES as FIXTURES, prompt, score

CASES = [dict(id=c["id"], label=c["label"], signal=c["signal"]) for c in FIXTURES]


class PromptTests(unittest.TestCase):
    def test_blind(self):
        self.assertNotIn('"label":', prompt(True))
        self.assertNotEqual(prompt(True), prompt(False))

    def test_order(self):
        self.assertEqual(score(CASES[::-1])["exact"], len(CASES))

    def test_missing_or_duplicate(self):
        for rows in (CASES[:-1], CASES + CASES[:1]):
            with self.assertRaises(ValueError):
                score(rows)

    def test_missed(self):
        rows = [dict(CASES[0], label="routine")] + CASES[1:]
        self.assertEqual(score(rows)["missed"], ["A"])
