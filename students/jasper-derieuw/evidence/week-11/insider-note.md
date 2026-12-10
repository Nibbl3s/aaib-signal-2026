---
week: 11
title: "Evidence - Talking to Someone Inside the Sector: What I Had Wrong (6 ECTS)"
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Cross-domain transfer"
date: 2026-11-16
---

# Inside the Factory: What I Had Wrong, and Which of My Assumptions Were Local

## 1. Whom I asked, and what

| | |
|---|---|
| Who | An IT professional in production at a Belgian manufacturing company (anonymised; the same person who answered my Week 9 security question) |
| When and how | Email in Dutch, sent Monday 16 November 2026; reply the same day |
| What I showed | The course's factory scenario in one sentence; my [sector lab](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-11/sector-lab.md) was committed before the reply, with my guesses about what an insider would correct |

The five questions (my translation): (1) Is a production network really air-gapped, and how does new software or an AI model reach the line? (2) What is most expensive in camera inspection: the cameras, the software, or labelling and maintenance? (3) When a camera rejects a part, is it scrapped straight away or does a person look first? (4) Do workers appear in the image, and how is that handled (privacy, collective agreement no. 68)? (5) What would I, an outsider coming from documents, get wrong?

## 2. What came back (original Dutch, my translation)

1. "Een productienetwerk is meestal strikt gescheiden, maar niet altijd volledig air gapped. Er zijn vaak gecontroleerde verbindingen naar bijvoorbeeld MES, ERP of een update server." (A production network is usually strictly separated, but not always fully air-gapped. There are often controlled connections to, for example, the MES, the ERP or an update server.) New software or a model "wordt eerst getest en daarna pas uitgerold" (is tested first and only then rolled out).
2. "Het duurste is vaak niet de camera zelf, maar het labelen van foto's, het trainen en onderhouden van het model en het opvolgen van nieuwe fouttypes." (The most expensive part is often not the camera itself, but labelling photos, training and maintaining the model, and following up new defect types.) Camera and lighting are mostly one-off costs.
3. "Een afgekeurd onderdeel gaat meestal niet meteen weg. Het komt vaak in een controlezone terecht waar een operator of quality medewerker het nakijkt." (A rejected part usually does not leave straight away. It often goes to a control zone where an operator or quality employee checks it.) Automatic rejection is mainly for clear or safety-critical defects.
4. Workers can appear in view, especially with cameras above a workstation or conveyor; this is limited by placement, masking or a narrow field of view, and "duidelijke communicatie naar de medewerkers is nodig" (clear communication to the workers is needed).
5. "AI camera inspectie [is] geen plug and play oplossing … De echte uitdaging zit in datakwaliteit, verlichting, positionering en herkalibratie." (AI camera inspection is not a plug-and-play solution … The real challenge is data quality, lighting, positioning and recalibration.) "Hertraining en opvolging [blijven] nodig" (retraining and follow-up remain necessary), and "de menselijke controle [blijft] belangrijk als vangnet" (human control remains important as a safety net).

## 3. What I had wrong, and how I got there

| What I wrote in the lab | What the insider said | How I got there |
|---|---|---|
| "No cloud API fits: the network is air-gapped" (skill 1), treated as a fact | Separated, with **controlled connections** and a **tested rollout**. The question is not "can anything get in" but "what passes the gate, and after which test" | I took the brief's word "air-gapped" as absolute. In my beat a network boundary never came up: I send data to an API under a contract, so I had no instinct for degrees of separation |
| Cost is "fixed (cameras, edge hardware, labelling)", with €200,000 spread over year 1 (skill 1) | Cameras and lighting are one-off; **labelling, retraining and following new defect types never stop** | My beat taught me that the model provider maintains the model: Anthropic retrains, I re-test a prompt. I carried "someone else maintains the model" into a sector where the factory owns the model |
| Capability limits: rare defects, bad labels, lighting changes (skill 2) | Right on data quality, but I underweighted **positioning and recalibration**: physical upkeep, not just data | My inputs are documents. A PDF does not drift out of focus or lose its lighting, so physical upkeep was not on my list |
| My value calculation used the brief's €40 scrap per false reject: break-even at **0.28%** false rejects (skill 4) | Doubtful parts go to a **control zone**; only clear or safety-critical defects are rejected automatically | I used the brief's number although my own lab had already doubted it. A false reject that costs about 30 seconds of a quality employee (est. €0.38 at €45/hr) moves the break-even from 0.28% to about **30%** (€340,000 ÷ (3.0M × €0.38), est.). The real risk is entirely on the side of misses |

**What I had right** (written down before the reply): the expensive part is labelling, not the model; doubtful parts should go to a person; workers in view would trigger privacy rules and collective agreement no. 68.

## 4. Comparative note: my beat and the factory

