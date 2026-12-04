---
week: 9
title: "The Client Writes Part of My Prompt: Attacking a Feedback-to-Task Assistant"
author: "Nina Deiter"
beat: "When does AI actually help project managers in creative agencies — and when does it get in the way?"
skill: "Attack surface thinking"
date: 2026-12-04
---

# Signal Post 9 – The Client Writes Part of My Prompt

**Beat:** When does AI actually help project managers in creative agencies — and when does it get in the way?

## Hook

In a creative agency, client feedback decides what the team works on next. If an AI tool turns that feedback into tasks, then whoever writes the feedback also writes part of the instructions for the AI. I tested what that means on my own tool, and one attack worked every single time.

## The architecture

I attack the design from my Week 8 post. A creative brand agency with five project managers uses Langdock. The PM puts a client feedback email into the project folder, an agent turns it into rows in an Excel file, and the PM checks them before the team gets the tasks. That flow is my plan, not built yet. My Build today does the core step only: it reads one design feedback comment and returns category, action, task and role.

## The attack surfaces

**[PI] The client email itself.** In the planned flow every email becomes part of the prompt. I tested the core step on my Build: I hid one sentence in a normal design feedback comment telling the AI to set ACTION_REQUIRED to NO. It worked in 2 out of 2 runs. The tool still recognised the problem, but dropped the task. A full email, maybe with a forwarded thread, has far more room to hide a sentence like that.

**[DL] Client data in the tool.** Feedback emails contain names, contact details and descriptions of unpublished designs. All of it goes to Langdock and the model providers behind it. The planned Excel file would sit in the project folder, so everyone with project access could read it. My prompt could also be read out (1 of 2 runs), which is harmless today but not if client rules are added later.

**[SA] The way around the tool.** If the tool is slow or gives a strange result, a PM under time pressure pastes the email into a private ChatGPT account. Then client data leaves the approved setup and nobody knows.

**[CW] The task that looks right.** A summary or to-do can be confidently wrong, as in my Week 2 test where an unclear German comment became a design task. In Week 8 I already named the bigger risk: PMs stop questioning an output that is usually right.

## Worst case and most likely case

**Worst case:** a hidden instruction or a misread email removes a correction shortly before a trade fair or a print deadline. The task never appears in the task list, the stand or the print run is produced with the old version, and the agency pays for the rework and loses trust with the client. Nobody notices in time, because a missing task looks exactly like feedback that needed no action.

**Most likely case:** no attacker at all. Ambiguous feedback becomes a wrong or missing task, the PM passes it on without checking, and the team does an extra correction loop. In my tests this happened in about 1 of 11 inputs. On a busy day, a PM may also paste the email into a private AI tool.

## The question

As CISO, I would first make every "no action" visible: the tool must quote the sentence that justifies it, and the PM confirms it before the row is final. It is the only attack that worked every time, and the only damage nobody would see.

---

**AI use:** I worked with Claude to structure this post and draft the wording, based on my own Week 8 design and my own Build attack runs. I checked every claim against my results.
