# Week 10 | Regulatory reasoning

Ruben Naessens · 6 ECTS · 13 December 2026

## Activities 1 and 2 | Reclassification

No original in-class first votes were available for this reconstruction. The first column of judgments illustrates plausible instincts for comparison. It cannot establish my own first score. Steps 1–4 check bans, listed uses, regulated products and transparency or data respectively.

| Case | Illustrative first call | Framework call | Decisive step and reason for keeping or changing the call |
|---|---|---|---|
| 1. Résumé ranking | Prohibited | High | 2 · No Article 5 ban on ranking. Annex III 4(a) covers screening. Auto-rejection raises a separate GDPR problem. |
| 2. Stadium watchlist | Prohibited | High | 2 · Article 5(1)(h) targets law enforcement. A private operator compares each face to many identities, Annex III 1(a). GDPR Art. 9 remains a barrier. |
| 3. Returns chatbot | Low | Low | 4 · Routine information, no listed decision or product. Disclose AI at first interaction unless obvious and minimise chat data. |
| 4. Social score for loan rates | High | Prohibited | 1 · Article 5(1)(c) catches social conduct tracked over time and used to worsen terms in an unrelated context. This goes beyond credit history. |
| 5. Admissions essay ranking | High | High | 2 · Annex III 3(a). The score controls access to the interview. |
| 6. Spam filter | Low | Low | 4 · Reversible folder routing meets no ban, listed use or safety role. Email privacy still matters. |
| 7. Staff emotion cameras | High | Prohibited | 1 · Article 5(1)(f). Biometric emotion inference for performance reviews has no medical or safety purpose. |
| 8. Mortgage score | High | High | 2 · Annex III 5(b) covers creditworthiness of individuals. The purpose is pricing and access, outside the fraud exception. |
| 9. HR translation | High | Low | 4 · HR context alone is insufficient. Reviewed translation has no worker evaluation or product safety function. Check confidentiality. |
| 10. Retail camera ads | High | Prohibited | 1 · Treating ethnicity as inferred racial origin from biometric data triggers Article 5(1)(g). Age alone would need separate analysis. |

The most important distinction is between 4 and 8. Both set a price. What matters is why someone pays more and where the evidence came from.

### Scenario 11 | ArtCraft

1. Step 4. A fabricated endorsement falls outside the listed high-risk purposes and regulated products. Article 50 deepfake disclosure applies. Advertising and image rights require separate clearance.
2. The relevant cloud model supplier provides the underlying model. The organisation offering the finished app under its name is the likely system provider. The agency deploys it.
3. An open licence does not remove Article 50 or bans. AI-assisted coding alone changes none of those roles.
4. Reference faces and identifiable likenesses go to cloud processors. Check permissions, storage, onward transfers and deletion before upload. A face photo alone does not establish biometric identification.
5. Changing the purpose to infer employees’ emotions from facial footage for performance reviews would trigger Article 5(1)(f).

## Activity 3 | My Build

| AI Act check | Finding |
|---|---|
| System and purpose | [v1](../build/prompt.v1.md) produces mandatory and preferred education, experience, skills and languages from public vacancy text. The model infers categories. The experiment is manual. |
| Ban | No scoring of social behaviour, exploitation, manipulation or biometric analysis. No other Article 5 practice identified. |
| High-risk pathways | No Annex I safety component. Annex III 4(a) is the nearest use. No targeting or assessment of people. If in scope, test Art. 6(3)(a)/(d) against actual downstream use. No profiling. |
| Tier and challenge | Provisionally low for isolated drafting. A copied mandatory field can influence selection. Block automatic reuse, require evidence and reassess if it becomes a screening rule. Provider to document and register if relying on the derogation, Arts. 6(4), 49(2). |
| Transparency | Tell reviewers they are seeing AI output. Check provider interaction disclosure unless obvious and applicable machine-readable marking exceptions under Art. 50. No deepfake or public-interest publication here. |

| GDPR check | Finding |
|---|---|
| Personal data | The task needs vacancy terms only. Contact details could identify a recruiter. No applicant records are required. |
| Basis | For identifiable business contacts, test purpose, necessity and balancing under Art. 6(1)(f) before processing. Strip unnecessary fields locally. A public advert gives no blanket permission. |
| Decision about a person | No candidate is evaluated. The proposed reviewer checks a job record. |
| Article 22 | No solely automated significant individual decision. A future rejection workflow must be assessed separately. |
| Storage and input check | Original messages went through ChatGPT. Recovered texts are in [the test set](../build/test-set.md). Practitioner texts are in the P Inputs worksheet of Practitioner-Final.xlsx. A pattern scan of the recovered file and workbook shared strings found no email addresses, LinkedIn /in/ URLs or international-format phone numbers. No matching strings needed redaction. Names, local numbers and indirect identifiers remain possible. I cannot certify prior anonymisation or provider deletion. |

Keep the full workbook private. Before another run, inspect each body for people and signatures, remove identifiers and retain only the role ID and relevant text. If an identifier is found in a published copy, restrict access, remove it from tracked versions and request deletion of unnecessary copies. No peer review is claimed.

## Lab A | Scenario 1, automated résumé screening

