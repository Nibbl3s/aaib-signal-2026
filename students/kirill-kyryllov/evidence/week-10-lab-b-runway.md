# Week 10 — Lab B: Compliance runway for my beat system

Kirill Kyryllov · Beat: The Fake Analyst: When AI-Generated Business Reports Get It Wrong

**System:** the claim-risk check at Vandermeer & Partners (composite Ghent accounting firm,
~40 consultants): consultants paste claims from AI-drafted client reports into a sheet; a script
sends each claim, names replaced, to `gemini-3.1-flash-lite`; every flagged row needs a
consultant's initials before a partner signs ([Week 8 architecture](week-08-architecture.md)).
My Build is not high-risk, so this plan is for the beat system, as the brief asks.

## 1. Tier and what settled it

**Low-risk with transparency duties**, settled at **step 4** of the decision tree.
- Step 1: no Art. 5 practice (it scores sentences, not people).
- Step 2: no Annex III area. Closest is **point 4(b)**, monitoring and evaluating workers: the
  log records who initialled each claim. Not in scope while the log is not used to judge people.
- Step 3: not a product safety component (Annex I).
- Step 4: generates content (a reason) and may process personal data.
Full walk: [week-10-build-classified.md](week-10-build-classified.md).

## 2. Week 9 findings that change the answer or the priorities

| Week 9 finding | What it changes |
|---|---|
| **Shadow AI** (top threat, score 9): a report drafted in a personal ChatGPT or Gemini account never meets the check | The biggest legal exposure is **not my classifier**. Client data typed into a consumer chatbot means a processor with no Art. 28 contract. Priority 1 is a written AI-use rule and AI literacy (Art. 4), not the classifier's tier. |
| **94% flag rate** (17 of 18 real claims, Week 8) and my "rubber stamp" worst case | If consultants initial without reading, the human step is no longer real. That is what keeps Art. 22 GDPR out, so the sign-off rule needs proof of checking (outcome per row), not only initials. |
| **Initials in the log** (Week 8 design, needed for Week 9 accountability) | This is the one thing that could move the tool to **high-risk (Annex III 4(b))** if used for appraisals. Needs a written rule. |
| Prompt extraction worked 4/4 | No regulatory change: the prompt holds no personal or client data. |

## 3. Obligations, dates and sources

| Obligation | Who | Applies from | Source checked |
|---|---|---|---|
| Art. 5 prohibitions: confirm none applies, record it | Firm (deployer + provider of the script) | 2 Feb 2025; new NCII/CSAM ban 2 Dec 2026 | Course Week 10 page (dates per Digital Omnibus); [Orrick, July 2026](https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes) |
| Art. 4 AI literacy: "take measures to support" staff AI literacy (softened by the Omnibus) | Firm | 2 Feb 2025 (already applies) | [White & Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act): Omnibus = Regulation (EU) 2026/1744, OJ 24 Jul 2026, in force 27 Jul 2026 |
| Art. 50 transparency: label output as AI | Firm (light); Art. 50(2) marking is Google's | 2 Aug 2026; grace for generative systems already on the market ends 2 Dec 2026 | Orrick; White & Case |
| Art. 53 GPAI duties (documentation, copyright policy) | Google, not the firm | 2 Aug 2025 | Course Week 10 page |
| GDPR: Art. 28 processor terms with Google (paid API only), Art. 30 record, Art. 13/14 notice, Art. 32 security, DPIA screening | Firm | Already applies (since 25 May 2018) | GDPR text |
| Annex III high-risk duties: **only if** the log is used to evaluate consultants (4(b)) | Firm | 2 Dec 2027 (moved from 2 Aug 2026) | Orrick; White & Case; [AI Act text, EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |

## 4. Honest start date

The obligations that apply to this tier **are already in force** (GDPR since 2018, Art. 4 since
February 2025). So the real deadline is not a future AI Act date, it is **the first real client
claim**: nothing goes through the tool before the GDPR paperwork and the AI-use rule exist.

- **Assessment and paperwork: January–March 2027** (3 months, the short end of the 3–6 month
  range, because the tier is low and the system is one script and one sheet).
- **Pilot with real claims: not before April 2027** (one quarter next to the manual check, as in
  Pitch 1). Mandatory rule only after the pilot gate.
- **The one future date that matters:** if the firm ever wants to use the log for appraisals,
  the 4(b) work must start by **2 June 2027** (six months before 2 Dec 2027). My plan is to never
  start it, by rule (section 6).
- Honest note: the firm is **already late** on Art. 4 if consultants have been drafting with AI
  since 2025 without any training or rule.

## 5. Rough compliance cost (my estimates, line by line)

Internal hours at **€39/hour** (course Loaded Cost Reference, finance analyst). The external
lawyer rate is **my assumption, not sourced**.

| Line | What | Hours | Cost |
|---|---|---|---|
| Assessment | Classification memo (this file), DPIA screening, Art. 22 check | 16 h | €624 |
| Documentation | Art. 30 record, privacy notice line, AI-use policy incl. shadow-AI rule, one-page system card | 12 h | €468 |
| Oversight design | Sign-off rule with outcome per flagged row, 1-in-10 spot check, "log is not an appraisal tool" rule | 8 h | €312 |
| Data audit | Which client data can appear in claims; test the placeholder rule on 50 real claims | 8 h | €312 |
| Legal review | External review of the policy and the Google processor terms | 4 h × €150 (assumed) | €600 |
| AI literacy (Art. 4) | 1 hour session for 40 consultants | 40 h | €1,560 |
| **Total one-off** | | | **≈ €3,876** |

Ongoing: the €39/month maintenance already in my [Week 8 cost model](week-08-cost-at-scale.md),
plus a yearly refresh of the training (≈ €1,560 if repeated in full).

For scale: the course's fashion-retail example puts a high-risk conformity assessment alone at
**€50,000–150,000**. My whole runway is about **3–8%** of that. The tier decides the cost far more
than the tokens do (Week 8: €0.04 a month at 300 claims).

**Least certain lines:** the lawyer rate (assumed) and the 16 assessment hours (a guess for a
first time).

## 6. One named uncertainty, and how I plan around it

**Where Annex III 4(b) starts.** The Act covers AI used "to monitor and evaluate the performance
and behaviour" of workers. My tool evaluates claims, but its log shows who let which claim
through. I do not know whether a regulator would see a dashboard of "claims initialled per
consultant" as evaluating performance, and the Annex III dates have already moved once
(2 Aug 2026 → 2 Dec 2027), so guidance may change again.

**Plan around it:**
1. Written rule: the log is used only for quality control of reports, never in appraisals.
2. Only the Managing Partner can see per-person data; any report from the log is per report
   type, not per person.
3. Review on **1 June 2027**, six months before the Annex III date: if the rule was broken, or
   the firm wants per-person use, start a high-risk assessment that day.
4. Check the official timeline before relying on any date in this plan.
