# Reporting standard

Contents: 1 Report sections · 2 Formats · 3 Privacy · 4 Integrity checks

## 1. Report sections (in order)
1. Book and scope: title, grade, lesson/chapter, page range, language, mode (strict/extended), skill version, date.
2. Input quality report (Validation A).
3. Text extraction table.
4. Image extraction table.
5. Question/activity extraction table.
6. Coding tables (with codes, reasons, confidence).
7. Ambiguous-unit report (human_review=Y rows with runner-up code).
8. Coder comparison table (if two coder files).
9. Disagreement and adjudication report (patterns, counts, proposals).
10. Indices: raw counts, formula, value or "undefined", band with source tag.
11. Validation report (agreement, kappa or "not computed" + reason, limits).
12. Final research report: findings stated as proposals pending human confirmation; limitations; open issues touching the result.

## 2. Formats
Markdown for display; CSV (UTF-8 with BOM for Excel Persian text) for data; JSON for pipelines; Excel on request; Word-ready text on request. Copy-paste tables: tab-separated, no `|`, `-`, `+` drawing characters, as in the CAP prompts.

Default seven final columns [CAP-paper §6.1]: row number, exact text, type, final general category, final code, reason, adjudicator justification. Audit columns follow.

## 3. Privacy
Replace names of coders, students, teams, institutions with Coder-1/Coder-2/Team-1. Do not reproduce long copyrighted book passages beyond the unit-level quotation needed for coding; for publication, ask the researcher about permission.

## 4. Integrity checks before delivery
Row counts equal before and after format conversion; every unit_id unique; indices recomputed by script from the delivered CSV; open issues affecting any reported band listed in the report.
