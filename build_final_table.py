#!/usr/bin/env python3
"""Mechanical part of CAP Phase 3: build the final adjudication table skeleton.

Usage:
  python build_final_table.py base.csv coder1.csv coder2.csv -o final.csv --mode strict|extended
         [--proposals proposals.csv] [--excluded excluded_or_review.csv]

base.csv, coder CSVs: columns unit_type, text, (code, reason, seq_no for coders).
proposals.csv (written from the AI adjudicator's reasoning, never invented by this script):
  unit_type, base_seq, code, reason, justification
  base_seq = row key printed in the 'row' column of the skeleton (seq_no of the base row, or its
  line position when seq_no is missing).

Rules [CAP-paper 6.1; L3 p.7]:
  1 in both coders, same code      -> coder1 code, justification "توافق کامل"
  2 in both coders, codes differ   -> needs reasoned judgment (proposal), else PENDING
  3 in base, in neither coder      -> adjudicator codes it ("تحلیل توسط داور"), else PENDING
  4 in a coder, not in base        -> strict: excluded as team error; extended: listed for human review
Sources are silent on a base row found in only ONE coder (open-issues #14): treated as a discrepancy
needing a proposal, in both modes.
Nothing is final until the human_final_code column is filled (status stays 'proposed').
"""
import argparse, csv, sys
from align_units import load, align
import index_calculator as ic

FA = {"passive": "غیرفعال", "active": "فعال", "neutral": "خنثی", "unclear": "نامشخص"}
COLS = ["row", "text", "unit_type", "final_category", "final_code", "reason", "adjudicator_justification",
        "coder1_code", "coder2_code", "pattern", "decision_source", "status", "human_review",
        "human_final_code", "mode"]


def read_proposals(path):
    d = {}
    if path:
        with open(path, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                d[(ic.norm_type(r["unit_type"]), str(r["base_seq"]).strip())] = r
    return d


def side(base, coder):
    """map (kind, base_seq) -> coder row dict; plus coder rows absent from base"""
    res = align(base, coder)
    hit, extra = {}, []
    for r in res:
        if r["status"] in ("common_agree", "common_disagree"):
            hit[(r["unit_type"], r["seq_c1"])] = r
        elif r["status"] == "only_coder2":
            extra.append(r)
    return hit, extra


def build(base, c1, c2, mode="strict", proposals=None):
    proposals = proposals or {}
    h1, x1 = side(base, c1)
    h2, x2 = side(base, c2)
    out = []
    for b in base:
        kind, key = b["_kind"], b["_seq"]
        a1, a2 = h1.get((kind, key)), h2.get((kind, key))
        code1 = a1["code_c2"] if a1 else ""
        code2 = a2["code_c2"] if a2 else ""
        reason1 = a1["reason_c2"] if a1 else ""
        row = dict(row=key, text=b.get("text", ""), unit_type=kind, reason="", coder1_code=code1, coder2_code=code2,
                   pattern="", human_review="N", human_final_code="", mode=mode, final_code="", final_category="",
                   adjudicator_justification="", decision_source="", status="pending")
        prop = proposals.get((kind, key))
        if a1 and a2 and code1 == code2:
            row.update(final_code=code1, reason=reason1, adjudicator_justification="توافق کامل",
                       decision_source="agreement", status="proposed")
        elif a1 and a2:  # discrepancy
            row["pattern"] = au_pattern(kind, code1, code2)
            row["human_review"] = "Y"
        elif a1 or a2:   # one coder only (sources silent)
            row["pattern"] = "base-row-in-one-coder-only"
            row["human_review"] = "Y"
        else:            # neither
            row["pattern"] = "missed-by-both"
        if row["status"] == "pending" and prop:
            just = prop.get("justification", "")
            if row["pattern"] == "missed-by-both" and not just:
                just = "تحلیل توسط داور"
            row.update(final_code=prop["code"].strip().upper(), reason=prop.get("reason", ""),
                       adjudicator_justification=just, decision_source="AI proposal", status="proposed",
                       human_review="Y")
        elif row["status"] == "pending":
            row["adjudicator_justification"] = "PENDING_AI_PROPOSAL"
        if row["final_code"] and kind in ic.CATEGORY_OF and row["final_code"] in ic.CATEGORY_OF[kind]:
            row["final_category"] = FA[ic.CATEGORY_OF[kind][row["final_code"]]]
        out.append(row)
    team_only = []
    # coder rows absent from the base table (side() was called as base vs coder)
    for who, ex in (("coder1", x1), ("coder2", x2)):
        for r in ex:
            team_only.append(dict(coder=who, unit_type=r["unit_type"], seq=r["seq_c2"], text=r["text_c2"], code=r["code_c2"],
                                  action="EXCLUDED: team error [CAP rule 4]" if mode == "strict"
                                  else "HUMAN REVIEW: not in AI-made base table [EXT]"))
    return out, team_only


def au_pattern(kind, c1, c2):
    from align_units import pattern
    return pattern(kind, c1, c2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base"); ap.add_argument("coder1"); ap.add_argument("coder2")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--mode", choices=["strict", "extended"], default="strict")
    ap.add_argument("--proposals")
    ap.add_argument("--excluded", default=None)
    a = ap.parse_args()
    final, team_only = build(load(a.base), load(a.coder1), load(a.coder2), a.mode, read_proposals(a.proposals))
    with open(a.output, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(final)
    ex_path = a.excluded or a.output.replace(".csv", "_team_only.csv")
    with open(ex_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["coder", "unit_type", "seq", "text", "code", "action"])
        w.writeheader(); w.writerows(team_only)
    pend = sum(r["status"] == "pending" for r in final)
    print(f"base_rows={len(final)} pending={pend} team_only_rows={len(team_only)} mode={a.mode}")
    print("Final table is a PROPOSAL until human_final_code is filled.")
    if pend:
        print(f"Indices NOT computed: {pend} row(s) pending. Supply proposals.csv for them.")
        sys.exit(3)
    res, issues = ic.compute(final, code_col="final_code", type_col="unit_type", cat_col="final_category")
    for k, v in res.items():
        val = v["index"] if v["index"] is not None else v["undefined_reason"]
        print(f"{k}: active={v['active']} passive={v['passive']} index={val} | {v['band']} {v['band_source']}")
    for s in issues:
        print("QC:", s)


if __name__ == "__main__":
    main()
