| **Field** | **Details** |
|---|---|
| Week | 11 |
| Title | Same AI, Different Sector: What a Hotel Chatbot Taught Me About My Consulting Tool |
| Author | Subhan Naeem |
| Beat | AI in Business Consulting |
| Skill | Cross-domain transfer |
| Date | 2026-12-24 |

# Same AI, Different Sector: What a Hotel Chatbot Taught Me About My Consulting Tool

## Hook

For ten weeks I built and tested one tool: a Risk Detector that sorts market-entry information for consultants. This week I took the same ten questions into hotel guest messaging, which runs on the same kind of model. The questions all transferred, but almost none of the answers did, and the hotel case showed me where my own consulting answers are local rather than universal.

## The Framework Application

**Cost literacy and cost projection.** Universal: tokens are a rounding error. My Prompt v2 costs $0.0002675 a call on Gemini (Run 6), about €0.20 a month for 20 consultants. A 40-hotel chain answering 6,000 messages a day would pay about €99 a month. The human check is what scales: €1,027 to €3,850 a month of corrections at Meridian's Month 12, against up to about €47,000 a month if 15% of hotel messages need a person (assumed: 3 minutes each at €35 an hour). Sector-specific: consulting grows with headcount; hotels peak every evening.

**Capability skepticism.** Universal: models leave things out and add things. On 15 real snippets, each run twice, Prompt v2 made a mistake in 8 of 30 answers on ChatGPT (Run 3) and 15 of 30 on Gemini (Run 6). Sector-specific: my tool gets the whole text it needs. A hotel bot asked "can I bring my dog to the Bruges hotel?" needs a policy that lives only in a manager's head.

**Vendor claims.** Universal: a claim is evidence only on your own data. HiJiffy says it "automatically resolves over 85%" of guest queries: its own figure, with "resolves" undefined, like NexusAI's "up to 94%" in Week 3. Sector-specific: in consulting the claims that matter are the model provider's, like Google's 7 May 2027 shutdown with no fixed notice.

**Value quantification.** My memo frees 92 hours per consultant a year, worth €5,313, but €0 in cash unless billed. The hotel saves real cash, €50,000 a year if the €140,000 overnight desk can go, but its biggest upside runs through Booking.com's ranking, which outsiders cannot value.

**Market mechanism.** Hotels sell through Booking.com, a designated gatekeeper under the EU Digital Markets Act since May 2024, and Lighthouse in Ghent now lets travellers start a booking inside ChatGPT. Consultancies are found through relationships and AI shortlists; ChatGPT ranked ML6 sixth of seven in my Week 5 audit.

**Lock-in, design, attacks and regulation.** Universal: facts come from the system of record, and a person decides: the TMS at Northwind, Opera PMS at the hotel, the source text at Meridian. Sector-specific: my lock-in is low (7/15) because every prompt and test set sits in my GitHub files, while hotel policies would sit in the vendor's tool. Facing guests, the same technology must disclose it is an AI (AI Act Art. 50), an allergy question creates health data (GDPR Art. 9), and anyone can try prompt injection.

## Sector-Specific Risks

What a generalist would miss in business consulting:

1. **A wrong "No Major Risk".** It is the one label that gives a consultant no reason to look again. My local model gave it to the Dutch climate law in both runs, and a cake recipe got it in my Week 9 attack. In consulting, that miss goes into a client recommendation under the firm's name.
2. **Client confidentiality through the paste box.** Consultants handle client memos all day, and nothing in my `classify()` wrapper stops one being pasted in. There is no sector regulator watching; the damage lands on client contracts and trust.
3. **The right answer is a judgement call.** Which risk ranks first is debatable: Prompt v2 swapped my main and secondary risk on R02 and R04 in every run. So "accuracy" only means something against an independent reviewer, which is why my pilot's pass rule is 90% on 72 blind-checked items.

## The Insight

The framework transfers completely. The risk weights do not. In the hotel case the decisive question was "where does the answer come from?", because the policy data does not exist yet. In my beat it is "who decides what correct means?", because the expected answer is itself a judgement. That changes my capstone memo: the pilot's second reviewer is not an add-on, it is the thing that makes any accuracy figure mean something. To advise in a new sector, I would first need its insider knowledge: what is written down, what is not, and what a wrong answer really costs there.

## The Question

If my capstone memo had to name one figure a hotel manager and a managing partner would both distrust, would it be the 85% automation rate, or my own unmeasured 11.5 minutes saved per item?

*Sources: my Build log (Runs 3 and 6) and Week 9 attacks; Week 5 GEO audit; Week 7 lock-in scorecard; Week 8 one-pager; Week 11 field sheet (hospitality, sector brief no. 4); HiJiffy listing on the Mews Marketplace; European Commission, DMA designation of Booking (13 May 2024).*

---

*AI use: Claude was used for help in making post a checking the figures from my build. I chose the sector, ran the tests behind the figures.*
