# Disagreement patterns

Contents: 1 Named patterns · 2 Other disagreements · 3 Decision aids [EXT] · 4 Logging

## 1. Four named patterns [CAP-paper §7]
| ID | Pair | Paper description |
|---|---|---|
| P1 | H vs D/A | question without immediate answer vs question answered in text, or statement of fact; tension around unresolved or rhetorical questions |
| P2 | A vs B | objective fact vs author's interpretation/general principle; reported as the dominant disagreement across cohorts |
| P3 | C vs A | formal definition vs statement of fact |
| P4 | F vs H | student-generated conclusion vs question without an answer |

The paper gives no frequencies in this article (they are in the empirical dataset, not supplied) and no resolution rules.

## 2. Other disagreements
Any pair not above is logged as `other:<codeX>-<codeY>`. Also log structural disagreements: unit split/merge (one coder split a sentence in two), type mismatch (text vs question), category mismatch (active vs neutral).

## 3. Decision aids `[EXT]`: not official CAP; offer as prompts for the human, not as rules

- P1: Look at the next sentences. Answer given right away → D. No answer and student not asked to think → H. Pure rhetorical flourish with no attention purpose → candidate J. Mark low confidence if the answer is only implied.
- P2: A = observation or assumption reported by the author; B = generalisation, law, principle, or opinion. Ask: is this a single reported observation or a rule that covers many cases? Textbook discourse often blurs this; always human_review=Y when both readings are plausible.
- P3: C requires the unit to explain a term or give its formal meaning. A sentence that uses a term while stating a fact is A.
- P4: F requires that the student is asked to state conclusions he/she derived (prior student activity implied). A question with no such prior activity, posed to draw attention, is H.

## 4. Logging
Each disagreement row stores: unit_id, coder1 code + reason, coder2 code + reason, pattern id, Romey definition element used, AI proposed code, AI confidence, human decision (blank until filled).
