# Week 8 — Design defense

**Beat:** AI in Business Consulting · **Author:** Subhan Naeem

## Lab: Cost-at-scale one-pager — AI Market-Entry Risk Detector at Meridian Market Advisory

**What is costed:** Prompt v2 (main and secondary risk) on `gemini-3.1-flash-lite` through the API, as measured in Build Run 6 (6 December 2026).

**Price:** $0.25 input / $1.50 output per 1M tokens. Sources: AI Pricing Reference (course snapshot, 7 September 2026) and the Gemini Developer API pricing page (last updated 2 June 2026, read 3 December 2026). Exchange rate $1 = €0.92.

**Measured per call:** 522.8 input + 91.2 output tokens = **$0.0002675 (€0.000246)** (Run 6, average of 30 calls).

**Measured error rates (Run 6, 15 real snippets × 2):** main risk wrong **13.3%** (4/30); any failure, including an extra or missed second risk, **50.0%** (15/30).

**Cost per error:** €9.625 (10 minutes of consultant time at €57.75 an hour).

### Growth path (my assumption)

| | Consultants using it | Analyses per month (40 each) |
|---|---:|---:|
| Month 1 (pilot) | 3 | 120 |
| Month 6 (after a passed pilot) | 10 | 400 |
| Month 12 (whole consulting team) | 20 | 800 |
| Board Q2: Month 12 × 3 | 60 | 2,400 |

### Monthly cost

| | Token cost | Error cost: main wrong (13.3%) | Error cost: any failure (50.0%) | Total: low – high |
|---|---:|---:|---:|---:|
| **Month 1** | €0.03 | 16 errors → €154.00 | 60 errors → €577.50 | **€154 – €578** |
| **Month 6** | €0.10 | 53.3 errors → €513.33 | 200 errors → €1,925.00 | **€513 – €1,925** |
| **Month 12** | €0.20 | 106.7 errors → €1,026.67 | 400 errors → €3,850.00 | **€1,027 – €3,850** |
| **Month 12 × 3** | €0.59 | 320 errors → €3,080.00 | 1,200 errors → €11,550.00 | **€3,081 – €11,551** |


**Second reviewer (governance, from the memo's pilot design):** 20% of analyses checked blind at 5 minutes each, €57.75 an hour. Month 1: 24 checks, 2 hours, €115.50. Month 6: 80 checks, 6.7 hours, €385.00. Month 12: 160 checks, 13.3 hours, €770.00. Month 12 × 3: 480 checks, 40 hours, €2,310.00. This is a fixed share of volume, so it grows with use just like the error cost.

**Per analysis:** tokens €0.00025; expected correction €1.28 (13.3% × €9.625) to €4.81 (50% × €9.625). Against that, each analysis frees an estimated 11.5 minutes (€11.07, not measured). At Month 12, that is about €8,855 of consultant time a month against €1,027 to €3,850 of correction.

**For comparison:** if Meridian used ChatGPT Business seats instead of the API ($25 per user per month, OpenAI help centre, read December 2026), Month 12 would cost 20 × €23 = **€460 a month** in seats, over 2,000 times the €0.20 of API tokens. Seats are a fixed cost; tokens scale with use.

### What this shows

1. **Tokens never matter.** Even at 3× Month 12 the API bill is under €1 a month. The cost that scales is correction time: 5,000 to 20,000 times the token cost.
2. **The error rate decides the case, not the model price.** At 13.3% the correction cost is about 12% of the value of hours freed; at 50% it is about 43%. Halving the extra second risks (F7) matters more than any price change.
3. **The 50% case probably overstates the cost.** Most of those failures are extra second risks (F7), which a consultant can dismiss faster than 10 minutes. The pilot should time corrections by failure type.
4. **Two conditions before Month 6.** Client data needs the **paid** API tier (Google's terms: free-tier inputs may be read by humans; EEA apps need paid services), at the same price per token. And `gemini-3.1-flash-lite` has a listed shutdown of **7 May 2027**, before Month 12, so Month 12 runs on its replacement (`gemini-3.5-flash-lite`), whose price and error rate I have not measured.

**Assumptions:** growth path; 40 analyses per consultant per month; Run 6 error rates (15 snippets, my expected answers, small sample); 10 minutes per correction for every failure type; 11.5 minutes saved per item (unmeasured, from my Week 4 memo); prices as dated above.
