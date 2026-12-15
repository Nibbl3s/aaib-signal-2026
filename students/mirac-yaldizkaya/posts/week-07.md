---
week: 7
title: "I Can Leave My AI Vendor in 8 Seconds. It Would Cost Me Everything."
author: "Miraç Yaldızkaya"
beat: "AI in Customer Service for Belgian and Dutch Webshops"
skill: "Lock-in detection"
date: 2026-12-03
---

Most lock-in stories are about data you cannot export or prices you cannot refuse. My AI tool has neither problem. I tested what leaving would cost, and the trap turned out to be somewhere else.

## The use case

A mid-sized Belgian webshop receives about 200 customer messages a day in Dutch, French and English (est.). My Build sorts each one into five queues: order status, return, product question, complaint or other. It runs on Google's gemini-3.1-flash-lite: one prompt in, one word out, about €0.31 a month in tokens.

## The decision

Walking the five questions: sorting messages is not the shop's competitive advantage, so no reason to build something big. Helpdesk tools sell auto-tagging, but my whole "product" is one prompt and a test set, which a web developer can run for 31 cents a month. When building means writing one prompt, buying rents something you could own. My choice is a thin build: my own prompt and test set, on a rented cloud model, behind a small wrapper.

## The lock-in scorecard

| Dimension | Score | Evidence |
|---|---|---|
| Data portability | 0 | API is stateless; prompt, test set and logs live in my own Git |
| API stability | 2 | My model's listed shutdown date is 7 May 2027, the "earliest possible" date, with no fixed notice period |
| Pricing control | 2 | List price, no contract; changes after 30 days, continued use is consent |
| Feature dependency | 2 | No abstraction layer yet, and my prompt assumes a strong cloud model: it drops from 79% to 50% on a small local model |
| Migration cost | 1 | About two working days to another cloud model, see below |
| **Total** | **7/15** | Moderate risk |

Reading the terms also showed that a Belgian shop cannot use Google's free tier at all: apps serving EEA users must use the paid service.

Three dimensions score 2. The most urgent is API stability: the model I measured everything on already has an end date five months from now. The most surprising is feature dependency, because my prompt contains nothing vendor-specific. The dependency is on capability, not on features.

## The migration path

So I tested leaving. I ran my 14 test messages, twice each, on llama3.2, an open model on my own iMac. It took 8 seconds, cost nothing, and no customer message left my computer.

It scored 50%. The cloud model scored 79%. Worse, it failed differently: it never chose "order status" once, so "where is my package?" became a product question. My break-even is 69%. Switching would turn about +€1,028 a month into about −€1,843.

The realistic exit is another cloud model, not my own. That costs about 14 developer hours: 4 for a thin wrapper that can call Gemini, OpenAI or a local model with the same prompt, 2 to re-run the test set, 8 to tune the prompt for the new model. At the course's loaded rate of €63 an hour for a developer, that is about €880, plus a week of parallel running with an agent checking the results. After that, a monthly test run on the backup model keeps it warm. An open standard such as MCP would not change much here: I connect no tools, and the real risk is quality.

## The insight

In customer service AI, lock-in hides in quality rather than in contracts. My data is free, my code is portable and the price could triple without hurting. What I cannot take with me is the 79%. That makes my test set the most valuable thing I own: it is the only way to know in one day whether a replacement is good enough before my vendor decides for me.

---

*AI disclosure: Claude (Anthropic) helped me read Google's terms, structure the scorecard and draft this post. The local model results come from my own test run on 3 December 2026.*
