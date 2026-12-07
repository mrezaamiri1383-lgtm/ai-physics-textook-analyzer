# CAP-Skill: installation and use

Version 0.1.0-draft. Design tested only at script level on synthetic data (see tests/results-synthetic.md).

## Install
- Claude.ai or Claude app: Settings → Capabilities → Skills → upload `cap-skill.skill` (or the zipped `cap-skill` folder), then enable it. Code execution must be on so the scripts can run.
- Claude Code: copy the `cap-skill` folder to `~/.claude/skills/` (personal) or `.claude/skills/` (project).
- Requirements: Python 3.8+, standard library only.

## Use
1. Upload the lesson PDF/Word/images and say, for example: "Analyse lesson 3 pages 40-52 with CAP-Skill, mode strict." (Persian works too.)
2. Answer the scope questions (book, grade, page range, unit types, physics overlay yes/no).
3. Check the extraction summary, then confirm coding.
4. For comparison, upload two coder tables (CSV with columns unit_type, text, code, reason). The skill aligns, flags, proposes adjudications, and computes agreement when preconditions are met.
5. Fill the `human_final_code` column; until then results stay marked "proposed".

## Scripts (also callable by hand)
```
python scripts/index_calculator.py coding.csv
python scripts/align_units.py coder1.csv coder2.csv -o aligned.csv
python scripts/validation.py aligned.csv
python scripts/build_final_table.py base.csv coder1.csv coder2.csv -o final.csv --mode strict [--proposals proposals.csv]
python scripts/export_formats.py final.csv --json final.json --xlsx final.xlsx
python -m unittest discover -s tests
python tests/run_synthetic_scenarios.py
```
CSV unit_type values: text | image | question (Persian متن، تصویر، سوال also accepted). Save CSV as UTF-8.

## Before relying on it
Read `references/open-issues.md`. The Romey codes come from Talebzadeh's handouts and were not checked against Romey (1968). The >1.5 index band is unresolved in the sources. Results are proposals for a human researcher.
