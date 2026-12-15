---
week: 6
title: "My AI Costs 31 Cents a Month. Its Mistakes Cost 1,386 Euros."
author: "Miraç Yaldızkaya"
beat: "AI in Customer Service for Belgian and Dutch Webshops"
skill: "Cost projection"
date: 2026-12-02
---

When people ask what AI costs, they mean the bill from OpenAI or Google. So I sent my own tool to a real API and read the receipt. The answer surprised me: the AI is almost free. Everything around it is not.

## The use case

My Build sorts customer messages for a webshop into five queues: order status, return, product question, complaint or other. A mid-sized Belgian webshop gets about 200 messages a day (est.). I made a real call with Hoppscotch to Google's gemini-3.1-flash-lite, using my own prompt and one of my test messages.

## The numbers

The response showed 218 input tokens and 1 output token. At the course pricing snapshot (7 September 2026: $0.25 input and $1.50 output per million tokens), one message costs $0.000056. For one webshop, 6,000 messages a month cost **€0.31**.

Scaled to webshops as users, at 200 messages each per day:

| Users | Calls/day | Token cost/month | Token cost/year |
|---|---|---|---|
| 100 webshops | 20,000 | €31 | €371 |
| 10,000 webshops | 2,000,000 | €3,091 | €37,094 |

Even the Premium tier would only cost €6.18 a month for one webshop. Compare that with a reply-drafting tool: my second call, asking Gemini to write a Dutch email, used only 66 input tokens but 99 output tokens. That made it three times more expensive per call, because output tokens cost six times more. A tool that answers in one word is cheap by design.

But my tool is wrong 21% of the time (3 of 14 test messages in Week 2). Every wrong sort costs an agent about 2 minutes to fix (est.), or €1.10 at a €33 loaded hourly rate. For one webshop that is 1,260 errors and **€1,386 a month**: about 4,500 times the token bill. At 100 webshops the error cost is €138,600 a month against €31 in tokens.

## The break point

Per message, a correct sort saves €0.43 of agent time, an error costs €0.23 and tokens cost almost nothing. That leaves €0.20 net per message. Against €193 a month in fixed costs for oversight and maintenance, the tool breaks even at about **32 messages a day per webshop**. To also earn back a €3,000 setup within a year, a shop needs about 73 a day.

This break point rests on one calls-per-user assumption (200 messages a day per webshop) and two estimates: 79% accuracy and 2 minutes per fix. A small shop with 20 messages a day would lose money every month, whatever the AI costs. Above the break point, volume is not the danger. If a fix takes 3.8 minutes instead of 2, the net value per message drops to zero and no volume can save it.

The token bill never even reaches the 10% warning zone: €0.31 against about €2,600 of agent time saved. Even in the worst case, where the unit cost doubles, it is €0.62 a month.

## The insight

The real call also confirmed my biggest problem. Gemini made the same mistake as ChatGPT: a customer who had waited three weeks for a refund was filed as a normal return. Two models, same error, so the problem is my prompt, not the model. And since Premium costs only €5.87 a month more, it would pay for itself if it prevented just six errors a month. For this tool, the cheapest model is not automatically the cheapest choice. So my next step is not a cheaper model but a better prompt: version 2 targets the complaint boundary where both models failed.

## The question

If the AI bill is a rounding error, why do vendors sell AI on price instead of on error rates?

---

*AI disclosure: Claude (Anthropic) helped me plan the API calls, check the cost calculations and draft this post. The token counts come from my own calls in Hoppscotch on 2 December 2026.*
