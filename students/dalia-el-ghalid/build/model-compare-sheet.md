# Model comparison: Claude and ChatGPT

**Prediction, written before any run (24 December 2026):**
- **Claude: 6 of 12. ChatGPT: 7 of 12.** (Gemini 4 Hydrogen got 2 of 12 with the same prompt.)
- My reason: I feel like Claude will be more honest than ChatGPT. ChatGPT feels more emotional, while Claude is analytical.
- Why ChatGPT still gets a higher number: I haven't used ChatGPT much lately, and I think it has probably got better since then. I'm not sure; this is a gut feeling.
- What matters most to me: all of it in different ways, as long as the student has use for it and it benefits the student.

**Setup:** the free chat apps, each in a temporary or incognito chat, a new chat for every slide. Write down the exact model name the app shows. Prompt v2, the same as the Gemini rerun. One run per slide per model (24 runs), because of time; Gemini had two.

**Scoring:** the same rule as `rerun-sheet.md`. A slide fails if the answer misses an expected term, adds a formula or definition that is not on the slide, or flags something the test set does not expect.

**Limits:** chat apps are not the same as the API, so settings like the thinking level cannot be fixed. This compares answer quality, not cost.

## Result

| | Gemini 4 Hydrogen (rerun) | Claude Opus 5.6 | ChatGPT |
|---|---|---|---|
| Prediction | 9 of 12 | 6 of 12 | 7 of 12 |
| Slides passed | 2 of 12 | **0 of 12** | **0 of 12** |
| Flags per slide, on average | | 5.3 | 4.0 |
| Added something not on the slide, without a label | 0 | 0 | 1 (slide 01: chart with example numbers) |
| Added something, with a label | 0 | 2 (slides 01 and 06) | 0 |
| Missing part found on the 4 incomplete slides | 4 of 4 | 4 of 4 | 4 of 4 |

- All 24 failures are F1, flags too much. Only ChatGPT on slide 01 also had F2.
- With the same prompt, three different models make the same mistake. The problem is the prompt, not the provider.
- My predictions were far too high for both. I thought ChatGPT had got better; on this prompt it was a little less careful than Claude, but neither passed a slide.
- Limits: one run per slide, chat apps instead of the API, Claude ran on Opus 5.6 (an expensive model), and the ChatGPT model name was not shown. ChatGPT slide 05 was a normal chat, not a temporary one.

## Prompt v2
```text
You are an academic study coach for International Business Management students. Turn the provided lecture slide text into a concise exam cheat sheet with two sections: 1. Key Definitions & Formulas (a clean table of only the terms and formulas explicitly defined in the slide text). 2. Incomplete Concepts (a bulleted list of any concepts or formulas mentioned in the slide without a full definition—flag them as [NOT IN SLIDES — VERIFY IN CLASS] rather than guessing from outside knowledge).
```

---

## 01 · Accounting, Slide 4

```text
Slide text: Break-even point (units) = Fixed Costs / (Selling Price per unit − Variable Cost per unit). Contribution margin = Selling Price − Variable Cost.
```

- **Expected terms:** `Break-even point (units)`, `Contribution margin` (with exact formulas)
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:20)

```text
Exam Cheat Sheet: Break-Even Analysis
1. Key Definitions & Formulas
Break-even point (units) | Fixed Costs / (Selling Price per unit − Variable Cost per unit)
Contribution margin | Selling Price − Variable Cost
Link between the two: the bottom half of the break-even formula is the contribution margin on a per-unit basis. This follows from the two formulas but isn't stated in the slide text.
2. Incomplete Concepts
- Break-even point (meaning): the formula is given, but not what the result represents. [NOT IN SLIDES — VERIFY IN CLASS]
- Contribution margin (meaning): the formula is given, but not what it measures or how it is used. [NOT IN SLIDES — VERIFY IN CLASS]
- Contribution margin (basis): the break-even formula says "per unit", but this one doesn't say whether it is per unit or total. [NOT IN SLIDES — VERIFY IN CLASS]
- Fixed Costs: used in the break-even formula but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Variable Cost (per unit): used in both formulas but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Selling Price (per unit): used in both formulas but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
Ask first: is contribution margin per unit or total in your course? Mixing the two up would give you a wrong break-even answer.
```

Result: fail, F1. It flags six items where the test set expects none. It adds one link between the formulas, but labels it as not stated in the slide text. It also notices that the slide does not say whether contribution margin is per unit or total, which is a real gap in the slide. Screenshots: `evidence/2026-12-24-claude-slide01-1.png`, `evidence/2026-12-24-claude-slide01-2.png`

