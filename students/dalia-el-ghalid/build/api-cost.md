# Measured cost per run (API call)

24 December 2026, via hoppscotch.io, model `gemini-4-hydrogen`, Thinking level low, prompt v2 with excerpt 01 (break-even). Full response: `evidence/2026-12-24-api-usage.json`.

| Tokens | Count |
|---|---|
| Input (`promptTokenCount`) | 166 |
| Output (`candidatesTokenCount`) | 160 |
| Thinking (`thoughtsTokenCount`) | 511 |
| Total | 837 |

**Price:** USD 1.50 per 1M input tokens, USD 7.50 per 1M output tokens, thinking tokens billed as output ([Google AI Studio pricing](https://aistudio.google.com/docs/pricing), checked 24 December 2026). Rate used: USD 1 = EUR 0.92.

| | Calculation | Cost |
|---|---|---|
| One slide | (166 × 1.50 + 671 × 7.50) / 1,000,000 | USD 0.0053 |
| One 30-slide deck | 30 × USD 0.0053 | USD 0.16 = **about EUR 0.15** |
| Year, 800 decks (estimate) | 800 × EUR 0.15 | **about EUR 117** |

**What this shows:** thinking tokens are 61% of all tokens and 73% of the cost of a run. The answer itself also flagged three terms again, the same F1 failure as in the rerun.

**Limits:** one run on one slide. A real deck has longer slides, so cost per deck could be higher. The free tier says data is used to improve Google's products, so a pilot with students should use the paid tier.
