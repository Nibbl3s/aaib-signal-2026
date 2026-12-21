| **Field** | **Details** |
|---|---|
| Week | 8 |
| Title | Designing an AI Risk Detector into a Ghent Consultancy: the AI Is the Cheap Part |
| Author | Subhan Naeem |
| Beat | AI in Business Consulting |
| Skill | Design defense |
| Date | 2026-12-06 |

# Designing an AI Risk Detector into a Ghent Consultancy: the AI Is the Cheap Part

## Hook

Consulting firms add AI the way they add any subscription: one licence, one login, done. Nobody draws where the answers go, who checks them, or what happens when the model is switched off. I drew it for my own risk detector, and the expensive part is not the AI.

## The Company

Meridian Market Advisory is a 25-person consultancy in Ghent (a composite firm I use for my capstone). It helps Belgian manufacturers with 50 to 500 employees enter export markets in Europe, MENA and Asia. Each consultant screens about 40 pieces of market-risk information a month: country-risk notes, news and government pages. Meridian works in Microsoft 365, has no developers, and its Managing Partner approves every tool. The constraints: a pilot budget of about €785, client information protected under GDPR, and the knowledge that one wrong risk call can feed a failed market entry for a client. Meridian is a composite, but the design question is real: ML6, the Ghent AI engineering firm I audited in Week 5, builds custom AI tools for businesses, and any tool like this one would need the same human check and fallback.

## The Architecture

**Published text → `classify()` → Gemini → main and secondary risk with reasons → consultant decides → log.** Fallback: the consultant classifies by hand.

**Data layer.** Consultants paste published text only: a Credendo note, a news article, a government page. Client names, prices and notes stay out, so the tool sees nothing a search engine could not.

**AI model layer.** My Prompt v2 on Google's `gemini-3.1-flash-lite`, paid API tier. On 15 real snippets, each run twice, it named the right main risk in 26 of 30 answers, at $0.0002675 a call. I rent rather than own: on my first prompt, the model on my laptop scored 19 of 30 against Gemini's 24.

**Integration layer.** One function, `classify()`, holds the model name and URL, so a provider switch changes one line. There is no link to client systems. If the API is down, consultants classify by hand, as they do today: the tool is a shortcut, never a gate.

**Interface layer.** The consultant sees both risks, a reason for each and why one ranks first, then decides the order. That is where my test showed swaps, on two snippets. A sign I laser-cut in the fablab sits next to the screen: "AI suggests. You decide."

**Governance layer.** Every input, output and final call is logged in Meridian's SharePoint. A second reviewer checks 20% of items without seeing the tool's answer, plus every "No Major Risk", the label that invites no second look. Failures are reviewed monthly by type, and client information goes in only after the GDPR safeguards are confirmed.

**What the design catches, and what it does not.** Swapped risks and extra second risks are on screen, so the consultant catches them. A missed risk is now rare: 1 in 30 answers. What passes through is the small invented detail: Gemini called the Dutch climate target "binding" and "strict", words that are not in the text. A skimming reader will not notice; only the blind second check can.

## The Defense

**Why not built-in AI?** My memo pilots on ChatGPT Business seats, because three consultants need no developer. From Month 6 the API wins: €0.20 a month in tokens for 20 consultants against €460 in seats, a fixed model version I have tested, and a log of every call. The model matters: my first prompt scored 28, 24 and 19 of 30 on three different models.

**What does it cost at scale?** At Month 12 (20 consultants, 800 analyses a month): tokens €0.20, the second reviewer about €770, and corrections €1,027 to €3,850, depending on whether I count only wrong main risks (13.3%) or every failure (50.0%). At three times that volume, tokens are still under €1. The error rate is the number to manage, not the price.

**What if Google changes it?** My lock-in score is 7 out of 15. The model's listed shutdown is 7 May 2027, before Month 12, so I would re-run the same 30 calls on its named replacement before switching, with the local model as a backup.

**The risk I am not hiding:** with Prompt v2 on Gemini, half of all answers needed some fix, mostly an extra second risk the text did not state. Those are visible, but they cost time.

## The Question

Should the tool show a secondary risk at all, when on Gemini it added an unneeded one in 10 of 30 answers? Or is a visible extra risk the price of never missing one silently?

---

*AI use: I used Claude (Anthropic) as an assistant for drafting and checking the numbers. The tests, the figures and the final decisions come from my own Build.*
