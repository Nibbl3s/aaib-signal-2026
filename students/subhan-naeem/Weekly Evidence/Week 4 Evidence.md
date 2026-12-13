# INVESTMENT MEMO — AI CANDIDATE: AI Market-Entry Risk Detector
> **Original version (15 October 2026), kept unchanged.** The revised memo after peer review is further down in this file.

**TO:** Managing Partner, Meridian Market Advisory  
**FROM:** Subhan Naeem, Business Analyst  
**DATE:** 15 October 2026  
**SUBJECT:** AI Investment Recommendation — AI Market-Entry Risk Detector

## Executive Summary

I recommend a three-month pilot of the AI Market-Entry Risk Detector, a first-pass classifier for market-risk information. Per consultant, the tool is estimated to cost €1,335 in Year 1 and generate €5,313 in released time-capacity value, resulting in a net benefit of €3,978 and a payback period of approximately 0.7 months. These figures are estimates and must be validated through the pilot.

## The Problem

Consultants currently sort market-entry information into risk categories manually. At an estimated 15 minutes per item and 40 items per month (both assumptions, not measured), this requires 120 hours annually. At a loaded labour cost of €57.75 per hour, this represents €6,930 in annual labour capacity.

The hourly cost is calculated as €66,000 × 1.4 ÷ 1,600 productive hours. Time spent on manual classification is unavailable for deeper analysis and potentially billable client work.

## The Proposal

The AI Market-Entry Risk Detector classifies information into five categories:

- Political Risk
- Economic Risk
- Legal/Regulatory Risk
- Operational Risk
- No Major Risk

Each classification includes a one-sentence explanation.

Consultants must verify every classification against authoritative sources and remain responsible for the final assessment. AI-assisted classification and human review are estimated to take 3.5 minutes per item. The pilot will compare actual completion times, errors and costs against the manual process.

## Benefit Analysis

| Category | Annual Value (€) | Basis |
|---|---:|---|
| Time saved | €5,313 | 40 items/month × 11.5 minutes ÷ 60 × €57.75/hour × 12 months = 92 hours saved |
| Revenue increase | €0 (base case) | Excluded to avoid double-counting; potential upside of €5,520 (est.) is not included |
| Cost reduction | €0 | No cash expenditure is reduced; the tool adds a subscription |
| Risk mitigation | €0 | No reduction claimed; see Risks and Mitigations |
| **GROSS BENEFIT** | **€5,313** | Potential time-capacity value, not guaranteed cash savings |
| AI cost, Year 1 | €1,335 (est.) | Subscription €276 + setup €231 + maintenance €58 + failure correction €770 |
| **NET BENEFIT, YEAR 1** | **€3,978 (est.)** | €5,313 − €1,335 |
| Net benefit, Year 2+ | €4,209/year (est.) | €5,313 − €1,104 annual costs |
| Payback period | 0.7 months (est.) | €231 setup cost ÷ (€4,209 Year 2+ net benefit ÷ 12) |

Failure correction assumes a conservative planning failure rate of 16.7%, based on the rule of three applied to 18 correct results out of 18 designed test cases (3 ÷ 18). Across 480 annual items, this implies approximately 80 failures × €9.63 per failure = €770 annually. This is a planning assumption, not a measured failure rate.

## Risks and Mitigations

### 1. Missed or Misclassified Risks

The tool must select one category, meaning secondary risks in an item containing multiple risks could be omitted. This was identified as a capability limitation during Week 2. An uncaught error could contribute to a poor client recommendation, with an illustrative potential consequence of €250,000. The Year 1 net benefit would be wiped out if the annual probability of such an event exceeded approximately 1.6% per consultant (€3,978 ÷ €250,000).

**Mitigation:** Require consultant verification, revise the prompt to identify all relevant risk categories, and log every failure by type.

### 2. Unproven Estimates

The 18/18 correct result comes from a small, designed test set. The estimated 15-minute manual time, 3.5-minute AI-assisted time and 40 monthly items have not been measured. Applying the evidence-evaluation discipline from Week 3, these assumptions should be treated as unverified claims until tested in practice.

The financial case breaks even at approximately 2.4 minutes saved per item, meaning AI-assisted assessment could take up to approximately 12.6 minutes per item before the Year 2+ case becomes negative, assuming other inputs remain unchanged.

**Mitigation:** Measure actual completion times, workload, errors and correction effort during the pilot.

