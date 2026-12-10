---
week: 8
title: "Evidence - Critique Received: The Other Team's Review of Our Northwind Design"
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Design defense"
date: 2026-12-07
---

# Critique Received: Our Northwind Design, Reviewed by the Other Team

*Received 7 December 2026 by email from a classmate in the other team of our board round (Activity 5, 23 November), after the teacher moved the deadline. She based it on our board presentation (9 slides) and defense pack (16 pages, submitted on Canvas); the same figures are in my [individual Northwind design](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-08/northwind-design.md). She wrote it with a Claude skill built on Weeks 1–8 and reran our arithmetic. The original stays off the public repo. The responses below are our team's.*

## Her verdict and scores

**Verdict: Conditional.** Go live only after month 1 has measured, on 200 real Northwind documents, today's typing error rate, the error rate after review and the check time, and after a "missed errors" line is added to the value case.

| Criterion | Her score | Her main point |
|---|:---:|---|
| Architecture clarity | 4 | Staging table, [H], (L), manual route and three SQL accounts clear; SAP, Salesforce and Power BI are listed under Data but have no boxes or arrows |
| Cost model | 4 | Formulas, sources, month 1 and 3× present; but a full year of value in year 1, and no hours for the SAP/Salesforce lookups and Power BI |
| Defense quality | 4 | Every answer has a figure; "why not built-in" skips Microsoft's Power Platform; the biggest risk is named but not priced |
| Lock-in awareness | 4 | (L), price ×2 (€982), local test, costed exit; but €1,258 is the exit cost of my Build, not of this system |
| Feasibility | 4 | 260 h (about 130 h per developer) plausible; no hours for the lookups, the dashboard or the Teams alert |

## Her top 3 holes, and our response

| # | Her finding | We checked | Our response |
|---|---|---|---|
| 1 | **Missed errors are not in the value case.** The €49,950 correction cost assumes every wrong draft is fixed, but our own probe says a quick check catches 47% | 75,000 × 22.2% × 53% = 8,825 orders a year with a wrong field; × €7.50 (0.5% damage × €1,500, both est.) = **€66,184**; at an 80% catch rate **€24,975**. Correct | **Accepted.** It is the largest line we left out: at a quick check it would take the €90,675 down to about €24,500. We never measured today's typing error rate, so we cannot say whether data quality gets better or worse. Fix: month 1 measures the baseline (credit notes, corrections in the TMS), and the value case gets a line: documents × AI error rate × (1 − catch rate) × damage per error |
| 2 | **77.8% comes from a different job** (invoices, 5 fields, English, French, Chinese); "2 of 2" per language is an anecdote; the monthly re-test reuses the same 100 documents | Correct on all three. On the stop rule: with n = 100 and a true rate of 77.8%, a month below 70% happens by chance in 2.6% of months, about 27% of years (binomial; she estimated 3% and 31%) | **Accepted.** The 200-document set becomes the go/no-go gate, with the threshold written and committed before it is run: at least 77.8% overall and no language more than 10 points below the others (our existing language rule). The re-test uses a fresh sample of last month's corrected documents. Back to manual after **two** months in a row below 70%, which by chance happens about 0.7% of years (11 × 0.026², est.) |
| 3 | **Year 1 value and payback are overstated, and it is capacity, not cash** | 9 live months: €90,675 × 9 ÷ 12 = **€68,006**; payback 3.5 months from go-live = about **6.5 months from approval**; €140,625 ÷ €45 = 3,125 h ÷ 1,600 h = **about 2 FTE**. Correct | **Accepted.** Year 1 is shown with 9 live months, payback from approval. The hours are capacity: in our own month-12 scenario the volume grows from 300 to 450 documents a day, which by hand would need about 2,500 extra hours a year (150 × 250 × 4 min, est.); the freed time absorbs that growth without hiring. Slide 1 labels its four estimates (€1,500 per order, 2 documents per order, 4 min typing, 1.5 min checking) |

