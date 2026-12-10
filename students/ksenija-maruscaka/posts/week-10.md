---
week: 10
title: "Is a Three-Label Retail Review Classifier Legal? The AI Act Is Only Half the Answer"
author: "Ksenija Maruscaka"
beat: "AI in Marketing and Consumer Personalization"
skill: "Regulatory reasoning"
date: 2026-12-10
---

# Is a Three-Label Retail Review Classifier Legal? The AI Act Is Only Half the Answer

## Why classification matters

A review classifier may appear legally harmless. But the EU AI Act classifies its *use*, while GDPR governs any personal data in customer reviews.

## The use case

My Week 8–9 design is a **proposal for Maison Nord, a fictional Belgian retailer**, not a real deployment. It imports read-only Shopify reviews to EU staging, minimizes identifiers and uses a replaceable model adapter to suggest one label: `Product Quality`, `Shipping`, or `Neutral/Other`. Staff approve labels in Teams before Power BI reporting; failures enter a manual queue. My actual Build runs locally on Llama 3.2; cloud Gemini remains conditional.

## Walk the AI Act decision tree

**Step 1 — Prohibited?** No, for the defined use. It does not perform Article 5 social scoring, workplace emotion recognition or sensitive biometric categorisation.

**Step 2 — Annex III high-risk?** No identified Annex III category applies. It does not decide access to jobs, education, credit, insurance or public benefits; repurposing would require reclassification.

**Step 3 — Annex I product safety?** No. Marketing analytics is not a regulated-product safety component.

**Step 4 — Other obligations?** The **proposed live classifier is low-risk** under the course decision tree because review text may contain personal data; the local synthetic/public-text-only Build is closer to **minimal-risk**. Neither requires Annex III conformity assessment or registration. Article 4 AI-literacy duties remain relevant. Article 50(1) targets systems **interacting directly** with people; neither my internal classifier nor its separate Google Form is an AI chatbot. A customer-facing AI agent would change that assessment.

## GDPR is a separate test

Real review text can contain names, phone numbers or order IDs. For quality analytics, **Article 6(1)(f) legitimate interests is a candidate**, requiring purpose, necessity and balancing checks. Before cloud transfer, minimise text, review processor terms, limit retention and enable applicable access, erasure and objection rights. These are **inference**, not model-training, inputs. My public test sentences and synthetic attacks show no obvious direct identifiers, unlike potentially identifying live reviews. **Article 22 appears inapplicable**: reviewed topic labels do not make legally or similarly significant automated decisions about people.

## Timeline, cost and what Week 9 changed

Official EU sources checked **10 December 2026** confirm AI-literacy and Article 5 duties from **2 February 2025**, relevant Article 50 duties from **2 August 2026**, Annex III high-risk rules from **2 December 2027**, and Annex I from **2 August 2028**. The 2027–28 dates **do not postpone duties for this lower-risk use**. Before any pilot with real reviews, I would reserve an illustrative **€3,600**: €1,080 legal/processor review, €960 minimisation testing, €720 rights and data mapping, €480 notices/retention, and €360 staff training. All figures are estimates.

Week 9 found **three deviations in four local attacks**: a wrong-but-valid label for injected review text, a response revealing classification rules, and a wrong out-of-domain label; causation of the wrong label was not proven. My first action is to protect the review-to-model boundary and retain meaningful human checking. **Lower-risk does not mean safe, lawful by default, or ready to deploy.**

**Sources (checked 10 December 2026):** [consolidated AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng), [Commission implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act), [Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50?full=1), [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [EDPB legitimate-interests guidance](https://www.edpb.europa.eu/documents/guideline/guidelines-12024-on-processing-of-personal-data-based-on-article-61f-gdpr_en).

**AI use:** ChatGPT helped verify source dates, structure the decision-tree analysis and check the illustrative calculation. The deployed architecture, practitioner review and compliance approval are not claimed as completed.