# Skills Passport — Ksenija Maruscaka

Thirteen skills. Three checkpoints: end of Weeks 4, 8 and 12.
Rating: 🟢 Confident / 🟡 Getting there / 🔴 Need practice — plus **one sentence of evidence**
(something you did, not how you feel).

This is not a grade. Nobody marks it. Your teacher reads it and tells you where they see it
differently — the disagreement is the entire point. Commit it **on its own**, not bundled
with a post. In Week 12 you will open this file's history and see three versions of yourself.

## Checkpoint 1 — end of Week 4

- **What can your tool do now?** It classifies a customer review into one of three labels: Product Quality, Shipping, or Neutral/Other. The prompt and all 12 original test cases are recorded in the Build folder.
- **What can't it do yet?** It can misclassify ambiguous or very short reviews, ignore the required category-only output format, and produce different labels across two runs. I have not established production accuracy on a representative set of real customer reviews.
- **Which number proves it?** In my original Week 2 Build log, 8 of 12 written test reviews passed both runs (66.7%); 4 of 12 failed (33.3%). I logged one each of F1 Wrong, F4 Format, F5 Refusal, and F6 Inconsistent. These are small-sample results, not accuracy for marketing-copy generation.

- **My click:** I realised that a Build result is evidence only when the exact test inputs and outputs appear in my log. My 12-review classification test cannot prove the accuracy of a marketing-copy generator.

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 1 | Cost literacy | 🟢 | In my Week 1 cost model and Signal Post 1, I calculated that one personalized marketing email (200 tokens in at $2/1M, 400 tokens out at $12/1M) costs $0.0052 ($156/month for 30,000 runs), proving that enterprise SaaS wrappers and human editing—not raw tokens—drive marketing AI costs. |
| 2 | Capability skepticism | 🟢 | In the Week 2 hallucination gallery and Signal Post 2, I caught confident LLM fabrications and used the No-AI Decision Framework to reject generative discount pricing in favor of a deterministic RFM rule matrix because a single hallucinated 90% promo code is legally binding. |
| 3 | Vendor claim detection | 🟢 | In the Week 3 NexusAI tagging table and Signal Post 3 on Phrasee, I separated verifiable facts from "71% outperformance" and "100% brand safety" aspirations and gated the pilot on a 30-day A/B conversion test accounting for human editing overhead. |
| 4 | Value quantification | 🟡 | I built a four-category TechCorp value model. In my retrospective correction, I replace the unsupported 22% Build error assumption with the logged 4/12 (33.3%) review-classifier failure rate, explicitly as a stress-test proxy—not a measured copy-generation error rate. TechCorp volumes, conversion lift and rework time remain assumptions requiring validation. |

## Checkpoint 2 — end of Week 8 (self-assessment draft, 29 November 2026)

This checkpoint revisits **all eight skills from Weeks 1–8**, rather than simply carrying forward my Week 4 ratings. The ratings below are my provisional self-assessment based on the submitted work; I will adjust them if I cannot independently defend the evidence.

- **What can my tool do now?** My prompt-based Build classifies written customer reviews as `Product Quality`, `Shipping` or `Neutral/Other`. In Week 7 I also ran the same 12-case benchmark against local Llama 3.2 and Google Gemini 3.1 Flash-Lite, two attempts per case, and saved the raw results as CSV.
- **What can't it do yet?** It is not a production-ready multilingual system: ambiguous reviews can receive convincing wrong labels, two runs can disagree, and the cloud API can be rate-limited. The v2 prompt fixed known errors on a precommitted public-review set, but I have not yet tested it on independent unseen reviews or measured actual human correction time.
- **Which number proves it?** My original Week 2 Build passed **8/12** two-run cases (**66.7%**). In the separate Week 7 model comparison, Llama passed **9/12** two-run cases and returned **19/24** correct individual labels; Gemini passed **5/12** two-run cases, with **12/16** correct completed calls and **8 HTTP 429** failures in its 24 attempts. These are separate small-sample results. In a newer controlled Checkpoint 2 experiment on **12 precommitted public reviews**, v1 passed **10/12** twice and the revised v2 prompt passed **12/12** twice (**+16.7 percentage points**); because v2 targets observed v1 mistakes, this is an **in-sample** improvement, not an independent generalization test.

