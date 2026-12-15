---
week: 4
title: "Is 79% Good Enough? What an AI Inbox Sorter Is Really Worth to a Belgian Webshop"
author: "Miraç Yaldızkaya"
beat: "AI in Customer Service for Belgian and Dutch Webshops"
skill: "Value quantification"
date: 2026-12-01
---

Every Belgian webshop hears the same pitch: let AI sort your customer emails. So I built that tool, tested it on 14 customer messages in Dutch, French and English, and it got 11 right. The real question is not whether 79% sounds good. It is what 79% is worth in euros.

## The candidate

Customer service is where a webshop's value chain leaks time. Every message has to be read and forwarded to the right person before anyone actually helps the customer. My tool reads a message and returns one of five categories: order status, return, product question, complaint or other. It passes the five-criterion filter. It is repetitive (hundreds of messages a day), pattern-based (short texts), error-tolerant (an agent still reads every message) and verifiable (each message has exactly one correct category). The fifth criterion, cost-justifiable, is the one this post tests.

## The numbers

Take a mid-sized shop with 200 messages a day, so 6,000 a month (est.). Sorting one by hand takes about a minute (est.). At the loaded cost of a Belgian support agent, €33 an hour, that is €0.55 per message, or €3,300 a month if the tool were perfect.

It is not perfect, so I calculated with the measured 79%:

| Category | Formula | Per month |
|---|---|---|
| Time saved | 4,740 correct sorts × €0.55 | €2,607 |
| Revenue gained | no measurable effect (conservative) | €0 |
| Cost avoided | already inside time saved | €0 |
| Risk reduced | the tool misroutes complaints, so risk rises | €0 |
| **Gross benefit** | | **€2,607** |

Then the costs. The 21% that go wrong are 1,260 messages a month. If an agent needs two minutes (est.) to notice and re-route each one, that is 1,260 × €1.10 = **€1,386**. The AI itself is almost free: about 250 input and 5 output tokens per message at budget-tier pricing ($0.20 and $1.20 per million tokens) comes to **€0.31 a month**. Add a weekly one-hour spot check (€143) and maintenance (€50), and the running cost is €1,579.

**Net benefit: €1,028 a month, about €12,300 a year.** With an estimated €3,000 setup, the tool pays for itself in 2.9 months.

That looks like a clear yes. But look at which line is biggest: the cost of errors is more than 4,000 times the cost of the tokens. That is the line I tested next.

## The pressure test

What if my estimates are 50% off? If the shop gets half the messages (3,000 a month), the net benefit falls to €418 a month and payback stretches to 7 months. If fixing a wrong sort takes 3 minutes instead of 2, it falls to €335. If both happen at once, only €71 a month is left. The case survives, but only just.

The accuracy is just as fragile. Every correct sort earns €0.55 and every wrong one costs €1.10, so one mistake cancels two successes. That puts break-even at **69% accuracy**, only 10 points below my 79%. At a 50% error rate the shop *loses* €1,843 a month.

So my weakest number is not the 79%. It is the 2 minutes, which I estimated rather than measured: at 3.5 minutes the benefit is zero. And 14 messages that I wrote myself is a small sample, so 79% is an upper bound.

## The insight

The failures were not random. All three sat on the same boundary: complaint versus delivery or return. A customer who had been waiting three weeks for a refund was filed as a normal return. Those are exactly the customers who leave bad reviews, so the real cost of those errors is higher than my €1.10 average.

My conclusion is that this tool is worth a four-week pilot, not a purchase. The pilot should measure two things on real messages: the accuracy, and how long it really takes an agent to fix a wrong sort. It should also compare the tool against the free option, a simple "What is your question about?" dropdown in the contact form.

## The question

If a webshop can get most of this value from a free dropdown menu, what exactly is the AI being paid for?

---

*AI disclosure: Claude (Anthropic) helped me structure the value calculation, check the arithmetic and draft this post. The test results come from my own Build runs.*