## Her three board questions, and our answers

| # | Type | Her question | Our answer |
|---|---|---|---|
| 1 | Alternative not considered | Why not Power Automate with AI Builder, a SharePoint approval and a SQL connector, in tools IT already manages? | **A fair gap: we did not consider it.** It could replace our own Azure Functions code and reduce team lock-in, but it adds Microsoft lock-in, and we have not priced AI Builder or tested it on order documents. We would test it in month 1 on the same 200 documents before building our own code |
| 2 | What if | What if reviewers only check quickly? Corrections per person only show the errors people find | **No good answer yet.** Wrong orders nobody corrected show up later as credit notes or client complaints. Fix: the analyst re-checks a random sample of *approved* orders each month, not only the corrected ones, and that miss rate goes into the value case (hole 1) |
| 3 | Show me the number | What is today's typing error rate? | **We do not have it.** It is the first thing month 1 measures; if it is lower than the 11.8% that would still slip through after a quick check, the design makes the TMS data worse and does not go live as it stands |

## Her other challenges, week by week

| Week | Her challenge | Our response |
|---|---|---|
| W1 | 2,000 input tokens is tight for a multi-page packing list | Accepted; the 3.2× scenario (about €1,550 a year) covers it, and the 200-document set measures it |
| W3 | A simpler alternative is missing: a structured order form or EDI for the biggest clients, without AI | Accepted; not considered. To check with Northwind which share of orders the biggest clients send |
| W4 | The careful extra minute above €2,000 is not in the value | Accepted: every 10% of documents that gets it costs 75,000 × 10% × 1 min × €0.75 = **€5,625 a year** |
| W6 | "Cost at scale" leaves out checking time; and why Claude, if Gemini scored 83.3%? | Checking time accepted: at 300 documents a day all-in is 6,300 × 1.5 min × €0.75 + €4,588 = **€11,676 a month**, not €4,588. **Gemini disputed:** 83.3% (20/24) and 77.8% come from different test sets. On the same set Claude scored 22/24 and Gemini 20/24, and Gemini over-flags partial matches ([Week 6 two providers](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-06/two-providers.md)). Our design file put the two figures side by side without saying so, which invited the comparison |
| W7 | "Gemini 3 Flash" may be outdated as exit target; €1,258 is the Build's exit cost, not this system's (re-validating 200 documents alone is €900); custom code by 2 developers is team lock-in | Accepted. The exit cost for this system is at least €1,258 + €900 (est.); the exit target is checked against Google's model list before it is relied on; team lock-in goes on the (L) list |
| W8 | "DPA with EU safeguards" does not mean processing in the EU; retention not set; does the whole order mailbox go to the model? | Accepted. Only emails with an order document go to the model (a rule before the call); EU processing and the retention period are conditions before go-live |
| Cross-cutting | Tracking corrections per person is staff monitoring (HR and works council); the €540 re-test review is paid from contingency, which is for overruns | Accepted, both. The weekly per-person view is checked with HR and the works council before go-live, or reported per team instead; the €540 becomes its own cost line |
| Architecture, feasibility | SAP, Salesforce and Power BI have no boxes, arrows or hours | Accepted; the hours come out of the €2,943 developer contingency (about 47 h) or are added as a line |

## What changes, and what does not

The board approved our design on 23 November, so the design files stay as they were defended. If we built it, five things would change: a missed-errors line in the value case, the 200-document set as the go/no-go gate with a written threshold, year 1 with 9 live months and the saving shown as capacity, today's error rate as the first month-1 measurement, and the per-person dashboard checked with HR and the works council. Her verdict follows from her scores, and we agree with it: conditional, not yes.

---

*AI disclosure: the critique was written by a classmate with the help of a Claude skill. I used Claude to compare her points with our files, rerun her arithmetic and the binomial odds, and structure this table; the responses, which points we accept and the one we dispute, are our team's.*
