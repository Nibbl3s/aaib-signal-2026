# Week 8 — Design defense

**Beat:** AI in Business Consulting · **Author:** Subhan Naeem

## Lab: Cost-at-scale one-pager — AI Market-Entry Risk Detector at Meridian Market Advisory

**What is costed:** Prompt v2 (main and secondary risk) on `gemini-3.1-flash-lite` through the API, as measured in Build Run 6 (6 December 2026).

**Price:** $0.25 input / $1.50 output per 1M tokens. Sources: AI Pricing Reference (course snapshot, 7 September 2026) and the Gemini Developer API pricing page (last updated 2 June 2026, read 3 December 2026). Exchange rate $1 = €0.92.

**Measured per call:** 522.8 input + 91.2 output tokens = **$0.0002675 (€0.000246)** (Run 6, average of 30 calls).

**Measured error rates (Run 6, 15 real snippets × 2):** main risk wrong **13.3%** (4/30); any failure, including an extra or missed second risk, **50.0%** (15/30).

**Cost per error:** €9.625 (10 minutes of consultant time at €57.75 an hour).

### Growth path (my assumption)

| | Consultants using it | Analyses per month (40 each) |
|---|---:|---:|
| Month 1 (pilot) | 3 | 120 |
| Month 6 (after a passed pilot) | 10 | 400 |
| Month 12 (whole consulting team) | 20 | 800 |
| Board Q2: Month 12 × 3 | 60 | 2,400 |

*Month 1 is the pilot, which my memo runs on ChatGPT Business seats (3 × €23 = €69 a month); its API figures are shown so all months can be compared on one basis. From Month 6 Meridian uses the API, as in Signal post 8.*

### Monthly cost

| | Token cost | Error cost: main wrong (13.3%) | Error cost: any failure (50.0%) | Total: low – high |
|---|---:|---:|---:|---:|
| **Month 1** | €0.03 | 16 errors → €154.00 | 60 errors → €577.50 | **€154 – €578** |
| **Month 6** | €0.10 | 53.3 errors → €513.33 | 200 errors → €1,925.00 | **€513 – €1,925** |
| **Month 12** | €0.20 | 106.7 errors → €1,026.67 | 400 errors → €3,850.00 | **€1,027 – €3,850** |
| **Month 12 × 3** | €0.59 | 320 errors → €3,080.00 | 1,200 errors → €11,550.00 | **€3,081 – €11,551** |


