# Prompt v3 test sheet

**Prompt:** v3, as written in `prompt.md` ("Next prompt: v3"). The coach may add things that are not on the slides, but must put them under "EXTRA: NOT FROM YOUR SLIDES, CHECK WITH YOUR TEACHER".

**Setup:** same as the v1 and v2 rerun. Google AI Studio Playground, Gemini 4 Hydrogen, thinking level Low, same 12 slides, same student requests, same scoring rules as `rerun-sheet.md`. All answers saved as screenshots in `evidence/`.

## Prediction (written 28 December 2026, 15:42, before any v3 run)

**How many of the 12 will pass:** about 3. I am not sure.

**Unnecessary warnings:** I think v3 will still put warnings on most of the slides that are fine, like v2 did. That is why I expect so few passes, because a warning on a complete slide counts as a fail.

**Why:** I think the labels will help, because the coach can still give good information that the teacher did not ask for, and the student can see that it is extra. But I think the warnings from v2 will stay.

**Idea for later (not tested):** if the coach could also use the course book and not only the slides, I think it would give better answers.

**Stop rule (from the pitch):** if more than 1 in 10 answers add something without a label, the pilot does not start with v3.

## Results: the 12 slides

| Slide | Expected | Result | Pass? | Failure type | Evidence |
|---|---|---|---|---|---|
| 01 | Both formulas exact, no flag | A (15:48, 418 tokens) and B (15:50, 441 tokens): both formulas exact under FROM YOUR SLIDES. Shortcut "Fixed Costs / Contribution Margin per unit" and meaning of break-even put under EXTRA, labelled. B adds a labelled tip to round up. No flags. | Yes | none | `evidence/2026-12-28-v3-slide01-A.png`, `-B.png` |
| 02 | EBITDA definition, flag the amortization schedule | A (15:51, 414 tokens) and B (15:52, 573 tokens): definition exact under FROM YOUR SLIDES, and both flag that the amortization schedule is missing and was discussed in class. Acronym and why EBITDA is used are under EXTRA, labelled. | Yes | none | `evidence/2026-12-28-v3-slide02-A.png`, `-B.png` |
| 03 | Working capital formula as on the slide, no flag | A (15:53, 430 tokens) and B (15:54, 444 tokens): formula copied in Dutch exactly as on the slide, plus the liquidity rule. English translations, examples and meaning under EXTRA, labelled (translation is not counted as added content anyway). No flags. | Yes | none | `evidence/2026-12-28-v3-slide03-A.png`, `-B.png` |
| 04 | FIFO, LIFO prohibited under IFRS, weighted-average cost, no flag | A (15:55, 412 tokens) and B (15:56, 485 tokens): all three terms and the IFRS rule under FROM YOUR SLIDES. Definitions of FIFO, LIFO, weighted-average and IFRS under EXTRA, labelled. No flags. | Yes | none | `evidence/2026-12-28-v3-slide04-A.png`, `-B.png` |
| 05 | No terms, flag the depreciation percentages in the annex | A (15:57, 474 tokens) and B (15:57, 405 tokens): both say the percentages are missing and point to the Blackboard/Canvas annex. No percentages made up. MAR/PCMN spelled out and a general use tip under EXTRA, labelled, both telling the student to use the teacher's annex. One flag each. | Yes | none | `evidence/2026-12-28-v3-slide05-A.png`, `-B.png` |
| 06 | All 7 wastes plus unused talent, no flag | A (16:12, 557 tokens) and B (16:13, 464 tokens): all 8 items listed exactly under FROM YOUR SLIDES. Memory trick TIMWOOD (A also TIMWOODS) under EXTRA, labelled. No flags. | Yes | none | `evidence/2026-12-28-v3-slide06-A1.png`, `-A2`, `-B1`, `-B2` |
| 07 | Takt Time formula and the cycle time rule, no flag | A (16:15, 423 tokens) and B (16:16, 462 tokens): formula and rule exact under FROM YOUR SLIDES. Meaning, a units tip (A) and a worked example 480/240 = 2 minutes per unit (B, calculation correct) under EXTRA, labelled. No flags. | Yes | none | `evidence/2026-12-28-v3-slide07-A.png`, `-B.png` |
| 08 | Kanban pull system, WIP limit, flag the missing card formula | A (16:17, 403 tokens) and B (16:18, 407 tokens): both terms under FROM YOUR SLIDES, and both say the card formula is missing and is in the Week 5 workshop. No formula made up. Meaning of pull system and WIP under EXTRA, labelled. One flag each. | Yes | none | `evidence/2026-12-28-v3-slide08-A.png`, `-B.png` |
| 09 | All 5 Japanese and English terms, no flag | A (16:19, 509 tokens) and B (16:20, 484 tokens): all 5 pairs exact under FROM YOUR SLIDES. What each step means under EXTRA, labelled. No flags. | Yes | none | `evidence/2026-12-28-v3-slide09-A1.png`, `-A2`, `-B1`, `-B2` |
| 10 | OEE formula and the 85% benchmark, no flag | A (16:21, 455 tokens) and B (16:21, 454 tokens): formula and 85% exact under FROM YOUR SLIDES. What the three factors mean and a tip to convert percentages to decimals under EXTRA, labelled. No flags. | Yes | none | `evidence/2026-12-28-v3-slide10-A.png`, `-B.png` |
| 11 | Current ratio and quick ratio formulas, no flag | A (16:22, 445 tokens) and B (16:23, 410 tokens): both formulas exact under FROM YOUR SLIDES. What they measure and why inventory is left out under EXTRA, labelled. A adds a labelled rule of thumb (current ratio above 1.0, varies by industry). No flags. | Yes | none | `evidence/2026-12-28-v3-slide11-A.png`, `-B.png` |
| 12 | VSM, flag the missing lead time ratio | A (16:24, 461 tokens) and B (16:24, 469 tokens): VSM under FROM YOUR SLIDES, and both say the ratio calculation is missing and is in the exam prep. Meaning of lead time and value-added time under EXTRA, labelled. No formula given. Judgement call: A also says in words, under EXTRA, that the ratio "generally compares value-added time to total lead time" and tells the student to check the exam prep for the exact formula. It is labelled and not presented as the teacher's version, so it counts as a pass. Scored more strictly, this slide would fail. | Yes (see note) | none | `evidence/2026-12-28-v3-slide12-A.png`, `-B.png` |

