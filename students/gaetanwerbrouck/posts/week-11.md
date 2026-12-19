---
week: 11
title: "I Tested My Scouting Framework on a Hospital. Three Answers Survived."
author: "Gaetan Werbrouck"
beat: "How Football Clubs Use Data to Find Undervalued Players"
skill: "Cross-domain transfer"
date: 2026-12-19
---

A framework built in one sector can look finished and still fail in the next, because the questions travel and the answers do not. I tested mine on a sector I know nothing about, a hospital, and then took it back to football recruitment.

## The framework application

The hospital case was a real Belgian project: three hospitals, led by ZAS in Antwerp, are testing AI that rewrites discharge letters for patients in plain language. About 40,000 reports a year are in scope, and the simplified versions are not reviewed by doctors.

**Cost.** My football note costs about €0.011 a report. Using the same arithmetic, the hospital version comes to about €0.017 a report and €677 a year, an assumption of mine. In both sectors the model is the cheap part. Checking is not: two minutes of clinician time per letter would cost about 118 times more than the tokens.

**Capability.** In football, my local model passed 4 of 20 test notes and Claude 19 of 20. For hospitals, a Flemish study had 31 clinicians rate GPT-4o summaries of 30 synthetic letters. Nearly 70% were good or very good, but medication hallucinations reached 7.8%. In football a wrong note wastes scout time. Here it can mean a wrong drug instruction.

**Vendor claims.** A Leuven vendor, icometrix, calls its software "the established clinical standard" for MS care. The FDA filings I saw describe bench testing only. In football, a vendor I audited cites a 327-player backtest. Same pattern: one hard fact next to a soft claim.

**Value.** My football saving of €16,000 a year rests on 10 minutes saved per profile that I never timed. The hospital value rests on a guess of mine that one report in 20 avoids a call. Both stand on one unmeasured number.

**Lock-in, design, attack.** The model is swappable in both. What locks you in is the proof that a replacement is safe, which needed 31 clinicians in the hospital study and a data feed in my case. My Week 9 test planted an instruction in a team name, and the note obeyed 3 of 3 times while my checker passed all 3. Hospital letters are free text from many authors, so the hole is the same.

**Regulation.** This is where the answers split. In Week 10 I reasoned that ScoutLab may be high-risk under Annex III 4(a) because it profiles players, who are employees. The hospital tool sounds more dangerous, yet I read it as low-risk under the AI Act because it only rewrites text. Medical device rules and GDPR Article 9 health data apply instead.

## Sector-specific risks

Three things a generalist would miss in football recruitment.

First, players are future employees. A scouting tool that profiles named people may fall under the hiring rules in Annex III 4(a). I estimate €25,440 to €44,800 of compliance work if it does, two to four times my whole first-year budget, and a lawyer's answer could cut that to about €3,000 to €4,700.

Second, a shortlist has market value. If someone learns which players a club is studying, they can move the price. My Week 9 test showed the model can be steered, and a generalist would worry about privacy and miss the negotiating position.

Third, the data are borrowed and thin. My default dataset is 339 Premier League rows from 2023/24 with no licence I can point to, and market values are another site's estimates. One season of one league cannot show that a player is undervalued, and I would not trust a dashboard built on it alone.

## The insight

The ten questions held in both sectors. The answers changed in four: cost of an error, where the budget goes, the regulator, and the data's sensitivity. The mistake I nearly made was treating "healthcare" as high-risk automatically. The lesson matrix says so, but my use case is probably not, so the use decides the tier, not the sector. I also learned which skill depends most on domain knowledge: regulatory reasoning. To advise in healthcare I would first have to learn where the Medical Device Regulation draws the line between software that explains and software that is a device, and I could not find that out alone.

## The question

Which of my own numbers, the 10 minutes saved or the 200 profiles a month, would break first if a real club timed it? That is what I want to test before the capstone memo.

*Sources: ZAS project (Belga, VRT, April 2026); JMIR Med Inform 2026;14:e90374; icometrix press release 2018 and FDA 510(k) K192130; my Weeks 3 to 10. Hospital figures marked as assumptions are mine. KV Mechelen is my outside proposal, not affiliated.*
