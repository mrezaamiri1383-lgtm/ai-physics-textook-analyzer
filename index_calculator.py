#!/usr/bin/env python3
"""Compute Romey engagement indices from a coding CSV.

Usage: python index_calculator.py coding.csv [--code-col code] [--type-col unit_type] [--json]
Formulas [CAP-paper 5.2; L2 pp.5-7]:
  text     = (E+F+G+H)/(A+B+C+D)   (I, J excluded)
  image    = B/A                   (C, D excluded)
  question = (C+D)/(A+B)           (X excluded)
Never prints infinity: a zero denominator gives "undefined".
"""
import argparse, csv, json, sys

TYPE_ALIASES = {
    "text": "text", "متن": "text",
    "image": "image", "تصویر": "image",
    "question": "question", "سوال": "question", "سؤال": "question",
    "سوال/فعالیت": "question", "سؤال/فعالیت": "question", "activity": "question",
}
VALID = {"text": set("ABCDEFGHIJ"), "image": set("ABCD"), "question": set("ABCDX")}
ACTIVE = {"text": set("EFGH"), "image": {"B"}, "question": set("CD")}
PASSIVE = {"text": set("ABCD"), "image": {"A"}, "question": set("AB")}
NEUTRAL = {"text": set("IJ"), "image": set("CD"), "question": set("X")}
CATEGORY_OF = {
    "text": {**{c: "passive" for c in "ABCD"}, **{c: "active" for c in "EFGH"}, **{c: "neutral" for c in "IJ"}},
    "image": {"A": "passive", "B": "active", "C": "neutral", "D": "neutral"},
    "question": {"A": "passive", "B": "passive", "C": "active", "D": "active", "X": "unclear"},
}
CAT_NORM = {"غیرفعال": "passive", "فعال": "active", "خنثی": "neutral", "نامشخص": "unclear",
            "passive": "passive", "active": "active", "neutral": "neutral", "unclear": "unclear"}
SMALL_N = 5


def norm_type(v):
    return TYPE_ALIASES.get((v or "").strip().lower())


def ratio(a, p):
    if p == 0:
        return None, ("undefined (no units)" if a == 0 else "undefined (no passive units; ratio not computable)")
    return a / p, None


def band(kind, value):
    if value is None:
        return "undefined", "-"
    src = "[CAP-paper 5.2]" if kind == "text" else "[L3 only, provisional]"
    if value < 0.4:
        return "below 0.4: highly passive / banking profile", src
    if value <= 1.5:
        return "0.4-1.5: active, student-centred", src
    return "above 1.5: sources conflict (open-issues #1); no verdict", "[conflict]"


def compute(rows, code_col="code", type_col="unit_type", cat_col="general_category"):
    counts = {k: {} for k in VALID}
    issues, seen_ids = [], set()
    for i, r in enumerate(rows, start=2):  # header is line 1
        uid = (r.get("unit_id") or "").strip()
        if uid:
            if uid in seen_ids:
                issues.append(f"line {i}: duplicate unit_id {uid}")
            seen_ids.add(uid)
        kind = norm_type(r.get(type_col))
        code = (r.get(code_col) or "").strip().upper()
        if kind is None:
            issues.append(f"line {i}: unknown unit_type '{r.get(type_col)}'")
            continue
        if code not in VALID[kind]:
            issues.append(f"line {i}: code '{code}' invalid for {kind}")
            continue
        cat = CAT_NORM.get((r.get(cat_col) or "").strip())
        if cat and cat != CATEGORY_OF[kind][code]:
            issues.append(f"line {i}: category '{cat}' does not match {kind} code {code}")
        counts[kind][code] = counts[kind].get(code, 0) + 1
    out = {}
    for kind in VALID:
        c = counts[kind]
        a = sum(v for k, v in c.items() if k in ACTIVE[kind])
        p = sum(v for k, v in c.items() if k in PASSIVE[kind])
        n = sum(v for k, v in c.items() if k in NEUTRAL[kind])
        val, why = ratio(a, p)
        b, src = band(kind, val)
        warn = []
        if 0 < p < SMALL_N:
            warn.append(f"small denominator ({p} < {SMALL_N})")
        if kind == "question" and c.get("X"):
            warn.append(f"{c['X']} unit(s) coded X (excluded; human review required)")
        out[kind] = {"counts_by_code": dict(sorted(c.items())), "active": a, "passive": p,
                     "neutral_or_excluded": n, "index": None if val is None else round(val, 4),
                     "undefined_reason": why, "band": b, "band_source": src, "warnings": warn,
                     "total_coded": sum(c.values())}
    return out, issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--code-col", default="code")
    ap.add_argument("--type-col", default="unit_type")
    ap.add_argument("--cat-col", default="general_category")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.csv_path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    res, issues = compute(rows, a.code_col, a.type_col, a.cat_col)
    if a.json:
        print(json.dumps({"indices": res, "qc_issues": issues}, ensure_ascii=False, indent=2))
    else:
        print("| section | active | passive | excluded | index | band | source |")
        print("|---|---|---|---|---|---|---|")
        for k, v in res.items():
            idx = v["index"] if v["index"] is not None else v["undefined_reason"]
            print(f"| {k} | {v['active']} | {v['passive']} | {v['neutral_or_excluded']} | {idx} | {v['band']} | {v['band_source']} |")
        for k, v in res.items():
            for w in v["warnings"]:
                print(f"WARNING [{k}]: {w}")
        for s in issues:
            print(f"QC: {s}")
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
