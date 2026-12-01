---
week: 6
title: "How Much Does My AI Market-Entry Risk Detector Cost?"
author: "Subhan Naeem"
beat: "AI in Business Consulting"
skill: "Cost projection"
date: 2026-11-12
---

Consulting firms are adding AI to speed up market-entry screening, and the API bill looks tiny. But the number on the pricing page is not the number that decides whether a tool works. I modelled my own, then measured it, to find out which one is.

## The use case

My AI Market-Entry Risk Detector reads information about a potential market and classifies it as Political, Economic, Legal/Regulatory, Operational or No Major Risk, with a one-sentence explanation. I assume an international consultant runs it three times a day, or 90 analyses a month, and pays a hypothetical €9.99 per month. I also assume €150 of fixed monthly costs.

## The numbers

I ran my own prompt on a real snippet (a Credendo note on Türkiye) through Google's Gemini 3.1 Flash-Lite ($0.25 input and $1.50 output per million tokens) and read the usage object: 316 input and 32 output tokens. That is $0.000127 per analysis, about €0.011 per consultant per month (at $1 = €0.92). My earlier estimate of 850 input tokens was more than double the measured figure, though I measured only one snippet.

**Projection** (3 analyses per user per day, 30 days, $1 = €0.92)

| Consultants | Analyses/day | API cost/month | API cost/year | Revenue/month |
|---|---:|---:|---:|---:|
| 10 | 30 | €0.11 | €1.26 | €99.90 |
| 100 | 300 | €1.05 | €12.62 | €999 |
| 1,000 | 3,000 | €10.52 | €126.19 | €9,990 |
| 10,000 | 30,000 | €105.16 | €1,261.87 | €99,900 |

Even at 10,000 consultants the API bill is about €105 a month against €99,900 of revenue. On the course's Standard tier ($2/$12) it would be about €841 a month, and on Premium about €2,103.

**The break point:** fixed costs make me break even at 16 paying consultants on every tier. Per user, API cost alone would only exceed the €9.99 price at about 2,850 analyses a day on Flash-Lite, or about 140 on Premium, against my assumed three. So volume is not what breaks this product. Errors are.

I then tested my prompt on 15 real snippets from published sources, each run twice, with my expected answers committed before running. The main category was wrong in 2 of 30 runs (6.7%), and the answer needed fixing in 11 of 30 runs (36.7%), mostly because the tool dropped a second risk. If a consultant needs 10 minutes to fix an error at a loaded €57.75 per hour (€9.63 per error), a 6.7% error rate on 90 analyses a month means about 6 errors and €58 of correction time, against a €9.99 price. The real break point is an error rate of about 1.2%, roughly one error per consultant per month, so even the milder rate is almost six times higher. The consultant, not me, pays that cost, so it would show up as churn rather than on my invoice.

A caution: I measured the error rates with ChatGPT and the tokens with Gemini, and 15 snippets is a small sample.

## The insight

AI processing is almost free here; trust is the expensive part. On cases I wrote myself the tool scored 18 of 18, which looked perfect, but on real text it was far above the break-even error rate. Proving a rate below 1.2% would take roughly 260 error-free test inputs, and I have 15. A builder in consulting should budget for testing and human review before optimizing token prices.

## The question

How can consulting firms measure whether an AI tool is reliable enough for real market-entry decisions, and how many test cases are enough?



## Disclaimer
*Sources: AI Pricing Reference (course snapshot, 7 September 2026) and Google AI pricing, my live API call on 30 November 2026, my Risk Detector prompt and Set B test results (15 real snippets, see my Build log), Week 4 consultant cost assumption. Subscription price, fixed costs and analyses per day are my assumptions. Updated on 30 November 2026 to replace estimated token counts and error rates with measured ones. Error rates were measured with ChatGPT and token counts with Gemini 3.1 Flash-Lite.*

*AI disclosure: I used ChatGPT and Claude to help structure this document, check the grammar and improve the wording. The use case, assumptions, and the content are my own.*
