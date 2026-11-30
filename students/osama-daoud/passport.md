# Skills Passport — Osama Daoud

Thirteen skills. Three checkpoints: end of Weeks 4, 8 and 12.
Rating: 🟢 Confident / 🟡 Getting there / 🔴 Need practice — plus **one sentence of evidence**
(something you did, not how you feel).

This is not a grade. Nobody marks it. Your teacher reads it and tells you where they see it
differently — the disagreement is the entire point. Commit it **on its own**, not bundled
with a post. In Week 12 you will open this file's history and see three versions of yourself.

## Checkpoint 1 — end of Week 4

**My Build**
- **What it can do now:** read a real injury article in English, Dutch or French and fill in a player card (player, body part, injury type, expected time out).
- **What it can't do yet:** reliably answer "unknown" when an injury does not fit my categories (Mbappé's knee capsule).
- **The number that proves it:** 23 of 24 answers correct (95.8%) on 10 real articles, each run twice; the one failure was an invented answer (F2 + F6).

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 1 | Cost literacy | 🟡 | I built the EuroShop cost model and calculated the token cost of an AI coach for a club (€76/year), but I needed step-by-step guidance for the currency and per-million conversions. |
| 2 | Capability skepticism | 🟢 | I put "unknown" traps in my own test set and caught my tool inventing "ligament" for Mbappé on the second run (F2 + F6). |
| 3 | Vendor claim detection | 🟡 | I tagged the 16 NexusAI claims and 4 Zone7 claims, but I still mix up Fact and Avoidance on claims that have numbers but were tested by the vendor itself. |
| 4 | Value quantification | 🟢 | I valued my own Build at about €760 net a year, after replacing my first guess (€3,150) with a calculation from the real article lengths, and concluded it is worth using as a prompt but not worth building as a custom system. |

## Checkpoint 2 — end of Week 8

**My Build**
- **What it can do now:** the same job as in Week 4, now measured on three models: 23/24 on the cloud model (ChatGPT, Week 2), confirmed through the Gemini API at $0.000198 per article (Week 6).
- **What it can't do yet:** run on a small model I own: llama3.2 scored 12/24 with prompt v1 and 9/24 with v2, and it still guesses on injuries that do not fit my categories.
- **The number that proves it:** my v2 prompt (seven new rules, prediction committed before the runs) took llama3.2 from 12/24 down to 9/24, the opposite of my prediction of 16/24.

**Compared with Week 4:** the "can do" line did not change; the "can't do" line got more precise. In Week 4 I only knew one failure on one model; now I know which model, which prompt and which kind of article breaks it.

### Re-rating Checkpoint 1

| # | Skill | Week 4 | Now | Evidence |
|---|-------|--------|-----|----------|
| 1 | Cost literacy | 🟡 | 🟢 | In Week 6 I read the usage object of my own API call (468 in / 23 out) and calculated $0.000198 per article myself, including the per-million conversion. |
| 2 | Capability skepticism | 🟢 | 🟢 | I ran the same test set on a second model and a second prompt, and found that more rules made the small model worse (12/24 → 9/24). |
| 3 | Vendor claim detection | 🟡 | 🟡 | I found the line "export may be limited" in svexa's own terms, but I have still not asked Zone7 for its false-alarm rate, so my main claim check is unfinished. |
| 4 | Value quantification | 🟢 | 🟡 | My €760 value still rests on an estimated 150 articles a month that I have never counted; the teacher pointed this out and he is right. |

### New skills

| # | Skill | Rating | Evidence |
|---|-------|--------|----------|
| 5 | Market mechanism thinking | 🟡 | My GEO audit gave Zone7 11/18 with evidence for every row, but I labelled it AI-Present where the course scale says AI-Marginal; I should have kept the label and argued the exception. |
| 6 | Cost projection | 🟢 | I projected my tool from 10 to 10,000 users from my own measured call and found the break point in the error rate (about 19%), not in the token price. |
| 7 | Lock-in detection | 🟢 | I scored my own stack (5/15) and Club Brugge + Zone7 (8/15) from the real terms of service, and tested my exit model on my own test set (50% vs 96%). |
| 8 | Integration & architecture design | 🟡 | I designed Northwind's email assistant in five layers with my team and Club Brugge's injury desk on my own, but my EU AI Act answer ("may be high-risk, needs a legal check") is still a question, not a decision. |
| 9 | Attack surface thinking | 🔴 | Not practised yet (Week 9); so far I have only named the weakest point of my design: staff who stop checking the AI's confident answers. |

### Reflection

In Week 1 I thought the question about AI was "how much does it cost?". Now I first ask "how does it fail, and who notices?": my cheapest model was the most expensive one once I counted the errors, and my extra rules made it worse. I trust a number only when I can say where it came from and on how many tests.

## Checkpoint 3 — end of Week 12

| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |
