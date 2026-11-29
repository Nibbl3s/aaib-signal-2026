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

## Checkpoint 2 — end of Week 8

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 5 | Market mechanism thinking | — | |
| 6 | Cost projection | — | |
| 7 | Lock-in detection | — | |
| 8 | Integration & architecture design | — | |
| 9 | Attack surface thinking | — | |

## Checkpoint 3 — end of Week 12

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |


**Revision disclosure (29 November 2026):** I used ChatGPT to help reconcile my Skills Passport to the original Week 2 Build log. I checked the numbers against `build/log.md`. This correction does not change the historical timestamps or imply the original 50-input copy-generation test occurred. The Week 7 comparison is a separate, newer experiment.
