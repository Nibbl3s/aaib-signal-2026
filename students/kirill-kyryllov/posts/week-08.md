---
week: 8
title: "My Fact-Checker Flagged 17 of 18 Real AI Claims. So the Human Step Is the Architecture"
author: "Kirill Kyryllov"
beat: "The Fake Analyst: When AI-Generated Business Reports Get It Wrong"
skill: "Integration & architecture design"
date: 2026-11-29
---

My beat is AI-written business claims that sound right and aren't. For seven weeks I measured
a fact-checker on claims I wrote myself. This week I fed it claims an AI actually wrote, and the
result changed how I would build the whole system around it.

## The Use Case

Vandermeer & Partners, my capstone scenario, is a composite Ghent accounting firm of about 40
consultants. The Managing Partner must decide whether an automated claim-risk check becomes
mandatory before a partner signs off an AI-assisted client report. My tool is one prompt that
labels each claim "Needs verification", "Safe to trust" or, new this week, "Insufficient context".

## What I Changed, and What Happened

I asked Gemini two questions a managing partner would ask: a 2026 compliance briefing for
Belgian SMEs, and an overview of the Ghent accounting market. I copied 16 sentences from the
answers word for word, added two Gemini errors from my Week 5 audit, and put them next to my
original 15 claims. Then I wrote prompt v2 (a third label, and a rule that a number attached to
a tax or accounting principle needs checking) and wrote down my prediction for every claim
before running anything.

Each prompt ran every claim twice on `gemini-3.1-flash-lite`: 132 API calls.

| | Prompt v1 | Prompt v2 |
|---|---|---|
| All 33 claims | 30/33 | 31/33 |
| My own 15 claims | 14/15 | 15/15 |
| 18 real AI claims | 16/18 | 16/18 |
| Dangerous misses (risky claim marked "Safe to trust") | 0 | 0 |
| Cost per claim | €0.000118 | €0.000142 |

The change fixed the failure it was aimed at: the one-word input "AI" now gets "Insufficient
context". On real AI output it changed nothing. My prediction was wrong in an instructive way: I
expected v1 to miss the claim "IT hardware is depreciated straight-line over 3 years", the same
pattern as my old CapEx failure. It caught it. My v2 fix was partly a fix for my own test set.

The real finding is a different number: **the tool flagged 17 of the 18 real claims.** A Gemini
"compliance briefing" is almost nothing but rates, thresholds, dates and article numbers. On
that document the tool cannot shrink the checking work. It can only confirm that nearly all of
it has to be done.

## The Architecture, Layer by Layer

Because the checking work does not shrink, I designed the system around the human, not the model.

1. **Data.** Consultants paste single claims and replace client names with placeholders. Each
   claim is about 400 input tokens with v2, most of it my instructions, so very little client
   data leaves the firm.
2. **AI model.** `gemini-3.1-flash-lite` on Google's paid API, because the Gemini terms allow only
   paid services for apps used by EEA clients. Not the local Llama 3.2 3B: it scored 7/15 on the
   same claims in Week 7, and a sign-off rule cannot rest on a coin flip.
3. **Integration.** A script with retries, and a rule that no answer means manual check. This
   is not theory: during my 132 calls Google returned "high demand" errors and timeouts often
   enough that my first run crashed after 84 calls. Without retries, claims would silently drop.
4. **Interface.** A sheet per report. A partner can sign only when every flagged row has
   initials and an outcome. "Safe to trust" rows get a 1-in-10 spot check.
5. **Governance.** The Managing Partner owns it. The 33-claim test set reruns monthly for about
   one cent, because Google re-routes model names: the same name can mean a different model
   next month, and only the test set would notice.

## Where It Could Break

My 18 real claims came from two answers in one chat on one day. All 33 claims are labelled by
me. And the risk I cannot measure yet is the most dangerous one for my beat: a false claim
written in vague words, with no number to trip the rule. Neither prompt is built for that.

## What I'd Tell the Managing Partner

Run the pilot, but sell it as a **risk control**, not a time saver. At about €0.04 a month in
tokens for 300 claims, the model is free. The cost is the consultant's minutes, and on
AI-drafted compliance text the tool will not give many of them back. What it does give is a
rule that nothing specific reaches a client unchecked, and a log that shows who checked what.
That alone would have stopped the invented 3.8 Trustpilot score I caught in Week 5.

---

*Build evidence: [log.md](../build/log.md) · [test-set-v2.md](../build/test-set-v2.md) ·
[prompt-v2.md](../build/prompt-v2.md) · [week-08-results.csv](../build/week-08-results.csv).
Architecture: [week-08-architecture.md](../evidence/week-08-architecture.md).*
