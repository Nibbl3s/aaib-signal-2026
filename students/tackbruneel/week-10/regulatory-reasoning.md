# Week 10: Regulatory reasoning

**Thor Tack** · Beat: AI Cost Decisions for a One-Person DJ & Events Business · 4 ECTS · 13 Dec 2026

**Attendance, said up front:** I missed the Monday 7 Dec session. There was no pair work and no pair stress-test (Activity 3, Step D). In §2 I ran the stress-test questions on my own reasoning instead, and I've marked that as a self-test.

**How this was made:** my Activity 1 gut calls are my own. I wrote them down on 13 Dec, before I saw the framework or the reveal. Claude then walked the decision tree with me, using the Week 10 page and the Act's articles. I checked every regulatory date against at least one source dated after the Digital Omnibus (§4, "Sources"). My own Build and my beat system are the same tool and the same Thorax Studio design from Weeks 8 and 9, so the security review and this governance review describe one system.

| Evidence | Where |
|---|---|
| Activities 1 + 2: re-classification table (gut call next to framework call, the step that settled it, what changed) + the gap | §1 |
| Activity 3: my Build under the AI Act and under GDPR (two tables), test-input check and fix, self stress-test, beat set-up | §2 |
| Lab A: GDPR overlap worksheet, Scenario 8 (credit scoring) | §3 |
| Lab B: compliance runway for my beat system (Thorax Studio intake): dates with sources, start date, cost, one uncertainty | §4 |
| Capstone Checkpoint 3: evidence check against the seven criteria | §5 |
| What I decided | §6 |
| Signal post 10 | [`../posts/week-10.md`](../posts/week-10.md) |
| Build log: "Regulatory — from Week 10" + the redaction commit | [`../build/log.md`](../build/log.md), [`../build/test-set.md`](../build/test-set.md) |

**The decision tree I use throughout (from the Week 10 page):** Step 1: prohibited practice (Art. 5), and *who* the ban applies to? → Step 2: Annex III use? → Step 3: Annex I product (safety component)? → Step 4: does it interact with people, generate content or process personal data? (yes = low-risk with transparency duties, no = minimal).

---

## 1. Activities 1 + 2: re-classification table

The gut column is my own (13 Dec, written before the framework, no searching). V/H/L = prohibited / high-risk / low-risk.

