---
week: 11
title: "Same AI, Different Sector: What Hospital Discharge Letters Taught Me About My Quote Tool"
author: "Max"
beat: "How can AI automation transform the workflow of a digital manufacturing company?"
skill: "Cross-domain transfer"
date: 2026-12-14
---

I built my ten-skill framework on one small 3D printing shop. This week I tested whether it is mine or universal, by running it on a sector I know nothing about: Belgian hospitals. The questions survived. Most of my answers did not.

## The Framework Application
My tool reads free-text quote requests for O&D Impression 3D and returns five fields. The hospital twin is real: ZAS (Antwerp), AZ Maria Middelares (Ghent) and UZ Brussel built an app that rewrites discharge letters in plain language, 40,000 letters a year in the first phase, in Dutch, French and English. Same modality: an LLM reading free text.

| Skill | My quote tool | The hospital letter tool |
|---|---|---|
| 1 Cost | €0.05 a year in tokens, €1,788 in year 1 once people are counted | Tokens stay trivial next to physician review time, which would be the real bill (my estimate, no vendor figure published) |
| 2 Capability | 3 and 4 of 13 inputs right, strictly scored | UMC Utrecht found facts omitted in about 40% of GPT drafts and invented in under 30% |
| 3 Vendor claims | Xometry: I tagged each claim by how easy it is to test | icometrix: "some 200 hospitals" is checkable, "leading" is not, and I found no outcome data |
| 4 Value | Year 1 cost €1,788, no saving proven | No euro figure published, only "better adherence" |
| 5 Market | Quote platforms, city queries | Referring doctors and government health portals |
| 6 Scale | 3x volume: €2,296 | 10x volume: tokens still small, so review hours decide |
| 7 Lock-in | Google 6/15, one hour to exit | A European university hospital runs an open model on its own servers |
| 8 Design | A partner checks every row | A physician must sign every letter |
| 9 Attack | A fake "agreed price" in the form | An instruction hidden in a clinical note |
| 10 Regulation | Minimal risk under the AI Act | Depends on intended purpose: possibly a medical device (MDR), always health data (GDPR Article 9) |

Rows 1, 2, 3 and 6 were the same questions with the same shape: tokens are cheap, people fixing failures are not, and the vendor's best claim is the one you cannot check. Row 7 surprised me. In Week 7 my local model scored 0 of 13, so I stayed on Google. The hospital runs its model on-site anyway, because there the data decides, not the score.

## Sector-Specific Risks
A generalist would miss three risks in digital manufacturing.

**The error becomes an object.** A wrong quantity or size is not a bad email. It is a wasted reprint: material, machine hours and a late order. My input 9 asked for a grid whose size contradicted its tile count.

**The customer's file is their IP.** Prototype designs are the product. Where the message goes, and whether Google's free tier lets reviewers read it, is a competitive question. In a hospital it is a legal one; in my shop it is a trust one, and a leak would cost us the customer.

**A harmless request can hide a safety use.** My input 8 asked for water collectors for vehicle sunroofs. The tool is not high-risk because it only reads the request, but it cannot judge whether the part is. It should flag, not decide, because a generalist would see only a text-reading tool and miss the safety use behind the words.

## The Insight
The framework transfers as a list of questions. What does not transfer is the weight of each answer: error cost, regulation and data sensitivity are sector-specific, and they decide the budget. In my shop, review time dominates. In a hospital, compliance would dominate, which fits the course's own range of €200,000 and up. I also found a gap: the course's healthcare matrix cites HIPAA, a US law; in Belgium the relevant ones are the MDR, GDPR Article 9 and the national medicines agency (FAMHP).

What I would have to learn before advising a hospital: how its regulator decides whether a text tool is a medical device, and what a physician's signature means legally. Those two decide everything else.

## The Question
Week 12 is synthesis, and my recommendation still rests on one number I never timed: two minutes to fix a failed row. Should my capstone say so in the first sentence?

*Sources: UMC Utrecht GPT pilot page; element61 and VRT on the ZAS app; Focus on Belgium on icometrix; Materialise and CMS Law on MDR software; Week 4 to 10 files.*

*AI use: Claude helped draft and structure this post; the data and the tests are mine, and the sources were checked on 14 December 2026.*
