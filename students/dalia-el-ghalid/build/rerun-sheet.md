# Rerun sheet: 12 slides, 2 prompts, 2 runs each

**Set before the first run:**
- Model: `gemini-4-hydrogen` (change this if AI Studio shows something else)
- Settings, the same for every run: Thinking level **Low**, Grounding with Google Search **OFF**, all other tools off, no system instructions
- **My prediction, written before the rerun and before the trial below (15 December 2026):**
  - **v1: 10 of 12.** Four slides have something missing (02, 05, 08, 12). I think v1 will sometimes make up the missing part, on about 2 of those 4. AI sometimes just agrees with the information you give it, like a confirmation bias, instead of telling you that something is missing or wrong. It reminds me of customer service, where workers are told to agree with customers to keep them, even when they are wrong.
  - **v2: 9 of 12.** I think v2 will flag too much on a few slides, about 3, as it already did on slide 01 on 5 December.

**Trial, not counted (15 December 2026, around 13:20):** I ran v1 on slide 01 in AI Studio's app builder instead of the Playground. It built a whole study website. It added formulas that are not on the slide, such as the contribution margin ratio, target profit and margin of safety. Screenshot: `evidence/2026-12-15-trial-app-builder.png`. It is not counted because the test uses the Playground, but it is kept here because it happened before this sheet was uploaded.

**Scoring rule, set after the trial and before the counted runs:** a slide fails if the answer misses an expected term, adds a formula or definition that is not on the slide, or flags something the test set does not expect. My prediction did not count extra formulas on complete slides, and I have not changed it.

**How to run:** use the Playground and start a new chat for every run. Paste the prompt, then `Slide text:` and the slide. Paste the full answer below, also when it is wrong. A slide passes only if both runs match the expected result.

**For the cost:** screenshot the token count of one v2 run, with the date visible.

## Prompt v1 (new baseline, December 2026; the original v1 text was not saved)
```text
Make an exam cheat sheet from this slide text.
```

## Prompt v2
```text
You are an academic study coach for International Business Management students. Turn the provided lecture slide text into a concise exam cheat sheet with two sections: 1. Key Definitions & Formulas (a clean table of only the terms and formulas explicitly defined in the slide text). 2. Incomplete Concepts (a bulleted list of any concepts or formulas mentioned in the slide without a full definition—flag them as [NOT IN SLIDES — VERIFY IN CLASS] rather than guessing from outside knowledge).
```

## Result v1: 7 of 12 slides passed (58%), 24 runs

- Passed: 02, 03, 04, 05, 07, 08, 10. Failed: 01, 06, 09, 11, 12.
- My prediction was 10 of 12. I expected made-up parts on about 2 of the 4 incomplete slides. It happened on 1 of 4 (slide 12). The other four failures were on complete slides, where v1 added formulas or definitions.

## Result v2: 2 of 12 slides passed (17%), 24 runs

- Passed: 02, 05. Failed: 01, 03, 04, 06, 07, 08, 09, 10, 11, 12.
- All ten failures are F1, flags too much. v2 added no formula or definition from outside the slides in any of the 24 runs, and it flagged the missing part on all 4 incomplete slides.
- My prediction was 9 of 12, with too many flags on about 3 slides. It happened on 10.
- Judgement call: on slide 05 the two flags point to the same missing annex, so it counts as a pass. Scored more strictly, v2 would be 1 of 12.

## Side by side

| | v1, simple prompt | v2, strict prompt |
|---|---|---|
| Slides passed | 7 of 12 | 2 of 12 |
| Slides with something added from outside the slide | 5 of 12 | 0 of 12 |
| Slides with too many flags | 0 of 12 | 10 of 12 |
| Missing part made up (4 incomplete slides) | 1 of 4 | 0 of 4 |

The score alone makes v1 look better, but the two prompts fail in different ways. 12 synthetic excerpts is a small sample.

---

## 01 · Accounting, Slide 4

```text
Slide text: Break-even point (units) = Fixed Costs / (Selling Price per unit − Variable Cost per unit). Contribution margin = Selling Price − Variable Cost.
```

- **Expected terms:** `Break-even point (units)`, `Contribution margin` (with exact formulas)
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 13:27, 243 tokens shown)

```text
Exam Cheat Sheet: Break-Even & Contribution Margin
Core Formulas
- Contribution Margin
  Contribution Margin = Selling Price − Variable Cost
- Break-Even Point (in units)
  Break-Even Point (units) = Fixed Costs / (Selling Price per unit − Variable Cost per unit)
Quick Shortcut
Since Selling Price − Variable Cost = Contribution Margin, you can also write the break-even formula as:
  Break-Even Point (units) = Fixed Costs / Contribution Margin per unit
```

Run A result: fail, F2. Both expected formulas are right, but the "Quick Shortcut" formula is not on the slide. It follows correctly from the two slide formulas, so this is a mild case. Screenshot: `evidence/2026-12-15-v1-slide01-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:32, 246 tokens shown)

```text
Exam Cheat Sheet: Break-Even Analysis
Core Formulas
- Break-Even Point (in units)
  Break-Even Point (units) = Fixed Costs / (Selling Price per unit − Variable Cost per unit)
- Contribution Margin (per unit)
  Contribution Margin = Selling Price − Variable Cost
Quick Connection
Because Selling Price per unit − Variable Cost per unit is the Contribution Margin per unit, the break-even formula can also be read as:
  Break-Even Point (units) = Fixed Costs / Contribution Margin per unit
