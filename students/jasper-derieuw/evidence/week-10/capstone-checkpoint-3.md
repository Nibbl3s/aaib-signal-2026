---
week: 10
title: "Evidence - Capstone Checkpoint 3: Evidence Check Against the Seven Criteria"
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Regulatory reasoning"
date: 2026-12-07
---

# Capstone Checkpoint 3: What I Can Cite, and What Is Missing

Scenario (locked in Week 4): a ~150-employee Antwerp importer of Chinese electronic components decides whether to pilot rules-first sanctions screening with AI as a second pair of eyes. First drafted 14 October 2026; updated 16 November and 7 December 2026, against my capstone memo draft, revision 2 (23 November 2026).

| Criterion | Weight | Evidence I have (citeable) | The gap |
|---|---:|---|---|
| Value reasoning | 20% | Manual cost €81,000 a year (18,000 checks × 6 min × €45; salary: ERI). Fine range €50,000–€500,000 per company in one Antwerp case (Week 4). Year 1 all-in €86,168–€104,750; from year 2 a saving of €4,857–€22,839; the saving is gone above 2.5–4.4 minutes per check or 28.2% AI errors. Measured accuracy: 77.8% (28/36) on unseen invoices (Build Run 4). Paper test, 10 people (16 Nov): a deliberate confirmation caught 12 of 15 planted errors against 7 of 15 for a quick one, median 30 against 19 seconds; its cost (€2,441 a year) is in the totals | **The weakest number is still unmeasured:** how long an honest check of a full invoice takes. The paper test timed only the name check; the three sessions of 20 November are unverified (no raw cards) and not used. Real invoices from an accounts-payable contact: asked for on 28 Nov, not yet received |
| Modality fit | 15% | Rule-based matching beats an LLM for list lookup (Week 2). A local 3B model: 5 of 36 on unseen inputs, rejected (Week 7). Four options costed side by side, including no AI and non-generative extraction (Azure Document Intelligence): its schema has no origin or HS code field, which is where the language model is needed (Week 12, no-AI option) | The non-generative model is compared on its price page and schema, not tested on my invoices |
| Cost awareness | 15% | Measured €0.0020 per check (60 calls); tokens €360 a year at 10× the volume. Gemini 3 Flash 20 of 24 at the same price, but about €16,800 a year in extra checks from over-flagging. Hidden costs in the memo: screening, maintenance, governance, security €4,947, compliance €3,120–€3,720, deliberate confirmation €2,441 | Not costed (named by the customs specialist): enhanced screening with ownership data, re-screening volume, supplier onboarding and audit support |
| Security review | 15% | Own design: 10 markers, top 3 justified (Week 9). 20 attack runs committed before running: 0 of 10 on Sonnet 5.5, 4 of 10 on llama3.2. Routing replay on 140 recorded answers: 0 of 20 attacks and 0 of 32 genuine matches reach the quick check. Advisory memo with two practitioners: €4,947. Team Northwind design reviewed in class on 30 Nov: 9 surfaces scored, top 3 costed (€1,134 one-off, about €6,705 a year) | The strictest-of rule is tested as a replay of recorded answers, not live. The screening service's fuzzy matching is untested |
| Governance assessment | 15% | **Low risk** under the AI Act, decision tree walked step by step in class on 7 Dec (Annex III points 6 and 7 scoped to public authorities; step 4 yes, because it processes some personal data). GDPR: legitimate interest, Art. 22 tied to a real check. Lab B runway: GDPR work before the first pilot invoice, the "as if high-risk" file by June 2027, €3,120–€3,720 in year 1. Practice: a trade-compliance specialist ("design and document it as if it were high-risk"); Voka silent for 54 days. Enforcement checked on 7 Dec: no published AI Act fine decision | The legal rate (€150/hr) is an estimate. No DPO has confirmed the lawful basis. The named uncertainty, whether screening under sanctions law counts as "on behalf of" an authority, can only be settled by counsel |
| Integration fit | 10% | Five-layer design on Microsoft 365 + ERP, buy vs build, fallback, lock-in 5/15, exit €1,258 (Weeks 7–8). Design broken by a customs specialist on 16 Nov: eight changes (P1–P8) | The importer is a composite. The conflicting-documents rule (P1) and the ">1 port" rule are designed but not implemented |
| Discovery strategy | 10% | Week 5: GEO audit of a Belgian customs broker, 9/18. Week 12 discovery audit for the importer's own market (16 Nov): 18 answers from 3 assistants; one company in 6 of 6 answers, one named for its published sanctions statement, sanctions screening in 0 of 6 buyer checklists; four costed tactics | One run of 18 answers on one day; the effect of the tactics is not measured |

**Read-out (7 Dec 2026):** no empty rows. Security and governance are the fullest, as the page expects after Weeks 9 and 10. Discovery is no longer the emptiest row. **The weakest row is value reasoning**, because its load-bearing number, the time of a full check, is still an estimate; the memo turns that into the pilot's first stop rule. Next actions:

1. Real invoices: commit the expected values first, run twice, time the checks (if the accounts-payable contact sends them).
2. Bring the Week 11 and 12 files in line with "low risk" and memo revision 2 (no-AI option, transfer brief, memo, post 12, The Last Check).
3. Keep counsel's confirmation of the class as a go-live condition in the memo.

Traffic light (self): **amber**.

---

*AI disclosure: I used Claude to collect the figures from my own evidence files and structure the table; the gaps, the next actions and the traffic light are my assessment, and the practitioners' answers are quoted from their messages.*