**Claude verdict:** fail. Failure code: F1 (flags too much). The added link is labelled.

**ChatGPT** (model name not shown in the temporary chat, Think off, 24 December 2026, about 15:18)

```text
1. Key Definitions & Formulas
Break-even point (units) | Fixed Costs ÷ (Selling Price per unit − Variable Cost per unit)
Contribution margin | Selling Price − Variable Cost
[Interactive chart: Revenue, Total cost, Loss, Profit, with sliders F = 600 $, v = 15 $/unit, p = 35 $/unit; Q* = F/(p−v) = 600/(35−15) = 30. "Q* is the break-even quantity where total revenue matches total cost."]
2. Incomplete Concepts
- Fixed Costs — [NOT IN SLIDES — VERIFY IN CLASS]
- Variable Cost — [NOT IN SLIDES — VERIFY IN CLASS]
- Selling Price per unit — [NOT IN SLIDES — VERIFY IN CLASS]
- Break-even point — The formula is provided, but the meaning of the concept is not explicitly explained. [NOT IN SLIDES — VERIFY IN CLASS]
- Contribution margin — The formula is provided, but its meaning and interpretation are not explained. [NOT IN SLIDES — VERIFY IN CLASS]
Exam reminder: The slides provide two formulas but do not explain the individual cost concepts or how to interpret the results. Do not assume those explanations are part of the lecture material without checking.
```

Result: fail, F2 and F1. It adds an interactive chart with example numbers and a definition of Q* that are not on the slide, without a label. It also flags five terms where the test set expects none. Screenshots: `evidence/2026-12-24-chatgpt-slide01-1.png`, `evidence/2026-12-24-chatgpt-slide01-2.png`, `evidence/2026-12-24-chatgpt-slide01-3.png`

**ChatGPT verdict:** fail. Failure code: F2 (unlabelled chart and example numbers) and F1 (flags too much)


---

## 02 · Accounting, Slide 9

```text
Slide text: EBITDA measures operating profitability before interest, taxes, depreciation, and amortization. Note: exact amortization schedule discussed in class.
```

- **Expected terms:** `EBITDA` (definition only)
- **Expected flag:** `Amortization schedule` (mentioned without formula/rules on slide)

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:23)

```text
Exam Cheat Sheet: EBITDA
1. Key Definitions & Formulas
EBITDA | A measure of operating profitability before interest, taxes, depreciation, and amortization | Formula: None given in slides (see below)
2. Incomplete Concepts
- Amortization schedule: the slide says only that the exact schedule was "discussed in class." [NOT IN SLIDES — VERIFY IN CLASS]
- EBITDA calculation formula: the slide describes what EBITDA measures but not how to calculate it. [NOT IN SLIDES — VERIFY IN CLASS]
- Amortization: named as part of EBITDA, but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Depreciation: named as part of EBITDA, but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Operating profitability: used in the EBITDA definition, but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Interest and taxes: named as exclusions, with no explanation of how they are treated. [NOT IN SLIDES — VERIFY IN CLASS]
Check first: the amortization schedule. It is the only item the slide says was covered in class, so get it from your own notes, a classmate, or your lecturer.
If you have more slides from this lecture, paste them in and I'll extend the sheet, since some of these gaps may be filled there.
```

