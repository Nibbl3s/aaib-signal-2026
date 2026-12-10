---
week: 10
title: "Is My AI Quote Tool Legal? O&D 3D Under the EU AI Act, and Why GDPR Is the Real Test"
author: "Max"
beat: "How can AI automation transform the workflow of a digital manufacturing company?"
skill: "Regulatory reasoning"
date: 2026-12-10
---

A hiring tool and a quote tool can run on the same model and get opposite legal answers, because the AI Act regulates what a system is used for, not what it is. Before spending another euro on my quote tool, I classified it.

## The Use Case
O&D Impression 3D receives about 12 quote requests a month through a web form, in four languages. My tool sends each message to gemini-3.5-flash-lite, which returns five fields as JSON. It never prices and never writes to the customer. A partner checks every row. It is the Week 8 design that I attacked in Week 9.

## The Classification
**Step 1, prohibited?** No. It does not score people, read emotions, sort anyone by biometric data or manipulate anyone. The ban added on 2 December 2026 (intimate images) does not apply either.

**Step 2, Annex III?** No. The list covers decisions about a person's access to employment, education, credit, insurance and similar. My tool reads a request for a quote and decides nothing about a person.

**Step 3, safety component of a regulated product?** No. It is back-office software. Some parts O&D prints may be safety-related, like the sunroof water collectors in my test set, but the tool does not control them.

**Step 4, interacts with people or processes personal data?** It processes personal data, so the course tree ends at low-risk. In practice that means minimal: Article 50 covers chatbots and AI-generated content, and nothing the AI writes reaches a customer.

Tier: minimal risk. The one AI Act duty that remains is AI literacy (Article 4), which the Omnibus softened to "take measures to support" staff understanding.

## The GDPR Overlap
This is where the real exposure sits. The script removes the name, email and phone fields, but customers also type names and numbers into the message, and those go to Google. The lawful basis is Article 6(1)(b), steps taken at the customer's request before a contract, with Google as a processor. On the free tier prompts may be read by human reviewers (Week 7), so I would use the paid tier after reading its terms. I do not train on the data, so the erasure problem does not arise. Article 22 does not apply: a partner checks every row, and a quote has no legal effect. The privacy notice must still say that AI reads the messages.

## Timeline and Cost
Bans have applied since February 2025 and the transparency grace period ended on 2 December 2026; neither touches this tool. The Annex III duties start on 2 December 2027 and apply only if the tool changes use. If it did, a six-month assessment means starting by 2 June 2027.

Cost now: a privacy-notice line €23, the redaction fix €92, a one-page AI rule and briefing €69: €184 (est., at €46 an hour). €161 of it is already in Week 9's €253; only the €23 is new. The course's retailer example, if high-risk, was €95,000 to €240,000.

## The Insight
For a small manufacturer, the AI Act is mostly a classification exercise: four questions, zero euros, and the answer is minimal risk. The money and the legal exposure sit in GDPR and in where customers' messages go. The Act will matter at the next feature: a chatbot on the website would change Step 4 and trigger Article 50.

*AI use: Claude helped draft and structure this post; the data and the figures are mine, and the dates were checked against EUR-Lex and law-firm summaries.*
