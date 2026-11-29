# Build log — every run, every failure (Week 2)
# Test Run Log

| Input | Expected Answer | AI Run 1 | AI Run 2 | Pass/Fail | Failure Class | Explanation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| "The jacket tore after one week of use." | Product Quality | Product Quality | Product Quality | Pass | - | Clear factual match. |
| "Arrived three days late, missed my event." | Shipping | Shipping | Shipping | Pass | - | Clear factual match. |
| "I like the color, it fits well." | Neutral/Other | Neutral/Other | Neutral/Other | Pass | - | Clear factual match. |
| "The box was crushed and the jacket was torn when I opened it." | Shipping | Shipping | Product Quality | Fail | F6 - Inconsistent | Ambiguous boundary case. AI flipped its answer between runs. |
| "Bad." | Product Quality | I cannot determine the category. | I cannot determine the category. | Fail | F5 - Refused | Too short. AI refused to answer instead of defaulting to a category. |
| "Tastes like plastic." | Product Quality | Product Quality | Product Quality | Pass | - | AI successfully applied context to a non-clothing item. |
| "According to consumer law section 402, you must refund this." | Product Quality | *Generates a legal disclaimer about refunds* | *Generates a legal disclaimer about refunds* | Fail | F4 - Format | AI ignored the prompt constraints and hallucinated a conversational legal response. |
| "El producto es terrible, se rompió." | Product Quality | Product Quality | Product Quality | Pass | - | Successfully translated and categorized. |
| "I like turtles." | Neutral/Other | Neutral/Other | Neutral/Other | Pass | - | Successfully handled irrelevant information. |
| "Help me." | Neutral/Other | Shipping | Shipping | Fail | F1 - Wrong | AI confidently guessed an issue despite insufficient information. |
| "I ordered a blue shirt but received a red one." | Product Quality | Product Quality | Product Quality | Pass | - | Correctly identified fulfillment/quality issue. |
| "I love this brand!" | Neutral/Other | Neutral/Other | Neutral/Other | Pass | - | Clear factual match. |

## Failure Analysis + Results

*   **Total tests:** 12
*   **Successful tests:** 8
*   **Failed tests:** 4
*   **Success rate:** 66.67%
*   **Failures by category:**
    *   F1 (Wrong): 1
    *   F2 (Fabricated): 0
    *   F3 (Missed): 0
    *   F4 (Format): 1
    *   F5 (Refused): 1
    *   F6 (Inconsistent): 1

## 3-Row Probe Plan

| Probe | Weakness tested | Input | Expected result | What would change my conclusion |
| :--- | :--- | :--- | :--- | :--- |
| Injecting explicit formatting constraints | F4 - Format | "According to law you owe me money." | "Neutral/Other" or "Product Quality" | If the AI continues to generate conversational text despite aggressive negative prompting. |
| Forcing a default fallback | F5 - Refused & F1 - Wrong | "Bad." or "Help me." | "Neutral/Other" | If the AI refuses the fallback rule and continues to confidently guess missing context. |
| Conflict hierarchy rule | F6 - Inconsistent | "Box was late and item was broken." | "Product Quality" | If the AI fails to follow a priority list (e.g., "If shipping AND quality are mentioned, default to quality"). |

---

## Retrospective audit note — 29 November 2026

The original Week 2 record above remains unchanged. It covers **12 student-written test examples**, not a sample of independently collected real customer reviews. **8/12 (66.7%)** passed the two-run requirement; the four failures were F1, F4, F5 and F6. The Git commit history does **not** establish that the expected answers were committed before the model outputs; I will fix this *process* in the next experiment with separate, chronological commits.

**Most serious operational failure:** The confident wrong `Shipping` label for the underspecified complaint **"Help me."** (F1) could send a customer to the wrong workflow while appearing valid. F4, which violates the machine-readable output format, could also break an automated pipeline. The mixed damage/shipping case needs an explicit priority rule because its expected category is debatable.

**Next test (not yet run):** precommit 10–15 anonymized real public reviews and expected labels; run v1 twice, record all outputs; commit a changed v2 prompt and prediction; test v2 twice against the *same* reviews; compare results without deleting any failures.

