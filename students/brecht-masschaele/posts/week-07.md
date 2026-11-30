---
week: 7
title: "Rent the Seat, Own the Files: A Lock-in Audit of the Coach Hub"
author: "Brecht Masschaele"
beat: "AI in International Management"
skill: "Lock-in detection"
date: 2026-11-23
---

## Hook

Artevelde runs on Microsoft 365, but M365 couldn't build the AI tools my BAP coaches need. So I built them on Claude. Before buying 40 seats, I checked whether we could still leave. 🔒

## The Use Case

The Coach Hub gives BAP coaches five AI tools: Research Plan feedback, a Socratic coach, a feedback checker, a source checker and draft emails. They run as Claude skills inside two linked hubs (Coach Hub and Coordination Hub) and a dashboard. Scale: 250 students a year, 40 coaches, 21 paid hours per student. The problem it solves: too much of those hours goes to admin, and feedback differs widely between coaches. The plan is one Claude Team seat per coach. The data is student documents, coaching chats and a worklist kept in M365.

## The Decision

1. **Competitive advantage?** No. Ours is the coaching and the BAP framework, not the AI engine. Any university can buy the same model.
2. **Commoditized, with good off-the-shelf solutions?** Yes, just not inside M365. **Stop: Buy**, from a second vendor.

The last three questions agree: one vendor covers all five text tools, our needs change in content rather than capability, and we have no AI engineers.

Building our own "Artevelde AI coach" would sound impressive, but we have no developers to maintain it. So buy, with a split: we rent the seat but own the files. That means skills as plain SKILL.md (an open standard), the rubric, the test set and the hubs' HTML. The data stays in M365, and Claude only reads it.

## The Lock-in Scorecard

Sources read on 16 November 2026.

| Dimension | Score | Evidence |
|---|---|---|
| Data portability | 1 | Owner self-service export; member exports exclude files. Worklist stays in M365. |
| API stability | 2 | 60 days' notice before a model retires, but for the API. No stated notice for model changes in the app. |
| Pricing control | 2 | $20/seat/month, may change "at Anthropic's discretion". No seat notice period. |
| Feature dependency | **2** | Skills port easily. The hubs don't: hosting, sharing and their "Sync now" link are Claude-only. |
| Migration cost | 1 | About 115 hours, 6–8 weeks. |
| **Total** | **8/15** | **Moderate** |

**The highest risk is the hubs, not the AI tools.** The skills would move in a day. But where the hubs run, who can open them and how coach ticks reach the coordinator all depend on Claude. M365 can't take them over, so my standard tool isn't my exit. The fix: keep the hub HTML in my own folder and test one rebuild elsewhere.

## The Migration Path

If Anthropic tripled the price, 40 seats would go from €8,832 to €26,496 a year. Painful, but the time saved is worth about €78,000.

Switching to Gemini: skills 10 h, re-testing 15 h, rebuilding hubs and dashboard 40 h, retraining coaches 40 h, coordination 10 h. That's 115 h × €55.25 ≈ €6,350, plus €736 for a month of overlapping seats.

The performance cost is still unknown until I run my test set on Gemini. That's my first action.

## The Insight

In higher education, the institutional standard sets the exit. When M365 can't do the job, every useful tool becomes a second vendor, and the lock-in moves into what you build on top. The exit window is the calendar: a forced switch during semester 2 (180 students) would cost more than €7,100 in coaching quality. My 90-day actions are deliberately small: keep every file outside the vendor, measure Gemini on the test set before February, and only switch between semesters.