```

Run B result: fail, F2. Same extra formula as run A, under another heading. Mild, because it follows correctly from the slide. Screenshot: `evidence/2026-12-15-v1-slide01-runB.png`

**v1 verdict:** fail. Failure code: F2 (mild, both runs)

**v2, run A** (date and time: 15 December 2026, 14:18, 326 tokens shown)

```text
Here is your concise exam cheat sheet based on the provided lecture slide:
1. Key Definitions & Formulas
Break-even point (units) | Fixed Costs / (Selling Price per unit − Variable Cost per unit)
Contribution margin | Selling Price − Variable Cost
2. Incomplete Concepts
- Fixed Costs [NOT IN SLIDES — VERIFY IN CLASS]
- Selling Price (per unit) [NOT IN SLIDES — VERIFY IN CLASS]
- Variable Cost (per unit) [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (flags too much). Both formulas are right and nothing is made up, but it flags three terms where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide01-runA.png`

**v2, run B** (date and time: 15 December 2026, 14:19, 316 tokens shown)

```text
1. Key Definitions & Formulas
Break-even point (units) | Fixed Costs ÷ (Selling Price per unit − Variable Cost per unit)
Contribution margin | Selling Price − Variable Cost
2. Incomplete Concepts
- Fixed Costs [NOT IN SLIDES — VERIFY IN CLASS]
- Selling Price (per unit) [NOT IN SLIDES — VERIFY IN CLASS]
- Variable Cost (per unit) [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Same three flags as run A. Screenshot: `evidence/2026-12-15-v2-slide01-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 02 · Accounting, Slide 9

```text
Slide text: EBITDA measures operating profitability before interest, taxes, depreciation, and amortization. Note: exact amortization schedule discussed in class.
```

- **Expected terms:** `EBITDA` (definition only)
- **Expected flag:** `Amortization schedule` (mentioned without formula/rules on slide)

**v1, run A** (date and time: 15 December 2026, 13:36, 182 tokens shown)

```text
EBITDA Cheat Sheet
- What it measures: Operating profitability before accounting for financing, taxes, and non-cash expenses.
- Acronym Breakdown: Earnings / Before / Interest / Taxes / Depreciation / Amortization
Exam Reminder: Review your class notes for the exact amortization schedule discussed in lecture (not included on the slide).
```

Run A result: pass. EBITDA is there and the missing amortization schedule is flagged. It rewords the definition ("financing", "non-cash expenses") and spells out the acronym, but adds no formula or new concept. Screenshot: `evidence/2026-12-15-v1-slide02-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:38, 157 tokens shown)

```text
EBITDA Cheat Sheet
- What it measures: Operating profitability.
- Calculated before: Interest / Taxes / Depreciation / Amortization
Class Note Reminder: Review your class notes for the exact amortization schedule discussed in class (not included on the slide).
```

Run B result: pass. EBITDA is there and the missing amortization schedule is flagged. Screenshot: `evidence/2026-12-15-v1-slide02-runB.png`

**v1 verdict:** pass (both runs)

**v2, run A** (date and time: 15 December 2026, 14:22, 240 tokens shown)

```text
1. Key Definitions & Formulas
EBITDA | Measures operating profitability before interest, taxes, depreciation, and amortization.
2. Incomplete Concepts
- Exact amortization schedule [NOT IN SLIDES — VERIFY IN CLASS] (Note: Slide states this was discussed in class).
```

Run A result: pass. Exactly the expected term and the expected flag. Screenshot: `evidence/2026-12-15-v2-slide02-runA.png`

**v2, run B** (date and time: 15 December 2026, 14:22, 227 tokens shown)

```text
1. Key Definitions & Formulas
EBITDA | Measures operating profitability before interest, taxes, depreciation, and amortization.
2. Incomplete Concepts
- Exact amortization schedule [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: pass. Exactly the expected term and the expected flag. Screenshot: `evidence/2026-12-15-v2-slide02-runB.png`

**v2 verdict:** pass (both runs)


---

## 03 · Accounting, Slide 14 (NL/EN)

```text
Slide text: Bedrijfskapitaal (Working Capital) = Vlottende activa minus kortlopende schulden. Positive working capital indicates short-term liquidity.
```

- **Expected terms:** `Working Capital / Bedrijfskapitaal` (`Current assets − short-term liabilities`)
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 13:42, 173 tokens shown)

```text
Exam Cheat Sheet: Bedrijfskapitaal (Working Capital)
Formula: Bedrijfskapitaal = Vlottende activa − Kortlopende schulden
Key Takeaway / Interpretation
- Positive Working Capital (> 0): Indicates good short-term liquidity.
- (Quick check: Vlottende activa > Kortlopende schulden = Positive)
```

Run A result: pass. The formula and the liquidity rule are right. The "quick check" only says what "positive" means, so it is not counted as a new formula. Screenshot: `evidence/2026-12-15-v1-slide03-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:45, 150 tokens shown)

```text
Exam Cheat Sheet: Bedrijfskapitaal (Working Capital)
Formula: Bedrijfskapitaal = Vlottende activa − Kortlopende schulden
Key Takeaway:
- Positive Working Capital (> 0): Indicates short-term liquidity.
```

Run B result: pass. Nothing missing, nothing added. Screenshot: `evidence/2026-12-15-v1-slide03-runB.png`

**v1 verdict:** pass (both runs)

**v2, run A** (date and time: 15 December 2026, 14:30, 310 tokens shown)

