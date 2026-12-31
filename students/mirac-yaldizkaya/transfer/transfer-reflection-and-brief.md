# Week 11: Transfer reflection and transfer brief

*Miraç Yaldızkaya · Own beat: AI in customer service for Belgian/Dutch webshops · Other sector: manufacturing (visual inspection of automotive parts) · 31 December 2026*

## Part 1: Transfer reflection

**1. Which questions stayed exactly the same? (at least 3)**
- What does one unit cost, and what does it bring in?
- What does the vendor claim, and which number is missing?
- Where are you locked in to the supplier?
- What happens when the AI is wrong, and who notices?

**2. Which answers changed? (at least 3)**
- **Cost:** webshop = pay per message (tokens), about €0.00005 per message. Factory = large investment up front (cameras, edge computer), about €0.023 per part (estimate).
- **Errors:** webshop = an error mainly costs waiting time and a few minutes of an agent. Factory = a missed defect can cause a recall worth six figures; a false alarm costs about €40.
- **Regulation:** webshop = mainly the GDPR. Factory = product safety (AI Act Annex I), the automotive standard IATF 16949, and Belgian collective agreement nr. 68 if cameras also film workers.
- **Finding customers:** webshop = through Google or AI search (GEO). Factory = through certification and audits; GEO plays almost no role.

**3. Which skill was hardest?**
Cost. There are no tokens. I had to think in investment, depreciation and scrap instead of "price per call".

**4. What did I look up, and what did I assume?**
- **Looked up:** VCST, Bekaert, Robovision and its claim, IATF 16949, AI Act Annex I, CAO nr. 68.
- **Assumed:** 250 production days a year (so 3 million parts), €200,000 investment over 5 years, 15% maintenance a year. I do not know how the €340,000 is split between labour and scrap.

**5. What would an insider correct?**
Probably that you cannot simply change the inspection method: the automotive customer has to approve it (customer-specific requirements). So you cannot just replace inspectors with AI. *(This is my assumption; I did not ask an insider.)*

## Part 2: Transfer brief for my own beat

| # | Skill | Universal question (same in every sector) | Sector-specific answer: my beat (webshop customer service) |
|---|---|---|---|
| 1 | Cost literacy | What does one unit cost? | Pay per message: about 439 input tokens, about €0.63 a month for 6,000 messages (measured, Gemini). |
| 2 | Capability skepticism | How well does it work on my own examples? | 14 own test messages, each run twice: ChatGPT 79%, Gemini 71%, llama3.2 50%. Own test set, so an upper bound. |
| 3 | Vendor claims | Which number is the vendor not giving? | Helpdesk vendors promise "automatic tagging", rarely with an error rate for complaints. |
| 4 | Value | Does the gain outweigh the cost of errors? | About €278/month net at 71% and 2 min per error; the case breaks at about 2.3 min per error. |
| 5 | Market mechanism | How do customers find the business? | Through Google and AI search; good help pages can prevent questions. |
| 6 | Cost projection | Where does the case break at scale? | Break point about 32 messages a day per webshop; fix time per error decides everything. |
| 7 | Lock-in | What can I not take with me if I leave? | Data and code are portable; the quality is not (7/15). |
| 8 | Design | Where does the human sit, and what if the AI stops? | Five layers, about €194/month; agent with a "change label" button; fallback: one general queue. |
| 9 | Attack surface | How can someone misuse it, and what is most likely to go wrong? | 2 of 4 attacks worked (delimiter escape, prompt extraction); most likely risk is ordinary wrong labels. |
| 10 | Regulation | Which laws and standards apply? | AI Act: minimal risk (only AI literacy); GDPR: the real work. |

**Three universal principles (true in every sector)**
1. **An error costs more than the AI itself.** The AI bill is small; the cost of errors decides whether it pays off.
2. **Measure on your own examples, on the same model.** Vendor numbers or numbers from another model say little.
3. **Put the human where an error costs most.** In the factory at uncertain parts; in the webshop at complaints.

**Three sector-specific risks (my beat)**
1. **A complaint that disappears into the wrong queue.** The customer waits longer and may leave.
2. **Customers who can trick the AI.** Anyone can send a message, including someone trying tricks (attack A2).
3. **Three languages mixed together.** Belgian customers mix Dutch, French and English in one message (test message #9).