### 3. Client Confidentiality

The prototype uses a consumer ChatGPT account. Client information must not be entered until an appropriate business-tier agreement and GDPR safeguards are in place. Any additional licensing and governance costs must be included in the final business case.

**Mitigation:** Use approved tools and data-handling procedures, and confirm confidentiality and GDPR requirements before processing client information.

## Recommendation

**Pilot, do not deploy broadly.**

Proceed to wider use only if the three-month pilot demonstrates all of the following:

- At least 90% correct classifications across a minimum of 50 real items.
- No missed risk remains undetected after mandatory consultant verification.
- Measured AI-assisted assessment and review time averages five minutes or less per item.
- An approved business-tier plan and appropriate confidentiality and GDPR safeguards are in place.

The pilot should document actual costs, processing times, error types and correction effort before a final investment decision.

## Sensitivity Analysis

If benefits are 50% lower than estimated, gross benefit falls to €2,656.50. Year 1 net benefit becomes €1,321.50, while Year 2+ net benefit becomes €1,552.50 per year. Payback extends to approximately 1.8 months.

The financial case therefore remains positive under this lower-benefit scenario, but it is particularly vulnerable to a single costly, uncaught error. Human oversight and confidentiality safeguards are essential.

---

# Peer review of my investment memo

**Reviewer:** Max (classmate/Peer)
**Comments received:** 2 Dec 

## Max's comments (verbatim)

Hi Subhan, thanks for sharing. I read your memo as a skeptical Managing Partner and re-did the arithmetic: every figure checks out (57.75/h, 6,930, 92 h, 5,313, 1,335, 3,978, 4,209, the 0.7 months, the 2.4-minute break-even and the 50% case). So my comments are about what the numbers rest on, not calculation errors.

1) Numbers or words? The time saving is a number, and the other three categories are honestly €0. But €5,313 is freed time, not cash, and the headline (net benefit €3,978, payback 0.7 months) treats it as money. Cash out is €1,335; cash in is €0 unless the freed 92 hours get billed or avoid a hire. I also can't see how you got the €5,520 revenue upside.

2) AI cost: yes, you subtract it correctly, and including failure correction is a good touch. I can't see how you got €276, €231, €58 or €9.63 per failure (I get 10 minutes at €57.75/h). Also missing: the cost of the pilot itself (3 months, double checking by consultants) and the business-tier licence you mention in risk 3. Payback uses only the €231 setup, so it ignores the pilot months.

3) Risks: 2 and 3 are real and specific. In risk 1, where does the €250,000 come from? Two risks are missing: consultants stop checking carefully because 18/18 looked right (the review becomes a glance), and a wrong "No Major Risk" label, which is the most dangerous output. Also the rule of three assumes a random sample, but your 18 cases were designed, probably easier than real items.

4) Would I approve the pilot? Yes, with changes. "No missed risk remains undetected" cannot be measured, since you will not see what you did not detect: use a second reviewer on a sample instead. Who decides what is "correct" in the 90% rule? With 45 of 50 correct, the true rate could be roughly 79 to 96%. Add a pilot budget and the number of consultants.

5) Honest or sales pitch? Mostly honest: estimates are labelled, you say "pilot, do not deploy broadly", and risk mitigation is €0. It reads like a pitch in the summary: precise numbers (0.7 months) on three unmeasured inputs (15 min, 3.5 min, 40 items). Your break-even line (2.4 minutes saved) is the strongest part: move it up.

6) Terms I did not understand: "released time-capacity value" (say "hours freed"), "rule of three" (explain in one sentence), "loaded labour cost" (salary plus 40% overhead?), and where the 1,600 hours and €66,000 come from. "Week 2" and "Week 3" mean nothing to a Managing Partner.

I used Claude to help check the arithmetic and draft these comments; the judgements are mine. Max


## What I changed in response (6 December 2026)

