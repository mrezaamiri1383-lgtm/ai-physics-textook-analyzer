#!/usr/bin/env python3
"""Align two coder tables unit by unit.

Usage: python align_units.py coder1.csv coder2.csv -o aligned.csv [--fuzzy 0.9]
Required columns in both files: unit_type, text, code. Optional: seq_no, unit_id, reason.
Matching: exact normalised text within the same unit_type (duplicates matched in order of
appearance), then fuzzy matches >= threshold, which are flagged for human confirmation.
Statuses: common_agree, common_disagree, only_coder1, only_coder2.
Pattern labels (text only) follow CAP-paper section 7: P1 H vs D/A, P2 A vs B, P3 C vs A, P4 F vs H.
"""
import argparse, csv, re, sys
from difflib import SequenceMatcher
from index_calculator import norm_type

PATTERNS = {frozenset("HD"): "P1 H-vs-D/A", frozenset("HA"): "P1 H-vs-D/A",
            frozenset("AB"): "P2 A-vs-B", frozenset("CA"): "P3 C-vs-A", frozenset("FH"): "P4 F-vs-H"}


def normalise(s):
    s = (s or "").replace("\u200c", " ").replace("\u200f", "").replace("\u200e", "")
    s = s.replace("ي", "ی").replace("ك", "ک")
    return re.sub(r"\s+", " ", s).strip()


def pattern(kind, c1, c2):
    if c1 == c2:
        return ""
    if kind == "text":
        return PATTERNS.get(frozenset((c1, c2)), f"other:{c1}-{c2}")
    return f"other:{c1}-{c2}"


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for i, r in enumerate(rows, start=1):
        r["_kind"] = norm_type(r.get("unit_type"))
        r["_norm"] = normalise(r.get("text"))
        r["_code"] = (r.get("code") or "").strip().upper()
        r["_seq"] = r.get("seq_no") or str(i)
    return rows


def align(rows1, rows2, fuzzy=0.9):
    out = []
    for kind in ("text", "image", "question"):
        a = [r for r in rows1 if r["_kind"] == kind]
        b = [r for r in rows2 if r["_kind"] == kind]
        pool = {}
        for j, r in enumerate(b):
            pool.setdefault(r["_norm"], []).append(j)
        used2, matches, pending = set(), [], []
        for i, r in enumerate(a):
            lst = pool.get(r["_norm"])
            if lst and r["_norm"]:
                j = lst.pop(0)
                used2.add(j)
                matches.append((i, j, "exact", 1.0))
            else:
                pending.append(i)
        unmatched1 = []
        for i in pending:
            if not a[i]["_norm"]:  # empty/illegible text is never auto-matched
                unmatched1.append(i)
                continue
            best, bj = 0.0, None
            for j, r2 in enumerate(b):
                if j in used2 or not r2["_norm"]:
                    continue
                s = SequenceMatcher(None, a[i]["_norm"], r2["_norm"]).ratio()
                if s > best:
                    best, bj = s, j
            if bj is not None and best >= fuzzy:
                used2.add(bj)
                matches.append((i, bj, "fuzzy-CONFIRM", best))
            else:
                unmatched1.append(i)
        for i, j, mt, sim in sorted(matches):
            c1, c2 = a[i]["_code"], b[j]["_code"]
            out.append(dict(unit_type=kind, seq_c1=a[i]["_seq"], seq_c2=b[j]["_seq"], text_c1=a[i].get("text", ""),
                            text_c2=b[j].get("text", ""), code_c1=c1, code_c2=c2,
                            status="common_agree" if c1 == c2 else "common_disagree",
                            pattern=pattern(kind, c1, c2), match_type=mt, similarity=round(sim, 3),
                            reason_c1=a[i].get("reason", ""), reason_c2=b[j].get("reason", "")))
        for i in unmatched1:
            out.append(dict(unit_type=kind, seq_c1=a[i]["_seq"], seq_c2="", text_c1=a[i].get("text", ""), text_c2="",
                            code_c1=a[i]["_code"], code_c2="", status="only_coder1", pattern="", match_type="",
                            similarity="", reason_c1=a[i].get("reason", ""), reason_c2=""))
        for j, r2 in enumerate(b):
            if j not in used2:
                out.append(dict(unit_type=kind, seq_c1="", seq_c2=r2["_seq"], text_c1="", text_c2=r2.get("text", ""),
                                code_c1="", code_c2=r2["_code"], status="only_coder2", pattern="", match_type="",
                                similarity="", reason_c1="", reason_c2=r2.get("reason", "")))
    return out


FIELDS = ["unit_type", "seq_c1", "seq_c2", "text_c1", "text_c2", "code_c1", "code_c2", "status", "pattern",
          "match_type", "similarity", "reason_c1", "reason_c2"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("coder1"); ap.add_argument("coder2")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--fuzzy", type=float, default=0.9)
    a = ap.parse_args()
    res = align(load(a.coder1), load(a.coder2), a.fuzzy)
    with open(a.output, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader(); w.writerows(res)
    total = len(res)
    unal = sum(r["status"].startswith("only") for r in res)
    fz = sum(r["match_type"] == "fuzzy-CONFIRM" for r in res)
    print(f"rows={total} unaligned={unal} fuzzy_to_confirm={fz}")
    if total and unal / total > 0.10:
        print("STOP: more than 10% of rows are unaligned; ask the researcher before adjudicating.")
        sys.exit(2)


if __name__ == "__main__":
    main()