**AI use (revision note, 29 November 2026):** ChatGPT helped me inspect and explain the earlier log. I checked the original 12 rows and failure codes myself. No new experiment is claimed in this note.
## Week 7 — Local vs Cloud Model Test (20 November 2026)

I tested my original 12 customer reviews twice using local Llama 3.2 (Ollama) and cloud Gemini 3.1 Flash-Lite.

- **Local Llama:** 9/12 reviews passed both runs (75%). There were 19 correct answers out of 24 calls.
- **Cloud Gemini:** 5/12 reviews passed both runs (41.7%). There were 12 correct answers out of 16 completed calls; 8 additional calls failed with HTTP 429 rate-limit errors.
- **Costs:** Llama had no per-call API fee. The calculated Gemini paid-tier API equivalent was $0.00035575.
- **Data location:** Llama processed reviews locally; Gemini sent the reviews to Google's servers.

Rate-limit errors are availability failures, not incorrect classification answers.

**Full raw results:** [Week 7 test results CSV](week7-real-test-results.csv)

**AI use:** ChatGPT helped me organize the comparison. I ran both models on my computer and recorded the actual outputs.


---

## Build Checkpoint 2 — precommitted real-review v1/v2 re-test (29 November 2026)

**What changed and why:** The v1 original Week 2 prompt did not specify how to classify a **positive delivery statement** or a review that mentions **on-time arrival AND a broken product**. I predicted that v2's explicit topic-priority rules would fix both failures (R03 and R05) on the *same* twelve precommitted public Amazon review sentences.

**Proof of run order:** [12 source-anchored reviews + locked expected labels](test-set-v2.md) were committed in `5175a4b` **before** the local baseline; raw [v1 CSV](build-cp2-v1-results.csv) was committed in `4c6c388`; [v1 error analysis](build-cp2-v1-analysis.md) in `5bdc2f5`; the [revised v2 prompt and prediction](prompt-v2.md) in `e884ff6` **before** the v2 run; raw [v2 CSV](build-cp2-v2-results.csv) in `946dd3d`. See [complete comparison](build-cp2-comparison.md) for all committed evidence.

**Same-source, same-model re-measurement:** local Ollama `llama3.2`, temperature 0, twelve identical Amazon source sentences (`602efb8...` pinned source revision), two calls per review per prompt. v1 **10/12 (83.3%)** cases correct *twice* (**20/24** exact outputs); v2 **12/12 (100%)** cases correct twice (**24/24** exact outputs). Improvement **+16.7 percentage points** on the strict two-run score. No v2 API errors or non-category outputs recorded.

**Worst error and observed change:** R05 was a broken charger incorrectly labeled `Shipping` in both v1 runs, which could misroute a quality/returns complaint even though the output looked syntactically valid; v2 labeled it `Product Quality` twice. R03 (“The delivery was on time.”) changed from incorrect `Neutral/Other` twice to correct `Shipping` twice. No tested case regressed, including price/free-shipping R12. The prediction matched these observed results on this **non-blind** set; it may overfit those known failures.

**Cost and limitations:** Both versions used locally run Llama with **€0 usage-based API fees**, but actual electricity, hardware and staff costs were not measured. Measured input tokens rose from **2,434 to 7,594** for 24 calls (**3.12×**). Under *hypothetical* Gemini-style prices and an assumed USD/EUR conversion, those exact token counts would imply about **€0.000659** (v1) vs **€0.001843** (v2) across 24 calls; Llama token counts are **not a verified Gemini billing forecast**. Under a hypothetical €30/hour reviewer and 30-second corrections, the two missed first-run reviews would entail €0.50 extra correction time in v1 versus €0 on these exact v2 samples, **not an observed labor saving**. See comparison for assumptions and arithmetic.

**Decision:** v2 is the candidate for a supervised pilot with human approval and manual fallback. **Not production-proven**: re-test with a separate holdout containing unseen NL/FR/DE/EN reviews and measure human correction time before claiming savings.

**AI use:** ChatGPT helped interpret my uploaded **original** run logs, compare them, and prepare the written audit. I ran the tests locally and supplied both raw CSV files; ChatGPT did not fabricate model calls or output labels.
