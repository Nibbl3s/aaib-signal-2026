# Week 11: Cross-domain transfer

**Thor Tack** · Beat: AI Cost Decisions for a One-Person DJ & Events Business · 4 ECTS · 18 Dec 2026

**Attendance, said up front:** I missed the Monday 14 Dec session. There was no pair field work, no pooling by sector and no cross-sector round (Activities 2 and 3). I did the field work alone on 18 Dec, using the open web the same way the method describes. Where the week asks for "what the room found", I say I don't have it.

**How this was made:** the choice of sector is mine (§6). Claude ran the web searches and drafted the tables with me from what we found. Every company, vendor claim and regulatory date below has a source, and where a source was missing or two sources disagreed, I say so instead of picking one.

| Evidence | Where |
|---|---|
| Activity 1: field sheet, ten skills applied to the sector I chose (sector 3: professional services, email triage at an accounting firm) | §1 |
| Activity 1: the seven-row record | §2 |
| Activity 1, Step 4: transfer reflection, five answers | §3 |
| Activity 4: transfer brief on my own beat (ten-skill table + three universal principles + three sector-specific risks) | §4 |
| Activity 3 self-checks (comparison, risk matrix, function survey), short | §5 |
| What I decided | §6 |
| Signal post 11 | [`../posts/week-11.md`](../posts/week-11.md) |
| Recorded Pitch 2 script | [`pitch-2-script.md`](pitch-2-script.md) |

**Why this sector, when it looks close to my beat:** the rubric warns against choosing a sector so close that nothing has to transfer. I chose the accounting firm *because* the AI modality is the same as my Build: read an incoming e-mail, pull out what matters, draft a reply that a human checks and sends. Holding the technology fixed means every difference in the answers below comes from the sector, not from the tool. And almost every answer did change (§3, answer 2).

---

## 1. Field sheet: email triage at a mid-sized Belgian accounting firm

**The brief (sector scenario 3):** 1,200 client e-mails a day, up to 4,000 in the two weeks before filing deadlines. Dutch, French, English. Microsoft 365, a practice management suite, a document management system with seven years of client files. 85 staff, 12 partners. Partners bill €180–€250/h, juniors €65/h. Budget "if it saves partner time, we'll find the money". Pilot with one team first.

