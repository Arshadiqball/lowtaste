import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tasteset

class TasteSetTests(unittest.TestCase):
    def test_accepted_output_scores_one(self):
        store = {}
        tasteset.accept(store, "summary", "Keep it short.")
        self.assertEqual(tasteset.score(store, "summary", "Keep it short."), 1.0)

    def test_new_wording_scores_zero(self):
        store = {}
        tasteset.accept(store, "summary", "Keep it short.")
        self.assertEqual(tasteset.score(store, "summary", "A longer summary."), 0.0)

    def test_unknown_task_raises(self):
        with self.assertRaises(KeyError):
            tasteset.score({}, "summary", "x")

    def test_duplicate_accept_is_stored_once(self):
        store = {}
        tasteset.accept(store, "summary", "Keep it short.")
        tasteset.accept(store, "summary", "Keep it short.")
        self.assertEqual(len(store["summary"]), 1)

if __name__ == "__main__":
    unittest.main()
