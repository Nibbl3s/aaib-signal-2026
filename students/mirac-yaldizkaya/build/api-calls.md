# Week 6: measured API calls (2 December 2026)
Tool: Hoppscotch. Provider: Google AI Studio. Model: gemini-3.1-flash-lite (from own models list).
Price: $0.25 input / $1.50 output per 1M tokens (course AI Pricing Reference, snapshot 7 Sept 2026). $1 = €0.92.

## Call 1: reply drafter (Dutch customer email, "do not invent a delivery date")
Input 66 · Output 99 · Total 165 (1 Dec run: 66 / 101 / 167)
Cost: 66×0.25/1M = $0.0000165 + 99×1.50/1M = $0.0001485 = $0.000165 (output = 90%)
Notes: left placeholder "[Naam van de webshop]"; promised "I will check with the carrier" (an action the AI cannot do).

## Call 2: Build (classifier), test input #11 (FR, missing refund)
Input 218 · Output 1 · Total 219. Answer: RETURN (expected COMPLAINT -> F1, same failure as ChatGPT in Week 2 log)
Cost: 218×0.25/1M = $0.0000545 + 1×1.50/1M = $0.0000015 = $0.000056 (input = 97%)
