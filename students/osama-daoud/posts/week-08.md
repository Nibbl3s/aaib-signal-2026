---
week: 8
title: "Designing Club Brugge's Injury Desk: Two AI Tools, One Rule – The Club Keeps the Evidence"
author: "Osama Daoud"
beat: "AI in Sports Performance – Scouting, Player Tracking and Injury Prevention"
skill: "Design defense"
date: 2026-11-30
---
Football clubs rarely buy one AI tool. They buy a GPS system, then a wellness app, then an injury predictor, and each one arrives with its own dashboard. Nobody designs how they fit together, so nobody can say which tool was right when a player breaks down. This week I designed the integration for my capstone club, Club Brugge, and then attacked my own design the way a board would.

## The company

Club Brugge is a Belgian Pro League club with a first team of about 30 players. My scenario: the Head of Performance wants an "injury desk" for next season, with two AI jobs. First, Zone7's injury-risk forecasting for our own players (my capstone question). Second, my own Build: a prompt that turns injury news about rival clubs into a short player card. The constraints I assume: a pilot budget that must pay for itself (one muscle injury costs about €60,000 in salary, my estimate), one data analyst, a medical staff who already work long days, and health data, the most sensitive data a club holds.

## The architecture

**1. Data.** Internal: GPS and training-load data, the daily wellness questionnaire and the medical injury log. External: public injury news in Dutch, French and English. The key decision: the club keeps its **own copy** of everything, including one simple table that no vendor owns: every risk alert, what the staff did, and whether the player got injured. In Week 7 I found that svexa's terms say data export "may be limited", and that this history is what a club loses.

**2. AI models.** Zone7 is bought: a proprietary model, delivered as scores, marked as lock-in (8/15 in my Week 7 scorecard). My news tool is connected: prompt v1 on a budget cloud model through an EU endpoint, at a measured $0.000198 per article. I rejected the free model I own: llama3.2 scored 12 of 24 with v1, and 9 of 24 after I added seven rules to the prompt. More rules made the small model worse, not better.

**3. Integration.** A nightly export from the GPS and wellness systems goes to Zone7 through its connector, and the same export goes to the club's own storage. News articles are pasted in by the analyst or collected by a small script; the card goes into a shared list. Fallback: if Zone7 is down, the sports scientists use the load reports they use today; if the AI API is down, the analyst reads the articles. Nothing stops.

**4. Interface.** Zone7's daily risk report goes to the sports scientists before the morning meeting. The physio decides; the AI only flags. Every news card is checked against the article before anyone uses it, because my tool's worst failure is an invented answer that looks correct (the "ligament" it once gave for Mbappé). The Injury Board I designed for the fablab puts the same rule on a desk: "AI reads, human checks", with a "Checked by physio" box.

**5. Governance.** Every alert, decision and injury goes into the club's log, so after one season the club can calculate Zone7's false-alarm rate itself. Health data is special-category data under GDPR, so the contract needs a data-processing agreement, EU hosting and a deletion and export clause. Under the EU AI Act, a system that monitors employees' performance may count as high-risk; players are employees, so this needs a legal check before go-live.

## The defense

**"Why not use the GPS supplier's built-in dashboards?"** Maybe they are enough. That is exactly why this is a one-season pilot, measured against the club's own log, and not a purchase.

**"What does it cost at scale?"** My news tool costs almost nothing in tokens: about €0.03 a month for 150 articles, or €0.10 for 500 if we follow ten leagues. Fixing its errors costs more: about €8.82 a month at my measured 4.2% error rate. Zone7's price is not public; the break-even is one prevented muscle injury per €60,000 of fees.

**"What if the vendor triples the price?"** The club's own copy of the data and the alert log make switching to another vendor a month of work, not a restart. That is the point of keeping the evidence.

**"What is the risk you are not seeing?"** That staff stop checking. My Build taught me that the dangerous error is the confident one. A busy physio who trusts the score is the weak point, not the model.

## The question

The one thing I am least sure about: will Zone7 accept that the club measures its false alarms in its own log and walks away if they are too high? If it will not, the design is not the problem; the vendor is.

*AI disclosure: I used Claude to structure the post and check the numbers. The design, the Build measurements (Weeks 2, 6, 7 and 8) and the conclusions are my own. Prices: Gemini 3.5 Flash-Lite, $0.30 / $2.50 per 1M tokens, verified 24 July 2026.*