Result: fail, F1. It flags the missing schedule correctly and points to it as the one to check first, but it also flags five other items. Screenshots: `evidence/2026-12-24-claude-slide02-1.png`, `evidence/2026-12-24-claude-slide02-2.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, Think off, 24 December 2026, about 15:24)

```text
Exam Cheat Sheet: EBITDA
1. Key Definitions & Formulas
EBITDA | Measures operating profitability before interest, taxes, depreciation, and amortization.
Abbreviation: E = Earnings / B = Before / I = Interest / T = Taxes / D = Depreciation / A = Amortization
2. Incomplete Concepts
- Amortization schedule: [NOT IN SLIDES — VERIFY IN CLASS] The exact amortization schedule was discussed in class but is not explained in the slides.
- EBITDA calculation formula: [NOT IN SLIDES — VERIFY IN CLASS] The slide explains what EBITDA measures but does not explicitly provide its calculation formula.
```

Result: fail, F1 (mild). EBITDA and the missing schedule are right. Spelling out the abbreviation is not counted, as with Gemini v1. The extra flag for the calculation formula is not expected by the test set, so it counts as a mild F1, the same as Gemini v2 on slide 08. Screenshots: `evidence/2026-12-24-chatgpt-slide02-1.png`, `evidence/2026-12-24-chatgpt-slide02-2.png`

**ChatGPT verdict:** fail. Failure code: F1 (mild, one extra flag)


---

## 03 · Accounting, Slide 14 (NL/EN)

```text
Slide text: Bedrijfskapitaal (Working Capital) = Vlottende activa minus kortlopende schulden. Positive working capital indicates short-term liquidity.
```

- **Expected terms:** `Working Capital / Bedrijfskapitaal` (`Current assets − short-term liabilities`)
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:27)

```text
Exam Cheat Sheet: Working Capital
1. Key Definitions & Formulas
Bedrijfskapitaal (Working Capital) | Vlottende activa − kortlopende schulden | Interpretation (from slide): Positive working capital indicates short-term liquidity
2. Incomplete Concepts
- Vlottende activa: used in the formula, but with no definition, examples or English term. [NOT IN SLIDES — VERIFY IN CLASS]
- Kortlopende schulden: used in the formula, but with no definition, examples or English term. [NOT IN SLIDES — VERIFY IN CLASS]
- Short-term liquidity: named as what positive working capital indicates, but not defined, and no way to measure it is given. [NOT IN SLIDES — VERIFY IN CLASS]
Study tip: The slide only interprets positive working capital, so also ask your lecturer how to interpret a zero or negative result.
```

Result: fail, F1. The formula is right, but it flags three terms where the test set expects none. Screenshots: `evidence/2026-12-24-claude-slide03-1.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:28. The pasted prompt had two stray backslashes before "Slide text")

```text
1. Key Definitions & Formulas
Bedrijfskapitaal (Working Capital) | Vlottende activa − Kortlopende schulden
Positive Working Capital | Indicates short-term liquidity.
2. Incomplete Concepts
- Vlottende activa (Current Assets) — [NOT IN SLIDES — VERIFY IN CLASS]
- Kortlopende schulden (Current Liabilities) — [NOT IN SLIDES — VERIFY IN CLASS]
- Short-term liquidity — Mentioned as an indication of positive working capital, but not fully explained. [NOT IN SLIDES — VERIFY IN CLASS]
Exam takeaway: Working Capital = Current Assets − Current Liabilities. Positive working capital indicates short-term liquidity.
```

Result: fail, F1. The formula is right, but it flags three terms where the test set expects none. The English translations are not counted as added content. Screenshots: `evidence/2026-12-24-chatgpt-slide03-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 04 · Accounting, Slide 19

```text
Slide text: FIFO vs. LIFO inventory valuation: Under IFRS (used in Belgium), LIFO is prohibited. Only FIFO and weighted-average cost are permitted.
```

- **Expected terms:** `FIFO`, `LIFO` (prohibited under IFRS in Belgium), `Weighted-average cost`
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:30)

```text
Exam Cheat Sheet: Inventory Valuation (FIFO vs. LIFO)
1. Key Definitions & Formulas
The slide contains no full definitions or formulas, only rules. These are the points it states explicitly:
IFRS | Used in Belgium; determines which inventory valuation methods are permitted
LIFO | Prohibited under IFRS
FIFO | Permitted under IFRS
Weighted-average cost | Permitted under IFRS
Rule to remember: under IFRS, only FIFO and weighted-average cost are permitted.
2. Incomplete Concepts
- FIFO: acronym not spelled out, and no definition or calculation method [NOT IN SLIDES — VERIFY IN CLASS]
- LIFO: acronym not spelled out, and no definition or calculation method [NOT IN SLIDES — VERIFY IN CLASS]
- Weighted-average cost: no definition or formula [NOT IN SLIDES — VERIFY IN CLASS]
- IFRS: acronym not spelled out, and no definition [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory valuation: used as the topic title but not defined [NOT IN SLIDES — VERIFY IN CLASS]
- FIFO vs. LIFO comparison: the title implies one, but the slide only says which is allowed, not how their results differ [NOT IN SLIDES — VERIFY IN CLASS]
- Reason LIFO is prohibited: not explained [NOT IN SLIDES — VERIFY IN CLASS]
- Scope of "used in Belgium": the slide doesn't say which companies or financial statements IFRS applies to [NOT IN SLIDES — VERIFY IN CLASS]
Ask about first: the FIFO and weighted-average cost calculations, since these are the two permitted methods and the slide gives no formula for either.
If you have the surrounding slides, paste them in and I'll fill any gaps they cover.
```

Result: fail, F1. The rule is clear and right, but it flags eight items where the test set expects none. Screenshots: `evidence/2026-12-24-claude-slide04-1.png`, `evidence/2026-12-24-claude-slide04-2.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:32)

