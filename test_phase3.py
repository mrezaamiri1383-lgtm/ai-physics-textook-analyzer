"""Tests for build_final_table.py and export_formats.py on SYNTHETIC data."""
import csv, os, sys, tempfile, unittest, subprocess
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_final_table as bf
from align_units import normalise


def L(items, kind="text"):
    return [{"unit_type": kind, "text": t, "code": c, "reason": "r", "_kind": kind, "_norm": normalise(t), "_code": c, "_seq": str(i + 1)}
            for i, (t, c) in enumerate(items)]


class FinalTableTests(unittest.TestCase):
    def setUp(self):
        self.base = L([("s1", ""), ("s2", ""), ("s3", ""), ("s4", ""), ("s5", "")])
        self.c1 = L([("s1", "A"), ("s2", "H"), ("s4", "C"), ("extra1", "B")])
        self.c2 = L([("s1", "A"), ("s2", "D"), ("s5", "E"), ("extra2", "A")])

    def rows(self, mode="strict", props=None):
        out, team = bf.build(self.base, self.c1, self.c2, mode, props or {})
        return {r["text"]: r for r in out}, team

    def test_rules_1_to_4(self):
        r, team = self.rows()
        self.assertEqual(r["s1"]["adjudicator_justification"], "توافق کامل")   # rule 1
        self.assertEqual(r["s1"]["final_code"], "A")
        self.assertEqual(r["s2"]["pattern"], "P1 H-vs-D/A")                       # rule 2, pending
        self.assertEqual(r["s2"]["status"], "pending")
        self.assertEqual(r["s3"]["pattern"], "missed-by-both")                    # rule 3
        self.assertEqual(r["s4"]["pattern"], "base-row-in-one-coder-only")        # gap case
        self.assertEqual(len(team), 2)                                            # rule 4
        self.assertTrue(all("EXCLUDED" in t["action"] for t in team))

    def test_extended_mode_keeps_team_rows_for_review(self):
        _, team = self.rows("extended")
        self.assertTrue(all("HUMAN REVIEW" in t["action"] for t in team))

    def test_proposals_fill_and_never_final(self):
        props = {("text", "2"): {"code": "d", "reason": "answer follows", "justification": "j"},
                 ("text", "3"): {"code": "A", "reason": "fact", "justification": ""}}
        r, _ = self.rows(props=props)
        self.assertEqual(r["s2"]["final_code"], "D")
        self.assertEqual(r["s2"]["final_category"], "غیرفعال")
        self.assertEqual(r["s2"]["decision_source"], "AI proposal")
        self.assertEqual(r["s3"]["adjudicator_justification"], "تحلیل توسط داور")
        self.assertTrue(all(x["human_final_code"] == "" for x in r.values()))
        self.assertEqual(r["s2"]["status"], "proposed")


class ExportTests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "t.csv")
            with open(p, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.writer(f); w.writerow(["row", "text"]); w.writerow(["1", "جمله، با ویرگول و «نقل»"]); w.writerow(["2", ""])
            r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "export_formats.py"), p,
                                "--json", os.path.join(d, "o.json"), "--xlsx", os.path.join(d, "o.xlsx")], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("verified", r.stdout)


if __name__ == "__main__":
    unittest.main()
