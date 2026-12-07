"""Runs script-level scenarios 7-10 of the test plan on SYNTHETIC data and writes tests/results-synthetic.md.
Run from skill root: python tests/run_synthetic_scenarios.py"""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import index_calculator as ic, align_units as au, validation as va

def mk(items, kind="text"):
    return [{"unit_type": kind, "text": t, "code": c, "_kind": kind, "_norm": au.normalise(t), "_code": c, "_seq": str(i + 1)} for i, (t, c) in enumerate(items)]

random.seed(7)
log = []
def rec(name, ok, detail): log.append((name, "PASS" if ok else "FAIL", detail))

# S7 duplicates: identical sentences must be kept, matched in order, not merged
a = mk([("تکرار", "A"), ("تکرار", "B"), ("x1", "C")]); b = mk([("تکرار", "A"), ("تکرار", "B"), ("x1", "C")])
out = au.align(a, b)
rec("S7 duplicates kept and matched in order", len(out) == 3 and all(r["status"] == "common_agree" for r in out), f"{len(out)} rows")

# S8 high agreement: 60 units, 2 disagreements
base = [(f"جمله {i}", random.choice("AABBCEFGH")) for i in range(60)]
c2 = list(base); c2[5] = (c2[5][0], "B" if c2[5][1] != "B" else "A"); c2[40] = (c2[40][0], "A" if c2[40][1] != "A" else "B")
rows = au.align(mk(base), mk(c2)); v = va.analyse(rows)["text"]
rec("S8 high agreement computed", v["kappa_status"] == "computed" and v["percent_agreement"] > 95, f"agree={v['percent_agreement']} kappa={v['kappa']} ({v['kappa_label']})")

# S9 large disagreement: coder 2 random codes
c2 = [(t, random.choice("ABCDEFGH")) for t, _ in base]
rows = au.align(mk(base), mk(c2)); v = va.analyse(rows)["text"]
pats = {r["pattern"] for r in rows if r["status"] == "common_disagree"}
rec("S9 low agreement reported, not hidden", v["kappa_status"] == "computed" and v["kappa"] < 0.4, f"agree={v['percent_agreement']} kappa={v['kappa']} ({v['kappa_label']}); patterns={sorted(pats)[:6]}")

# S10 incomplete data: empty codes, empty texts, tiny table
bad = [{"unit_id": "T1", "unit_type": "text", "code": ""}, {"unit_id": "T2", "unit_type": "text", "code": "Z"},
       {"unit_id": "T2", "unit_type": "figure", "code": "A"}, {"unit_id": "T4", "unit_type": "text", "code": "A", "general_category": "فعال"}]
res, issues = ic.compute(bad)
rec("S10 incomplete rows flagged (5 issues on 4 bad rows)", len(issues) == 5, "; ".join(issues))
rows = au.align(mk([("", "A"), ("", "B")]), mk([("", "A")]))
empties_fuzzy = [r for r in rows if r["match_type"] == "fuzzy-CONFIRM"]
rec("S10 empty texts must not be auto-matched", not empties_fuzzy and not any(r["status"].startswith("common") for r in rows), f"{[(r['status'], r['match_type']) for r in rows]}")
v = va.analyse(au.align(mk([(f"s{i}", "A") for i in range(5)]), mk([(f"s{i}", "A") for i in range(5)])))["text"]
rec("S10 small n: kappa withheld", "not computed" in v["kappa_status"], v["kappa_status"])

with open(os.path.join(os.path.dirname(__file__), "results-synthetic.md"), "w", encoding="utf-8") as f:
    f.write("# Script-level scenario results (synthetic data)\n\nThese check the scripts only. They say nothing about extraction or coding quality on real books.\n\n| check | result | detail |\n|---|---|---|\n")
    for n, r, d in log:
        f.write(f"| {n} | {r} | {d.replace('|','/')} |\n")
for n, r, d in log:
    print(r, n, "-", d)
