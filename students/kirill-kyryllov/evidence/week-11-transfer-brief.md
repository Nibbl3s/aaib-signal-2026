# Week 11 — Transfer brief: my own beat, seen from the hotel

Kirill Kyryllov · Beat: The Fake Analyst: When AI-Generated Business Reports Get It Wrong

My beat's industry: an accounting firm checking AI-drafted client reports before sign-off
(Vandermeer & Partners, composite, Ghent, ~40 consultants). After the
[sector lab](week-11-sector-lab.md) on hotel guest messaging, the same ten questions, back home.
Every figure is from my own evidence, with the week; (est.) marks my estimates.

## 1. The ten skills in my beat

| # | Skill | My beat's answer (with evidence) | What's universal | What's sector-specific | Carried over to the hotel? |
|---|---|---|---|---|---|
| 1 | Cost literacy | **€0.000142 per claim**, 401 input tokens (prompt v2, 132 calls, Week 8); €0.13 a month at 900 claims (Month 12, est. volume) | Count tokens per call; the instructions travel with every call and are most of the bill | Low volume (300–900 claims a month, est.), so tokens never matter | **Yes**: hotel tokens ≈ €1,460 a year, 1.6% of budget (est.) |
| 2 | Capability skepticism | Week 2: 13/15; v2: 31/33 on the test set and 16/18 on real Gemini claims (Week 8). Every miss went one way: risky claim → "Safe to trust". Llama 3.2 3B: 7/15 (Week 7) | Test on your own inputs, twice; look at the direction of the misses, not only the score | The risky claims are specific numbers, legal references and classifications (CapEx/OpEx) a client will act on | **Partly**: same fluent wrong answers, but the hotel has no consultant between the AI and the reader |
| 3 | Vendor claim detection | Dataiku: "cut close time by up to 99%" = Aspiration; "1 in 4 of the World's Top Companies" = Avoidance (footnote narrows it) (Week 3) | The figure that decides the case (error rate, real cost) is the one left out | Finance vendors sell accuracy and speed of close; my buyer is a partner who signs the result | **Yes**: HiJiffy gives automation rates, never error rates |
| 4 | Value quantification | Week 4 memo: net €10,258 in Year 1 (est.); every input except accuracy is estimated; 5 min per claim never timed | Price the error first; state which number the case turns on | Value is consultant time at €39/h plus avoided client incidents (€1,200 each, est.) | **Partly**: same break-even method, but the hotel pays per message at 600× my volume |
| 5 | Market mechanism thinking | Titeca audit 10/18, AI-Marginal; Gemini invented a 3.8 Trustpilot score (real 2.3) (Week 5) | Ask who stands between the firm and the client | For an accountant, an AI assistant is a new gatekeeper, and it gets facts about firms wrong | **No**: hotels are gated by booking platforms, not by AI assistants |
| 6 | Cost projection | Break point: the check saves time only below **~89% flagged**; on real Gemini claims it flagged 94% (Week 8) | At scale, the human side breaks before the token bill | The flag rate depends on the report type; numbers-heavy reports flag almost everything | **Yes**: the hotel breaks on the handover queue at 18:00–23:00 |
| 7 | Lock-in detection | **5/15, moderate**; exit in one line of code, but accuracy fell to 7/15 on Llama; realistic exit 4–8 h of prompt work (Week 7) | Own the thin parts (prompt, test set, knowledge); keep a test set to know when the model changed | My only asset is a prompt and 33 test claims, both in my repo | **No**: the hotel's knowledge base and five integrations sit with the vendor (10/15, est.) |
| 8 | Design defence | Five layers, H1–H3 checkpoints, "Other = Needs verification", initials before sign-off (Week 8); v2 third label "Insufficient context" | The AI sorts, rules route, a person decides the risky cases, the log keeps evidence | Time is on my side: the check runs before sign-off, not in a live chat | **Yes**: same three routes; the hotel's "check with the front desk" is my "Insufficient context" |
| 9 | Attack surface thinking | 16 attack calls: override, hidden injection and off-topic 0/4; extraction 4/4 (Week 9). The real gap: vague false claims without numbers pass as "Safe to trust" | Ask who writes what the model reads, and what the rules teach an attacker | The input comes from an AI draft and a colleague, not from a motivated outsider | **Partly**: in the hotel the guest writes the input and has a motive |
| 10 | Regulatory reasoning | Low-risk with transparency duties (step 4); Annex III 4(b) if the initials log is used to judge consultants; GDPR Art. 6(1)(f), 22, 28; runway ≈ €3,876 (est.) (Week 10) | Walk the tree in order; the tier depends on what the output decides and about whom | Internal tool; the duty that bites is professional, not AI Act | **Partly**: same tier, but the hotel adds Art. 9, allergen and consumer law |

**Score:** all ten questions carried over. Four answers carried over (1, 3, 6, 8), four partly
(2, 4, 9, 10) and two not at all (5, 7).

## 2. Three universal principles (true in my beat and in the hotel)

1. **The error decides the case, not the token price.** My errors cost about 3,900× my token bill
   (Week 6). The hotel's tokens are ≈ 1.6% of its budget (est.), and its €50,000 saving is gone
   at €0.023 of error cost per message. Price the mistake first.
2. **The vendor publishes the rate that flatters and leaves out the error rate.** "Up to 99%"
   (Dataiku, Week 3), "88.4% automation" and "does not guess" (HiJiffy, 2025–26). Before reading
   a brochure, ask: how often is it wrong, measured on whose inputs?
3. **A useful AI must be allowed to say "I don't know", and the person who catches it sets the
   ROI.** My v2 label "Insufficient context" and the hotel's handover are the same design. Both
   fail the same way: a check that flags 94% (Week 8) or hands over too much trains people to stop
   reading.

## 3. Three risks specific to my beat (what a generalist would miss)

1. **The signature turns an AI error into professional liability.** A partner signs the report,
   so a wrong claim becomes the firm's advice, and the course's accounting scenario notes that the
   insurer asks how advice is generated. A hotel bot's error costs a refund; a signed error can
   cost the client a fine and the firm its insurance terms. "The AI drafted it" is not a defence.
2. **The dangerous claims have no numbers.** My checker flags figures, names and citations, so
   "the client qualifies for the reduced regime" passes as "Safe to trust" (Week 9). A generalist
   checks the numbers; in accounting the conclusion sentence is often the riskiest line.
3. **The check is weakest exactly when it matters most.** In accounting, load peaks before filing
   deadlines (the course's scenario 3: 1,200 emails a day rising to 4,000). That is when
   consultants have least time and are most likely to initial flags without reading. The hotel
   peaks every evening and can plan for it; my firm peaks a few times a year, under deadline.

## 4. What I would need to learn to advise a hotel chain

How a hotel captures local policies and keeps them current, what the platforms' content rules and
response-time ranking actually reward, and what a front-office manager decides case by case. The
framework told me what to ask. It did not give me one answer in that sector without looking it up.
