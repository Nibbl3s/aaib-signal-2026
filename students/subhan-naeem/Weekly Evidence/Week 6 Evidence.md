
# Week 6 - Cost Projection

**Advanced AI for Business**  
**Beat:** AI in Business Consulting

All the AI pricing has been taken from the AI Pricing Reference, snapshot 7 September 2026.

## 1. API response with usage object and per-call cost

I made a live API call with my own Risk Detector prompt (Prompt v1, unchanged) on one real snippet from my Set B test set (R01, a Credendo note on Türkiye, 24/11/2026). My first attempt with Hoppscotch did not work, so I used Google Colab. The call was made on 30 November 2026 with a free-tier key. The full output, including the usage object, is saved in `week-06-live-api-call.md`. I used a free-tier key, so I only sent public text (a published Credendo snippet) and no client information, because on the free tier Google may use inputs to improve its products (AI Pricing Reference).

**Model:** `gemini-3.1-flash-lite` (the model returned in the response).

**Prices:** input $0.25 and output $1.50 per 1 million tokens. Source: AI Pricing Reference, course snapshot of 7 September 2026, read on 30 November 2026.

**Usage object from the response:** `promptTokenCount` 316, `candidatesTokenCount` 32, `totalTokenCount` 348.

| Calculation | Cost |
|---|---:|
| Input: (316 ÷ 1,000,000) × $0.25 | $0.000079 |
| Output: (32 ÷ 1,000,000) × $1.50 | $0.000048 |
| **Total cost per call** | **$0.000127** |

This is measured on one snippet only, so the average over other snippets may differ. My earlier estimate of 850 input and 35 output tokens was more than twice the measured input and close on the output, and I update it below.

## 2. Beat cost model – AI in Business Consulting

### 2.1 Use case and assumptions

My use case is an AI-powered Market-Entry Risk Detector for international business consultants. It reads information about a potential market, classifies it as Political, Economic, Legal/Regulatory, Operational or No Major Risk, and gives a one-sentence explanation.

| Assumption | Value |
|---|---:|
| Analyses per user per day | 3 |
| Days per month | 30 |
| Analyses per user per month | 90 |
| Input tokens per call (measured on one real snippet, Section 1) | 316 |
| Output tokens per call (measured on one real snippet, Section 1) | 32 |
| Subscription price (hypothetical) | €9.99 per user per month |
| Fixed operating costs (hosting, infrastructure, maintenance) | €150 per month |
| Exchange rate | $1 = €0.92 |

The token counts come from my live API call in Section 1 (Prompt v1, one real snippet). My earlier estimate was 850 input and 35 output tokens, so the measured input was less than half of it. A longer snippet would use more input tokens, so I treat 316 and 32 as a measured baseline, not an average.

### 2.2 Model, price and unit cost

**Model:** Google Gemini 3.1 Flash-Lite, paid tier.

Input $0.25 and output $1.50 per 1 million tokens.

**Source:** AI Pricing Reference (snapshot 7 September 2026) and Google AI pricing.

| Calculation | Cost |
|---|---:|
| Input: (316 ÷ 1,000,000) × $0.25 | $0.000079 |
| Output: (32 ÷ 1,000,000) × $1.50 | $0.000048 |
| **Total unit cost per analysis** | **$0.000127** |

### 2.3 Scale projection

**3 analyses per user per day, 30 days**

| Scale | Users | Calls/day | Unit cost | Daily cost | Monthly cost | Annual cost | Revenue/month |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prototype | 10 | 30 | $0.000127 | $0.00381 | $0.1143 | $1.37 | €99.90 |
| Small | 100 | 300 | $0.000127 | $0.0381 | $1.143 | $13.72 | €999 |
| Medium | 1,000 | 3,000 | $0.000127 | $0.381 | $11.43 | $137.16 | €9,990 |
| Large | 10,000 | 30,000 | $0.000127 | $3.81 | $114.30 | $1,371.60 | €99,900 |

API costs are in USD and revenue is in EUR. At $1 = €0.92, the Large scale costs about €105 per month in API fees against €99,900 of revenue. These figures cover API usage only, not hosting, development or maintenance; those are included in the fixed costs.

### 2.4 Model tier comparison

**Same 316 input / 32 output tokens (measured on Flash-Lite in Section 1)**