**Second reviewer (governance, from the memo's pilot design):** 20% of analyses checked blind at 5 minutes each, €57.75 an hour. Month 1: 24 checks, 2 hours, €115.50. Month 6: 80 checks, 6.7 hours, €385.00. Month 12: 160 checks, 13.3 hours, €770.00. Month 12 × 3: 480 checks, 40 hours, €2,310.00. This is a fixed share of volume, so it grows with use just like the error cost.

**Per analysis:** tokens €0.00025; expected correction €1.28 (13.3% × €9.625) to €4.81 (50% × €9.625). Against that, each analysis frees an estimated 11.5 minutes (€11.07, not measured). At Month 12, that is about €8,855 of consultant time a month against €1,027 to €3,850 of correction.

**For comparison:** if Meridian used ChatGPT Business seats instead of the API ($25 per user per month, OpenAI help centre, read December 2026), Month 12 would cost 20 × €23 = **€460 a month** in seats, over 2,000 times the €0.20 of API tokens. Seats are a fixed cost; tokens scale with use.

### What this shows

1. **Tokens never matter.** Even at 3× Month 12 the API bill is under €1 a month. The cost that scales is correction time: 5,000 to 20,000 times the token cost.
2. **The error rate decides the case, not the model price.** At 13.3% the correction cost is about 12% of the value of hours freed; at 50% it is about 43%. Halving the extra second risks (F7) matters more than any price change.
3. **The 50% case probably overstates the cost.** Most of those failures are extra second risks (F7), which a consultant can dismiss faster than 10 minutes. The pilot should time corrections by failure type.
4. **Two conditions before Month 6.** Client data needs the **paid** API tier (Google's terms: free-tier inputs may be read by humans; EEA apps need paid services), at the same price per token. And `gemini-3.1-flash-lite` has a listed shutdown of **7 May 2027**, before Month 12, so Month 12 runs on its replacement (`gemini-3.5-flash-lite`), whose price and error rate I have not measured.

**Assumptions:** growth path; 40 analyses per consultant per month; Run 6 error rates (15 snippets, my expected answers, small sample); 10 minutes per correction for every failure type; 11.5 minutes saved per item (unmeasured, from my Week 4 memo); prices as dated above.


*AI use: I used Claude for the cost arithmetic and the layout. The growth path, the measured figures from my Build and the conclusions are completely mine.*

---

## Team set: Northwind Logistics — AI integration design

*Prepared individually: I had no team for Week 8. For the board round I swapped critiques with Osama Daoud (both forms at the end of this file).*
### Entry ticket

**Scariest constraint:** the custom TMS has no API, only SQL access. The data a client actually asks about (where is my shipment, when does it arrive) lives there, so any design that cannot read the TMS safely does not work.
**First instinct:** read the TMS through a read-only SQL view and let AI draft the routine client answers, with staff approving every message.

### 1. Use case and justification

**Use case:** AI drafts replies to client "where is my shipment?" messages (email and WhatsApp) in the client's own language, using live status from the TMS. A Northwind staff member approves or edits every draft before it is sent.

**Why this one** (Week 4 candidate test):
- **Value:** status questions are frequent and repetitive. I assume 300 a business day at 4 minutes each by hand (assumption), about 20 staff-hours a day.
- **AI-suitable:** turning structured status data into a short message in Dutch, French, German or English is a language task; the facts (status, ETA) come from the TMS, not from the model.
- **Feasible:** it needs one read-only data source, two message channels Northwind already uses, and no change to the TMS.

**Rejected:** customs document checking (a wrong field can mean a fine, too risky for a 3-month first project); carrier recommendation (needs clean historical TMS data I cannot verify in 3 months, and planners would need to trust it before it adds value).

### 2. Five-layer design decisions

**Data layer.** The analyst builds a read-only SQL view on the TMS with only the fields a status reply needs: shipment ID, client ID, status, last location (city), ETA, last update time. It is copied every 15 minutes to a small staging database in an EU region. Prices, contract terms and carrier rates are never in the view, so they cannot reach the AI. The client's preferred language comes from Salesforce (REST API).

**AI model layer.** Connect, not build: a commercial API behind one wrapper function. Start on `gemini-3.1-flash-lite`, paid tier ($0.25 / $1.50 per 1M tokens, AI Pricing Reference, 7 September 2026), the model I measured in my own Build. Budget alternative in the same reference: `gpt-5.6-luna` ($0.20 / $1.20). Prompting only, no fine-tuning. Estimated 700 input and 120 output tokens per reply plus a 30% buffer for non-English text (estimate, not measured), about $0.00046 per draft.

**Integration layer.** A small Python service (EU cloud container) reads new messages from the shared mailbox (Microsoft Graph) and the WhatsApp Business API, looks up the shipment in the staging database, calls the model, and puts the draft in front of staff. The ETA and status are inserted by code from the TMS fields, not written by the model. **Fallback:** if the model or the sync is down, messages arrive in the inbox exactly as today and staff answer by hand from the TMS; the service only adds drafts, it never sits in the path.

**Interface layer.** Drafts appear as a Microsoft Teams approval card (email) and in the WhatsApp Business inbox: approve, edit or reject. At launch nothing reaches a client without a person pressing send, and each draft shows the "as of" time of the TMS data. **Exit rule from full review:** after 3 months, if fewer than 2% of drafts of one message type (for example "delivered, on time") were edited, that type can be sent automatically, with a random 10% still checked by a person; delays, problems and anything else always go to a person (2% and 10% are starting values, not measured). Training: about 40 customer-service staff (assumption), 1.5 hours each.

**Governance layer.** Every message, draft, data snapshot and the staff action (approved, edited, rejected) is logged in the staging database, with a Power BI dashboard on edit rate per message type, rejection rate, token cost and response time. GDPR: no prices or contract terms leave Northwind; only status fields and the client's message go to the model, under a data-processing agreement to be checked before go-live. EU AI Act: I expect limited risk (AI-drafted text, approved by a person, with AI-assisted drafting disclosed to clients); to be verified in Week 10.

**My Build as one component.** My Risk Detector (Prompt v2) tags published disruption news (strikes, border rules, protests; my Set B includes Italian strikes and protests) for the planners' Teams channel, about 20 items a day. It never writes to clients. Its measured failure profile decides that: on Gemini, 10 of 30 answers added a second risk the text did not state (F7) and 2 of 15 snippets had the two risks in the wrong order (F1), so its output is a planner's hint, not a client message. **What feeds it:** published news fed in by the analyst. **Who sees the output first:** a planner. **When it is wrong:** the planner ignores the tag; a missing tag must not be read as "no risk". **When it is down:** planners read the news themselves, as today. **What it stores:** the news text and its tag, in the same log.

### 3. Architecture sketch

```
DATA          TMS (SQL only) ──read-only view, every 15 min──► staging DB (EU)
              Salesforce (client language) · Outlook mailbox · WhatsApp (L)
                    │
INTEGRATION   Python service, EU cloud (€150/month)
                    │   FALLBACK: AI down → staff answer by hand, as today
                    ▼
AI MODEL      gemini-3.1-flash-lite (L)  → drafts the reply (€0.0004 each)
              MY BUILD: Risk Detector (L) → tags disruption news (€0.0002 each)
                    │
                    ▼
INTERFACE     Teams / WhatsApp inbox → 👤 staff approve every reply → client
              (after 3 months: low-edit message types auto-sent, 10% still checked)
              Teams channel          → 👤 planner reads every tag
                    │
GOVERNANCE    Log of every draft + staff decision · Power BI dashboard
              No prices or contracts sent to AI · GDPR check before go-live

(L) = lock-in risk · 👤 = human checkpoint
```

### 4. Cost model (Year 1, must fit €50,000)

| Component (as in the sketch) | Basis | Year 1 |
|---|---|---:|
| AI API: client reply drafts | 300 a day × 250 days = 75,000 × $0.00046 × 0.92 | €32 |
| AI API: my Build (disruption tags) | 20 a day × 250 = 5,000 × $0.0002675 × 0.92 | €1 |
| Integration development | 2 developers at 50% for 13 weeks (494 h) × €55/h (assumption) | €27,170 |
| Data analyst (TMS view, staging, dashboard) | 25% for 13 weeks (124 h) × €45/h (assumption) | €5,580 |
| Infrastructure: EU container + staging DB + log | €150 a month × 12 (assumption) | €1,800 |
| WhatsApp Business API messaging fees | Placeholder: Meta's current rate card not yet checked | €1,000 |
| Training and change management | 40 staff × 1.5 h × €45 + 20 h of documentation × €45 | €3,600 |
| Governance: GDPR/DPA review | External review, 1 day (assumption) | €1,500 |
| Teams, Outlook, Power BI, Salesforce | Already licensed | €0 |
| **Subtotal** | | **€40,683** |
| Contingency (15%) | | €6,102 |
| **Total Year 1** | | **€46,785** (headroom €3,215) |

**Not in the €50,000 (staff hours, not cash):** rewriting drafts that are wrong. Assumed 10% of drafts need a rewrite at 3 minutes and €45 an hour (€2.25 each); not measured, the pilot will measure it. The auto-send rule would reduce review time after Month 3, but I do not count that saving until the edit rates are measured.

**Scale projection** (21 business days a month, €0.000423 per draft)

| | Drafts a day | Monthly token cost | Monthly total incl. infrastructure, WhatsApp and rewrites |
|---|---:|---:|---:|
| Month 1 (launch) | 100 | €0.89 | €150 + €83 + €472.50 = **€706** |
| Month 6 | 300 | €2.67 | €150 + €83 + €1,417.50 = **€1,653** |
| Month 12 | 450 | €4.00 | €150 + €83 + €2,126.25 = **€2,363** |
| Month 12 × 3 | 1,350 | €12.00 | €150 + €83 + €6,378.75 = **€6,624** |

### 5. Defense preparation: five board questions

1. **"Why not Salesforce Einstein or Microsoft Copilot?"** Neither can read the TMS, which has no API: Einstein sees Salesforce and Copilot sees the mailbox, but the shipment status lives in an 8-year-old SQL database. We still use Microsoft 365 as the interface (Teams, Outlook), so staff learn nothing new. The part we build is the read-only TMS view and one small service, €32,750 of internal time.
2. **"What does this cost at scale? What happens at 3×?"** Tokens go from €4.00 to €12.00 a month; infrastructure stays €150. The number that grows is staff rewrite time, €2,126 to €6,379 a month at an assumed 10% rewrite rate. So the board should watch the rewrite rate on the dashboard, not the API bill.
3. **"What if the AI provider changes pricing or shuts down?"** The model sits behind one wrapper function, so switching to `gpt-5.6-luna` ($0.20 / $1.20, same price reference) changes one setting. In my own Build a full switch and re-test took about 4 hours. gemini-3.1-flash-lite has a listed shutdown of 7 May 2027, about 2 months after go-live (around March 2027), so the replacement is tested on the same message set before then.
4. **"How does it handle Dutch, French and German? What's the accuracy difference?"** The client's language comes from Salesforce and the reply is drafted in it. I have not measured the accuracy difference, so before go-live we test 50 real messages per language, each twice, with the expected answer written first, exactly as I tested my own Build. The cost model already has a 30% token buffer for non-English text (in Week 1, an Urdu text cost 91% more tokens than English).
5. **"What's the risk we're not seeing?"** A wrong ETA sent to a client. In my Build the model added words that were not in the text ("binding", "strict"), and a hurried reviewer will not spot a plausible ETA. So the ETA and status are inserted by code from the TMS, never written by the model, and every draft shows the "as of" time of the data. The second risk is that approval becomes a reflex click; the dashboard tracks edit rates per message type, and only types with fewer than 2% edits over 3 months may move to auto-send with a 10% sample check. A stale or broken sync is handled by the fallback, because the service never blocks a message.

**Bonus: €100K or €25K?** With €100K: add customs document checking as a second use case, with its own test set. With €25K: email only (no WhatsApp), Dutch and French first, and one developer, which keeps the core of the design.

*AI use: I used Claude (Anthropic) as an assistant for drafting the design, the sketch and the cost arithmetic. The scariest constraint, the choice of use case and the final decisions are mine.*


---

## Critique received (board round)

**Reviewer:** Osama Daoud · **Design reviewed:** Subhan Naeem, Northwind Logistics · **Date:** 9 December 2026

**Board questions**
1. **Why not built-in?** You say Einstein and Copilot can't read the TMS (no API, SQL only), but your own design reads the TMS through SQL. Power Automate / Copilot Studio has a standard SQL connector and Northwind already pays for Microsoft 365. Why not connect Copilot Studio to the same read-only SQL view and skip the custom Python service? Also not considered: a proactive status update or tracking link, so the "where is my shipment?" questions never come in.
   → *Answer in the design:* partly. It rejects Einstein/Copilot because there is no API, but does not consider the SQL connector or removing the questions at the source.
2. **What if?** A client sends a shipment ID that belongs to another client, by mistake or on purpose, or hides an instruction in a WhatsApp message. Does the service check that the sender owns the shipment before it looks up the status?
   → *Answer in the design:* not answered. Staff approval only catches it if staff notice, and after 3 months low-edit message types may be auto-sent. Then one client's shipment status can go to another client: a GDPR data leak.
3. **Show me the number:** "about 20 staff-hours a day" saved (300 × 4 min). This does not subtract the time staff still spend reading and approving every draft. At about 1 minute per message, the saving is closer to 15 hours a day. The 4 minutes is also an assumption, not measured.
   → *Answer in the design:* partly. It counts rewrite time for wrong drafts (10% × €2.25), not approval time on the other 90%.

| Criterion | Score | Notes |
|---|:---:|---|
| Architecture clarity | 4 | Clear five layers, read-only status-only view, ETA inserted by code (smart), manual fallback. Missing: the sender-to-shipment check and how long logs with client messages are kept. |
| Cost model | 3 | The arithmetic checks out (€40,683 + 15% = €46,785). The figure that does not hold is the €3,215 headroom: developers stop after 13 weeks with no maintenance budget for the 9 months after go-live, and gemini-3.1-flash-lite shuts down on 7 May 2027, about 2 months after go-live, so a migration and re-test of 4 languages is certain in Year 1 and not budgeted. WhatsApp fees are still a placeholder. |
| Defense | 4 | Answers all five board questions with numbers. Weak spot: NL/FR/DE accuracy not measured yet, and that is the core of the use case. |
| Lock-in awareness | 4 | Wrapper function, backup model with price, shutdown date known, 4-hour switch test. But no exit plan for WhatsApp Business API and Microsoft Graph, and the switch test was on your own tool, not this system. |
| Feasibility | 4 | Realistic for 2 developers at 50% in 13 weeks. Risk: WhatsApp Business API approval can take weeks, and 200 test messages must be done before go-live. |
| **Overall** | **Conditional** | Approve if (1) maintenance and the model migration before 7 May 2027 are budgeted, (2) the sender-owns-shipment check is built and auto-send stays off until it is tested, (3) NL/FR/DE accuracy is measured and the value claim subtracts approval time. |

---

## Critique given (board round)

**Reviewer:** Subhan Naeem · **Design reviewed:** Osama Daoud, Northwind Logistics · **Date:** 10 December 2026

**Board questions**
1. **Why not built-in?** Northwind already uses WhatsApp Business for real-time client updates, and it has an API. Clients who ask "where is my shipment?" on WhatsApp are not covered by your design, which only reads email. Why not reuse that existing channel, so the AI handles both instead of leaving part of the volume manual?
   → *Answer in the design:* not considered. WhatsApp is not mentioned in the use case, the sketch or the cost model.
2. **What if?** A client quotes a shipment number that belongs to another client, by mistake or on purpose. Your flow goes "find shipment number → status → draft" without checking that the sender's client account owns that shipment. If the employee skims the draft, one client's status and ETA go to another client: a GDPR data leak.
   → *Answer in the design:* not answered. The risk answer covers wrong dates, a stale TMS copy and prompt manipulation, but not a correct answer sent to the wrong client.
3. **Show me the number:** "Tools (Power Automate, Azure database + hosting) €180 a month", with Power Automate described as already licensed. The flow reads the TMS copy through SQL, and Microsoft lists the SQL Server connector as a Premium connector; Microsoft 365 plans only include standard connectors. So the flow needs Power Automate Premium (per user) or a Process licence (per flow), which is not in the cost model. What does that add per month, and does the €24,400 headroom still hold?
   → *Answer in the design:* not addressed.

| Criterion | Score | Notes |
|---|:---:|---|
| Architecture clarity | 4 | Clear five layers, read-only TMS copy, client names coded before the AI, manual fallback, and the Build placed as the "read the email" step with an honest limit (skimmed confident answers). Missing: a sender-owns-shipment check and a mitigation for the prompt manipulation it names. |
| Cost model | 3 | The arithmetic is consistent (Month 12: 18,900 emails, €7,472; manual €41,580). Three figures do not hold: the Premium Power Automate licence is missing; tokens are priced on Gemini 3.5 Flash-Lite while the sketch uses Azure OpenAI EU or Mistral; and "developers €16,000" has no basis (hours × rate) although it creates most of the headroom. |
| Defense | 3 | Every answer has a figure. But the Copilot answer ("cannot see the TMS") is weakened by the design's own SQL copy, which a Microsoft connector could also read, and the risk answer names prompt manipulation without a control. |
| Lock-in awareness | 3 | Lock-in markers on the model, integration and data, and a plain-text prompt makes the model switch easy. But the flow logic lives in Power Automate (the OmniRetail pattern: workflows in a vendor's builder), and there is no exit plan for it; re-testing on 20 emails is thin for four languages. |
| Feasibility | 4 | Realistic: reuses Outlook and Power Automate, one small custom piece, email only. Risk: the name-coding step must handle signatures and addresses in free text, which takes testing time. |
| **Overall** | **Conditional** | Approve if (1) the Premium Power Automate licence is costed and the headroom recalculated, (2) a sender-owns-shipment check is added before any status lookup, (3) tokens are priced on the model actually chosen, and (4) WhatsApp is either included or its exclusion justified. |

*AI use: Claude (Anthropic) checked the arithmetic and Microsoft's licensing page for the SQL Server connector. The questions, scores and verdict are mine.*
