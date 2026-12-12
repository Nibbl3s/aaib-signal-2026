# Week 10 Lab B: Compliance runway plan for the beat system

**Student:** Gaetan Werbrouck
**Beat:** How Football Clubs Use Data to Find Undervalued Players
**System:** the KV Mechelen scouting-support architecture from my Signal posts 8 and 9. It is **my outside proposal**; KV Mechelen has not seen it and is not affiliated with it. ScoutLab turns player statistics into position-relative percentiles, finds similar players, and (optionally) a language model drafts a scouting note. A scout reviews every output. Assumed use: 3 scouts, about 200 player profiles a month, first-year budget EUR 10,000.
**Written:** 12 December 2026. I am not a lawyer.

## 1. Tier, with the decision tree

| Step | Question | Answer |
|---|---|---|
| 1 | Prohibited (Article 5)? | **No.** Not social scoring, emotion inference, biometric categorisation, remote biometric identification, manipulation, or intimate-image or child-abuse generation. Football statistics are not any of these. |
| 2 | Annex III area? | **Probably yes: Annex III point 4(a)**, AI intended for the recruitment or selection of natural persons, including evaluating candidates. A player is signed under an employment contract, so a tool whose purpose is to shortlist players to sign looks like candidate selection. Article 6(3) would let a narrow or preparatory tool escape, **but** a system that profiles natural persons is always high-risk, and a percentile profile of one named player is profiling. |
| 3 | Annex I safety component? | **No.** |
| 4 | Talks to people or generates content? | **Yes** (the AI note generates text), so Article 50 transparency duties apply in any case. |

**Provisional tier: high-risk, Annex III point 4(a).** This is my reading of the Annex wording. I have no source or lawyer that says whether professional athletes count as "candidates", and the intended-purpose test matters: the same tool sold only to analyse past performance, not to select people to sign, might not be in 4(a). That is my named uncertainty (section 6).

## 2. Which Week 9 findings change the regulatory answer or my priorities

