# Skills Passport — Brecht Masschaele

**My Build:** the **Coach Hub**, AI support for BAP coaches. Five tools (Research Plan feedback, Socratic coach, source auditor, feedback checker, draft emails) that read a student's document against BAP rubric v7, inside a personal hub per coach.

---

## Checkpoint 1 — Week 4

**My Build in three lines**
- **What it can do:** draft Research Plan feedback, Socratic questions, a source audit and a feedback check from a student's document, judged against rubric v7, plus mail drafts with the right BAP dates.
- **What it can't do yet:** prove how often its outputs are right. There's no test set with expected answers yet.
- **The measured number that proves it:** none yet. The value case (€66,557 net in Year 1) rests on an estimated 80% success rate; what I can defend is that it breaks even at 37%.

| Skill | Rating | Evidence |
|---|---|---|
| Cost literacy (W1) | 🟢 | In Signal post 1 I caught my own 5× error: the course "budget tier" price matched no real model, and the real one made my cost per email five times higher. |
| Capability skepticism (W2) | 🟡 | I can apply the No-AI framework: to-do lists and overviews in the Coach Hub are rules, only the four document tools need AI. But I haven't measured a success rate yet. |
| Vendor claim detection (W3) | 🟢 | I tagged Anthropic's own claims for the Coach Hub as Fact/Aspiration/Avoidance (Team seat price, "5× usage" on Premium, data use) and found what they leave out: whether coaches need their own seat at all. |
| Value quantification (W4) | 🟡 | The Coach Hub value audit: 1,413 coach hours (≈ €78,000 of capacity) for €11,484 in Year 1. It rests on an unmeasured 80%, so I can only defend the 37% break-even. |

---

## Checkpoint 2 — Week 8

**My Build in three lines, again**
- **What it can do:** the five tools now run in 19 personal Coach Hubs, and as a Copilot Studio agent for Teams covered by our data processing agreement. Research Plan feedback gives a student part and a coach-only part with a suggested level and the capping rule; missing information is marked `[MISSING]`, never guessed.
- **What it can't do yet:** show a measured success rate; check sources online inside the hub; see the worklist from the Teams agent.
- **The number that proves it:** [ ] the result of the 10-test set (20 runs), against the bar of ≥ 80% correct and nothing invented.

**Compared with Week 4:** in Week 4 the Coach Hub was "tools that already exist, pay for 40 seats". Now it's one component with two human checkpoints, a written test set with a go/no-go bar, and a cheaper route: a Teams agent at €101 to €3,744 a year instead of €8,832 in seats. And the first pilot is smaller than I wanted: a Weekly Coach Brief for 8 coaches.

| Skill | Rating | Evidence (from this week) |
|---|---|---|
| Cost literacy (W1) | 🟢 | I calculate cost from tokens × price × volume without help: one Coach Hub run is 6,000 in / 1,200 out on Sonnet 5.5 = €0.022, so €121 a year for 250 students. |
| Capability skepticism (W2) | 🟡 | I wrote a 10-test set for the Coach Hub agent with expected answers first (closed problem statement, invented source, final-grade request), but it hasn't run yet. |
| Vendor claim detection (W3) | 🟢 | I tested "why not Copilot?" against Microsoft's own billing rates: Copilot Studio can run the Coach Hub tools, and the price depends on the meter, not the seat. |
| Value quantification (W4) | 🟢 | I now add error cost to every Coach Hub route by default: a failed run wastes ≈ 9 min of coach time (€8.58), ≈ €9,400 a year at 20% errors, more than the AI costs on any route. |
| Market mechanism thinking (W5) | 🟡 | My GEO audit put Artevelde IBM at 9/18 with evidence, but two scores are provisional until I run the live query. |
| Cost projection (W6) | 🟢 | For the Coach Hub, the same agent costs €101 or €3,744 a year depending on the model meter (37×), and errors (≈ €9,400) cost more than any route. Break point: 27 runs per coach per month before a seat is cheaper. |
| Lock-in detection (W7) | 🟢 | Coach Hub 8/15 with a costed exit (115 h, ≈ €7,100). Moving the tools to Copilot Studio worked because the prompts and knowledge files are our own text files. |
| Design defense (W8) | 🟡 | The Weekly Coach Brief has a figure for every board question (USD 0.22 for the pilot, 80 coach hours to measure, the Excel view as fallback), but it rests on one untested assumption: that coaches will actually use the drafts. |

**Checkpoint 1, re-rated**

| Skill | Week 4 | Now | Why it changed |
|---|---|---|---|
| Cost literacy | 🟢 | 🟢 | — |
| Capability skepticism | 🟡 | 🟡 | A test set now exists, but no measured run. Honest, not regression. |
| Vendor claim detection | 🟢 | 🟢 | — |
| Value quantification | 🟡 | 🟢 | I now count error cost by default, and for the Coach Hub it's larger than any AI bill. |

**Reflection** [I had no idea in week 1. Now I know licences and tokens are not the only parameters. We should explore what can be done with the built-in tools and build what we don't have yet. We should also make sure it is 'hit by a bus'-proof. If the builder disappears, the organisation/institution must be able to recover everything. This course is a struggle, and the learning is the reward of my struggles. It happens overnight. When nobody is watching. But the fact is, I now understand what people are talking about when they discuss AI challenges. That's something :-) In Week 1 I asked "what does a call cost?"; now I ask "what does a mistake cost, and who pays it?". For the Coach Hub, every route was decided by error rate, data and who maintains it, never by the token price. The biggest change is that I now design the smallest version that can prove itself, instead of the version I'd like to have.] 