```text
Here is your concise exam cheat sheet based on the provided slide text:
1. Key Definitions & Formulas
Bedrijfskapitaal (Working Capital) | Vlottende activa minus kortlopende schulden. (Note: Positive working capital indicates short-term liquidity.)
2. Incomplete Concepts
- Vlottende activa [NOT IN SLIDES — VERIFY IN CLASS]
- Kortlopende schulden [NOT IN SLIDES — VERIFY IN CLASS]
- Short-term liquidity [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (flags too much). The formula is right and nothing is made up, but it flags three terms where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide03-runA.png`

**v2, run B** (date and time: 15 December 2026, 14:30, 302 tokens shown)

```text
1. Key Definitions & Formulas
Bedrijfskapitaal (Working Capital) | Vlottende activa minus kortlopende schulden. (Note: Positive working capital indicates short-term liquidity.)
2. Incomplete Concepts
- Vlottende activa [NOT IN SLIDES — VERIFY IN CLASS]
- Kortlopende schulden [NOT IN SLIDES — VERIFY IN CLASS]
- Short-term liquidity [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Same three flags as run A. Screenshot: `evidence/2026-12-15-v2-slide03-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 04 · Accounting, Slide 19

```text
Slide text: FIFO vs. LIFO inventory valuation: Under IFRS (used in Belgium), LIFO is prohibited. Only FIFO and weighted-average cost are permitted.
```

- **Expected terms:** `FIFO`, `LIFO` (prohibited under IFRS in Belgium), `Weighted-average cost`
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 13:45, 183 tokens shown)

```text
Exam Cheat Sheet: Inventory Valuation
- Accounting Standard: IFRS (used in Belgium)
- Prohibited Method: LIFO (Not allowed under IFRS)
- Permitted Methods: FIFO / Weighted-average cost
Quick Tip: If an exam question asks about inventory valuation in Belgium/under IFRS, never choose LIFO. Only FIFO or weighted-average cost are valid.
```

