---
week: 10
title: "Is My Drewes Email Tool Legal? Classifying It Under the EU AI Act"
author: "Janis Krainis"
beat: "AI and Communication Automation in European Freight Forwarding"
skill: "Regulatory reasoning"
date: 2026-12-08
---

# Is My Drewes Email Tool Legal? Classifying It Under the EU AI Act

### Why classification matters

The EU AI Act regulates what an AI is used for, not what it is. So the same email extractor can be low-risk or high-risk depending on one design choice, and I found that choice in my own Week 8 design.

### The use case

My Week 8 design for Drewes Logistics sends customer emails to Gemini 3.1 Flash-Lite, which extracts origin, destination, weight and cargo type. An employee checks the four fields next to the original email and enters them into the transport system by hand. Drewes is real; the integration is my proposal, not approved by them.

### The classification

- **Step 1, prohibited?** No. The tool scores or ranks nobody, reads no biometrics and detects no emotions.
- **Step 2, Annex III?** Credit, insurance, education and the rest do not apply: the output is cargo data. Employment needed more thought: Annex III covers AI used for performance monitoring of workers. My governance layer logs employee corrections, and my Week 9 fix for rubber-stamped review tracks how often reviewers catch seeded errors. If those numbers are kept per person and used to judge staff, the same system becomes high-risk.
- **Step 3, Annex I?** No. It is not a safety component of a regulated product.
- **Step 4, people or personal data?** Yes. The emails can contain names and phone numbers, and staff use the output.

Result: low-risk as designed. The rule that keeps it there: log corrections per field and per model, never per employee.

### GDPR overlap

My ten test emails are synthetic and contain no personal data; I checked each one. Real emails would: names, phone numbers and possibly confidential business information. The lawful basis is legitimate interest (Art. 6(1)(f)), because Drewes must read booking requests to serve customers, backed by a written assessment. The tool does not train on the emails, so nothing is baked into model weights; erasure means deleting my log copy. Article 22 does not apply: a person reviews every output and the decision concerns cargo. The provider needs a data-processing agreement (my Week 9 top risk).

### Timeline and cost

Annex III duties apply from 2 December 2027 under the Digital Omnibus, Regulation (EU) 2026/1744 (in force 27 July 2026, per [White & Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act), read 8 December 2026). They do not apply to my design as it stands. My plan is to get Drewes' input during my internship and launch around the middle of it. I am told Drewes is strict on GDPR and that approval from the German head office takes time, so the approval request comes first. If the tool were re-tiered, a 3 to 6 month assessment means the latest honest start is 2 June 2027. As designed, my cost is 34 hours at €33 = €1,122 internally, up to about €15,000 with external legal review (course example range, not a quote). The course's high-risk example totals €95,000 to €240,000, roughly 2 to 5 times my entire €50,000 budget.

### The insight

Email automation in freight is usually low-risk. The risk comes from the data you keep about your own staff, and one logging decision is worth about €95,000 to €240,000.

### My question

My biggest uncertainty is how GDPR works in practice, how to implement it and how to sell it internally. A sharper question: would a regulator treat a log of reviewer corrections as performance monitoring even if nobody ever uses it to judge a person?

### Sources

- [Week 10 course page](https://advanced-ai-in-business.vercel.app/week/10)
- [White & Case: EU AI Omnibus enters into force](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act), read 8 December 2026
- [My Week 8 post](week-08.md), [Week 9 post](week-09.md) and [Build log](../build/log.md)

### AI-use declaration

I used Claude (Anthropic) to help draft and structure this post. I made the judgements myself, reviewed and edited the final text, and am responsible for it.
