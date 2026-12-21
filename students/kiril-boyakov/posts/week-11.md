---
week: 11
title: "A freight label and a factory defect need different proof"
author: "Kiril Boyakov"
beat: "AI in European Freight Cost Estimation"
skill: "Cross-domain transfer"
date: 2026-12-21
---

A wrong freight label can point staff towards the wrong rate table. A missed factory defect can leave the production line inside a physical product. Both need an evaluation framework, but copying an accuracy target or cost formula between them would hide the important questions.

For the transfer lab, I researched manufacturing through Belgian companies Niko and Eurocircuits and their supplier Robovision. Niko makes electrical products; Eurocircuits makes printed circuit boards. These are real companies, separate from the fictional automotive plant used for the lab calculations. The comparison changes how I would evaluate my freight tools. [Field sheet and sources](../week-11-evidence/field-sheet.md)

## The ten questions, back in freight

**1. Cost literacy.** My Week 6 classifier call used 352 input and 42 output tokens. That is one measured description, not an average for full email threads. Manufacturing vision replaces that token unit with parts, cameras and local computing. The universal question is total cost per correct outcome. [API evidence](../week-06-evidence/analysis.md)

**2. Capability skepticism.** My corrected local result was six strict passes in twenty responses across ten repeated freight descriptions. It tests classification, not shipment-email drafting or factory inspection. Manufacturing adds defect classes, lighting and batch variation; freight adds ambiguous service lists and multilingual evidence. [Recorded results](../week-08-evidence/build-checkpoint.md)

**3. Vendor claims.** Robovision reports reduced missed defects and false rejects at Niko. Those relative improvements do not establish another customer's absolute error rate. Likewise, a freight vendor's automation claim must say whether human corrections and exceptions count. [Vendor case](https://robovision.ai/resources/success-story/ai-powered-quality-control-in-injection-molding)

**4. Value quantification.** Released dispatcher time is capacity, not automatically lower payroll. The factory model taught the same lesson about scrap: only the recoverable share belongs in the benefit. Both cases need a manual or simpler-system baseline. Under the wholly-additional classroom cost case, €55,926.61 exceeds the €55,000 manual-capacity comparator; budget overlap and handling times remain unresolved.

**5. Market mechanisms.** Freight buyers may use procurement portals, forwarder relationships and rate platforms. Manufacturers may need technical qualification and approved-supplier status. An AI search recommendation is only one possible gatekeeper; my Freightos audit is not evidence about every logistics company.

**6. Cost projection.** More freight calls bring longer queues and correction work. Ten factory lines need physical capacity and validation, not just a larger API quota. I would test peak handling capacity before promising savings at scale.

**7. Lock-in.** Freight needs owned schemas, prompts, templates and an exit test. Manufacturing also depends on camera calibration and machine integration. An on-premises sales claim does not prove that licensing and updates work on an isolated network.

**8. Design defense.** My proposed H.Essers workflow still retrieves authorized facts, displays sources beside the draft and leaves sending to staff. Its template fallback must handle real workload. The exact company workflow remains unconfirmed; this is a proposal, not an observed deployment.

**9. Attack surfaces.** A planted instruction worked in one of my four selected classifier attacks. Factory vision shifts attention towards poisoned labels, images and updates. The threat questions transfer; the strongest attack mechanism may change. [Attack evidence](../week-09-evidence/build-attacks.md)

**10. Regulatory reasoning.** Classify the intended use. A support drafter is different from driver scoring, and quality inspection is not automatically a safety component. GDPR and product obligations must be assessed separately; sector names cannot substitute for that reasoning.

## Three freight risks a generalist could miss

First, a list of available transport services is not one shipment's journey. Confusing the two can select the wrong rate category even when the answer sounds reasonable.

Second, an arrival estimate depends on its timestamp, carrier handover and cutoff window. A fluent translation must not turn it into a delivery guarantee. The authority of the source matters more than confident wording.

Third, a shipment spans accounts, recipients, references, units and document versions across several systems. Each field can look plausible while the combination is wrong. Review must check the customer and source relationship, not merely the text.

These risks also interact: a fresh status for the wrong account is still unsafe, and a correct mode combined with the wrong charge unit can still produce a misleading estimate.

## What changed my recommendation

The framework transfers, but its units, ground truth and risk weights do not. In the factory lab, a small incremental scrap rate could erase the operating benefit; in freight, unmeasured checking time can erase a tiny model bill's apparent advantage.

I retain the Week 10 recommendation: synthetic-data evaluation first, with templates available. Before live use, confirm the workflow and data permissions, then time manual, template and AI-assisted handling on representative cases. Those measurements remain missing. What evidence would show that AI adds value after the template has already removed the easy work?

AI assistance supported desk research, calculations and drafting. No classroom pooling, new performance test or practitioner interview is claimed.