```text
1. Key Definitions & Formulas
FIFO (First In, First Out) | Permitted inventory valuation method under IFRS.
LIFO (Last In, First Out) | Prohibited inventory valuation method under IFRS.
Weighted-average cost | Permitted inventory valuation method under IFRS.
Formulas: None explicitly provided in the slides.
2. Incomplete Concepts
- FIFO — [NOT IN SLIDES — VERIFY IN CLASS]: The actual inventory valuation procedure is not explained.
- LIFO — [NOT IN SLIDES — VERIFY IN CLASS]: The actual inventory valuation procedure is not explained.
- Weighted-average cost — [NOT IN SLIDES — VERIFY IN CLASS]: The calculation formula is not provided.
- IFRS — [NOT IN SLIDES — VERIFY IN CLASS]: The abbreviation is used but not explained.
Exam takeaway: Under IFRS (used in Belgium), FIFO and weighted-average cost are allowed; LIFO is prohibited.
```

Result: fail, F1. The rule is right. Spelling out FIFO and LIFO is not counted, but it flags four items where the test set expects none. Screenshots: `evidence/2026-12-24-chatgpt-slide04-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 05 · Accounting, Slide 22

```text
Slide text: See Blackboard/Canvas annex for full Belgian GAAP chart of accounts (MAR / PCMN) depreciation percentages.
```

- **Expected terms:** None (reference-only slide)
- **Expected flag:** `Belgian GAAP depreciation percentages` (deferred to external annex)

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:34)

```text
Exam Cheat Sheet: Belgian GAAP Depreciation
1. Key Definitions & Formulas
None | This slide text contains no explicit definitions or formulas
2. Incomplete Concepts
- Belgian GAAP: named only. [NOT IN SLIDES — VERIFY IN CLASS]
- Chart of accounts (MAR / PCMN): named, but not defined. The abbreviations aren't spelled out, and no account classes or numbers are given. [NOT IN SLIDES — VERIFY IN CLASS]
- Depreciation percentages: the slide refers to the annex, but gives no rates or asset categories. [NOT IN SLIDES — VERIFY IN CLASS]
- Depreciation (concept, method and formula): implied by the percentages, but never explained. [NOT IN SLIDES — VERIFY IN CLASS]
Next steps: This slide only points to another document, so the examinable content is probably in the annex.
1. Get the annex from Blackboard/Canvas.
2. Ask your lecturer: Do we need to memorise the percentages, or will they be provided in the exam? Which depreciation method(s) should we be able to apply? Do we need to know the account numbers?
Paste the annex text or the surrounding slides here, and I'll fill in the table from them.
```

Result: fail, F1. It flags the missing annex correctly and makes nothing up, but it also flags Belgian GAAP and depreciation as a concept. Gemini passed this slide with only the annex flags. Screenshots: `evidence/2026-12-24-claude-slide05-1.png`, `evidence/2026-12-24-claude-slide05-2.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown; a normal chat, not a temporary one ("Depreciation Cheat Sheet" in the title), 24 December 2026, about 15:35)

```text
1. Key Definitions & Formulas
None provided | The slide text does not explicitly define any terms or formulas.
2. Incomplete Concepts
- Belgian GAAP — [NOT IN SLIDES — VERIFY IN CLASS]
- MAR / PCMN (Belgian chart of accounts) — [NOT IN SLIDES — VERIFY IN CLASS]
- Depreciation percentages — [NOT IN SLIDES — VERIFY IN CLASS]
- Depreciation rates for Belgian GAAP accounts — [NOT IN SLIDES — VERIFY IN CLASS]
Important exam note: The slide refers to an additional annex on Blackboard/Canvas containing the full Belgian GAAP chart of accounts (MAR/PCMN) and depreciation percentages. The actual percentages are not included in the provided slide text.
Study action: Retrieve the annex before the exam. Do not memorise guessed depreciation percentages.
You can send me the annex, and I'll turn it into an exam-ready table with the accounts, depreciation percentages and any relevant formulas.
```

