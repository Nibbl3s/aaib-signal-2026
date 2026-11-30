# Northwind Logistics — cost at scale

All amounts are scenario estimates. Planning FX: $1 = €0.92. One draft assumes 500 input and 200 billed output tokens. Google Cloud standard non-global Gemini 3.5 Flash-Lite lists $0.33 and $2.75 per million respectively. Price verified 23 November 2026 for the design. Model cost = (500 × 0.33 + 200 × 2.75) / 1,000,000 = $0.000715 = €0.0006578 per draft. [Google pricing](https://cloud.google.com/model-garden/pricing)

| First-year line | Calculation | Cost |
|---|---|---:|
| Model | 55,000 × €0.0006578 | €36.18 |
| Development, Graph/TMS adapter and evaluation | 280 hours shared by two developers × €50 | €14,000.00 |
| Consulting, privacy and security assurance | Allowance | €4,000.00 |
| Hosting, audit storage and monitoring | Allowance | €2,500.00 |
| Training and rollout | Allowance | €2,000.00 |
| Technical support | Allowance | €2,500.00 |
| Staff review | 55,000 × 30 seconds × €30/hour | €13,750.00 |
| Additional correction | 55,000 × 5% × 2 minutes × €30/hour | €2,750.00 |
| Subtotal | | €41,536.18 |
| Contingency | 15% of subtotal | €6,230.43 |
| **Total** | | **€47,766.61** |
| **Headroom under €50,000** | | **€2,233.39** |

Annual profile: 50 × 100 + 100 × 200 + 100 × 300 = 55,000 drafts over 250 days. Monthly snapshots use 250/12 days and €25,000/12 in fixed costs. Variable cost = €0.25 review + €0.05 expected correction + €0.0006578 inference per draft. All model and staff rates stay constant in this scenario. The annual reserve is excluded from the snapshots.

| Stage | Calls/business day | API/month | Correction/month | AI workflow/month | Manual/month at 2 min/reply | Savings |
|---|---:|---:|---:|---:|---:|---:|
| Month 1 | 100 | €1.37 | €104.17 | €2,709.70 | €2,083.33 | −€626.37 |
| Month 6 | 200 | €2.74 | €208.33 | €3,336.07 | €4,166.67 | €830.60 |
| Month 12 | 300 | €4.11 | €312.50 | €3,962.44 | €6,250.00 | €2,287.56 |

Month 12 costs about €0.63 per correct reply if all errors are detected and fixed. Measure actual correct replies after review and report any escaped errors separately. At 100, 1,000 and 10,000 calls per business day, model-only monthly costs are €1.37, €13.70 and €137.04 under the same 250-day convention. Those higher scenarios do not assume the pilot staffing can support them.

Manual annual equivalent at two minutes and €30/hour is €55,000. Estimated annual capacity value after all costs and reserve is €7,233.39, or about 15% of project cost. Year-one break-even is about 104 seconds of manual handling per reply. At 90 seconds, the project costs €6,516.61 more. Payback timing requires actual spend and rollout dates. Time released does not imply lower payroll. A template pilot must get its own measured handling time before estimating the incremental value of AI.

Illustrative payback from launch, under the modeled ramp and a two-minute manual baseline: treat €20,000 development, assurance and rollout plus the €6,230.43 reserve as upfront. Recurring fixed cost is €5,000/250 = €20 per business day. Daily modeled benefit is replies × (€1 − €0.3006578) − €20. The first 150 business days recover about €14,484. At 300 daily replies, another 62 business days would recover the remainder, for about 212 business days after launch. This values staff capacity and assumes the reserve is spent upfront.
