---
week: 11
title: "What a factory inspection line taught me about checking job ads"
author: "Ruben Naessens"
beat: "AI in international recruitment"
skill: "Cross-domain transfer"
date: 2026-12-19
---

A factory inspector can put a questionable part aside. A recruiter can put a questionable job requirement aside too. I had assumed the difficult part was getting either person to notice a mistake. The manufacturing case made me ask a more awkward question. What happens when there is nowhere to put it?

## What a reviewer can actually stop

The [Week 11 factory](https://advanced-ai-in-business.vercel.app/resources/week-11-sector-scenarios.md) processes 12,000 parts a day across three shifts. Inspection has to finish in under 400 milliseconds per part. Sending every uncertain result to an inspector sounds sensible until the holding area fills up. The brief never says how many parts it can hold.

The technology matters here. Audi has tested AI to check spot welds at Neckarsulm. A spot weld joins metal sheets at a small point. Monitoring that process and identifying scratches from photographs are different jobs. A supplier would have to show what its cameras can actually detect across shifts. [Audi’s pilot](https://www.audi-mediacenter.com/en/press-releases/how-audi-uses-artificial-intelligence-in-production-14438/download#page=1)

At Worldwiders, the question I would take back to recruitment is where a doubtful qualification goes while someone checks it. My tool reads an advertisement and separates requirements from preferences. A vacancy can wait longer than a car part. Once a field enters an applicant tracking system, however, it can influence several decisions before anyone reads the original wording again.

That changes how I read the numbers. Across ten original vacancies and ten practitioner-selected roles, each tested twice, four of forty outputs passed the whole-record check. These were repeated observations of twenty vacancies. One misplaced item was enough to fail. The most useful finding was that nine practitioner pairs kept the same pass or fail verdict, while only two kept the same substantive content. A stable score can hide changing mistakes. [Build log](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/ruben-naessens/build/log.md) · [Paired cases](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/ruben-naessens/evidence/week-02.md)

A vendor offering faster applicant screening would still have to demonstrate vacancy extraction. I would compare it with a form that asks the hiring manager to separate requirements and preferences at intake. An agency also competes for visibility through its specialist brands. If a third-party job board copies a faulty requirement, correcting the agency database alone may leave the public version wrong.

In my planning model, 100 advertisements a month at four minutes of complete assisted work need nearly seven hours of recruiter time. At ten times that volume, they need almost 67 hours. The first-year project budget of €3,744 only pays for itself if each vacancy saves about five minutes and 21 seconds at €35 an hour. Nobody has measured that full saving yet. [Cost assumptions](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/ruben-naessens/posts/week-04.md)

## Three risks a general review could miss

**A preference becomes a gate.** In the Valencia sales vacancy the employer wants professional sales experience and would ideally like B2B experience. A hard B2B field changes who qualifies. I would require a recruiter to point to the exact sentence before approving it.

**Fluency becomes a new credential.** In the practitioner set, one repeat added a mother-tongue condition to an Icelandic fluency requirement. Someone who learned the language could meet the original wording and fail the rewritten version. A reviewer needs both versions on screen.

**A corrected rule survives elsewhere.** A client can change a requirement after an advert has been copied. I would keep the source version and an export record so the recruiter can find every affected copy. If the software begins filtering applicants, its purpose needs a fresh review under the [AI Act employment provisions](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3).

## The part I would transfer

My recruitment equivalent of a holding area is a draft that cannot be exported until a named recruiter approves it. An advert could contain instructions that try to override the extraction rules. I would test that with a deliberately misleading vacancy and check whether the tool invents requirements. The model gets no permission to update live records. Keep the original text and approved fields in portable formats so a replacement model can be judged against the same examples.

My recommendation for Worldwiders remains no-go for live deployment. I would keep the current process while testing this design. In a factory I would first ask an inspector to show me what happens to a disputed part during a busy shift. In recruitment I would follow one corrected requirement into every system that uses it.

How many minutes does Worldwiders really save once the recruiter has checked the last mandatory field and corrected every copy?

*AI disclosure — ChatGPT researched sources, checked calculations and drafted this analysis for my review. Business assumptions are illustrative.*
