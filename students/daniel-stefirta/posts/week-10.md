---
week: 10
title: "Kojima Productions: When Does an AI Handoff Become a Worker-Management Tool?"
author: "Daniel Stefirta"
beat: "AI in Game Production"
skill: "Regulatory reasoning"
date: 2026-12-11
---

# Kojima Productions: When Does an AI Handoff Become a Worker-Management Tool?

A read-only AI can still change what a team works on. If a stand-up brief says animation is blocking gameplay, a producer might move people before checking the ticket. For the EU AI Act, the key question is whether the system summarises work or evaluates the people doing it.

### The use case

A [Kojima Productions project manager](https://www.kojimaproductions.jp/en/Staff-interview-05) describes tracking daily progress and coordinating tasks across teams. My [proposed handoff](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/daniel-stefirta/posts/week-08.md) uses read-only Jira data and Claude Haiku on Amazon Bedrock to draft a dependency brief for gameplay engineering and animation. Leads confirm new blockers, and the producer signs off. The coordination work is real; the AI handoff is my proposal, not a confirmed Kojima plan.

### The classification

I would classify this design as **low-risk**, assuming the brief is used in the EU. [Article 2(1)(c)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) can bring a non-EU provider or deployer into scope when its output is used there. A game being sold in Europe does not establish that an internal brief is used there.

1. **Prohibited practices, Article 5.** The relevant bans apply to providers placing systems on the market or putting them into service, and to deployers using them, as specified for each practice. The brief neither scores workers socially nor infers workplace emotions.
2. **Annex III.** Point 4(b) covers, among other uses, allocating tasks based on individual behaviour or personal traits, and monitoring or evaluating workers. Flagging a dependency between tickets is not the same as ranking staff or recommending assignments based on their performance. I would reassess if the system started doing either.
3. **Annex I.** The brief is neither a regulated product nor a safety component of one. The product-based high-risk route does not apply.
4. **People and data.** A scheduled brief is not a chatbot, but reviewers should know it is AI-drafted. I would identify who is the provider of the assembled system and check whether [Article 50(2)](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) requires machine-readable marking. A visible label is not a substitute if marking applies.

### The GDPR overlap

Ticket notes can contain names, handles or comments about colleagues. [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) territorial scope is a separate check. If it applies, I would consider legitimate interests for necessary coordination only after testing necessity and balancing workers’ rights. I would explain the use to staff and set up routes for access, correction, objection and erasure where applicable. Article 22 does not apply on this design: there is no solely automated decision with legal or similarly significant effects. My [security review](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/daniel-stefirta/posts/week-09.md) puts two fixes first: check what actually leaves Jira, and require lead confirmation because a genuine quote can still support a false blocker.

### Timeline, cost and decision

GDPR has applied since **25 May 2018**, where in scope. Article 50 generally applies from **2 August 2026**; **2 December 2027** is the amended Annex III high-risk date, relevant only if the use is reclassified ([Digital Omnibus](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng), [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113)). For a **1 July 2027** pilot, I would start checks on **1 April**. I budgeted **US$1,850** for scope and DPIA screening ($300), documentation and briefing ($200), oversight and a dry run ($350), a data audit ($400), and legal review ($600).

That brings year one to **US$10,245**, above my US$10,000 cap. I would keep the rules-only brief unless the AI can show enough net review savings to close the gap without cutting safeguards.

*Daniel Stefirta. AI assistance: source research, drafting and editing.*
