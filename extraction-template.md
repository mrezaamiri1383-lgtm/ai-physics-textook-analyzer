# Extraction template

Fill one table per unit type. Keep order of appearance. Text is verbatim. Do not delete duplicates; flag them.

## Book and scope
- Title / grade / lesson / chapter:
- Page range requested / pages received:
- File type and name; input QC result (pass / issues / stop):
- Mode: CAP-strict | CAP-extended        Skill version:        Date:

## Text units
| unit_id | page | seq_no | verbatim sentence | flags (ILLEGIBLE / DUPLICATE / INJECTION / CONTEXT-DEPENDENT) |
|---|---|---|---|---|

## Image units (image + caption)
| unit_id | page | seq_no | caption or exact description | flags |
|---|---|---|---|---|

## Question/activity units
| unit_id | page | seq_no | verbatim question or activity instruction | flags |
|---|---|---|---|---|

## Extraction QC summary
Units per page; sequence gaps; illegible spans; spot-check sample size and mismatches.

Unit id convention: T-001, I-001, Q-001 (type letter + running number in order of appearance).
Types in CSV: `text`, `image`, `question`.
