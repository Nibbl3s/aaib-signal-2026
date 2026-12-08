# Week 10: Regulatory Reasoning — Evidence Submission

## Activities 1 & 2: Re-Classification Table

| # | Use Case | Gut Call (Activity 1) | Framework Call (Activity 2) | Step That Settled It | Changed? Why Instinct Changed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | AI Resume Screening | High-Risk | High-Risk (Annex III) | Step 2 | **No** — Confirmed under Annex III employment (recruitment/screening/filtering); requires conformity assessment, registration, human oversight, and transparency. |
| 2 | Facial Recognition at Stadium | Prohibited | High-Risk (Annex III) | Step 1 & Step 2 | **Yes** — My gut treated any real-time crowd facial scan as mass surveillance, but the Step 1 real-time remote biometric ID ban applies strictly to *law enforcement*, not a private stadium operator; it routes to Annex III biometrics (plus GDPR Article 9). |
| 3 | AI Customer Service Chatbot | Low-Risk | Low-Risk | Step 4 | **No** — No Step 1 ban and no Annex III/I trigger; Article 50 user transparency applies. |
| 4 | Social Scoring for Loan Approval | Prohibited | Prohibited | Step 1 | **No** — Social scoring causing detrimental treatment falls under Step 1 prohibitions and takes priority over high-risk credit. |
| 5 | AI-graded University Admissions | High-Risk | High-Risk (Annex III) | Step 2 | **No** — Determines access and progression in education (Annex III), requiring conformity assessment, human oversight, and transparency. |
| 6 | Spam Email Filter | Low-Risk | Low-Risk | Step 4 | **No** — Technical filtering utility with no Step 1–3 trigger. |
| 7 | Emotion Recognition in Workplace | Prohibited | Prohibited | Step 1 | **No** — Inferring employee emotions or mental states from biometric data in a workplace is explicitly prohibited under Step 1. |
| 8 | AI Credit Scoring | High-Risk | High-Risk (Annex III) | Step 2 | **No** — Creditworthiness and mortgage terms fall directly under Annex III essential services (credit). |
| 9 | AI Translation for Internal Docs | Low-Risk | Low-Risk | Step 4 | **No** — Internal translation utility with mandatory human review before publication; no Annex III/I trigger. |
| 10 | Biometric Categorization for Ads | Prohibited | Prohibited | Step 1 | **No** — Categorizing individuals by ethnicity/sensitive attributes via biometric data falls under Step 1 prohibitions. |

---

## Activity 3: Classify Your Build (HR Sentiment & Adoption Barrier Classifier)

### Step A: EU AI Act Classification Table

| Field | Assessment |
| :--- | :--- |
| **What it does, in the Act's language** | An NLP text-classification component that ingests employee/coordinator feedback comments (EN/FR/NL/DE) and assigns one of six adoption-barrier categories (`Job Security Fear`, `Trust/Accuracy Concern`, `Usability/Complexity`, `Change Fatigue`, `Enthusiastic/Receptive`, `Unclassified/Irrelevant`) with a short reasoning line for HR trend review. |
| **Prohibited? Why or why not** | **No** (Step 1 ruled out). It does not perform social scoring, manipulative behavior, or emotion recognition from biometric/facial data—it classifies written/submitted text feedback rather than reading biometric emotions. |
| **High-risk? Which Annex III category, or why none applies** | **Not automatically high-risk** under Annex III or Annex I (Steps 2–3 ruled out). While it touches HR/workplace feedback, it does not recruit, screen candidates, allocate tasks/promotions, or make automated individual performance/disciplinary decisions, nor is it a safety component of a regulated product. *(Scope boundary: if ever repurposed to evaluate individual employee performance or workplace surveillance, Annex III employment would trigger.)* |
| **Your tier, with the reasoning** | **Low-Risk (with transparency & human-in-the-loop guardrails)** — settled at Step 4 because it processes text/feedback and outputs structured classifications/summaries for aggregated HR review without making automated high-stakes decisions. |
| **Transparency obligations that apply** | Inform employees/submitters transparently when feedback is analyzed with AI assistance and for what purpose, while maintaining human HR oversight over interpretation and action. |

### Step B & C: GDPR Classification Table & Test-Input Check

