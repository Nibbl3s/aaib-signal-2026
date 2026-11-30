---
week: 6
title: "Seats, API or Copilot Studio? What the Coach Hub Really Costs at Scale"
author: "Brecht Masschaele"
beat: "AI in International Management"
skill: "Cost projection"
date: 2026-11-29
---

## Hook

In Week 4 I priced the Coach Hub at 40 Claude seats: €8,832 a year. This week I compared three ways to pay for the same AI, and the cheapest route on paper isn't the one I'd choose. 💶

## The Use Case

Five tools help BAP coaches: Research Plan feedback, a Socratic coach, a source auditor, a feedback checker and draft emails. Each student gets about 22 runs per BAP semester, started by their coach. Artevelde has 250 BAP students and 40 coaches a year. Our data processing agreement already covers student documents, so the question is cost, not permission.

## The Numbers

**Tokens per run (est.):** 6,000 in (a student document plus rubric), 1,200 out.

**Three routes:**
- **Claude seats:** $20 per coach per month, about €18.40 (claude.com, read 19 Oct 2026).
- **Anthropic API:** Claude Sonnet 5.5 at $2/$10 per 1M tokens (Anthropic pricing docs, read 29 Nov 2026): **€0.022 per run**.
- **Copilot Studio** (Microsoft Learn billing rates, updated 24 Nov 2026), $0.01 per Copilot Credit. A generative answer costs 2 credits: **€0.018 per run**. But a reasoning model adds 10 credits per 1,000 tokens: 74 credits, **€0.68 per run**. Same agent, a 37× difference, depending on the model.

**Per year** (22 runs per student; seats at 5 students per coach):

| Students | Seats | API | Copilot Studio (2 credits) | Copilot Studio (reasoning) |
|---:|---:|---:|---:|---:|
| 100 | €4,416 | €49 | €40 | €1,498 |
| 1,000 | €44,160 | €486 | €405 | €14,978 |
| 10,000 | €441,600 | €4,858 | €4,048 | €149,776 |

Artevelde itself (250 students): seats €8,832, API €121, Copilot Studio €101 to €3,744.

Errors cost more than any of these. A failed run wastes about 9 minutes of review (€8.58). At my estimated 20% error rate, that's about €9,400 a year for Artevelde, whatever the route.

## The Break Point

Per use beats per seat until a coach runs the tools a lot. At the reasoning rate, Copilot Studio costs more than a seat above **27 runs per coach per month**, about 1.2 per working day. At the 2-credit rate, the break point is 1,000 runs a month. Our coaches do about **11.5 runs a month**, so every per-use route wins.

The API looks cheapest, but it comes with nothing: someone has to build an interface, run a server that keeps the key secret, and host both. We have no developers for that. Copilot Studio already sits inside Microsoft 365, runs Claude, publishes to Teams, and the agent took me an afternoon to build.

## The Insight

At education scale, the token price barely matters. What decides the bill is the **meter**: which model the agent uses, and whether attachments are billed per page. And what decides the choice is **who builds and maintains it**. For us, that's Copilot Studio on a non-reasoning Claude model: inside our own tenant, covered by our DPA, at about €100 to €3,700 a year instead of €8,832.

## The Question

When five pilot coaches use the agent for six weeks, how many credits does one Research Plan actually cost, and which meter will Microsoft charge for it?

---

*AI helped me run the calculations and edit this post. The estimates and the choices are mine.*
