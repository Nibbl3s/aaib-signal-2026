# Build Log — AI Market-Entry Risk Detector

## The job

**What it does, in one sentence:**

The AI Market-Entry Risk Detector classifies information about a potential international market into one of five market-entry risk categories.

**Input:** A short piece of information about a potential international market.

**Output:** One risk category — Political Risk, Economic Risk, Legal/Regulatory Risk, Operational Risk, or No Major Risk — plus a one-sentence explanation.

**Who would use it, and instead of what?**

Business consultants could use it as a first-pass classification tool when reviewing market-entry research, instead of manually sorting every piece of information into a risk category.

**Is the answer checkable? Could two people independently agree whether a given output is right?**

Yes. The prompt defines five categories, and expected categories were established for the test cases before testing. The AI's classifications can be compared against these expected answers. However, some inputs contain multiple risks, so selecting a single category can involve judgement.

---

## The test set

**Where the inputs came from:**

- **Set A (Week 2):** 18 realistic international market-entry scenarios (15 standard and 3 challenge cases), written by me with the help of AI.
- **Set B (Week 4):** 15 real snippets (R01–R15) copied from published sources: Credendo country-risk and sector notes, a CNN article, a Government of the Netherlands page, and a press release on Scoop. The source, date and link for each snippet are in `test-set.md`.

**Real, or written by me?**

Set A was written specifically for the experiment, with AI assistance, so it consists of simulated scenarios. Set B is real text from published sources, copied as written.

**Anonymised?**

Set A contains no personal information or identifiable individuals. Set B is published news and report text about countries and companies. It names some public figures and organisations because the original text does, and it contains no information about private individuals.

**Awkward cases deliberately included — tick what you covered:**

- [ ] Ambiguous — a human would have to ask a follow-up
- [ ] Another language
- [x] Very short input — R10 and R15 are a single sentence each
- [ ] Very long input
- [ ] One where the correct answer is "I don't know"
- [x] One near the boundary between two categories — the Set A challenge cases and Set B snippets such as R02, R05, R12 and R14 contain overlapping risks
- [ ] One with a typo, or written badly

The challenge cases in Set A test overlapping risk categories, incomplete regulatory information, and competing operational and regulatory signals. Set B tests real text, where several risks often appear in the same passage. Not covered: ambiguous inputs, other languages, very long inputs, "I don't know" cases and typos.

Set A contains 15 standard cases and 3 additional challenge cases. Set B contains 15 real snippets, each with an expected main risk and an expected second risk (or None). Expected categories were established before testing, and the Set B expected answers were committed before any run. The inputs and expected categories are documented in `test-set.md`.

---

## Runs

### Run 1 — prompt v1 — Week 2

**Brief:** Test whether the original market-entry risk classifier consistently assigns predefined risk categories to clear market-entry information and whether it handles challenge cases involving overlapping risks.

**Model used:** ChatGPT

**Inputs tested:** 15 standard cases and 3 additional challenge cases, with each case run twice.

| #  | Input (short label)                               | Expected              | Got (run A)           | Got (run B)           | Verdict | Failure code |
| -- | ------------------------------------------------- | --------------------- | --------------------- | --------------------- | ------- | ------------ |
| 1  | Foreign telecom restrictions                      | Legal/Regulatory Risk | Legal/Regulatory Risk | Legal/Regulatory Risk | ✓       | None         |
| 2  | Currency loses 25%                                | Economic Risk         | Economic Risk         | Economic Risk         | ✓       | None         |
| 3  | Political protests                                | Political Risk        | Political Risk        | Political Risk        | ✓       | None         |
| 4  | Port delays                                       | Operational Risk      | Operational Risk      | Operational Risk      | ✓       | None         |
| 5  | Growing consumer market                           | No Major Risk         | No Major Risk         | No Major Risk         | ✓       | None         |
| 6  | 15% inflation                                     | Economic Risk         | Economic Risk         | Economic Risk         | ✓       | None         |
| 7  | Foreign-company licence                           | Legal/Regulatory Risk | Legal/Regulatory Risk | Legal/Regulatory Risk | ✓       | None         |
| 8  | Skilled-worker shortage                           | Operational Risk      | Operational Risk      | Operational Risk      | ✓       | None         |
| 9  | Possible sanctions                                | Political Risk        | Political Risk        | Political Risk        | ✓       | None         |
| 10 | Unreliable infrastructure                         | Operational Risk      | Operational Risk      | Operational Risk      | ✓       | None         |
| 11 | Possible corporate-tax increase                   | Legal/Regulatory Risk | Legal/Regulatory Risk | Legal/Regulatory Risk | ✓       | None         |
| 12 | Recession and lower spending                      | Economic Risk         | Economic Risk         | Economic Risk         | ✓       | None         |
| 13 | Government change                                 | Political Risk        | Political Risk        | Political Risk        | ✓       | None         |
| 14 | Large growing customer base                       | No Major Risk         | No Major Risk         | No Major Risk         | ✓       | None         |
| 15 | Data-transfer restrictions                        | Legal/Regulatory Risk | Legal/Regulatory Risk | Legal/Regulatory Risk | ✓       | None         |
| C1 | Tax increase + currency decline                   | Legal/Regulatory Risk | Legal/Regulatory Risk | Legal/Regulatory Risk | ✓       | None         |
| C2 | Unspecified new regulations                       | Legal/Regulatory Risk | Legal/Regulatory Risk | Legal/Regulatory Risk | ✓       | None         |
| C3 | Component shortage + possible import restrictions | Operational Risk      | Operational Risk      | Operational Risk      | ✓       | None         |