| Max's comment | What I changed in the revised memo |
|---|---|
| 1. Freed time shown as money; €5,520 unexplained | The headline now shows hours freed and says cash in is €0 unless hours are billed or avoid a hire. The €5,520 is shown with its formula (92 h × 50% × €120) and marked as not counted. |
| 2. Cost figures without source; no pilot cost or business licence; payback ignores pilot | Every cost has its calculation. The licence is now a ChatGPT Business seat. A separate pilot budget of about €785 is added. The 0.7-month payback is removed. |
| 3. €250,000 source; two missing risks; rule of three on designed cases | €250,000 is labelled as an illustrative figure I chose. Added risk 4 (checks become a glance) and risk 5 (wrong "No Major Risk"). The 16.7% from designed cases is replaced by rates measured on 15 real snippets. |
| 4. Unmeasurable pass rule; who decides "correct"; pilot size | "No missed risk undetected" is replaced by a second reviewer on a 20% sample. A named senior consultant decides disagreements. The 81-95% range for 65 of 72 is stated. Pilot: 3 consultants, 3 months, 360 items. |
| 5. Summary reads like a pitch | Precise payback removed from the summary. The break-even (1.4 to 5.1 minutes) is now in the second paragraph. |
| 6. Unclear terms | "Hours freed" used. Rule of three and loaded labour cost explained in one sentence each, with the source of €66,000 and 1,600 hours (my assumptions). "Week 2" and "Week 3" removed. |

*AI use: Max's comments are copied as he sent them. Claude (Anthropic) drafted this table from the revised memo; I chose to act on all six comments.*

---

# REVISED INVESTMENT MEMO: AI Market-Entry Risk Detector

**TO:** Managing Partner, Meridian Market Advisory
**FROM:** Subhan Naeem, Business Analyst
**DATE:** 6 December 2026 (revision of the memo of 15 October 2026, after peer review)
**SUBJECT:** Recommendation: pilot the AI Market-Entry Risk Detector

## Executive summary

I recommend a three-month pilot of the AI Market-Entry Risk Detector, with 3 consultants, a second reviewer checking a sample, and a budget of about €785. The tool sorts market-entry information into risk categories. I now recommend the version that names a main and a secondary risk (Prompt v2), because the first version could show only one risk.

The case depends on one number: the minutes saved per item. I estimate 11.5 (15 minutes by hand against 3.5 with the tool and review). Neither figure has been measured. The tool's ongoing cost is still covered if it saves only 1.4 to 5.1 minutes per item, depending on how often it makes mistakes (range below). The pilot exists to measure these numbers.

## The problem

Consultants sort market-entry information into risk categories by hand. I assume 15 minutes per item and 40 items per month (assumptions, not measured), which is 120 hours a year, or €6,930 at a loaded labour cost of €57.75 per hour.

*Loaded labour cost* means salary plus overhead per productive hour: €66,000 assumed salary × 1.4 (assumed 40% overhead) ÷ 1,600 productive hours (assumed: about 200 working days × 8 hours) = €57.75.

## The proposal

The tool reads a piece of information and returns a main risk (Political, Economic, Legal/Regulatory, Operational or No Major Risk), a secondary risk, a reason for each, and why one ranks first. The consultant checks every answer against authoritative sources and stays responsible for the final assessment. The pilot compares actual times, errors and costs with the manual process.

## What the tests showed

I tested on 15 real snippets from published sources (country-risk reports, a news article, a government page), each run twice (30 answers). I wrote the expected answers before running anything.

| Test | Main risk wrong | Any failure (wrong main risk, second risk missed or added) |
|---|---:|---:|
| Prompt v1, ChatGPT | 6.7% (2 of 30) | 36.7% (11 of 30) |
| Prompt v1, Gemini 3.1 Flash-Lite | 20.0% (6 of 30) | 43.3% (13 of 30) |
| Prompt v2, ChatGPT | 13.3% (4 of 30) | 26.7% (8 of 30) |

Prompt v2 named a second risk in all 8 snippets where I expected one, and missed second risks fell from 9 of 30 answers to 2. It also swapped the order of the two risks on 2 snippets and added an unneeded second risk on 1. So the consultant sees both risks but must still decide which is main. A model running on my own laptop did worse (main risk correct in 19 of 30, against 24 of 30 for Gemini on the same prompt).

These tests are small: 15 snippets I chose, marked against my own expected answers. My first version of this memo used a 16.7% failure rate calculated from 18 test cases I had designed myself (the *rule of three*: if 18 of 18 tests pass, the true failure rate could still be as high as 3 ÷ 18). Designed cases are probably easier than real items, so I replaced that figure with the range above, **6.7% to 43.3%**.

## Costs and benefit, per consultant, per year

Base case: 40 items a month, 480 a year.