**The two systems.** In my beat, an Antwerp importer uses a cloud language model to read supplier invoices and propose five fields; rules route each invoice and an analyst decides every one (Weeks 8–10). In the factory, cameras on the line photograph 12,000 parts a day, a vision model on the line flags defects within 400 ms, and doubtful parts go to a control zone where a person looks (course scenario 5 and the insider's reply). Both put a machine in front of a person. Almost everything else differs, and the insider showed me which of my assumptions were about AI and which were only about my beat.

| Assumption I brought from my beat | My beat (sanctions screening at an importer) | The factory (visual inspection) | Local or universal? |
|---|---|---|---|
| The provider maintains the model; I maintain a prompt and a test set | True: a cloud model, re-tested monthly (Week 8) | False: the factory owns the model, retraining never stops | **Local** to cloud language models |
| Inputs arrive clean and stay clean | Mostly: digital invoices (scans aside) | No: lighting, position and calibration change the input | **Local** to document work |
| The unit cost is variable, per call | €0.002 per check | Near zero per part; the cost is upkeep | **Local** |
| A change must be tested before it reaches production | My rule: 0 of 10 attacks must work before any model switch (Week 9) | "Eerst getest en daarna pas uitgerold" | **Universal** |
| A person is the safety net for doubtful cases | Every invoice reaches H1 or H2 (Week 8) | Control zone; "menselijke controle … als vangnet" | **Universal** |
| Privacy rules are triggered by the data | Names of directors and owners on invoices (GDPR) | Workers in the camera image (GDPR plus collective agreement no. 68) | **Universal question, local trigger** |
| Errors are asymmetric, and the design follows the expensive one | A missed sanctions match vs a 15-minute recheck | A shipped defect vs about 30 seconds in the control zone | **Universal**, with a much steeper asymmetry in the factory |

### What turned out to be local

**Who maintains the model.** In my beat Anthropic trains and updates the model; my job is a prompt, a test set and a monthly re-test. I carried that division of labour into the factory without noticing it was an assumption. There, the factory owns the model: it labels its own photos, retrains when a new defect type appears, and follows up every change. The insider's words were "hertraining en opvolging [blijven] nodig". This is the same point I reached in my own class answers: in manufacturing the deciding question is how many different part types the line makes, because every new type means new labels and retraining.

**Whether the input stays the same.** An invoice PDF does not drift. A camera does: lighting changes, a mounting shifts, a lens gets dirty. The insider named "verlichting, positionering en herkalibratie" as the real challenge. My capability test in Week 2 asked whether the model reads the document correctly; it never asked whether the document itself might change between Monday and Friday, because in my beat it does not.

**Where the cost sits.** My cost model multiplies calls by tokens by price, and errors decide the case. In the factory a single inference costs almost nothing; cameras and lighting are paid once, and the money goes into labelling, retraining and recalibration, every year. A cloud price list, the first tool I learned in Week 1, says nothing useful there.

### What held

Four things held, and they held for the same reason: they are about people and mistakes, not about the technology. A change is tested before it reaches production, in my design (0 of 10 attacks before any model switch) and on the line ("eerst getest"). A person is the safety net for doubtful cases in both. Privacy is triggered by what the data shows: directors' names on invoices in my beat, workers in the camera image in the factory. And the design follows the expensive error: in my beat a missed sanctions match, in the factory a shipped defect.

The fourth one also corrected a number. I had used the brief's €40 of scrap per false reject, which put the break-even at 0.28% false rejects. Because doubtful parts go to a control zone, a false reject costs about 30 seconds of a quality employee (est. €0.38), and the break-even moves to about 30% (€340,000 ÷ (3.0M × €0.38), est.). The asymmetry is even steeper than I thought, and almost all of the risk is on the side of misses.

### How I got the local ones wrong

All three local assumptions have one root: my framework was built on a cloud language model reading documents. Someone else owns the model, and the input is a file that does not change. The framework's questions were general, but the answers I expected were shaped by those two facts. I also took the brief's "air-gapped" as absolute, because in my beat a network boundary never came up: I send data to an API under a contract, so I had no instinct for degrees of separation. The insider's "strikt gescheiden, maar niet altijd volledig air gapped" replaced a yes/no with a question about what passes the gate, and after which test.

### What it changed

I add one question to my framework for any new sector: **who maintains the model and its inputs, and what does that cost each year?** It also comes back to my own capstone. My beat has its own version of variety: new invoice layouts and new names on the sanctions list. My design covers the list through the bought screening service and a second screening before payment (P7), and layouts through the monthly re-test. That re-test (€2,160 a year in my governance budget, Week 8) is not optional overhead; it is my version of the factory's retraining, and "geen plug and play" applies to my design as much as to theirs.

**Limits.** This is one insider, by email, answering five questions about a course scenario rather than their own line, so it shows where my assumptions were weak, not what every factory does. The person is anonymised as promised.

---

*AI disclosure: I asked the questions and quote the reply as received, with my own translations; I used Claude to structure the comparison and check the arithmetic. The judgements on what was local and what was universal are mine; figures marked (est.) are my estimates. The comparative note was expanded on 7 December from the same reply; no new contact was made.*
