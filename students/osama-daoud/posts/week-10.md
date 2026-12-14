---
week: 10
title: "Players Are Employees: Why Club Brugge's Injury AI Is High-Risk and My News Tool Is Not"
author: "Osama Daoud"
beat: "AI in Sports Performance – Scouting, Player Tracking and Injury Prevention"
skill: "Regulatory reasoning"
date: 2026-12-13
---
In football, players are not only athletes. Legally, they are employees. That one fact decides how the EU AI Act treats injury AI. This week I classified the Club Brugge injury desk I designed in post 8 and attacked in post 9.

## The use case

The desk has two AI parts. Zone7 reads the club's own GPS, training-load and wellness data and gives each of about 30 first-team players a daily injury-risk score; the physio decides who trains hard and who rests. My own tool reads public injury news about rival players and turns each article into a player card for the analyst. Both process data about people: one about the club's own employees, the other about players named in the news.

## The classification

**Step 1, prohibited?** Neither system scores social behaviour, sorts people by sensitive attributes or manipulates. The ban to check is emotion recognition at work, because players are workers. Zone7 estimates physical load and fatigue from GPS and questionnaires, not emotions from faces or voices, so it is not caught. A "mood from video" module would be, and I wrote that line down.

**Step 2, Annex III?** My news tool supports match preparation and decides nothing about anyone's job, so the answer is no. Zone7 is different. Annex III point 4 (employment) covers AI used to monitor and evaluate workers' performance and to allocate tasks. A daily score that shapes who trains and who plays does both. **High-risk.**

**Step 3, Annex I?** Could Zone7 count as medical-device software? Possibly, and there is no guidance for sports clubs yet. I classify conservatively, on the earlier deadline.

**Step 4.** My tool generates content with personal data, so it is **low-risk** with transparency: every card is labelled AI-generated and checked by a human.

Same club, same injuries, two tiers. Club Brugge is the deployer of a high-risk system; Zone7 is the provider and owes the conformity assessment and registration.

## The GDPR overlap

Both systems process health data (Article 9). For Zone7 the lawful basis is employment and occupational medicine (Article 6 plus Article 9(2)(h), under the club doctor), not consent: a player cannot freely say no to his employer. Article 22 stays out only as long as the physio really decides; an automatic "rest" triggered by the score would bring it in. My own public test set held health data of ten named players, so I checked it and documented the result in the repo. Week 9 changes the order of work: shadow AI with medical notes is a GDPR problem today, so it gets fixed first.

## The timeline and cost

Annex III obligations apply from **2 December 2027** (Digital Omnibus, Regulation (EU) 2026/1744). Counting back from a 3 to 6 month assessment, the latest start is June 2027. My honest start is **January 2027**, so the work lands in pre-season and not in the middle of a title race. Some duties are already due: players must know that AI evaluates their data, and no emotion features are allowed. As deployer, the club's bill is about **€55–120K**: vendor due diligence, a DPIA, oversight design and training, a data audit, legal review and the shadow-AI fixes. That is the cost of one or two avoided muscle injuries at €60K each.

## The insight

The Act does not regulate injury AI. It regulates using AI on employees. For a club, the tier question is therefore a contract question: will Zone7 put its classification, its conformity documents and full data export in writing by mid-2027? If not, the pilot stops. That is the same condition my capstone sets.

*AI disclosure: I used Claude to structure the post and check the dates. The classification, the Week 9 findings and the cost estimate come from my own Week 10 labs; dates checked against the AI Act as amended by Regulation (EU) 2026/1744 (in force 27 July 2026).*