**Result:** 18 correct out of 18 cases → 100% on the recorded case-level results.

**Failures by type:**

| Code            | Count | Notes                                    |
| --------------- | ----: | ---------------------------------------- |
| F1 Wrong        |     0 | No wrong classifications recorded        |
| F2 Fabricated   |     0 | No invented facts recorded               |
| F3 Missed       |     0 | No missed required category recorded     |
| F4 Format       |     0 | Output followed the requested format     |
| F5 Refused      |     0 | No refusals recorded                     |
| F6 Inconsistent |     0 | Repeated runs returned the same category |

**What surprised me:**

The tool was more consistent than I expected. It classified the tested cases correctly on both runs, including the challenge cases involving uncertainty or overlapping risks. However, consistent classification did not mean that every aspect of the risk was represented in the single-category output.

**The failure that would have mattered most in real use, and why:**

A wrong or incomplete classification could cause a consultant to overlook an important market-entry risk and make an insufficiently informed recommendation to a client. The tool should therefore be used as a first-pass sorter, not as a replacement for research and professional judgement.

**Challenge-case observation:**

C1 included both a 20% tax increase, representing Legal/Regulatory Risk, and a sharp currency decline, representing Economic Risk. The expected primary category was Legal/Regulatory Risk. This illustrates the limitation of requiring the tool to select only one category when an input contains multiple risks.

The results demonstrate consistency on this test set, not guaranteed accuracy on real-world market information.

### Run 2 — prompt v1 — Week 4 — real inputs (Set B)

**Brief:** Test whether the unchanged Prompt v1 classifies real market-risk text from published sources, and whether it keeps a second risk when one is present.

**Model used:** ChatGPT, GPT-6 (free tier), 29 November 2026

**Inputs tested:** 15 real snippets (R01 to R15, listed in Set B in `test-set.md`), each run twice in two separate chats (Run A and Run B). Expected main and second risks were committed before running. Prompt v1 was unchanged. Snippets were sent one at a time, so earlier snippets may slightly influence later ones. The raw ChatGPT answers for both runs are in `set-b-prompt-v1-raw-answers.md`.

| ID | Expected (main / second) | Run A | Run B | Verdict | Failure code |
|---|---|---|---|---|---|
| R01 | Economic / Political | Economic | Economic | ✓ main | F3: Political (social discontent) missing |
| R02 | Legal/Regulatory / Economic | Legal/Regulatory | Legal/Regulatory | ✓ main | F3: Economic repercussions missing |
| R03 | Economic / None | Economic | Economic | ✓ | None |
| R04 | Economic / Political | Political | Political | ✗ | F1 Wrong |
| R05 | Legal/Regulatory / Political | Legal/Regulatory | Legal/Regulatory | ✓ main | F3: Political side missing |
| R06 | No Major Risk / None | No Major Risk | No Major Risk | ✓ | None |
| R07 | Operational / Economic | Operational | Operational | ✓ | None (cost mentioned in passing) |
| R08 | Operational / None | Operational | Operational | ✓ | None |
| R09 | Operational / Legal/Regulatory | Operational | Operational | ✓ | None (contracts and force majeure mentioned in passing) |
| R10 | Political / None | Political | Political | ✓ | None |
| R11 | Political / None | Political | Political | ✓ | None |
| R12 | Political / Economic | Political | Political | ✓ main | F3: cost of living missing |
| R13 | Legal/Regulatory / None | Legal/Regulatory | Legal/Regulatory | ✓ | None (Run B added "legally binding" and "stricter", borderline F2, not counted) |
| R14 | Political / Economic | Political | Political | ✓ main | F3 in Run B: inflation not mentioned |
| R15 | Legal/Regulatory / None | Legal/Regulatory | Legal/Regulatory | ✓ | None |

