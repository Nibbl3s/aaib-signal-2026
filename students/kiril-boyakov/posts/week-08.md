---
week: 8
title: "Shipments have a status. The AI should not invent one."
author: "Kiril Boyakov"
beat: "AI in European Freight Cost Estimation"
skill: "Design defense"
date: 2026-11-30
---

A customer asks where their shipment is. A smooth but wrong answer might send them to the wrong depot or make them plan around an arrival time nobody promised. In freight, the first design decision is where the facts come from and who checks them before they leave the company.

## The company

H.Essers is a transport and logistics company based in Genk, Belgium. Its 2024 sustainability report describes a workforce of more than 7,600, and its public website already offers track and trace and a customer portal. I would test an internal drafting tool for the customer emails that still need an explanation after the portal has supplied a status. I am proposing a three-month trial in one support inbox with a €50,000 first-year ceiling. These are my design constraints. I have no evidence that H.Essers uses Outlook for this work, has the same transport system as Northwind, or receives the volumes in my cost scenario. [Company report](https://www.essers.com/content/uploads/2025/06/H.Essers-Sustainability-Report-2024-EN-Mail.pdf) · [Track and trace](https://www.essers.com/track-trace/)

## The architecture

**Data.** Start by asking which internal source powers the tracking portal and whether the support team can use a permitted read-only interface. Retrieve a shipment only after matching it with the customer’s account. The tool needs the last confirmed status, its update time and any approved arrival estimate. A missing estimate means the reply leaves it out. A stale status goes to a dispatcher.

**Model.** Try Gemini 3.5 Flash-Lite on an approved EU setup. Send the permitted status fields and preferred language as structured data, then receive a short draft and usage counts. Keep customer names, full email threads, contracts and pricing out of model requests. Test Dutch, French, German and English separately, since a good answer in English tells me little about how much editing a French reply will need. [Google Cloud pricing](https://cloud.google.com/model-garden/pricing)

**Integration.** A small company-owned service would connect one support inbox to the tracking source and the drafting model. It would use the same fields to fill a standard reply template. That gives staff a working option if the model times out or a provider changes. If tracking data is unavailable, staff return to their existing process.

**Interface.** Keep the review in the inbox staff already use. Display the source status and its timestamp beside the draft. Staff check the facts, recipient and language, then edit, discard or send. The model has no send permission.

**Governance.** Record the model version, source timestamp, token count and reviewer decision in a restricted audit log. Track staff time, corrections and errors that reach customers. Agree on access, retention and processing location before live data enters the trial. Start with non-sensitive test cases and rehearse what staff should do when the connection fails.

```mermaid
flowchart LR
  T["Data: authorized tracking source"] -->|"Matched status, timestamp, ETA"| S["Integration: company-owned service"]
  S -->|"Minimum facts + language"| M["AI: EU drafting model (L)"]
  M -->|"Draft"| S
  S -->|"Draft or template + source facts"| H["Interface: dispatcher checks and sends"]
  S -->|"Usage and source timestamp"| G["Governance: restricted audit log"]
  H -->|"Review outcome"| G
```

(L) indicates provider dependency. Missing or stale tracking data goes to manual handling.

## The defense

I would try the company’s existing tools and the standard template before committing to a model provider. The portal already helps customers track shipments. The pilot has to show that drafting helps with the questions that remain. Keeping the lookup and templates under company control means we can switch providers without changing the tracking source. We would run the same language and factual checks before turning a replacement on.

The separate Northwind classroom model gives an order of magnitude. At 100 to 300 drafts per business day, the estimated model bill rises from €1.37 to €4.11 a month, while the workflow rises from about €2,710 to €3,962 including staff checks and corrections. Its first-year estimate is €47,767 including contingency. I would rebuild those numbers with actual support volumes and review times before asking H.Essers to invest. [Scenario cost model](../week-08-evidence/cost-at-scale.md)

My Week 7 classifier passed two of twenty local runs under the strict criteria. It sometimes confused a list of services with one shipment using several modes. That test was about classification, so it gives no measured error rate for email drafting. It still shapes my design: ship only facts from the approved record, and show them next to the draft so staff can spot an unsupported claim. [Build evidence](../week-07-evidence/local-results.md)

## The question

How much time would staff actually save on the remaining emails after the tracking portal and a standard template handle the easy questions? If there is little time left to save, I would stop at the template.

AI assistance helped organize the design and check the scenario calculations.