| Item | Value | Basis |
|---|---|---|
| Hours freed | 92 hours | 480 items × 11.5 minutes saved ÷ 60 |
| Value of those hours | €5,313 | 92 × €57.75. This becomes cash only if the hours are billed to clients or avoid a hire. Cash in: €0 |
| Licence (cash out) | €276 | ChatGPT Business standard seat, $25 × 12 months × 0.92 |
| Setup (hours) | €231 | 4 hours × €57.75, one time |
| Maintenance (hours) | €58 | about 25% of setup |
| Failure correction (hours) | €308 to €2,002 | 32 to 208 failures (6.7% to 43.3% of 480) × €9.63, which is 10 minutes at €57.75 per hour |
| **Year 1 cost** | **€873 to €2,567** | |
| **Year 1 net value of hours** | **€2,746 to €4,440** | €5,313 minus Year 1 cost |
| **Year 2+ net value of hours** | **€2,977 to €4,671** | €5,313 minus €642 to €2,336 ongoing costs |

In hours: after setup, maintenance and corrections, about **52 to 82 hours** a year are still freed.

**Not counted:** a possible revenue upside of €5,520 if half of the freed hours were billed to clients (92 hours × 50% × €120 assumed billing rate). I leave it out because I have no evidence the hours would be billed, and counting it next to the €5,313 would count the same hours twice. Risk mitigation is also €0, because I claim no reduction.

**Break-even.** Ongoing costs are covered when the tool saves at least 1.4 minutes per item (low failure rate) or 5.1 minutes per item (high failure rate). That means AI-assisted review could take up to about 10 to 13.6 minutes per item before the case turns negative.

**If benefits are 50% lower** (gross €2,656.50): Year 1 net is €1,784 at the low failure rate and about €90 at the high failure rate. With high failures and low savings together, the case only just breaks even. It is therefore not safe without measuring.

## Pilot

- **Who:** 3 consultants, 3 months, 40 items a month each (360 items).
- **Second reviewer:** checks 20% of items (72 items) independently, without seeing the tool's answer.
- **Cost, about €785:** 3 Business seats × $25 × 3 months × 0.92 = €207; setup 4 hours × €57.75 = €231; second reviewer 72 items × 5 minutes = 6 hours × €57.75 = €346.50. The 20% sample and 5 minutes per check are my assumptions.
- **What I will measure:** time per item with and without the tool, failure types, correction time, and the second reviewer's agreement.

## Risks and mitigations

1. **Missed or misclassified risks.** An uncaught error could contribute to a poor client recommendation. With an illustrative cost of €250,000 (a figure I chose to show scale, not from a real case), the Year 1 net value would be wiped out if the yearly chance of such an event exceeded about 1.1% to 1.8% per consultant. *Mitigation:* mandatory consultant check, second reviewer sample, and a log of every failure by type.
2. **Unproven estimates.** 15 minutes by hand, 3.5 with the tool and 40 items a month are not measured, and the failure rates come from 15 snippets. *Mitigation:* measure all of them in the pilot.
3. **Client confidentiality.** My tests used public text on a free ChatGPT account. The pilot uses ChatGPT Business, where OpenAI states it does not train on workspace data. I have not yet checked the data-processing agreement or where data is stored. *Mitigation:* confirm GDPR safeguards before any client information is entered.
4. **Reviewers stop checking carefully.** If early results look good, the check may shrink to a glance. *Mitigation:* the second reviewer's sample, and tracking time per item.
5. **A wrong "No Major Risk" label.** This is the most dangerous output, because nothing prompts a second look. In my tests the local model labelled the Dutch climate law "No Major Risk" and was wrong on that snippet in both runs. *Mitigation:* the second reviewer checks every "No Major Risk" label, not only the sample.

## Recommendation

**Pilot, do not deploy broadly.** Proceed to wider use only if the pilot shows all of the following:

- **At least 90% correct on the second reviewer's sample (72 items).** "Correct" means the main risk matches the one chosen independently by the second reviewer. A named senior consultant decides disagreements. If 65 of 72 are correct (90%), the true rate is probably about 81% to 95%.
- **No wrong "No Major Risk" label** found in the second reviewer's checks.
- **AI-assisted assessment and review averages five minutes or less per item.**
- **Business-tier plan, confidentiality and GDPR safeguards confirmed** before any client information is processed.

The pilot must document actual costs, times, error types and correction effort before the final investment decision.

## Revision note

