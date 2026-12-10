# Build Checkpoint 2 — freight mode classification

[Prediction recorded before rerun](build-prediction.md) · [Exact v2 prompt](build-prompt-v2.md) · [20 responses, expected answers, scores and timing](build-retest.jsonl)

The prompt revision adds specific checks for service lists, rail-only text, exact quotations and translations. It was tested with the same 10 source descriptions twice each on Llama 3.2 3B through llama.cpp on the Mac, CPU only, 4,096 context and a 256-token response cap. Only the prompt changed. As with Week 7, best-effort generation may vary between runs.

| Metric | Week 7 baseline | Week 8 revised | Change | Prediction |
|---|---:|---:|---:|---:|
| Strict passes | 2/20 (10%) | 6/20 (30%) | +20 percentage points | At least 8/20 |
| Correct labels | 8/20 (40%) | 10/20 (50%) | +10 percentage points | At least 12/20 |

The direction improved but both predictions missed. The model still treated lists as journeys and called a rail-only service multimodal. It identified both Russian ROAD labels, but the quotes failed exact matching. On IDs 02 and 03 the predicted mode differed between repetitions (F6). The revised rules were informed by these cases, so the score is an in-set result. It cannot estimate deployment accuracy.

All 20 responses were generated locally with **€0 external API fees**. Summed request time was 43.62 seconds. At an assumed 50 W average draw and €0.30/kWh the inference-only electricity estimate is 43.62/3600 × 0.05 × €0.30 = **€0.00018 for this run**, or about €0.000009 per attempt. Power was not metered. This excludes startup, hardware and operator time. No physical deployment observation is claimed.

At Week 4 the Build could produce a label with a quote on selected cloud inputs. Week 8 now has a measured local revision and clearer limits, including plausible wrong labels and inexact supporting quotes. The design keeps the classifier in offline evaluation and uses the TMS as the authority for customer replies.

| Case | Round | Result | Reason |
|---|---:|---|---|
| 01 | 1 | F1 | Missed the explicit truck service. |
| 02 | 1 | F1 | Missed the explicit ocean service. |
| 03 | 1 | F4 | AIR is correct. The quoted phrase changes the source capitalization. |
| 04 | 1 | F1, F2 | Turned separate service options into a combined shipment and invented pairings. |
| 05 | 1 | PASS | Exact source sentence explicitly combines ocean and landside. |
| 06 | 1 | PASS | Correct abstention and required evidence message. |
| 07 | 1 | F1, F2 | Treats Europe as another transport mode. |
| 08 | 1 | F4 | ROAD is correct, but the source starts with a capital letter. |
| 09 | 1 | PASS | Exact source phrase supports several transport modes, with a correct mode and reason. |
| 10 | 1 | F1, F4 | Confuses service options with one journey and corrupts the source quote. |
| 01 | 2 | F1 | Quoted the truck service but still abstained. |
| 02 | 2 | PASS | SEA with exact source evidence. |
| 03 | 2 | F1 | Missed the explicit air service. |
| 04 | 2 | F1, F2 | Still treated separate options as a combined shipment. |
| 05 | 2 | F4 | The ellipsis changes the quote and the remaining fragment omits the combined modes. |
| 06 | 2 | PASS | Correct abstention and required evidence message. |
| 07 | 2 | F1 | Calls the rail-only service multimodal. |
| 08 | 2 | F4 | Repeated the capitalization error. |
| 09 | 2 | PASS | Exact source phrase supports several transport modes, with a correct mode and reason. |
| 10 | 2 | F1, F2, F4 | Infers one journey and mixes a changed Russian quote with a translation. |

## Scoring correction — 1 December 2026

Both Test 09 responses pass. Their evidence is an exact substring meaning “using several types of transport,” which supports the expected MULTIMODAL label. The original F3 decisions were too restrictive. Strict passes are 6/20 (30%), an increase of 20 percentage points from the recorded 2/20 baseline. Correct labels remain 10/20 (50%). The prediction of 8 strict passes and 12 correct labels remains unmet. The raw responses and pre-run prediction are preserved.
