# Skills Passport — Janis Krainis

Thirteen skills. Three checkpoints: end of Weeks 4, 8 and 12.
Rating: 🟢 Confident / 🟡 Getting there / 🔴 Need practice — plus one sentence of evidence
(something you did, not how you feel).
This is not a grade. Nobody marks it. Your teacher reads it and tells you where they see it
differently — the disagreement is the entire point. Commit it on its own, not bundled
with a post. In Week 12 you will open this file's history and see three versions of yourself.

## Checkpoint 1 — end of Week 4

### Retrospective evidence correction (29 November 2026):

- My tool extracts origin, destination, weight and cargo type from freight requests.
- It cannot yet reliably handle ambiguous weights or preserve every multi-leg detail; live deployment has not been validated.
- Evidence: 17/20 outputs correct (85%) and 8/10 cases correct in both runs (80%) on 10 synthetic inputs, as recorded in [the Build log](build/log.md).

| # | Skill | Rating | Evidence |
|:---:|---|:---:|---|
| 1 | Cost literacy | 🟢 | My corrected Week 1 EuroShop model separates input and output pricing, converts dollars to euros and includes human rework; the corrected Week 4 model separates token and implementation costs. |
| 2 | Capability skepticism | 🟢 | In my Week 2 post ("Stop Forcing AI to Do Basic Math"), I proved why deterministic rules are required for financial data and separated low-risk F3 omissions from high-risk F2 fabrications in my Build prototype. |
| 3 | Vendor claim detection | 🟢 | In my Week 3 post ("Deconstructing FreightMynd's AI Email Triage"), I stripped out unverified "95% accuracy" marketing claims and pressure-tested my freight automation business case against a 50% benefit haircut. |
| 4 | Value quantification | 🟡 | The revised Week 4 model uses 8/10 consistently passing cases as an 80% planning proxy and subtracts €23,119 in AI costs and €177,600 in rework; operating volumes and conversion gains remain estimates. |

**Reflection prompt (click):** The corrected value model shows that human rework, not token pricing, drives the investment decision. This is a proposed reflection for personal confirmation, not a new experiment or a self-rating change.

**AI use:** ChatGPT assisted with restructuring the checkpoint evidence and checking the numerical corrections. The original project and recorded results are retained.

## Checkpoint 2 — end of Week 8

- What can my tool do now? It can extract four important shipment details from freight emails using both local and cloud AI models.
- What can't it do yet? It cannot reliably process every email without human supervision or guarantee that the AI service will always be available.
- What number proves it? After revising the prompt, my Gemini success rate increased from 45% to 90%, and Qwen increased from 25% to 70% on the same ten synthetic emails, each tested twice. See [my Build log](build/log.md). These are not production accuracy figures.

| # | Skill | Rating | Evidence |
|:---:|---|:---:|---|
| 1 | Cost literacy | 🟢 | I used actual token usage to calculate the cost of my Build with AI assistance. |
| 2 | Capability skepticism | 🟢 | I tested two AI models and identified situations where they still fail. |
| 3 | Vendor claim detection | 🟢 | I learned to question AI accuracy claims and look for measurable evidence, including in my Week 3 FreightMynd analysis. |
| 4 | Value quantification | 🟡 | I calculated potential savings and costs with AI assistance, but I still need real operational data. |
| 5 | Market mechanism thinking | 🟡 | I explored how AI can influence competition in freight forwarding in Week 5. |
| 6 | Cost projection | 🟢 | I worked through the cost of my proposed integration at three different volumes with AI assistance. |
| 7 | Lock-in detection | 🟢 | I ran both a local and cloud model to understand the trade-offs. |
| 8 | Integration & architecture design | 🟡 | I developed a five-layer design around my Build with AI assistance, but have not deployed it. |
| 9 | Attack surface thinking | — | Not yet assessed; reserved for the next relevant course activity. |

### My reflection

At the beginning of this course, I mainly looked at what AI could automate. Now I pay more attention to whether it actually makes sense for the business.

Testing local and cloud models myself helped me understand that cheaper AI is not always cheaper for the company. Mistakes, human review and service availability can have a much bigger impact than token costs.

I think my biggest improvement is that I now look at AI as one part of a business system rather than a solution to everything.

**My capstone direction:** 🟡 Continue with freight email automation, but validate further. My results show potential, but I need more testing with new emails before recommending real implementation.

**AI use:** I ran the benchmarks myself and collected the results. I used ChatGPT to help revise the prompt, analyse the results, develop the architecture and structure and formulate this self-assessment. I approved the ratings before committing.

## Checkpoint 3 — end of Week 12

| # | Skill | Rating | Evidence |
|:---:|---|:---:|---|
| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |
