---
title: "Low-Risk Today, High-Risk by Accident: Auditing My Hospitality AI Under the EU AI Act"
date: "2026-12-13"
author: "Levente Sinka"
week: 10
---

Independent restaurants assume the EU AI Act only targets banks and tech giants. That assumption breaks fast when a small workflow touches guest complaints, staff performance, and health incidents. In the EU, skipping legal classification before deployment is not agility, it is preventable liability.

### The Use Case

This assessment covers the exact €10,560 Year 1 hybrid AI architecture I designed in Signal Post 8 and attacked in Signal Post 9 for a real 90-seat Western Hungarian bistro replacing a €12,600/year agency. A thin Python wrapper reads public Google and TripAdvisor reviews (Hungarian, German, English) for urgent escalation triage and reply drafting, while converting daily POS specials into Schema.org JSON-LD markup via swappable EU-compliant APIs (ADR-001). It affects guests, floor staff, and the restaurant owner.

### The Classification

Walking the EU AI Act decision tree step by step settles the tier:

* **Step 1 (Prohibited, Article 5):** Does it perform social scoring, manipulative design, biometric categorisation, or workplace emotion recognition? No. It classifies written guest reviews, not employee faces or voices. This sets a hard red line: adding camera-based staff mood tracking would become instantly illegal (banned since 2 February 2025, penalties up to €35M or 7% of global turnover).
* **Step 2 (High-Risk, Annex III):** Does it decide access to employment, education, credit, insurance, or emergency services? No, as designed. Yet there is a serious trap: guest reviews routinely name or critique staff ("clumsy waiter", "slow service"). If the owner ever fed AI review scores into waiter performance reviews, bonuses, or firing decisions, the exact same tool would cross straight into **Annex III (Employment and worker management)**, triggering full high-risk conformity obligations.
* **Step 3 (High-Risk, Annex I):** It is not a safety component of regulated machinery, vehicles, or medical devices. Ruled out.
* **Step 4 (Low-Risk):** Because it generates guest-facing reply drafts, automated FAQ text, and public menu markup while processing personal data, it lands on **Low-Risk** with Article 50 transparency obligations and AI literacy duties.

### The GDPR Overlap

Low-Risk under the AI Act does not mean low GDPR exposure. Public reviews contain indirectly identifiable personal data (usernames and searchable quotes) plus occasional **Article 9 special category health data**, such as food-poisoning or allergy complaints tested in my Build. Processing relies on Legitimate Interest (Article 6(1)(f)) backed by a documented Legitimate Interest Assessment, paired with EU Zero-Data-Retention API contracts and PII stripping before prompting, while Article 9 health complaints rely on manifestly public review data routed straight to human handling. GDPR Article 22 does not apply because a human creator or owner approves every reply and escalation.

### The Timeline and Cost

Under Regulation (EU) 2024/1689 as amended by the Digital Omnibus (Regulation (EU) 2026/1744, in force 27 July 2026), three obligations apply right now in December 2026: Article 5 prohibitions and AI literacy (2 February 2025), Article 50 transparency disclosures (2 August 2026), and machine-readable AI content marking (grace period ended 2 December 2026). My Week 9 attack log reshapes priorities: because live indirect prompt injection silenced an emergency food-poisoning alert and staff Shadow AI leaks guest emails to personal ChatGPT, immediate GDPR controls and AI literacy outrank 2027 Annex III deadlines. Honest start date: immediately before launch. Rough Year 1 compliance cost: **€2,640 to €3,960** (LIA/GDPR audit, transparency templates, staff briefing, external legal check), avoiding €95K+ high-risk conformity costs.

### The Insight

The real legal risk in small hospitality AI is scope creep, not current architecture. A €10.5K triage pipeline stays affordable only if the owner blocks HR scoring, fixes GDPR hygiene now, and treats transparency and staff AI literacy as Day-1 operational rules rather than 2027 footnotes.

*AI-use note: Gemini assisted with structuring and tightening the prose; the underlying Week 8/9 bistro architecture, live attack findings, and regulatory classification reasoning are my own verified work.*
