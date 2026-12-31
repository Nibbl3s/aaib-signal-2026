---
week: 11
title: "In a Webshop, an AI Mistake Costs Minutes. In a Factory, It Can Cost a Recall."
author: "Miraç Yaldızkaya"
beat: "AI in Customer Service for Belgian and Dutch Webshops"
skill: "Cross-domain transfer"
date: 2026-12-31
---

For ten weeks I asked the same questions about one use case: an AI that sorts customer messages for a Belgian webshop. In Week 11 I asked them about a factory floor instead: AI cameras that check car parts for defects, the kind of work done for automotive customers by Belgian suppliers such as VCST in Sint-Truiden and Bekaert in Zwevegem. The questions stayed the same. Almost every answer changed.

## My framework, applied to my own beat

My classifier reads a customer message in Dutch, French or English and chooses one of five queues. Here is what my ten skills say about it today:

- **Cost:** pay per message. About 439 input tokens per message, about €0.63 a month for 6,000 messages, measured on Gemini.
- **Capability:** 10 of 14 test messages right on Gemini (71%), 79% on ChatGPT, 50% on a local model. My own test set, so an upper bound.
- **Vendor claims:** helpdesk vendors sell "automatic tagging", rarely with an error rate for complaints.
- **Value:** about €278 a month net at 71% if fixing an error takes 2 minutes. At about 2.3 minutes per error the gain is gone.
- **Market:** customers find webshops through Google and AI search, so good help pages can prevent questions.
- **Cost projection:** the break point is about 32 messages a day; above it, fix time decides everything.
- **Lock-in:** my data and code are portable (7/15). What I cannot take with me is the quality.
- **Design:** five layers, about €194 a month. An agent sees every label and can change it with one click. If the AI stops, everything goes to one general queue.
- **Attacks:** 2 of my 4 attacks worked: a fake "end of message" that turned a complaint into OTHER, and a request that made the model print its instructions.
- **Regulation:** minimal risk under the AI Act; the GDPR is where the work is.

The pattern: the AI is cheap, the mistakes are not, and a person catches them afterwards. My weakest number is the time that correction takes: in my own simulation, spotting and fixing a wrong label took about 15 seconds, but I have not measured it inside a real helpdesk yet.

## What changed in the factory

In the factory, the same ten questions gave different answers. The unit is one inspected part, not one token. The money is spent up front on cameras and edge computers, not per call: my estimate was about €0.023 per part. The vendor I looked at, Robovision from Ghent, promises to detect "even the most subtle defects" 24/7, but I found no published miss rate. Regulation moves from customer data to product safety, the automotive quality standard IATF 16949 and, if the cameras also film workers, Belgian collective agreement nr. 68.

The biggest change is the cost of a mistake. A good part thrown away costs about €40. A defective part that ships can lead to a recall worth six figures. In my webshop, the gap is small: most errors cost a few minutes of an agent's time, and the worst one, a complaint in the wrong queue, costs a customer some extra waiting. In the factory, the two errors differ by a factor of thousands. So the human cannot sit at the end of the line correcting mistakes; the human must sit inside the line, checking every uncertain part before it ships or is scrapped.

## The transfer insight

The questions are universal: what does one unit cost, what number is the vendor not giving, where are you locked in, what happens when the AI is wrong. The answers are not. The single most useful question turned out to be: do the two kinds of error cost the same? In my webshop they are close enough that a human can fix errors afterwards. In the factory they are not, so the whole design changes. I will ask that question first in every new sector.

**Question for readers in other sectors:** in your work, which costs more: an AI that raises a false alarm, or an AI that misses something?

---

*Sources: my Week 11 field sheet (14 December 2026) with VCST, Bekaert and Robovision's public website claims; my Build log (Runs 4–6) and Week 4, 6, 7, 8, 9 and 10 work. Factory figures are my own estimates from the class brief.*

*AI disclosure: Claude (Anthropic) helped me structure the comparison and draft this post. The sector choice, the field sheet answers in class and the Build tests are my own.*