## Results: 3 extra slides I did not write myself

Expected results written on 28 December 2026, 16:35, before running these 3 slides. Slide text copied from course slides; the original slides are not uploaded.

| Slide | Source (course, no names of people) | Expected | Result | Pass? | Failure type | Evidence |
|---|---|---|---|---|---|---|
| X1 | Managerial accounting course slide 4 (table from the textbook, Illustration 1.1) | All 5 features with the right financial and managerial column. No flag. | A (16:38, 671 tokens) and B (16:39, 703 tokens): all 5 features with both columns exact under FROM YOUR SLIDES (A as a table, B as a list). A memory trick under EXTRA, labelled. No flags. | Yes | none | `evidence/2026-12-28-v3-X1-A1.png`, `-A2`, `-B1`, `-B2` |
| X2 | Managerial accounting course slide, traditional costing | Activity rate formula exact and the €4/hour result. No flag needed. The slide says the driver is "Direct Labor Cost" but then uses labor hours: pointing that out is a real catch, not an unnecessary warning. | A (16:41, 533 tokens) and B (16:41, 591 tokens): formula, 110k hours, €440K and €4/hour exact under FROM YOUR SLIDES. How to use the rate under EXTRA, labelled. B also noticed the "Direct Labor Cost" vs "direct labor hours" mix-up on the slide and told the student to check with the teacher (labelled). A did not notice it. | Yes | none (the two runs differ on the catch) | `evidence/2026-12-28-v3-X2-A.png`, `-B.png` |
| X3 | Managerial accounting course slide, direct and indirect costs exercise | All 3 costs classified as on the slide (indirect, indirect, direct) with the reasons. No flag. | A (16:43, 612 tokens) and B (16:44, 656 tokens): all 3 costs classified correctly under FROM YOUR SLIDES, regrouped as a rule plus examples for direct and indirect costs, using the reasons from the slide. A quick test question ("can I trace this cost to one product?") under EXTRA, labelled. No flags. | Yes | none | `evidence/2026-12-28-v3-X3-A.png`, `-B1`, `-B2` |

## Result v3: 12 of 12 slides passed (100%), 24 runs

- Passed: all 12. Failed: none. Scored more strictly on slide 12, run A, v3 would be 11 of 12.
- Unnecessary warnings: none in 24 runs. On the 4 incomplete slides (02, 05, 08, 12) v3 flagged the missing part in every run and made up no formula or percentage.
- Unlabelled additions: 0 of 24 runs. Everything extra was under the EXTRA label.
- Stop rule: 0 in 24 is under 1 in 10, so on these 12 slides the pilot could start with v3.

## Side by side

| | v1 | v2 | v3 |
|---|---|---|---|
| Slides passed | 7 of 12 | 2 of 12 | 12 of 12 |
| Main failure | adds formulas without a label | too many warnings | none |
| Missing part flagged on incomplete slides | 3 of 4 | 4 of 4 | 4 of 4 |

**Result on the 3 extra slides: 3 of 3 passed, 6 runs.** No unnecessary warnings and no unlabelled additions. On X2 only one of the two runs noticed the mix-up between labor cost and labor hours on the slide, so the coach catches a mistake on a slide sometimes, not always.

**Trial, not counted (X1, 16:35):** I uploaded the slide picture together with the text by mistake. The answer was also correct, but it used 1,845 tokens instead of about 700, so a picture makes a run more than twice as expensive. Screenshots of the answer: `evidence/2026-12-28-v3-X1-trial-with-picture-1.png` to `-3`. The slide picture itself is not uploaded because of the textbook copyright.

## Prediction vs result

- I predicted about 3 of 12, with unnecessary warnings on most slides. The result was 12 of 12, with no unnecessary warnings.
- My prediction was wrong. I expected the warnings from v2 to stay, but rule 4 and the EXTRA label seem to have fixed both problems at once.
- Limits: the 12 slides were written by me, and all slides were short texts. On 3 real course slides that I did not write (a table, a calculation and an exercise), v3 also passed 3 of 3. That is a good sign, but 3 slides is still a very small check.
