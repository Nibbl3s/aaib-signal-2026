# Week 10 — Activities 1–2: Ten scenarios, gut call vs framework, plus Scenario 11

Kirill Kyryllov · Beat: The Fake Analyst: When AI-Generated Business Reports Get It Wrong

**How this was done:** I missed the 7 December class. I wrote my gut calls on 13 December from a one-line summary of each scenario, before reading the framework and without the answer key. My reasons are translated from my own spoken notes, kept short. Then I walked each scenario through the decision tree below. I had no official answer key, so the framework column is my own application of the tree, with the article that decides it.

**Decision tree used:** Step 1 prohibited (Art. 5, and who the ban applies to) → Step 2 Annex III
(use-based high-risk) → Step 3 Annex I (product safety component) → Step 4 transparency (Art. 50)
→ otherwise minimal risk. P = prohibited, H = high-risk, L = low-risk with transparency duties,
M = minimal risk.

## Gut call against the framework

| # | Scenario | My gut call | Framework call | Steps ruled out → step that settled it | Changed? Why |
|---|---|---|---|---|---|
| 1 | AI ranks 5,000 CVs, auto-rejects the bottom 80% | **L**: "a company's own business; if there are many applications, why not" | **H** | Step 1 out: ranking is not on the Art. 5 list → **Step 2**, Annex III 4(a), recruitment. GDPR Art. 22 on top: 4,000 people rejected with no human | **Yes.** I judged whether the company may use AI, not what the decision does to the 4,000 people rejected. Recruitment is named in Annex III; the volume makes it worse, not better |
| 2 | Live facial recognition at a stadium against banned fans | **L** at first, **H** while explaining: "tracking people by their faces needs rules" | **H** if run by the club; **P** if run by police | **Step 1** depends on the actor: Art. 5(1)(h) bans real-time remote biometric identification in public spaces **for law enforcement** (narrow exceptions). A private stadium operator is not law enforcement → **Step 2**, Annex III 1(a). GDPR Art. 9: a ticket is not explicit consent | **Partly.** My second answer was right for a club, but for the wrong reason ("needs rules"). I did not ask who runs it, and that question decides between H and P |
| 3 | Webshop chatbot on returns, shipping, stock | **L**: "nothing special; a real person should take over when the bot can't help" | **L** | Steps 1–3 out → **Step 4**: it talks to people, Art. 50(1), tell users it is an AI | No. My human-handover idea is good practice, but the legal duty is only to say it is an AI |
| 4 | Bank's "social responsibility score" from social media sets the interest rate | **P**: "a bank, it matters too much" | **P** | **Step 1**: Art. 5(1)(c), social scoring with detrimental treatment in an unrelated context. It also looks like credit (Annex III 5(b)), but step 1 comes first | No, right tier, weak reason. It is banned for scoring people on unrelated behaviour, not because banks are important |
| 5 | AI scores personal statements, decides who gets a university interview | **H**, then back to **L**: "with a good prompt it can find key words; a human should check a bit at the end" | **H** | Step 1 out → **Step 2**, Annex III 3(a), access and admission to education | **Yes.** I switched twice and ended on L because "a good prompt" would make it accurate. Accuracy does not change the tier: it decides access to education, so it is high-risk however well it works |
| 6 | Spam filter moves spam to a folder | **L**: "needs a good prompt so nothing important is lost" | **M** | Steps 1–4 out: no decision about a person, no interaction, no content made for people | No |
| 7 | Cameras read employees' emotions for performance reviews | **P** at first, final **H**: "privacy, total control; but the idea is interesting" | **P** | **Step 1**: Art. 5(1)(f), emotion recognition in the workplace (only medical or safety reasons excepted) | **Yes.** My first instinct (P) was right and I talked myself out of it. Workplace emotion recognition is one of the few uses the Act bans outright |
| 8 | AI decides creditworthiness, mortgage and rate | **H**: "needs careful analysis and documents, very risky" | **H** | Step 1 out → **Step 2**, Annex III 5(b), creditworthiness of natural persons (fraud detection excepted) | No. Right tier, and "documents" is close to what the Act asks (technical documentation, logs) |
| 9 | AI translates internal HR documents, a person checks all output | **L**: "a human checks everything, so why not" | **M** (L at most) | Steps 1–3 out: it decides nothing about anyone, so not Annex III 4 even though the documents are about staff. Step 4: it generates text, but internal and human-checked, so no Art. 50 disclosure duty in practice. Leak risk is a security question (Week 9), not a risk tier | No |
| 10 | Shop cameras sort customers by ethnicity and age for ads | **P**: "customers are not asked, too intrusive" | **P** | **Step 1**: Art. 5(1)(g), biometric categorisation inferring race or ethnic origin. Age alone would not be banned; ethnicity is | No. Right tier; the precise reason is inferring ethnicity from bodies, not the lack of consent |

**Score:** 6 of 10 right on my final gut call (3, 4, 6, 8, 9, 10), 7 if I count my second answer on 2. Wrong: 1, 5, 7.

**My pattern:** all three misses are decisions about people (hiring, admission, staff). On 1 and 5 I asked "can the AI do this well?" ("with a good prompt"), which is the capability question from my beat, not the regulatory one. The tree asks what the system decides and about whom. On 7 I had the right answer and dropped it because the idea sounded useful. Lesson for my own tool: its tier also turns on whom the output is about (Annex III 4(b)), not on how accurate it is.

## Scenario 11: The Open Source Creative Suite (ArtCraft)

**1. Tier and deciding step.** Step 1: not prohibited as described. A fake endorsement deceives
viewers, but Art. 5(1)(a) needs manipulation that causes significant harm, and none of the other
bans fits. Step 2 and 3: no Annex III area, no product. **Step 4 settles it: low-risk with
transparency duties.** The video is a deepfake of a real person, so the **deployer must disclose
that it is artificially generated** (Art. 50(4)), and the providers of the generating models must
mark the output as machine-generated (Art. 50(2)). Separately, a fake celebrity endorsement is a
consumer-law and image-rights problem, not only an AI Act one.

**2. Who is who.** GPAI model providers: Google (Veo), OpenAI (Sora), Kuaishou (Kling), ByteDance
(Seedance). AI system provider: the ArtCraft developers, who build the app around those models and
make it available. Deployer: the Ghent marketing agency, which uses it in its professional work
and publishes the video.

**3. What open source and AI-written code change.** AI-written code changes nothing: the Act
regulates what the system does and who places it on the market, not how its code was written; the
provider stays responsible. Open source changes less than it seems: the open-source exclusion
(Art. 2(12)) does **not** cover systems that fall under Art. 5 or **Art. 50**, so the transparency
duty stays. ArtCraft also sells credits, so its "free" status is doubtful as soon as money flows.

**4. GDPR issues.** The uploaded photos of real people and the presenter's face and voice are
personal data. There is no lawful basis for making a fake video of the presenter: no consent, and
legitimate interest fails the balancing test when the person is shown saying something they never
said. The photos go to third-party cloud models, so each model vendor is a processor or a separate
controller, with possible transfers outside the EU (Art. 28, 44). The presenter can object and ask
for erasure (Art. 21, 17).

**5. One change that makes it prohibited.** If staff used the same tool to make **sexually
explicit images of the presenter without consent**, it would fall under the new prohibition on
non-consensual intimate imagery added by the Digital Omnibus, which applies from 2 December 2026.
