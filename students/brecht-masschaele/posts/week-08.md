---
week: 8
title: "Start Smaller Than You Want: Designing the Weekly Coach Brief"
author: "Brecht Masschaele"
beat: "AI in International Management"
skill: "Design defense"
date: 2026-11-29
---

## Hook

For seven weeks I've argued for the Coach Hub: five AI tools for 40 BAP coaches. This week I tried to draw it as an architecture a board would sign, and the honest drawing was much smaller. In higher education, the integration you skip isn't technical. It's the data agreement, the IT approval and the coach who never opens the tool. 🧩

## The Company

**Arteveldehogeschool, Ghent**: the International Management programmes in the Business & Management expertise network. Each year 250 BAP students (70 in semester 1, 180 in semester 2) are guided by 40 coaches, on 21 paid hours per student. The coaches have no planning tool: deadlines live in one SharePoint worklist and a calendar. The institutional standard is Microsoft 365. There are no developers, no budget line for AI and no data agreement yet for student documents. So the design brief is strict: **under €500, no new licences, no student documents, nothing a coach has to learn.**

## The Architecture

The pilot: every Monday, each of **8 volunteer coaches** gets one email with their students' deadlines, overdue items and ready-to-edit reminder drafts. Semester 2, about 40 students.

- **Data:** a weekly export of the BAP worklist plus the Key dates calendar. Only ID, first name, milestone, deadline and status. No grades, no documents, no contact details; mentor details stay placeholders. The export is deleted after each run.
- **AI model:** Claude Haiku 5.5 on the coordinator's existing seat, at about USD 0.0014 per brief (Anthropic pricing docs, read 29 November 2026). That's **USD 0.22** for the whole pilot. The prompt is a text file in SharePoint. Sonnet 5.5 is the step up if quality is too low.
- **Integration:** deliberately boring. Excel calculates the overdue flags, because that's a rule, not AI. My Build, the coordination hub prompt, turns the rows into one brief per coach and writes `[MISSING]` where data is absent, never a guess. No connector, so there's nothing for IT to approve.
- **Interface:** Outlook. The coordinator checks each brief against the worklist (2 minutes per coach); the coach edits and sends every draft. Two humans before anything reaches a student.
- **Governance:** a pilot log (briefs, corrections, drafts used), with three success measures: fewer overdue milestones than in semester 1, at least 70% of drafts used, and the time coaches report saving. Under the EU AI Act this stays minimal risk because the AI plans and drafts; it never evaluates learning.

The fallback is today's process: if Claude is down, the coordinator sends the filtered Excel view.

**Cost:** €0 extra cash. Staff time: about 5 coordinator hours and a 30-minute kick-off. **Expected value (to measure):** 30 minutes a week × 8 coaches × 20 weeks = **80 coach hours**.

## The Defense

**Why not the built-in AI?** Copilot Chat could run the same prompt. We use Claude because the prompts and the BAP dashboard already live there, and moving the prompt is an hour's work. That's the point: no part of this design depends on one vendor.

**Lock-in?** Low. The worklist stays the source of truth in SharePoint, the prompt is a text file, and the briefs are emails. If the provider changes its price or stops, nothing breaks; we go back to the Excel view.

**Cost at scale?** At 24 coaches it's still one batch run, about 2 hours of coordinator time a week, and tokens stay under a euro. The constraint that grows is the coordinator's time, so the next step is automating the run, not buying 40 seats.

**What goes wrong first?** In my Build's first runs, the failures were in the plumbing: counts that silently dropped to 0, statuses that stayed "done". So every brief opens with a student count that the coordinator compares with the worklist.

**The risk I see most clearly:** success. A working brief creates pressure for the big version, AI feedback on student work. That is a different risk class and comes only after pilot numbers and a DPIA.

## The Question

I'm least sure that coaches will *use* the drafts rather than just read the brief. If fewer than 70% are used, is the problem the drafts, or that a weekly email is the wrong interface for coaches at all?

---

*AI helped me pressure-test the design and edit this post. The design choices are mine.*