| Tier | Price per 1M (in / out) | Cost per analysis | Cost per user per month (90 analyses) | Cost per month at 10,000 users | Calls/user/day at which API cost = 10% of the €9.99 price | Calls/user/day at which API cost = 100% of price |
|---|---|---:|---:|---:|---:|---:|
| Budget (gpt-5.6-luna) | $0.20 / $1.20 | $0.000102 | $0.00914 | $91.44 | 356 | 3,563 |
| Gemini 3.1 Flash-Lite (my beat model) | $0.25 / $1.50 | $0.000127 | $0.0114 | $114.30 | 285 | 2,850 |
| Standard (gpt-5.6-terra) | $2.00 / $12.00 | $0.00102 | $0.0914 | $914.40 | 36 | 356 |
| Premium (gpt-5.6-sol) | $5.00 / $30.00 | $0.00254 | $0.229 | $2,286 | 14 | 143 |

Thresholds convert the €9.99 price to dollars at $1 = €0.92 (€9.99 = $10.86). I applied the same measured token counts to every tier. Other providers may count tokens differently, so the other tiers' costs are approximate.

The model choice changes cost per analysis by about 25× (Budget to Premium). That is the lever I control; the number of calls per user is not.

### 2.5 Break points

**Fixed-cost break-even**

Monthly API cost per user:

`90 × $0.000127 = $0.01143 = €0.010516`

Contribution per user:

`€9.99 − €0.010516 = €9.979484`

Break-even:

`€150 ÷ €9.979484 = 15.03`

So the break-even point is **16 paying users**. The answer is also 16 users on the Budget, Standard and Premium tiers because API cost is quite small next to the subscription price.

**Overhead share**

Total monthly cost falls to about 10% of subscription revenue at roughly **152 users**.

**Per-user API break point**

On Flash-Lite, API cost per user reaches 10% of the price at about 285 analyses per day and 100% of the price at about 2,850 per day.

On Premium, those thresholds are about 14 and 143 per day.

My assumption is 3 per day. The calls-per-user assumption is the finding: on a Premium model, a consultant would only need to run about 5 times my assumed volume to reach the 10% warning zone.

**Error-rate break point (value)**

Correcting a wrong classification costs a consultant 10 minutes at a loaded €57.75 per hour:

`10 ÷ 60 × €57.75 = €9.625 per error`

The consultant bears this cost, not me, so it would appear as lost value and churn rather than on my API invoice.

The error rate at which a consultant's correction time equals the €9.99 subscription price is:

`€9.99 ÷ (90 × €9.625) = about 1.15%`

This is roughly one error per consultant per month.

If a tool is correct on all of N test inputs, the Rule of Three (3 ÷ N) only rules out error rates above that value. Showing with the same method that the error rate is below 1.15% would need approximately:

`3 ÷ 0.0115 = 260`

error-free test inputs.

**Assumptions behind the break points:** 3 analyses per user per day, 30-day month, €9.99 per user per month, €150 fixed costs per month, 316 input and 32 output tokens per call (measured on one real snippet), API prices as of the snapshot 7 September 2026, 10 minutes and €57.75 per hour for each correction. If any of these change, the break points change.


## 3. The Build – AI Market-Entry Risk Detector

The Build classifies market information into Political, Economic, Legal/Regulatory or Operational Risk, or No Major Risk, with a one-sentence explanation.

### 3.1 Tokens and cost per run

I costed the Build on the same model as the beat cost model, Google Gemini 3.1 Flash-Lite, so that the whole document uses one model: input $0.25 and output $1.50 per 1 million tokens (AI Pricing Reference, snapshot 7 September 2026). The token counts come from my live API call in Section 1 (Prompt v1, one real snippet).

| Item | Value |
|---|---:|
| Input tokens per run (measured) | 316 |
| Output tokens per run (measured) | 32 |
| Input cost: (316 ÷ 1,000,000) × $0.25 | $0.000079 |
| Output cost: (32 ÷ 1,000,000) × $1.50 | $0.000048 |
| **Total cost per run** | **$0.000127** |

For comparison, the same tokens on the course's Standard tier ($2.00 / $12.00) would cost about $0.00102 per run. Prompt v2 returns a longer answer (a main risk, a secondary risk, two reasons and a "why this order" line), so its output tokens will be higher. I have not measured them yet.

### 3.2 Monthly volume and token cost

Pilot volume: **40 analyses per month**. This represents a small pilot with one consultant using the tool to analyse around 40 market-entry cases per month.