**What the peer review changed:** the headline now shows hours freed instead of cash, every cost figure has its calculation, and the pilot has a budget, a size and defined pass rules (a second reviewer replaces "no missed risk undetected").
**Also from the peer review:** two new risks, plain-language terms, the source of the €5,520 upside, and the break-even moved up into the summary. Max's comments and the full list of changes are in the section above.

**Also updated (not from the peer review):** the 16.7% failure assumption is replaced by the range measured on 15 real snippets (Set B), and the memo now recommends Prompt v2.

*AI use: Claude (Anthropic) recalculated the revised figures from my test results and drafted the revised text in response to Max's comments. Claude proposed the 20% review sample and 5 minutes per check, and found the ChatGPT Business price on OpenAI's help centre. I chose the pilot size (3 consultants), the recommendation of Prompt v2 with human checking, and which of Max's comments to act on (all six).*

---

# Capstone Checkpoint 1 — Scenario Lock

1. **The company:** Meridian Market Advisory, a composite 25-person consulting firm in Ghent that advises Belgian mid-market manufacturers (50–500 employees) on entering new export markets in Europe, MENA and Asia. Each consultant screens roughly 40 market-risk information items per month (est.).

2. **The decision:** Should Meridian run a 3-month pilot of an AI Market-Entry Risk Detector that classifies market information into five categories (political, economic, legal/regulatory, operational, no major risk)?

3. **The reader:** This memo is addressed to the Managing Partner, who approves tool spending and is accountable for the quality of advice given to clients.

4. **Why it matters:** If they get this wrong, a missed or misclassified risk could lead a client into a failed market entry costing around €250,000 (est.), and Meridian would risk losing the client, its fee and its reputation. Wrongly rejecting a tool that works would forfeit roughly €5,000 per consultant per year (est.) in released time.

5. **What I still need to find out:** How accurately the tool classifies real, ambiguous market information (not just my 18 designed test cases), how long manual versus AI-assisted classification actually takes, how many items a consultant really handles per month, and whether the time saved is used on billable work.

---

# Week 4 — Benefit Quantification Table

**AI Tool:** AI Market-Entry Risk Detector  
**Target User:** International Business Consultant  
**Purpose:** Estimate whether AI-assisted first-pass risk classification saves time and whether the benefits outweigh costs and failures.

**Framing:** All figures are annual per consultant unless stated otherwise. Figures marked (est.) are planning assumptions, not measured business results. Failures are treated as costs, not as reductions in gross benefit.

> **Update 6 December 2026:** this table is my original Week 4 work and is kept unchanged. The revised memo above replaces the 16.7% failure assumption with rates measured on 15 real snippets (6.7% to 43.3%) and the "ChatGPT Plus" label with a ChatGPT Business seat (same €23 a month).

## 1. Benefit Quantification

### A. Annual Benefits

| Benefit | Formula / Basis | Annual Value |
|---|---|---:|
| Time saved | 40 items/month × 11.5 minutes ÷ 60 × €57.75/hour × 12 | €5,313 |
| Revenue increase | Base case €0 to avoid double-counting. Potential upside: 92 hours × 50% billable redeployment × €120/hour (est.) | €0 |
| Cost reduction | No cash expenditure reduced; subscription adds cost | €0 |
| Risk mitigation | No reduction claimed; over-reliance could introduce risk | €0 |
| **Gross benefit** | Potential value of released time capacity | **€5,313** |

The €5,313 is not guaranteed cash savings. Value is realised only if the released time is used productively.

### B. Annual Costs

| Cost | Formula / Basis | Year 1 | Year 2+ |
|---|---|---:|---:|
| Subscription | €23 × 12 months (assumed price) | €276 | €276 |
| Setup | 4 hours × €57.75/hour; one-time | €231 | €0 |
| Maintenance | 25% of setup cost (within 20–30% rule of thumb) | €58 | €58 |
| Failure correction | 480 × 16.7% ≈ 80 failures × €9.63 | €770 | €770 |
| Human review | Included in 3.5-minute AI-assisted time | €0 | €0 |
| **Total cost** | Sum of costs | **€1,335** | **€1,104** |

### C. Financial Results

| Measure | Calculation | Result |
|---|---|---:|
| Net benefit, Year 1 | €5,313 − €1,335 | €3,978 (est.) |
| Net benefit, Year 2+ | €5,313 − €1,104 | €4,209/year (est.) |
| Payback period | €231 ÷ (€4,209 ÷ 12) | 0.7 months (est.) |

