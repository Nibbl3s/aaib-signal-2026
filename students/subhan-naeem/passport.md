# Skills Passport — Subhan Naeem

Thirteen skills. Three checkpoints: end of Weeks 4, 8 and 12.
Rating: 🟢 Confident / 🟡 Getting there / 🔴 Need practice — plus **one sentence of evidence**
(something you did, not how you feel).

This is not a grade. Nobody marks it. Your teacher reads it and tells you where they see it
differently — the disagreement is the entire point. Commit it **on its own**, not bundled
with a post. In Week 12 you will open this file's history and see three versions of yourself.


## Checkpoint 1 — end of Week 4

### My Build — AI Market-Entry Risk Detector

- **What can my tool do now?** It classifies international market information into five risk categories and provides a one-sentence explanation.
- **What can't it do yet?** It cannot reliably verify current market facts or fully represent multiple simultaneous risks in one category.
- **Which number proves it?** On 15 real snippets from published sources, the main category matched my expected answer in 14 of 15 (93%), but Prompt v1 dropped the second risk in 9 of 30 runs. On the 18 cases I wrote myself it scored 18 of 18, which does not prove real-world accuracy.  (Updated 1 Dec 2026 after Checkpoint 1 feedback.)

| # | Skill | Rating | Evidence |
|---|---|---|---|
| 1 | Cost literacy |  🟢  | I compared AI token costs using input and output token counts and pricing, including the difference in token costs between English and Urdu. |
| 2 | Capability skepticism |  🟢  | I tested my AI Market-Entry Risk Detector on 18 cases across two runs and identified that forcing multiple risks into one category can oversimplify the information. |
| 3 | Vendor claim detection | 🟡 | I analysed NexusAI claims in Week 3, separating facts from aspirations and identifying claims that lacked sufficient supporting evidence. |
| 4 | Value quantification | 🟡 | I estimated €5,313 in annual time-capacity value per consultant using 40 items per month, 11.5 minutes saved per item and a loaded hourly cost of €57.75, while identifying these figures as assumptions rather than measured results. |

## My click ## 
In Week 2 I believed that if my Risk Detector had weak spots, my test cases would show them as wrong answers. It got all 18 right, including 3 hard ones. But in case C01 (a 20% tax rise plus a currency fall), the tool could only label it as the tax risk, and the currency fall was at most mentioned in the reason, because my prompt tells it to pick just one category.
In Week 4 I also realised that 18 cases I wrote myself can't prove my tool never fails. After 18 clean results, the real failure rate could still be up to 16.7% (the Rule of Three). Now I think a perfect score only means my tool works on my own test cases. A correct-looking answer can still miss a risk.


## Checkpoint 2 — end of Week 8

### My Build — AI Market-Entry Risk Detector

- **What can my tool do now?** It names a main and a secondary risk, each with a reason and why one ranks first, on real published text (Prompt v2), through an API I can cost per call.
- **What can't it do yet?** Rank two risks reliably (R02 and R04 swapped in every Prompt v2 run, on ChatGPT and on Gemini), or stop adding a second risk the text does not state (10 of 30 answers on Gemini).
- **Which number proves it?** Build Run 6 against Run 4 (same model, same 15 snippets): missed second risks 7 → 1, extra second risks 0 → 10, any failure 43.3% → 50.0%, at $0.0002675 a call. In Week 4 my answer was "it cannot represent multiple risks"; now it can, but it over-reports them.

### Re-rated: Checkpoint 1 skills

| # | Skill | Week 4 | Now | Evidence |
|---|---|:---:|:---:|---|
| 1 | Cost literacy | 🟢 | 🟢 | I measured my own token use twice (294.8 / 32.4 and 522.8 / 91.2 per call) and showed that 20 ChatGPT seats (€460 a month) cost over 2,000 times the API tokens for the same work (Week 8 one-pager). |
| 2 | Capability skepticism | 🟢 | 🟢 | I moved from 18/18 on cases I wrote to 15 real snippets, and my Build log keeps every failure type (F1–F7) across six runs and three models. |
| 3 | Vendor claim detection | 🟡 | 🟡 | I read Google's own terms and found what it does not commit to (no fixed notice before a model shutdown), but my Week 3 tags still had a "Fact" I could not verify. |
| 4 | Value quantification | 🟡 | 🟡 | Max's peer review showed I had presented 92 freed hours as if they were cash; my revised memo now separates hours from money, but the 11.5 minutes saved is still unmeasured. |

### Checkpoint 2 skills

| # | Skill | Rating | Evidence |
|---|---|:---:|---|
| 5 | Market mechanism thinking | 🟢 | My GEO audit scored ML6 12/18 with checkable evidence for every criterion, including its sixth place in a ChatGPT shortlist (Week 5). |
| 6 | Cost projection | 🟢 | My one-pager projects Month 1, 6 and 12 with error and review costs, and shows tokens stay under €1 a month even at three times Month 12 while corrections reach €3,080–€11,550 (Week 8). |
| 7 | Lock-in detection | 🟡 | I scored my own stack 7/15 from Google's real terms and wrote a costed 90-day exit plan (Week 7), but I did not read three of the pages that matter (logs export, Interactions API changes, the OpenAI-compatible endpoint). |
| 8 | Integration & architecture design | 🟡 | I placed my Build as one component in a five-layer design for Meridian, with a manual fallback and a second reviewer (Signal post 8), but I have not yet defended it to a board that questioned it. |
| 9 | Attack surface thinking | — | Week 9 |

### My click

In Week 4 I believed that once I found a failure, fixing the prompt would remove it. Prompt v2 did remove the missed second risks on Gemini (7 → 1), but it created a new failure I had not predicted: extra second risks in 10 of 30 answers, so the overall failure rate went up. Now I think a fix moves a failure rather than deleting it, and the question is whether the new failure is easier for a human to catch.

### Reflection

In Week 1 I looked at AI cost as the price per token. Now I look at the error rate first: in my Build a call costs about €0.0002 and one mistake costs €9.63 of a consultant's time. I also write down what I expect before I test, because my own predictions were wrong often enough to be worth checking.

## Checkpoint 3 — end of Week 12

| 10 | Regulatory reasoning | — | |
| 11 | Cross-domain transfer | — | |
| 12 | Synthesis | — | |
| 13 | Defence | — | |
