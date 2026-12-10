---
week: 4
title: "Is 79% Good Enough? What an AI Inbox Sorter Is Really Worth to a Belgian Webshop"
author: "Mirac Yaldizkaya"
beat: "AI and customer service for Belgian webshops"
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

Every correct sort earns €0.55. Every wrong sort costs €1.10. One mistake cancels two successes, which puts the break-even point at **69% accuracy**. My tool is only 10 points above it.

At a 50% error rate, the shop *loses* €1,843 a month. And the case is even more sensitive to time than to accuracy: if fixing a misrouted message takes 3.5 minutes instead of 2, the net benefit drops to zero. So my weakest number is not the 79%. It is the 2 minutes, which I estimated rather than measured. On top of that, 14 messages is a small sample: the true accuracy on real customer mail could plausibly lie anywhere between 60% and 90%.

## The insight

The failures were not random. All three sat on the same boundary: complaint versus delivery or return. A customer who had been waiting three weeks for a refund was filed as a normal return. Those are exactly the customers who leave bad reviews, so the real cost of those errors is higher than my €1.10 average.

My conclusion is that this tool is worth a four-week pilot, not a purchase. The pilot should measure two things on real messages: the accuracy, and how long it really takes an agent to fix a wrong sort. It should also compare the tool against the free option, a simple "What is your question about?" dropdown in the contact form.

## The question

If a webshop can get most of this value from a free dropdown menu, what exactly is the AI being paid for?

---

*AI disclosure: Claude (Anthropic) helped me structure the value calculation, check the arithmetic and draft this post. The test results come from my own Build runs.*
