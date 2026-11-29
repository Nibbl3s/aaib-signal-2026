---
week: 8
title: "A €50K Architecture for Customer-Review Intelligence: Design Before Automation"
author: "Ksenija Maruscaka"
beat: "AI in Marketing and Consumer Personalization"
skill: "Integration and architecture design"
date: 2026-11-29
---

# A €50K Architecture for Customer-Review Intelligence: Design Before Automation

## The hook

A marketing team can classify reviews in seconds, but one confident wrong label can corrupt a marketing dashboard. A production system needs clear data flows, human approval and a fallback.

## The company and the decision

My design is for **Maison Nord**, the **fictional Belgian e-commerce retailer** used in my Week 4 analysis. I assume 280 employees, customer feedback in Dutch, French, German and English, an existing Shopify-based review workflow, Microsoft Teams and Power BI licenses, and a **€50,000 first-year ceiling**. These are hypothetical inputs. The decision is narrow: automatically **suggest** one of three labels—**Product Quality**, **Shipping** or **Neutral/Other**—for incoming customer reviews. It will not send messages or set prices. Two developers have three months.

## Five layers that fit together

**1. Data.** A scheduled, read-only CSV export from the hypothetical Shopify reviews app lands in an **EU-hosted, access-controlled staging database**. The importer removes names, addresses, order identifiers and other personal details before a review is considered for AI processing. Reviews that cannot be safely minimized go to people without an external API call.

**2. AI model.** I propose **Google Gemini 3.1 Flash-Lite** as a *conditional* API choice, using the same classification task as my Build. Its published paid Standard text rates, checked on **29 November 2026**, are **$0.25 per million input tokens** and **$1.50 per million output tokens**. A privacy review must approve processing and any international transfers before live data is sent. **(L)** indicates provider lock-in. My Week 7 comparison showed why approval is essential: Gemini completed 16/24 calls because eight hit HTTP 429; that is not proof of production reliability.

**3. Integration.** A small Python job cleans imports, queues reviews, calls the model through a replaceable provider adapter, and accepts only the three allowed label strings. Failures or invalid outputs move to a **manual queue**; retries and daily spend are capped.

**4. Interface.** Reviewers work in **existing Microsoft Teams**, where they see the original permitted review text and suggested label **before** accepting or changing it. Only human-approved labels reach an aggregated **Power BI** report. Shopify, Teams and Power BI are **(L)** dependencies; approved labels remain exportable as CSV.

**5. Governance.** The company logs model version, prompt version, request status, suggested label, human correction and timestamps in restricted EU storage; raw content has a proposed 30-day retention limit, subject to the privacy review. Weekly NL/FR/DE/EN reviews monitor errors, rate limits and costs; my English-heavy Build does not establish four-language accuracy.

## Cost and design defense

For budgeting, I assume **120 input and 20 output tokens per call** (a conservative planning mix, not my measured Week 6 call), an illustrative **$1 = €0.92**, and **250 working days**. One call costs `(120 × $0.25 + 20 × $1.50) / 1,000,000 × 0.92 = €0.0000552`. At an average **300 reviews/day**, API usage is about **€4.14 per year**. A full Year 1 budget includes **€22,800 implementation**, **€1,440 EU infrastructure**, **€1,170 training**, **€12,500 human review/rework**, **€4.14 API**, and **15% contingency (€5,687.12)**: **€43,601.26 total**. The sketch matches these costs.

The €12,500 human cost assumes a **10-second check of every label**, plus **30 seconds** to correct a provisional **4/12** share, at **€30/hour**. That share is a stress proxy from **12 written Week 2 tests**, not measured Gemini production accuracy. At **10,000 calls/day**, modeled labor alone rises above **€33,000/month**, while token costs stay near **€11/month**. This is why a dashboard must show reviewer time, not just tokens.

The board should also ask why not use built-in Shopify or Microsoft AI. I would test those options first against exportability, exact-category output and workflow fit; I have not verified that they meet all three. My own v1 Build passed only **8/12 cases** across two runs, including a dangerous confident `Shipping` guess for “Help me.” A validator catches invalid prose, **not** convincing wrong labels.

A one-minute manual baseline would cost **€37,500/year** at 75,000 reviews, so this **€43,601.26 first-year design does not yet beat manual work** under the central assumptions. I therefore recommend a gated pilot, not automatic deployment. I would reconsider if pilot data invalidate these assumptions.

**Question:** Can a cheaper, existing review-management tool provide the same approved labels and audit trail without an external model?

**AI use:** ChatGPT helped me structure this design and check hypothetical arithmetic. My original Week 2 and Week 7 Build outcomes are separately documented; I have not claimed that this architecture was deployed or peer-approved.

**Pricing source (checked 29 November 2026):** https://ai.google.dev/gemini-api/docs/pricing
