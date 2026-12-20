import unittest
from datetime import date
from access_review.review import review


class ReviewTests(unittest.TestCase):
    today = date(2026, 6, 1)
    row = dict(account="A", enabled="true", privileged="false", owner="Ops",
               last_login="2026-03-03", expires="")

    def test_threshold(self):
        self.assertEqual(review([self.row], self.today)[0]["reasons"], ["inactive for 90 days"])
        self.assertFalse(review([self.row], self.today, 91))

    def test_expiry(self):
        row = dict(self.row, expires="2026-06-01")
        self.assertEqual(review([row], self.today)[0]["priority"], "high")

    def test_disabled(self):
        row = dict(self.row, enabled="false", privileged="true")
        self.assertEqual(review([row], self.today)[0]["priority"], "routine")

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            review([self.row, dict(self.row, account="a")], self.today)

    def test_unknown(self):
        result = review([dict(self.row, last_login="")], self.today)
        self.assertEqual(result[0]["reasons"], ["unknown login history"])
