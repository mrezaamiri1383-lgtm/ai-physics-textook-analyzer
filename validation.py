#!/usr/bin/env python3
"""Agreement statistics from the output of align_units.py.

Usage: python validation.py aligned.csv [--min-n 30] [--exclude-fuzzy] [--json]
Percent agreement and Cohen's kappa are computed per unit type on aligned units only.
Kappa is withheld ("not computed") when preconditions fail; never estimated.
Landis & Koch (1977) labels are used as named in CAP-paper 8.1.
Agreement is consistency, not validity. Two AI runs are not independent human coders.
"""
import argparse, csv, json
from collections import Counter


def landis_koch(k):
    if k < 0: return "poor"
    if k <= 0.20: return "slight"
    if k <= 0.40: return "fair"
    if k <= 0.60: return "moderate"
    if k <= 0.80: return "substantial"
    return "almost perfect"


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    c1, c2 = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum((c1[l] / n) * (c2[l] / n) for l in set(c1) | set(c2))
    if pe == 1:
        return po, pe, None
    return po, pe, (po - pe) / (1 - pe)


def analyse(rows, min_n=30, exclude_fuzzy=False):
    res = {}
    for kind in ("text", "image", "question"):
        sub = [r for r in rows if r["unit_type"] == kind]
        aligned = [r for r in sub if r["status"] in ("common_agree", "common_disagree")]
        fuzzy = sum(r["match_type"] == "fuzzy-CONFIRM" for r in aligned)
        if exclude_fuzzy:
            aligned = [r for r in aligned if r["match_type"] != "fuzzy-CONFIRM"]
        only1 = sum(r["status"] == "only_coder1" for r in sub)
        only2 = sum(r["status"] == "only_coder2" for r in sub)
        d = {"aligned_n": len(aligned), "only_coder1": only1, "only_coder2": only2,
             "fuzzy_matches_in_aligned": fuzzy, "percent_agreement": None, "kappa": None,
             "kappa_label": None, "kappa_status": "", "warnings": []}
        if aligned:
            pairs = [(r["code_c1"], r["code_c2"]) for r in aligned]
            po, pe, k = kappa(pairs)
            d["percent_agreement"] = round(100 * po, 2)
            if len(aligned) < min_n:
                d["kappa_status"] = f"not computed: aligned n={len(aligned)} < {min_n}"
            elif k is None:
                d["kappa_status"] = "not computed: only one code used (expected agreement = 1)"
            else:
                d["kappa"], d["kappa_label"] = round(k, 4), landis_koch(k)
                d["kappa_status"] = "computed"
                top = max(Counter(x for p in pairs for x in p).values()) / (2 * len(pairs))
                if top > 0.8:
                    d["warnings"].append("one code exceeds 80% of assignments: kappa may be depressed despite high agreement")
        else:
            d["kappa_status"] = "not computed: no aligned units"
        if fuzzy and not exclude_fuzzy:
            d["warnings"].append(f"{fuzzy} fuzzy match(es) unconfirmed by a human")
        res[kind] = d
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("aligned_csv")
    ap.add_argument("--min-n", type=int, default=30)
    ap.add_argument("--exclude-fuzzy", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.aligned_csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    res = analyse(rows, a.min_n, a.exclude_fuzzy)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2)); return
    print("| unit_type | aligned n | only C1 | only C2 | % agreement | kappa | label | status |")
    print("|---|---|---|---|---|---|---|---|")
    for k, d in res.items():
        print(f"| {k} | {d['aligned_n']} | {d['only_coder1']} | {d['only_coder2']} | {d['percent_agreement']} | {d['kappa']} | {d['kappa_label']} | {d['kappa_status']} |")
    for k, d in res.items():
        for w in d["warnings"]:
            print(f"WARNING [{k}]: {w}")
    print("NOTE: agreement shows consistency, not validity; AI-vs-AI agreement is not human inter-rater reliability.")


if __name__ == "__main__":
    main()
