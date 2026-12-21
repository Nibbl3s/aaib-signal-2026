---
week: 10
title: "Sorting a ticket is not deciding a refund"
author: "Bentil Benoah Boakye"
beat: "AI in ERP and Business Process Automation"
skill: "Regulatory reasoning"
date: 2026-12-21
---

I asked my local model to sort this message twice.

> I think I paid twice for the same order.

Both times it came back as **Order Status**. The label looked fine, but the person who could actually fix the payment might never see it. That’s why I’d let AI sort basic enquiries in Odoo and leave payment problems, refunds and complaints to staff.

## Where the responsibility sits

[Odoo says it uses AI Helpdesk internally](https://www.odoo.com/vi_VN/blog/m%E1%BA%B9o-kinh-doanh-1/odoo-x-claude-chatgpt-google-gemini-ai-hrm-guide-for-smes-2314). It describes answering employee questions and routing tickets. Its [Helpdesk documentation](https://www.odoo.com/documentation/19.0/applications/productivity/ai/support_operations.html) also explains how AI can categorise incoming tickets.

I’m looking at that sorting task. My own example, BelSupply, is a fictional wholesaler. In Weeks 8 and 9 I proposed connecting Odoo to a local classifier. I tested the classifier on synthetic messages. The Odoo connection is still a design.

## Is sorting a ticket high-risk?

I initially confused high-risk with forbidden when I looked at CV screening. A high-risk use can be allowed under strict conditions. For ticket sorting, I’d check four things.

**1. Is the practice banned?** The classifier looks at what the message is about. It doesn’t score the customer’s behaviour or infer personal traits from biometrics. I found no [Article 5](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5) ban that fits this use.

**2. What decision does it influence?** [Annex III](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3) lists creditworthiness and recruitment. Directing a billing question to accounts does neither. I’d reassess if that label started determining who gets credit.

**3. Is product safety involved?** It has no safety role in a regulated product requiring third-party assessment under [Article 6(1)](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6).

**4. Who sees the AI?** Staff should see that the label is a suggestion. If customers chat directly with AI, [Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) generally requires the provider to make that clear unless it’s obvious.

That leaves basic sorting **low-risk** in our course framework.

## What changes with real tickets?

I found no identifiable customer in the synthetic inputs. Live emails could contain names, addresses and payment references. Under the [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/), handling an order might be necessary to fulfil a contract. I’d check separately whether AI routing is necessary or whether a documented legitimate interest passes the balancing test. I’d minimise the text shared and let customers access and correct their records.

Routing alone makes no significant automated decision about someone under Article 22. Staff need authority to change the suggestion and resolve the case.

## Before a pilot

In Week 9 an instruction inside an email changed the output to another valid label. I’d have staff check the original message before routing and send invalid outputs to the manual queue.

[Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113) sets general application from 2 August 2026. I’d start the assessment on 21 December and review readiness on 21 March 2027. My estimate is **€1,560 upfront** including contingency and **€600 a year** for review. I’d check for overlap with the integration budget first.

[Local test results](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-08/checkpoint-summary.md) · [Week 9 evidence](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-09/evidence.md)

**AI assistance** · Codex helped check sources, apply the legal framework, draft the evidence tables, estimate costs and edit my answers.
