# Lab B — Compliance runway for the shipment-update drafter

Kiril Boyakov · Legal-source check: 13 December 2026

## The system stays the same

This continues the **proposed H.Essers internal drafting workflow** from [Signal 8](../posts/week-08.md) and [Signal 9](../posts/week-09.md). A company-owned service matches customer and shipment permissions, retrieves approved tracking facts, sends minimal fields to a proposed cloud model, and places a draft beside source facts for staff review. Staff choose and verify the recipient and send; the model cannot send, change the TMS, assign drivers or price/approve freight.

**Reality check:** H.Essers is a real company, and its own [22 October 2025 announcement](https://jobs.essers.com/en/news/automatisering-van-de-extractie-van-chemische-veiligheidsgegevens-dankzij-ai/?region=69) documents AI extraction from safety data sheets. [Vectrix's website](https://vectrix.ai/) lists H.Essers among companies it works with and advertises shipment-status agents. Neither source proves that H.Essers has deployed or approved this exact draft-only design, uses the proposed model, or has the assumed volume. The design is my recommendation. **The guide's requirement for a confirmed company use/planned use is therefore only partly evidenced for this exact workflow.** Confirm the workflow with the company or obtain the teacher's agreement to the proposal scope; do not silently substitute the SDS project, which would require a different security and governance assessment.

## Decision tree, including what is ruled out

| Step | Finding | Legal reference / boundary |
|---|---|---|
| 1 Prohibited practice? | No described social scoring, biometric inference, workplace emotion recognition, harmful manipulation or prohibited media generation. The purpose is to explain an authorized shipment status. | Article 5. Reassess if a prohibited feature is introduced; a human approval box cannot cure a ban. |
| 2 Annex III high-risk use? | No listed use applies to this stated function. It neither evaluates workers nor makes credit/admission/insurance decisions. A logistics company is not automatically a critical-infrastructure safety system. | Article 6(2), Annex III, particularly 2 and 4: road-traffic safety and individual worker management are different functions from customer-status drafting. |
| 3 Annex I product route? | Not a regulated product or a safety component satisfying both Article 6(1) conditions. No vehicle-control, machinery-safety or medical-device role is designed. | Article 6(1) and Annex I. Human review is not the reason this route is excluded; intended function is. |
| 4 Transparency / personal data? | Internal staff should know they use AI. Check the generative provider's Article 50(2) marking duties and editing exception; adding a future direct customer chatbot would engage Article 50(1). Shipment/account information can be linkable to individuals even without names. | Articles 4 and 50; GDPR considered separately. A routine human-reviewed customer email is not automatically a public-interest publication or deepfake under Article 50(4). |
| Conclusion | **Low-risk in course terminology; not prohibited or high-risk on this defined intended use.** No high-risk conformity assessment/registration is inferred for it. | This is a reasoned intended-use assessment, not a certificate of legality or an exemption from all regulation. |

## GDPR overlap for this actual design proposal

Controller: the company for its support operation. Map the drafting supplier's role and any independent purposes; sign Article 28 processor terms where appropriate and review subprocessors and international transfers. An EU endpoint does not by itself establish every recipient, access location or retention practice.

Candidate lawful basis for **B2B contact handling**: Article 6(1)(f), subject to a documented purpose/necessity/balancing test and a workable non-AI alternative. For an individual who is personally party to a shipment contract, Article 6(1)(b) may apply to necessary support processing, but the B2B company's employee is not automatically that contractual party. No training on private threads is included in this design; any later reuse needs a separate purpose/basis assessment. Screen out unnecessary special-category data.

Article 22 is not normally engaged by an internal draft that does not make a significant individual decision and is genuinely reviewed. Keep staff authority/time to change or discard drafts; reassess if automation begins determining eligibility, worker allocation, compensation or consequential individual treatment. Review the need for a DPIA against Article 35 and applicable supervisory-authority lists rather than claiming either “all AI requires one” or “low-risk means none.” Provide notices, rights handling, retention/deletion rules, access control and breach response. Do not retain complete threads merely because storage is cheap.

## Which Week 9 findings change the priorities?

- **S2 wrong-account retrieval:** enforce customer-to-shipment authorization before lookup. This is now both an information-security and personal-data-access priority.
- **S4 excessive provider payload / retention:** verify outbound fields and processor handling before live data leaves the service. Deleting a name alone does not establish anonymity.
- **S5 unsupported commitments:** require source comparison and a template fallback. It remains a reliability/operational liability issue without automatically becoming an Annex III high-risk use.
- **S7 personal chatbots:** provide an approved route and reporting process so staff do not copy private threads outside the designed boundary.

The recorded classifier attack succeeded on a different offline tool. It supports the need to test instruction boundaries; it is not a measured incident probability for the draft service.

## Dates: what applies now, and what is later?

Dates checked against [the Commission timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act) and [consolidated Articles 111–113](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng), incorporating Regulation (EU) 2026/1744.

| Date | Requirement / transition | Relevance to this proposal |
|---|---|---|
| 25 May 2018 onward | GDPR applies. | Personal-data processing must have its basis, safeguards and rights process **before** the pilot; no AI Act deadline postpones it. |
| 2 February 2025 onward | AI literacy measures and the original Article 5 prohibitions apply; Article 4 was subsequently amended. | Support staff literacy and keep prohibited purposes outside scope. |
| 2 August 2025 onward | GPAI rules and governance phase began. | Identify the model supplier and relevant model transition provisions; do not assume my company becomes a GPAI developer because it writes a prompt. |
| 2 August 2026 onward | General application, including applicable Article 50 transparency provisions. | Assess staff-facing interaction and the text-generating provider/system roles now. |
| 2 December 2026 | New intimate-media/CSAM prohibitions apply; Article 111(4)'s transition to Article 50(2) compliance ends for certain generative systems already on the market before 2 August 2026. | Already passed on this review date. It is not a general extension of every transparency duty or a grace period for a new pilot. |
| 2 December 2027 | Chapter III Sections 1–3 apply for Annex III high-risk systems under the amended Article 113. | Conditional future date, not permission to delay this low-risk service's present obligations. Reassess any future driver-scoring or worker-allocation feature. |
| 2 August 2028 | Corresponding Annex I product/safety route applies. | Conditional if the purpose changes to a covered product/safety component; not triggered by shipment drafting alone. |

No assertion is made that there have been no fines: that early-course statement was date-sensitive and is not needed to justify the decision.

## Honest start date and release gates

**Start the planned work on 14 December 2026.** This is a proposed work schedule, not completed organizational approval. Earliest proposed live-data pilot: **15 March 2027**, subject to every gate below. A synthetic-data prototype can be used sooner without pretending live-data approval is complete.

| Planned date | Work and release evidence | Responsible role |
|---|---|---|
| 14–18 December 2026 | Confirm intended use, actual company workflow, provider/deployer roles and permitted records. Freeze exclusions: no driver ranking, autonomous send or policy decisions. | Sponsor + operations lead |
| 4–22 January 2027 | Data map, lawful-basis assessment, DPIA screening, processor/transfer/retention review and rights procedure. | Privacy lead/DPO where appropriate + legal |
| 25 January–12 February 2027 | Implement/test account isolation, minimal payloads, retention, access and source-fact display; agree applicable transparency treatment. | Engineering + security |
| 15 February–5 March 2027 | Language-specific factual tests, adversarial tests, reviewer training and deletion/outage rehearsal on approved test data. | Operations + engineering + privacy |
| 8–12 March 2027 | Document unresolved issues and approve or reject pilot release. No live-data use while mandatory safeguards remain unverified. | Accountable sponsor, advised by privacy/security |
| 15 March 2027 earliest | Limited pilot only if the release gates pass; otherwise postpone. | Operations sponsor |

The lesson's **3–6 month assessment duration is a planning allowance, not a statutory duration**. This low-risk system does not need the high-risk conformity assessment merely because the lesson discusses one. Counting back three months from 15 March gives 15 December 2026; a six-month review would have needed 15 September 2026, already past. Starting now leaves about three months: postpone the pilot if supplier/legal work needs six. For a genuinely Annex III high-risk variant, count back from 2 December 2027 to 2 June–2 September 2027, then add time for remediation. For an Annex I variant, 2 August 2028 minus six/three months gives 2 February/2 May 2028. These are preparation dates, not safe deadlines to wait until.

## Rough compliance cost — assumptions and arithmetic

These are illustrative effort estimates for the limited proposed pilot, not supplier quotes or actual company spend. They do not price a formal high-risk conformity assessment.

| Work | Formula | Initial cost |
|---|---|---:|
| Intended-use / regulatory assessment and DPIA screening | 12 h × €100 | €1,200 |
| Data-flow, role, notice and procedure documentation | 10 h × €60 | €600 |
| Human-oversight and escalation design/testing | 8 h × €80 | €640 |
| Data/retention/rights audit | 12 h × €80 | €960 |
| Legal review of basis, provider terms, transfers and scope | 6 h × €150 | €900 |
| **Initial work total** | €1,200 + €600 + €640 + €960 + €900 | **€4,300** |
| Recurring governance review | 2 h/quarter × 4 × €100 | **€800/year** |
| **First-year compliance allowance** | €4,300 + €800 | **€5,100** |

If a full DPIA, complex transfer review or high-risk redesign is needed, obtain a revised scope/quote; this estimate is not a cost cap for those cases. Ongoing dispatcher review is already included in the Week 8 operating-cost scenario and is not charged again here.

**Avoid double counting.** Week 8's Northwind model included €4,000 assurance and development/training allowances. Week 9 costed €3,060 additional first-year controls. This new €5,100 estimate overlaps some documentation, data and oversight work; establish a task-level allocation before replacing the estimate. If everything were wholly additional, the conservative arithmetic would be €47,766.61 + €3,060 + €5,100 = **€55,926.61**, exceeding the €50,000 classroom ceiling by **€5,926.61**. That is a sensitivity bound, not a verified H.Essers budget. Do not present €55,926.61 as an additive approved budget or claim savings from unidentified overlap.

## Named uncertainty and contingency

**Article 50(2) applicability and the assistive-editing exception:** does the constrained draft preserve supplied semantics sufficiently, and which entity is responsible for the system-level output marking? Resolve with the supplier and privacy/legal lead using actual outputs, not the label “assistant.” Until resolved, keep content provenance, make AI use clear to staff, verify supplier handling, and do not release an unreviewed customer chatbot. A standard template remains the comparison and fallback, although ordinary GDPR duties still apply to its data.

Other explicit release gaps: company confirmation of this workflow; actual data/volume measurements; signed processing arrangements; completed tests and operational approval. No such external actions are claimed here.
