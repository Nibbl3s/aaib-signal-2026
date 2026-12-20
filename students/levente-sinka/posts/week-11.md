---
title: "Same Ten Questions, Opposite Answers: What Automotive Manufacturing Taught Me About Hospitality AI"
date: "2026-12-20"
author: "Levente Sinka"
week: 11
---

Copying an AI strategy from one industry into another fails because teams mistake local answers for universal rules. This week I tested that on myself. I took my ten-skill evaluation framework and pointed it at a sector I knew nothing about: air-gapped automotive visual quality inspection, 12,000 parts a day, sub-400ms latency. Then I carried the same ten questions back to my hospitality beat. The framework survived without a single change. Almost everything inside it flipped, though: the risk weights, the cost drivers, even who the legal gatekeeper is.

### Applying the Ten-Skill Framework to Hospitality Through a Manufacturing Lens

I ran my €10,560 Year 1 hybrid AI architecture for a real 90-seat bistro in Western Hungary against two Belgian automotive suppliers, VCST Industrial Products and AGC Automotive Europe. The setup replaces a €12,600/year agency with multilingual review triage and daily POS-to-Schema.org menu updates. Some things traveled cleanly. Others broke on contact.

* **Cost literacy and cost projection (same math, opposite structure):** Everywhere, unit volume times unit cost has to include the price of cleaning up errors. In an air-gapped factory, cloud API spend is €0. The money sits in fixed edge GPUs, cameras and optical lighting, roughly €96.7K a year amortized, or about €0.032 per part across 3M parts a year, and it scales in physical per-line chunks of CapEx. In hospitality it is the reverse. Cloud inference is almost free: in my Week 6 Build, Groq `openai/gpt-oss-20b` came in at €0.000092 per run, even with a +62.6% Hungarian token tax. The real cost is the human who reviews and cleans up (€5 per error), and the unit economics only break if the error rate goes above 17.9%.
* **Capability skepticism and vendor claims (same doubt, different failure physics):** Both sectors hit dirty source data long before they hit a model ceiling. In the factory it is metal glare, mixed legacy cameras and 2M inconsistently labeled shift photos, which makes Ghent vendor Robovision's "30% rework reduction" claim aspirational unless the optics get retrofitted. In a restaurant it is multilingual sarcasm and messy kitchen POS notes. My Week 8 local `llama3.2` (3B) scored only 62.5% across 18 test reviews and missed a patio injury, so small local models clearly can't run unsupervised.
* **Value quantification, lock-in and design defense (same logic, opposite mechanics):** Automotive ROI is built on brutal error asymmetry. Auto-scrapping good €40 parts at a 0.5% false-positive rate burns €600,000 a year, so you need physical human quarantine chutes, and switching vendors means months of IATF 16949 re-certification. Hospitality ROI is linear: a 0.9-month payback against the €12,600 agency retainer, plus €4,032 of saved owner time. Our Week 7 ADR-001 Python wrapper keeps an LLM provider exit under two developer days with zero downtime.
* **Market mechanism, security and regulation (completely local answers):** Automotive suppliers win contracts through B2B OEM tenders and IATF 16949/PPAP quality audits, and they worry about optical drift, offline USB update compromise and the EU AI Act Annex I product-safety grey zone. Independent restaurants live or die on visibility in consumer AI search (my Week 5 GEO audit of Turner's in Sarvar scored 7/18 with 0/2 AI citations). They also face live text prompt injection: in Week 9, Attack 2 flipped an ER food-poisoning complaint to "Positive" inside perfectly valid JSON. And they sit in EU AI Act Low-Risk (Step 4) with GDPR duties that apply right now.

### Three Sector-Specific Risks a Generalist Would Miss in Hospitality

1. **Incidental GDPR Article 9 health data and food-safety liability.** Unlike fashion retail, public guest reviews routinely expose medical emergencies, from allergies to ER food-poisoning visits. On top of that, a single hallucinated allergen tag in automated Schema.org menu markup creates direct EU food-safety liability under Regulation (EU) No 1169/2011.
2. **Accidental Annex III HR scope creep.** Guest reviews often name waiters. The moment someone repurposes a €10.5K Low-Risk triage workflow to evaluate, bonus or discipline staff, the exact same code lands in EU AI Act Annex III (Employment), and Year 1 compliance costs jump from about €3,300 to €95,000+.
3. **An active SME compliance vacuum.** Automotive plants have IATF auditors and TISAX security mandates pushing them along. Independent restaurants have no DPO. I asked the regional Flemish hospitality federation, Horeca Vlaanderen, how SMEs classify AI tools in practice. On 14 December 2026 they replied formally that EU AI Act and GDPR interpretation falls outside their expertise. Small owners are left entirely on their own.

### The Insight

The ten questions are universal, but the decisive question changes by sector. Three principles held in both factories and restaurants: clean source data beats bigger models, error cost dwarfs raw compute cost, and real-world sector gatekeepers (IATF 16949 or GDPR) bite long before the 2027 AI Act deadlines. What did not transfer was my own assumption that software agility equals deployment agility. Before advising anyone in automotive manufacturing, I would first need to master shop-floor PLC timing, industrial lighting physics, TISAX air-gap rules and OEM PPAP validation. Prompt engineering would be the smallest part of that list.

### Next Question

Week 12 is synthesis and the capstone memo. How do I compress eleven weeks of measured trade-offs into one executive recommendation that holds up under board scrutiny?

*AI-use note: Gemini assisted with tightening structure and editing prose; all Belgian automotive field research, Week 5 to 10 Build measurements, live attack findings, and the 14 December 2026 Horeca Vlaanderen primary reply are my own verified work.*