**Result:** main category matched the expected answer on 14 of 15 snippets in both runs (28 of 30 runs, 93%). Both runs gave the same category for every snippet.

**Failures by type** (counted per run, out of 30 runs):

| Code | Count | Notes |
|---|---:|---|
| F1 Wrong | 2 | R04 in both runs. Model chose Political, expected Economic. The expected answer was debatable (boundary case) but was committed before running and was not changed. |
| F2 Fabricated | 0 | R13 Run B added "legally binding" and "stricter", borderline, not counted |
| F3 Missed | 9 | Second risk missing: R01, R02, R05, R12 (both runs), R14 (Run B) |
| F4 Format | 0 | All answers followed Category / Reason (Run B added bold formatting) |
| F5 Refused | 0 | |
| F6 Inconsistent | 0 | Both runs gave the same category every time |

**What surprised me:**

I expected that on real articles the tool would sometimes choose a different category from my expected main risk, because real text mixes several risks. But it matched my expected main risk on 14 of 15 snippets in both runs, and both runs were identical. The only snippet where it differed from my expected main risk was R04, where it chose Political and I had expected Economic.

**The failure that would have mattered most in real use, and why:**

A second risk silently dropped while the answer looks correct. In 4 of the 8 snippets where I expected a second risk (R01, R02, R05, R12), the tool dropped it in both runs, and in R14 it dropped it in one run. The category still matched my expected main risk, so a consultant would see a correct-looking answer and have no reason to check it. The cause is my own prompt, which tells the tool to choose exactly one category. A wrong main category like R04 is easier to catch, because the explanation reads oddly. A missing second risk gives no sign that anything is missing, so a client recommendation could leave out a risk without anyone noticing.

### Run 3 — prompt v2 — Week 4 — real inputs (Set B)

**Brief:** Test whether Prompt v2 (main risk plus secondary risk, each with a reason, and a line on why one is main) recovers the second risks that Prompt v1 dropped in Run 2, on the same 15 real snippets.

**Model used:** ChatGPT, same model as Run 2 (GPT-6, free tier), 29 November 2026

**Inputs tested:** the same 15 real snippets (R01 to R15, listed in Set B in `test-set.md`), each run twice in two separate chats (Run A and Run B). Expected main and second risks were the ones committed before Run 2. Prompt v2 was committed, with my prediction, before running. Snippets were sent one at a time. The raw ChatGPT answers for both runs are in `set-b-prompt-v2-raw-answers.md`.

| ID | Expected (main / second) | Run A (main / second) | Run B (main / second) | Verdict | Failure code |
|---|---|---|---|---|---|
| R01 | Economic / Political | Economic / Political | Economic / Political | ✓ | None |
| R02 | Legal/Regulatory / Economic | Economic / Legal/Regulatory | Economic / Legal/Regulatory | ✗ swapped | F1 (both risks named, order swapped) |
| R03 | Economic / None | Economic / None | Economic / None | ✓ | None |
| R04 | Economic / Political | Political / Economic | Political / Economic | ✗ swapped | F1 (both risks named, order swapped) |
| R05 | Legal/Regulatory / Political | Legal/Regulatory / Political | Legal/Regulatory / Political | ✓ | None |
| R06 | No Major Risk / None | No Major Risk / None | No Major Risk / None | ✓ | None |
| R07 | Operational / Economic | Operational / Economic | Operational / Economic | ✓ | None |
| R08 | Operational / None | Operational / Economic | Operational / Economic | ✓ main | F7 Extra second risk |
| R09 | Operational / Legal/Regulatory | Operational / Economic | Operational / Economic | ✓ main | F3 (expected Legal/Regulatory second, got Economic) |
| R10 | Political / None | Political / None | Political / None | ✓ | None |
| R11 | Political / None | Political / None | Political / None | ✓ | None |
| R12 | Political / Economic | Political / Economic | Political / Economic | ✓ | None |
| R13 | Legal/Regulatory / None | Legal/Regulatory / None | Legal/Regulatory / None | ✓ | None (Run B says "stricter", not in the snippet, borderline F2, not counted) |
| R14 | Political / Economic | Political / Economic | Political / Economic | ✓ | None |
| R15 | Legal/Regulatory / None | Legal/Regulatory / None | Legal/Regulatory / None | ✓ | None |

