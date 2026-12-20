# Signal Post 10 — Is LOAVIES’ AI Product Description Assistant Compliant?

**Beat:** AI in Fashion Marketing & E-commerce  
**Company:** LOAVIES  
**Use case:** AI-generated fashion product descriptions  
**Skill:** Regulatory reasoning

## The Hook

An AI tool can be useful and still create legal and business risks. Fashion retailers should not assume that every generative AI system is high-risk, but they also should not treat a low-risk classification as permission to ignore transparency, privacy and security. The right answer depends on what the system actually does.

## The Use Case

LOAVIES’ proposed Fashion Product Description Assistant uses approved catalogue facts—such as product type, material, colour, fit and sizes—and a brand-voice guide to draft webshop descriptions through a managed Gemini API. The AI cannot set prices, invent approved product facts or publish content. An employee must review and approve every draft before it reaches the webshop. Customer and payment data are excluded.

## The Classification

**Step 1 — Prohibited practices: No.** The assistant does not socially score people, infer sensitive biometric characteristics, recognise emotions, manipulate vulnerable people or perform another prohibited practice. It generates commercial product copy, not decisions about individuals.

**Step 2 — Annex III high-risk: No.** The system is not used for recruitment, education, credit, insurance, biometrics, law enforcement or another listed high-risk area. It creates product content; it does not determine anyone’s access to an essential service or opportunity.

**Step 3 — Annex I high-risk: No.** The assistant is not a safety component of regulated machinery, a medical device, a vehicle or another Annex I product.

**Step 4 — Low-risk: Yes.** It generates text for employees to review and ultimately for customers to read. Under the Week 10 decision tree, this places it in the low-risk category rather than the high-risk or prohibited tiers. It does not need the full high-risk conformity assessment, registration and risk-management package. However, the system still needs appropriate transparency and responsible content controls. The Commission’s Article 50 guidance specifically says commercial product descriptions are not text published to inform the public on matters of public interest, so the deployer disclosure rule in Article 50(4) does not apply to ordinary product descriptions. Provider-side machine-readable marking under Article 50(2) is a separate requirement to verify with the relevant system/model provider.

## The GDPR Overlap

The design excludes customer and payment data, and product attributes are not personal data by themselves. Therefore, the planned workflow does not currently require a GDPR Article 6 lawful basis for processing customer data, and Article 22 is not triggered: the assistant makes no significant decision about a person. This conclusion depends on keeping personal information out of prompts and logs. If identifiable employee details or customer information are added later, LOAVIES must reassess the lawful basis, transparency and data-subject rights. The Week 9 data-leakage finding makes data minimisation, access controls, retention limits and checking the API processor agreement important even before that happens.

## The Timeline and Cost

I checked the European Commission’s AI Act timeline on 20 December 2026. Prohibited practices have applied since 2 February 2025; general Article 50 transparency rules since 2 August 2026; the transition for machine-readable marking under Article 50(2) ended on 2 December 2026; Annex III high-risk obligations apply from 2 December 2027 and Annex I obligations from 2 August 2028. This system is not currently classified under either high-risk annex, so those high-risk deadlines do not create a conformity-assessment deadline for this use case.

Estimated one-off governance and compliance preparation: **€5,500** — formal high-risk conformity assessment: €0; documentation and classification record: €1,000; review and improvement of human approval controls: €750; catalogue, prompt and log data audit: €1,000; legal/privacy review and processor-contract check: €1,500; security testing and staff training on approved AI use: €1,250. These are planning estimates, not supplier quotes. The company should complete the checks before rollout and revisit the classification if the use changes.

## The Insight

Week 9’s findings do not turn this tool into high-risk AI, but they change what LOAVIES should fix first. Prompt injection means imported product text must be treated as untrusted; confidently wrong outputs make human fact-checking essential; data leakage requires strict data minimisation and vendor controls; and shadow AI requires staff training and approved-tool rules. The lesson is that legal classification and security review answer different questions—and both are needed before launch.

**Sources checked (20 December 2026):**
- [European Commission — AI Act implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)
- [European Commission — Article 50 transparency guidance](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)
- [Regulation (EU) 2024/1689, consolidated text](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02024R1689-20260727)