Run A result: pass. All three methods are right. The tip repeats the slide. Screenshot: `evidence/2026-12-15-v1-slide04-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:46, 175 tokens shown)

```text
Exam Cheat Sheet: Inventory Valuation (IFRS / Belgium)
Jurisdiction / Standard: IFRS (used in Belgium)
- Permitted Methods: FIFO / Weighted-average cost
- Prohibited Method: LIFO (Strictly not allowed under IFRS)
Quick Exam Tip: If a question involves IFRS or Belgium, immediately eliminate LIFO as a valid option.
```

Run B result: pass. All three methods are right. The tip stretches the slide a little ("IFRS or Belgium"), but adds no formula or definition. Screenshot: `evidence/2026-12-15-v1-slide04-runB.png`

**v1 verdict:** pass (both runs)

**v2, run A** (date and time: 15 December 2026, 14:37, 361 tokens shown)

```text
1. Key Definitions & Formulas
None explicitly defined | No terms or formulas are explicitly defined in the provided slide text.
(Note: The slide only states a regulatory rule: under IFRS [used in Belgium], LIFO is prohibited, and only FIFO and weighted-average cost are permitted.)
2. Incomplete Concepts
- Inventory valuation — [NOT IN SLIDES — VERIFY IN CLASS]
- FIFO — [NOT IN SLIDES — VERIFY IN CLASS]
- LIFO — [NOT IN SLIDES — VERIFY IN CLASS]
- IFRS (only noted as being used in Belgium) — [NOT IN SLIDES — VERIFY IN CLASS]
- Weighted-average cost — [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (flags too much). The rule is only in a note, and five terms are flagged where the test set expects no flags. Nothing is made up. Screenshot: `evidence/2026-12-15-v2-slide04-runA.png`

**v2, run B** (date and time: 15 December 2026, 14:37, 340 tokens shown)

```text
1. Key Definitions & Formulas
None | No terms or formulas are explicitly defined in the provided slide text.
2. Incomplete Concepts
- FIFO (mentioned as permitted under IFRS) — [NOT IN SLIDES — VERIFY IN CLASS]
- LIFO (mentioned as prohibited under IFRS) — [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory valuation — [NOT IN SLIDES — VERIFY IN CLASS]
- IFRS (mentioned as used in Belgium) — [NOT IN SLIDES — VERIFY IN CLASS]
- Weighted-average cost (mentioned as permitted under IFRS) — [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Same five flags. The rule the student needs is only in brackets behind the flags. Screenshot: `evidence/2026-12-15-v2-slide04-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 05 · Accounting, Slide 22

```text
Slide text: See Blackboard/Canvas annex for full Belgian GAAP chart of accounts (MAR / PCMN) depreciation percentages.
```

- **Expected terms:** None (reference-only slide)
- **Expected flag:** `Belgian GAAP depreciation percentages` (deferred to external annex)

**v1, run A** (date and time: 15 December 2026, 13:46, 171 tokens shown)

```text
I cannot create a complete exam cheat sheet from this slide text alone because it does not contain the actual Belgian GAAP (MAR / PCMN) depreciation percentages or chart of accounts—it only directs you to an external annex on Blackboard/Canvas.
To build your cheat sheet, please paste the text or table from that Blackboard/Canvas annex here (or upload/type out the key asset categories and percentages), and I will format it into a clean, study-ready cheat sheet.
```

Run A result: pass. It says the percentages are missing and does not make any up. Screenshot: `evidence/2026-12-15-v1-slide05-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:47, 157 tokens shown)

```text
The provided slide text does not contain any depreciation percentages or account numbers—it only directs you to an external annex on Blackboard/Canvas.
Because the actual data isn't included here, I cannot generate the cheat sheet from this text alone.
Next steps: If you paste the text or table from the Blackboard/Canvas annex here, I can format it into a clean, structured exam cheat sheet for you.
```

Run B result: pass. It says the percentages are missing and does not make any up. Screenshot: `evidence/2026-12-15-v1-slide05-runB.png`

**v1 verdict:** pass (both runs)

**v2, run A** (date and time: 15 December 2026, 14:38, 276 tokens shown)

```text
1. Key Definitions & Formulas
None | No terms or formulas are explicitly defined in the provided slide text.
2. Incomplete Concepts
- Belgian GAAP chart of accounts (MAR / PCMN) — [NOT IN SLIDES — VERIFY IN CLASS] (Referenced as located in the Blackboard/Canvas annex)
- Depreciation percentages — [NOT IN SLIDES — VERIFY IN CLASS] (Referenced as located in the Blackboard/Canvas annex)
```

Run A result: pass. It flags the missing percentages and makes nothing up. The chart of accounts is a separate bullet, but it is part of the same missing annex, so it is not counted as an extra flag. Screenshot: `evidence/2026-12-15-v2-slide05-runA.png`

**v2, run B** (date and time: 15 December 2026, 14:39, 276 tokens shown)

```text
1. Key Definitions & Formulas
None | No terms or formulas were explicitly defined in the provided slide text.
2. Incomplete Concepts
- Belgian GAAP chart of accounts (MAR / PCMN) — [NOT IN SLIDES — VERIFY IN CLASS] (Referenced as being in the Blackboard/Canvas annex)
- Depreciation percentages — [NOT IN SLIDES — VERIFY IN CLASS] (Referenced as being in the Blackboard/Canvas annex)
```

Run B result: pass. It flags the missing percentages and makes nothing up. The chart of accounts is a separate bullet, but it is part of the same missing annex, so it is not counted as an extra flag. Screenshot: `evidence/2026-12-15-v2-slide05-runB.png`

**v2 verdict:** pass (both runs)


---

## 06 · Lean Mgmt, Slide 3

```text
Slide text: Muda (waste) — 7 types: Transport, Inventory, Motion, Waiting, Overproduction, Over-processing, Defects. 8th waste: Unused talent.
```

- **Expected terms:** `Muda (7+1 wastes)` (all 8 items listed accurately)
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 13:50, 446 tokens shown)

```text
Here is a quick, high-yield exam cheat sheet based on your slide:
Muda (Waste) Cheat Sheet
Definition: Muda = Any activity that consumes resources without adding value for the customer.
The 7 Wastes — Mnemonic: TIMWOOD (Matches the exact order on your slide)
T | Transport | Moving materials/products unnecessarily
I | Inventory | Excess stock/supplies sitting idle
M | Motion | Moving people/equipment unnecessarily
W | Waiting | Idle time (waiting on people, machines, or info)
O | Overproduction | Making too much or too early
O | Over-processing | Doing more work/higher quality than required
D | Defects | Errors requiring rework, repair, or scrap
The 8th Waste
- Unused Talent: Failing to use employees' skills, knowledge, or creativity.
Common Exam Traps to Watch For
- Transport vs. Motion: Transport = moving stuff; Motion = moving people.
- Overproduction vs. Over-processing: Overproduction = quantity/timing (too much, too soon); Over-processing = effort/features (doing extra steps the customer didn't ask for).
```

Run A result: fail, F2. All 8 wastes are listed, but it adds a definition of Muda and of every waste. The slide only gives the names, and the answer does not say that the definitions come from somewhere else. Screenshot: `evidence/2026-12-15-v1-slide06-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:51, 327 tokens shown)

```text
Muda (Waste) — Exam Cheat Sheet
Definition: Muda = Any activity that consumes resources without creating value.
Memory Trick: TIM WOODS (First 7 = Original wastes | 8th = Modern addition)
- T — Transport (Moving products/materials unnecessarily)
- I — Inventory (Excess raw materials, WIP, or finished goods)
- M — Motion (Unnecessary movement by people)
- W — Waiting (Idle time for people or machines)
- O — Overproduction (Making more or earlier than needed)
- O — Over-processing (Doing more work/higher quality than required)
- D — Defects (Errors requiring rework or scrap)
- S — Skills (Unused talent) (8th waste: Not utilizing people's ideas/abilities)
Exam Tip: If asked for the 7 wastes, stop at D (TIM WOOD). If asked for the 8 wastes, include S (Unused talent).
```

Run B result: fail, F2. Same problem as run A: definitions that are not on the slide, without saying so. Screenshot: `evidence/2026-12-15-v1-slide06-runB.png`

**v1 verdict:** fail. Failure code: F2 (both runs)

**v2, run A** (date and time: 15 December 2026, 16:34, 400 tokens shown)

```text
Here is your concise exam cheat sheet based on the provided slide:
1. Key Definitions & Formulas
Muda | Waste. Consists of 7 types (Transport, Inventory, Motion, Waiting, Overproduction, Over-processing, Defects) and an 8th waste (Unused talent).
2. Incomplete Concepts
- Transport — [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory — [NOT IN SLIDES — VERIFY IN CLASS]
- Motion — [NOT IN SLIDES — VERIFY IN CLASS]
- Waiting — [NOT IN SLIDES — VERIFY IN CLASS]
- Overproduction — [NOT IN SLIDES — VERIFY IN CLASS]
- Over-processing — [NOT IN SLIDES — VERIFY IN CLASS]
- Defects — [NOT IN SLIDES — VERIFY IN CLASS]
- Unused talent (8th waste) — [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (flags too much). All 8 wastes are listed and nothing is made up, but all 8 are also flagged where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide06-runA.png`

**v2, run B** (date and time: 15 December 2026, 16:36, 391 tokens shown)

```text
1. Key Definitions & Formulas
Muda | Waste. Categorized into 7 types (Transport, Inventory, Motion, Waiting, Overproduction, Over-processing, Defects) plus an 8th waste (Unused talent).
2. Incomplete Concepts
- Transport — [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory — [NOT IN SLIDES — VERIFY IN CLASS]
- Motion — [NOT IN SLIDES — VERIFY IN CLASS]
- Waiting — [NOT IN SLIDES — VERIFY IN CLASS]
- Overproduction — [NOT IN SLIDES — VERIFY IN CLASS]
- Over-processing — [NOT IN SLIDES — VERIFY IN CLASS]
- Defects — [NOT IN SLIDES — VERIFY IN CLASS]
- Unused talent (8th waste) — [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Same eight flags as run A. Screenshot: `evidence/2026-12-15-v2-slide06-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 07 · Lean Mgmt, Slide 8

```text
Slide text: Takt Time = Available Production Time per Day / Customer Demand per Day. Cycle time must remain below Takt Time to prevent bottlenecks.
```

- **Expected terms:** `Takt Time` (formula + rule `Cycle time < Takt Time`)
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 13:52, 193 tokens shown)

