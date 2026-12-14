---
week: 10
title: "Low Risk, Real Cost: Is My Feedback-to-Task Assistant Legal?"
author: "Nina Deiter"
beat: "When does AI actually help project managers in creative agencies — and when does it get in the way?"
skill: "Regulatory reasoning"
date: 2026-12-12
---

# Signal Post 10 – Low Risk, Real Cost

**Beat:** When does AI actually help project managers in creative agencies — and when does it get in the way?

## Hook

Most AI tools in creative agencies will never be high-risk under the EU AI Act. But when I walked my own tool through the Act, the surprise was not the tier. It was what the "easy" tier still costs.

## The use case

A creative brand agency with five project managers uses Langdock. In my Week 8 design, the PM drops a client feedback email into the project folder. An agent turns it into task rows in Excel with a category, an action decision and a suggested role, and the PM checks every row before the team sees it. This is a plan, not built yet. My Build tests the core step on single feedback comments.

## The classification

**Step 1, prohibited?** Nothing on the list fits. The tool does not score people, read emotions, sort anyone by biometric data or predict behaviour. It reads feedback about designs, not about people.

**Step 2, Annex III?** Annex III covers employment, and that includes allocating tasks to workers. But Annex III only catches task allocation based on a worker's individual behaviour or personal traits. My tool suggests a role, like "designer" or "copywriter", based on the content of the feedback, and the PM decides who does it. So no Annex III category applies. The line is thin, though. If the agent picked named people based on their workload or speed, it would move towards high-risk.

**Step 3, Annex I?** It is not a safety component of any regulated product.

**Step 4:** It generates text and processes personal data from client emails, so it is **low-risk**. Clients never interact with it, so there is no disclosure duty towards them. The agency must make sure PMs understand what the tool can and cannot do (AI literacy).

My Week 9 attacks do not change this result, because the tier depends on the use, not on how robust the tool is. They change the priorities.

## The GDPR overlap

Whole emails carry names, signatures, phone numbers, forwarded threads and sometimes private remarks like "I'm off sick next week", which is health data. The lawful basis is legitimate interest, because the agency needs the feedback to deliver the project, and the model is not trained on it. Article 22 does not apply, because no decision is made about a person.

The real GDPR issue is security. In Week 9 a hidden sentence in normal feedback made my tool drop the task in 2 out of 2 runs. The AI Act's robustness rules only apply to high-risk systems, but GDPR Article 32 asks for appropriate security for any personal data. So data minimisation and a tested prompt v3 have to come before go-live.

## Timeline and cost

Everything that applies is already enforceable: prohibitions and AI literacy since February 2025, transparency since 2 December 2026, GDPR since 2018. The high-risk date of 2 December 2027 only matters if the scope changes, and it is a latest date, not a fixed one. So the honest start date is before go-live.

With my Week 4 assumptions (5 PMs, €42/h), compliance takes 50–70 hours: documentation, GDPR checks, security fixes and an AI literacy session. That is about **€2,100–2,940 one-off**. A high-risk version would cost €95,000–240,000.

## The insight

The low tier is not free. In Week 4 my pessimistic case left a net benefit of only €1,300 a year, and compliance alone costs more than that in year one. For PMs in creative agencies, the question is not only "is this legal?" but "is it still worth it once it is legal?" And keeping the tool at role level is not a detail. It is the design decision that keeps it out of Annex III.

---

**AI use:** I worked with Claude to structure this post and draft the wording, based on my own classification, my Lab B runway plan, my Week 4 business case and my Week 9 attack runs. I checked every step, figure and date myself.
