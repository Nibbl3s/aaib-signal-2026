---
week: 10
title: "Is a Football Scouting Tool a Hiring Tool? The AI Act Might Say Yes"
author: "Gaetan Werbrouck"
beat: "How Football Clubs Use Data to Find Undervalued Players"
skill: "Regulatory reasoning"
date: 2026-12-13
---

A scout who ranks forty strikers with software is building a shortlist of people to hire. The EU AI Act has a high-risk category for software that selects people for jobs, and it may cover football. That one classification could cost more than my whole first-year budget.

## The use case

My outside proposal for KV Mechelen, not seen by the club and not affiliated with it, has three scouts reviewing about 200 player profiles a month. ScoutLab turns each into position-relative percentiles and similar players, and a language model can draft a short note. A scout reads every output and decides.

## The classification

Step 1, prohibited practices: no. It does not score social behaviour, read emotions, categorise faces by sensitive traits or identify people by biometrics, so none of the Article 5 bans fit, and none of its December 2026 additions apply either. Step 2, Annex III: point 4(a) covers AI intended for the recruitment or selection of natural persons, including evaluating candidates. A professional player signs an employment contract, so shortlisting him looks like selecting a candidate. Article 6(3) lets narrow, preparatory tools escape high-risk, but a system that profiles natural persons is always high-risk, and a percentile profile of a named player is profiling. Step 3, Annex I product safety: no, a scouting app is not a safety component of any regulated product. Step 4, transparency: the optional note is generated text, so it needs AI labelling under Article 50 whatever the tier.

My provisional answer is therefore high-risk under Annex III 4(a). I found no guidance on whether athletes count as candidates, so this is my reading of the Annex wording, not a ruling. If the club used ScoutLab only to study past performance, not to choose whom to sign, the answer could differ. That is the uncertainty my plan is built around.

## The GDPR overlap

Named players with their statistics are personal data, even when public, though I found no special-category data in my test files. I would rely on legitimate interest (Article 6(1)(f)), which needs a written three-step test: purpose, necessity and balancing. Article 22 does not apply while a scout genuinely decides, but the SCHUFA ruling (C-634/21) says a score can count as the decision if the person deciding leans on it heavily. So the scout has to see the numbers, not only the note. Special-category data is the other trap: a player's health or ethnicity must never enter the data.

## The timeline and the cost

Under the Digital Omnibus (Regulation (EU) 2026/1744, in force 27 July 2026) the Annex III high-risk duties apply from 2 December 2027; I checked this on 12 December 2026 through secondary sources, because I could not read the Regulation text. Counting back six months gives 2 June 2027 as the latest start. I would ask a lawyer about 4(a) in January. My rough cost is €25,440 to 44,800 (my assumed day rates), against €4,600 left of a €10,000 budget. If a lawyer says it is not high-risk, it falls to about €3,000 to 4,700. As far as I found, no AI Act fine has been confirmed yet.

## The insight

My Week 9 test changes the order of work. A planted instruction in the Team field was obeyed three times out of three, and my checker passed every note. High-risk rules demand accuracy and robustness, so I fix that before I write any documentation. The tier follows the use, and I do not yet know which use the law will see.
