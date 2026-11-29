# Show Me the Numbers: Auditing AI Personalization ROI vs. Martech FOMO

**Author:** Ksenija Maruscaka  
**Beat:** AI in Marketing and Consumer Personalization  
**Week:** 4 — Value Quantification  

> **Correction added 29 November 2026.** This is a retrospective, transparent revision of my original Week 4 analysis. My original post called a **22% failure rate for generated copy** a result of “my own Build testing”. That measurement was not in my Build log and should not have been presented as measured. The only original logged Build test was a **customer-review classifier: 8/12 passed, 4/12 failed**. Below I use **4/12 only as an illustrative stress-test assumption** for the *different* task of marketing-copy generation. This does not measure copy-generation reliability.

## The use case

Marketing teams can use AI to draft localized promotional email and advertising variants. To examine the economics, I use **Maison Nord**, an **invented mid-sized Belgian e-commerce company**, not a verified business. Its staffing, annual revenue, marketing volumes, conversion assumptions and agency bills in this example are hypothetical. A real investment decision would require the company's own records.

The proposed process is: a marketer supplies approved product facts and customer segments; AI drafts NL/FR/EN/DE variants; a person verifies price, claims, language and brand tone before sending. The value comes from saving repetitive drafting and agency work, not from assuming any guaranteed conversion increase.

## Four categories of potential annual benefit

Using the course's example loaded marketing-specialist rate, `€48,000 salary × 1.4 ÷ 1,600 hours = €42/hour`, I model:

| Benefit | Working | Hypothetical value |
|---|---|---:|
| Time saved | `(42 − 12) hours/week × 52 × €42/hour` | €65,520 |
| Revenue contribution | `45,000 checkouts/month × 0.4% × 12 × €38/order` | €82,080 |
| External translation cost avoided | `(€2,800 − €600)/month × 12` | €26,400 |
| Expected compliance-risk reduction | `5% assumed event probability × €120,000 assumed impact × 50% reduction` | €3,000 |
| **Total modeled benefit** | Sum | **€177,000** |

Every quantity above is a **scenario assumption**, not a measured result for Maison Nord. In particular, **€120,000 is a hypothetical loss for this model, NOT a reported average Belgian regulatory fine**. The €82,080 revenue contribution is the least certain category. Excluding it leaves **€94,920/year** of modeled time, cost and risk benefits, which are still assumptions until validated.

## Cost side — what the real Build does and does not prove

With 4,000 draft generations per month, assuming 1,200 input and 600 output tokens per request at example rates of $2 and $12 per million, the monthly token cost is:

`(4,000 × 1,200 ÷ 1,000,000 × $2) + (4,000 × 600 ÷ 1,000,000 × $12) = $38.40`.

At an **assumed** conversion of €0.92 per $1, this is `€423.94 ≈ €424/year`.

I also assume €16,000 for integration and €4,000 for annual maintenance (Year 1: €20,000; later: €4,000).

**My actual Week 2 Build** classifies written customer reviews as Product Quality, Shipping or Neutral/Other. On **12 written tests run twice**, **8 passed and 4 failed** (F1 wrong label, F4 format, F5 refusal, F6 inconsistent). **This is not a copywriter evaluation.** Nevertheless, to show how fragile a financial model can be, I use the classifier's `4/12` share as a **stress-test proxy**, not a forecast of the copywriter's real error rate.

At 48,000 marketing drafts/year and an assumed three-minute correction costing `0.05 hour × €42 = €2.10`, the stress scenario gives:

`48,000 × (4 ÷ 12) × €2.10 = €33,600/year` of rework.

## Revised business case

| Metric | Year 1 | Year 2 onward |
|---|---:|---:|
| Hypothetical gross annual benefit | €177,000 | €177,000 |
| Tokens (rounded) | −€424 | −€424 |
| Integration | −€16,000 | €0 |
| Maintenance | −€4,000 | −€4,000 |
| Rework stress scenario | −€33,600 | −€33,600 |
| **Net, all four benefit categories** | **€122,976** | **€138,976** |
| **Net, with revenue uplift set to €0** | **€40,896** | **€56,896** |

Using the steady-state modeled non-revenue benefit figure, an illustrative setup payback is `€16,000 ÷ (€56,896 ÷ 12) ≈ 3.37 months`. This is a rough comparison, **not an observed payback period**.

**Pressure test:** If all gross benefits are 50% too optimistic, Year 1 net becomes `€88,500 − €54,024 = €34,476`. If revenue uplift is zero **and** the other benefits are halved, Year 1 is **negative**: `€47,460 − €54,024 = −€6,564`. This is a more cautious conclusion than in my original post: the investment does **not** survive every downside scenario.

## What I would recommend

**Pilot, not buy.** Before spending money on a marketing-copy system, I would obtain real campaign volumes, timed editing data, actual agency invoices and product-claim error counts. I would write expected answers before testing and evaluate generated copy on its **own** dataset. The 12-case classifier cannot demonstrate a copywriter's accuracy. The key skill this week is not making a spreadsheet look profitable; it is showing exactly which numbers are measurements, which are assumptions and which could reverse the decision.

**AI use (retrospective revision, 29 November 2026):** ChatGPT assisted with restructuring this post and checking arithmetic. I checked the original GitHub Build log, the distinction between two different tasks and the formulas above. The original unsupported accuracy claim is preserved in Git history, not repeated as fact here.
