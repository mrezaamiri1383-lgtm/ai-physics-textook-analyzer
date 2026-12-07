# Comparison template (two independent coding tables)

Input files: coder_1.csv, coder_2.csv (anonymised as Coder-1 / Coder-2). Alignment: `python scripts/align_units.py coder_1.csv coder_2.csv -o aligned.csv`.

## Alignment summary
| unit_type | aligned exact | aligned fuzzy (confirm) | only Coder-1 | only Coder-2 | alignment rate |
|---|---|---|---|---|---|

## Disagreements
| unit_type | seq C1 | seq C2 | verbatim text | code C1 | code C2 | pattern | C1 reason | C2 reason | Romey definition applied | AI proposal | AI confidence | human decision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Units in one coder only
| coder | unit_type | seq | verbatim text | in base table? | strict-mode action | extended-mode action |
|---|---|---|---|---|---|---|

Strict: rows in a coder but not in the base table are excluded. Extended: listed here for human decision.

## Fuzzy matches awaiting confirmation
| C1 text | C2 text | similarity | confirmed Y/N |
|---|---|---|---|
