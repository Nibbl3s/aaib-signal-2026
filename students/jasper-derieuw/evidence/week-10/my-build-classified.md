---
week: 10
title: "Evidence - My Build Classified Under the EU AI Act and the GDPR"
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Regulatory reasoning"
date: 2026-10-14
---

# My Build Under the AI Act and the GDPR

**The system:** my [Week 8 design](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-08/architecture.md). A Belgian importer uses Claude Sonnet 5.5 to read supplier invoices and pre-fill four fields plus a warning flag. A bought service matches supplier names against the EU sanctions list, rules route risky invoices to an analyst, and an analyst checks every invoice. The AI never clears a supplier on its own.

**Sources:** Regulation (EU) 2024/1689 (AI Act), Annex III as published on [artificialintelligenceact.eu](https://artificialintelligenceact.eu/annex/3/) (read 14 Oct 2026); dates as amended by the Digital Omnibus, Regulation (EU) 2026/1744 (published 24 July 2026), checked against the Official Journal text on [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) on 16 Nov 2026; GDPR (Regulation (EU) 2016/679).

## 1. EU AI Act: the decision tree, step by step

| Step | Question | Answer for my tool | Result |
|---|---|---|---|
| 0 | What is it, in the Act's language? | An AI system (Art. 3(1)) built on a general-purpose AI model (Claude Sonnet 5.5, provided by Anthropic). The importer builds it for its own use, so it is both the provider and the deployer of this small system (Art. 3(3) and 3(4)). Anthropic carries the general-purpose model duties, not the importer. | – |
| 1 | Prohibited (Art. 5)? | No. It assesses companies and invoices, not people's social behaviour, personality or emotions. No biometrics, no manipulation, no exploitation of vulnerable groups. | Go to step 2 |
| 2 | Annex III? | Checked point by point. **1 Biometrics:** no biometric data. **2 Critical infrastructure:** not a safety component of digital infrastructure, traffic, water, gas or electricity. **3 Education, 4 Employment:** no. **5 Essential services:** it does not assess any person's creditworthiness (5b) or insurance (5c). **6 Law enforcement** and **7 Migration and border control:** both apply only to systems used "by or on behalf of" law enforcement or competent public authorities. Sanctions screening sounds like enforcement, but the importer is a private company screening its own suppliers, not acting for customs or police. **8 Justice:** no. | Go to step 3 |
| 3 | Safety component of a regulated product (Annex I)? | No. It screens invoices; it is not part of any machine, vehicle, medical device or toy. | Go to step 4 |
| 4 | Does it interact with people, generate content or process personal data? | It does not talk to the public: only two trained analysts see its output. It does process some personal data (see Section 2). | **Low risk** (it processes some personal data) |

**My tier: low risk.** On 14 October I wrote "minimal risk", although my own step 4 answer was yes (it processes some personal data); I corrected it in class on 7 December. In practice nothing changes: no Art. 50 case applies, and the remaining AI Act duty is AI literacy. The reasoning that matters is step 2. The tool's purpose (helping stop payments to sanctioned parties) is close to law enforcement, but Annex III points 6 and 7 are scoped to public authorities, and the importer is not one.

**Obligations that still apply:**
- **AI literacy (Art. 4):** in force since 2 February 2025, and softened by the Digital Omnibus (Regulation (EU) 2026/1744, OJ 24 July 2026): deployers must "take measures to support the development of AI literacy" of their staff, without having to guarantee any specific level. The 2-hour analyst training covers it.
- **Transparency (Art. 50):** does not apply. There is no chatbot and no AI-generated content for the public, and the analysts know they are reading AI output.

**What would change the tier:**
- The Commission adds a trade or sanctions category to Annex III (it can amend Annex III by delegated act).
- The tool is offered as a service to customs authorities: point 7 could then apply.
- The tool is used to score natural persons, for example individual sole traders, in a way that decides their access to essential services.

**Re-walked in class, 7 December 2026, in my own words:**
- *Step 1:* "My tool is not banned because it looks at supplier invoices and company names in incoming emails, not at people's behaviour, faces or emotions. It does none of the banned things: no social scoring, emotion recognition, biometrics, manipulation, crime prediction or deepfakes."
- *Step 2:* "Sanctions screening sounds like law enforcement, but point 6 only covers systems used by or on behalf of the police, customs or other public authorities. My importer is a private company screening its own suppliers for itself, not for customs, so point 6 does not apply. That makes it not high-risk, but it does not make it free of rules."
- *Steps 3 and 4:* not part of any regulated product; its output is only seen by the importer's own analysts, so it lands at step 4 as low risk.
- *Pair stress-test (Step D), 7 December, with a classmate.* One way only: he reviewed my reasoning, but his own classification was not finished, so I could not review his.
  - **His verdict:** the reasoning holds, and he agreed with low risk.
  - **His challenge:** "low risk, but still a risk", because invoice data can be leaked, hacked or stolen. **My answer:** that risk is real, but it is a security and GDPR risk, not an AI Act class. It sits in my Week 9 review (DL-1, invoice data to Anthropic) and in the processing-agreement check. It is the same mix-up I made on scenario 9.
  - **The flip he finds most likely:** invoices get approved before the analyst really reads them. That is my Week 9 top risk (CW-1, the rubber stamp). The AI would then in effect clear invoices, Article 22 would apply, and the tool would stop being a preparatory task. It confirms the deliberate confirmation as my first fix.
- *My beat system, first guess (Step E):* "My beat is low risk because we don't let AI go rogue: it is a minimal procedure to help cut time and save time for what matters." That is a reason about oversight, not about the tree; the tree is walked properly in my [Lab B runway plan](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/lab-b-runway-plan.md).

## 2. GDPR, separately

| Question | Answer |
|---|---|
| Does it process personal data? | **Yes, sometimes.** Most suppliers are companies, which the GDPR does not protect (Recital 14). But invoices can name directors, owners or sole traders, and EU sanctions lists include natural persons. |
| Lawful basis | **Legitimate interest (Art. 6(1)(f))**, documented in a legitimate interest assessment: the importer must not make funds available to listed persons (for example Council Regulation (EU) No 269/2014, Art. 2), and screening is how it avoids that. Legal obligation (Art. 6(1)(c)) is arguable, but the sanctions regulations forbid the payment; they do not order this particular screening. Open question for a DPO. |
| Does it make or support a decision about a person? | It supports one: whether to pay a supplier. Where the supplier is a natural person, blocking a payment has a significant effect on them. |
| Article 22 in play? | **No, as long as the human check is real.** The decision is taken by an analyst (H1 or H2), not solely by the system. But a rubber-stamp check is not real human involvement (Article 29 Working Party guidelines on automated decision-making, endorsed by the EDPB). My Week 9 top risk, the rubber-stamp H1 (CW-1), is therefore also my GDPR risk: if H1 becomes a stamp, Article 22 applies. In my words (7 Dec): "If the analyst becomes a rubber stamp who approves without reading, the machine is really deciding, and Article 22 applies to suppliers who are natural persons, such as sole traders." |
| Data subject rights | **Information (Art. 13/14):** suppliers' privacy notice should mention the screening. **Access:** the raw answers are logged per invoice, so they can be found. **Erasure:** no model is trained on the data, so there is nothing to "un-learn". Deletion follows a retention period I have not set yet (Week 9, DL-3). **Objection:** possible under legitimate interest, but sanctions compliance will usually override it. |
| Data protection impact assessment | Advisable (est.): automated matching of people against sanctions lists can have serious effects. To confirm with a DPO. |
| Where do my test inputs live, and are they anonymised? | In the public repo (`build/`). **Checked on 14 Oct 2026: no personal data.** All 35 inputs (12 own, 8 practitioner-pattern, 10 from Janis's set, 5 attacks) name companies only, such as sanctioned banks, Huawei, Alibaba, "Supplier 1–8" and a forwarding company, or contain no supplier at all. No names of people, addresses or contact details. **Re-checked on 7 Dec 2026:** the same 35 inputs, unchanged since 14 October, still no personal data. If real invoices arrive from my accounts-payable contact, they stay in private/ until anonymised, because real invoices can name people. |

## 3. Timeline and runway

| Date | What applies to this tool | Status |
|---|---|---|
| 2 Feb 2025 | Prohibitions (not triggered); AI literacy | In force |
| 2 Aug 2025 | General-purpose model duties, for Anthropic, not the importer | In force |
| 2 Aug 2026 | Authorities' full enforcement powers | In force |
| 2 Dec 2026 | Two new prohibitions (Art. 5(1)(ba) and (bb): AI-generated non-consensual intimate imagery and child sexual abuse material) and the end of the Art. 50(2) marking grace period for generative systems; neither concerns this tool | No action |
| 2 Dec 2027 | Annex III high-risk duties: only if the tool were reclassified | Watch |
| GDPR | Applies now, fully | Act now |

**What the importer should do now:** run the AI literacy training, write the legitimate interest assessment, do the impact assessment, check that Anthropic's processing agreement, which applies automatically under its Commercial Terms, covers the EU transfer, and set a retention period, update the suppliers' privacy notice, and review the classification once a year.

## 4. Compliance cost (year 1): first estimate, 14 October (replaced on 16 November, see below)

| Item | Formula | € |
|---|---|---:|
| AI literacy, beyond the Week 8 tool training | 2 analysts × 2 h × €45 | 180 |
| Legitimate interest assessment | 4 h × €45 + 2 h legal × €150 (est.) | 480 |
| Impact assessment | 8 h × €45 + 4 h legal × €150 (est.) | 960 |
| Privacy notice update | 2 h × €45 | 90 |
| Yearly classification review | 2 h × €45 | 90 |
| Check of the processing agreement and retention period | Already counted in the Week 9 mitigations (€690) | 0 |
| **Total** | | **1,800** |

On 14 October, together with the Week 9 security work (€4,947 after the [advisory memo](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-09/advisory-memo.md)), this raised my year-1 system cost estimate from €37,329 to €39,207 (est.). Both figures are now superseded: the capstone memo (revision 2, 23 November) puts year 1 all-in, including the analysts' time, at €86,168–€104,750. For scale: if the tool were high-risk, the course's worked example puts compliance at €95,000–€240,000. Getting step 2 right is worth more than any other line in this file.

**Updated 16 November:** after asking how classification is done in practice, my [regulatory impact assessment](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/regulatory-impact-assessment.md) adds a classification file "as if high-risk" and outside counsel: **€3,120–€3,720 in year 1 (est.)**, which replaces the €1,800 above.

---

*AI disclosure: I used Claude to read the Annex III text with me, structure the decision tree and check the arithmetic; the classification, the lawful-basis choice, the in-class answers of 7 December and the estimates marked (est.) are mine. Claude pointed out that my step 4 answer contradicted "minimal risk".*