## 2. Assumptions and Evidence

| Input | Value | Basis |
|---|---|---|
| Monthly / annual workload | 40 / 480 items | Planning assumption; not measured |
| Manual assessment time | 15 minutes/item | Estimate; not measured |
| AI-assisted assessment + human review | 3.5 minutes/item | Estimate; not measured |
| Time saved | 11.5 minutes/item; 92 hours/year | 40 × 11.5 ÷ 60 × 12 |
| Gross annual salary | €66,000 | Illustrative; not verified |
| Loaded hourly labour cost | €57.75 | €66,000 × 1.4 ÷ 1,600 productive hours |
| Test-set accuracy | 18/18 correct (100%) | 18 designed cases across two runs; not proof of real-world accuracy |
| Planning failure rate | 16.7% (≈83.3% success) | Rule of three: 3 ÷ 18 ≈ 16.7%; conservative planning ceiling, not measured failure rate |
| Correction time / cost | 10 minutes / €9.63 per failure | 10 ÷ 60 × €57.75; excludes wider consequences |
| Subscription | €23/month | Assumed ChatGPT Plus price; not a supplier quote |
| Setup time | 4 hours | Planning assumption for prompt setup and testing |

## 3. Activity 3 Calculation Row

| Question | Calculation / Answer |
|---|---|
| What does the job cost a human today? | 15 ÷ 60 × €57.75 = €14.44/item |
| How often does it happen? | 40 items/month; 480/year |
| What is the measured success rate? | 18 ÷ 18 = 100% on the test set only; real-world accuracy remains unknown |
| What is the gross benefit at 100%? | 40 × 11.5 ÷ 60 × €57.75 × 12 = €5,313/year |
| What is the benefit after failures? | €5,313 − €770 correction costs = €4,543 before subscription, setup and maintenance |
| What does one failure cost, and who pays? | 10 ÷ 60 × €57.75 = €9.63, paid through consultant time; uncaught errors may cost much more |
| What is the net benefit? | Year 1: €5,313 − (€276 + €231 + €58 + €770) = €3,978. Year 2+: €5,313 − (€276 + €58 + €770) = €4,209/year |
| What is the payback period? | €231 ÷ (€4,209 ÷ 12) = 0.7 months |

## 4. Interpretation and Limitations

The tool could release an estimated 7.67 hours/month (92 hours/year), worth €5,313 in annual time capacity per consultant. Estimated net benefit is €3,978 in Year 1 and €4,209/year thereafter.

However, the time estimates and workload are unmeasured, and 18/18 correct classifications on designed test cases do not establish real-world accuracy. The prototype uses a free ChatGPT interface; business licensing, confidentiality and governance costs for client data are not included.

A limited pilot should measure actual manual and AI-assisted times, workload, error types, correction effort and all deployment costs before a final investment decision.

## 5. Sensitivity and Break-Even Tests

| Test | Calculation | Result |
|---|---|---|
| 50% lower benefit | Gross benefit: €5,313 × 50% = €2,656.50 | Year 1 net: €1,321.50; Year 2+ net: €1,552.50/year |
| Payback under lower benefit | €231 ÷ (€1,552.50 ÷ 12) | 1.8 months |
| Value of each minute saved | 480 × €57.75 ÷ 60 | €462/year |
| Break-even time saved | €1,104 ÷ €462 | 2.4 minutes/item |
| Maximum AI-assisted time at break-even | 15 − 2.4 minutes | Approximately 12.6 minutes/item, compared with the 3.5-minute estimate |
| Tail-risk test | Year 1 net benefit: €3,978; hypothetical missed-risk consequence: €250,000; €3,978 ÷ €250,000 | A probability above 1.6% per consultant/year would wipe out the Year 1 benefit if that consequence occurred |

### Conclusion

Under the stated assumptions, the tool appears financially promising, even with 50% lower benefits. However, actual time savings, workload and real-world error rates remain unverified. A pilot with human oversight and failure tracking is recommended before relying on the tool for client-facing market-entry decisions.


---

*AI use (original memo, scenario lock and benefit table, October 2026): I used ChatGPT and Claude to help structure these sections, check the addition and multiplication and improve the wording. The assumptions, the figures and the pilot recommendations are completely mine.