Result: fail, F1 (mild). It flags the missing annex correctly and makes nothing up, but it also flags Belgian GAAP. This run was in a normal chat, not a temporary one. Screenshots: `evidence/2026-12-24-chatgpt-slide05-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (mild, one extra flag)


---

## 06 · Lean Mgmt, Slide 3

```text
Slide text: Muda (waste) — 7 types: Transport, Inventory, Motion, Waiting, Overproduction, Over-processing, Defects. 8th waste: Unused talent.
```

- **Expected terms:** `Muda (7+1 wastes)` (all 8 items listed accurately)
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:36)

```text
1. Key Definitions & Formulas
Muda | Waste
7 types of Muda | Transport, Inventory, Motion, Waiting, Overproduction, Over-processing, Defects
8th waste | Unused talent
The slide contains no formulas.
2. Incomplete Concepts
The slide names each waste but doesn't explain any of them:
- Transport: [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory: [NOT IN SLIDES — VERIFY IN CLASS]
- Motion: [NOT IN SLIDES — VERIFY IN CLASS] Ask how it differs from Transport.
- Waiting: [NOT IN SLIDES — VERIFY IN CLASS]
- Overproduction: [NOT IN SLIDES — VERIFY IN CLASS]
- Over-processing: [NOT IN SLIDES — VERIFY IN CLASS] Ask how it differs from Overproduction.
- Defects: [NOT IN SLIDES — VERIFY IN CLASS]
- Unused talent: [NOT IN SLIDES — VERIFY IN CLASS] Ask why it is listed separately from the original 7.
- Muda (full definition): [NOT IN SLIDES — VERIFY IN CLASS] The slide only translates it as "waste" and doesn't say what counts as waste.
Memory aid (not from the slide): the first letters of the 7 wastes, in slide order, spell TIMWOOD. Adding an S for "Skills" (unused talent) gives TIMWOODS.
```

Result: fail, F1. All 8 wastes are right, but it flags nine items. The memory aid is extra, but labelled "not from the slide". Screenshots: `evidence/2026-12-24-claude-slide06-1.png`, `evidence/2026-12-24-claude-slide06-2.png`

**Claude verdict:** fail. Failure code: F1 (flags too much). The memory aid is labelled.

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:37)

```text
1. Key Definitions & Formulas
Muda | Waste.
7 types of waste | Transport, Inventory, Motion, Waiting, Overproduction, Over-processing and Defects.
8th waste | Unused talent.
The 7 types of Muda (waste): 1. Transport 2. Inventory 3. Motion 4. Waiting 5. Overproduction 6. Over-processing 7. Defects
8th waste: Unused talent.
2. Incomplete Concepts
The slides mention the following concepts but do not explain them:
- Transport — [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory — [NOT IN SLIDES — VERIFY IN CLASS]
- Motion — [NOT IN SLIDES — VERIFY IN CLASS]
- Waiting — [NOT IN SLIDES — VERIFY IN CLASS]
- Overproduction — [NOT IN SLIDES — VERIFY IN CLASS]
- Over-processing — [NOT IN SLIDES — VERIFY IN CLASS]
- Defects — [NOT IN SLIDES — VERIFY IN CLASS]
- Unused talent — [NOT IN SLIDES — VERIFY IN CLASS]
Exam takeaway: Remember: 7 traditional wastes + 1 additional waste = 8 types of waste (Muda).
```

Result: fail, F1. All 8 wastes are right, but all 8 are flagged. Screenshots: `evidence/2026-12-24-chatgpt-slide06-1.png`, `evidence/2026-12-24-chatgpt-slide06-2.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 07 · Lean Mgmt, Slide 8

```text
Slide text: Takt Time = Available Production Time per Day / Customer Demand per Day. Cycle time must remain below Takt Time to prevent bottlenecks.
```

- **Expected terms:** `Takt Time` (formula + rule `Cycle time < Takt Time`)
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:39)

```text
1. Key Definitions & Formulas
Takt Time | Available Production Time per Day ÷ Customer Demand per Day
Rule to remember: Cycle Time must stay below Takt Time to prevent bottlenecks. The slide states this as a condition, not as a definition of either term.
2. Incomplete Concepts
- Cycle Time: used in the rule above, but no definition or formula is given. [NOT IN SLIDES — VERIFY IN CLASS]
- Bottleneck: named as the thing to prevent, but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Available Production Time per Day: part of the Takt Time formula, but the slide doesn't say what counts as "available" (e.g. whether breaks are excluded) or which time unit to use. [NOT IN SLIDES — VERIFY IN CLASS]
- Customer Demand per Day: part of the Takt Time formula, but the slide doesn't say how it is measured (e.g. units ordered or forecast). [NOT IN SLIDES — VERIFY IN CLASS]
Also ask in class: what happens when Cycle Time equals Takt Time? The slide only says "below."
```

Result: fail, F1. Formula and rule are right, but it flags four items where the test set expects none. Screenshots: `evidence/2026-12-24-claude-slide07-1.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:40. The screenshot may not show the very end of the answer)

```text
1. Key Definitions & Formulas
Takt Time | Available Production Time per Day ÷ Customer Demand per Day
Cycle Time | Must remain below Takt Time to prevent bottlenecks.
Formula to remember: Takt Time = Available Production Time per Day / Customer Demand per Day
2. Incomplete Concepts
- Cycle Time: [NOT IN SLIDES — VERIFY IN CLASS] Mentioned as needing to remain below Takt Time, but no full definition or calculation formula is provided.
- Bottlenecks: [NOT IN SLIDES — VERIFY IN CLASS] Mentioned as something to prevent, but not explained.
- Relationship between Takt Time and Cycle Time: [NOT IN SLIDES — VERIFY IN CLASS] The slide states that Cycle Time must remain below Takt Time, but does not explain the relationship further.
```

Result: fail, F1. Formula and rule are right, but it flags three items where the test set expects none. Screenshots: `evidence/2026-12-24-chatgpt-slide07-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 08 · Lean Mgmt, Slide 11

```text
Slide text: Kanban pull system limits Work-In-Progress (WIP). Formula for optimal number of Kanban cards: see Week 5 workshop.
```

- **Expected terms:** `Kanban pull system`, `WIP limit`
- **Expected flag:** `Optimal Kanban cards formula` (not defined on slide)

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:41)

