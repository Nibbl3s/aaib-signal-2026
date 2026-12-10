| **Field** | **Details** |
|---|---|
| Week | 7 |
| Title | Build, buy or connect? What my own risk detector taught me about renting AI |
| Author | Subhan Naeem |
| Beat | AI in Business Consulting |
| Skill | Lock-in detection |
| Date | 2026-12-06 |

# Build, buy or connect? What my own risk detector taught me about renting AI

Consulting firms are starting to run AI on client research, and few ask what happens when the model underneath changes. I found out on a small scale: the model my risk detector runs on has a shutdown date, and the model I own was less accurate.

## The use case

My use case is the Market-Entry Risk Detector I built for this course. A consultant pastes market research, and it labels it Political, Economic, Legal/Regulatory, Operational or No Major Risk, with a one-sentence reason. It is a first-pass sorter: the consultant still decides. I tested it on 15 real snippets from Credendo, CNN and other published sources, each run twice. On Google's Gemini 3.1 Flash-Lite it got the main risk right in 24 of 30 answers. On llama3.2, a model running on my laptop, it got 19 of 30.

## The decision

Is the classifier the firm's competitive advantage? No, the consultant's judgement is. Is it a commodity? Yes, text classification through an API is a standard service, so the framework stops at Buy. Do we need several capabilities from several vendors? No. Do we have the engineers to maintain our own model? No, and my local test showed the price of owning: 63% accuracy and 15 answers with drifting format. So I buy, and plan to keep the lock-in small with a thin wrapper: one function holding the model name and URL.

## The lock-in scorecard

I scored the stack 7 out of 15, moderate risk. Data portability is 0: prompts, tests and answers live in my own files, nothing is stored at Google. API stability is 2: Google publishes deprecations but commits to no fixed notice period, my model shuts down on 7 May 2027, and some model names are silently rerouted to newer models. Pricing control is 2: price changes need 30 days' notice, below the framework's 60-day mark, and the free tier promises nothing. Feature dependency is 2: only one function is Google-specific, but my prompt assumes a stronger model than a small local one. Migration cost is 1: about four hours of work (my estimate), plus a 17-point accuracy drop on the model I own. The highest risk is API stability, because my measured 80% belongs to one model version.

## The migration path

Leaving would cost about four hours, roughly €231 at a loaded €57.75 an hour (both estimates), plus performance. Moving to my own model would add about €64 a month in correction time at 40 analyses a month, so a price rise is not my trigger: the shutdown date is. The thin wrapper means a switch changes one function, and an OpenAI-compatible endpoint could let the same code call both Gemini and my local model. But an open standard only makes the code portable. It does not bring back the lost accuracy. Within 90 days I would re-run the 30 calls on Google's named replacement, gemini-3.5-flash-lite, compare the results, and run old and new in parallel before switching.

## The insight

Consulting sells judgement, so firms judge AI by accuracy. They rarely judge it by exit. In my Build the model was the cheapest part, about €0.0017 per run. The costly parts were review time when it was wrong and re-testing when the model changes. A consultancy that recommends AI to clients without a tested exit plan gives advice it would challenge in any client's supplier contract. Lock-in can be measured, as long as you test before you commit.

---

*AI use: I used Claude as an assistant for drafting and checking the numbers. The tests, the figures and the final decisions come from my own Build.*
