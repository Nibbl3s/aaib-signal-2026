---
week: 6
title: "€0.25 a Coach: What the Coach Hub Really Costs at Scale"
author: "Brecht Masschaele"
beat: "AI in International Management"
skill: "Cost projection"
date: 2026-11-29
---

## Hook

In Week 4 I priced the Coach Hub at 40 seats: €8,832 a year. This week I asked a different question: what if we paid per use instead of per person? The answer surprised me, and it isn't the token bill that should worry us. 💶

## The Use Case

Five AI tools help BAP coaches: Research Plan feedback, a Socratic coach, a feedback checker, a source checker and draft emails. Each student uses them about 22 times per BAP semester, run by their coach. Artevelde has 250 BAP students and 40 coaches a year. Here I model the same tools through the API, from 100 to 10,000 students.

## The Numbers

**Tokens (est.):** 6,000 in per run (a student document plus rubric and instructions), 1,200 out (the feedback). Claude 5.5 models count about 30% more tokens for the same text, so I estimated in Claude tokens.

**Model and price:** Claude Sonnet 5.5, $2 input / $10 output per 1M tokens (Anthropic pricing docs, read 29 November 2026), at $1 = €0.92.

```
6,000 ÷ 1M × $2 + 1,200 ÷ 1M × $10 = $0.024 ≈ €0.022 per run
```

**Projection** (22 runs per student, ≈ 0.22 calls per student per day over a 100-day BAP semester):

| Students | Calls/day | Monthly (semester) | Per year |
|---:|---:|---:|---:|
| 100 | 22 | €10.54 | €48.58 |
| 1,000 | 220 | €105 | €486 |
| 10,000 | 2,200 | €1,054 | €4,858 |

Artevelde itself (250 students): **€121 a year**. Even the worst case, a doubled unit cost, stays under €250.

The other side of the ledger is errors. A failed run wastes about 9 minutes of a coach's review time (€8.58). At my estimated 20% error rate, that's **€37,754 a year at 1,000 students: 78 times the token cost**. Comparing tiers made it sharper: at the course's tier error rates, Opus 5.5 is 40× more expensive per run than Haiku 5.5, but the cheapest *system* by almost €1,000 a month at our volume.

## The Break Point

Our coaches don't generate revenue per student, so the break point I care about is **seats versus API**. A Team seat costs €18.40 a month. At €0.022 a run, a coach breaks even at **833 runs a month, about 38 calls per coach per working day**. Our coaches do about 11.5 runs a month. Through the API, a coach costs **€0.25 a month instead of €18.40**.

That rests on one assumption: 6,000/1,200 tokens per run. If coaches feed in full theses and tokens triple, the break point drops to about 13 calls a day, still far above real use.

What the API price hides is the **integration cost**. A seat comes with the interface; the API comes with nothing. Someone has to build what the seat gives for free. That one-time build, not the token bill, is the real price of switching.

## The Insight

At education scale, tokens are noise. The two numbers that decide this case are the error rate (below 37% success, coaches lose time whatever the model costs) and who builds the interface. Per-seat pricing is a convenience fee, about 70 times the running cost. Sometimes that fee is worth paying. But we should know we're paying it.

## The Question

Would Artevelde rather pay €8,832 a year for convenience, or invest once in an API interface our own staff could maintain?

---

*AI helped me run the calculations and edit this post. The estimates and the choices are mine.*
