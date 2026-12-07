# CAP framework as stated in the sources

Contents: 1 Phases · 2 Units · 3 Comparison step · 4 Adjudication rules · 5 Final table · 6 Positionality · 7 What CAP does not specify

Sources: [CAP-paper] = Talebzadeh, "The Comparative Adjudication Protocol (CAP)..." §3-6, §8; [L3] = Lesson 3 handout.

## 1. Phases [CAP-paper §3]
1. Role setting and critical exploration: AI configured as methodological adjudicator in the Romey tradition; not a content expert.
2. Base table extraction and standardized coding: lesson file (PDF/Word) → base table of every sentence, image, activity in three sub-tables.
3. Comparative adjudication and final consensus: two independent analyses compared, discrepancies found, AI issues final codes with written justification.

Output format in the paper's prompts: a Markdown table for the screen plus a tab-separated plain-text copy for Word/Excel.

## 2. Units [CAP-paper §5.1, §5.3]
- Textual: one independent sentence per row; D and H questions belong to text.
- Visual: image, illustration, chart or map with caption per row.
- Operational: standalone question, in-text activity, or practical exercise per row.
Base table columns: row number, exact sentence/image/question, type. Order of appearance preserved.

## 3. Comparison step [CAP-paper §5.4; L3 p.6]
Identify rows common to both teams (with differing codes shown), rows only in Team 1, rows only in Team 2. If no difference: "no disagreement found".

## 4. Adjudication rules [CAP-paper §6.1; L3 p.7] (CAP-strict)
1. Common row without discrepancy: Team 1's code; justification "Full agreement".
2. Discrepant row: reasoned judgment from the Romey method with substantive justification.
3. Row only in base table (missed by both): adjudicator codes it; justification "Adjudicator analysis".
4. Row in a team but not in base table: excluded from final table as team error.

CAP-extended `[EXT]` changes rule 4 only: such rows are listed in a "needs human check" table (the base table is AI-generated and may itself be wrong), and the human decides. Rule 1 may also be flagged when both coders agree but confidence is low `[EXT]`.

## 5. Final table [CAP-paper §6.1]
Seven columns: row number · exact sentence/image/question · type · final general category · final specific code · reason · adjudicator justification. Three tables (text, images, questions). Final indices per section with interpretation.

`[EXT]` appended audit columns: coder1_code, coder2_code, disagreement_pattern, ai_confidence, human_review, human_final_code, decision_source, analysis_version, date.

## 6. Positionality [CAP-paper §8.2]
AI applies the coding scheme and gives reasons; "all final interpretive authority remains with the human teams".

## 7. What CAP does not specify (do not fill from imagination)
Accuracy figures; kappa values; how to compute kappa across units absent from one coder; handling of headings, formulas, tables, boxes; tie-break when both coders are wrong; thresholds above 1.5. See `open-issues.md`.
