---
week: 11
title: "Same Text AI, Different Stakes: What Healthcare Taught Me About Loop Earplugs"
author: "Ksenija Maruscaka"
beat: "AI in Marketing and Consumer Personalization"
skill: "Cross-domain transfer"
date: 2026-12-18
---

# Same Text AI, Different Stakes: What Healthcare Taught Me About Loop Earplugs

An AI-written marketing email and an AI-written clinical note may use the same language-model technology. Yet a wrong product claim can damage trust, while a wrong medical note may endanger a patient. The **ten evaluation questions transfer**; their answers do not.

## Field evidence: an unfamiliar sector

I chose **Belgian healthcare**, unlike my marketing beat, and conducted a public-source desk investigation, not an interview or a claimed in-class pair exercise. [UZ Gent](https://uzgent.be/nl/nieuws/uz-gent-verankert-gebruik-ai-met-aanstelling-ai-manager) reported more than 30 AI initiatives in February 2026 and described a **clinical-note assistant under development**, not confirmed deployment. [UZ Leuven](https://www.uzleuven.be/nl/privacy-en-uw-dossier/privacyreglement/u-bent-patient-uz-leuven/gebruik-van-digitale-technologieen-waaronder-ai) publicly describes professionally supervised AI in hospital work; this does not prove it uses the same note assistant. [Nabla](https://www.nabla.com/) sells AI-assisted clinical documentation. Its [individual subscription](https://help.nabla.com/en/articles/10692354) lists **$119 per clinician monthly** (4 October 2026), not a hospital tender quote. Its accuracy needs independent testing.

## Ten skills, transferred to two kinds of text

**1. Cost literacy.** Count users, cases, tokens and staff review—not only model fees. Ten hypothetical Nabla individual subscriptions cost **$1,190/month**; Loop's proposed multilingual copy workflow needs a separate workload count.

**2. Capability skepticism.** A convincing note may omit a medication; a convincing Loop advertisement may invent noise-reduction claims. Validate against real source records or approved product specifications, not polished writing.

**3. Vendor claims.** “Generates notes” is a product feature, not proof of clinical correctness. Google's [Loop case study](https://cloud.google.com/customers/loop-earplugs) reports video production falling from three weeks to five days; that does **not** establish productivity for AI-written emails.

**4. Value quantification.** Illustratively, 3,000 notes/month × three minutes of drafting saved × €60/hour = **€9,000 gross labour capacity**. One minute of clinician correction on every note costs **€3,000**. Both durations and rates are assumptions, not hospital measurements.

**5. Market mechanism.** Loop reaches audiences through ads, creators, search and CRM. Hospitals depend more on clinical referrals, care networks and insurer/public pathways; “AI mentions” cannot simply be converted into patient demand.

**6. Cost projection.** At ten times the note volume, seats and checking time may scale roughly tenfold, while governance and system integration add non-linear costs. A low token price cannot rescue slow clinical verification.

**7. Lock-in detection.** Loop must retain approved copy, segments and creative rights outside one vendor. A hospital must also preserve medical records, audit trails, data export and interoperability with its electronic health record.

**8. Design defense.** In retail, approved facts → draft → marketer review → CRM publication. In healthcare, authenticated encounter → restricted AI draft → clinician correction and signature → controlled patient record. Neither should auto-publish.

**9. Attack surface.** My separate local Ollama review-classifier Build had **three deviations in four adversarial tests**, including copied rules and valid-but-wrong labels. That is a warning about untrusted text, **not** a measured clinical or Loop failure rate.

**10. Regulatory reasoning.** Loop's human-approved promotional text is normally outside AI Act Annex III high-risk uses; GDPR and advertising rules still matter. Clinical notes contain **health data under GDPR Article 9**. Documentation-only software is **not automatically** a medical device: if its intended purpose changes to diagnosis or treatment advice, assess MDR qualification and AI Act Article 6/Annex I. [EU software guidance](https://health.ec.europa.eu/document/download/b45335c5-1679-4c71-a91c-fc7a4d37f12b_en?filename=mdcg_2019_11_en.pdf&prefLang=fr) makes intended purpose crucial.

## Three local risks and the real lesson

For marketing, a generalist might miss **(1) multilingual claim drift**—the same Loop earplug must not acquire invented hearing-protection promises in translation; **(2) personalised-audience privacy**, because Shopify/Klaviyo CRM segments are personal data; and **(3) attribution and platform dependence**, because improved clicks are not verified incremental sales. [Klaviyo's Loop case](https://www.klaviyo.com/uk/customers/case-studies/loop-earplugs) documents real CRM segmentation and platform migration, not my proposed pilot results.

Healthcare changes the severity: omitted clinical facts, special-category patient data and professional accountability make human sign-off a safety control, not a branding preference. The three principles I keep everywhere are **measure total cost including correction, independently test vendor claims, and design a reversible, auditable human checkpoint**.

My Capstone remains a **proposed 60-day, human-reviewed AI localisation pilot for Loop Earplugs**. My Maison Nord/Ollama classifier is a **separate student Build**. I cannot transfer its label accuracy to marketing-copy quality. Before advising a hospital I would need clinician interviews, approved data-access arrangements, evidence on note omissions and a medical-device classification review. Before advising Loop I need real editing times, agency invoices and proof of sales lift. **Which sector-specific assumption would reverse my recommendation first?**

*Sources checked 18 December 2026. All hypothetical inputs are labelled. AI use: ChatGPT assisted with research structure, calculations and drafting; I have not interviewed an insider or tested hospital AI.*