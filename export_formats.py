#!/usr/bin/env python3
"""Convert a CSV table to JSON and/or Excel, then verify nothing was lost.

Usage: python export_formats.py table.csv --json out.json --xlsx out.xlsx
Checks: row count, column list and every cell value equal to the source CSV (as text).
Exits 1 on any mismatch. Excel needs openpyxl; if missing, says so and skips (no silent skip).
"""
import argparse, csv, json, sys


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        r = csv.reader(f)
        head = next(r)
        return head, [row for row in r]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path"); ap.add_argument("--json"); ap.add_argument("--xlsx")
    a = ap.parse_args()
    head, rows = read(a.csv_path)
    bad = 0
    if a.json:
        data = [dict(zip(head, r)) for r in rows]
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        back = json.load(open(a.json, encoding="utf-8"))
        ok = len(back) == len(rows) and all([str(d.get(h, "")) for h in head] == r for d, r in zip(back, rows))
        print("json:", "verified" if ok else "MISMATCH", len(back), "rows"); bad += (not ok)
    if a.xlsx:
        try:
            import openpyxl
        except ImportError:
            print("xlsx: openpyxl not installed; NOT exported"); sys.exit(1)
        wb = openpyxl.Workbook(); ws = wb.active; ws.append(head)
        for r in rows:
            ws.append(r)
        ws.sheet_view.rightToLeft = True
        wb.save(a.xlsx)
        ws2 = openpyxl.load_workbook(a.xlsx).active
        got = [["" if c is None else str(c) for c in row] for row in ws2.iter_rows(values_only=True)]
        ok = got == [head] + rows
        print("xlsx:", "verified" if ok else "MISMATCH", len(got) - 1, "rows"); bad += (not ok)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
