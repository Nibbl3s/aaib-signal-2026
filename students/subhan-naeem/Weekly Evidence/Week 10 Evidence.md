# Week 10  Regulatory reasoning

**Beat:** AI in Business Consulting · **Author:** Subhan Naeem

## Activities 1 and 2: Gut call against the framework

Decision tree: **Step 1** prohibited practice (Art. 5)? → **Step 2** Annex III area? → **Step 3** safety component of a regulated product (Annex I)? → **Step 4** interacts with people, generates content or processes personal data → low risk with transparency duties; otherwise minimal risk.

| # | Use case | My gut call (no lookup) | Framework call | Steps walked | Did my call change, and why |
|---|---|---|---|---|---|
| 1 | AI resume screening | High: good candidates can be rejected over specific CV words | **High-risk** | Step 1: not a banned practice. **Step 2: yes, Annex III point 4(a), recruitment and selection.** | No. Same tier, and my reason (decisions about people's jobs) is the reason the Act uses. |
| 2 | Facial recognition at a stadium | Low: put consent in the ticket terms | **Prohibited** if police use it live (Art. 5(1)(h), narrow exceptions); otherwise **high-risk**, Annex III point 1(a), remote biometric identification | **Step 1: yes for real-time police use.** For a private operator, Step 1 no → **Step 2: yes, Annex III 1(a).** | Yes. I treated it as a consent issue. Consent in ticket terms does not change the tier; biometric identification is high-risk or banned. |
| 3 | AI customer service chatbot | Prohibited: no personal data is processed | **Low risk with transparency duty** (Art. 50(1): tell people they are talking to an AI) | Step 1: no. Step 2: no. Step 3: no. **Step 4: yes, it interacts with people.** | Yes. Nothing about a chatbot is on the banned list; it only has to say it is an AI. My reason was also wrong: a chatbot does process personal data (names, orders). |
| 4 | Social scoring for loan approval | Prohibited: the bank checks people through their public social media | **Prohibited** (Art. 5(1)(c), social scoring) | **Step 1: yes.** Scoring people on social behaviour and using it against them in an unrelated area is banned, for banks as well as governments. | No, same tier. But the ban is about what the score is used for, not whether the data is public or private. |
| 5 | AI-graded university admissions | Prohibited: not fair, same as resumes | **High-risk** | Step 1: not on the banned list. **Step 2: yes, Annex III point 3(a), admission to education.** | Yes. Unfair is not the same as banned. It is allowed, but with high-risk obligations. |
| 6 | Spam email filter | Prohibited: it only catches obvious spam, not all of it | **Minimal risk** | Step 1: no. Step 2: no. Step 3: no. Step 4: it does not talk to people or generate content, so no Art. 50 duty. | Yes. Missing some spam is a quality problem, not a legal one. It decides nothing about a person. GDPR still applies to the emails it reads. |
| 7 | Emotion recognition in workplace monitoring | High: you can't judge people's feelings by looking at them | **Prohibited** (Art. 5(1)(f)), except for medical or safety reasons | **Step 1: yes.** | Yes. My reason was right (it is unreliable), but the Act goes further than high-risk and bans it at work. |
| 8 | AI credit scoring | Prohibited: only usable if it is logical | **High-risk** | Step 1: not social scoring if it uses financial data only. **Step 2: yes, Annex III point 5(b), creditworthiness of people.** | Yes. It is allowed, but because it decides who gets credit, it carries high-risk obligations. |
| 9 | AI translation for internal documents | Prohibited: a human checks before publishing | **Minimal / low risk** | Step 1: no. Step 2: no. Step 3: no. Step 4: it generates text, but for internal use only, so no deployer duty under Art. 50. | Yes. Translation is not banned. The human check is good practice, but it does not decide the tier. |
| 10 | Biometric categorisation for targeted advertising | High: can lead to lawsuits over racism or bias | **Prohibited** if it infers race, religion, political views, sexual orientation or similar (Art. 5(1)(g)); otherwise **high-risk**, Annex III point 1(b) | **Step 1: yes, when it infers sensitive traits.** Otherwise Step 1 no → **Step 2: yes, Annex III 1(b).** | Yes, upwards. My reason (racism, bias) is exactly what the ban covers. |

**What changed:** my instinct got the tier right on 2 of 10 (1 and 4), and partly on 10. I used "prohibited" six times, mostly for systems that are allowed: some with high-risk obligations (5, 8), some with almost none (3, 6, 9). At the same time I under-rated two real bans (7, 10) and one high-risk or banned case (2). I was judging by whether something felt unfair or risky. The Act bans only a short list of practices (Art. 5) and judges the rest by **what the system decides about people** (Annex III).

---
## Activity 3: Classifying my own Build (AI Market-Entry Risk Detector)

### A. AI Act table

| | |
|---|---|
| **What it does, in the Act's terms** | An AI system (Art. 3(1)): from a piece of market information it infers a main and a secondary risk category with reasons, a recommendation-type output. Meridian would be the **deployer**; OpenAI or Google provide the underlying general-purpose model. Because Meridian would put my prompt and `classify()` wrapper into use under its own name, it would also count as the **provider** of this small system. |
| **Prohibited? (Step 1)** | **No.** It does not score people, manipulate anyone, read emotions or use biometrics. It classifies information about countries and markets. |
| **High-risk? (Steps 2 and 3)** | **No.** Step 2: none of the Annex III areas apply. It makes no decision about a person's job, education, credit, insurance, public benefits or access to services; its "subjects" are markets, and Meridian's clients are companies. Step 3: it is not a safety component of a product covered by Annex I. |
| **My tier, with reasoning** | **Minimal risk.** Step 4: it generates text (category and reasons), but only for trained consultants inside Meridian who know it is an AI tool, and its output is not published to the public. The one thing that could move it: if it were ever used to judge **people** (for example screening a client's local partners or staff), it would need to be classified again. |
| **Transparency obligations that apply** | No Art. 50 duty for Meridian: consultants know they are using AI, and the output goes into internal analysis, not public text. Marking AI-generated content (Art. 50(2)) is a duty of the model provider. What does apply to every deployer is **AI literacy (Art. 4)**: staff must understand what the tool can and cannot do, which my "AI suggests. / You decide." sign and the AI literacy session in Lab B support. |

### B. GDPR table

| | |
|---|---|
| **Does it process personal data?** | **By design, no**: it is meant for published market text only. **In practice, yes, a little**: some Set B snippets name public figures (politicians and officials), and under GDPR a named person is personal data even when the text is public. The bigger risk is the one I found in Week 9: a consultant could paste a client memo with names, deal sizes and contract terms. |
| **Lawful basis, if so** | **Legitimate interest (Art. 6(1)(f))**: analysing published news about public roles for market-risk advice, using only what is in the published text and adding nothing about the person. Client personal data has no basis in my design and must not be entered. |
| **Does it make or support a decision about a person?** | **No.** It supports a consultant's judgement about a **market**, for a client that is a company. No individual is accepted, rejected, scored or ranked. |
| **Is Article 22 in play?** | **No.** Art. 22 covers decisions *about a person* based solely on automated processing. There is no decision about a person, and a consultant reviews every answer anyway. |
| **Where test inputs live, and anonymised?** | Set A (18 cases): written by me, in `Build/test-set.md` on GitHub, no personal data. Set B (15 real snippets): copied from published sources into `Build/test-set.md`, **not anonymised**; sent to ChatGPT (free), the Gemini API (free tier) and llama3.2 on my laptop. Week 9 attack inputs (a tariff item, a cake recipe): no personal data. |

### C. Checking my test inputs for personal data

**What I found:** Set A has none. Set B names some public figures, because the original articles do; it contains nothing about private individuals. Nothing in any test input is client data.

**What I did about it:** I kept Set B unchanged, because changing the inputs now would break the comparison between my six runs, and the names come from published reporting about public roles. For Meridian I added two rules: (1) published text only, never client documents, checked by the instruction-phrase flag and the second reviewer from my Week 9 fixes; (2) the free tiers I tested on are not used for real work. The pilot runs on ChatGPT Business, and the API only on the paid tier with a signed data-processing agreement.

### D. Pair stress-test

I did not attend the in-class session, so I had no partner to swap tables with. Instead I re-walked my own tree against the Week 9 attacks. The A4 result (a cake recipe labelled "No Major Risk") does not change the tier, but it shows that "minimal risk" under the Act does not mean low business risk.

### E. My beat system and first guess

**Beat system:** the Meridian Market Advisory design from Signal posts 8 and 9: consultants paste published text into `classify()`, the Risk Detector returns a main and secondary risk, the consultant decides, a second reviewer checks 20% plus every "No Major Risk", and everything is logged in SharePoint.
**First guess at its tier:** minimal risk, the same as the Build, because it decides nothing about people. The parts that could change that are worked out in Lab B.

---

## Lab A: GDPR overlap worksheet, AI-graded university admissions

**Scenario:** a public university uses an AI system that scores and ranks every application (grades, diploma, motivation letter) for a programme with limited places.

| | |
|---|---|
| **Personal data involved** | Name, date of birth, nationality, contact details, school grades, diploma and motivation letter. Sometimes a disability (for exam accommodations), which is special-category data (GDPR Art. 9). The system also creates new personal data: a score and a rank for each applicant. Many applicants are 17, so they are minors. |
| **Lawful basis for the training data** | The university handles applications as a **public task (GDPR Art. 6(1)(e))**. Using past applicants' files to train the model is a new purpose, so it must be checked as compatible with the original one and recorded. Consent does not work: an applicant cannot freely say no to the university they want to enter. Special-category data is kept out of training. |
| **Article 22** | **In play if the system rejects anyone on its own.** Being refused a study place has a significant effect on a person, so a decision made only by the AI is not allowed without a person's review and a right to contest. If staff just confirm the ranking without reading the files, that still counts as automated. **My design:** a staff member reviews every application below the cut-off before any rejection. |
| **The hardest data-subject right** | **The right to know the logic behind the decision.** A rejected applicant can ask why, and "you ranked 312th" is not an answer. A model that weighs grades and a motivation letter together is hard to explain for one person, and rejected applicants are the people most likely to ask. |
| **Erasure plan** | (1) Keep application files only for the admission year plus the appeal period, then delete them automatically. (2) On a valid request, delete the file, the score and all copies, and mark the person "excluded" from training. (3) Retrain the model at the next scheduled update without their data, and tell them when. (4) Train only on pseudonymised data, never on names or photos, so the model holds as little as possible about any one person. |
| **Where the AI Act and GDPR overlap** | The system is **high-risk under the AI Act (Annex III, point 3, education: admission)**. (1) **Human oversight:** the AI Act requires it for high-risk systems, and GDPR Art. 22 requires a person in the decision, so one review step covers both. (2) **Bias checks vs. data minimisation:** the AI Act wants the training data checked for bias, while GDPR says collect as little as possible, especially sensitive data. (3) **Logs vs. retention:** the AI Act requires logs of how the system was used, while GDPR limits how long personal data is kept. (4) **Telling people:** both require applicants to be told that an AI system is used and how their data is processed. |

**Link to my beat:** my own Risk Detector is not high-risk, because it judges markets, not people (Activity 3). The line it must never cross is the one this scenario sits on: the moment it scores a person, for example screening job candidates for a client (Annex III, point 4), it would have to be classified again.

---

## Lab B: Compliance runway plan, Meridian's Risk Detector

**Beat system:** the Meridian Market Advisory design from Signal posts 8 and 9. Consultants paste published text into `classify()`, the Risk Detector returns a main and secondary risk, the consultant decides, a second reviewer checks 20% plus every "No Major Risk", and every call is logged in SharePoint.

### Worksheet

| | |
|---|---|
| **Tier, decision step and Annex reference** | **Minimal risk, settled at Step 4.** Step 1: no prohibited practice (Art. 5). Step 2: no Annex III point applies; it judges markets, not people, so it is not employment (point 4), education (point 3) or creditworthiness of a person (point 5). Step 3: not a safety component of an Annex I product. Step 4: it generates text, but only for consultants who know it is AI, and nothing is published to the public. |
| **Week 9 findings that change the answer** | They do not change the **AI Act** tier, but they change the **GDPR** answer. [DL]: a consultant in a hurry can paste a client memo with names and deal terms, so in practice personal data can enter, and the SharePoint log would keep it. [SA]: when the API was down for about 13 minutes, the realistic fallback is a free chatbot on a phone, with no contract and no log. One finding could change the tier: if consultants start using the tool to judge **people** (for example a client's local partner), it must be classified again against Annex III. |
| **Obligations, with dates and sources** | See the timeline below. |
| **Honest start date** | **Now (January 2027 at the latest).** AI literacy (Art. 4) has applied since 2 February 2025, so Meridian is already late, and the GDPR checks have to be done **before** any client text goes in. Counting back 3 months for assessment from a pilot start of April 2027 also gives January 2027. |
| **Itemised compliance cost** | See "What this means for business planning". About **€3,050**. |
| **One named uncertainty** | Whether the tool stays a **market** tool. See "The uncertainty problem". |

### Why this matters

Meridian's Managing Partner will hear "minimal risk" and conclude there is nothing to do. That is wrong in two ways. One obligation, AI literacy, has applied to every company using AI since February 2025. And the risks I found in Week 9 are not AI Act risks at all. They are GDPR and confidentiality risks, which apply from the first client memo someone pastes in.

### The Timeline

| Date | What applies | Does it apply to Meridian? | Source |
|---|---|---|---|
| 25 May 2018 | GDPR | **Yes**, as soon as personal data enters (Week 9 [DL]) | GDPR (Regulation (EU) 2016/679) |
| 2 February 2025 | Prohibited practices (Art. 5) and **AI literacy (Art. 4)** | Prohibitions: none apply. **AI literacy: yes**, already in force | artificialintelligenceact.eu implementation timeline |
| 2 August 2025 | Obligations for general-purpose AI models | Not Meridian's duty: OpenAI and Google, as model providers. Meridian should keep their documentation on file | artificialintelligenceact.eu implementation timeline |
| 2 August 2026 | Most of the rest of the Act, including transparency (Art. 50) | No duty for Meridian: consultants know it is AI, and the output is not published | artificialintelligenceact.eu implementation timeline |
| 2 December 2027 | High-risk rules for Annex III systems (moved from 2 August 2026) | **Only if** the tool is ever used to judge people | Regulation (EU) 2026/1744 (Digital Omnibus on AI); European Parliament Legislative Train |

### What This Means for Business Planning

At the loaded rate of €57.75 per hour:

| Item | Calculation | Cost |
|---|---|---:|
| AI literacy session for all staff | 25 people × 1 hour × €57.75 | €1,444 |
| Written AI-use rule (published text only, no free tools for client work, outage fallback) | 8 hours × €57.75 | €462 |
| Classification record (this tier decision, kept on file and re-checked yearly) | 4 hours × €57.75 | €231 |
| GDPR check: ChatGPT Business data-processing terms, where data is stored, short DPIA screening | 8 hours × €57.75 | €462 |
| External legal review of the AI-use rule and GDPR check | 3 hours × €150 (assumed rate) | €450 |
| **Total, one-off** | | **€3,049** |

That is almost **four times the €785 pilot budget** in my revised memo. Compliance is not a footnote to the pilot; it is its biggest cost. All hours and the €150 legal rate are my assumptions.

### The Uncertainty Problem

The uncertainty is not the dates. They have already moved once (high-risk rules moved from 2 August 2026 to 2 December 2027), but for a minimal-risk tool that changes nothing. The real uncertainty is **scope creep**: whether consultants keep the tool to markets. The first time someone pastes a profile of a client's local partner and asks "is this person a risk?", the tool is judging a person, and Annex III may apply. My answer is to write the boundary into the AI-use rule and check it in the second reviewer's sample, but I cannot be sure how people will actually use it.

*Sources: artificialintelligenceact.eu implementation timeline (linked from the Week 10 page); Regulation (EU) 2026/1744 (Digital Omnibus on AI), via the European Parliament Legislative Train; EU AI Act (Regulation (EU) 2024/1689); GDPR. Read 13 December 2026.*

---

## Capstone Checkpoint 3: Evidence check

| Criterion (weight) | My citable evidence | Gap |
|---|---|---|
| Value reasoning (20%) | Revised memo (6 Dec): 92 hours freed, €5,313, cash in €0, break-even 1.4–5.1 minutes; failure rates measured on 15 real snippets (Build log, Runs 2–6) | The 11.5 minutes saved is still unmeasured |
| Modality fit (15%) | Build log: text-in, category-out tested on 15 real snippets across three models (Runs 2–6), including a local model (Run 5) | Tested in English only |
| Cost awareness (15%) | Real token counts (Runs 4 and 6); Week 8 one-pager (Month 1 / 6 / 12); Week 7 lock-in score 7/15 and exit plan; Lab B compliance cost €3,049 | Compliance cost is not yet in the memo |
| Security review (15%) | Week 9: four attacks on my Build (log, "Attack — from Week 9"), Northwind security review, Signal post 9 | Fixes for A2 and A4 not yet re-tested |
| Governance (15%) | Week 10: tier with decision steps, GDPR table, Lab B runway with dated sources | AI-use rule and the ChatGPT Business data-processing check not yet written |
| Integration fit (10%) | Signal post 8: Meridian architecture in Microsoft 365, SharePoint log, manual fallback, second reviewer | Never tested inside Microsoft 365 or on Business seats |
| Discovery strategy (10%) | Revised memo: pilot of 3 consultants, 3 months, 72-item blind second review, pass rules; Max's peer review | No conversation yet with a real consultant or managing partner |

---

*AI use: Claude was used to help draft and structure the tables and labs and to check the AI Act dates against sources. The gut calls, the choice of scenario, and the final decisions are my own.*
