---
week: 11
title: "Same AI, Different Question: What a Bank Taught Me About My Agency"
author: "Nina Deiter"
beat: "When does AI actually help project managers in creative agencies, and when does it get in the way?"
skill: "Cross-domain transfer"
date: 2026-12-20
---

# Signal Post 11 – Same AI, Different Question

**Beat:** When does AI actually help project managers in creative agencies, and when does it get in the way?

## Hook

This week I ran my ten-skill framework on Belgian retail banking, then turned it back on my own sector. Every skill still worked. But the question that decides the case was a different one in each sector.

## The framework, applied to creative agencies

I took KBC and Belfius as my comparison. KBC runs its own assistant, Kate, and says in its 2025 award entry that Kate handles more than 600,000 queries a month. Belfius built its chatbot on Mistral and even invested in Mistral. Here is how the same ten questions land in a creative agency like Mutabor, using my Feedback-to-Task Assistant.

**Cost and cost projection.** Tokens are not the issue in either sector. My tool costs about $0.29 a month for 300 calls. In both sectors the money sits in people and in mistakes.

**Capability skepticism.** This is where agencies differ. Creative feedback is vague by nature. "Can it feel more premium?" is not a task. My tool turned an ambiguous German comment into a task instead of asking back. A bank chatbot answers clearer questions about money and contracts.

**Vendor claims.** Same pattern in both sectors. Mistral's Belfius story comes from Mistral. Langdock, which Mutabor uses, says its app and "most models (configurable)" run in the EU. Most is not all. In both cases the only real proof is your own test or the contract.

**Value.** Banks publish volumes, not savings. In an agency I can ask the people who do the work. Two project managers at Mutabor estimate that one piece of client feedback takes about 15 minutes without the tool and about 10 with it. That is five minutes saved, an estimate, not yet timed.

**Market mechanisms.** Banks need AI answers to describe their products correctly. Agencies need to be named at all, because new clients increasingly ask AI who to hire. Mutabor scored 14 out of 18 in my Week 5 GEO audit, visible but not consistent.

**Lock-in.** Belfius chose lock-in on purpose by investing in its vendor. An agency buys tools and wants to stay flexible. I scored Langdock 5.5 out of 15 in Week 7, a medium risk to keep small, not a strategy.

**Design, attack surface and regulation.** Human in the loop is the default in both sectors. But the risk tier splits. A bank chatbot is limited risk, and credit scoring is high-risk under Annex III, with the NBB and FSMA watching on top. My tool is low-risk with no sector regulator. Yet for a team of five, even low-risk compliance costs €2,100 to €2,940 once.

## Sector-specific risks

Three risks belong to agencies, not banks.

First, **ambiguity becomes action.** Clients give feedback in moods and metaphors. If the AI turns "unclear" into a confident task, a designer spends an hour on the wrong thing. At my 9.1% error rate and ten minutes per fix, errors already cost about one minute per feedback.

Second, **the client writes part of the prompt.** Feedback comes from outside. In Week 9 I hid an instruction in a client comment, and it made the task disappear in two out of two runs. A bank also faces attacks, but its customers do not feed text straight into a project manager's task list.

Third, **small teams carry fixed costs alone.** A bank spreads compliance over millions of users. Five project managers do not. If the real saving is half the estimate, compliance takes ten to fourteen months to pay back instead of three to four.

## The insight

The framework travels. The decisive question does not. Our class saw the same in other sectors. In manufacturing the cost gap between a missed defect and a false reject decides the design. In logistics there is no written ground truth to test against. In banking it is "does the AI touch a decision about a person's money?", because that sets the risk tier and everything follows from it. In a creative agency it is "does the tool save more time than its mistakes cost?" With 15 minutes going down to 10, the answer looks like yes, about five times more saved than lost. But that rests on two estimates, not a stopwatch. My next step is to time real feedback rounds before anyone scales this.

## The question

If you work in a small team, which number decides your AI case: the time it saves, or the time it takes to fix what it gets wrong?

---

*AI use note: I worked with Claude on this post. The sector choice, the project manager estimates and the numbers from my Build and earlier weeks are my own. Claude helped me structure the comparison, checked the sources on KBC, Belfius, Mistral and Langdock, and drafted the text from my notes. I checked every figure and claim myself.*

*Sources: Qorus-Infosys Finacle Banking Innovation Awards 2025 (KBC Kate entry), Mistral AI customer story Belfius, Brussels Times (Belfius invests in Mistral, 2024), Langdock security page and DPA (accessed December 2026), my Signal posts 6, 7, 9 and 10, Build log.*
