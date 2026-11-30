---
week: 2
title: "The Best AI Decision I Made This Week Was a COUNTIFS"
author: "Brecht Masschaele"
beat: "AI in International Management"
skill: "Capability skepticism"
date: 2026-10-09
---

## Hook

I coordinate internships abroad and individual Bachelor Projects (BAP) for about 76 International Management students at a Belgian university of applied sciences. This week I kept building our AI-powered Coordination Hub: role-based views, personalised Outlook drafts, an "Ask the hub" chat. Yet the most useful fix of the week contained zero AI. 🙃

## The Case

Our worklist has a "Numbers" tab: students per programme, abroad vs. Belgium, per coach. Those numbers drive coach allocation and workload. This week the tab was off by one. The cause: one student sat on the wrong tab of the worklist, and a static total didn't notice.

The tempting move: "The hub has a chat, just ask Claude how many IBM students are abroad." But look at what failure means here, in this week's vocabulary:

- **F1 wrong:** a count that's off by one, stated with full confidence.
- **F3 missed:** a student who drops out of the total, and so never gets a coach.
- **F6 inconsistent:** ask again tomorrow, get a different number, and no way to tell which one is right.

None of these is cosmetic. So I ran it through the framework.

## The Framework

1. **Do I know the answer already?** Not the number, but I know the rule exactly: count rows where programme = X and destination = Y. When the logic is fully known, you don't need a model to reason about it. You need something to execute it.
2. **Is the cost of being wrong higher than the cost of being slow?** Yes. A wrong count means a coach with one student too many, or a student with no coach at all. Slow costs seconds; wrong costs a real person a messy semester.
3. **Is the information stable or changing?** Changing daily, as the administrator adds contracts, mentors and topics. This is the borderline one: changing data sounds like an argument *for* AI ("just ask again!"). It actually argues for a self-updating formula. An AI answer is a snapshot I'd have to re-request and re-check every time; a formula recalculates on every edit.
4. **Can I verify the AI's answer?** Only by counting the rows myself. If verifying means redoing the work, the AI step adds cost and no trust.
5. **What's the simplest tool?** `COUNTIFS`. We rebuilt the Numbers tab with self-updating formulas in a clearer table. Transparent, auditable by any colleague, zero tokens.

## A Second Signal, Same Lesson

I wanted personalised emails to land as drafts in Outlook. First attempt: let AI drive Outlook via computer use. It worked twice, and once it accidentally opened an existing draft. Nothing changed, but my trust did. The simpler solution: the hub generates a zip of .eml files that I open in Outlook myself. Same result, no AI hands in my mailbox, and I stay the sender.

## The Insight

Here's the part that stuck with me: the static total failed too. Rules break, just like AI. Our BAP rubric had the same kind of slip, a COUNTA instead of COUNT that showed half-filled forms as 0/20. But rules fail the same way every time: fix it once, and every future count or form is right. An AI answer can be wrong differently on run two than on run one, so you never really reach "fixed". That's the difference between a bug and a hallucination.

This isn't "AI bad, Excel good". Drafting 76 personalised emails in the right language, with each coach's own signature and `[MISSING]` flags where data is absent: that's where AI shines. High volume, easy to verify by reading, and a human checks every draft before it goes out. Counting isn't that kind of job.

My new rule of thumb: **AI for language and judgment, formulas for facts.**

## The Question

If the facts in the hub belong to formulas, where is the judgment work that could really use AI support, like spotting early warning signs in internship logbooks? And how do I test that when "correct" is partly a matter of opinion? 🔍

## A Personal Note

Honestly? I got addicted to this course during my trip to India 😄 The exercises are hard, and I always feel some resistance at first because I don't immediately see how to tackle them. But struggling through them is exactly where the value is: I can feel it changing how I think about tools, not just how I use them. My GitHub folder isn't perfect yet, but I'm finally understanding what to do and how. More coming soon 🙂

---

*AI helped me structure and edit this post. The case, the reasoning and the conclusion are mine.*
