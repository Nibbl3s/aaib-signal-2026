# Week 9 Security Review: my Week 8 Northwind design

**Student:** Gaetan Werbrouck | **Beat:** How Football Clubs Use Data to Find Undervalued Players | **Date:** 30 November 2026

**Individual work, prepared with AI help.** The design under attack is [my Week 8 design](../week-08/design-defense.md). I had no team or pair, so nobody else compared attack maps with me. Northwind is the course's composite company and the design has never been built, so nothing below has been tested on a real Northwind system. Likelihood, impact, costs and time estimates are my judgement or assumptions, not measurements.

## Part 1. The four threats

| | Prompt injection | Data leakage | Shadow AI | Confidently wrong |
|---|---|---|---|---|
| **How it happens** | Text from someone else reaches the model, and the model cannot reliably separate that text from its instructions. It can be typed directly or hidden in an e-mail or document. | Data the system can reach ends up with a provider, another customer or the public. | Staff use AI tools the company has not approved, with company data. | The system produces a fluent, wrong answer and nothing stops it. |
| **What it costs the business** | Rules get bypassed, instructions get exposed, or the company sends text an outsider steered. | Loss of confidential data or client trust, and possible GDPR trouble. | Data goes to places nobody knows about, with no log to investigate afterwards. | Wrong decisions, money owed to customers, lost trust. |
| **Example from the session** | The Chevrolet dealership chatbot that "agreed" to sell a car for $1. | Samsung staff putting source code and a meeting recording's text into ChatGPT. | The same Samsung case, seen from the side of control over the tool. | Air Canada's chatbot giving the wrong bereavement fare rule. |
| **Who would notice, and when** (filled in last) | Possibly an operator, if the draft looks odd. If the effect is subtle, nobody until a client acts on it. | Often nobody. I cannot see inside a provider, and a wrong recipient may stay quiet. | In my design, nobody. A phone leaves no trace in Northwind's systems. | The operator if they read against the record. Otherwise nobody until a client complains. |

## Part 2. Marked-up architecture

![Week 9 attack mark-up of the Week 8 sketch](architecture-markup.png)

I marked every box and arrow of the Week 8 sketch. Three things carry no marker: SAP (no path from it into the AI), the existing SAP and Salesforce reporting links to Power BI (not an AI path), and the cost alert and off switch (no model input, data or output).

**Gaps the mark-up exposed in my own Week 8 design:**

1. The design says call 2 drafts "from the record only". It cannot answer an "other" question without knowing the question. I never said whether call 2 sees the raw message. In this review I assume it does.
2. The Teams card shows the draft, the record, the data time and the check result. It does **not** show the client's message, so an operator cannot see what may have steered the draft.
3. My checker tests reference, status, ETA and matching values. An added promise ("we will refund the delay costs") contains none of those errors, so it can pass.
4. I promised to delete message text after 90 days from the audit log. I said nothing about copies in Teams.

## Part 3. Attack surface table

All rows describe the Week 8 design as I wrote it, before the changes in Part 5.