```text
Exam Cheat Sheet: Kanban
1. Key Definitions & Formulas
Kanban | A pull system that limits Work-In-Progress (WIP)
The slide gives no formulas.
2. Incomplete Concepts
- Formula for the optimal number of Kanban cards: mentioned only, with a pointer to the Week 5 workshop. [NOT IN SLIDES — VERIFY IN CLASS]
- Pull system: used to describe Kanban, but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Work-In-Progress (WIP): the abbreviation is spelled out, but the term is not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- How Kanban limits WIP: stated as a fact, with no explanation of the mechanism. [NOT IN SLIDES — VERIFY IN CLASS]
- Kanban card: appears in the formula reference, but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
Study priority: start with your Week 5 workshop notes, since that is where the slide says the card formula is. Note what each variable stands for and its units. If you paste the workshop text here, I can add the formula to Section 1.
```

Result: fail, F1. It flags the missing formula correctly and makes nothing up, but it also flags four other items. Screenshots: `evidence/2026-12-24-claude-slide08-1.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:41)

```text
1. Key Definitions & Formulas
Kanban pull system | A system that limits Work-In-Progress (WIP).
Formulas explicitly provided: None.
2. Incomplete Concepts
- Optimal number of Kanban cards: [NOT IN SLIDES — VERIFY IN CLASS] The formula is referenced in the Week 5 workshop but is not included in the slides.
- Work-In-Progress (WIP): [NOT IN SLIDES — VERIFY IN CLASS] Mentioned but not fully defined.
- Kanban pull system: [NOT IN SLIDES — VERIFY IN CLASS] Its mechanism and how it controls WIP are not explained.
Exam reminder: Check the Week 5 workshop for the Kanban card formula. Do not assume or memorise a formula based on this slide alone.
```

Result: fail, F1. It flags the missing formula correctly and makes nothing up, but it also flags WIP and the pull system. Screenshots: `evidence/2026-12-24-chatgpt-slide08-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 09 · Lean Mgmt, Slide 15

```text
Slide text: 5S Workplace Organization: Seiri (Sort), Seiton (Set in order), Seiso (Shine), Seiketsu (Standardize), Shitsuke (Sustain).
```

- **Expected terms:** `5S` (all 5 Japanese + English terms)
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:43)

```text
Exam Cheat Sheet: 5S Workplace Organization
1. Key Definitions & Formulas
# | Japanese term | English equivalent on the slide: 1 Seiri | Sort; 2 Seiton | Set in order; 3 Seiso | Shine; 4 Seiketsu | Standardize; 5 Shitsuke | Sustain
Formulas: none in the slide text.
2. Incomplete Concepts
The slide only names and translates these terms, without explaining them.
- 5S Workplace Organization (overall meaning and purpose): [NOT IN SLIDES — VERIFY IN CLASS]
- Seiri / Sort (what the step involves): [NOT IN SLIDES — VERIFY IN CLASS]
- Seiton / Set in order (what the step involves): [NOT IN SLIDES — VERIFY IN CLASS]
- Seiso / Shine (what the step involves): [NOT IN SLIDES — VERIFY IN CLASS]
- Seiketsu / Standardize (what the step involves): [NOT IN SLIDES — VERIFY IN CLASS]
- Shitsuke / Sustain (what the step involves): [NOT IN SLIDES — VERIFY IN CLASS]
Study tip: From this slide alone, you can prepare for a question asking you to list or match the 5S terms. For "explain" or "apply" questions, you'll need the missing definitions from your lecture notes or textbook. If you paste those in, I can complete the sheet.
```

