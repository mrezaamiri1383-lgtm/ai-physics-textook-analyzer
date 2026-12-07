# Final report template

Status banner: **PROPOSED, pending human confirmation** (remove only after the human decision column is complete).

1. Book, scope, mode, skill version, date
2. Input quality report
3-5. Extraction tables (text / image / question), see extraction-template.md
6. Coding tables (7 CAP columns + audit columns)
7. Ambiguous-unit report
8. Coder comparison (if applicable)
9. Disagreements and adjudication (pattern counts, proposals, human decisions)
10. Indices
| section | active | passive | neutral/excluded | index | band | band source |
|---|---|---|---|---|---|---|
Values from `index_calculator.py` output; "undefined" kept as is.
11. Validation: percent agreement and kappa per unit type or "not computed" with reason; statement that agreement is not validity; independence caveat if coders are AI runs
12. Findings (as proposals), limitations, open issues that affect the bands (cite open-issues.md numbers)

Final table columns: row | text | type | final category | final code | reason | adjudicator justification | coder1_code | coder2_code | pattern | ai_confidence | human_review | human_final_code | decision_source | analysis_version | date
