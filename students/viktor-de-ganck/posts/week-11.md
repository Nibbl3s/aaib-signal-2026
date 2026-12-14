---
week: 11
title: "A Hotel Bot's Answer Can Bind the Hotel. My News Desk's Label Must Never Become Advice."
author: "Viktor De Ganck"
beat: "AI as a retail investor's research desk"
skill: "Cross-domain transfer"
date: 2026-12-14
---
This morning I took my ten-question framework into a sector I had never analysed: a 40-hotel chain that wants AI to answer 6,000 guest messages a day. Every question worked. The answers did not, and the hardest break showed me a risk in my own beat that I had treated as a quality problem.

## The Framework Application

In the hotel case the most dangerous output is a promise. A bot that confirms a refund can bind the hotel: a Canadian tribunal held Air Canada liable for its chatbot's answer. If one message in 1,000 makes a EUR 50 promise (est.), errors cost the chain EUR 109,500 a year, over twice the EUR 50,000 it saves. My news desk for Graslei Wealth (my composite Ghent wealth manager, 8 advisors) promises nothing. Its dangerous output is quieter: a label that turns a rumour into a fact, or a fact into a reason to trade.

In finance, the questions held and the answers moved:

| Skill | Universal question | Answer in my sector |
|---|---|---|
| Cost literacy | Tokens x volume x price | Tokens about EUR 11 a year (est.); news licences and compliance cost more |
| Capability skepticism | Where does it fail? | Mixed items (a bid plus an analyst's remark); a wrong label looks like a right one |
| Vendor claims | Out of what? | Perplexity's retail page promises "accurate" answers "to any question"; the checkable claims sit in the paid tier |
| Value | In the sector's own metric | Advisor reading time, and rumours kept out of client calls |
| Market mechanism | Who controls access? | The broker app: Robinhood puts free AI "Digests" on stock pages, as Booking.com ships AI replies to hotels |
| Cost projection | What at 10x? | Label each item once; volume peaks on rate decisions, when errors cost most |
| Lock-in | What does leaving cost? | Low: the prompt and test set are mine; the news licence is stickier |
| Design defense | Defend each choice | Three fixed labels, no "buy" or "sell", opinions in their own section |
| Attack surface | Which of the four threats? | Feed text written by strangers, some profiting from a price move |
| Regulation | AI Act, GDPR, sector rules | AI Act low-risk; MiFID II, market abuse rules and, for a licensed investment firm, DORA carry the weight |

Hospitality changed my design. My Build is now a local MVP website that returns three labels and says it does not answer questions: a chat box invites "should I sell?", and answering that turns a label into advice.

## Sector-Specific Risks

1. **Opinion shown as fact is a legal line, not only an accuracy score.** Once an advisor passes a labelled item to a client inside a recommendation, ESMA expects facts to be clearly separated from interpretations, estimates and opinions (Market Abuse Regulation, Article 20). My fact or opinion label sits on that line; a generalist would score it as one field of three.
2. **The advice perimeter.** Under MiFID II, a recommendation becomes investment advice when it is presented as suitable for a person or is based on their circumstances. A label is information. A label plus a client's portfolio, pasted into a chatbot, is advice from a tool nobody approved.
3. **Attackers with a profit motive.** A hotel attacker wants a free upgrade. A planted line in a press release wants a price move, delivered to 8 advisors at once. A generalist files that under IT security; here it overlaps with market manipulation.

## The Insight

The method transfers: price the whole unit, ask every vendor "out of what?" and find who controls the customer. What does not transfer is where the risk sits, because risk follows what the output touches. A hotel bot's output touches a contract, so its design blocks promises. My output touches an investment decision, so my design must block the step from "what happened" to "what to do". To advise in a new sector, I would first look for its version of that step: the moment a harmless output becomes binding, unsafe or regulated. Before today I would have started with accuracy. My weakest point: these legal lines are my reading of ESMA guidance and law-firm summaries, not legal advice.

## The Question

For my capstone memo: if Graslei's advisors use the labels with clients, is the desk an information tool or part of the advice process, and who signs it off?

*Hospitality evidence from in-class field work, 14 December 2026; sources on Canvas. Graslei Wealth is a composite; (est.) marks my assumptions. Drafted with Claude from my field sheet; I chose the sector, the angle and the conclusions.*
