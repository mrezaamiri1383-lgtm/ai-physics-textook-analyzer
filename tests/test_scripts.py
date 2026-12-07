"""Unit tests on SYNTHETIC data only. Run: python -m unittest discover -s tests (from skill root, with scripts/ on path)."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import index_calculator as ic, align_units as au, validation as va


def rows(kind, codes):
    return [{"unit_id": f"{kind[0]}{i}", "unit_type": kind, "code": c, "text": f"{kind} sentence {i}"} for i, c in enumerate(codes)]


class IndexTests(unittest.TestCase):
    def test_text_index_and_excluded_neutral(self):
        r = rows("text", list("AABBEFGHII") + ["J"])  # active 4, passive 4, neutral 3
        res, issues = ic.compute(r)
        self.assertEqual(res["text"]["index"], 1.0)
        self.assertEqual(res["text"]["neutral_or_excluded"], 3)
        self.assertEqual(issues, [])

    def test_bands(self):
        self.assertIn("highly passive", ic.band("text", 0.39)[0])
        self.assertIn("active", ic.band("text", 0.4)[0])
        self.assertIn("active", ic.band("text", 1.5)[0])
        self.assertIn("conflict", ic.band("text", 1.51)[0])

    def test_zero_denominator_is_undefined(self):
        res, _ = ic.compute(rows("image", ["B", "B", "C"]))
        self.assertIsNone(res["image"]["index"])
        self.assertIn("no passive", res["image"]["undefined_reason"])
        res, _ = ic.compute([])
        self.assertIn("no units", res["question"]["undefined_reason"])

    def test_question_X_excluded_and_warned(self):
        res, _ = ic.compute(rows("question", ["A", "C", "X"]))
        self.assertEqual(res["question"]["index"], 1.0)
        self.assertTrue(any("X" in w for w in res["question"]["warnings"]))

    def test_invalid_code_and_category_mismatch(self):
        r = rows("image", ["A", "E"]); r[0]["general_category"] = "فعال"
        _, issues = ic.compute(r)
        self.assertEqual(len(issues), 2)

    def test_persian_type_alias(self):
        r = [{"unit_type": "متن", "code": "A"}, {"unit_type": "متن", "code": "E"}]
        res, _ = ic.compute(r)
        self.assertEqual(res["text"]["index"], 1.0)


class AlignTests(unittest.TestCase):
    def mk(self, items):
        return [{"unit_type": "text", "text": t, "code": c, "_kind": "text", "_norm": au.normalise(t), "_code": c, "_seq": str(i + 1)} for i, (t, c) in enumerate(items)]

    def test_exact_disagree_only_and_pattern(self):
        a = self.mk([("s1", "A"), ("s2", "H"), ("s3", "C")])
        b = self.mk([("s1", "A"), ("s2", "D"), ("s4", "B")])
        out = au.align(a, b)
        st = {r["text_c1"] or r["text_c2"]: r for r in out}
        self.assertEqual(st["s1"]["status"], "common_agree")
        self.assertEqual(st["s2"]["pattern"], "P1 H-vs-D/A")
        self.assertEqual(st["s3"]["status"], "only_coder1")
        self.assertEqual(st["s4"]["status"], "only_coder2")

    def test_duplicates_matched_in_order(self):
        a = self.mk([("same", "A"), ("same", "B")]); b = self.mk([("same", "A"), ("same", "B")])
        self.assertTrue(all(r["status"] == "common_agree" for r in au.align(a, b)))

    def test_arabic_persian_letters_normalised(self):
        a = self.mk([("كتاب", "A")]); b = self.mk([("کتاب", "A")])
        self.assertEqual(au.align(a, b)[0]["match_type"], "exact")

    def test_empty_text_never_matched(self):
        a = self.mk([("", "A")]); b = self.mk([("", "A")])
        out = au.align(a, b)
        self.assertTrue(all(r["status"].startswith("only") for r in out))

    def test_fuzzy_flagged(self):
        a = self.mk([("the quick brown fox jumps over the lazy dog", "A")])
        b = self.mk([("the quick brown fox jumps over the lazy dog.", "A")])
        self.assertEqual(au.align(a, b)[0]["match_type"], "fuzzy-CONFIRM")


class ValidationTests(unittest.TestCase):
    def aligned(self, yy, yn, ny, nn):
        pairs = ["AA"] * yy + ["AB"] * yn + ["BA"] * ny + ["BB"] * nn
        return [{"unit_type": "text", "code_c1": p[0], "code_c2": p[1], "match_type": "exact",
                 "status": "common_agree" if p[0] == p[1] else "common_disagree"} for p in pairs]

    def test_kappa_textbook_example(self):  # 20/5/10/15 -> po .7, pe .5, kappa .4
        d = va.analyse(self.aligned(20, 5, 10, 15))["text"]
        self.assertEqual(d["percent_agreement"], 70.0)
        self.assertAlmostEqual(d["kappa"], 0.4, places=4)
        self.assertEqual(d["kappa_label"], "fair")

    def test_withheld_when_small_or_single_code(self):
        self.assertIn("not computed", va.analyse(self.aligned(5, 1, 1, 3))["text"]["kappa_status"])
        self.assertIsNone(va.analyse(self.aligned(40, 0, 0, 0))["text"]["kappa"])
        self.assertIn("one code", va.analyse(self.aligned(40, 0, 0, 0))["text"]["kappa_status"])

    def test_empty_type_not_computed(self):
        self.assertIn("no aligned", va.analyse([])["image"]["kappa_status"])


if __name__ == "__main__":
    unittest.main()
