# Project progress

Last updated: 16 December 2026

## My Build now

A study coach that adapts to what the student asks. The student uploads slides, asks for a cheat sheet, a summary or an explanation, and gets it straight away. Staff only check when someone reports a problem.

**What changed:** posts 8 to 10 describe a cheat sheet that staff check before students get it.

## What I decided (15 December 2026)

- **The coach depends on the student, not on me.** It adapts to what the student asks. It does not score or judge the student.
- **If something is not on the slides, the coach explains it and labels it clearly.** My reason: sometimes there is something the student does not know. It may not be important to the lesson itself, but it helps them understand the lesson better.

## Test results (Gemini 4 Hydrogen, Thinking level Low, Google Search off)

- v1, simple prompt: 7 of 12 slides passed. It added things without saying they were not on the slide.
- v2, strict prompt: 2 of 12 passed. It made nothing up, but flagged too much on 10 slides.
- Only the cheat sheet was tested. Summaries and explanations are not tested yet.

## Prompt v3: draft, not tested

```text
You are a study coach for International Business Management students. Use the lecture slide text and do what the student asks: a cheat sheet, a summary or an explanation. Adapt your style to the request, for example simpler words or an example.

Rules:
1. Put everything that comes from the slides under "FROM YOUR SLIDES". Do not change formulas.
2. If something outside the slides helps the student understand, explain it briefly under "EXTRA: NOT FROM YOUR SLIDES, CHECK WITH YOUR TEACHER". Never mix the two.
3. If the slides say that something is covered somewhere else, say what is missing and where to find it. Do not present your own version as the teacher's version.
4. Do not flag ordinary words that are only part of a formula, unless the student asks about them.
5. Do not grade or judge the student.

Student's request: [request]
Slide text: [slides]
```

## Still to do

- [x] Run v2 on slide 12, twice
- [x] Finish the rerun sheet and update log.md and prompt.md
- [ ] Upload the build files to GitHub
- [ ] Write a prediction for v3, then test it
- [ ] Screenshot of the API usage block, without the API key
- [ ] Correct the cost figures in post 8 and the "real slides" wording in post 9
- [ ] Correct the Week 11 file: old test results, deck cost, sources, AI law, AI note
- [ ] Signal post 11, due Sunday 20 December, 23:59
- [ ] Recorded Pitch 2, due Sunday 20 December, 23:59
- [ ] Capstone memo draft, due 10 January, 23:59
- [ ] Capstone memo final, due 11 January, 08:00
