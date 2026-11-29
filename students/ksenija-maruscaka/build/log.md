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
