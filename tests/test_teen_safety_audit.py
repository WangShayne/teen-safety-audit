import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from teen_safety_audit import checklist, render_score, score

class TestChecklist(unittest.TestCase):
    def test_age_band_cap(self):
        self.assertIn("90 minutes", checklist("13-15", ["snapchat"]))
        self.assertIn("60 minutes", checklist("10-12", ["youtube"]))
    def test_platform_note_and_keys(self):
        text = checklist("13-15", ["tiktok"])
        self.assertIn("Family Pairing", text)
        self.assertIn("[tiktok.private_account]", text)
    def test_bad_inputs(self):
        with self.assertRaises(ValueError): checklist("7-9", ["tiktok"])
        with self.assertRaises(ValueError): checklist("13-15", ["myspace"])

class TestScore(unittest.TestCase):
    def test_gaps_sorted_high_first(self):
        r = score({"snapchat.daily_limit": False,
                   "snapchat.location_off": False,
                   "snapchat.private_account": True})
        self.assertEqual((r["done"], r["total"], r["percent"]), (1, 3, 33))
        self.assertEqual(r["gaps"][0]["key"], "snapchat.location_off")
    def test_invalid_keys_reported_not_counted(self):
        r = score({"bogus.key": True, "tiktok.private_account": True})
        self.assertEqual(r["invalid_keys"], ["bogus.key"])
        self.assertEqual(r["total"], 1)
    def test_all_done(self):
        text = render_score(score({"tiktok.private_account": True}))
        self.assertIn("No gaps", text)

if __name__ == "__main__":
    unittest.main()
