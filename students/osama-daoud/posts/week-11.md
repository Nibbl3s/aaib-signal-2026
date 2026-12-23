---
week: 11
title: "A Bank Learns Its False-Alarm Rate in Days. A Football Club Needs Years."
author: "Osama Daoud"
beat: "AI in Sports Performance – Scouting, Player Tracking and Injury Prevention"
skill: "Cross-domain transfer"
date: 2026-12-23
---
A bank's fraud model and Zone7's injury model are the same kind of AI. Both turn data into a risk score and raise an alarm that a human acts on. This week I took my ten-skill framework into Belgian retail banking, a sector I had never analysed, and then brought it back to Club Brugge. Every question travelled. Almost none of the answers did, and the difference that matters most for my capstone is one I did not expect: the size of the sample.

## The field trip

Belgian banks reported 586,400 fraudulent transactions worth €369 million in 2025, 35% more than the year before (National Bank of Belgium, its first published figures). KBC's assistant Kate reached 6 million customers, with 82% autonomy in Belgium (KBC, Q4 2025 report), and Belfius runs its chatbot on Mistral. The vendor I examined, Feedzai, claims "62% more fraud detected and 73% fewer false positives than rule-based systems". Week 3 applies. The baseline is an old rule engine and the banks are unnamed, so this is an aspiration until it is shown on a bank's own data.

## The framework, back on my beat

**Cost and cost projection.** The question is universal; the answer is not. A bank scores millions of transactions, so its costs scale with volume and break on investigator headcount. Club Brugge has about 30 first-team players. Compute is irrelevant (my news tool costs $0.000198 per article); the licence and staff time matter, and the question is the price per player.

**Capability and vendor claims.** Both vendors lead with catch rates. Feedzai at least publishes a false-positive figure. Zone7's validation study reports the injuries it caught, not how often it raised an alarm for a player who stayed fit. Same question, but the bank's vendor answers it better.

**Value.** In banking, fraud value is counted in euros per blocked transaction. In my beat, a muscle injury costs about €60,000 in salary (my estimate), but an injury that was prevented leaves no trace. The value is a counterfactual.

**Market mechanism.** This was the hardest skill to transfer. A bank's customers reach it through its own app and itsme; nobody asks an AI which bank should stop their fraud. In my beat, clubs discover vendors through networks and AI answers: ChatGPT named Zone7 first, and my GEO audit scored it 11/18.

**Lock-in, design and attacks.** Lock-in is high in both: Zone7 scored 8/15 with me, and banks depend on vendor consortium data they cannot take with them. Both designs keep a human in the loop, but a bank has seconds to decide on an instant payment, while a physio has until the morning meeting. Bank fraudsters adapt to the model every day. In my Week 9 test, attackers did not need the model at all: one planted sentence in a news article produced a confident card saying Saka was injured.

**Regulation.** This is the biggest flip. The AI Act explicitly keeps fraud detection out of the Annex III credit category. Zone7 on Club Brugge's own players lands in Annex III employment, because players are employees. For the bank, the AI rule that bites is payments law: the new Payment Services Regulation, approved by Parliament on 15 December 2026, moves more fraud liability onto banks.

## Three risks a generalist would miss

1. **Small numbers.** A bank intervenes on a fraction of millions of payments and can measure its false-positive rate within days. Club Brugge has a few muscle injuries a season. One pilot season cannot prove that Zone7 works, whatever number it shows.
2. **The data subject is the employee and the asset.** A player's health data (Article 9) is also his market value. A risk score can follow him into contract talks. A bank customer's data is sensitive, but it does not decide their job.
3. **Interested authors.** Injury news is written by clubs, agents and journalists with motives, especially during transfer windows. The threat is a story, not a hacker.

## The insight

The questions transferred, and so did one habit: always ask for the false-alarm rate. The risk weights and the law did not transfer. The same AI Act lets the fraud model through and puts the injury model in the high-risk tier, because the use decides, not the technology. To advise a bank I would first need to learn payments liability and DORA's rules on outsourcing, and no framework gives you that knowledge. Banking also humbled my own recommendation. The metric I demand from Zone7 only means something with enough cases, and one club has few.

## The question

Should my capstone ask Zone7 for its false-alarm rate pooled across many clubs, as Feedzai pools data across banks, and is that pooling even lawful with players' health data?

*AI disclosure: I used Claude to search sources and structure the post. The choice of sector, the comparison with my beat and the conclusions are my own. Sources: NBB fraud figures via Brussels Times; KBC Q4 2025 report; Mistral case study (Belfius); Feedzai transaction-monitoring page; EBA AI Act factsheet (Nov 2025); Stibbe on PSD3/PSR (Dec 2026).*
