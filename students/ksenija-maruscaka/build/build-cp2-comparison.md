# Build Checkpoint 2 — measured v1 vs v2 comparison (29 November 2026)

**Build:** A prompt-based customer-review topic classifier for marketing analytics (three exact labels: `Product Quality`, `Shipping`, `Neutral/Other`).

**Bottom line:** On the **same twelve sourced review sentences**, local `llama3.2` improved from **10/12 (83.3%)** to **12/12 (100%)** reviews correct in *both* independent runs when I replaced the vague v1 instruction with a priority-based v2 prompt. This is a **+16.7 percentage-point** in-sample gain, not evidence of 100% accuracy on unseen customer reviews.

## Auditable sequence of commits

1. **Before running either version:** [test-set-v2.md](test-set-v2.md) records twelve public Amazon review source lines, expected labels and label priorities. Initial commit: [`5175a4b`](https://github.com/Nibbl3s/aaib-signal-2026/commit/5175a4b30c1a9ee1cb800e743019c6b349137aee).
2. **Measured baseline:** Local Ollama `llama3.2` on all twelve exact sentences twice, using the existing Week 2 prompt. Original [v1 CSV](build-cp2-v1-results.csv) committed as [`4c6c388`](https://github.com/Nibbl3s/aaib-signal-2026/commit/4c6c388e4470ab5b4864d5ba77ba6165d6e709c8); [failure analysis](build-cp2-v1-analysis.md) committed separately as `5bdc2f5`.
3. **Before running v2:** [prompt-v2.md](prompt-v2.md) explicitly documented the revision and the **prediction** (both R03 and R05 should be fixed; 12/12 target, at least 11/12 practical prediction). Committed as [`e884ff6`](https://github.com/Nibbl3s/aaib-signal-2026/commit/e884ff670d5b983c9839e5065e99540811564de6).
4. **Remeasurement:** Same public review revision, model, temperature and two-run criterion, using prompt v2 pinned to the prior commit. Original [v2 CSV](build-cp2-v2-results.csv) committed as [`946dd3d`](https://github.com/Nibbl3s/aaib-signal-2026/commit/946dd3d2395bc7bee6528019cd505809690dc885).

**Scope:** The timestamps are those in the raw CSVs (v1 at 2026-11-29 14:01–14:02 UTC, v2 at 14:05–14:06 UTC). This is a new post-Week-7 experiment; it does not rewrite the original Week 2 or Week 7 results.

## Observed results

| Measured outcome | v1: original prompt | v2: priority-rules prompt |
|---|---:|---:|
| Test reviews / runs per review | 12 / 2 | 12 / 2 |
| Exact-match outputs | **20/24 (83.3%)** | **24/24 (100%)** |
| Reviews correct on **both** runs | **10/12 (83.3%)** | **12/12 (100%)** |
| Wrong-category responses (F1) | **4** | **0** |
| Format/refusal/inconsistency/API failures observed | 0 | 0 |
| Recorded prompt/input tokens across 24 calls | **2,434** | **7,594** |
| Recorded output tokens across 24 calls | **72** | **70** |
| Sum of recorded call durations | **24.098 seconds** | **20.880 seconds** |

**What changed on individual cases:**

| ID | Exact review excerpt | Expected | v1 run 1 / run 2 | v2 run 1 / run 2 | Result |
|---|---|---|---|---|---|
| R03 | “The delivery was on time.” | Shipping | Neutral/Other / Neutral/Other | Shipping / Shipping | Both failures fixed |
| R05 | “The charger arrived within the promised timeframe, but it did not work.” | Product Quality | Shipping / Shipping | Product Quality / Product Quality | Both failures fixed |
| R12 | Price/value praise with an incidental free-shipping mention | Neutral/Other | Neutral/Other / Neutral/Other | Neutral/Other / Neutral/Other | Did **not** regress |

The other nine already-correct reviews also passed both v2 runs. No source inputs or expected categories were changed between tests.

**Highest-consequence failure:** v1 classified a **broken charger** as `Shipping` in both runs. A downstream reviewer could misroute a quality/returns complaint even though the output is a valid category string. v2 fixed this test by explicitly prioritizing product malfunction above delivery context. The human-review checkpoint remains necessary because a category validator cannot detect confident semantic errors.

**Prediction versus observation:** We predicted a fix for R03 and R05, while worrying that R12 might regress. Both target cases improved and R12 remained correct; on these samples, the primary hypothesis **was supported**. Because v2 was specifically designed after inspecting v1's two failures, this is **in-sample correction**. The next verification must use a separate, precommitted **holdout** set of unseen reviews, ideally including Dutch, French, German and English.

## Cost of the revision (separating measured and hypothetical)

**Actually measured locally:** Both versions ran using local `llama3.2` in Ollama, so their **external, usage-based API fee was €0**. Hardware purchase/ownership, electricity, maintenance, model-download time and staff wages were **not measured**; they are not zero in a production business case.

**Token overhead:** The revised prompt used **7,594 vs 2,434 input tokens**, **3.12×** as many (approximately **+212%**); output tokens were 70 vs 72. A more precise prompt consumes more context and could increase inference or infrastructure costs at scale.

**Illustrative commercial-token equivalent, not actual Ollama expenditure:** If those *recorded token counts* were charged at the **course-referenced Gemini 3.1 Flash-Lite Standard text prices** of **$0.25/1M input** and **$1.50/1M output**, and the illustrative Week 8 conversion **$1 = €0.92** were used:

- v1 across 24 calls: `(2,434 × $0.25 + 72 × $1.50) / 1,000,000 = $0.0007165 ≈ €0.00065918`;
- v2 across 24 calls: `(7,594 × $0.25 + 70 × $1.50) / 1,000,000 = $0.0020035 ≈ €0.00184322`;
- approximate difference: **€0.00118404 for 24 calls** under *this illustrative tariff only*.

**Important:** Those counts were measured with **Llama's tokenization**. Gemini may count tokens differently, so this is a **tariff sensitivity illustration**, not a vendor quote or valid Gemini usage forecast. The conversion rate and prices were taken from prior course planning assumptions, not a contemporaneous exchange-rate quote.

**Hypothetical human-effort scenario (not measured):** At **€30/hour**, a **10-second check for each of 12 reviews** would cost **€1.00** under either prompt. If an additional **30 seconds** were required to correct each wrong first-run label, the v1 sample's **2/12** first-run failures would add **€0.50**, whereas v2 had no corrections on these same twelve cases. Scenario totals are therefore **€1.50 for v1** versus **€1.00 for v2** on this sample *before computing or infrastructure overhead*. This **€0.50 difference is modeled**, not observed labor savings, and it cannot be extrapolated as a guaranteed production error reduction.

**Latency warning:** Recorded totals were 24.098 seconds (v1) and 20.880 seconds (v2), including different first-call warm-ups (12.536s and 8.483s respectively). This small local benchmark is not evidence that v2 is intrinsically faster.

## Decision and next steps

**Decision:** Keep the v2 prompt for the next **supervised, read-only pilot**, with exact-label validation, human approval and the manual fallback defined in my Week 8 architecture. Do **not** deploy it as autonomous customer routing.

**Next tests:** Gather a new and separate holdout of anonymized/public reviews, lock expectations before inference, test both languages and adversarial mixed-topic cases, measure review/correction time with a human, and rerun after any provider or model change.

**What I learned:** The biggest cost and quality decision was the topic priority rule, not the raw model price. A concrete fix was predicted, versioned, tested on identical inputs and observed; the price is a longer prompt and uncertainty about generalization.

**AI use:** I ran the two local models/scripts and supplied the original CSV exports. ChatGPT checked the datasets and arithmetic and drafted the interpretation; it did not generate or change the experiment outputs.
