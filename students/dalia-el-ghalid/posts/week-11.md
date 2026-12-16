---
week: 11
title: "A Car Factory Taught Me Where to Put the Human"
author: "Dalia El-Ghalid"
beat: "AI as a Personal Study Coach"
skill: "Cross-domain transfer"
date: 2026-12-16
---

I thought AI in companies started with ChatGPT. Then I looked at car factories. Volvo Cars already used an AI camera system in its Torslanda plant in Sweden in [February 2020](https://www.assemblymag.com/articles/96075-ai-based-vision-technology-aids-vehicle-inspection), almost three years before ChatGPT. It looks for scratches and dents as small as 0.5 mm.

## Ten skills, two worlds

I compared my study coach with our class scenario: a factory that checks 12,000 car parts a day, with less than 0.4 seconds per part.

| Skill | Car factory | My study coach | Same? |
|---|---|---|---|
| Cost literacy | Cost per part checked | Cost per slide deck | Question same, unit different |
| Capability | Looks at photos | Reads and explains text | Different |
| Vendor claims | Cognex: ["human-like"](https://www.automate.org/vision/news/cognex-introduces-world-s-first-industrial-smart-camera-powered-by-deep-learning/anc) decisions | "No hallucinations" | Same trick |
| Value | Less waste, fewer recalls | Less study time lost | Different |
| Market | Big car brands decide | Students can just open ChatGPT | Different |
| Cost at scale | New cameras for every line | More use, more tokens | Different |
| Lock-in | Cameras and machines | AI provider | Question same |
| Design | Check rejected parts afterwards | Label the answer for the student | Different |
| Attacks | Someone changes the camera settings | Hidden instructions in a PDF | Different |
| Rules | Product safety | Student data, AI label | Different |

**Three things are the same everywhere.** You need to know what one unit costs. You can't trust a vendor's best number, because real data is messy. And a human check only works if it fits the speed of the work.

## Which mistake is worse?

In the scenario, throwing away a good part costs about €40. Letting a bad part through can mean a recall of more than €100,000. So the factory would rather reject too much.

I think the same is true for students. Being too careful just gives you too much information. Teaching something wrong spreads, and it can cause problems later.

I tested this with 12 short slide texts that I wrote myself, two prompts and two runs each (48 runs):

| | Simple prompt | Strict prompt |
|---|---|---|
| Slides passed | 7 of 12 | 2 of 12 |
| Added something that is not on the slide | 5 | 0 |
| Warned too much | 0 | 10 |

If you only look at the score, the simple prompt wins. But it never told the student clearly which parts it had added. The strict prompt failed ten times, but only by being too careful. I had predicted 10 and 9, so I was wrong about both.

You can compare AI to a child. If you say "set the table", everyone does it differently, because they don't know what you expect. The fewer instructions you give, the more room there is to do things you didn't ask for.

## Three risks only my sector has

1. **A wrong answer is hard to see.** A scratch is visible. A wrong formula looks just as professional as a right one.
2. **Students can leave in one click.** If my coach only says "verify in class", they open ChatGPT, where nobody checks anything.
3. **One extra feature can change the law.** My coach explains, but it doesn't grade. If it started scoring students, it could become high-risk under the EU AI Act. The factory has a line like that too: since this year, quality control that has [nothing to do with safety](https://www.bsigroup.com/en-GB/insights-and-media/insights/blogs/high-risk-ai-clarifying-the-safety-component-test/) is not a "safety component". Checking paint is different from checking brakes.

## What I decided

In posts 8 to 10, staff checked every cheat sheet before students got it. I'm changing that. The night before an exam nobody can wait for a teacher, just like a factory line can't stop for every part.

So the label does the first check. My coach works from what the student uploads. If something extra helps, it explains it under "not from your slides", and you take that part with a grain of salt. Checking it is the student's responsibility. It's their study coach, not the teacher's, and teachers have other work to do. They only look at what students report.

To a student who trusts everything, I would ask: how do you know it's right? If the coach warns you, why do you still believe it? Some students are lazy, fair point. But I think a lack of critical thinking is the bigger problem. It's like believing everything on the internet.

## The part I'm least sure about

This only works if the label is there. In my test, the simple prompt added things without a clear warning. My new prompt should fix that, but I haven't tested it yet.

So my question is: if the coach forgets the label and a student learns something wrong, is it still the student's responsibility? I want to answer that in my capstone memo.

---

*AI use: Claude asked me questions, found and checked sources, helped score my tests and wrote a first draft from my answers. The study coach I tested runs on Gemini, and I ran the 48 tests myself. The opinions and decisions are mine, and I read the text and added my own words before publishing. Test results: `build/rerun-sheet.md`.*
