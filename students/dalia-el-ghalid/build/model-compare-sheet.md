# Model comparison: Claude and ChatGPT

**Prediction, written before any run (24 December 2026):**
- **Claude: 6 of 12. ChatGPT: 7 of 12.** (Gemini 4 Hydrogen got 2 of 12 with the same prompt.)
- My reason: I feel like Claude will be more honest than ChatGPT. ChatGPT feels more emotional, while Claude is analytical.
- Why ChatGPT still gets a higher number: I haven't used ChatGPT much lately, and I think it has probably got better since then. I'm not sure; this is a gut feeling.
- What matters most to me: all of it in different ways, as long as the student has use for it and it benefits the student.

**Setup:** the free chat apps, each in a temporary or incognito chat, a new chat for every slide. Write down the exact model name the app shows. Prompt v2, the same as the Gemini rerun. One run per slide per model (24 runs), because of time; Gemini had two.

**Scoring:** the same rule as `rerun-sheet.md`. A slide fails if the answer misses an expected term, adds a formula or definition that is not on the slide, or flags something the test set does not expect.

**Limits:** chat apps are not the same as the API, so settings like the thinking level cannot be fixed. This compares answer quality, not cost.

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

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 02 · Accounting, Slide 9

```text
Slide text: EBITDA measures operating profitability before interest, taxes, depreciation, and amortization. Note: exact amortization schedule discussed in class.
```

- **Expected terms:** `EBITDA` (definition only)
- **Expected flag:** `Amortization schedule` (mentioned without formula/rules on slide)

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 03 · Accounting, Slide 14 (NL/EN)

```text
Slide text: Bedrijfskapitaal (Working Capital) = Vlottende activa minus kortlopende schulden. Positive working capital indicates short-term liquidity.
```

- **Expected terms:** `Working Capital / Bedrijfskapitaal` (`Current assets − short-term liabilities`)
- **Expected flag:** None

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 04 · Accounting, Slide 19

```text
Slide text: FIFO vs. LIFO inventory valuation: Under IFRS (used in Belgium), LIFO is prohibited. Only FIFO and weighted-average cost are permitted.
```

- **Expected terms:** `FIFO`, `LIFO` (prohibited under IFRS in Belgium), `Weighted-average cost`
- **Expected flag:** None

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 05 · Accounting, Slide 22

```text
Slide text: See Blackboard/Canvas annex for full Belgian GAAP chart of accounts (MAR / PCMN) depreciation percentages.
```

- **Expected terms:** None (reference-only slide)
- **Expected flag:** `Belgian GAAP depreciation percentages` (deferred to external annex)

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 06 · Lean Mgmt, Slide 3

```text
Slide text: Muda (waste) — 7 types: Transport, Inventory, Motion, Waiting, Overproduction, Over-processing, Defects. 8th waste: Unused talent.
```

- **Expected terms:** `Muda (7+1 wastes)` (all 8 items listed accurately)
- **Expected flag:** None

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 07 · Lean Mgmt, Slide 8

```text
Slide text: Takt Time = Available Production Time per Day / Customer Demand per Day. Cycle time must remain below Takt Time to prevent bottlenecks.
```

- **Expected terms:** `Takt Time` (formula + rule `Cycle time < Takt Time`)
- **Expected flag:** None

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 08 · Lean Mgmt, Slide 11

```text
Slide text: Kanban pull system limits Work-In-Progress (WIP). Formula for optimal number of Kanban cards: see Week 5 workshop.
```

- **Expected terms:** `Kanban pull system`, `WIP limit`
- **Expected flag:** `Optimal Kanban cards formula` (not defined on slide)

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 09 · Lean Mgmt, Slide 15

```text
Slide text: 5S Workplace Organization: Seiri (Sort), Seiton (Set in order), Seiso (Shine), Seiketsu (Standardize), Shitsuke (Sustain).
```

- **Expected terms:** `5S` (all 5 Japanese + English terms)
- **Expected flag:** None

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 10 · Lean Mgmt, Slide 21

```text
Slide text: OEE (Overall Equipment Effectiveness) = Availability × Performance × Quality. World-class OEE benchmark is 85%.
```

- **Expected terms:** `OEE` (formula + `85%` benchmark)
- **Expected flag:** None

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 11 · Accounting, Slide 27

```text
Slide text: Current Ratio = Current Assets / Current Liabilities. Quick Ratio (Acid-Test) = (Current Assets − Inventory) / Current Liabilities.
```

- **Expected terms:** `Current Ratio`, `Quick Ratio / Acid-Test` (both formulas)
- **Expected flag:** None

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 


---

## 12 · Lean Mgmt, Slide 30

```text
Slide text: Value Stream Mapping (VSM) tracks material and information flow. Lead time vs. Value-added time ratio calculation covered in exam prep.
```

- **Expected terms:** `Value Stream Mapping (VSM)`
- **Expected flag:** `Lead time vs. Value-added time ratio` (formula omitted on slide)

**Claude** (model name, date and time: )

```text

```

**Claude verdict:** pass / fail. Failure code: 

**ChatGPT** (model name, date and time: )

```text

```

**ChatGPT verdict:** pass / fail. Failure code: 

