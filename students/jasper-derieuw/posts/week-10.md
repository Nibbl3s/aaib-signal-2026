---
week: 10
title: "My Sanctions Screening System Is Low Risk Under the AI Act. That Was the Easy Part."
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Regulatory reasoning"
date: 2026-12-07
verdict: "Low risk on paper; document it as if it were high-risk"
stamp: "AI ACT: LOW RISK · GDPR: APPLIES NOW"
kpis: "Low | AI Act risk class of my beat system ; €3,120–€3,720 | compliance cost, year 1 (est.) ; €95k–€240k | the cost if it were high-risk"
takeaways: "Read who an Annex III point applies to, not only what it covers ; In sanctions screening the obligations that bite come from sanctions, customs and data protection law ; In practice, doubt pushes a system up a risk class, not down"
---

# My Sanctions Screening System Is Low Risk Under the AI Act. That Was the Easy Part.

Sanctions screening sounds like law enforcement, and law enforcement is high-risk under the EU AI Act. If my system landed in that box, compliance would cost more than the manual process it replaces. So I walked the tree.

## The use case

This is the system I designed in post 8 and attacked in post 9. An Antwerp importer of Chinese electronic components screens about 1,500 supplier invoices a month against the EU sanctions list. Claude Sonnet 5.5 proposes five fields (supplier, origin, HS code, value, a warning flag), a bought service matches names, rules route each invoice, and an analyst decides every one. It is not hypothetical: a trade-compliance specialist at a large international company told me they classify exactly this kind of AI tool before it touches customs or sanctions.

## The classification

**Step 1, prohibited practices (Art. 5):** it assesses suppliers and invoices, not people's behaviour: no social scoring, biometrics, emotion recognition or manipulation. The bans added on 2 December 2026 cover AI-generated intimate imagery and child abuse material. Out.

**Step 2, Annex III:** this is where it nearly lands. Point 6 (law enforcement) and point 7 (border control) sound like customs work, but both cover systems used "by or on behalf of" public authorities. An importer screening its own suppliers is neither. Point 5(b), creditworthiness, covers natural persons, not suppliers. Out. Even if I were wrong, Article 6(3) excludes a system that only prepares a person's decision.

**Step 3, Annex I:** an invoice reader is not a safety component of a machine, vehicle or medical device. Out.

**Step 4:** it processes some personal data, because invoices name directors and sole traders. **Result: low risk.** I first wrote "minimal" and corrected it in class: my own step 4 answer was yes. Transparency (Art. 50) does not apply in practice: only two analysts see the output, and they know it is AI. The one AI Act duty left is AI literacy (Art. 4). The step that decided everything was reading who an Annex III point applies to, not only what it covers.

## The GDPR overlap, and what Week 9 changes

My lawful basis is legitimate interest (Art. 6(1)(f)): sanctions law forbids paying a listed person but does not prescribe how to screen. Suppliers must be told (Art. 13/14), and an impact assessment is advisable. Invoice data goes to Anthropic under a processing agreement that applies automatically; the EU transfer and a retention period still need checking. Article 22 stays out only while the human check is real, which links to my top Week 9 risk: if analysts rubber-stamp the AI, the machine decides, Article 22 applies, and the tool stops being preparatory. So the deliberate confirmation (€2,441 a year) is my first compliance fix, not only a security fix.

## Timeline and cost

GDPR, sanctions and customs law apply now, so that work starts before the first pilot invoice. Annex III duties start on 2 December 2027 (Regulation (EU) 2026/1744), a date that already moved once. A trade-compliance specialist told me that when it is unclear, "we design and document it as if it were high-risk until the classification is confirmed"; Voka has not answered in 54 days. So the file is ready by June 2027 and counsel confirms the class before go-live: €3,120–€3,720 in year 1 (est.), against €95,000–€240,000 if it were high-risk. On 7 December I found no published AI Act fine decision; reports of €47 million in August are unconfirmed.

## The insight

In my beat, the AI Act is the easy part. The obligations that bite come from sanctions, customs and data protection law, which hold the importer liable whatever the model says. The gap is in practice: large companies classify with lawyers, while a 150-person importer classifies with whoever builds the tool.

---

*AI disclosure: the classification, the recommendation and the estimates marked (est.) are mine; I asked both organisations myself and quote the reply as received. I used Claude to read the Official Journal text with me, check the enforcement status online, structure this post and check the figures.*

Full workings: [Lab B runway plan](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/lab-b-runway-plan.md) · [my Build classified](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/my-build-classified.md) · [regulatory impact assessment](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/regulatory-impact-assessment.md) · [GDPR overlap](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-10/gdpr-overlap-scenario-1.md)
