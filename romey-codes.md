# Romey coding tables and indices

Contents: 1 Text codes · 2 Image codes · 3 Question/activity codes · 4 Indices and bands · 5 Handling rules

**Source caveat.** All tables below are taken from Talebzadeh's Lesson 2 handout [L2, pp.5-7], which adapts Romey (1968). The primary Romey text was not available when this file was written; codes have **not** been checked against it. Persian wording follows [L2]; English glosses are this skill's paraphrase.

## 1. Text units (one sentence = one unit) [L2 p.5]

| Code | Category | Definition (L2, Persian) | Gloss |
|---|---|---|---|
| A | غیرفعال | بیان حقیقت: بیان ساده مفروضات یا مشاهدات انجام‌شده توسط فردی غیر از دانش‌آموز | plain statement of facts/observations made by someone other than the student |
| B | غیرفعال | بیان نتایج یا اصول کلی (تعمیم‌ها، نظرات نویسنده) | stated conclusions, general principles, author's opinions |
| C | غیرفعال | تعاریف: توضیح یک واژه یا اصطلاح | definition of a term |
| D | غیرفعال | سؤال‌هایی که پاسخشان بلافاصله توسط نویسنده داده شده | question answered immediately by the author |
| E | فعال | سؤال‌هایی که دانش‌آموز را به تجزیه و تحلیل پاسخ‌های داده‌شده وامی‌دارد | question prompting analysis of given answers |
| F | فعال | از دانش‌آموز خواسته می‌شود نتایجی را که خود به دست آورده بیان کند | student asked to state conclusions he/she reached |
| G | فعال | دانش‌آموز آزمایشی انجام می‌دهد، نتایج را تحلیل می‌کند یا مسئله‌ای حل می‌کند | student runs experiment, analyses results, or solves a problem |
| H | فعال | سؤال‌هایی که پاسخ در متن نیامده و برای جلب توجه ارائه شده | question with no answer in the text, posed to draw attention |
| I | خنثی | دانش‌آموز تصاویر یا مراحل یک آزمایش را مشاهده می‌کند (جمله صرفاً ارجاع به تصویر) | sentence that merely points to an image/experiment steps |
| J | خنثی | سؤال‌های معانی بیان، یا جمله‌ای که در هیچ مقوله دیگر نمی‌گنجد | rhetorical-style questions, or anything fitting no other code |

[L2] logic: active = E+F+G+H, passive = A+B+C+D, neutral I and J excluded. The CAP paper §5.2 describes only the two-way active/passive split and does not list letters.

## 2. Image units (image + caption = one unit) [L2 p.6]

| Code | Category | Definition |
|---|---|---|
| A | غیرفعال | تصویری برای تشریح موضوع خاص (توضیحی/تزئینی، بدون دعوت به کنش) |
| B | فعال | تصویری که از دانش‌آموز می‌خواهد با موضوعات داده‌شده فعالیت یا آزمایشی انجام دهد |
| C | خنثی | تصویری برای تشریح شیوه جمع‌آوری وسایل آزمایش (راهنما) |
| D | خنثی | تصویری که در هیچ‌یک از گروه‌های بالا نمی‌گنجد |

## 3. Question/activity units (each separate question or activity instruction) [L2 p.7]

| Code | Category | Definition |
|---|---|---|
| A | غیرفعال | پاسخ را می‌توان مستقیم در کتاب یافت |
| B | غیرفعال | پاسخ مربوط به نقل تعاریف است |
| C | فعال | دانش‌آموز باید از آموخته‌های درس جدید برای نتیجه‌گیری درباره مسائل جدید استفاده کند |
| D | فعال | از دانش‌آموز خواسته شده مسئله خاصی را حل کند |
| X | نامشخص | fits none of A-D; **no neutral category exists** [L2 p.7]; excluded from index; always human_review=Y |

Section headings, even phrased as questions, are not question/activity units [L3 p.5].

## 4. Indices and interpretation bands

| Index | Formula | Source |
|---|---|---|
| Text | It = (E+F+G+H) / (A+B+C+D); I, J excluded | [CAP-paper §5.2], [L2 pp.5-6] |
| Image | B / A; C, D excluded | [L2 pp.6-7] |
| Question | (C+D) / (A+B); X excluded | [L2 p.7] |

Bands (text) [CAP-paper §5.2]: `It < 0.4` highly passive, information-delivery ("banking") profile; `0.4 <= It <= 1.5` active, student-centred.

Open conflict for values **> 1.5**: not covered by the paper; [L2] says "بیش‌فعال" (over-active); [L3 p.7] says "غیرفعال" (likely typo, unconfirmed); [L2] for questions says "questions excessively hard". Print the number and "above 1.5: sources conflict, see open-issues #1"; the researcher decides.

Bands for image and question indices: only [L3 p.7] applies the same 0.4/1.5 cutoffs to all three sections; no independent source. Print with label `[L3 only, provisional]`.

Zero rules `[EXT]`: denominator 0 → "undefined" (distinguish "no units" when numerator is also 0 from "no passive units" when numerator > 0). Never print infinity or an invented cap. Print raw counts beside every index, and a small-denominator warning when the denominator is below 5 (adjustable).

## 5. Handling rules

1. Code each unit from its own wording; use neighbouring sentences only to decide D vs H (is the answer given immediately?).
2. Ambiguity between two codes → literal best match, confidence medium/low, human_review=Y, name the runner-up.
3. Never recode because of subject (e.g. "this is a physics law"). Subject goes only in the overlay column.
4. Reason column cites the definition element used (e.g. "A: observation reported by author, no student action").
5. Unit text column is verbatim, never paraphrased.