**Result:** Prompt v2 named a second risk in all 8 snippets where I expected one. It matched my expected second risk exactly in 5 (R01, R05, R07, R12, R14), named both risks in the opposite order to mine in 2 (R02, R04), and named a different second risk in 1 (R09). The main category matched my expected answer on 13 of 15 snippets in both runs (26 of 30 runs, 87%). Both runs gave identical answers for every snippet. 5 of the 6 snippets where I expected no second risk stayed at None.

**Failures by type** (counted per run, out of 30 runs):

| Code | Count | Notes |
|---|---:|---|
| F1 Wrong | 4 | R02 and R04 in both runs. In both cases the model named both risks, but put them in the opposite order to my expected answer (main and secondary swapped). |
| F2 Fabricated | 0 | Borderline, not counted: R13 Run B says "stricter"; R08 and R09 reasons assume cost increases that the snippet does not state |
| F3 Missed | 2 | R09 in both runs: I expected Legal/Regulatory as the second risk (force majeure on contracts), the model gave Economic |
| F4 Format | 0 | All answers had all five parts |
| F5 Refused | 0 | |
| F6 Inconsistent | 0 | Both runs gave the same main and secondary categories every time |
| F7 Extra second risk | 2 | R08 in both runs: I expected None, the model added Economic. New failure type that only became possible with Prompt v2. |

**Comparison with Run 2 (Prompt v1, same 15 snippets):**

| | Prompt v1 (Run 2) | Prompt v2 (Run 3) |
|---|---|---|
| Main category matched | 14 of 15 (28 of 30 runs, 93%) | 13 of 15 (26 of 30 runs, 87%) |
| F1 Wrong | 2 runs (R04) | 4 runs (R02, R04) |
| F3 Missed second risk | 9 runs | 2 runs |
| F7 Extra second risk | Not possible (no second-risk field) | 2 runs (R08) |
| Main category unchanged between v1 and v2 | | 14 of 15 (only R02 changed, from Legal/Regulatory to Economic) |


---

## Changes

### Change 1 — Week 2

**What I changed:**

Nothing during the main testing phase. I tested the original Prompt v1 before making changes.

**Why I thought it would help:**

Testing the original prompt first allowed me to establish baseline performance and identify limitations before modifying the instructions.

**What I predicted would happen:**

I expected the tool to perform well on clear cases but potentially struggle with ambiguous inputs involving more than one risk category.

**What actually happened:**

The recorded results showed 18 correct classifications out of 18 cases, with each case run twice. The main limitation observed was the single-category output, which cannot fully represent multiple simultaneous risks.

**Was I right?**

Partly. The tool handled the tested cases consistently, but the challenge cases demonstrated that the output design can simplify situations involving multiple risks. No prompt change was made during this testing phase.

### Change 2 — Prompt v2 — Week 4

**What I changed:**

I wrote Prompt v2. The five categories and their definitions are identical to Prompt v1. The only change is the output: the tool now gives a main risk and a secondary risk (or None), a reason for each, and a one-sentence explanation of why one risk is main and the other secondary.

**Why I thought it would help:**

In Run 2, Prompt v1 silently dropped the second risk in 9 runs (R01, R02, R05 and R12 in both runs, R14 in Run B), because it had to choose exactly one category. A secondary risk with its own reason should stop a risk from being lost without anyone noticing, and the reasons make each answer easier for a consultant to check.

**What I predicted would happen (written before running Prompt v2):**

I expect Prompt v2 to name a second risk in most of the 8 snippets where I expected one (R01, R02, R04, R05, R07, R09, R12, R14), in both runs. I expect the main category to stay mostly the same as in Run 2.

**What actually happened:**

