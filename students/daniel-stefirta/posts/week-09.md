---
week: 9
title: "Kojima Productions: A Read-Only AI Can Still Move the Schedule"
author: "Daniel Stefirta"
beat: "AI in Game Production"
skill: "Attack surface thinking"
date: 2026-12-06
---

# Kojima Productions: A Read-Only AI Can Still Move the Schedule

**Daniel Stefirta · Signal 9 · AI in Game Production**

An AI assistant doesn’t need permission to edit the schedule to change what a team works on. If a stand-up brief wrongly says animation is blocking gameplay, a producer can move people off the real blocker before anyone opens the ticket.

## The architecture

My proposed Kojima Productions pilot covers one handoff between gameplay engineering and animation. A scheduled Python worker reads issue IDs, statuses, dependency links and producer-approved notes from one Jira Cloud project. Claude Haiku 4.5 on Amazon Bedrock drafts dependency claims with ticket IDs and exact quotes, or marks them “needs confirmation.” The producer reviews the brief beside the source tickets and shares it after sign-off. Neither the model nor the worker can change the schedule.

## The attack surfaces

**[PI] Prompt injection — Jira notes.** A producer-approved note is approved to be read, not to give the model instructions. If the model treats text in a note as a command, it could omit a real dependency or propose a false one. Checking ticket IDs and quotes helps, but a real quote can still be used to support the wrong claim. A lead should confirm any new link before it goes into the shared brief.

**[DL] Data leakage — the request to Bedrock.** The field allowlist excludes attachments and scripts, but free-text notes can still name an unannounced feature or reveal a milestone date. I’d check what actually leaves the worker against what the studio has approved, including the destination region and retention settings. Encryption doesn’t fix sending information that shouldn’t leave Jira.

**[SA] Shadow AI — a late brief before stand-up.** If the worker fails, someone under time pressure might paste the same notes into a personal AI account. Make the rules-only brief the default fallback so the producer has something usable without copying tickets out of Jira.

**[CW] Confidently wrong — the draft review screen.** A ticket can accurately say an animation needs work without saying gameplay is blocked by it. Show existing Jira links separately from model suggestions, and label unconfirmed suggestions so they don’t look like decisions already made.

## Worst case and most likely case

**Worst case:** If restricted notes containing an unannounced feature and its milestone date are copied into an unapproved AI service, the studio loses control over where that information is retained and who can access it. If the details become public, a planned reveal could be spoiled and the studio would have to investigate the disclosure while reconsidering its announcement plans. The Jira connector could remain read-only the entire time.

**Most likely:** Nobody needs to attack the system. An ordinary note about unfinished animation gets summarized as a dependency that blocks gameplay. The quote is real, so the draft looks credible. In a rushed stand-up, the producer treats it as settled and reassigns someone for the day. The damage is smaller than a leak, but it can recur, and the real blocker gets another day older.

## What I’d fix first

As CISO, I’d make lead confirmation mandatory before a model-suggested dependency can appear as a blocker in the shared brief. It costs reviewer time and won’t catch every missed dependency, but it targets the mistake I’d expect most often: a plausible draft turning into a staffing decision.

*AI assistance: drafting and editing. This is a defensive review of a proposed pilot, not a report of tests or incidents at Kojima Productions.*