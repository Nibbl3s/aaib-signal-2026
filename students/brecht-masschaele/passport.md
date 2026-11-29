# Skills Passport — Brecht Masschaele

> **How to commit (two separate commits):**
> 1. Paste only the *Checkpoint 1* section → commit message `Skills Passport: Checkpoint 1`
> 2. Paste the full file → commit message `Skills Passport: Checkpoint 2` → push
>
> The ratings are a proposal. Change any you don't recognise: it's your self-assessment.

**My Build:** the **INT & BAP Coordination Hub**. Claude turns the semester worklist and the official process documents into one hub for coordinators, plus status overviews, email drafts for coaches and students, and personalised BAP rubrics.

---

## Checkpoint 1 — Week 4

**My Build in three lines**
- **What it can do:** turn the semester worklist and the process documents into a coordination hub, status overviews, email drafts and personalised BAP rubrics.
- **What it can't do yet:** prove how often its drafts are right. Run 1 (10 inputs × 2 runs) isn't scored.
- **The measured number that proves it:** none yet. Run 0 logged 6 failures in 10 build requests, almost all in the plumbing (Excel, cached values), not the language.

| Skill | Rating | Evidence |
|---|---|---|
| Cost literacy (W1) | 🟢 | In Signal post 1 I caught my own 5× error on the hub inbox: the course "budget tier" price matched no real model, and the real one made my cost per email five times higher. |
| Capability skepticism (W2) | 🟡 | I applied the No-AI framework to my own hub (distributing BAP rubrics is a rule, not AI) and logged failure types in Run 0, but I haven't measured a success rate on expected answers written beforehand. |
| Vendor claim detection (W3) | 🟢 | I tagged NexusAI's 20 claims as Fact/Aspiration/Avoidance and deconstructed Anthropic's own education claims for the hub. |
| Value quantification (W4) | 🟡 | Drafting replies to repeat questions in the hub inbox nets €4,380 in Year 1 (€6,060 from Year 2), but at an unmeasured 80%; what I can defend is the break-even: 47% success in Year 1, 35% after. |

---

## Checkpoint 2 — Week 8

**My Build in three lines, again**
- **What it can do:** turn the worklist into one brief per coach with reminder drafts, write `[MISSING]` instead of guessing, and check its own student count against the worklist. In my Week 8 design it's one component of the Weekly Coach Brief, with two human checks and a fallback.
- **What it can't do yet:** handle ambiguity (a student with two possible mentors) without a human, and show a measured success rate. [ ] update after the Change 1 re-run
- **The number that proves it:** [ ] Change 1 success rate on the 10 Run 1 inputs, twice each.

**Compared with Week 4:** in Week 4 my Build was "a hub that works". Now it's one component with a defined input, two human checkpoints and a fallback, and its plumbing failures moved the arithmetic out of the model and into Excel.

| Skill | Rating | Evidence (from this week) |
|---|---|---|
| Cost literacy (W1) | 🟢 | I calculate API cost from tokens × price × volume without help: one hub draft is ≈ €0.0092 on Sonnet 5.5; a weekly coach brief on Haiku 5.5 is USD 0.0014. |
| Capability skepticism (W2) | 🟡 | Change 1 targets my measured failure types (count check against F3, `[MISSING]` first against F2), and the prediction field comes before the re-run. But Run 1 still has no score. |
| Vendor claim detection (W3) | 🟢 | I tested "why not Copilot?" against Microsoft's own pricing and billing rates, and found Copilot Studio *can* do the job, so it became plan B rather than a dismissed option. |
| Value quantification (W4) | 🟢 | I corrected the Northwind return from ≈ 200% to 97% once the €11,000 error cost was counted. |
| Market mechanism thinking (W5) | 🟡 | My GEO audit put Artevelde IBM at 9/18 with evidence, but two scores are provisional until I run the live query. |
| Cost projection (W6) | 🟢 | For my hub, tokens cost €5.52 a month and errors €672: 122×. Every point of error rate costs ≈ €34 a month, six times the whole token bill. |
| Lock-in detection (W7) | 🟢 | Coach Hub 8/15 with a costed exit (115 h, ≈ €7,100); in my Week 8 design the hub prompt is stored as a text file in SharePoint, so moving it to Copilot Chat would be an hour's work. |
| Design defense (W8) | 🟡 | Every board answer has a figure, but our first Northwind draft claimed "worst case breaks even", which was false; the skills check caught it, not me. |

**Checkpoint 1, re-rated**

| Skill | Week 4 | Now | Why it changed |
|---|---|---|---|
| Cost literacy | 🟢 | 🟢 | — |
| Capability skepticism | 🟡 | 🟡 | Change 1 is designed against my failure types, but there's no measured run yet. Honest, not regression. |
| Vendor claim detection | 🟢 | 🟢 | — |
| Value quantification | 🟡 | 🟢 | I now count error cost by default, and it changed a verdict (Northwind). |

**Reflection** [ ] rewrite in your own words
> In Week 1 I asked "what does a call cost?"; now I ask "what does a mistake cost, and who pays it?". For my hub, the model costs me a few euros a month and its mistakes hundreds. The biggest change is that I now design the smallest version that can prove itself, instead of the version I'd like to have.