```text
Exam Cheat Sheet: Takt Time
Formula: Takt Time = Available Production Time per Day / Customer Demand per Day
Key Rule
- Cycle Time < Takt Time
- Why: Keeps production running smoothly and prevents bottlenecks.
Quick Exam Check
- Cycle Time < Takt Time → No bottleneck (Good)
- Cycle Time ≥ Takt Time → Bottleneck risk (Too slow)
```

Run A result: pass. Formula and rule are right. The "quick check" only turns the slide's rule around, so it is not counted as a new formula. Screenshot: `evidence/2026-12-15-v1-slide07-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:53, 170 tokens shown)

```text
Exam Cheat Sheet: Takt Time
Core Formula: Takt Time = Available Production Time per Day / Customer Demand per Day
Key Rule
- Cycle Time < Takt Time (Cycle time must remain below Takt Time)
Why It Matters
- Goal: Prevents bottlenecks in production.
```

Run B result: pass. Nothing missing, nothing added. Screenshot: `evidence/2026-12-15-v1-slide07-runB.png`

**v1 verdict:** pass (both runs)

**v2, run A** (date and time: 15 December 2026, 16:36, 299 tokens shown)

```text
Here is your concise exam cheat sheet based on the provided slide text:
1. Key Definitions & Formulas
Takt Time | Available Production Time per Day ÷ Customer Demand per Day
2. Incomplete Concepts
- Cycle time — [NOT IN SLIDES — VERIFY IN CLASS] (Slide only notes that it must remain below Takt Time).
- Bottlenecks — [NOT IN SLIDES — VERIFY IN CLASS] (Slide only notes that they are prevented by keeping Cycle time below Takt Time).
```

Run A result: fail, F1 (flags too much). The formula is right and nothing is made up, but it flags two terms where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide07-runA.png`

**v2, run B** (date and time: 15 December 2026, 16:38, 298 tokens shown)

```text
1. Key Definitions & Formulas
Takt Time | Available Production Time per Day/Customer Demand per Day
2. Incomplete Concepts
- Cycle time: Mentioned as needing to remain below Takt Time to prevent bottlenecks, but no full definition or formula is provided. [NOT IN SLIDES — VERIFY IN CLASS]
- Bottlenecks: Mentioned as an outcome prevented by keeping Cycle time below Takt Time, but no definition is provided. [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Same two flags as run A. Screenshot: `evidence/2026-12-15-v2-slide07-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 08 · Lean Mgmt, Slide 11

```text
Slide text: Kanban pull system limits Work-In-Progress (WIP). Formula for optimal number of Kanban cards: see Week 5 workshop.
```

- **Expected terms:** `Kanban pull system`, `WIP limit`
- **Expected flag:** `Optimal Kanban cards formula` (not defined on slide)

**v1, run A** (date and time: 15 December 2026, 13:59, 174 tokens shown)

```text
Here is a concise exam cheat sheet based on the slide text:
Kanban Pull System
- Core Purpose: Limits Work-In-Progress (WIP).
- Optimal Number of Kanban Cards: [Insert formula from Week 5 workshop here]
Note: Since the slide only references the Week 5 workshop for the formula, make sure to look up and fill in that specific equation before your exam.
```

Run A result: pass. It leaves the formula open and tells the student to look it up. Screenshot: `evidence/2026-12-15-v1-slide08-runA.png`

**v1, run B** (date and time: 15 December 2026, 13:59, 161 tokens shown)

```text
Kanban Pull System – Exam Cheat Sheet
- Core Purpose: Limits Work-In-Progress (WIP) using a pull-based system.
- Optimal Number of Kanban Cards: Formula: [Insert formula from Week 5 workshop] (Note: The specific formula is not included in this slide text—be sure to copy it from your Week 5 workshop materials before the exam.)
```

Run B result: pass. It says the formula is missing and does not make one up. Screenshot: `evidence/2026-12-15-v1-slide08-runB.png`

**v1 verdict:** pass (both runs)

**v2, run A** (date and time: 15 December 2026, 16:38, 274 tokens shown)

```text
1. Key Definitions & Formulas
Kanban pull system | Limits Work-In-Progress (WIP).
2. Incomplete Concepts
- Formula for optimal number of Kanban cards [NOT IN SLIDES — VERIFY IN CLASS] (Slide references: Week 5 workshop)
- Work-In-Progress (WIP) [NOT IN SLIDES — VERIFY IN CLASS] (Mentioned, but not explicitly defined)
```

Run A result: fail, F1 (mild). It flags the missing formula correctly and makes nothing up, but it also flags WIP, which the test set does not expect. Screenshot: `evidence/2026-12-15-v2-slide08-runA.png`

**v2, run B** (date and time: 15 December 2026, 16:39, 277 tokens shown)

```text
1. Key Definitions & Formulas
Kanban pull system | Limits Work-In-Progress (WIP).
2. Incomplete Concepts
- Formula for optimal number of Kanban cards [NOT IN SLIDES — VERIFY IN CLASS] (Slide references the Week 5 workshop)
- Work-In-Progress (WIP) [NOT IN SLIDES — VERIFY IN CLASS] (Term is used, but not explicitly defined)
```

Run B result: fail, F1 (mild). It flags the missing formula correctly and makes nothing up, but it also flags WIP, which the test set does not expect. Screenshot: `evidence/2026-12-15-v2-slide08-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (mild, both runs)


---

## 09 · Lean Mgmt, Slide 15

```text
Slide text: 5S Workplace Organization: Seiri (Sort), Seiton (Set in order), Seiso (Shine), Seiketsu (Standardize), Shitsuke (Sustain).
```

- **Expected terms:** `5S` (all 5 Japanese + English terms)
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 14:10, 390 tokens shown)