**My working assumptions for the numbers** (labelled, because I'm not an insider): ≈ 4,000 input tokens per e-mail once the thread and the relevant part of the client file are included (my own Build uses 1,349 on a single inquiry with no file context), 400 output tokens for a draft. Price: Claude Haiku 4.5 at $1 / $5 per 1M tokens (read 19 Nov 2026, the same price as my Week 8 cost model). That gives **≈ $0.006 per e-mail**. Working days: 230 a year. Deadline peaks: two a year (§1, row 6).

| # | Skill | The question | My answer for this sector (from what I found, not the brief) | What's different from my beat? |
|---|---|---|---|---|
| 1 | Cost literacy | What is the unit, and what does one unit cost? | **Unit = one client e-mail, triaged and (sometimes) drafted.** ≈ $0.006 each. Normal month: 1,200 × 21 days ≈ 25,200 e-mails ≈ **$150/month**. Year: 1,200 × 230 + the peak surplus (2,800 extra × 10 days × 2 peaks = 56,000) ≈ 332,000 e-mails ≈ **$2,000/year** in tokens. The bill that matters is elsewhere: the integration into M365 and the practice suite, the processor contract, and the people who review drafts. | Same arithmetic as mine (tokens × volume × price), and the same conclusion: the model is the cheap line. Different scale. My whole year is ≈ 84 inquiries and €0.40 of tokens (Week 8). Theirs is 4,000× my volume and still a rounding error next to one partner. |
| 2 | Capability skepticism | Where does AI predictably fail *in this domain*? | **Three places.** (a) Picking the right client: e-mails from a bookkeeper at "Bakkerij X" about "the VAT return" match several files. Retrieval from the wrong file is the failure the brief calls a confidentiality breach. (b) Anything that is actually tax advice: a model drafts a confident answer to "can I deduct this?" from general knowledge, and the answer depends on the client's situation and the law of that year. (c) Language switches in one thread (Dutch client, French notary in cc). Routing and "which document is missing" are the safe, high-volume part. | In my Build the dangerous failure is one field (who brings the decks: 3/40 wrong in Run 3). Here the dangerous failure is the **wrong client**, which isn't a field at all, and **advice**, which my tool never gives (prices come from a table in code). |
| 3 | Vendor claim detection | What would a vendor to this industry overclaim about? | **Karbon** (practice-management platform for accounting firms) sells AI triage: it reads each e-mail, labels it (e.g. client query, high priority), routes it and drafts replies in the firm's voice, with a human pressing send [K1][K2]. Its headline: Karbon **"saves every employee 18.5 hours each week"**, of which **3 hours** are attributed to reading, actioning and searching e-mail [K3]. **Fact:** the triage and drafting features exist (product pages + trade press). **Aspiration:** 18.5 h is from Karbon's own user survey, self-reported, for the whole platform, not the AI. **Avoidance:** nothing I read says where the e-mails are processed, which model is used today, or what happens to client data, and that's the first question a Belgian firm's insurer would ask. | Same pattern as Week 3: the number is real-sounding and self-reported. Different object: my vendors sell me a *model* (price per token); this vendor sells a *workflow* (the inbox moves into its platform), so the claim is about the firm's time, and the risk is about the firm's data. |
| 4 | Value quantification | What is the benefit worth, in this sector's own metrics? | **Two very different numbers, and the brief hides the gap.** Routing: if triage saves a junior 1 minute per e-mail, 1,200 × 1 min = 20 h/day × €65 = **≈ €1,300 a day** of junior time. Partner drafts: if 10% of e-mails need a partner reply (my assumption: 120/day) and a draft saves 3 minutes each, that's 6 h/day × €200 = **≈ €1,200 a day**, *but only if those hours are billed*. The brief's own trap: freed partner time that becomes 5pm finishes is wellbeing, not revenue. I couldn't find how Belgian firms bill bookkeeping (hourly or fixed yearly fee). If it's a fixed fee, the saving is margin, not revenue. | My value model is per inquiry and tiny (€87.50/year DJ, Week 4). Here the value is large on paper and the question isn't "is it big enough?" but **"what happens to the hour?"** The sector's metric is billable hours, mine is gigs. |
| 5 | Market mechanism thinking | How do customers find and choose suppliers, and is that changing? | Clients find an accountant through referrals (bank, other entrepreneurs) and check **ITAA recognition**: client directories tell people to "always check whether your accountant is ITAA-recognised" [D1]. Switching accountant is rare and slow (a mandate transfer). The real market shift isn't AI search, it's **consolidation**: PIA Group, based in Roeselare, reports 56 office brands and 96 offices in the Benelux and took over its 13th firm in 2025 [P1]. An AI assistant recommending a firm matters less than being the firm a group buys. | In my beat, discovery is the open question (Week 5: DJ Thorax named in 0 of 2 AI-assistant runs). Here the gatekeeper is a professional register and a referral, not an AI, so this skill nearly didn't apply. |
| 6 | Cost projection | What does it cost at this sector's real volume and seasonality? | Tokens scale linearly and stay small (10× = ≈ $20K/year, only realistic at group level, like PIA). **What breaks is the human check at the peak.** At 4,000 e-mails a day, drafts queue for partner review exactly in the fortnight the system exists for. And Belgium has more than one peak: Tax-on-web personal income tax was due **15 July 2026**, returns with specific income **16 October 2026** [F1], plus Biztax in the autumn [F2]. So "two weeks a year" is probably "two to four peaks a year". Size the review capacity for the peak, or the queue becomes the failure. | My Week 8 projection found the same thing at a tiny scale: what grows is my review time, not the token line. Different: I have wedding season, they have legal deadlines they can't move. |
| 7 | Lock-in detection | What would leaving cost here, given these systems? | Lock-in sits in the **workflow, not the model**. A platform like Karbon brings the Outlook inbox into its own triage view [K2], so leaving means retraining 85 people and moving work history. The safer pattern: keep e-mail in Microsoft 365, keep client files in the existing DMS, and put the AI behind one integration that only reads and writes drafts. Then changing provider is a configuration change. | Identical principle to my Week 7/8 "connect" decision (one function, provider in config). Different weight: for me, leaving costs an afternoon. For 85 people it's a change project. |
| 8 | Design defense | What does the architecture look like, and what would a board attack? | **Two stages, different rules.** Stage 1: classify every e-mail (team, urgency, type) and identify the client from the **sender address matched to the client record**, never from a name in the text. Stage 2: draft replies only for admin types (missing document, appointment, status of a return), with retrieval locked to that one client's file. **No drafts for tax questions**: those go to a person, flagged. Pilot one team, measure wrong-client rate and partner review minutes. **The board's attack:** "show me that a draft can never contain another client's data." The design answer is the retrieval scope, not the prompt. | Same shape as my design: AI reads, code decides the money part, a human sends. Different weak point: mine is one field, theirs is the boundary between clients. |
| 9 | Attack surface thinking | Which of the four threats actually bites here? | **(a) Impersonation / fraud:** a fake "client" e-mail asking to send last year's return, or to change the bank account for a refund. An AI that drafts a helpful reply makes the fraud easier. **(b) Data leaking across clients** through retrieval (row 2). **(c) Injection through attachments** (a PDF that contains instructions). **(d) Shadow AI:** staff pasting client e-mails into a free chatbot because the official tool is slower. (a) and (b) bite hardest, because both turn into confidentiality breaches. | My Week 9 top risk was also shadow AI (me pasting a WhatsApp into a free chatbot). New here: **impersonation** of a client to get money or documents. Nobody gains much by faking a DJ inquiry. |
| 10 | Regulatory reasoning | What regime applies? | **AI Act:** triage and drafting decide no one's access to work, credit or essential services, so no Annex III point. Minimal risk, with Art. 50(1) not triggered as long as a person reviews and sends (the same reasoning as my Week 10 Lab B). **GDPR:** clients' financial data, and tax files can hold special-category data (health, e.g. disability status in a personal tax return). Lawful basis for live use: the contract. **Sector-specific, and the heavier part:** the profession is regulated by the **ITAA** under the law of 17 March 2019 on the professions of accountant and tax adviser [L1]. Accountants are also bound by professional secrecy and by the anti-money-laundering rules, which include a ban on tipping off a client about a suspicious-transaction report. *I couldn't verify the exact secrecy article for ITAA members in the sources I found* (§3, answer 4). And per the brief, the firm's liability insurer asks how advice is generated. | Same AI Act answer as my beat (minimal risk because a human sends). **Completely different weight:** my real legal work was GDPR (≈ 9 h, €540). Here GDPR is the floor, and professional secrecy, AML and the insurer sit on top of it. |

**Sources (all read 18 Dec 2026):**
- [K1] Karbon, "Email Management for Accounting Firms": https://karbonhq.com/features/email-management/
- [K2] CPA Practice Advisor, "Karbon introduces AI coworker Kai" (3 Jun 2026): https://www.cpapracticeadvisor.com/2026/06/03/karbon-introduces-ai-coworker-kai/184484/ and Karbon, "Introducing Karbon AI": https://karbonhq.com/resources/introducing-karbon-ai/
- [K3] Karbon, "AI for accounting firms" (claim from Karbon's own 2024 usage survey): https://karbonhq.com/en-GB/lp/ai-for-accounting-firms
- [T1] Titeca on Indeed: "10 verschillende vestigingen en 220 medewerkers" (undated): https://be.indeed.com/cmp/Titeca-Pro-Accountants-&-Experts-1 ; Titeca's own author page on Jubel lists 13 offices: https://www.jubel.be/author/titeca/ ; Roeselare entity 12.4 FTE in its last accounts: https://www.companyweb.be/en/0433459643/titeca-accountancy-roeselare
- [P1] PIA Group, "A&B Partners Waregem is 13de nieuwkomer van PIA Group in 2025": https://pia.be/nl/nieuws/a-b-partners-waregem-is-13de-nieuwkomer-van-pia-group-in-2025 ; PIA's Kantoor Marel (Roeselare, ~20 accountants and tax specialists): https://www.pia.be/kantoren/marel
- [C1] Clearfacts (Belgian pre-accounting platform, Wolters Kluwer since July 2024), "up to 70% less manual data entry" claim on a directory page with no method: https://www.shyft.ai/tools/clearfacts
- [D1] Bobex, accountants in West-Vlaanderen ("controleer altijd of uw boekhouder ITAA-erkend is"): https://www.bobex.be/nl-be/boekhouder/west-vlaanderen/
- [F1] FOD Financiën, "Belastingaangifte 2026": https://fin.belgium.be/nl/particulieren/belastingaangifte/indienen/belastingaangifte
- [F2] OECCBB blog, "Biztax tot 15 oktober, aangiften met specifieke inkomsten tot 31 oktober": https://blog.oeccbb.be/nl/article/biztax-tot-15-oktober-aangiften-met-specifieke-inkomsten-tot-31-oktober/32475
- [L1] Chamber of Representatives, bill 54K3522 (the 2019 law on the professions of accountant and tax adviser): https://www.dekamer.be/doc/FLWB/pdf/54/3522/54K3522001.pdf

---

## 2. The seven-row record

| | Mine |
|---|---|
| **Sector** | Professional services: e-mail triage and reply drafting at a mid-sized Belgian accounting firm (sector scenario 3) |
| **Two real companies found** | **Titeca** (head office Heirweg, Roeselare; accountancy and advice in West- and Oost-Vlaanderen and Hainaut; 10 offices and 220 staff on Indeed, 13 offices on its own page: the sources disagree, and I couldn't settle it) [T1]. **Kantoor Marel** in Roeselare, ~20 accountants and tax specialists, part of **PIA Group** (56 office brands, 96 offices, 13 acquisitions in 2025) [P1]. One mid-sized firm, and one mid-sized firm inside a consolidator. |
| **Real vendor + one claim they make** | **Karbon**: AI triage that labels, routes and drafts replies, human presses send. Claim: "saves every employee 18.5 hours each week" (own user survey, whole platform; 3 h of it is e-mail) [K1–K3]. Second, Belgian: **Clearfacts** (document recognition + booking suggestions, Peppol), "up to 70% less manual data entry" on a directory page with no method [C1]. |
| **Regulator or standard that applies** | **ITAA**, the Institute for Tax Advisors and Accountants, under the law of 17 March 2019 [L1]. Also the AML rules (tipping-off ban) and the FOD Financiën filing deadlines that create the peaks [F1][F2]. |
| **The skill that was hardest to apply here, and why** | **Value quantification.** The arithmetic was easy. What I couldn't find is how a Belgian firm bills: hourly or a fixed yearly fee per client. That decides whether a saved partner hour is revenue, margin or nothing. Every number in row 4 of the field sheet hangs on it, and it isn't on any website. |
| **One thing the brief got wrong, or left out** | **Left out:** the anti-money-laundering duty. An AI that helpfully drafts a reply can break the tipping-off ban if the client is the subject of a report. No triage rule in the brief would catch that, because nothing in the e-mail says so. **Got thin:** "two weeks before filing deadlines" is probably several peaks (July, October, autumn Biztax), not one. |
| **One thing an insider would immediately tell me I have wrong** | That most of the 1,200 e-mails a day aren't questions at all. They're **documents arriving** (invoices, bank statements, receipts), which already flow through tools like Clearfacts and Peppol. The part a drafting AI could help with is probably much smaller than 1,200, so my value row is too high. |

---

## 3. Transfer reflection (Activity 1, Step 4)

1. **Which questions were identical to my beat? (universal)**
   - **Cost: tokens × volume × price, and the model is the cheap line.** For me ≈ €0.0047 per inquiry, for them ≈ $0.006 per e-mail. In both cases the cost that scales is the person who checks the output.
   - **Does a human send it?** In both, that one design choice keeps the system at minimal risk under the AI Act (Art. 50(1) not triggered) and out of GDPR Art. 22.
   - **Is the vendor number self-reported?** Karbon's 18.5 h is a user survey, just like the Week 3 claims. My own measured 25/40 is less impressive and more useful.
   - **Where is the lock-in?** In the workflow, not the model. Same answer at 1 person and at 85.

2. **Which answers changed completely? (sector-specific)**
   - **What the worst error is:** for me a wrong field (the decks), for them the **wrong client**. Same tool, a different kind of failure.
   - **Which law does the heavy lifting:** for me GDPR, ≈ €540 of work. For them professional secrecy, AML and the insurer, with GDPR as the floor.
   - **What the saved time is worth:** for me it's my own time, and the question is whether there's enough of it (≈ 7 inquiries a month). For them the volume is there, and the question is whether the hour gets billed.
   - **How customers find suppliers:** for me AI search and Instagram, for them a professional register, referrals and consolidation.

3. **Which skill was hardest to apply, and why?** Value quantification, because it depends on the billing model, which is inside knowledge (§2). Second hardest: regulatory reasoning, because I couldn't find the exact secrecy article for ITAA members in the time I had, and the AI Act part, the part I know, turned out to be the least important.

4. **What did I need to look up, and what did I assume?**
   - **Looked up:** the companies and their size (sources conflict on Titeca), the vendor and its claim, the ITAA and the 2019 law, the 2026 filing deadlines, Clearfacts' ownership.
   - **Assumed:** 4,000 input tokens per e-mail, 10% of e-mails needing a partner, 1 and 3 minutes saved, partner rate €200, two peaks a year in the cost line, the billing model, that tax files can hold disability or health data, and that professional secrecy applies to ITAA members the way it applies to auditors (I found the auditors' brochure, not the accountants' article). **The assumptions sit exactly in the rows that carry the business case**, which is where a real consultant would get caught.

5. **The one thing an insider would tell me I got wrong:** that the e-mail volume is mostly documents, not questions (§2, last row), and probably also that partners don't review drafts at all, a senior does. If that's right, the value is junior and senior time at €65–€100/h, not partner time at €200, and the case shrinks by half.

---

## 4. Transfer brief: back to my own beat

**My sector:** events and hospitality services, sold by a one-person business: a DJ (DJ Thorax) and, since Week 8, the same intake for my web studio (Thorax Studio). Private clients (weddings, sweet 16s), youth movements and student associations, small businesses. ≈ 7 inquiries a month across both, ≈ 35 DJ inquiries a year.

| # | Skill | The answer for my beat | Universal (the question I'd ask in any sector) | Sector-specific (the answer only my sector gives) |
|---|---|---|---|---|
| 1 | Cost literacy | €0.0047 per inquiry (2 calls, Haiku 4.5), €0.40 a year at Month-1 volume (Week 8). | Tokens × volume × price. | The volume is so small that the token bill is invisible, and the **review time** (€5.14 per correctly handled inquiry) is the whole cost. |
| 2 | Capability skepticism | Haiku + prompt v2: 25/40 fully correct, gear error 3/40 on 20 real inquiries (Run 3). Llama 3.2 3B: 3/30. | Can it do this on my data, measured? | It fails on one **physical** fact: who brings the decks. Free text contradicts the tick box ("ze hebben een installatie, maar…"). |
| 3 | Vendor claim detection | DJ booking software sells "AI inquiry intake" (Week 6: Check Cherry, $29/month). No accuracy numbers on Dutch inquiries. | Is the number self-reported? On whose data? | Vendors in my niche are US tools for English e-mails, and my inquiries are Dutch, half form, half WhatsApp. |
| 4 | Value quantification | At most €87.50 a year for the DJ half (Week 4). One gear miss costs ≈ €300. With the studio at 15 inquiries a month: payback ≈ 14 months (Week 8). | What does it replace, in euros? | **One error wipes out years of savings**, because the error lands on a single date. The value is limited by volume, not by price. |
| 5 | Market mechanism | DJ Thorax was named in 0 of 2 AI-assistant runs for "wedding DJ near Izegem" (Week 5). | Who controls access to my customers? | Discovery runs on Instagram, word of mouth and, increasingly, AI assistants, unlike the accountant's register and referrals. **Inquiry volume is my gate**, so discovery decides whether the tool is ever worth building. |
| 6 | Cost projection | 3× growth: token line under €1/month; review time grows linearly (Week 8). | What happens at 10×? | My "scale" is 30 inquiries a month, not 4,000 a day. And the peak is **seasonal by choice** (wedding and fuif season), not set by law. |
| 7 | Lock-in | Connect, not build or buy: one function, provider in config, 30-call regression set (Week 7/8). | Can I leave, and what does it cost? | Leaving costs me an afternoon. The real lock-in risk is moving my 16-row pipeline into a CRM. |
| 8 | Design defense | AI reads and drafts, **the price comes from my table in code**, a Gmail draft waits until I press Send, tick-box check on the gear field (Week 8/9). | Can I defend every choice to someone who wants to say no? | The thing to defend isn't client separation (one client per mail) but **the one field that sends me to a gig without the right gear**. |
| 9 | Attack surface | Top three: shadow AI (me + a free chatbot), data to the provider, the log sheet; form-remark injection moved the gear field 2/2 on Llama (Week 9). | How could this be attacked? | Nobody profits from faking a DJ inquiry, so **impersonation, the accountant's top threat, barely exists for me**. My worst attacker is my own shortcut. |
| 10 | Regulatory reasoning | Minimal risk under the AI Act. GDPR is the work: ≈ 9 h, €540. Minors' data in sweet-16 inquiries (Week 10). | Which tier, which data, which sector rules? | **No sector regulator** for a DJ. But private events mean family data and minors, so the sensitive part is who the party is for, not the money. |

### Three universal principles (true in my sector and in the accounting firm)

1. **The model is the cheapest line, and the person checking the output is the most expensive.** €0.0047 vs €5.14 per inquiry for me, ≈ $0.006 per e-mail vs a partner at €200/h for them.
2. **The human who presses Send sets the legal tier.** In both cases it keeps the system at minimal risk (Art. 50(1)) and out of Art. 22. Remove the human and both systems change tier and duties.
3. **Vendor numbers are self-reported until you measure them on your own data.** Karbon's 18.5 h a week and my own Haiku result (25/40) are different kinds of evidence, and only one of them can be checked.

### Three sector-specific risks for my beat (what a generalist would miss)

1. **One-shot events.** A wedding can't be re-run. A wrong field (decks, date, start time) isn't a delay, it's a no-show, ≈ €300 plus my reputation. An accountant can correct a reply tomorrow. I can't correct a missed first dance.
2. **Volume too small for statistics.** At ≈ 35 DJ inquiries a year I can't prove an error rate under 1% (that takes more than a hundred test cases). A generalist would size the test set for the accountant's 1,200 a day.
3. **The inquiries aren't where the AI is.** Most DJ inquiries arrive on WhatsApp, Instagram and the phone (≈ 2 a month, estimated), and the tool only reads e-mail and forms. A generalist would count the e-mail inbox and think that's the volume.

---

## 5. Activity 3 self-checks (short, no class discussion)

- **Comparison, four questions:** universal = cost structure, lock-in through integration, attack-surface categories. Sector-specific = error tolerance, AI Act tier, GDPR sensitivity. Marketing → HR for the same company: add Annex III (recruitment), Art. 22 and bias testing, and make human review mandatory. Same LLM, different risk, because **the context decides what an error does to a person**, not the model.
- **Risk matrix:** closest to my beat is retail (low error cost, consumer data, mostly low-risk). The outlier is healthcare (maximum on error cost, GDPR, regulation, budget). If my inquiry tool moved to healthcare, the first thing to break would be the Art. 9 data. The most similar row across industries: attack surface categories (leak, manipulation), with different stakes.
- **Function survey:** my beat sits in marketing & sales (intake, drafting replies), the lowest-risk function. Accounting e-mail triage sits between marketing (drafting) and finance (client data, confidentiality). Risk ranking low → high: marketing, operations, finance, HR.

---

## 6. What I decided

*My decisions, given in Dutch on 18–19 Dec and translated. The options were drafted by Claude; the choices are mine.*

1. **Sector: the accounting firm, not manufacturing.** Claude recommended manufacturing because it's the furthest from my beat. I chose the accountant because I know that world a bit: as a self-employed student I deal with bookkeeping myself (invoices, my accounting app, an accountant's questions), so I can judge better whether the answers make sense. Because the technology is the same as my Build, every difference is the sector's.
2. **My capstone recommendation stays:** don't invest yet, build the intake only at 15 inquiries a month. Writing this week didn't change it. If anything, the accountant shows the other side of the same logic: at their volume the case exists, at mine it doesn't yet.
3. **I missed the 14 Dec class** and say so at the top, instead of describing pooling I never did.

---

*AI use: Claude ran the web searches, drafted the field sheet, the record, the reflection and the transfer brief from the Week 11 page, the sector brief and my Week 4–10 work, and did the arithmetic. The choice of sector, the recommendation that stays and the attendance line are mine (§6). Where sources disagreed or were missing I said so rather than choose. I reviewed it before submitting. I'm not an accountant, and nothing here is legal advice.*