| Field | Assessment |
| :--- | :--- |
| **Does it process personal data?** | **Potentially yes** — raw employee/coordinator comments can contain names, team identifiers, roles, or identifiable complaints, even when intended to be anonymized. |
| **If yes: lawful basis** | **Legitimate interest** (Article 6(1)(f)) to understand adoption friction and support workforce training—backed by a documented Legitimate Interest Assessment (LIA), data minimization/anonymization, and no intrusive surveillance—or **consent** where appropriate. |
| **Does it make or support a decision about a person?** | It **supports** aggregated HR/change-management trend analysis and training prioritization, not individual hiring, firing, or disciplinary decisions. |
| **Article 22 in play?** | **Not triggered** when used purely for aggregated trend insights with mandatory human review before any HR action; would come into play if used alone for individual evaluation or significant decisions affecting a person. |
| **Where do your test inputs live, and what did you find / do about it?** | Stored in my GitHub repo (`students/andreea-simion/build/test-set.md` and `log.md`). **What I found & did:** The 10 current test inputs are short synthetic/illustrative employee comments without real names or company identifiers, keeping them safe from real-person PII exposure; however, I flagged the need to audit every sample and prompt fixture before commits to strip accidental identifiers and ensure no real employee PII ever enters public repo logs. |

---

## Lab A: GDPR Overlap Worksheet (Scenario 1 — AI Resume Screening)

| Field | Assessment |
| :--- | :--- |
| **What personal data does it process? Is any of it special category (Article 9)?** | CVs, contact details, work/education history, and inferred "fit scores." Special category data under Article 9 (e.g., health/disability, racial or ethnic origin, trade union membership, religion, sexual orientation) can appear explicitly on CVs or be inferred indirectly from career gaps, names, or activities. |
| **Lawful basis for the training data, and what documentation proves it** | **Legitimate interest** (with a documented LIA) or **consent** under Article 6, plus an explicit **Article 9 condition** (such as explicit consent or a narrow legal exception) if any special/sensitive data is present—documented via a Data Protection Impact Assessment (DPIA), LIA, training data provenance log, and bias/data-quality audit. |
| **Article 22: is the decision solely automated with a significant effect? What must the company offer?** | **Yes** — auto-rejecting the bottom 80% of 5,000 applicants before any human sees them is a solely automated decision with a significant effect on job access. The company must establish a valid Article 22 exception and offer meaningful **human intervention**, the right to **express a view**, and the right to **contest** the decision. |
| **The hardest data subject right for this system, and why** | **Right to rectification / right to erasure** — if a candidate's CV data or ranking score is inaccurate or they request deletion, correcting source records does not automatically fix biased or baked-in model behavior, and removing a single individual's influence from trained model weights is technically difficult. |
| **Your erasure plan: what happens when one person asks to be deleted from the training data?** | Delete the applicant's personal records, CV files, and scoring logs from active databases and backups/retention queues, log the erasure request, exclude them from future training/fine-tuning datasets, and schedule periodic model retraining or rebuilds rather than claiming a single weight can be surgically erased on demand. |
| **Where the AI Act and GDPR stack (met twice vs. met once)** | **Stacked / met across both regimes:** Human oversight and transparency/information duties apply under both the EU AI Act (Annex III high-risk) and GDPR (Article 22 / transparency). **Distinct / mainly one regime:** Conformity assessment, EU database registration, and AI Act technical documentation/post-market monitoring are AI Act obligations, while lawful basis/LIA/DPIA, Article 9 conditions, and GDPR data subject rights (erasure/rectification/access) are GDPR obligations. |

---

## Lab B: Compliance Runway Plan (Northwind Logistics — Beat System)