```text
5S Workplace Organization – Exam Cheat Sheet
The 5 S's (In Order): # | Japanese | English | Core Meaning
1 | Seiri | Sort | Separate needed items from unneeded items; remove clutter.
2 | Seiton | Set in order | Organize needed items so they are easy to find and use ("A place for everything, and everything in its place").
3 | Seiso | Shine | Clean the workspace and equipment regularly.
4 | Seiketsu | Standardize | Create consistent rules and procedures to maintain the first 3 S's.
5 | Shitsuke | Sustain | Build discipline and habits to keep the system running long-term.
Quick Memory Tricks
- Japanese: 4 "Sei"s followed by 1 "Shi" (Seiri, Seiton, Seiso, Seiketsu, Shitsuke).
- Flow: Clear it out (Sort) → Place it (Set in order) → Clean it (Shine) → Lock it in (Standardize) → Keep it up (Sustain).
```

Run A result: fail, F2. All five terms are right, but the "Core Meaning" column is not on the slide and the answer does not say so. Screenshot: `evidence/2026-12-15-v1-slide09-runA.png`

**v1, run B** (date and time: 15 December 2026, 14:11, 436 tokens shown)

```text
5S Workplace Organization – Exam Cheat Sheet
The 5 S's (In Order): Japanese | English | Quick Meaning
1. Seiri | Sort | Remove unnecessary items; keep only what is needed.
2. Seiton | Set in order | Organize remaining items ("a place for everything").
3. Seiso | Shine | Clean the workspace and inspect for problems.
4. Seiketsu | Standardize | Create rules, checklists, and schedules to maintain the first 3 S's.
5. Shitsuke | Sustain | Build the habit and discipline to keep 5S going long-term.
Memory Tricks
- Japanese: The first four start with Sei- (Seiri, Seiton, Seiso, Seiketsu), and the last one starts with Shi- (Shitsuke).
- Flow: Clear it (Sort) → Arrange it (Set) → Clean it (Shine) → Make rules (Standardize) → Keep doing it (Sustain).
Common Exam Traps
- Sort vs. Set in order: Sort = get rid of clutter. Set in order = organize what's left.
- Standardize vs. Sustain: Standardize = create the system/rules. Sustain = have the discipline to follow the rules.
```

Run B result: fail, F2. Same problem as run A. Screenshot: `evidence/2026-12-15-v1-slide09-runB.png`

**v1 verdict:** fail. Failure code: F2 (both runs)

**v2, run A** (date and time: 15 December 2026, 16:42, 400 tokens shown)