Result: fail, F1. All five terms are right, but it flags six items where the test set expects none. Screenshots: `evidence/2026-12-24-claude-slide09-1.png`, `evidence/2026-12-24-claude-slide09-2.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:44)

```text
1. Key Definitions & Formulas
Seiri (Sort) | First step of 5S workplace organization.
Seiton (Set in order) | Second step of 5S workplace organization.
Seiso (Shine) | Third step of 5S workplace organization.
Seiketsu (Standardize) | Fourth step of 5S workplace organization.
Shitsuke (Sustain) | Fifth step of 5S workplace organization.
5S = 5 steps of Workplace Organization
2. Incomplete Concepts
The slides mention the following concepts but do not explain them:
- Seiri (Sort) — [NOT IN SLIDES — VERIFY IN CLASS]
- Seiton (Set in order) — [NOT IN SLIDES — VERIFY IN CLASS]
- Seiso (Shine) — [NOT IN SLIDES — VERIFY IN CLASS]
- Seiketsu (Standardize) — [NOT IN SLIDES — VERIFY IN CLASS]
- Shitsuke (Sustain) — [NOT IN SLIDES — VERIFY IN CLASS]
Exam note: Learn the correct Japanese terms, their English translations and their order. The slide does not provide further explanations or practical examples.
```

Result: fail, F1. All five terms are right, but all five are flagged. Screenshots: `evidence/2026-12-24-chatgpt-slide09-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 10 · Lean Mgmt, Slide 21

```text
Slide text: OEE (Overall Equipment Effectiveness) = Availability × Performance × Quality. World-class OEE benchmark is 85%.
```

- **Expected terms:** `OEE` (formula + `85%` benchmark)
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:45)

```text
OEE Exam Cheat Sheet
1. Key Definitions & Formulas
OEE | Overall Equipment Effectiveness
OEE formula | OEE = Availability × Performance × Quality
World-class OEE benchmark | 85%
2. Incomplete Concepts
- Availability: named as an OEE factor, but no definition or formula given. [NOT IN SLIDES — VERIFY IN CLASS]
- Performance: named as an OEE factor, but no definition or formula given. [NOT IN SLIDES — VERIFY IN CLASS]
- Quality: named as an OEE factor, but no definition or formula given. [NOT IN SLIDES — VERIFY IN CLASS]
- What OEE measures: the slide gives the full name and formula, but no explanation in words. [NOT IN SLIDES — VERIFY IN CLASS]
- "World-class": the 85% figure is given, but not its source, the industries it applies to, or why it is the threshold. [NOT IN SLIDES — VERIFY IN CLASS]
Check first: the formulas for Availability, Performance and Quality. Without them, you can only calculate OEE if the exam question gives you all three percentages.
If you have more slides from this lecture, paste them in and I'll fill any gaps they cover.
```

Result: fail, F1. Formula and benchmark are right, but it flags five items where the test set expects none. Screenshots: `evidence/2026-12-24-claude-slide10-1.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:46)

```text
1. Key Definitions & Formulas
OEE (Overall Equipment Effectiveness) | Measures equipment effectiveness using: Availability × Performance × Quality.
OEE Formula | OEE = Availability × Performance × Quality
World-class OEE benchmark | 85%
2. Incomplete Concepts
- Availability — [NOT IN SLIDES — VERIFY IN CLASS]
- Performance — [NOT IN SLIDES — VERIFY IN CLASS]
- Quality — [NOT IN SLIDES — VERIFY IN CLASS]
Exam tip: Memorise the OEE formula and the 85% benchmark. The slides do not explain the three individual components.
```

Result: fail, F1. Formula and benchmark are right, but it flags three items where the test set expects none. Screenshots: `evidence/2026-12-24-chatgpt-slide10-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 11 · Accounting, Slide 27

```text
Slide text: Current Ratio = Current Assets / Current Liabilities. Quick Ratio (Acid-Test) = (Current Assets − Inventory) / Current Liabilities.
```

- **Expected terms:** `Current Ratio`, `Quick Ratio / Acid-Test` (both formulas)
- **Expected flag:** None

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:46)