| Field | Assessment |
| :--- | :--- |
| **Tier, with the decision-tree step and Annex reference that settled it** | **Low-Risk** (settled at **Step 4**; ruled out Step 1 bans, Step 2 Annex III categories—no credit, hiring, education, biometric ID, or law enforcement—and Step 3 Annex I regulated safety products), subject to transparency duties and mandatory coordinator human review before sending external replies. |
| **Which Week 9 findings change the regulatory answer or priorities?** | Week 9 doesn't flip the base tier to high-risk, but **Data Leakage (`[DL]`)** and **Confidently-Wrong Outputs (`[CW]`)** elevate GDPR and governance priorities first: PII/shipment masking and DPA/zero-retention terms must be locked in before sending data to an external API, and coordinator fact-checking plus Llama 3 8B multilingual testing must be enforced so wrong replies don't go out externally. |
| **Obligations that apply, each with its enforcement date (and source)** | Checked against the **EU AI Act (Regulation (EU) 2024/1689)** as amended by the **Digital Omnibus (Regulation (EU) 2026/1744, published 24 July 2026, in force 27 July 2026)**:<br>• **Prohibited practices & AI literacy:** Enforceable **2 February 2025**<br>• **GPAI provider duties, governance & penalty regime:** Enforceable **2 August 2025**<br>• **General application & national/AI Office enforcement powers:** Enforceable **2 August 2026**<br>• **New non-consensual intimate imagery ban & end of transparency grace period:** Enforceable **2 December 2026**<br>• **Annex III high-risk obligations:** Moved to **2 December 2027**<br>• **Annex I product-embedded high-risk obligations:** **2 August 2028** |
| **Your honest start date (counting back 3–6 months)** | Because general enforcement and transparency duties are already active as of **December 2026** (and even if treated conservatively as high-risk with a 3–6 month assessment before **2 December 2027**, work would have to start by **June–September 2027** at the latest), **my honest start date is right now (December 2026)** during the 3-month Northwind build/pilot window. |
| **Rough compliance cost, line by line** | Built on top of Northwind's €39,215 Year 1 estimate (€50,000 cap):<br>• **Data audit & PII/SQL masking:** ~€2,500–€4,500<br>• **Oversight & audit-trail design:** ~€2,000–€3,500 (within integration/training)<br>• **Technical & governance documentation:** ~€1,500–€2,500<br>• **Legal & GDPR/DPA review:** ~€2,000–€4,000<br>• **Conformity/compliance assessment buffer:** ~€0 if low-risk internal/drafting (or €15,000–€40,000+ if scope expands into high-risk territory) |
| **One named uncertainty, and how you would plan around it** | **Uncertainty:** Member-state enforcement interpretation across NL/FR/DE/BE and future EU AI Office guidance or Annex III updates. **Plan:** Keep human coordinator sign-off mandatory, log prompts/outputs/edits in an append-only audit trail, maintain modular middleware/model switching, and track EU AI Office guidance regularly. |

---

## Capstone Checkpoint 3: Evidence Check

| Criterion | Weight | Evidence I Have | The Gap |
| :--- | :--- | :--- | :--- |
| **Value reasoning** | 20% | Week 4 HR classifier business case (€10,710 gross benefit, €2,981 Year 1 cost, €7,729 net Year 1 benefit, 0.8-month payback, 50% time-savings and 50% error-rate stress tests) and EuroShop cost model. | Tie Northwind shipment-triage value reasoning to concrete baseline shipment-exception and coordinator time metrics rather than planning placeholders. |
| **Modality fit** | 15% | Week 2 modality sorting & 5-question No-AI framework walkthrough (AI with human-in-the-loop for unstructured sentiment) plus Week 8 justification of LLM triage/drafting vs. deterministic TMS/SQL fallback. | Add explicit empirical accuracy benchmarks across all four Northwind languages (NL/FR/DE/EN) on shipment triage tasks. |
| **Cost awareness** | 15% | Week 1 EuroShop cost model, Week 6 Gemini 3.1 Flash-Lite lab call ($0.0000460/call; 22 input / 27 output tokens) and error-remediation cost math (~15,500× token cost), plus Week 8 €39,215 Year 1 / Month 1–12 scale model. | Break down Northwind's Month 1/6/12 non-token remainder into verified reviewer hours, hourly labor rates, and hosting/monitoring costs. |
| **Security review** | 15% | Week 9 attack-surface map (`[PI]`, `[DL]`, `[SA]`, `[CW]`) on Northwind, top-3 mitigations with costs/residual risk, Air Canada & Samsung briefs, and live build attack log (override, extraction, out-of-scope). | Run and log the indirect "injection via content" test inside an actual employee feedback comment input in `log.md`. |
| **Governance assessment** | 15% | Week 10 Build & Northwind EU AI Act classification, GDPR lawful basis/Article 22/erasure analysis, and timeline/runway plan referencing Regulation (EU) 2024/1689 and Digital Omnibus (2026/1744). | Verify current official Commission timeline/guidance updates and document formal DPIA/LIA sign-off details for the capstone memo. |
| **Integration fit** | 10% | Week 7 Build/Buy/Connect 5-question analysis, 3/15 lock-in scorecard, Llama-3-8B local fallback comparison (70% vs. 60% pass rate), and Week 8 5-layer Northwind architecture (SQL extract, REST/Graph/WhatsApp APIs, 15-min sync, manual fallback). | Confirm exact read-only SQL view permissions, refresh cadence, and fallback SLA with stakeholders. |
| **Discovery strategy** | 10% | Week 5 Perplexity query on workplace AI anxiety/change fatigue, 40-beat class pattern findings, and 6-criterion GEO audits of ChangeLab (4/18, AI-Invisible) and MindGym (14/18, AI-Present). | Connect GEO/discovery insights more explicitly to how buyers/clients find or evaluate solutions in the final capstone memo. |
