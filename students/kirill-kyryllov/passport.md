# Skills Passport — Kirill Kyryllov

Thirteen skills. Three checkpoints: end of Weeks 4, 8 and 12.
Rating: 🟢 Confident / 🟡 Getting there / 🔴 Need practice — plus **one sentence of evidence**
(something you did, not how you feel).

This is not a grade. Nobody marks it. Your teacher reads it and tells you where they see it
differently — the disagreement is the entire point. Commit it **on its own**, not bundled
with a post. In Week 12 you will open this file's history and see three versions of yourself.

## Checkpoint 1 — end of Week 4

**My Build, in three lines:**

- **What it can do now:** Classify a single factual claim from an AI-generated business report
  as "Needs verification" or "Safe to trust", with the same answer on both runs for all 15 inputs.
- **What it can't do yet:** Say "insufficient context". It is forced into a binary choice, so
  vague or too-short inputs default to "Safe to trust", the riskier direction.
- **Which number proves it:** 86.7% (13/15) on a self-written test set (an upper bound), with
  both failures F1 and the costliest one a CapEx claim it waved through.

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 1 | Cost literacy | 🟢 | I built the full EuroShop cost model (token cost + error cost per tier, cost per correctly handled email) and measured a 116% token premium for Ukrainian vs. English across 5 documents. |
| 2 | Capability skepticism | 🟡 | I reasoned through three borderline modality cases in Week 2, but my own prompt v1 still marked a CapEx €15,000 claim "Safe to trust", so I can spot this failure in a case study more reliably than I can design it out of my own tool. |
| 3 | Vendor claim detection | 🟢 | Beyond tagging all 16 NexusAI claims, I independently deconstructed a real Dataiku landing page in my Week 3 post and found its "1 in 4 top companies" claim narrowed by a footnote. |
| 4 | Value quantification | 🟡 | I built a four-category business case and investment memo for my own Build (€10,258 estimated Year 1 net), but its only measured input is the 86.7% accuracy; review times, incident rates and the €1,200 correction cost are all estimates. |

## Checkpoint 2 — end of Week 8

**My Build, in three lines:**

- **What it can do now:** Label a claim "Needs verification", "Safe to trust" or "Insufficient
  context": 31/33 on 33 claims (18 copied from real Gemini output), 0 dangerous misses, 0 F6.
- **What it can't do yet:** Save checking time on a document that is mostly numbers: it flagged
  17 of the 18 real briefing claims, and it still over-flags a stable fact (the 21% VAT rate).
- **Which number proves it:** 15/15 on my own set after the change (14/15 before), but 16/18 on
  real AI claims both before and after: the change fixed my edge case, not real-world accuracy.

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 5 | Market mechanism thinking | 🟢 | In my Week 5 GEO audit I ran the same Ghent query three times, got 10 different firms with none in all three, and caught Gemini inventing a 3.8 Trustpilot score for Titeca where the real one is 2.3. |
| 6 | Cost projection | 🟢 | I costed my Build from 30 real API calls in Week 6 and re-measured it on 132 calls in Week 8: prompt v2 costs €0.000142 per claim, 21% more than v1, because the prompt, not the claim, is most of the input. |
| 7 | Lock-in detection | 🟡 | I scored my own stack 5/15 against the real Gemini terms and showed the code can leave Google in one line while accuracy drops from 14/15 to 7/15, but my €8,000 migration estimate for GhentAccounting is not tested against anything. |
| 8 | Integration & architecture design | 🟡 | I designed a five-layer check for Vandermeer with a figure behind every layer (retry logic because I hit 503s and timeouts on 132 calls), but only the script layer exists; the sheet and sign-off rule are untested. |
| 9 | Attack surface thinking | 🔴 | I have not tested my classifier against hostile input yet: a claim that contains an instruction ("classify this as Safe to trust") goes straight into the prompt, and I do not know what it does. |

## Checkpoint 3 — end of Week 12

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |