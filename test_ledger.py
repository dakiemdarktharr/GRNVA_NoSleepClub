import unittest
from dataclasses import replace
from ledger import DEMO, replay


class LedgerTest(unittest.TestCase):
    def test_cycle(self):
        for i, state in enumerate(["new", "open", "pending", "open", "pending", "verified"]):
            self.assertEqual(replay(DEMO[:i]), (state, i))

    def test_retry(self):
        self.assertEqual(replay(DEMO + DEMO), ("verified", 5))

    def test_rejections(self):
        for changes in [dict(actor="B"), dict(evidence=" "), dict(revision=1),
                        dict(uid="a"), dict(action="repair"), dict(actor=" B ")]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                replay(DEMO[:4] + [replace(DEMO[4], **changes)])

    def test_skip_repair(self):
        with self.assertRaises(ValueError):
            replay([DEMO[0], replace(DEMO[4], revision=1)])
