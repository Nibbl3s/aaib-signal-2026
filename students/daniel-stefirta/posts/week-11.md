---
week: 11
title: "A Real Ticket Quote Can Still Make a False Blocker"
author: "Daniel Stefirta"
beat: "AI in Game Production"
skill: "Cross-domain transfer"
date: 2026-12-19
---

# A Real Ticket Quote Can Still Make a False Blocker

In my Belgian customs lab, I learned that a tariff code can exist in [TARIC](https://taxation-customs.ec.europa.eu/online-services/online-services-and-databases-customs/eu-customs-tariff-taric_en) and still be wrong for the goods. A game-production brief can make the same kind of mistake: it can quote a real ticket and still invent a blocker. The same framework catches both errors, but only if you know what would make the answer right in each sector.

### Ten skills, one production handoff

My case is a proposed gameplay-to-animation handoff at Kojima Productions. A [studio interview](https://www.kojimaproductions.jp/en/Staff-interview-05) confirms that project managers coordinate across teams, not that Kojima uses Jira or plans to pilot my design.

1. **Cost literacy.** Price a usable brief, not a model call. At 20 briefs a day, my [handoff model](week-08.md) estimates about US$15 a year for inference and US$2,279 for review. Review time comes from my Classifier exercise, not this workflow.
2. **Capability skepticism.** Unlike scanned customs forms, the tracker already contains structured links. Use those first. Test AI only on dependencies stated in notes but missing from those links.
3. **Vendor claim detection.** [Customaite’s reported 50–75% time reduction](https://www.customaite.ai/blog/the-invisible-paper-chain-in-todays-customs-document-flow) describes selected flows. A tracker assistant’s demo is similarly weak evidence: ask whether it catches verified blockers on approved tickets and count the time spent fixing it.
4. **Value quantification.** Compare both approaches on the same tickets. Measure minutes through producer sign-off and record missed and false blockers separately. A faster draft is not a saving if it sends an animator onto the wrong task.
5. **Market mechanism thinking.** My [Room 8 Studio audit](week-05.md) found it in four completed AI answers to unbranded queries. That shows one route onto an outsourcing shortlist, not sales. A studio buyer needs relevant credits and pipeline fit, not a broker’s customs expertise.
6. **Cost projection.** Doubling volume from 20 to 40 briefs a day lifts my estimate from US$8,395 to US$10,690 before compliance. The people who can verify blockers are also busy shipping the milestone.
7. **Lock-in detection.** Export issue IDs, links and review history. My unchanged [Classifier prompt](week-07.md) produced zero parser-accepted exact matches in 30 local runs. That is a portability warning, not a handoff result.
8. **Design defense.** Draft from approved notes, show the source ticket, and require lead confirmation and producer sign-off. If validation fails, show existing links instead. Never let the draft edit the schedule.
9. **Attack surface thinking.** Treat ticket text as untrusted. Check what leaves the tracker and verify what the quote actually proves. Read-only access cannot prevent a misleading brief from changing priorities.
10. **Regulatory reasoning.** Customs has a statutory accuracy obligation under [Article 15 of the Union Customs Code](https://eur-lex.europa.eu/eli/reg/2013/952/oj/eng). For EU use, I assessed the [ticket-only handoff](week-10.md) as low-risk under the AI Act. Check GDPR scope separately and minimise personal data in the brief.

### Three risks a generalist could miss

**False critical-path signals.** “Animation needs a first pass” does not mean gameplay engineering is blocked. A producer who acts on the stronger claim could pull a specialist off work that really is on the critical path. The reviewer needs to confirm both the dependency and when it matters, not just check that the source quote exists.

**Pre-release disclosure.** A plain-text ticket can reveal an unannounced mechanic or a reveal date even if no attachments leave the tracker. Removing names is not enough. I would review which fields leave the project and who can open the resulting brief.

**Worker assessment by scope creep.** A summary of which tickets are waiting on animation is different from a scoreboard of who is supposedly holding up the team. If managers start using it to evaluate workers or allocate work based on individual behaviour, the [EU AI Act’s Annex III](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) analysis may change. I would stop and reassess before adding either feature.

### What transfers

Three rules survived the sector change: price review and exceptions, compare against the simplest viable baseline, and keep source evidence, approval and fallback outside the model. What did not transfer was the authority to say something was correct. In customs, classification can depend on details such as material composition that the invoice does not establish. In game production, a dependency can hinge on whether a rough animation pass is enough for engineering to proceed. Before advising either team, I would ask the reviewer for real borderline examples and find out when they escalate rather than decide. That is the part the framework tells me to investigate but cannot answer for me.

For my capstone, what kinds of mistakes would make a producer reject an AI-assisted workflow even if it saves time on average?

*AI assistance: Runable helped with source research, arithmetic and drafting. The handoff and cost estimates are proposals, not results from a Kojima pilot.*