| Question | Assessment and action |
|---|---|
| What data? | 5,000 CVs contain names, contact details, careers, education and fit scores. Disability disclosures or union membership can reveal Art. 9 data. Exclude these and investigate proxies. Require a separate Art. 9 condition if processing is unavoidable. |
| Training basis and proof | Training provenance is unknown. A job application does not authorise reuse for model development. Require source inventory, original notices, purpose compatibility review, lawful basis per source and retention records. For legitimate interests require a documented balancing test and objection route. Block reuse if evidence is missing. |
| Article 22 | 80% × 5,000 = 4,000 people rejected without review. This significantly affects access to work. No Art. 22(2) exception is established. Stop automatic rejection. Give a trained reviewer the CV, reasons, time and power to reverse before the outcome. Where applicable provide human intervention, a chance to state a view and contest the result. |
| Rights | Explain data sources, logic and consequences. Provide access and correction, restriction and objection where applicable. Erasure is hardest because records may have influenced model weights. |
| Erasure procedure | Verify identity, locate the record and check Art. 17 exceptions. Restrict pending review. Remove eligible source rows, features, scores and indexed copies. Notify recipients as required. Mark backups against restoration. Ask the provider for deletion evidence, assess memorisation and validate unlearning or retrain from clean data if necessary. Record residual limits and respond within one month or explain a lawful extension. |
| Overlap | Use one risk register and test report for AI risk management and a GDPR DPIA before systematic high-impact evaluation. Maintain distinct legal outputs. Provider conformity documentation cannot establish lawful processing. A DPIA cannot replace conformity assessment. |

## Lab B | Worldwiders planning case

[Week 8 design](week-08-architecture.md) proposes a reviewed draft and controlled export. No Week 9 post was available at the expected path. These are prospective risks. Embedded instructions could turn a preference into a requirement. A reviewer might then export it as a filter. Treat text as data, reject unsupported fields, disable direct writes and log the reviewer’s correction. The security issue changes priorities. A change to screening changes the tier.

| Date | Applicability and owner |
|---|---|
| 25 May 2018 | GDPR applies now. Privacy lead maps flows, records the basis, checks processors and transfers, and screens for a DPIA before intake. |
| 2 February 2025 | Article 5 prohibitions and original literacy provisions began. Train reviewers on false requirements and escalation. Check amended Article 4 before assigning formal duties. |
| 2 August 2025 | GPAI rules began for new models. Procurement checks supplier status and transition dates. The team is not training a GPAI model. |
| 2 August 2026 | General application including relevant Art. 50 transparency. Verify provider notices and label drafts. Check the 2 December 2026 transition for existing synthetic-content marking where applicable. |
| 2 December 2027 | Annex III obligations for a new screening system. Provider prepares risk and data controls, technical file, logs, oversight, robustness tests, quality management, Annex VI internal conformity assessment, declaration, CE marking, registration and monitoring. Deployer follows instructions, checks inputs, monitors, retains logs as required and informs affected people. |
| 2 August 2028 | Annex I product route. No such component in this plan. |

Start restricted-pilot checks now. For screening, prepare the evidence by 1 May 2027. Six months back from 2 December gives 2 June 2027, three months gives 2 September. Use June and delay release if tests fail. No assumption of a grace period for GDPR. Main uncertainty is whether approved fields materially influence hiring. Audit export destinations and obtain written sign-off before enabling any connection.

| Initial work | Illustrative labour | Cost |
|---|---|---:|
| Scope assessment | 4 h × €60 | €240 |
| Documentation | 4 h × €50 | €200 |
| Oversight design | 6 h × €50 | €300 |
| Data audit | 4 h × €65 | €260 |
| Legal review | 4 h × €150 | €600 |
| **Restricted pilot** | **22 hours** | **€1,600** |

These estimates exclude recurring review and a full high-risk assessment. Reconcile with the existing €3,744 first-year scenario before adding costs.

## Capstone checkpoint 3

| Criterion | Weight | Evidence available | Gap and next action |
|---|---:|---|---|
| Value reasoning | 20% | [Week 4](../posts/week-04.md) planning model and 4/40 strict passes | Time paired manual and corrected AI records. |
| Modality fit | 15% | [Test log](../build/log.md) and P01 ambiguity | Compare a structured intake form on identical roles. |
| Cost awareness | 15% | [Week 8](../posts/week-08.md) budget and Lab B | Check duplicated labour and obtain a quote. |
| Security review | 15% | Design controls and Lab B threat analysis | Run adversarial tests and retain outputs. |
| Governance assessment | 15% | Activity 3, Labs A and B | Confirm actual downstream use and responsible owner. |
| Integration fit | 10% | Week 8 proposed reviewed export | Demonstrate a blocked write and rollback in a sandbox. |
| Discovery strategy | 10% | Ten practitioner-selected roles | Ask a compliance owner who signs off and observe one intake. |

My weakest evidence is the security test. I would bring the export boundary to the Week 12 clinic. A diagram alone cannot prove that a rejected record stays out of the system.

## Sources and scope

[Journey Hub](https://advanced-ai-in-business.vercel.app/week/10) · [AI Act, Arts. 5–6, 9–17, 25–26, 43, 49–50 and Annexes I, III and VI](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) · [Amendment](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) · [Commission timeline](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act) · [Article 6 guidance](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6) · [GDPR, Arts. 5–6, 9, 12–22, 28 and 35](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)

AI-assisted coursework analysis. Costs are assumptions. Controls are proposed unless identified as tested.