Prompt v2 named a second risk in all 8 snippets where I expected one, in both runs. It matched my expected second risk exactly in 5 of them, named both risks in the opposite order to mine in 2 (R02, R04), and named a different second risk in 1 (R09). Missed second risks (F3) fell from 9 runs in Run 2 to 2 runs. The main category matched my expected answer on 13 of 15 snippets (87%), compared with 14 of 15 (93%) with Prompt v1. 14 of the 15 main categories were unchanged from v1, and only R02 changed, from Legal/Regulatory to Economic. Prompt v2 also introduced a new failure: in R08 it added an Economic second risk where I expected none, in both runs. Both runs were identical every time.

**Was I right?**

Mostly. I predicted that Prompt v2 would name a second risk in most of the 8 snippets where I expected one, and it did in all 8, in both runs. I predicted that the main category would mostly stay the same, and 14 of 15 did. I did not predict that the model would swap the order of the two risks in R02 and R04, or that it would add an unnecessary second risk in R08. So the change fixed the silent dropping of second risks, but it also made new kinds of mistakes possible, and a consultant would still need to check which risk is main and whether the second risk is really there.

---

## Deployment probe — from Week 2

**After the intro session:**

|                                                                       |                                                                                                             |
| --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Machine(s) I expect to use, and why                                   | Laser cutter (FabCreator, 300 × 600 mm bed, materials up to 4 mm), because the sign is a flat piece of wood that can be cut and engraved from a 2D drawing. My first plan said "CNC wood cutter"; the fablab staff showed me the laser cutter is the right machine for this. |
| The artifact I'm aiming for                                           | A small wooden desk sign reading "AI suggests. You decide.", placed on a consultant's desk next to the screen where the Risk Detector is used. |
| Which weekly session or OPEN block I'll visit for file-prep, and when | Visited on Monday 30 November 2026, during the fablab's open hours. |

**When the artifact exists — the deployment observation:**

**What I deployed:** A two-part desk sign in 4 mm poplar plywood: a 120 × 70 mm panel engraved with "AI suggests." / "You decide.", and a 100 × 60 mm base with a slot the panel stands in. Process: I asked the fablab staff how the laser cutter works and what the file needs, made the SVG with help from AI using their instructions, uploaded it to the fablab's OneDrive, measured the size and thickness of the wood, and the machine cut and engraved it. The sign is with me and ready to stand beside a screen.

**What the physical context showed that the chat window could not:** My first SVG, made with AI before I had the machine's instructions, was not usable: the base was not aligned. The file only worked once it was built on the fablab's real rules and the real thickness of the wood, which I had to get from a person and measure with my own hands. After that, the cut was quick and precise. The AI could draw a file that looked right, but only the machine and the material could show whether it was right. This is the same pattern as my Build: the output looks finished, and a human with real-world information has to check it.

**What it cost (time, materials, revisions):** About 1.5 to 2 hours at the fablab (instructions from staff, file preparation, measuring, cutting). One revision: the first SVG was replaced because the base was misaligned and it did not follow the machine's instructions. Material: one piece of 4 mm poplar plywood (cost not recorded).

**Feeds which failure class or memo section:** Memo risk 4, "Reviewers stop checking carefully". The sign is a physical prompt at the point of use, reminding the consultant that the tool suggests and the consultant decides. The misaligned first file also illustrates why the memo keeps a human check on every answer: an AI output that looks complete can still be missing the real-world facts it depends on.

*AI use: Claude (Anthropic) helped me make the SVG file from the fablab's instructions and drafted this section from my description of the visit.*

---

## Checkpoint summaries

Complete these at the relevant checkpoints.

### Checkpoint 1 — Week 4 (updated 29 November 2026 after teacher feedback)

**What it does:** First-pass classification of market-entry information into one of five risk categories.

**Measured:** Set A (18 cases written by me, each run twice): 100% on the main category. Set B (15 real snippets from published sources, each run twice): the main category matched my expected answer on 14 of 15 snippets in both runs (93%), and both runs were identical.

**Dominant failure type:** F3 Missed. Where I expected a second risk, the tool dropped it in 9 runs (R01, R02, R05 and R12 in both runs, R14 in Run B), because Prompt v1 tells it to choose exactly one category. There was also one F1 Wrong (R04, both runs).

**The failure that would matter most:** A second risk silently dropped while the answer still looks correct, so a consultant has no reason to check it and a client recommendation could leave out a risk.

**What I'd change first:** Write Prompt v2 so the tool gives a main risk and a second risk (or "none"), then run it on the same 15 real snippets twice and compare its answers against my committed expected answers. (Done, see Change 2 and Run 3.)
