# Script-level scenario results (synthetic data)

These check the scripts only. They say nothing about extraction or coding quality on real books.

| check | result | detail |
|---|---|---|
| S7 duplicates kept and matched in order | PASS | 3 rows |
| S8 high agreement computed | PASS | agree=96.67 kappa=0.9582 (almost perfect) |
| S9 low agreement reported, not hidden | PASS | agree=8.33 kappa=-0.0463 (poor); patterns=['P1 H-vs-D/A', 'P2 A-vs-B', 'P3 C-vs-A', 'P4 F-vs-H', 'other:A-E', 'other:A-F'] |
| S10 incomplete rows flagged (5 issues on 4 bad rows) | PASS | line 2: code '' invalid for text; line 3: code 'Z' invalid for text; line 4: duplicate unit_id T2; line 4: unknown unit_type 'figure'; line 5: category 'active' does not match text code A |
| S10 empty texts must not be auto-matched | PASS | [('only_coder1', ''), ('only_coder1', ''), ('only_coder2', '')] |
| S10 small n: kappa withheld | PASS | not computed: aligned n=5 < 30 |