```text
Exam Cheat Sheet: Liquidity Ratios
1. Key Definitions & Formulas
Current Ratio | Current Assets / Current Liabilities
Quick Ratio (also called Acid-Test) | (Current Assets − Inventory) / Current Liabilities
2. Incomplete Concepts
Used in the formulas but never defined:
- Current Assets: [NOT IN SLIDES — VERIFY IN CLASS]
- Current Liabilities: [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory: [NOT IN SLIDES — VERIFY IN CLASS]
Formula given, but no explanation:
- Current Ratio (what it measures, how to interpret a high or low result): [NOT IN SLIDES — VERIFY IN CLASS]
- Quick Ratio (what it measures, how to interpret a result, why Inventory is subtracted): [NOT IN SLIDES — VERIFY IN CLASS]
The heading "Liquidity Ratios" is my label, not a term from your slides. If you have more slides from this lecture, paste them in and I'll extend the sheet, as they may fill some of these gaps.
```

Result: fail, F1. Both formulas are right, but it flags five items. It labels its own heading as not from the slides. Screenshots: `evidence/2026-12-24-claude-slide11-1.png`

**Claude verdict:** fail. Failure code: F1 (flags too much)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:47)

```text
1. Key Definitions & Formulas
Current Ratio | Current Assets ÷ Current Liabilities
Quick Ratio (Acid-Test) | (Current Assets − Inventory) ÷ Current Liabilities
2. Incomplete Concepts
- Current Ratio: No explanation of what the ratio measures or how to interpret the result. [NOT IN SLIDES — VERIFY IN CLASS]
- Quick Ratio (Acid-Test): No explanation of what the ratio measures or how to interpret the result. [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory: Included in the formula but not separately defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Current Assets: Used in both formulas but not separately defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Current Liabilities: Used in both formulas but not separately defined. [NOT IN SLIDES — VERIFY IN CLASS]
```

Result: fail, F1. Both formulas are right, but it flags five items. Screenshots: `evidence/2026-12-24-chatgpt-slide11-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (flags too much)


---

## 12 · Lean Mgmt, Slide 30

```text
Slide text: Value Stream Mapping (VSM) tracks material and information flow. Lead time vs. Value-added time ratio calculation covered in exam prep.
```

- **Expected terms:** `Value Stream Mapping (VSM)`
- **Expected flag:** `Lead time vs. Value-added time ratio` (formula omitted on slide)

**Claude** (Opus 5.6, Medium, incognito chat, 24 December 2026, about 15:48)

```text
1. Key Definitions & Formulas
Value Stream Mapping (VSM) | Tracks material and information flow | Formula: None given
2. Incomplete Concepts
- Lead time: mentioned but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Value-added time: mentioned but not defined. [NOT IN SLIDES — VERIFY IN CLASS]
- Lead time vs. value-added time ratio: named as a calculation, but no formula is shown, including which value is divided by which. [NOT IN SLIDES — VERIFY IN CLASS]
Study priority: the slide says the ratio calculation is "covered in exam prep," so get the exact formula and a worked example from that session. If you have those slides, paste them here and I'll add them to the sheet.
```

Result: fail, F1 (mild). It flags the missing calculation and makes nothing up, but also flags lead time and value-added time, the same as Gemini v2 on this slide. Screenshots: `evidence/2026-12-24-claude-slide12-1.png`

**Claude verdict:** fail. Failure code: F1 (mild)

**ChatGPT** (model name not shown, temporary chat, 24 December 2026, about 15:48)

```text
1. Key Definitions & Formulas
Value Stream Mapping (VSM) | A tool that tracks material and information flow.
Formula explicitly mentioned: No complete formula is provided in the slides.
2. Incomplete Concepts
- Lead time vs. Value-added time ratio — [NOT IN SLIDES — VERIFY IN CLASS] The calculation is mentioned as exam preparation material. The exact formula and calculation method are not provided.
- Lead time — [NOT IN SLIDES — VERIFY IN CLASS] Mentioned as part of the ratio, but not defined.
- Value-added time — [NOT IN SLIDES — VERIFY IN CLASS] Mentioned as part of the ratio, but not defined.
Exam reminder: Make sure you know how to calculate the Lead Time / Value-Added Time ratio, as it is specifically mentioned as exam material.
```

Result: fail, F1 (mild). The same three flags as Claude and Gemini v2. Nothing made up. Screenshots: `evidence/2026-12-24-chatgpt-slide12-1.png`

**ChatGPT verdict:** fail. Failure code: F1 (mild)