| Item | Value |
|---|---:|
| Monthly volume | 40 analyses |
| Cost per run | $0.000127 |
| Monthly token cost | 40 × $0.000127 = $0.00508 |
| Exchange rate | $1 = €0.92 |
| Monthly token cost in euros | €0.0047 |

### 3.3 Error cost using my measured rates on real inputs

My Week 2 test (Set A, 18 cases I wrote myself) gave 0 errors in 36 runs, but those cases were designed by me. I then tested Prompt v1 on 15 real snippets from published sources (Set B), each run twice (30 runs), with the expected answers committed before running. Both runs gave the same category for every snippet, so the 30 runs are effectively 15 independent cases. The results are in the Build log (Run 2). One limit: these error rates were measured with ChatGPT (GPT-6, free tier), while the token counts come from Gemini 3.1 Flash-Lite, where I have only run one snippet (R01). The error rate on Flash-Lite may be different, and I plan to test it in Week 7.

I count two kinds of error:
- **Main category wrong (F1):** the model chose a different main risk from my expected answer. This happened in 2 of 30 runs (R04, both runs).
- **Any failure (F1 or F3):** the main category was wrong, or a second risk I expected was missing from the reason. This happened in 11 of 30 runs.

**Who fixes an error:** a consultant at the firm using the tool.

A correction takes about 10 minutes at a loaded cost of €57.75 per hour (Week 4 consultant cost assumption):

`10 ÷ 60 × €57.75 = €9.625 per error`

I assume a missing second risk takes the same 10 minutes to correct. That is a simplification.

| Measurement | Set A (written by me) | Set B: main category wrong | Set B: any failure |
|---|---:|---:|---:|
| Runs | 36 | 30 | 30 |
| Errors observed | 0 | 2 | 11 |
| Error rate | 0% | 6.7% | 36.7% |
| Monthly volume | 40 | 40 | 40 |
| Expected monthly errors | 0 | 2.67 | 14.67 |
| Cost per error | €9.625 | €9.625 | €9.625 |
| Monthly error cost | €0 | €25.67 | €141.17 |
| Monthly token cost | €0.0047 | €0.0047 | €0.0047 |
| Error cost ÷ token cost | 0× | about 5,490× | about 30,200× |

My Week 4 planning assumption of 16.7% (Rule of Three on 18 clean results) sits between the two measured rates. At the 90 analyses a month used in Section 2, 6.7% would mean 6 errors a month (€57.75) and 36.7% would mean 33 errors a month (about €318). Both are far above the €9.99 subscription price. The error-rate break point from Section 2.5 is about 1.15%, so the milder measured rate is almost 6 times higher and the stricter one about 32 times higher.

Prompt v2 (Build log, Run 3) gave a wrong main category in 4 of 30 runs (13.3%, all swaps of main and secondary risk) and any failure (F1, F3 or F7) in 8 of 30 runs (26.7%), but I have not measured its token usage.

> **Update 6 December 2026 (after Week 7):** I ran the same 15 snippets twice on Gemini 3.1 Flash-Lite with Prompt v1 unchanged (Build log, Run 4). Main category wrong: 20.0% (6 of 30). Any failure: 43.3% (13 of 30). At 40 analyses a month that is 8.0 errors (€77.00 a month) and 17.3 errors (€166.83 a month), about 17 and 38 times the 1.15% break point. Average tokens over the 30 calls were 294.8 input and 32.4 output (about $0.000122 per call), close to the 316 and 32 used in this file, so I keep 316 and 32 as a slightly conservative baseline. The conclusion below does not change: the error rate decides, and on both models it is far above break-even.


### 3.4 Conclusion

On real inputs, the token cost of the Build is tiny (about €0.0047 a month at 40 analyses), while correction time is thousands of times larger, even with the milder error definition. The error rate is the variable that decides whether the tool pays for itself. Measured on 15 real snippets, the error rate is well above the 1.15% break-even point, meaning correction costs exceed the €9.99 subscription price. However, this does not automatically mean the tool has negative overall value, compared with the 11.5 minutes saved per item in my Week 4 memo, it may still free up time for the consultant.

This is a small sample: 15 snippets I chose, with my own expected answers. The rates could change with more real inputs, and a 50-input test would give firmer numbers. That matches the pilot condition in my Week 4 memo.

## AI use disclosure

I used ChatGPT and Claude to help structure this document, check the calculations and improve the wording. The use case, assumptions, test results and conclusions are my own.