| Week 9 finding (from my attack testing on ScoutLab's AI note, `llama3.2:3b`) | What it changes |
|---|---|
| A hidden instruction in the Team field was obeyed 3 of 3 times, and the automatic checker passed all three. Override 3/3, extraction 3/3, out-of-scope 2/3. | **Priority.** High-risk systems must be accurate, robust and secure (Article 15). A tool that obeys text planted in a data field fails that, and my checker would not have caught it. The fix (cleaning inputs, a stricter checker) moves **ahead of** the paperwork: documenting a system that is known to be broken is wasted money. |
| The note misread a 92nd percentile as "92nd among defenders", and the checker passed a wrong meaning. | **Human oversight (Article 14) and the GDPR Article 22 risk.** A scout who trusts a tidy but wrong note is exactly the over-reliance the oversight rules are about. Oversight has to be designed so the scout sees the numbers, not only the note. If scouts rubber-stamp the output, SCHUFA-style reasoning could turn the score into a "decision". |
| A row with no football statistics crashes the app. | **Robustness and logging (Articles 12 and 15).** It needs a clean failure and a log line. |
| The app's caption wrongly says the model sees only numbers, but it also gets name and team. | **GDPR data minimisation, and transparency.** The first fix (stop sending name and team to the model) is the cheapest compliance win. It is not built or retested yet. |

## 3. Obligations, with enforcement dates and the source I checked

All checked on 12 December 2026.

| Obligation | Applies from | Source checked |
|---|---|---|
| Article 5 prohibitions, AI literacy (Article 4) | 2 February 2025. The Digital Omnibus softened Article 4 (from 27 July 2026) so that it does not require guaranteeing any level of literacy of individuals. | [aiactinsight.eu Digital Omnibus page](https://aiactinsight.eu/en/eu-ai-act/digital-omnibus/) |
| Article 50 transparency (label the AI note) | **2 August 2026**, not postponed. Only providers of synthetic-content systems already on the market before that date got until 2 December 2026 to add marking. The lesson page words this as a "grace period"; the source I found says it is narrower, so I use the narrower version. | aiactinsight.eu (same page) |
| National enforcement powers, fines | 2 August 2026 | [euaiact.com penalties page](https://www.euaiact.com/blog/eu-ai-act-penalties-enforcement) |
| **High-risk (Annex III) obligations**: risk management (Art. 9), data governance (10), technical documentation (11), logging (12), information for deployers (13), human oversight (14), accuracy, robustness and cybersecurity (15), quality management (17), internal-control conformity assessment (Art. 43(2), Annex VI, no notified body), EU database registration (49) | **2 December 2027** (moved from 2 August 2026 by the Digital Omnibus, Regulation (EU) 2026/1744, adopted 8 July 2026, in force 27 July 2026) | EUR-Lex metadata for the Regulation (dates of adoption and entry into force confirmed); the application date from aiactinsight.eu, [SILA](https://silahq.fr/en/insights/ai-act-digital-omnibus) and others. **I could not open the Regulation's full text,** so the 2 December 2027 date rests on those secondary sources. |
| Article 43(2): conformity assessment for Annex III point 4 | Same date | [artificialintelligenceact.eu/article/43](https://artificialintelligenceact.eu/article/43/) |
| Fines | Prohibited practices up to EUR 35M or 7%; most other obligations (including these) up to EUR 15M or 3%; wrong information to authorities EUR 7.5M or 1% (Article 99) | euaiact.com; matches the lesson page |
| **Has anyone been fined?** | As far as I found, no AI Act fine confirmed as of 12 December 2026. First official steps I found were requests for information from the AI Office to general-purpose model providers on 29 August 2026 (law firm reports), and a tracker dated 7 December 2026 said none. A few low-quality sites claim fines, but they contradict each other, so I ignored them. | Matheson (25 Sept 2026), [dev.to tracker, 7 Dec 2026](https://dev.to/mikehenken/eu-ai-act-enforcement-so-far-what-the-first-decisions-show-fk2), [thedailyscout.com, 11 Dec 2026](https://thedailyscout.com/s/LhJ7cJoC-dI) |

## 4. Honest start date

- **Deadline:** 2 December 2027, **if** the system is high-risk.
- **Time needed:** the lesson says 3 to 6 months for an assessment. I use 6 months, because I have never done this, I am one person, and the Week 9 fixes come first.
- **Counting back:** 6 months before 2 December 2027 is **2 June 2027**. That is the **latest** safe start (3 months back would be 2 September 2027, which I treat as too risky).
- **My plan:** about 355 days from today (12 December 2026) to the deadline. Ask a lawyer about point 4(a) in **January 2027**. Start the build fixes in February 2027. Begin the documentation and assessment in **March 2027**, which gives about 9 months and a 3-month buffer.
- If the lawyer says "not high-risk", the plan drops to the minimal path in section 5, and the start date no longer matters.

## 5. Rough cost, line by line

**Assumptions (all mine, not quotes):** developer day EUR 320 (my Week 8 estimate of EUR 3,200 for 10 days); consultant or lawyer day EUR 600; staff time EUR 40 an hour. Ranges are low to high.

| Line | Days or hours | Low (EUR) | High (EUR) |
|---|---|---:|---:|
| Assessment and documentation: quality system, risk management, technical documentation, internal-control conformity assessment (consultant) | 20 to 35 days | 12,000 | 21,000 |
| Data audit: where the statistics come from, licences, bias and quality checks (developer) | 8 to 12 days | 2,560 | 3,840 |
| Oversight design and scout training: what the scout sees, how to override, 3 hours for each of 3 scouts (developer plus staff) | 5 to 8 days plus 9 hours | 1,960 | 2,920 |
| Logging, accuracy and robustness testing, including the Week 9 fix (developer) | 10 to 15 days | 3,200 | 4,800 |
| DPIA and legitimate interest assessment (consultant) | 4 to 6 days | 2,400 | 3,600 |
| Legal review (includes the EUR 1,500 already in my Week 8 budget) | fixed range | 3,000 | 8,000 |
| EU database registration and declaration (developer) | 1 to 2 days | 320 | 640 |
| **Total** | | **25,440** | **44,800** |

Check: the low column adds to 12,000 + 2,560 + 1,960 + 3,200 + 2,400 + 3,000 + 320 = 25,440, and the high column to 21,000 + 3,840 + 2,920 + 4,800 + 3,600 + 8,000 + 640 = 44,800.

- **Against my budget:** the Week 8 plan left EUR 4,600 of the EUR 10,000 first-year budget. The high-risk path costs about **2.5 to 4.5 times the whole first-year budget**, so it cannot be done inside it.
- **Minimal path if a lawyer says "not high-risk":** DPIA and legitimate interest assessment (4 to 6 days, EUR 2,400 to 3,600), the labelling fix for the AI note (1 to 2 days, EUR 320 to 640), and 2 to 4 hours of AI-literacy training for 3 scouts (EUR 240 to 480), about **EUR 2,960 to 4,720**. That fits the EUR 4,600 left only at the low end.
- **After 2027:** monitoring and updates, about 5 developer days a year (EUR 1,600). I did not price a notified body because Annex III point 4 uses the internal-control route.

## 6. One named uncertainty, and how to plan around it

**Uncertainty:** whether Annex III point 4(a) covers a tool that shortlists professional footballers to sign. I found no guidance or case that answers it. The tier, and so a cost difference of more than EUR 20,000 (about 25,000 to 45,000 versus about 3,000 to 5,000), hangs on it.

**How I plan around it:**
1. Buy the answer first: a short written legal opinion on 4(a) in January 2027 (inside the EUR 3,000 to 8,000 legal line) before any other compliance spend. This is the decision gate.
2. Meanwhile, spend only on things I need under **both** answers: the Week 9 fixes, the AI-note label, the DPIA, and keeping logs.
3. Do not apply the Article 6(3) exemption, because profiling blocks it.
4. Re-check the 2 December 2027 date every quarter. The Omnibus already moved it once, and I could not read the Regulation text myself.
5. Describe the product honestly. If the intended purpose is "analyse past match performance", not "decide who to sign", the legal answer may change, but only if that is true in how the club really uses it.

## Honest limits

- Costs are my planning assumptions, not quotes. Day rates are mine.
- I am not a lawyer. The 4(a) reading is mine.
- The ScoutLab Build is a prototype nobody uses to sign players, so today it is not a regulated product. This plan is for the KV Mechelen proposal.
