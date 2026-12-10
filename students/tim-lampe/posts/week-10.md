---
week: 10
title: "When the Comps Tool Meets the Law: Classifying AI Peer-Group Selection"
author: Tim Lampe
beat: AI in M&A Valuation
skill: Regulatory reasoning
date: 2026-11-20
---

In M&A valuation the peer group decides the answer. Valutico's own guidance says the choice of comparables has a huge impact on the result, so vendors now sell AI-powered peer selection. The legal question sounds academic until a client asks who is accountable for the screen.

## My gut was right on 5 of 10

Before using the framework, I classified ten AI use cases by instinct. Afterwards I walked each one through the decision tree. Result: 5 exactly right, 3 partly right, 2 wrong. The pattern is clear. I judged by how fair or risky a tool feels. The AI Act judges by what the tool is used for. Facial recognition at a stadium is my example: I called it low-risk because of the safety benefit, but it is high-risk under Annex III point 1, and GDPR Article 9 makes it very hard to run lawfully.

## The use case

An advisory firm lets an AI system propose comparables. The analyst enters a target's description and key metrics, and the system returns candidates labelled comparable, not comparable or unclear, with reasons. Valutico advertises this across 50,000+ listed companies; my Build does the same in small. A human analyst reviews the output.

## The classification

The AI Act regulates uses, not technology, so I walked four steps:

1. Prohibited? No. Nothing scores people on social behaviour, reads emotions or categorises biometrics.
2. Annex III? No. I checked all eight areas. The closest are employment (point 4) and creditworthiness (point 5b), but both concern natural persons, and this tool judges companies.
3. Safety component of a regulated product (Annex I)? No.
4. Does it interact with people or generate content? Yes. An analyst chats with it and it writes text, so Article 50 transparency applies, and so does the AI literacy duty of Article 4, softened on 27 July 2026 to "take measures to support".

Result: low-risk, with transparency duties. But this holds only for this use. Point the same engine at a target's management team or a founder's creditworthiness and Annex III is back on the table. Under Article 25, changing the intended purpose can even turn a deployer into a provider.

## The GDPR overlap

My test inputs are company-level data only, so the Build needs no lawful basis. In real deals, annual reports name executives and shareholders. Then the minimum is legitimate interest (Article 6(1)(f)) with a short written assessment, a processor contract with the model provider and no-training settings. Article 22 is not in play, because no automated decision is taken about a natural person.

## Timeline and cost

Enforceable now: the prohibitions (since February 2025, up to €35M or 7%), Article 4, and Article 50 since 2 August 2026 (up to €15M or 3%). The Annex III date, 2 December 2027, matters only if the use changes. I found no published AI Act fine (late September 2026), but the GDPR is biting: the Dutch authority fined Uber about €825M in August for automated decisions. My own estimate for a mid-size advisory firm is €11,000 to €33,000 in year one, then €2,000 to €5,000 a year. If the use were high-risk, the course benchmark is €95,000 to €240,000.

## The insight

Minimal risk is the result of checking, not a default. The expensive moment is the day someone adds "and also screen the management team". Classify the use, not the tool, and re-run the tree whenever the use changes. For valuation teams, that means a written classification memo before the first client deliverable.


*AI disclosure: I drafted this post with Claude Sonnet 5.5. What I decided myself: the use case and its classification, my ten gut calls (written before the framework and reported unchanged, including the two wrong ones) and the cost range, which is my estimate. The figures and sources were checked against my Build log and the sources named above.*
