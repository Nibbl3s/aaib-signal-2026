---
week: 10
title: "Evidence - Lab B: Compliance Runway Plan for My Beat System"
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Regulatory reasoning"
date: 2026-12-07
---

# Compliance Runway Plan: AI-Assisted Sanctions Screening at an Antwerp Importer

**The beat system:** the architecture from my Signal posts 8 and 9. A ~150-employee Antwerp importer of Chinese electronic components receives supplier invoices by email; Claude Sonnet 5.5 proposes five fields (supplier, origin, HS code, value, warning flag); a bought service matches names against the EU sanctions list; rules route each invoice, the strictest route wins; an analyst decides every one. My Build is the AI step inside it. Full reasoning: [my Build classified](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/my-build-classified.md) and the [regulatory impact assessment](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/regulatory-impact-assessment.md).

## The runway

| Lab B question | My answer |
|---|---|
| **Tier, with the step and Annex reference that settled it** | **Low risk.** Step 1 out: it reads invoices and company names, not people's behaviour, faces or emotions. Step 2 out: Annex III points 6 (law enforcement) and 7 (migration and border control) cover systems used "by or on behalf of" public authorities, and the importer screens its own suppliers for itself; point 5(b) covers the creditworthiness of natural persons, not suppliers. Step 3 out: no regulated product. **Step 4 settles it:** it processes some personal data (directors and sole traders on invoices), so low risk. Back-up: even if step 2 flipped, Art. 6(3) excludes a system that only prepares a person's decision and does not profile people |
| **Which Week 9 findings change the answer or the priorities** | None changes the tier. **CW-1, the rubber stamp, changes the GDPR answer:** if the analyst stops reading, the machine is really deciding, Article 22 applies to suppliers who are natural persons, and the tool stops being a preparatory task. So I fix it first, with a deliberate confirmation (€2,441 a year, already in my capstone memo). **PI-2's strictest-of rule** comes second, because it keeps the AI from ever clearing an invoice alone, which is what keeps it preparatory. **DL-1**, invoice data to Anthropic, is a check before the pilot, not a redesign: the processing agreement applies automatically under Anthropic's Commercial Terms, but the EU transfer and a retention period still have to be checked |
| **Obligations, each with its date and source** | See the table below |
| **Honest start date** | **Two dates.** The GDPR work starts before the first pilot invoice, because it applies now: the legitimate interest assessment, the impact assessment and the privacy notice take about 3 weeks (est.). The "as if high-risk" classification file, which the practitioner advised, is finished **by June 2027**: 6 months before 2 December 2027, so that if Annex III ever changes, the hardest part is already done |
| **Rough cost, line by line** | **€3,120–€3,720 in year 1 (est.)**; see the cost table below |
| **One named uncertainty** | See below |

## Obligations and dates

| Date | Obligation | Applies to this system? | Source |
|---|---|---|---|
| 2 Feb 2025 | AI literacy (Art. 4); since 27 Jul 2026 softened to "take measures to support" it | **Yes**: the 2-hour analyst training | Regulation (EU) 2024/1689, Art. 4, as amended by Regulation (EU) 2026/1744 |
| 2 Feb 2025 | Prohibited practices (Art. 5) | No: none triggered | Regulation (EU) 2024/1689, Art. 5 |
| 2 Aug 2025 | General-purpose model duties | Anthropic's, not the importer's | Regulation (EU) 2024/1689, Chapter V |
| 2 Aug 2026 | Authorities' full enforcement powers | In force | Regulation (EU) 2026/1744 |
| 2 Dec 2026 | New bans on AI-generated non-consensual intimate imagery and child sexual abuse material; end of the transparency grace period | No: no generated content for the public | European Commission, 2 Dec 2026 |
| **2 Dec 2027** | Annex III high-risk duties | Only if reclassified | Regulation (EU) 2026/1744, amending Art. 113 |
| Now | GDPR: lawful basis, information, impact assessment, Art. 22 | **Yes**, from the first invoice | Regulation (EU) 2016/679 |
| Now | Sanctions (no funds to listed persons) and customs (declarant liable for accuracy) | **Yes**: the reason the system exists | Council Regulation (EU) No 269/2014, Art. 2; Union Customs Code, Art. 15(2) |

Dates checked on EUR-Lex on 16 November 2026 and against the Commission's page on 7 December 2026. **Enforcement so far:** as of 7 December 2026 I found no published AI Act fine decision by the Commission; trade press reports fines of about €47 million in August 2026, but the reports contradict each other and name no companies, so I treat them as unconfirmed. For this system the live penalty risk is the GDPR (up to €20 million or 4% of turnover, Art. 83(5)), not the AI Act.

## Cost, line by line (year 1)

| Category (course) | What it is here | Formula | € |
|---|---|---|---:|
| Assessment | Legitimate interest assessment; impact assessment (Art. 35); yearly classification review | (4 h × €45 + 2 h × €150) + (8 h × €45 + 4 h × €150) + 2 h × €45 | 1,530 |
| Documentation | Classification file "as if high-risk"; privacy notice update | 16 h × €45 + 2 h × €45 | 810 |
| Oversight design | AI literacy training for the two analysts. The deliberate confirmation runs at €2,441 a year in the memo's running costs, not here | 2 × 2 h × €45 | 180 |
| Data audit | No training data, so nothing to audit. The data-flow check (processing agreement, EU transfer, retention) sits in the Week 9 security budget | – | 0 |
| Legal review | Outside counsel confirms the class before go-live | 4–8 h × €150 (est.) | 600–1,200 |
| **Total** | | | **3,120–3,720** |

Rates: staff €45/hr (ERI €51,547 × 1.4 ÷ 1,600); legal €150/hr (est.). **If the system were high-risk:** the course's worked example puts compliance at €95,000–€240,000, more than the €81,000 a year the manual check costs today, and the end of the business case. That gap is why step 2 matters.

## One named uncertainty

**Nobody has ruled yet whether a private company that screens because sanctions law forces it counts as acting "on behalf of" an authority.** If it does, step 2 flips and my tool is high-risk under Annex III point 6. **How I plan around it:** outside counsel confirms the class before go-live (already in the €3,120–€3,720), and the AI stays a preparatory task (strictest-of rule, deliberate confirmation), so the Art. 6(3) exception still holds even if step 2 flips.

## Sources

- Regulation (EU) 2024/1689 (AI Act), as amended by [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng), checked 16 Nov 2026
- European Commission, [EU ban on AI 'nudification' apps starts to apply](https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply), checked 7 Dec 2026
- European Commission, [The enforcement framework of the AI Act](https://digital-strategy.ec.europa.eu/en/policies/enforcement-ai-act), checked 7 Dec 2026
- GDPR (Regulation (EU) 2016/679), Art. 6, 13, 14, 22, 35, 83
- My [capstone memo draft](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-12/capstone-memo-draft.md), revision 2 (23 Nov 2026), for the €2,441 and the €81,000

---

*AI disclosure: the choice of what to fix first, the two start dates and the named uncertainty are mine, picked in class on 7 December from options Claude laid out. Claude regrouped my RIA costs into the course categories, checked the dates and the enforcement status online, and structured this file. Estimates marked (est.) are mine.*