| # | Use case | Gut call (mine, before the framework) | Framework call | Step that settled it (incl. the steps that ruled things out) | Changed? Why |
|---|---|---|---|---|---|
| 1 | AI resume screening, bottom 80% auto-rejected | **H**: AI screening CVs for hiring is high-risk | **High-risk (Annex III, point 4: employment, recruitment and filtering of applications)** | S1: no ban. It ranks on "fit" from CVs, not emotions, biometrics or social behaviour. S2: yes, recruitment → stop | **Tier: no.** What the gut missed: auto-rejecting 80% with no human is also a solely automated decision under **GDPR Art. 22**, so it breaks two laws, not one. My Week 2 framework had already called CV *ranking* "AI-incompatible" for the 490 nobody reads. |
| 2 | Live facial recognition at a stadium against a ban list | **H**, "with certain exceptions" | **High-risk (Annex III, point 1(a): remote biometric identification)** + GDPR Art. 9 | S1: the real-time remote biometric ID ban (Art. 5(1)(h)) only covers use **"for the purpose of law enforcement"** in public spaces. A private stadium operator isn't law enforcement, so it isn't banned. S2: remote biometric identification → stop | **Tier: no. Reason: yes.** My "exceptions" were the wrong ones. I was thinking of the narrow exceptions *inside* the police ban (serious crime, a judge's authorisation). What actually keeps this out of Art. 5 is *who* runs it. The same cameras run by the police would be prohibited. And the harder problem for a private operator is GDPR Art. 9: biometric data needs explicit consent or another narrow condition, and buying a ticket isn't one. |
| 3 | Customer service chatbot (returns, shipping) | **L**: an ordinary chatbot | **Low-risk + transparency (Art. 50(1))** | S1: no. S2: no Annex III area, because it decides nobody's access to work, credit, education or services. S3: no product. S4: it talks to people → it must say it's an AI | **No.** Sharpened: low-risk still has a duty. A bot that doesn't say it's a bot breaks Art. 50(1). It would become high-risk if the same bot decided, say, who gets pay-later credit (Annex III 5(b)). |
| 4 | "Social responsibility score" from social media → loan rate | **V**: social scoring that affects a loan is prohibited | **Prohibited (Art. 5(1)(c) social scoring)** | S1: yes. It scores people on social behaviour from an unrelated context (posts, reviews) and treats them worse for it (a higher rate) → stop. It also touches credit (Annex III), but the ban comes first | **No.** Sharpened: what makes it banned is **where the data comes from**, not the technique. The same bank scoring income and repayment history is Scenario 8: high-risk, but allowed. |
| 5 | AI scores personal statements, decides who gets an interview | **H**: AI selecting students for admission | **High-risk (Annex III, point 3: access/admission to education)** | S1: no ban. Statements are text, so no emotion recognition from biometrics. S2: admission → stop | **No.** Plus: the score decides who goes forward, so Art. 22 and a human review are in play here too. |
| 6 | Spam filter | **L**: an ordinary spam filter | **Low-risk** | S1–S3: no. S4: it processes personal data (e-mails), so it's low-risk on the course tree. In practice it carries almost no AI Act duty | **No.** |
| 7 | Cameras read employees' emotions for performance reviews | **V**: emotion recognition at work is prohibited, except for medical or safety reasons | **Prohibited (Art. 5(1)(f))** | S1: yes. It infers emotions from biometric data (faces) in the workplace → stop. The medical/safety carve-out doesn't cover performance reviews | **No.** My exception was the real one. Art. 5(1)(f) does exempt medical or safety reasons (e.g. a fatigue check for a driver), but "engagement" for an appraisal is neither. |
| 8 | AI creditworthiness → mortgage yes/no and rate | **H**: assessing creditworthiness is high-risk | **High-risk (Annex III, point 5(b))** | S1: no. Income, credit history and financial behaviour are financial data, not social scoring. S2: creditworthiness → stop | **No.** This is the pair to #4: same bank, same loan, a different data source, a different tier. |
| 9 | AI translation of internal HR documents, human reviews all | **L**: translation with a human check | **Low-risk** | S1: no. S2: "HR" is in the description, but Annex III employment covers *decisions about workers*, and translating a document decides nothing about anyone. S3: no. S4: it generates content → low-risk, and a human reviews before publication | **No.** Sharpened: the word "HR" tempts you towards Annex III, but the use decides the tier, not the department. |
| 10 | Store cameras infer ethnicity and age → targeted ads | **V**: categorising people by ethnicity with biometric data is prohibited | **Prohibited (Art. 5(1)(g) biometric categorisation inferring race/ethnicity)** | S1: yes → stop. *Who:* unlike #2, this ban isn't scoped to law enforcement, so a retailer is caught | **No.** The contrast with #2 is the lesson: one ban covers everyone, the other covers only the police. |

### The gap (one line each)

- **Changes:** 0 of 10 tiers changed. Reasons sharpened on #2 (who the ban applies to), #4 vs #8 (the data source decides) and #9 (the department label doesn't decide).
- **Which tier did my gut get wrong most?** None on the tier. 10/10 is less impressive than it sounds, though: #4, #7 and #10 are almost word for word on the banned list. The real test was #2, and there my tier was right for the wrong reason.
- **Under- or over-classified?** Neither in the ten scenarios. I *did* over-classify my own system: my gut said high-risk, and the tree says minimal risk (§2, §4). Over-classifying costs paperwork, under-classifying costs fines, and with my own tool my gut went the expensive-paperwork way.
- **Scenario 2:** I didn't reach for "prohibited", but I'd have defended "high-risk" with the wrong argument. The words that settle it: *"for the purpose of law enforcement"* (Art. 5(1)(h)).

---

## 2. Activity 3: my Build, classified

**The Build:** one prompt that reads one booking inquiry for my DJ business (form answer or e-mail, mostly Dutch) and returns 10 booking fields plus what I still have to ask before I can quote. It was tested on Claude Haiku 4.5, Gemini 3.1 Flash-Lite (Week 6) and Llama 3.2 3B on my laptop (Week 7). Latest result: 25/40 fully correct, gear error 3/40 (Run 3, `../build/log.md`).

**Who is who under the Act:** Anthropic, Google and Meta are the **GPAI model providers**. I'm the **deployer**, because I'd use it professionally for my business. Since I'd also build it into my own Apps Script under my own name, I'm technically the **provider of the AI system** too. At this tier that adds almost nothing, but it means nobody else holds the paperwork.

### Step A: the AI Act table

| | |
|---|---|
| **What it does, in the Act's language** | An AI system built on a general-purpose model. It extracts structured information from text that prospective clients send me and flags what's missing. The output goes only to me (the deployer), who uses it to prepare a quote. It doesn't talk to the client, doesn't publish anything and decides nothing about a person. |
| **Prohibited? Why or why not** | **No**, step by step. Social scoring: it scores *events* (date, venue, gear), not people's behaviour or traits. Emotion recognition / biometric categorisation: text only, no biometric data. Manipulation / exploiting vulnerability: it never addresses the client. Facial scraping, predictive policing, intimate imagery: not applicable. *Who:* these bans apply to any provider or deployer, so no actor exemption rescues me, but none of them is triggered. |
| **High-risk? Annex III category, or why none applies** | **No.** Point 4 (employment): clients hire *me*, the tool selects no workers. Point 5 (essential services): a DJ quote isn't credit, insurance, public benefits or emergency triage. Point 1 (biometrics): no biometric data. Points 2, 3, 6–8 (infrastructure, education, law enforcement, migration, justice): not applicable. **Annex I (Step 3):** not a safety component of a regulated product. |
| **My tier, with the reasoning** | **Minimal risk** under the Act's actual articles (on the course tree, "low-risk" at Step 4 because it processes personal data). The only AI Act duty that clearly applies to me is **Art. 4 AI literacy**: since the Omnibus, deployers have to *take measures* for the AI literacy of the people operating the system, which here is me. |
| **Transparency obligations that apply** | **None today.** Art. 50(1) (tell people they're dealing with an AI) applies to systems that *interact directly* with people, and only I see the output. Art. 50(2) (marking synthetic content) is for content generated for others, and mine is JSON for me. This changes the moment any of it reaches the client without me in between (§4). |

### Step B: GDPR, separately

| | |
|---|---|
| **Does it process personal data?** | **Yes.** Private clients' names, e-mails, phone numbers, home addresses and family events (a named teenager's sweet 16 with its date and venue, a couple's wedding date). Company inquiries carry a contact person. Normally no special-category data (Art. 9), but sweet 16 and 18 parties mean minors' data comes in. |
| **If yes: lawful basis** | **Live use** (reading an inquiry to answer it): Art. 6(1)(b), steps taken at the client's request before a contract. That's the strongest basis I have, and it doesn't need consent. **Test use** (re-using real inquiries to test the tool, and publishing them in a public repo): a different purpose, so at best Art. 6(1)(f) legitimate interest, after the Art. 6(4) compatibility test. Testing a tool I'd use on the same kind of data is close to the original purpose, but **publishing it is not necessary for that purpose**. That's why the test set has to be stripped further than "names removed" (Step C). My booking form existed long before the Build, so its privacy text can't mention AI processing or testing. |
| **Does it make or support a decision about a person?** | It *supports* my decision to quote, and the price comes from my own table in code. The decision is about an event (which gear, which hours), not about the person's rights or access to anything. |
| **Article 22 in play?** | **No.** Not solely automated: I read and send every quote myself. And a DJ quote has no legal or "similarly significant" effect on the client. It would get closer if I let the system auto-decline dates or auto-send prices, but even then a quote is an offer the client can ignore. |
| **Where do the test inputs live, and did I anonymise them?** | In the **public** shared class repo on GitHub: `../build/test-set.md`, with copies in `../build/run3/inputs/` and the raw Week 6 API file. They were also sent to Anthropic (Haiku runs), to Google (two Gemini API calls in Week 6) and to my own laptop (Llama, nothing leaves). Names, e-mails and phone numbers were removed in Week 2. **But that turned out to be pseudonymised, not anonymous.** See Step C. |

### Step C: checking my own test inputs, and what I did

I searched every file in my folder, including the git history, for names, e-mail addresses and phone numbers: none. Then I read all 20 inputs as a neighbour from Izegem would:

| Found | Why it's still personal data (or confidential) | What I did (commit `2cf3d95`, 13 Dec) |
|---|---|---|
| T19: a client's family-named company **with its billing address and a VAT line** | A family-named small company can be a sole trader, and then its name and address *are* a person | Replaced with `[bedrijf]` and `[facturatieadres]` |
| Client organisation and party names (a hospital department's farewell party, two youth movements, a supermarket, a student presidium, a named fuif) | Mostly organisations, not people, but together with a date they point to a small group of people. And they're my clients, which I shouldn't publish anyway | Replaced with labels like `[ziekenhuisdienst]`, `[jeugdbeweging] Izegem`, `[naam fuif]`. **I kept the town** where it was part of a name, because my Build's measured T11 venue error ("Izegem") comes from that very word. Removing it would quietly fix a failure. |
| T14: "(van je vader?)" | Family detail with no test value | Removed |
| Private parties with **date + venue/town** (T07, T10, T13 weddings, T16 sweet 16, T17 sweet 18) | Date + place + type of party is enough for locals to identify the family. This is the textbook case of pseudonymised data (GDPR Recital 26) | **Kept**, my choice (§6): the date, start/end time and venue are 4 of the 10 fields the Build is scored on. Removing them would kill the test. Documented as residual risk. |
| The older versions | Still in the git history of the shared class repo | Can't be fixed by me without rewriting a shared repo. Noted in `test-set.md` |

No scored field changed. The redaction is its own commit, separate from this week's work, and it's logged at the top of `../build/test-set.md`. What I learned: in Week 2 I "anonymised" by removing direct identifiers. Under GDPR that's only pseudonymisation. The test that matters is whether someone who knows the area can recognise the party, not whether the name is gone.

### Step D: stress-test (self-test, no pair; I missed the session)

| Push question from the page | My answer |
|---|---|
| "Are you sure no step-1 ban applies?" | Yes. I walked all nine (Step A). The closest is social scoring, and it doesn't apply because the tool rates events, not people. |
| "Who does that ban apply to?" | All nine apply to every provider and deployer, except real-time biometric ID (law enforcement only). So no actor carve-out matters for me in either direction. |
| "Does your tool make or support a decision about a person?" | It supports a decision about an *event quote*. The honest weak spot: if the gear field is wrong (2/30 in Week 8, 3/40 in Run 3) the client gets a wrong price. That's a contract and reputation problem (Air Canada logic, Week 9), not an AI Act tier. |

### Step E: beat set-up

Beat system = my **Thorax Studio intake** from Signal posts 8 and 9: public step form (Firestore), Gmail and my DJ Google Form → Apps Script → Haiku EXTRACT (this Build) + DRAFT → price from my table in code → Gmail draft → I press Send. **My first guess (gut): high-risk.** Worked out in §4.

---

## 3. Lab A: GDPR overlap worksheet, Scenario 8 (AI credit scoring)

*I asked for the easiest of the three. Claude proposed Scenario 8, because two recent CJEU rulings answer exactly the Article 22 questions, so less of it is guesswork.*

| | |
|---|---|
| **What personal data does it process? Any special category (Art. 9)?** | Identity, income, employment, existing loans, repayment history, account transactions, address. **Not special category by design, but transactions can reveal it**: payments to a union, a political party, a church or a pharmacy. The CJEU (*Meta v Bundeskartellamt*, C-252/21, 2023) treats data that *reveals* sensitive information as special category. So either filter those merchant categories out before training, or find an Art. 9 condition, which a bank won't have. |
| **Lawful basis for the training data, and the documentation that proves it** | The training data is *past* customers' loan files, collected to decide *their* loans. Training a new model is a new purpose. The realistic basis is **legitimate interest (Art. 6(1)(f))** plus the **Art. 6(4) compatibility test**: credit risk is close to the original purpose and customers can expect it, with pseudonymisation and minimisation as safeguards. "Legal obligation" (the bank must assess creditworthiness under consumer credit law) covers *doing* the assessment, not training a model. **Documentation:** a Legitimate Interest Assessment, a **DPIA** (Art. 35: mandatory, because this is systematic scoring with significant effects), the record of processing (Art. 30), a data lineage sheet for the training set (which files, which period, what was dropped), and, under the AI Act, the Art. 10 data-governance file for high-risk training data (representativeness, bias examination). |
| **Art. 22: solely automated with a significant effect? What must the company offer?** | **Yes**, as the scenario is written: "the AI output determines" the mortgage and its rate. A mortgage refusal is a significant effect. The CJEU's *SCHUFA* ruling (C-634/21, Dec 2023) says even a score produced by someone else counts as an automated decision when it plays a determining role. So the bank needs an Art. 22(2) ground (necessary for the contract, or explicit consent) and must offer **human intervention, the right to give its view and the right to contest**. It also owes **meaningful information about the logic involved** (Art. 13–15). *Dun & Bradstreet Austria* (C-203/22, Feb 2025) says that means an explanation the person can actually understand, not the formula. |
| **The hardest data subject right for this system, and why** | **Rectification.** If a repayment was wrongly recorded as missed, the person was refused on wrong data, *and* the model learned from a wrong label. Correcting the record fixes the next decision, not the past one and not the model. Erasure is easier here than it looks, because the bank has to keep loan files for legal reasons (Art. 17(3)(b)), so most live-customer erasure requests can lawfully be partly refused. A wrong fact can't be refused. |
| **My erasure plan: one person asks to be deleted from the training data** | 1. **Keep the training set keyed** (customer ID → rows, versioned), so one person can be found in minutes. 2. Within one month (Art. 12(3)): delete them from the training set and every copy, except the parts the bank must legally keep (refuse those under Art. 17(3)(b) and say so in writing). 3. **Don't "un-train" per request:** retrain on a fixed schedule (e.g. quarterly) from the cleaned set, and tell the person when their influence will be gone. 4. Test that the model doesn't memorise individuals (it shouldn't, as a tabular scoring model), so the weights themselves hold no retrievable personal data in the meantime. 5. Log the request and the retrain date. Cost driver: the scheduled retrain is planned anyway, so erasure becomes a data-pipeline job, not a model job. |
| **Where the AI Act and GDPR stack (met twice vs once)** | **Met twice, by one well-designed step:** the human review. AI Act Art. 14 (oversight designed in) + Art. 26 (deployer uses it) and GDPR Art. 22(3) (human intervention on request) can be the same credit officer with real authority to overrule, but it has to be documented for both. **Transparency, twice:** GDPR Art. 13–15 plus AI Act Art. 26(11) and Art. 86 (explanation of high-risk decisions). **Assessment, twice but linked:** the DPIA (GDPR) and the **Fundamental Rights Impact Assessment** (AI Act Art. 27, required for deployers of credit-scoring systems), which can build on the DPIA. **Only once:** the conformity assessment and EU registration (AI Act only, deadline 2 Dec 2027) and the lawful basis for training (GDPR only, which applies today). |

---

## 4. Lab B: compliance runway for my beat system (Thorax Studio intake)

The system isn't live. My Week 8 decision was to build it only once the studio gets **15 inquiries a month** (now about 7). So this is the runway for the day I build it, plus what already applies today.

| | |
|---|---|
| **Tier, with the step and Annex reference that settled it** | **Minimal risk** (course tree: low-risk at Step 4). **Step 1:** no Art. 5 practice. It reads text and drafts replies, and scores, categorises or manipulates no one. The bans apply to every deployer and none is triggered. **Step 2: no Annex III point applies.** Point 4 (employment) no, the clients hire me. Point 5 (essential private services: credit, life/health insurance) no, a DJ set or a website isn't essential and nobody's creditworthiness is assessed. Point 1 (biometrics) no, text only. **Step 3:** no Annex I product. **Step 4:** it processes personal data and generates text (draft replies), but the drafts reach the client only after I've read and sent them myself, so **Art. 50(1) is not triggered**. **My gut said high-risk** because it touches clients and money. The tree says the price comes from my own table in code and nothing decides anyone's access to anything. |
| **Which Week 9 findings change the answer or the priorities?** | **The tier: none.** Injection (T1) and the confidently wrong draft (T6) are accuracy and contract problems. Accuracy and robustness duties (Art. 15) only bind high-risk systems. **The order: a lot.** In Week 9, data to the provider (T3) and the log sheet (T4) scored "Medium" because no attacker needs them. Under GDPR they're **duties that apply today**: a processor contract (Art. 28), a lawful transfer to the US (Art. 44–46) and a retention limit (Art. 5(1)(e)). Shadow AI (T5), me pasting a client's WhatsApp into a free chatbot, is the worst one legally: client data handed to a provider with no contract, under consumer terms. **New fix order: T5 → T3 → T4 → T1 → T6.** In Week 9 it was T5 → T1 → T6, so security and law agree on T5 and disagree on the rest. |
| **Obligations, each with its date and source** | **Art. 5 bans + Art. 4 AI literacy:** since **2 Feb 2025**. Not moved by the Omnibus. For a one-person studio, literacy means a short note on how I use and check the tool (the Week 8 runbook). Since the Omnibus it's a duty to *take measures*, not to guarantee a level [1][3]. **Art. 50 transparency:** applies since **2 Aug 2026**, and the grace period ended on **2 Dec 2026** [W10]. Not triggered while I send every mail myself. **Annex III high-risk:** **2 Dec 2027** (moved from 2 Aug 2026 by Regulation (EU) 2026/1744, OJ 24 Jul 2026, in force 27 Jul 2026) [1][2]. Not applicable. **Annex I:** **2 Aug 2028** [1]. Not applicable. **GDPR** (Regulation (EU) 2016/679): applies since **25 May 2018**, enforced in Belgium by the Gegevensbeschermingsautoriteit. Privacy notice on my forms (Art. 13), processor contracts (Art. 28), transfers (Art. 44–46), retention (Art. 5(1)(e)), security of the log sheet (Art. 32). **Fines so far:** I found no AI Act fine anywhere as of 13 Dec 2026. Enforcement started on 2 Aug 2026, and the first AI Office actions were information requests to model providers [4]. |
| **My honest start date** | The 3–6 month conformity runway doesn't apply: there's no high-risk deadline to count back from. **But the GDPR deadline isn't in 2027, it's day one**: the first real inquiry that goes through the system. Counting back: the compliance tasks below are about 1.5 days of work, so they go **first in the build**, at least a week before go-live. My Week 8 table puts 15 inquiries a month at roughly Month 6, which means ≈ **June 2027** if the pipeline grows as planned. **One item can't wait for the build: T5 shadow AI already happens without the system.** Its honest start date is **now** (Dec 2026), and it's already late. |
| **Rough compliance cost, line by line (my time at €60/h)** | **Assessment:** this classification, done in coursework: €0 extra. **Documentation:** privacy notice for the step form, the DJ form and djthorax.com, naming the AI provider as a processor (1.5 h = €90). One-page record of processing (1 h = €60). AI-literacy note added to the Week 8 runbook (0.5 h = €30). **Oversight design:** already in the design (Gmail draft, I press Send) plus the Week 9 tick-box check: €0 extra for compliance. **Data audit:** test-set redaction, done 13 Dec (1 h = €60). Strip phone and e-mail before the API call (1 h = €60, = Week 9 fix T3). Auto-delete log rows after 90 days (1 h = €60, = Week 9 fix T4). **Provider contracts:** check that Anthropic's commercial terms include a DPA and see what transfer basis they use, and the same for the Google services the flow runs on (1 h = €60). **Shadow-AI path** (Week 9 fix T5, also a GDPR fix): 2 h = €120. **Legal review:** optional, one hour with a lawyer or my business organisation's helpdesk, €0–200 cash. **Total ≈ 9 h ≈ €540 of my time + €0–200 cash**, of which 4 h (€240) were already in my Week 9 security budget. For comparison, the week page's high-risk example is €95–240K. Getting Step 2 right is the difference between ≈ €0.5–0.7K and that. Added to the 24 h Week 8 build, this breaks my 25-hour Year 1 cap, which is one more reason to keep the 15-a-month gate. |
| **One named uncertainty, and how I'd plan around it** | **Does an AI-drafted e-mail that I review and send count as an AI system "interacting directly" with a person (Art. 50(1))?** My reading is no: the client deals with me, and I'm the one who writes and sends. The Commission's Art. 50 guidance is what will settle it. **Plan:** keep a one-line disclosure ("drafted with AI help, checked and sent by Thor") as a switch in config, off by default (0.5 h). If the guidance says yes, I turn it on that day, and that's the only change. This matters because of my decision in §6: I don't want to disclose voluntarily, so I need to know quickly when I must. The second thing that would flip this: **auto-send.** The moment a draft goes out without me, Art. 50(1) clearly applies, and Art. 22 starts to matter. |

**Sources** (all read 13 Dec 2026):

- [1] White & Case, "EU AI Omnibus enters into force, amending the AI Act": https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act. Also Lewis Silkin, "The Digital Omnibus on AI enters into force today" (27 Jul 2026): https://www.lewissilkin.com/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo
- [2] European Parliament Legislative Train, "Digital Omnibus on AI": https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai
- [3] Pinsent Masons, "AI omnibus for businesses": https://www.pinsentmasons.com/out-law/analysis/ai-omnibus-for-businesses (Art. 4 wording after the Omnibus; I didn't read the Official Journal text itself)
- [4] Help Net Security, "EU begins enforcing AI Act" (4 Aug 2026): https://www.helpnetsecurity.com/2026/08/04/eu-ai-act-enforcement/ and Matheson, "The European Commission's first use of AI Act enforcement powers": https://www.matheson.com/insights/the-european-commissions-first-use-of-ai-act-enforcement-powers/
- [W10] The Week 10 page, timeline table (Art. 50 grace period end, 2 Dec 2026). Not independently checked.

---

## 5. Capstone Checkpoint 3: evidence check

My capstone memo: should DJ Thorax / Thorax Studio put AI on the inquiry → quote path? Direction so far: **don't invest yet** (gate: 15 inquiries a month).

| Criterion | Weight | Evidence I have (citable) | The gap | My light |
|---|---|---|---|---|
| Value reasoning | 20% | Week 4 value model: at 2.9 DJ inquiries a month the tool saves at most **€87.50/year**, and one gear miss costs **€300**. It's only safe below a 0.8% dangerous error rate. Week 8 gate: payback 30 months at 7 inquiries/month, 14 at 15. The "no AI" option (form + price table) is analysed and currently wins. | **The weakest number, 7.5 min per inquiry, is still an estimate.** Lennart asked me to time my next 5 inquiries, and I haven't. The €300 miss cost is also an estimate. | 🟡 |
| Modality fit | 15% | Week 2 framework (extraction vs ranking vs a trained classifier). Week 4: gen-AI only for *reading free text*, never for gear or price, which stay fixed form fields + a table in code. Week 7/8: Haiku 22/30 vs Llama 3.2 3B 3/30 on the same prompt. | No written comparison against a rules-only parser (regex on the form fields) with numbers. That's the obvious non-AI alternative for the form half of my inputs. | 🟡 |
| Cost awareness | 15% | Measured tokens: Week 6 (T03 644/151, T09 949/157), Run 3 v2 1,349 in / 153 out ≈ **$0.0021 per call**. Week 8: **€0.0047 per inquiry**, Month 1/6/12 table, **€5.14 per correctly handled inquiry**, of which €0.005 is the model. Providers compared (Haiku / Gemini / Llama). Hidden costs: review time, error cost, and now **compliance ≈ €540** (§4). | No 100× point (only 1×, ~2×, ~4×). Prices were read on 19 Nov and should be rechecked before the memo. | 🟢 |
| Security review | 15% | Week 9 §4.6: six surfaces on my own design, scored, top three costed (≈ 6 h). Build attacks: form-remark injection moved the gear field on Llama **2/2**, Haiku 0/2 (but through a harness). First fix: a code tick-box check. | Haiku's 0/2 isn't measured on the raw API yet, and my production design calls the raw API. | 🟡 |
| Governance assessment | 15% | This document: tier walked step by step (minimal risk, no Annex III point), GDPR basis per purpose, Art. 22 ruled out with the reason, runway with sourced dates, **≈ €540**, one named uncertainty (Art. 50(1)), and my own test-set leak found and fixed (commit `2cf3d95`). | Provider DPA and transfer basis not checked yet. Privacy notice not written. | 🟢 |
| Integration fit | 10% | Week 8 design: Apps Script on Firestore + Gmail + Google Form I already run, a **connect** decision (one function, provider in config), 16 h build, manual fallback, €300 / 25 h budget. Week 7 lock-in scan. | WhatsApp (where most DJ inquiries arrive) is still manual. Week 9's share-sheet idea isn't designed. The new hour total breaks my 25 h cap, which needs a sentence in the memo. | 🟡 |
| Discovery strategy | 10% | Week 5 GEO audit: DJ Thorax was named in **0 of 2** live AI-assistant runs for a wedding DJ near Izegem (2 competitors named in run B). Third-party mention density 0. | Not yet tied to the memo's recommendation (if AI assistants don't find me, inquiry volume, my gate, grows more slowly). No re-run since 23 Oct. | 🔴 |

**Reading my own table:** no empty rows. Security and governance are the fullest, as the page says they should be. The two most expensive gaps are **discovery** (10%, weakest) and **the untimed 7.5 minutes** (it carries the value row, worth 20%). Both are cheap to fix before Week 12: time 5 inquiries, re-run the Week 5 query.

---

## 6. What I decided

*My decisions, given in Dutch on 13 Dec and translated. The questions and options were drafted by Claude; the answers are mine.*

1. **My gut calls in §1 are my own,** written before I saw the framework or the key. Ten out of ten tiers matched. My reason on Scenario 2 didn't: I said "high-risk, with certain exceptions", and the reason it isn't prohibited is who runs it, not an exception.
2. **The test set: I chose to strip everything the test doesn't need and keep the dates and venues.** Organisation names, party names, the billing address and the family remark are gone. The dates and venues stay because the Build is scored on them. The old versions stay in the shared repo's history, and I say so openly rather than pretend it's clean.
3. **My first guess for my own system was high-risk.** The decision tree overruled my gut: minimal risk, with GDPR as the real work. I'm keeping the tree's answer.
4. **I won't tell clients that AI helped draft my quote mails, because people in business like contact with a real person, not with AI.** Legally that's allowed only because I read and send every mail myself (Art. 50(1) isn't triggered). So the human check isn't optional for me: it's what makes not disclosing lawful. If guidance or auto-sending changes that, the disclosure line goes on (§4).
5. **Lab A: I asked for the easiest scenario.** The choice of Scenario 8 was Claude's suggestion, not mine.

---

*AI use: Claude did the plumbing (searching my repo and its git history for personal data, the redaction script, checking the dates against sources) and drafted this document from the Week 10 page, my Build files and my Week 8 and 9 work. The gut calls, the test-set choice, the first guess for my beat and the no-disclosure decision are mine (§6). The framework column, Lab A, the runway table and the evidence table were drafted with Claude against the decision tree; I reviewed them before submitting. Legal references are to the AI Act (Regulation (EU) 2024/1689 as amended by 2026/1744) and the GDPR. I'm not a lawyer, and nothing here is legal advice.*
