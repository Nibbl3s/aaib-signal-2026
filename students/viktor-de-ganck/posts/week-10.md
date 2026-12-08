---
week: 10
title: "My AI News Desk Is Not High-Risk. One Logging Choice Would Make It High-Risk."
author: "Viktor De Ganck"
beat: "AI as a retail investor's research desk"
skill: "Regulatory reasoning"
date: 2026-12-08
---
A news desk that only labels headlines looks harmless. The EU AI Act judges what a tool's output is used for, not how harmless it looks. One design choice of mine can change that answer.

## The Use Case

Graslei Wealth is my composite Ghent wealth manager with 8 advisors. A function sends about 40 public headlines a day (est.) to Claude Sonnet 5.5, which labels event type, assets and fact or opinion. Advisors read one morning list. No client data enters the pipeline.

## The Classification

**Step 1, prohibited?** No. The bans cover things like social scoring, emotion recognition at work and biometric categorisation. My desk rates news, not people, and reads text only.

**Step 2, Annex III?** I checked all eight areas. Credit (5b) and insurance (5c) are about evaluating people, and my labels describe news. The closest is employment, point 4(b): AI that monitors and evaluates the performance or behaviour of workers. My Week 8 design logs each label, not each advisor, so it stays outside.

**Step 3, product safety (Annex I)?** No.

**Step 4, people or personal data?** Advisors read the labels and headlines contain names, so it lands as low-risk: AI literacy for the advisors (Article 4, since February 2025) and labels shown as "AI-suggested".

**But my Week 9 question changes this.** I asked how I would know whether a poisoned label was already read by all 8 advisors. The obvious answer is to log who opened which item. Add the managing partner's wish to show "which items an advisor skipped or misread" and the desk monitors advisors' behaviour. That is Annex III 4(b): high-risk. The safer design logs only how many advisors saw each label, not who.

## The GDPR Overlap

Headlines are public but name people (CEOs, analysts), so some personal data is processed. Lawful basis: legitimate interest, because sorting public news is necessary for the work and the impact on the people named is minimal. Anthropic is the processor and needs a data processing agreement. Article 22 does not apply, as nothing is decided about a person, and the people named keep their right to object. The bigger GDPR problem is my Week 9 finding: an advisor who pastes a client's situation into a free chatbot sends client data to a provider with no contract. That is the first fix.

## The Timeline and Cost

Already applying: bans and AI literacy (February 2025), transparency (2 August 2026). Annex III high-risk duties apply from 2 December 2027 (Regulation (EU) 2026/1744), and a conformity assessment takes 3 to 6 months, so a high-risk desk would have to start by 2 June 2027.

Cost as designed: about EUR 2,600 to 4,200 (est.) for an AI-use rule, a 2-hour session for 8 advisors, a data protection screening and a lawyer reading the vendor terms. Year 1 then moves from -EUR 2,885 to about -EUR 5,500 to -7,100. If it were high-risk, even the low end of my course example (EUR 95,000) is 12 times my EUR 8,000 integration.

## The Insight

For a small firm the tier is not a fact about the tool. It is a result of design choices. Not logging advisor names costs nothing and keeps a EUR 3,000 compliance job from becoming a EUR 95,000 one. Before building, ask not only "is this legal?" but "what would I have to log to defend it?"

*Dates checked 8 December 2026 against law-firm summaries of Regulation (EU) 2026/1744. Graslei Wealth is a composite; (est.) figures are my assumptions. Drafted with Claude; I chose the logging design and the verdict.*