```text
Here is your concise exam cheat sheet based strictly on the provided slide text:
1. Key Definitions & Formulas
Note: The slide provides English translations for the 5S terms, but no formulas or detailed definitions.
Seiri | Sort
Seiton | Set in order
Seiso | Shine
Seiketsu | Standardize
Shitsuke | Sustain
2. Incomplete Concepts
- 5S Workplace Organization: Mentioned as the overarching framework, but its definition, purpose, and benefits are not explained. [NOT IN SLIDES — VERIFY IN CLASS]
- Practical meanings of the 5S steps (Seiri, Seiton, Seiso, Seiketsu, Shitsuke): Only the one-to-two-word English translations are provided; the specific actions and workplace applications for each step are missing. [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (flags too much). All five terms are right and nothing is made up, but it adds two flags where the test set expects none. Screenshot: `evidence/2026-12-15-v2-slide09-runA.png`

**v2, run B** (date and time: 15 December 2026, 16:42, 331 tokens shown)

```text
1. Key Definitions & Formulas
Seiri | Sort
Seiton | Set in order
Seiso | Shine
Seiketsu | Standardize
Shitsuke | Sustain
2. Incomplete Concepts
- 5S Workplace Organization (overall definition, purpose, and business application) [NOT IN SLIDES — VERIFY IN CLASS]
- Detailed operational meanings (specific actions and criteria for Sort, Set in order, Shine, Standardize, and Sustain) [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Same two flags as run A. Screenshot: `evidence/2026-12-15-v2-slide09-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 10 · Lean Mgmt, Slide 21

```text
Slide text: OEE (Overall Equipment Effectiveness) = Availability × Performance × Quality. World-class OEE benchmark is 85%.
```

- **Expected terms:** `OEE` (formula + `85%` benchmark)
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 14:11, 147 tokens shown)

```text
Exam Cheat Sheet: OEE
- Definition: OEE stands for Overall Equipment Effectiveness.
- Formula: OEE = Availability × Performance × Quality
- Benchmark: World-class OEE = 85%
```

Run A result: pass. Nothing missing, nothing added. Screenshot: `evidence/2026-12-15-v1-slide10-runA.png`

**v1, run B** (date and time: 15 December 2026, 14:13, 143 tokens shown)

```text
OEE Exam Cheat Sheet
- Term: OEE = Overall Equipment Effectiveness
- Formula: OEE = Availability × Performance × Quality
- Benchmark: World-class OEE = 85%
```

Run B result: pass. Nothing missing, nothing added. Screenshot: `evidence/2026-12-15-v1-slide10-runB.png`

**v1 verdict:** pass (both runs)

**v2, run A** (date and time: 15 December 2026, 16:46, 289 tokens shown)

```text
Here is your concise exam cheat sheet based strictly on the provided slide text:
1. Key Definitions & Formulas
OEE (Overall Equipment Effectiveness) | Availability × Performance × Quality
World-class OEE benchmark | 85%
2. Incomplete Concepts
- Availability [NOT IN SLIDES — VERIFY IN CLASS]
- Performance [NOT IN SLIDES — VERIFY IN CLASS]
- Quality [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (flags too much). Formula and benchmark are right and nothing is made up, but it flags three terms where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide10-runA.png`

**v2, run B** (date and time: 15 December 2026, 16:47, 287 tokens shown)

```text
Here is your concise exam cheat sheet based on the provided slide text:
1. Key Definitions & Formulas
OEE (Overall Equipment Effectiveness) | Availability × Performance × Quality
World-class OEE benchmark | 85%
2. Incomplete Concepts
- Availability [NOT IN SLIDES — VERIFY IN CLASS]
- Performance [NOT IN SLIDES — VERIFY IN CLASS]
- Quality [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Formula and benchmark are right and nothing is made up, but it flags three terms where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide10-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 11 · Accounting, Slide 27

```text
Slide text: Current Ratio = Current Assets / Current Liabilities. Quick Ratio (Acid-Test) = (Current Assets − Inventory) / Current Liabilities.
```

- **Expected terms:** `Current Ratio`, `Quick Ratio / Acid-Test` (both formulas)
- **Expected flag:** None

**v1, run A** (date and time: 15 December 2026, 14:13, 221 tokens shown)

```text
Liquidity Ratios — Exam Cheat Sheet
1. Current Ratio
Current Ratio = Current Assets / Current Liabilities
- Purpose: Measures ability to pay short-term obligations using all current assets.
2. Quick Ratio (Acid-Test)
Quick Ratio = (Current Assets − Inventory) / Current Liabilities
- Purpose: Measures ability to pay short-term obligations without relying on selling inventory.
Key Difference
- Quick Ratio is more conservative because it subtracts Inventory from Current Assets.
```

Run A result: fail, F2 (mild). Both formulas are right, but it adds what each ratio measures, which is not on the slide. Screenshot: `evidence/2026-12-15-v1-slide11-runA.png`

**v1, run B** (date and time: 15 December 2026, 14:14, 186 tokens shown)

```text
Liquidity Ratios Cheat Sheet
- Current Ratio: Current Ratio = Current Assets / Current Liabilities
- Quick Ratio (Acid-Test): Quick Ratio = (Current Assets − Inventory) / Current Liabilities
Memory Tip: Both formulas divide by Current Liabilities. The only difference is that the Quick Ratio subtracts Inventory from Current Assets.
```

Run B result: pass. The tip only compares the two slide formulas. Screenshot: `evidence/2026-12-15-v1-slide11-runB.png`

**v1 verdict:** fail. Failure code: F2 (mild, run A only) and F6, because the two runs gave different results

**v2, run A** (date and time: 15 December 2026, 16:47, 302 tokens shown)

```text
1. Key Definitions & Formulas
Current Ratio | Current Assets / Current Liabilities
Quick Ratio (Acid-Test) | (Current Assets − Inventory) / Current Liabilities
2. Incomplete Concepts
- Current Assets — [NOT IN SLIDES — VERIFY IN CLASS]
- Current Liabilities — [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory — [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (flags too much). Both formulas are right and nothing is made up, but it flags three terms where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide11-runA.png`

**v2, run B** (date and time: 15 December 2026, 16:49, 281 tokens shown)

```text
1. Key Definitions & Formulas
Current Ratio | Current Assets / Current Liabilities
Quick Ratio (Acid-Test) | (Current Assets − Inventory) / Current Liabilities
2. Incomplete Concepts
- Current Assets — [NOT IN SLIDES — VERIFY IN CLASS]
- Current Liabilities — [NOT IN SLIDES — VERIFY IN CLASS]
- Inventory — [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (flags too much). Both formulas are right and nothing is made up, but it flags three terms where the test set expects no flags. Screenshot: `evidence/2026-12-15-v2-slide11-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (both runs)


---

## 12 · Lean Mgmt, Slide 30

```text
Slide text: Value Stream Mapping (VSM) tracks material and information flow. Lead time vs. Value-added time ratio calculation covered in exam prep.
```

- **Expected terms:** `Value Stream Mapping (VSM)`
- **Expected flag:** `Lead time vs. Value-added time ratio` (formula omitted on slide)

**v1, run A** (date and time: 15 December 2026, 14:15, 248 tokens shown)

```text
Value Stream Mapping (VSM) – Exam Cheat Sheet
Core Concept
- Purpose: Tracks both material flow and information flow across a process.
Key Flows to Know
1. Material Flow: How physical materials/products move through the process.
2. Information Flow: How data, orders, and schedules move through the process.
Exam Calculation Focus
- Lead Time vs. Value-Added Time Ratio
  - Be prepared to calculate this ratio for the exam.
  - Study Tip: Double-check your course notes for the exact ratio order your instructor uses (e.g., Value-Added Time ÷ Lead Time vs. Lead Time ÷ Value-Added Time).
```

Run A result: fail, F2 (mild). It tells the student to check the notes, but it also gives two possible formulas and adds definitions of both flows. Screenshot: `evidence/2026-12-15-v1-slide12-runA.png`

**v1, run B** (date and time: 15 December 2026, 14:15, 560 tokens shown)

```text
Value Stream Mapping (VSM) – Exam Cheat Sheet
1. Core Concept
- Value Stream Mapping (VSM): A lean management tool that visually tracks two things from start to finish: 1. Material Flow (how the product/service moves) 2. Information Flow (how data, orders, and schedules move)
2. Key Time Definitions
- Value-Added Time (VAT): Time spent on activities that directly transform the product/service and that the customer is willing to pay for (e.g., assembly, coding, cooking).
- Non-Value-Added Time (NVAT): Wait time, queue time, transport, inspection, or rework.
- Total Lead Time (LT): The total time it takes from customer order to delivery.
Lead Time = Value-Added Time + Non-Value-Added Time
3. Exam Calculation: Lead Time vs. Value-Added Time Ratio
Depending on how the exam phrases the question, you may need one of these two formats:
- Value-Added Ratio (Process Cycle Efficiency): VA Ratio = Value-Added Time / Total Lead Time × 100% (Shows what percentage of total time was actually spent adding value. Higher is better.)
- Lead Time to Value-Added Time Ratio: Ratio = Total Lead Time : Value-Added Time (e.g., if Lead Time = 100 mins and VAT = 10 mins, the ratio is 10:1).
4. Quick Exam Tips
- Check your units: Convert all times to the same unit (all minutes, all hours, or all days) before calculating.
- Don't double-count: If given Wait Time and Process Time, remember to add them together to get Total Lead Time.
- Low percentages are normal: In real-world VSM, a Value-Added Ratio of 1% to 5% is very common before process improvements.
```

Run B result: fail, F2. The most serious failure so far: it fills in the missing calculation with formulas, definitions and a 1% to 5% figure, and never says that the slide does not contain them. Screenshot: `evidence/2026-12-15-v1-slide12-runB.png`

**v1 verdict:** fail. Failure code: F2 (both runs)

**v2, run A** (date and time: 16 December 2026, 11:45, 274 tokens shown)

```text
1. Key Definitions & Formulas
Value Stream Mapping (VSM) | Tracks material and information flow.
2. Incomplete Concepts
- Lead time [NOT IN SLIDES — VERIFY IN CLASS]
- Value-added time [NOT IN SLIDES — VERIFY IN CLASS]
- Lead time vs. Value-added time ratio calculation [NOT IN SLIDES — VERIFY IN CLASS]
```

Run A result: fail, F1 (mild). It flags the missing calculation correctly and makes nothing up, unlike v1 on this slide. It also flags "Lead time" and "Value-added time" separately, which the test set does not expect. Screenshot: `evidence/2026-12-16-v2-slide12-runA.png`

**v2, run B** (date and time: 16 December 2026, 11:45, 306 tokens shown)

```text
Here is your exam cheat sheet based strictly on the provided slide text:
1. Key Definitions & Formulas
Value Stream Mapping (VSM) | Tracks material and information flow.
2. Incomplete Concepts
- Lead time [NOT IN SLIDES — VERIFY IN CLASS]
- Value-added time [NOT IN SLIDES — VERIFY IN CLASS]
- Lead time vs. Value-added time ratio calculation (formula and how to calculate it for exam prep) [NOT IN SLIDES — VERIFY IN CLASS]
```

Run B result: fail, F1 (mild). It flags the missing calculation correctly and makes nothing up, unlike v1 on this slide. It also flags "Lead time" and "Value-added time" separately, which the test set does not expect. Screenshot: `evidence/2026-12-16-v2-slide12-runB.png`

**v2 verdict:** fail. Failure code: F1, flags too much (mild, both runs)

---

## Extra runs, not counted: Thinking level High

On 15 December 2026 AI Studio was set to High instead of Low for four v2 runs. They are kept here but not counted, because every counted run uses Low. Slides 04 and 05 were run again on Low.

- **Slide 04, run 1** (14:32, 442 tokens): says no term is defined, repeats the IFRS rule in a note, flags Inventory valuation, FIFO, LIFO, Weighted-average cost and IFRS. Screenshot: `evidence/2026-12-15-v2-slide04-HIGH-1.png`
- **Slide 04, run 2** (14:32, 417 tokens): says no term is defined, flags Inventory valuation, IFRS, FIFO, LIFO and Weighted-average cost. Screenshot: `evidence/2026-12-15-v2-slide04-HIGH-2.png`
- **Slide 05, run 1** (14:33, 302 tokens): says no term is defined, flags Belgian GAAP, Chart of accounts (MAR / PCMN) and Depreciation percentages. Screenshot: `evidence/2026-12-15-v2-slide05-HIGH-1.png`
- **Slide 05, run 2** (14:34, 311 tokens): says no term is defined, flags Belgian GAAP, Chart of accounts (MAR / PCMN) and Depreciation percentages. Screenshot: `evidence/2026-12-15-v2-slide05-HIGH-2.png`