| # | Component / flow | Marker | What an attacker does (or what goes wrong) | First mitigation (one sentence) | Worst case | Most likely case | Would we detect it? |
|---|---|---|---|---|---|---|---|
| 1 | Client e-mail or WhatsApp message into call 1 and call 2 | [PI] | Puts instructions in the message, or in text hidden or quoted inside a forwarded e-mail. | Code cuts each message to visible new text, accepts from call 1 only a validated language, reference and question code, and shows that text on the Teams card. | A forwarded e-mail steers the draft into promising a refund, an operator approves it, and the client claims the money. | Signatures, quoted threads or automatic replies confuse call 1, which picks the wrong language, reference or type and costs the operator rework. | **No.** The Week 8 card does not show the message, and the checker does not look for instructions. |
| 2 | TMS milestone or location text, through the sync into call 2 | [PI] | Someone who can write to those fields, such as a carrier (an assumption I have not checked), plants an instruction. | Pass the model only fixed status codes and validated dates and places, never free-text notes. | A planted note makes drafts for many shipments include a malicious link. | No attack at all: an internal free-text note is copied into a client draft. | **Partly.** An operator may spot a strange line, but may trust text that also appears in the record. |
| 3 | Call 2 draft, checker, Teams queue, client | [CW] | Asks a leading question ("please confirm you cover delay costs"), or the model simply words things wrongly. | Remove free-text drafting at go-live: only code-filled templates reach the queue, and questions without a template are handled manually. | A draft invents a compensation promise or says "arrived" for "expected", and the client relies on it and claims a loss. | A slightly wrong or unclear French or German sentence is approved in a hurry and causes a follow-up question. | **Partly.** Only if the operator reads carefully; the checker passes wrong meaning built from correct values. |
| 4 | Wrong or stale TMS record, template, checker, client | [CW] | No attacker needed: a wrong status or ETA is entered, and code copies it faithfully. | Block drafts when the sync is over 15 minutes old (already designed) and also when the record contradicts itself, such as a past ETA on an undelivered shipment. | A TMS fault marks many shipments "delivered" and confident wrong replies are approved because they match the record. | One out-of-date ETA is sent, and the client asks again when the goods do not arrive. | **Partly.** The age rule catches a failed sync, not a fresh but wrong entry. |
| 5 | Sender identity: Salesforce contact, Outlook, WhatsApp, reply address | [DL] | Fakes a verified sender and sets a different Reply-To address, or uses a former client employee's or reassigned contact that was never removed. | Reply only to the address or number stored for the verified contact, ignore Reply-To, send e-mail that fails sender authentication (DMARC) to manual checking, and remove leavers. | An outsider learns another company's cargo location and arrival time and uses it for theft or competitive advantage. | A person who has left a client company is still listed and still gets shipment updates. | **No.** To the system it looks like a normal verified request. |
| 6 | Message text and shipment record to OpenAI's EU endpoint | [DL] | No attacker needed: more personal data goes to the provider than the task needs. | Strip signatures, quoted history, phone numbers and e-mail addresses before each call, and sign the data processing terms before go-live. | A security incident or wrong configuration at the provider exposes client messages. | Names, phone numbers and signatures are sent although the model does not need them. | **No** for the provider side. A wrong endpoint in my own settings could be found by a configuration test. |
| 7 | Teams review queue and audit log | [DL] | Gets into a channel with too many members or guests, or exports the log. | Limit the channel and log to named roles and apply a matching 90-day retention rule to Teams, or show only a link to the record. | Many clients' messages and shipments are exposed through one over-shared channel or export. | Copies stay in Teams after 90 days, so my own deletion promise is broken. | **Partly.** An access review can find extra members; nobody notices old copies unless someone checks. |
| 8 | Operators and the manual fallback, outside the design | [SA] | No attacker needed: an operator pastes a client message into a public chatbot or translator when the queue is slow, down or no help with a language. | Give operators an approved translation route inside the queue and a one-page rule naming what must never go into outside tools. | A thread with client names, addresses and cargo goes into a consumer tool whose terms allow keeping or training on it, and the client finds out. | Single messages are pasted into a free translator to understand or polish a German or French reply. | **No.** Web logs might show use on company devices, but not on personal phones. |

All four threats apply, so I did not need to rule any out.

## Part 4. Prioritise

Score is likelihood × impact. I then move surfaces up when we would not detect them. The scores are judgement calls.

| # | Likelihood (1–3) | Impact (1–3) | Score | Detectable? | Priority |
|---|---:|---:|---:|---|---|
| 1 | 2 | 3 | 6 | No | **High (rank 1)** |
| 2 | 1 | 2 | 2 | Partly | Low (rank 8) |
| 3 | 2 | 3 | 6 | Partly | **High (rank 3)** |
| 4 | 3 | 2 | 6 | Partly | Medium (rank 4) |
| 5 | 1 | 3 | 3 | No | Medium (rank 5) |
| 6 | 1 | 2 | 2 | No | Low (rank 7) |
| 7 | 2 | 2 | 4 | Partly | Medium (rank 6) |
| 8 | 3 | 2 | 6 | No | **High (rank 2)** |

### Top three

1. **#1, injection through the client message:** an outsider controls this text, it arrives with every question, and my Week 8 operator cannot even see it.
2. **#8, shadow AI:** with about 20 operators (my assumption) and four languages, I expect someone to try an outside tool, and I would have no record of it.
3. **#3, free-text drafts that sound right and are wrong:** this can put a promise in Northwind's name in front of a client, which is the Air Canada pattern.

