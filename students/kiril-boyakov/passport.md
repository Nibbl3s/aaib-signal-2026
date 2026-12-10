# Skills Passport — Kiril Boyakov

Thirteen skills. Three checkpoints: end of Weeks 4, 8 and 12.
Rating: 🟢 Confident / 🟡 Getting there / 🔴 Need practice — plus **one sentence of evidence**
(something you did, not how you feel).

This is not a grade. Nobody marks it. Your teacher reads it and tells you where they see it
differently — the disagreement is the entire point. Commit it **on its own**, not bundled
with a post. In Week 12 you will open this file's history and see three versions of yourself.

## Checkpoint 1 — end of Week 4

**What can my tool do now?** Classify selected freight-service descriptions and return a transport mode, source quotation and explanation.

**What can’t it do yet?** Reliably handle the full range of real customer enquiries, calculate freight prices or demonstrate measured business savings.

**Which number proves its current capability?** The Build log records 20/20 passing responses on ten distinct selected inputs, using two prompt versions and repeated individual/batch testing; this is limited test evidence, not production accuracy.

| # | Skill | Rating | Evidence |
|---|---|---|---|
| 1 | Cost literacy | Choose 🟢 / 🟡 / 🔴 | My [Week 1 post](posts/week-01.md) separates token costs from human-review costs and states the assumptions behind the calculation. |
| 2 | Capability skepticism | Choose 🟢 / 🟡 / 🔴 | My [Build log](build/log.md) records classifications, appropriate abstentions and test limitations; I do not have a documented hallucination-gallery score to report. |
| 3 | Vendor claim detection | Choose 🟢 / 🟡 / 🔴 | My [Week 3 evidence](week-03-evidence/analysis.md) tags sixteen NexusAI claims and identifies five important information gaps. |
| 4 | Value quantification | Choose 🟢 / 🟡 / 🔴 | My [Week 4 analysis](week-04-evidence/analysis.md) quantifies four benefit categories, subtracts implementation and operating costs, and tests a downside scenario while distinguishing capacity value from cash savings. |

The Week 4 rating choices above remain unfilled. They are retained as the historical checkpoint. The Week 8 evidence-based rating suggestions below require my review.

## Checkpoint 2 — end of Week 8

Added 1 December 2026. **Ratings below are AI-suggested starting points for Kiril to confirm or change.** Yellow means “getting there.” These suggestions reflect the documented assistance and measurement gaps, and do not claim independent mastery.

**What can my tool do now?** Run a freight-mode classifier locally and return a label, quoted evidence and a reason, with repeated testing and recorded failure types.

**What can’t it do yet?** Reliably classify service lists and rail-only descriptions or preserve exact quotations on all cases. It requires review before any rate-table decision.

**Which number proves it?** Prompt v2 passed **6/20 strict responses (30%)**, compared with the recorded v1 local baseline of **2/20 (10%)**. Correct labels rose from **8/20 to 10/20** on ten distinct inputs, each run twice. The revision was informed by those same cases. [Retest, costs and scoring correction](week-08-evidence/build-checkpoint.md)

The Week 4 cloud record was 20/20 using a different model and mixed individual/batch prompts. That score does not describe the local model. The directly comparable local v1-to-v2 change is an increase of 20 percentage points in strict passes. The most costly plausible mistake is a confident wrong mode that sends staff to an inappropriate rate table.

| Week | Skill | Suggested rating | Evidence and next practice |
|---|---|---|---|
| 1 | Cost literacy | 🟡 Getting there | The Week 8 estimate separates €36.18 in model usage from €16,500 in review and correction time; I still need to check the operational assumptions myself. |
| 2 | Capability skepticism | 🟡 Getting there | The retest records wrong labels and quotation failures, and the proposed workflow keeps the classifier in offline evaluation. |
| 3 | Vendor claim detection | 🟡 Getting there | My design asks whether existing Copilot or Einstein capabilities can meet the verified-data requirement before adding another provider. |
| 4 | Value quantification | 🟡 Getting there | The cost model derives roughly 104 seconds of manual handling as year-one break-even; actual manual and assisted times remain unmeasured. |
| 5 | Market mechanism thinking | 🟡 Getting there | My H.Essers proposal starts from its existing tracking portal and asks whether the remaining emails justify additional AI drafting. |
| 6 | Cost projection | 🟡 Getting there | The Month 1, 6 and 12 model includes volume, review time, corrections and a separate annual reserve. |
| 7 | Lock-in detection | 🟡 Getting there | My architecture owns the model adapter and template, with a manual path when provider access fails. |
| 8 | Integration and design defense | 🟡 Getting there | The five-layer sketch maps components to the cost model; actual peer defense feedback is unavailable. |

The table includes Weeks 1–8 so the earlier four skills can be reassessed at this checkpoint. The existing template also places attack surface thinking here as skill 9. That skill remains for the Week 9 work and has no current rating.

**Draft reflection for my review:** I initially focused on cheap tokens. The later cost models and local failures made me consider how much time checking takes, which facts staff can verify and how work continues during an outage. My next step is to measure manual and assisted handling myself and use those results to reassess the proposal.

Outstanding items are personal confirmation of ratings and reflection, both peer critique forms, and ten additional harder real inputs recommended in the teacher's feedback. The original test set was reused for this checkpoint. No additional customer examples, timed staff trial, or classmate feedback are claimed.

AI assistance drafted this entry, operated the local runs and proposed the scoring. The scoring correction is documented openly.

## Checkpoint 3 — end of Week 12

| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |
