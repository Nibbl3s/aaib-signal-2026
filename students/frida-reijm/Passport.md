# Skills Passport — Frida Reijm

Thirteen skills. Three checkpoints: end of Weeks 4, 8 and 12.
Rating: 🟢 Confident / 🟡 Getting there / 🔴 Need practice — plus **one sentence of evidence**
(something you did, not how you feel).

This is not a grade. Nobody marks it. Your teacher reads it and tells you where they see it
differently — the disagreement is the entire point. Commit it **on its own**, not bundled
with a post. In Week 12 you will open this file's history and see three versions of yourself.

## Checkpoint 1 — end of Week 4

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 1 | Cost literacy | 🟡 | In Week 1, I compared AI model pricing and calculated token costs for different usage levels. In my Week 4 Omoda business case, I also calculated estimated annual token costs, implementation costs and maintenance costs. I understand the calculations better now, but I still need to improve at checking all assumptions behind them. |
| 2 | Capability skepticism | 🟡 | I tested my AI tool for generating fashion product descriptions with 12 inputs. Eight outputs were fully successful, while four contained issues such as unsupported marketing claims, missing information or contradictory sizing details. This showed me that an AI output can sound convincing while still being incorrect, so human review is important. |
| 3 | Vendor claim detection | 🟡 | In Week 3, I analysed claims about AI in fashion marketing and e-commerce, including claims connected to Omoda's Discover the Look feature. I learned to question how results such as higher conversion rates are measured and whether there is enough evidence to support a claim. I still need more practice finding independent evidence to verify vendor or company claims. |
| 4 | Value quantification | 🟡 | In Week 4, I created a business case for AI-generated product descriptions in a hypothetical Omoda scenario. I estimated a gross annual time-saving benefit of €126,000 and, after estimated correction and implementation costs, a Year 1 net benefit of €41,818. I also tested what would happen if the time-saving benefit was 50% lower. The figures are assumptions that still need validation with real practitioner data. |

## Checkpoint 2 — end of Week 8

### Build reflection

**What can my tool do now?**

My Fashion Product Description Assistant can turn supplied product facts into a short webshop description. Prompt v2 is designed to use only the information provided and to return `NEEDS_REVIEW` for contradictory details or `INSUFFICIENT_INFORMATION` when there are not enough facts.

**What can't it do yet?**

I have not yet demonstrated that Prompt v2 improves the measured success rate on the same 12 test cases. I have also not completed the second-model comparison, so I cannot yet compare two models fairly. The tool still needs human review before product descriptions are published.

**Which number proves where the Build stands?**

The original Prompt v1 test achieved **8 successful outputs out of 12 (66.7%)**. This is my baseline, not a measured Prompt v2 result. One Gemini API call used **503 tokens** and had an estimated token cost of **$0.0002145**.

Compared with Week 4, I now have a more specific prompt with explicit safeguards, a documented failure analysis and a measured API call. However, the improvement in quality still needs to be tested rather than assumed.

### Skills self-assessment

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 5 | Market mechanism thinking | 🟡 | In Week 5, I completed a preliminary GEO audit of LOAVIES using six criteria and assessed how AI-mediated product discovery could affect the brand. I identified that LOAVIES should improve machine-readable product information and independent online authority. Some technical checks and repeated AI-prompt tests were not completed, so parts of my assessment remain provisional. |
| 6 | Cost projection | 🟡 | In Week 6, I measured a Gemini API call using 432 input tokens and 71 output tokens, then projected token costs at different usage levels from 100 to 100,000 calls per day. I also identified that token costs exclude human review, implementation and maintenance. I still need stronger evidence for real error-correction costs and actual usage. |
| 7 | Lock-in detection | 🟡 | In Week 7, I created a lock-in scorecard for the proposed Omoda product-description use case. It scored 7/15, indicating moderate estimated lock-in risk. I proposed storing prompts and product data independently and using an abstraction layer, with an estimated migration effort of 40–80 engineering hours. These migration hours are a planning estimate, not a measured result. |
| 8 | Integration & architecture design | 🔴 | I understand the basic build/buy/connect choices from Week 7 and recommended using an existing LLM API rather than building a proprietary model. However, I have not yet completed and tested a full five-layer architecture with data flows, integration, human review, fallback and governance. I need more practice turning the model choice into a complete, feasible system design. |
| 9 | Attack surface thinking | 🔴 | I have not yet completed a structured attack-surface analysis of my Build. I need to identify how inputs could be manipulated, what data the tool exposes, and how failures or misuse could affect the business. This is an area for further practice. |

### Reflection — How has my thinking about AI changed?

At the start of Week 1, I mainly focused on what AI could produce and how much the model cost. I now understand that a useful AI solution also depends on evidence about its accuracy, the cost of errors, data control and the ability to switch providers. I have become more critical: I no longer assume that a fluent output is correct or that a low token price automatically makes a solution valuable.

## Checkpoint 3 — end of Week 12

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |
