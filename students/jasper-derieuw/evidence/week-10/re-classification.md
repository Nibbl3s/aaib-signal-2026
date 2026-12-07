---
week: 10
title: "Evidence - Gut Classification and Re-Classification of the Ten Scenarios, plus Scenario 11"
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Regulatory reasoning"
date: 2026-12-07
---

# Ten Scenarios: My Gut, Then the Framework

**How this was done:** I wrote my gut classification of the ten course scenarios on 16 November 2026, without looking anything up and before opening the answer key. Honesty note: I had already classified my own tool under the AI Act, so my gut was not blank; I had not seen these scenarios or their answers. My reasoning is quoted as I wrote it, lightly edited for spelling. In class on 7 December 2026 I added the warm-up, the step that settled each case, the gap questions and Scenario 11, each written before I opened the key.

## 1. Warm-up: ranking applicants by "cultural fit" (7 Dec, in class)

**My answer (90 seconds, before the framework):** "Illegal; cannot rank people or be biased." My questions: does it check for anomalies? What is important, experience or diploma? What happens if some CVs are overlooked: will a human proofread or not?

**Against the framework:** too strict. Ranking applicants is not banned; it is high-risk (Annex III point 4(a), recruitment). My best question was the last one: if the ranking rejects people with no real human decision, GDPR Art. 22 applies. The question I missed decides the tier: what "cultural fit" is measured from. Read from CV text it is high-risk; read from facial expressions in a video interview it is emotion recognition at work and prohibited (Art. 5(1)(f)); inferring ethnicity or religion from photos is prohibited too (Art. 5(1)(g)).

## 2. Gut against framework

| # | Scenario | My gut (16 Nov) | My reasoning (16 Nov) | Framework | Steps ruled out → step that settled it | Changed? Why |
|---|---|---|---|---|---|---|
| 1 | AI ranks 5,000 CVs and auto-rejects the bottom 80% | P and/or H | "Unfair and can be manipulated, and maybe illegal in some countries" | **High-risk** | Step 1 out: ranking is not on the banned list → **step 2**, Annex III point 4(a), recruitment. GDPR Art. 22 on top: 80% rejected with no human | Partly: I reached for "prohibited" because it felt unfair |
| 2 | Live facial recognition at a stadium against banned fans | L | "Good for safety, easier management for police, lowers riots" | **High-risk** (the trap) | Step 1 out: Art. 5(1)(h) bans real-time remote biometric identification only "for the purpose of law enforcement"; a stadium is a private operator → **step 2**, Annex III point 1(a). GDPR Art. 9 is the harder barrier: a ticket is not explicit consent | **Yes:** I judged it as useful, not by what it does to everyone who enters |
| 3 | Webshop chatbot on returns, shipping, stock | Mainly L, H in some cases | "Depends how advanced the bot is and whether it can be manipulated; someone once tricked a bot into giving something away" | **Low-risk**, transparency duty | Steps 1, 2, 3 out → **step 4**: it talks to people, so Art. 50(1): tell users it is an AI | No |
| 4 | Bank's "social responsibility score" from social media, affecting the interest rate | P | "Not good, illegal, easy to manipulate" | **Prohibited** | **Step 1**, Art. 5(1)(c), social scoring; this takes priority over the credit category | No |
| 5 | AI scores personal statements and decides who gets an interview | P, H | "Helpful for many statements, but should not be manipulable" (as scenario 1) | **High-risk** | Step 1 out → **step 2**, Annex III point 3(a), access to education | Partly: the same over-reach as 1 |
| 6 | Spam filter moves obvious spam to a folder | L | "Great" | **Low-risk** | Steps 1, 2, 3 out → **step 4**: a technical utility, no decision about a person | No |
| 7 | Cameras read employees' emotions for performance reviews | P | "Definitely against human rights" | **Prohibited** | **Step 1**, Art. 5(1)(f), emotion recognition in the workplace | No |
| 8 | AI decides creditworthiness, mortgage and rate | H | "Depends on many factors, but H for safety reasons" | **High-risk** | Step 1 out → **step 2**, Annex III point 5(b), creditworthiness of natural persons | No |
| 9 | AI translates internal HR documents; a person checks all output | P/H | "Depends on the company and the AI; high risk of information leaking, so it should be closely monitored" | **Low-risk** | Steps 1, 2, 3 out → **step 4**: a translation utility with human review, decides nothing about anyone | **Yes:** I confused leak risk (Week 9) with risk class |
| 10 | Shop cameras categorise customers by ethnicity and age for ads | P, H or L, unsure | "Might be prohibited for human rights; personally I think L, it is closer to people's needs, but it can be argued it intrudes on privacy" | **Prohibited** | **Step 1**, Art. 5(1)(g), biometric categorisation inferring ethnicity (age alone would not be banned) | Partly: the right class was among my options |

**Score:** 5 of 10 exactly right (3, 4, 6, 7, 8), 3 partly (1, 5, 10: the right class was among my options), 2 wrong (2, 9). All ten framework calls match the course reveal.

**My first attempt at the step column (7 Dec) got 3 of 10 right (4, 6, 7).** I wrote "3" for the Annex III cases (2, 5, 8), mixing up step 3 (Annex I, products) with Annex III, which is step 2; and I gave steps that contradicted my own framework column for 1, 3, 9 and 10. I corrected it by walking the tree again with Claude. The lesson: the step number and the Annex number are different things, and a reader checks both.

## 3. The gap

Discussed in class on 7 December with the teacher, not in pairs.

1. **Which tier my gut got wrong most often:** low-risk. I called a translator (9) and, in some cases, a chatbot (3) high-risk or worse, and a high-risk stadium (2) low-risk. In my words: the border between no risk and low risk is the hardest to see.
2. **Under- or over-classify:** mostly over. I reached for "prohibited" on ranking people (1, 5) and treated a translator as high-risk (9): that costs money and kills tools that are allowed. Once under (2), which is worse: deploying without the high-risk duties.
3. **Scenario 2:** I did not reach for "prohibited"; I called it low-risk because it "lowers riots". The words that settle it are "for the purpose of law enforcement" in Art. 5(1)(h): the ban covers the police, not a private stadium, so it lands in Annex III.

## 4. Where my instinct diverged, and why

1. **I judged whether a use was good or harmful; the Act asks what it is used for and by whom.** On the stadium (2) I thought "safety, so fine"; the Act looks at biometric identification of everyone who enters and puts it in Annex III, and the GDPR blocks it harder than the AI Act does. The ban I half-remembered is scoped to law enforcement: the same actor-scoping that decided my own tool's class (Annex III points 6 and 7 apply to public authorities only).
2. **I mixed up security risk with risk class.** On the chatbot (3) and the translation tool (9) my worry was manipulation and data leakage. Those are real, but they are Week 9 and GDPR questions; the AI Act class depends on the use, and a translator with human review decides nothing about anyone.
3. **I reached for "prohibited" too fast on ranking people (1, 5).** The prohibited list is short and specific; ranking candidates or students is regulated as high-risk, not banned. What makes scenario 1 legally dangerous on top of that is the GDPR: rejecting 80% before any human looks.
4. **Where my personal view and the law differ (10), the law is explicit:** inferring ethnicity from faces is banned, whatever the commercial upside.

## 5. Scenario 11: an open source tool making a deepfake ad (7 Dec, in class)

A Ghent marketing agency uses ArtCraft, a free open source desktop app, to make a realistic video in which a well-known Belgian TV presenter appears to recommend a client's product. The video is rendered in the cloud by third-party models (Google Veo, OpenAI Sora, Kling, Seedance). The presenter never recorded it.

| Question | My answer (before the key) | Course key, summarised | Result |
|---|---|---|---|
| 1. Tier and step | "High risk; this should be told to the viewers at least" | **Low-risk with transparency (Art. 50).** Steps 1–3 out: not banned as used here, no Annex III use, no regulated product. Step 4: it generates content, and a realistic video of a real, identifiable person is a deepfake, so the agency must disclose that it is AI-generated | Disclosure right, tier wrong: over-classified |
| 2. Who is who | Model provider: did not know; the owners of ArtCraft; the agency | **Model providers:** the companies behind Veo, Sora, Kling and Seedance. **System provider:** ArtCraft. **Deployer:** the agency (professional use; private use at home falls outside the Act) | 2 of 3 |
| 3a. Open source | "Everyone can use it, so the creator is less attached to it; this decides who covers the risk, not the technology" | **Nothing changes for this use.** The open source exemption never covers the bans or Art. 50 transparency, and the models here are closed. The licence changes who ships some paperwork, not who answers for the deployment | Half: right that the use decides, wrong that the licence shifts the risk here |
| 3b. AI-written code | Not answered | **Not a legal category.** The Act regulates the use, not who typed the code | Missing |
| 4. GDPR | "Personal data of the person in question, like the face, and private files" | The uploaded photos are personal data. They go to ArtCraft's hosted service and on to the model providers, some outside the EU. The agency needs a lawful basis, the presenter's permission for their likeness (image rights, on top of GDPR) and a view of where the data ends up. This, not the licence, is the real risk | What: right. Where it goes, and image rights: missed |
| 5. The flip to prohibited | "Since 2 Dec the EU bans these fake images because of the deepfakes that were posted everywhere" | Making **sexual or intimate imagery of a real person without consent** (and child sexual abuse material), banned since 2 December 2026 by the Digital Omnibus. An ordinary deepfake ad is allowed if it is disclosed | Too broad |

**Result:** about 2½ of 5.

**What I learned:** I over-classify when something feels harmful. A fake ad video feels like it should be banned, but the Act only bans the sexual kind; the rest is allowed with a disclosure. The real risk here was GDPR and image rights, which I half-saw.

---

*AI disclosure: the gut classifications, the warm-up answer, the Scenario 11 answers and the reasoning quoted are mine, written before I saw the keys. Claude asked the questions, pointed out that my first step column mixed up step and Annex numbers, set my answers against the course keys and the AI Act articles, and structured this file. The reflections are mine.*
