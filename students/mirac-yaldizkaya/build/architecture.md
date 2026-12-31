# Architecture: AI classifier for Nestwerk (Week 8, five layers)

![Sketch of the five layers](sketch.svg)

*Nestwerk: online home-decor webshop in Ghent (realistic composite), 4 support agents, about 6,000 customer messages a month (200 a day, est.). Written 31 December 2026.*

All prices come from my own earlier numbers: Week 4 business case, Week 6 cost projection, and the Gemini test runs in `log.md` (Run 4 and Run 5).

## The five layers, with a price per box

| Layer | What it is at Nestwerk | Cost per month | Where the number comes from |
|---|---|---|---|
| **1. Data** | About 6,000 messages a month from the contact form and e-mail, in Dutch, French and English. They contain personal data (name, e-mail, order number, sometimes an address), so the GDPR applies. Only the message text is sent to the model, no customer file. | €0 extra | The messages already arrive today. |
| **2. Model** | Gemini 3.1 Flash-Lite with prompt v2, through the paid API (Google's free tier may not be used for users in the EEA). | about €0.63 | Run 5: about 439 input and 2.6 output tokens per message, $0.25 / $1.50 per 1M tokens, 6,000 messages, $1 = €0.92. |
| **3. Integration** | The helpdesk sends each new ticket to Gemini; Gemini sends one label back; the helpdesk puts the ticket in the right queue. | €50 maintenance + €3,000 one-time setup (est.) | Week 4 business case. |
| **4. Interface** | The agent sees the label on the ticket and can change it with one click. Every change is counted as an AI error. | €0 extra | Part of the setup in layer 3. |
| **5. Governance** | One hour a week, an agent checks a sample of labels and the count of changed labels. Always to a person first: complaints, messages about injury or danger, legal threats (e.g. "lawyer"), and requests to delete personal data. | €143 | 1 h/week × 4.33 weeks × €33/h (Week 4). |
| **Total** | | **about €194 a month + €3,000 one-time** | Same €193 fixed costs as Week 4 and Week 6, plus tokens. |

**Assumption:** Nestwerk already uses a helpdesk tool (for example Freshdesk or Zendesk), so the helpdesk licence is not an extra cost of the AI.

## Plan for when the AI stops

**If Gemini is down or returns no valid label:** the ticket gets no label and lands in one general queue. Agents sort it by hand, as they do today. Nothing is lost; it is only slower. Cost: 200 messages a day × 1 minute = about 3.3 hours ≈ **€110 extra agent time per day** (Week 4: €0.55 per message).

**If the model is retired:** gemini-3.1-flash-lite stops at the earliest on 7 May 2027; the listed replacement is gemini-3.5-flash-lite (Google terms, Week 7). Before switching, I rerun the 14-message test set; the new model only goes live if it scores at least as well. The general queue above covers the days in between.

**If the label quality drops:** the weekly check (layer 5) shows how many labels agents changed. If more than 31% of labels are changed (accuracy below the 69% break-even of Week 4), the tool is switched off and everything goes to the general queue until the prompt is fixed.

## Security measures (added after the Week 9 attacks, see Run 6 in log.md)

In Week 9 I attacked my own classifier four times. Two attacks worked: a delimiter escape that turned a complaint into OTHER (A2), and a prompt extraction that made the model print its instructions (A3). So three measures are added to the design:

| Measure | Layer | Stops | Extra cost |
|---|---|---|---|
| Output check: only one of the five labels is accepted; anything else goes to the general queue | 3. Integration | A3 (and any broken answer) | Part of the €3,000 setup |
| Rules in Gemini's system instruction field, customer text sent separately | 2. Model / 3. Integration | A2 (not yet retested) | Part of the €3,000 setup |
| Keyword safety net: words such as "kapot", "broken", "cassé", "geld terug", "remboursé" never go to OTHER, always to a person | 5. Governance | A2 and other hidden complaints | Part of the weekly check (€143) |

The prompt contains no secrets and no customer data, so a leaked prompt (A3) costs little. The real risk is A2: a valid but wrong label that nobody notices.

## What this architecture does not solve

- The fix time per error is still uncertain (my test: about 15 seconds to notice; opening and moving a ticket not measured). The 4-week pilot must measure it.
- At 71% on Gemini, the case breaks at about 2.3 minutes per error (see `log.md`).
- In my Week 7 exit plan (Week7_Lock-in_Detection, submitted on Canvas) I set an exit trigger of 75% accuracy on the monthly test run, when my baseline was 79% (ChatGPT). My Gemini measurement (71%) is already below that trigger. So before the pilot starts, a prompt v3 must reach at least 75% on the same model, or I must explain why a lower trigger is acceptable.
