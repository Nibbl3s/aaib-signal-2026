# Week 11 field sheet: Manufacturing (visual quality inspection of automotive parts)
Student: Miraç Yaldızkaya · Own beat: AI in customer service for Belgian/Dutch webshops · Date: 14 December 2026

## Evidence found (real)
- Company 1: VCST (Sint-Truiden, BE): precision-machined gears and "mission critical" components for OEMs and Tier 1 suppliers.
- Company 2: Bekaert (Zwevegem, BE): steel cord for tire reinforcement; one in four tires worldwide contains Bekaert tire cord.
- Vendor + claim: Robovision (Ghent, BE), AI vision platform. Claim: "detecting even the most subtle defects. Fast and accurate. Day in, day out, 24/7." Also: classification runs locally on-premises or air-gapped; "dramatically reducing your risk of costly recalls".
- Standard / regulator: IATF 16949 (automotive QMS standard, incl. customer-specific requirements); EU AI Act art. 6(1) + Annex I (safety components); Belgian CAO nr. 68 (camera surveillance at work).

## Assumptions (not looked up)
250 production days/year → 3,000,000 parts/year. Capital €200K written off over 5 years; maintenance 15% of capital per year. Split of the €340K between labour and scrap unknown.

## Ten-skill table
| # | Skill | Answer for this sector | Different from my beat (webshop) |
|---|---|---|---|
| 1 | Cost literacy | Unit = one inspected part (one image), not a token. Edge hardware, no API bill: €40K/yr depreciation + ~€30K/yr maintenance (est.) = €70K/yr ≈ €0.023 per part, vs €0.113 per part today (€340K / 3M). | Webshop: pay-per-token cloud, €0.00005 per message. Here: upfront capital, cost is fixed not per call. |
| 2 | Capability skepticism | Labels differ between shifts, so the "truth" the model learns is inconsistent; defects are rare among 2M images; cameras vary in quality; 400 ms limit. | Webshop: text, my own test set with clear answers. Here: images, and no agreed ground truth. |
| 3 | Vendor claims | Robovision: "most subtle defects… 24/7" = Aspiration (no rate). On-prem/air-gapped = Fact (checkable). "Reduce risk of costly recalls" = Aspiration. Avoidance: no false-negative rate published. | Same question as NexusAI in week 3. Here the missing number is the miss rate, not accuracy. |
| 4 | Value | Up to €340K/yr labour + scrap today. Net headroom ≈ €270K/yr after €70K running cost, IF the AI performs. | Webshop: €1,028/month net. Here 20× bigger, but one error can cost more than a year of savings. |
| 5 | Market mechanism | B2B: OEMs/Tier 1s pick suppliers via certification (IATF 16949), audits and quality record, not via search or AI agents. | Webshop: customers find shops via Google/AI search (GEO). Here GEO is almost irrelevant. |
| 6 | Cost projection | Scales per line (cameras + edge device per line), not per call. Breaks on false positives: each 0.1% FP scrapped = 12 parts/day × €40 × 250 = €120K/yr. Above ~0.22% FP the whole €270K headroom is gone. One recall (six figures) wipes a large part of it too. | Webshop: breaks on fix time per error (3.5 min). Here: breaks on FP rate and on a single missed defect. |
| 7 | Lock-in | Models trained in the vendor platform; vendor edge devices; integration with PLC/MES. Images and labels are the factory's own (keep a copy). | Webshop: lock-in in model quality, data portable. Here: lock-in in hardware + trained models. |
| 8 | Design | Camera → local edge device (<400 ms) → PLC reject gate. Uncertain parts → human inspector. Confirmed scrap only after human check. Updates only in maintenance windows. If AI fails → line falls back to manual inspection. | Webshop: human fixes wrong queue afterwards. Here the human sits in the loop for uncertain parts, because errors are not symmetric. |
| 9 | Attack surface | Prompt injection: barely (images, no text). Data leakage: part designs/images if sent to cloud (air-gap blocks this). Shadow AI: staff uploading photos to ChatGPT. Confidently wrong: biggest threat, a missed defect that ships. | Webshop: prompt injection via customer messages is the main risk. Here "confidently wrong" dominates. |
| 10 | Regulation | AI Act: high-risk only if it is a safety component of a product under Annex I that needs third-party assessment (e.g. machinery). Quality inspection of parts → probably not, but check. GDPR: low (images of parts) unless cameras film workers → Belgian CAO nr. 68: no permanent camera surveillance of workers; works council must be informed. Sector: IATF 16949 + customer-specific requirements. | Webshop: GDPR on customer data, low-risk AI. Here: product safety, labour law and automotive quality rules. |

## Seven-row record
| Row | Answer |
|---|---|
| Sector chosen | Manufacturing: visual inspection of automotive parts |
| Real companies | VCST (Sint-Truiden), Bekaert (Zwevegem) |
| Vendor + claim | Robovision (Ghent): "detecting even the most subtle defects… 24/7" |
| Regulator / standard | IATF 16949; EU AI Act Annex I; CAO nr. 68 |
| Hardest skill | Cost literacy / cost projection: no tokens, so my per-call thinking did not work; I had to think in capital, depreciation and scrap |
| One thing the brief got wrong | It presents 2M images as an asset, but with inconsistent labels between shifts and few real defects, the usable training set may be much smaller |
| One thing an insider would correct | (feeling) Changing the inspection method probably needs approval from the automotive customer (customer-specific requirements), so you cannot simply replace inspectors with AI |

## Decisive question in this sector
The asymmetry between a false negative (defect ships → recall, six figures) and a false positive (good part scrapped, ~€40). The whole design follows from it.

*Note (31 December 2026): the webshop figures in this sheet (€1,028/month, 3.5 min) are from my Week 4 business case on the ChatGPT result (79%). Measured on Gemini (71%), they are now about €278/month and 2.3 min; see build/log.md.*
