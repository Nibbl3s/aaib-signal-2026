---
week: 11
title: "A Third of Insurance Escalations Skip the Complaints Desk. A Car-Parts Factory Showed Me Why That Matters"
author: "Guillaume Vandenweghe"
beat: "What AI really costs in the insurance sector, with a focus on claims handling and customer service"
skill: "Cross-domain transfer"
date: 2026-12-16
---

In 2025, Belgian insurers' complaints services registered about 33,000 complaints (Assuralia, 5 June 2026). The Ombudsman received 8,262 requests about insurers and sent 2,749 of them, a third, back to the insurer's own complaints service because it had not handled them yet (Ombudsman annual report 2025). That is my "hidden complaint" in public data. This week I took my framework to a factory to see which of my answers were really about insurance.

## The framework, in a factory and at home

I picked the sector furthest from mine: AI visual inspection of car parts (12,000 parts a day, 400 ms per part, an air-gapped network). I looked at two real Belgian plants (Tenneco in Sint-Truiden, OPmobility in Herentals), one Belgian vendor (Robovision) and the automotive quality standard IATF 16949.

**Same questions:**

- **What does one error cost, compared with the other error?** In my inbox, a hidden complaint costs €115 and a false complaint flag costs €0.83 of handling time: 140 to 1. In the factory, a defect that ships can mean a recall (six figures in the course brief), while a wrongly rejected part costs €40: 2,500 to 1. In both places that ratio sets the threshold. Accuracy does not.
- **What does the vendor actually prove?** Robovision says every product is inspected "at a speed and accuracy unmatched by human operators", but gives no number. My Week 8 point about Copilot was the same: a claim with no number from your own test set is Aspiration.
- **Who owns the test set?** That decides lock-in in both sectors.

**Answers that changed completely:**

- **Cost.** My unit is an email at €3 a month in tokens. Their unit is a part, with no price list at all. It is hardware, a licence and labelling, about €0.03 a part in year one (est.).
- **Attack surface.** In my Build, one injected sentence changed the label in 2 of 2 runs (Week 9). A camera reads no sentences. There the threat is drift: a dirty lens or a new batch of material, and the model confidently passes defects.
- **The regulator.** Mine protects people: GDPR Article 9 for health data, the Ombudsman and the FSMA. Theirs is the customer. Changing an inspection method can require the carmaker's approval (PPAP).
- **Market mechanism.** My Week 5 audit asked whether an AI assistant names the insurer. Car-parts plants win work through tenders and supplier scorecards. The skill nearly failed: the honest answer was "no AI gatekeeper".

**The real figure, applied.** My Week 4 cost per hidden complaint assumed a 10% chance of an Ombudsman file. The public ratio is (8,262 − 2,749) ÷ 33,000 = 16.7%. The Ombudsman part rises from €27.60 to €46.11, so one hidden complaint costs €115.11 instead of €96.60. Break-even falls from 26% to **21.7%** hidden complaints: €179,469 ÷ (600 × €115.11 × 12). A cross-check cuts the other way. Leie's 250,000 policyholders are 4.8% of Belgium's 5.2 million households (Statbel), so its share of the 33,000 would be about 130 registered complaints a month, not my 600. My 3% probably counts every annoyed email, and the law counts fewer.

## Three risks a generalist would miss in insurance

1. **The complaint that reads like a status question.** A generalist measures accuracy. In insurance the cost sits in one class. A complaint filed as "follow-up" surfaces at the Ombudsman, where about one complaint in four is about delays and reachability.
2. **"Non-life" does not mean "not high-risk".** Hospitalisation cover is sold as non-life in Belgium, and claims emails carry health data. My sorter is low-risk only because the tag never decides coverage (Week 10).
3. **The author of the input has money at stake.** A guest at a hotel or a part on a line does not gain from a wrong label. A claimant can.

## The insight

The ten questions transferred perfectly. What did not transfer is which question comes first. In the factory it is drift and the error ratio. In my inbox it is the complaint definition. My two numbers now point in opposite directions: escalation is more likely than I thought, but formal complaints may be rarer. So the shadow pilot has to measure complaints the way the law counts them. My test set of 12 emails cannot do that.

I asked Assuralia and one insurer's complaints service for an internal figure and have no answer yet.

## The question

For the memo: should the go-live gate be a share of complaints (5%) or a count per month? At 130 complaints a month, 5% is six or seven missed complaints, and each one can reach the Ombudsman.

*Sources: Assuralia, "5% meer klachten bij verzekeringsondernemingen", 5 June 2026; Ombudsman van de Verzekeringen, annual report 2025; Statbel, private households on 1 January 2025; robovision.ai (read 16 December 2026); course Week 11 sector brief.*

*AI note: Claude helped with the source search, the formulas and the structure. The sector choice, the assumptions and the conclusions are mine.*
