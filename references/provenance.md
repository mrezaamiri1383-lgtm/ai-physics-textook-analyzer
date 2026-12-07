# Provenance map

Status values: SOURCED (explicit in source), PARTIAL, EXT (skill extension), UNSOURCED (do not use).

| Rule | Source | Location | Status |
|---|---|---|---|
| Sentence = text unit | CAP-paper | §5.1, §5.3 | SOURCED |
| Image + caption = visual unit | CAP-paper | §5.1 | SOURCED |
| Each question/activity = operational unit | CAP-paper | §5.1 | SOURCED |
| D and H questions belong to text | CAP-paper, L3 | §5.1; p.5 | SOURCED |
| Headings in question form excluded from questions | L3 | p.5 | SOURCED |
| Text codes A-J and categories | L2 | p.5 | SOURCED (unverified vs Romey) |
| Image codes A-D | L2 | p.6 | SOURCED |
| Question codes A-D, X | L2 | p.7 | SOURCED |
| Text index formula | CAP-paper, L2 | §5.2; p.6 | SOURCED |
| Image index B/A | L2 | p.6-7 | SOURCED (L2 only) |
| Question index (C+D)/(A+B) | L2 | p.7 | SOURCED (L2 only) |
| Band <0.4 passive; 0.4-1.5 active | CAP-paper | §5.2 | SOURCED (text) |
| Bands for images/questions | L3 | p.7 | PARTIAL |
| Band >1.5 | L2/L3 | see open-issues 1 | CONFLICT |
| Three-phase architecture | CAP-paper | §3-6 | SOURCED |
| Four adjudication rules | CAP-paper, L3 | §6.1; p.7 | SOURCED |
| Seven-column final table | CAP-paper, L3 | §6.1; p.4,7 | SOURCED |
| Four disagreement patterns | CAP-paper | §7 | SOURCED |
| Kappa + Landis & Koch; audit trails | CAP-paper | §8.1 | SOURCED (no procedure) |
| AI as adjudicator, not content expert | CAP-paper | §4.1, §8.2 | SOURCED |
| Strict/extended modes | skill | SKILL.md | EXT |
| Confidence, review flag, audit columns | skill | framework §5 | EXT |
| Zero-denominator and small-n rules | skill | romey-codes §4 | EXT |
| Pattern decision aids | skill | disagreement-patterns §3 | EXT |
| Kappa preconditions, 30-unit minimum, 5% OCR, 10% sample | skill | validation §A, C | EXT (adjustable) |
| Prompt-injection and privacy rules | skill | SKILL.md | EXT |
| Physics overlay | skill | physics-overlay.md | EXT |
| Script applies adjudication rules 1, 3, 4 mechanically; AI only proposes for rule 2 rows | skill | build_final_table.py | EXT (implements CAP rules) |
| One-coder base row routed to adjudication | skill | open-issues 14 | EXT |
| Export verification (cell-level round trip) | skill | export_formats.py | EXT |
