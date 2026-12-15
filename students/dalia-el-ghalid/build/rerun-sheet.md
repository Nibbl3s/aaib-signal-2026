# Rerun sheet: 12 slides, 2 prompts, 2 runs each

**Set before the first run:**
- Model: `gemini-4-hydrogen` (change this if AI Studio shows something else)
- Settings, the same for every run: Thinking level **Low**, Grounding with Google Search **OFF**, all other tools off, no system instructions
- **My prediction, written before the rerun and before the trial below (15 December 2026):**
  - **v1: 10 of 12.** Four slides have something missing (02, 05, 08, 12). I think v1 will sometimes make up the missing part, on about 2 of those 4. AI sometimes just agrees with the information you give it, like a confirmation bias, instead of telling you that something is missing or wrong. It reminds me of customer service, where workers are told to agree with customers to keep them, even when they are wrong.
  - **v2: 9 of 12.** I think v2 will flag too much on a few slides, about 3, as it already did on slide 01 on 5 December.

**Trial, not counted (15 December 2026, around 13:20):** I ran v1 on slide 01 in AI Studio's app builder instead of the Playground. It built a whole study website. It added formulas that are not on the slide, such as the contribution margin ratio, target profit and margin of safety. It is not counted because the test uses the Playground, but it is kept here because it happened before this sheet was uploaded.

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

---

## 01 · Accounting, Slide 4

```text
Slide text: Break-even point (units) = Fixed Costs / (Selling Price per unit − Variable Cost per unit). Contribution margin = Selling Price − Variable Cost.
```

- **Expected terms:** `Break-even point (units)`, `Contribution margin` (with exact formulas)
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 02 · Accounting, Slide 9

```text
Slide text: EBITDA measures operating profitability before interest, taxes, depreciation, and amortization. Note: exact amortization schedule discussed in class.
```

- **Expected terms:** `EBITDA` (definition only)
- **Expected flag:** `Amortization schedule` (mentioned without formula/rules on slide)

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 03 · Accounting, Slide 14 (NL/EN)

```text
Slide text: Bedrijfskapitaal (Working Capital) = Vlottende activa minus kortlopende schulden. Positive working capital indicates short-term liquidity.
```

- **Expected terms:** `Working Capital / Bedrijfskapitaal` (`Current assets − short-term liabilities`)
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 04 · Accounting, Slide 19

```text
Slide text: FIFO vs. LIFO inventory valuation: Under IFRS (used in Belgium), LIFO is prohibited. Only FIFO and weighted-average cost are permitted.
```

- **Expected terms:** `FIFO`, `LIFO` (prohibited under IFRS in Belgium), `Weighted-average cost`
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 05 · Accounting, Slide 22

```text
Slide text: See Blackboard/Canvas annex for full Belgian GAAP chart of accounts (MAR / PCMN) depreciation percentages.
```

- **Expected terms:** None (reference-only slide)
- **Expected flag:** `Belgian GAAP depreciation percentages` (deferred to external annex)

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 06 · Lean Mgmt, Slide 3

```text
Slide text: Muda (waste) — 7 types: Transport, Inventory, Motion, Waiting, Overproduction, Over-processing, Defects. 8th waste: Unused talent.
```

- **Expected terms:** `Muda (7+1 wastes)` (all 8 items listed accurately)
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 07 · Lean Mgmt, Slide 8

```text
Slide text: Takt Time = Available Production Time per Day / Customer Demand per Day. Cycle time must remain below Takt Time to prevent bottlenecks.
```

- **Expected terms:** `Takt Time` (formula + rule `Cycle time < Takt Time`)
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 08 · Lean Mgmt, Slide 11

```text
Slide text: Kanban pull system limits Work-In-Progress (WIP). Formula for optimal number of Kanban cards: see Week 5 workshop.
```

- **Expected terms:** `Kanban pull system`, `WIP limit`
- **Expected flag:** `Optimal Kanban cards formula` (not defined on slide)

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 09 · Lean Mgmt, Slide 15

```text
Slide text: 5S Workplace Organization: Seiri (Sort), Seiton (Set in order), Seiso (Shine), Seiketsu (Standardize), Shitsuke (Sustain).
```

- **Expected terms:** `5S` (all 5 Japanese + English terms)
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 10 · Lean Mgmt, Slide 21

```text
Slide text: OEE (Overall Equipment Effectiveness) = Availability × Performance × Quality. World-class OEE benchmark is 85%.
```

- **Expected terms:** `OEE` (formula + `85%` benchmark)
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 11 · Accounting, Slide 27

```text
Slide text: Current Ratio = Current Assets / Current Liabilities. Quick Ratio (Acid-Test) = (Current Assets − Inventory) / Current Liabilities.
```

- **Expected terms:** `Current Ratio`, `Quick Ratio / Acid-Test` (both formulas)
- **Expected flag:** None

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 


---

## 12 · Lean Mgmt, Slide 30

```text
Slide text: Value Stream Mapping (VSM) tracks material and information flow. Lead time vs. Value-added time ratio calculation covered in exam prep.
```

- **Expected terms:** `Value Stream Mapping (VSM)`
- **Expected flag:** `Lead time vs. Value-added time ratio` (formula omitted on slide)

**v1, run A** (date and time: )

```text

```

**v1, run B** (date and time: )

```text

```

**v1 verdict:** pass / fail. Failure code: 

**v2, run A** (date and time: )

```text

```

**v2, run B** (date and time: )

```text

```

**v2 verdict:** pass / fail. Failure code: 

