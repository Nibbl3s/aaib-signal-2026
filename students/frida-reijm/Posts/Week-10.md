# Signal Post 10 — Is LOAVIES’ AI Product Description Assistant Compliant?

**Beat:** AI in Fashion Marketing & E-commerce  
**Company:** LOAVIES  
**Use case:** AI-generated product descriptions

## The Hook

An AI tool can be useful and still create legal and business risks. Fashion retailers should not assume every generative AI system is high-risk, but a low-risk classification is not permission to ignore transparency, privacy and security.

## The Use Case

LOAVIES’ proposed Fashion Product Description Assistant uses approved catalogue facts—product type, material, colour, fit and sizes—and a brand-voice guide to draft webshop descriptions through a managed Gemini API. It cannot set prices or publish content. An employee must check and approve every draft. Customer and payment data are excluded.

## The Classification

**Step 1 — Prohibited: No.** The assistant does not socially score people, infer sensitive biometric characteristics, recognise emotions or manipulate vulnerable people. It generates commercial product copy, not decisions about individuals.

**Step 2 — Annex III high-risk: No.** It is not used for recruitment, education, credit, insurance, biometrics, law enforcement or another listed high-risk area. It creates product content; it does not determine access to an opportunity or essential service.

**Step 3 — Annex I high-risk: No.** It is not a safety component of regulated machinery, a medical device, a vehicle or another Annex I product.

**Step 4 — Low-risk: Yes.** The system generates text for employees and webshop customers. Under the Week 10 decision tree, it is low-risk, not prohibited or high-risk. It does not require the full high-risk conformity assessment, registration and risk-management package. Transparency still matters. The Commission’s Article 50 guidance says ordinary commercial product descriptions are not text published to inform the public on matters of public interest, so the deployer labelling rule in Article 50(4) does not apply. Provider-side machine-readable marking under Article 50(2) is separate and must be checked with the relevant provider.

## The GDPR Overlap

Customer and payment data are excluded, and product attributes are not personal data by themselves. The planned workflow therefore does not currently need a GDPR Article 6 basis for customer-data processing, and Article 22 is not triggered because the assistant makes no significant decision about a person. This depends on keeping personal information out of prompts and logs. If identifiable employee or customer data is later added, LOAVIES must reassess its lawful basis, transparency and data-subject rights. Week 9’s data-leakage finding makes data minimisation, access controls, retention limits and a checked API processor agreement important.

## The Timeline and Cost

I checked the European Commission timeline on **20 December 2026**. Prohibitions have applied since 2 February 2025; general Article 50 transparency rules since 2 August 2026; the transition for Article 50(2) machine-readable marking ended on 2 December 2026. Annex III high-risk obligations apply from 2 December 2027 and Annex I from 2 August 2028. Neither high-risk deadline currently applies to this use case.

Estimated one-off governance preparation: **€5,500** — high-risk conformity assessment: €0; classification and documentation: €1,000; human approval controls: €750; catalogue, prompt and log data audit: €1,000; legal/privacy and processor-contract review: €1,500; security testing and staff training: €1,250. These are planning estimates, not supplier quotes. Complete the checks before rollout and reassess if the use changes.

## The Insight

Week 9’s findings do not make the tool high-risk, but they change the priorities. Prompt injection means imported product text must be treated as untrusted. Confidently wrong outputs make human fact-checking essential. Data leakage requires minimisation and vendor controls, while shadow AI requires staff training and approved-tool rules. Legal classification and security review answer different questions; both are needed before launch.

**Sources checked (20 December 2026):**
- [European Commission — AI Act timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)
- [European Commission — Article 50 guidance](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)
- [Consolidated AI Act text](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02024R1689-20260727)