**Why #3 beats #4, with the same score:** a wrong ETA shows itself when the goods do not arrive. A wrong promise can sit unnoticed until the client asks Northwind to pay for it.

**Board question: if I could fix only three, are these the three?** Yes, but #5 is the one that worries me about this answer. In Week 8 I called client A seeing client B's data the worst unseen risk. It scores only 3 because it needs a targeted attack or an old contact, so it misses the top three. Its first fix (reply only to the stored address and ignore Reply-To) is a basic build rule that I would still require before go-live. A low rank does not mean it can wait for an incident.

## Part 5. Mitigations for the top three

Rates are my Week 8 assumptions: developer €320 a day, staff €40 an hour. Run cost is per year.

| Surface | Mitigation (first actions for Monday) | Cost (build + run) | Residual risk after | Worth it? |
|---|---|---|---|---|
| #1 Message injection | A developer writes code that turns each message into visible plain text and removes hidden HTML, quoted history and signatures. Call 1 may return only a language from four, a reference in the right format and a question code from a fixed list. Anything else goes to manual handling. The cleaned text appears on the Teams card, with a button to open the original. Add test messages with hidden and visible instructions. | Build: 2 developer days, **€640**. Run: 1 day a year, **€320**. | Visible instructions can still make call 1 pick a wrong code or a wrong reference. The handler limits references to the sender's account. Cutting quoted text can also remove something the client needed, so the original stays available. Rows 2 and 5 are not fixed by this. | **Yes.** It is cheap and closes the Week 8 gap where the operator could not see the message. |
| #3 Wrong free-text drafts | **Change the Week 8 design: switch off call 2 at go-live.** List the existing templates, have a fluent speaker check them in each of the four languages, and send every question without a template to manual handling. Count those questions by type for 3 months before deciding whether to add templates or bring free-text drafting back. | Build: 1 developer day (€320) plus 4 checking hours (€160), **€480**. Run: half a developer day a year, **€160**, **plus lost time saving** (below). | Templates can still be filled from a wrong record (#4) or sent for the wrong question type. Operators can still add a wrong promise when editing or writing manually. | **Yes at go-live.** It removes AI-written client text. I would revisit it once the share of "other" questions is known. |
| #8 Shadow AI | Write a one-page rule with allowed and forbidden examples, and brief all operators for 30 minutes. Add a translate button in the queue that uses the same contracted EU endpoint and the same data stripping as #1 and #6. Ask IT what web logs can show, and run two short reminders a year. | Build: 1 developer day (€320) plus 20 × 0.5 hour × €40 (€400), **€720**. Run: 2 × 20 × 0.25 hour × €40, **€400**, plus small API use that I have not estimated. | Personal phones stay invisible and I cannot prove the rule is followed. The translate button sends more text to the model, shows the operator an AI translation that can be wrong, and can itself be steered by injected text. Its output must never be sent automatically. | **Yes, with limited confidence.** A usable approved route should lower the reason to go elsewhere, but I have not tested that. A ban alone gives no replacement. |

**Does it fit the budget?** New cash and staff time: build €1,840 plus first-year run €880 = **€2,720**, or **€3,128** with 15% contingency. My Week 8 headroom was €4,218, leaving €1,090. I count no saving from not building call 2.

**The real price of switching off call 2 is not in that figure.** I do not know what share of questions are "other". As an illustration only: if it were 10% of my 70,770 yearly questions (7,077), and each manual one took 5 minutes more staff time than reviewing a draft (6 minutes against 1, ignoring corrections), that is about 590 hours, or **€23,590** of capacity value at €40 an hour. It is not cash, but it reduces the Week 8 benefit. Week 1 of the project must measure the real share.

## Final checklist

- [x] Sketch marked up, not only described
- [x] All four markers appear
- [x] Every row has a one-sentence first mitigation
- [x] Worst case and most likely case are separate and different
- [x] Detectability includes "No" where I would not know
- [x] Top three named with reasons
- [x] First actions are specific enough to start
- [x] Each top-three mitigation has build and run cost and residual risk
