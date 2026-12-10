---
week: 10
title: "Is My Claims-Inbox Sorter High-Risk? The Word Non-Life Does Not Answer It"
author: "Guillaume Vandenweghe"
beat: "What AI really costs in the insurance sector, with a focus on claims handling and customer service"
skill: "Regulatory reasoning"
date: 2026-12-10
---

Insurance is named in the EU AI Act's high-risk list, so any AI near claims gets called "high-risk" in the first meeting. For my claims-inbox sorter, the honest answer is no. But not for the reason most people give, and the gap between the two answers is about €40,000.

## The use case

Leie Verzekeringen (my Week 8 composite: a Belgian non-life insurer with 20,000 customer emails a month) receives emails in a shared Microsoft 365 mailbox. A keyword net with no AI sends words like "klacht" or "ombudsman" straight to the complaints queue. Every other email goes to `gemini-3.1-flash-lite` on Vertex AI in the EU, which returns one of six queues and a language. A handler sees the tag in Outlook. The AI never writes to a customer or decides a claim.

## The classification

**Step 1, prohibited?** No, but two bans need reading. Emotion recognition is banned at work and in education, and it is about biometric data. My sorter reads text from customers, not faces or voices of employees. Spotting an angry complaint is not emotion recognition. Social scoring: the tag sorts an email, not a person. The new ban of 2 December 2026 (non-consensual intimate images) does not apply.

**Step 2, Annex III?** This is the step that decides it. Annex III covers risk assessment and pricing in life and health insurance, and the course gives "claims triage for coverage decisions" as an example. The easy answer is "we are non-life, so no". That is wrong: in Belgium, hospitalisation cover is sold as non-life insurance. The real reason is the function. A queue tag does not assess a risk, set a price or decide coverage. It decides which handler reads the email first, and that handler decides the claim.

**Step 3, Annex I?** No.

**Step 4?** Yes, it processes personal data. **Tier: low-risk, settled at Step 2.** No customer talks to it and it publishes nothing, so the Article 50 transparency duties do not apply. AI literacy (Article 4) does, and it doubles as my Week 9 shadow-AI fix.

## The GDPR overlap

GDPR is a separate check. The lawful basis is the insurance contract (Article 6(1)(b)), plus legitimate interest for third-party claimants. Bodily-injury emails hold health data, so Article 9 needs its own condition, the one Leie already uses for claims. Google becomes a processor: a data processing agreement (DPA) is needed. Article 22 does not apply, because a tag is not a decision about a person.

## The timeline and cost

As a low-risk system, its duties apply now: AI literacy since 2 February 2025, and GDPR before go-live. Cost (est.): classification memo, DPIA, DPA, literacy training and a privacy-notice update come to **€5,320**, about 9% of the €60,000 budget.

If Leie classified it conservatively as high-risk, the Annex III deadline is 2 December 2027. With a six-month assessment, the honest start is **2 June 2027**. The cost line by line is **€45,448**, about 76% of the budget.

## The insight

The tier rests on one sentence: "the tag never decides coverage." If Leie ever uses the tag to rank which health claims get paid first, that sentence is false and the €40,000 difference arrives. So the cheapest compliance control is a written rule saying what the tag may never be used for.

Sources: AI Act as amended by Regulation (EU) 2026/1744 (OJ 24 July 2026); White & Case, 27 July 2026; FPF timeline, July 2026; course Week 10 page.

*AI note: Claude helped with structure, cost formulas and source checks. The classification, the assumptions and the conclusions are mine.*
