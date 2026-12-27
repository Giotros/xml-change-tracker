import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from history_diff import diff_snapshots


class HistoryDiffTest(unittest.TestCase):
    def test_changed_product_reports_deltas(self):
        before = {"A": {"price": 14.90, "stock": 37}}
        after = {"A": {"price": 13.50, "stock": 12}}
        result = diff_snapshots(before, after)
        self.assertEqual(result["changed"],
                         [{"code": "A", "price_delta": -1.40, "stock_delta": -25}])

    def test_unchanged_product_is_quiet(self):
        snap = {"A": {"price": 1.0, "stock": 2}}
        self.assertEqual(diff_snapshots(snap, dict(snap))["changed"], [])

    def test_added_and_removed(self):
        before = {"A": {"price": 1.0, "stock": 2}}
        after = {"B": {"price": 3.0, "stock": 4}}
        result = diff_snapshots(before, after)
        self.assertEqual(result["added"], ["B"])
        self.assertEqual(result["removed"], ["A"])


if __name__ == "__main__":
    unittest.main()