| # | Skill | Current rating | One sentence of evidence |
|---|-------|--------|----------|
| 1 | Cost literacy (Week 1) | 🟢 | I corrected my EuroShop currency conversion to multiply USD costs by 0.92 and showed why the Premium scenario totals **€9,156/month**, including assumed human overrides, rather than judging by tokens alone. |
| 2 | Capability skepticism (Week 2) | 🟡 | My 12-case review-classifier log recorded **8 passes and four F-coded failures**, including a confident wrong `Shipping` label for `Help me.`, so I now require escalation and a larger real-review test before deployment. |
| 3 | Vendor claim detection (Week 3) | 🟡 | I tagged Phrasee's claimed **71%** outperformance and **100%** brand safety as claims requiring independent testing rather than accepting them as verified performance for my audience. |
| 4 | Value quantification (Week 4) | 🟡 | I corrected the TechCorp business case by withdrawing unsupported marketing-copy test figures and using my review-classifier **4/12** failure share only as a **cross-task stress-test assumption**, not measured copy accuracy. |
| 5 | Market mechanism thinking (Week 5) | 🟡 | My six-part GEO audit of **Dignify** scored **8/18**, with Dignify absent from three sampled AI recommendations, while explicitly marking incomplete search checks as provisional. |
| 6 | Cost projection (Week 6) | 🟡 | I measured a Gemini call with **37 input and 2 output tokens**, calculated its **$0.00001225** paid-tier cost equivalent, and showed that hypothetical correction labor could dominate API fees. |
| 7 | Lock-in detection (Week 7) | 🟡 | I scored my prototype **5/15** for lock-in and tested **Llama 3.2 locally versus Gemini in the cloud**, documenting output differences, eight cloud rate-limit failures and a hypothetical **€1,680** migration estimate. |
| 8 | Design defense / integration architecture (Week 8) | 🟡 | I published a **five-layer** architecture for a fictional retailer with an illustrative **€43,601.26** Year 1 budget, human approval and manual fallback; Janis's written peer critique scored it **20/25** and recommended a supervised pilot. |

**How my ratings changed:** My Week 4 ratings remain preserved above as the historical checkpoint. I now rate capability skepticism and vendor claim detection more cautiously because identifying risks in a classroom exercise is easier than demonstrating reliable safeguards or validating vendor performance with new field data. My integration architecture is a proposal, not a deployed system.

**Reflection (Week 8):** In Week 1 I mainly asked what AI tokens cost; I now ask where the data goes, who catches wrong answers, how work continues during outages and whether human rework makes the entire project uneconomical. I have learned to separate **measured results**, **scenario assumptions** and **still-unverified promises**, and to defend a limited pilot rather than promise automatic ROI.

**Build Checkpoint 2 status (later on 29 November 2026):** **Completed as a documented v1/v2 controlled re-test.** The raw results, pre-run labels and prediction, error analysis, cost assumptions and exact delta are archived in [build-cp2-comparison.md](build/build-cp2-comparison.md). Independent holdout and multilingual verification remain future work.

## Checkpoint 3 — end of Week 12

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 9 | Attack surface thinking (Week 9) | — | |
| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |

**Revision disclosure (29 November 2026):** I used ChatGPT to help reconcile my Skills Passport to the original Week 2 Build log. I checked the numbers against `build/log.md`. This correction does not change the historical timestamps or imply the original 50-input copy-generation test occurred. The Week 7 comparison is a separate, newer experiment.

**Checkpoint 2 drafting disclosure (29 November 2026):** ChatGPT helped compile this self-assessment from my published Weeks 1–8 work and peer feedback. The ratings are provisional and must reflect my own confidence; no new model experiment or live deployment is claimed.

**Later checkpoint addendum (29 November 2026):** After the first Checkpoint 2 self-assessment draft, I ran the controlled v1 and v2 tests locally and supplied both original CSVs. ChatGPT helped verify the results and update this status; this note does not backdate the original self-assessment or claim that v2 generalizes to new reviews.
