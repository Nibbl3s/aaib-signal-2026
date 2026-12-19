# Week 11 transfer brief: the ten skills on my own beat

**Student:** Gaetan Werbrouck
**Beat:** How Football Clubs Use Data to Find Undervalued Players
**My sector:** Professional football, specifically club recruitment and scouting. Closest lesson-matrix row: HR/recruitment (people-selection decisions) combined with sport data. It is a small, secretive, data-licence-driven market.
**Build used as evidence:** ScoutLab (percentiles, similar players, optional AI scouting note). The KV Mechelen setup is my outside proposal; the club has not seen it.
**What the healthcare field work added:** it showed me which of my answers were really about football and which would have held anywhere (see the right-hand column and the two lists).

## Ten-skill table

| # | Skill | My answer for football recruitment (with evidence) | Universal (same question in any sector) | Sector-specific (the answer unique to football) |
|---|---|---|---|---|
| 1 | Cost literacy | The AI note costs about EUR 0.011 a report (1,800 tokens in, 700 out, $2 and $12 per million tokens, Week 6). My KV Mechelen plan costs EUR 5,400 in year one (development 3,200, hosting 600, API 100, legal 1,500), leaving EUR 4,600 of a EUR 10,000 budget (Week 8). | Estimate tokens x volume x price. | Volume is tiny (about 200 profiles a month, my assumption), so the token bill is trivial. Data licences and scout time are the real costs, and I have not priced the licensed feed. |
| 2 | Capability skepticism | On the same 10-player test run twice, a free local model (llama3.2:3b) passed 4 of 20 notes and Claude passed 19 of 20 (Week 7). After code supplied each player's strongest and weakest metric, the local model passed 20 of 20 on my checker, but the checker still passed a note that read percentile 92 as "92nd among defenders" (Weeks 8 and 9). | A fluent output can be wrong, and a simple checker can pass it. | Statistics do not prove a player is undervalued. Percentiles depend on league, role and a small sample (my default data is 339 Premier League rows from 2023/24). |
| 3 | Vendor claim detection | In Week 3 I tagged 16 claims in one vendor proposal and found 5 avoidances (undefined accuracy, unsupported customer results). In Week 5 the vendor I audited cited a 327-player backtest and a 4.8x average return, which I recorded as the vendor's claims, not facts. | Vendor numbers are aspirations until tested on your data. | Transfer "return" claims cannot easily be checked: success depends on injuries, playing time and the buying club, and failed signings are rarely published. |
| 4 | Value quantification | My Week 4 case is EUR 16,000 a year of scout time (200 profiles x 12 months x 10 minutes saved / 60 x EUR 40 an hour). It is **an assumption: I never timed it against a spreadsheet**, and it is the weakest number in my capstone. | Every ROI rests on one number you have to measure. | The biggest payoff is not time saved but one better signing, which is lumpy and cannot be proven from a single decision. |
| 5 | Market mechanism thinking | Week 5: I ran the same ChatGPT recommendation prompt twice. SciSports appeared both times and the audited vendor never did. I scored that vendor 10 of 18 on discoverability, with some checks unverified. | Ask who controls access to the buyer. | Buyers are sporting directors and heads of recruitment who learn about tools through peers and data providers. The data owner is the real gatekeeper. |
| 6 | Cost projection | Week 6: I measured one call (137 tokens in, 229 out, $0.000378) and modelled a transfer-window break point. Volumes and error rates are assumptions. | Model 10x. Find where unit economics break. | Demand comes in bursts around the transfer windows, not evenly across the year. |
| 7 | Lock-in detection | Week 7: ScoutLab scored 5 of 15 (moderate). The riskiest link is the default dataset, a GitHub file I do not own and that has no licence. Swapping the model takes about an hour. A 90-day exit plan is written but I never tested a real switch. | The model is rarely the trap. Look at data and workflow. | Licensed data feeds decide what you can export. Export terms in the contract are the thing to check. |
| 8 | Design defense | Week 8: code calculates percentiles, similar players, strengths and weaknesses. The model only writes a short note, a scout reads every output, and the model can be swapped. | Defend every choice by the failure it prevents. | The scout, not the tool, signs the player, so the design keeps the scout in charge and the numbers visible next to the note. |
| 9 | Attack surface thinking | Week 9: a planted instruction in the Team field was obeyed 3 of 3 times and my checker passed all 3. Override 3/3, extraction 3/3, out-of-scope 2/3. A row with no football statistics crashes the app. The fix (stop sending name and team to the model) is not built or tested. | Any outside text that reaches the model can steer it. | A leaked or manipulated shortlist has market value: if someone learns which players a club is studying, they can move the price. |
| 10 | Regulatory reasoning | Week 10: my provisional answer is **high-risk under Annex III point 4(a)** (selection of candidates for employment) if a club uses it to choose players, because it profiles named people. The Digital Omnibus moves the high-risk date to 2 December 2027. My rough compliance cost is EUR 25,440 to 44,800 if high-risk, about EUR 2,960 to 4,720 if not. GDPR basis would be legitimate interest. | Run the decision tree and name the step that decided it. | Whether a footballer counts as a "candidate" is a question football has and most sectors do not. Nobody has told me the answer, and it changes the cost by more than EUR 20,000. |

## Three universal principles (true in my sector and in healthcare)

1. **Cost is tokens x volume x price, and the model is rarely the biggest cost.** In football the human check and data licences dominate. In the healthcare use case I looked at, a clinician review dwarfed the token bill (my assumption: about 118 times).
2. **Fluent text can be wrong, and a simple checker can pass it.** My checker passed a misread percentile. The Flemish study of discharge summaries found wrong medication status in 7.8% of the medication judgments. The check has to test meaning, not only numbers.
3. **Whatever outside text reaches the model can steer it.** A team name did it in my test. A free-text discharge letter is the same hole in a hospital.

## Three sector-specific risks (what a generalist would miss)

1. **The people being scored are future employees.** Annex III 4(a) may turn a scouting tool into a hiring tool. A generalist sees "sports analytics" and misses that the employment rules may apply, with a EUR 25,000 to 45,000 compliance bill that is two to four times my whole first-year budget.
2. **A shortlist is commercially valuable.** The list of players a club is studying moves transfer prices. A generalist worries about patient or customer privacy and misses that the leak here is the club's negotiating position.
3. **The data are borrowed and small.** The statistics come from third parties with licences that may forbid export or use in tools, market values are another site's estimates, and a 339-row single-season table cannot support claims about "undervalued". A generalist would trust the dashboard.

## What I could not check

- My cost and time figures are assumptions where I say so, not club data.
- I have not spoken to anyone in football recruitment or healthcare.
- The 4(a) classification is my reading, not a lawyer's.
