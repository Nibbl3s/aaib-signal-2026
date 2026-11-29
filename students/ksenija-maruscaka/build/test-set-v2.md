# Build Checkpoint 2 — precommitted real-review test set (v2)

**Date prepared:** 29 November 2026  
**Status:** PRE-RUN TEST SET — expected labels defined **before** running new v1/v2 tests. **No outcomes are claimed in this file.**

## Provenance and reproducibility

This set selects **12 authentic Amazon product-review sentences** from the publicly available *Sentiment Labelled Sentences* corpus (Kotzias et al., 2015), hosted by UCI Machine Learning Repository under **CC BY 4.0**. For reliable line links, use Microsoft's public GitHub copy **pinned to commit `602efb8f561998d438fed0c51f63a6ecd3077248`**: [source file](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt). Original UCI data: https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences (DOI: 10.24432/C57604).

The original corpus's binary positive/negative sentiment labels are **not** our ground truth. The expected **topic labels** in the table below were assigned independently for our customer-review classifier. Previews are short **paraphrases**, not extra invented reviews. The runner retrieves the **exact source sentences** using the pinned source file and line numbers. No names, contact details or reviewer IDs are included.

## Locked label policy (before model runs)

- **Product Quality:** Product function, durability, breakage or condition is the primary topic, regardless of positive/negative sentiment. For mixed delivery-plus-product failures, prioritise a specific product malfunction.
- **Shipping:** Delivery/non-delivery, dispatch speed, packaging or shipping charges is the primary topic, including praise for punctual delivery.
- **Neutral/Other:** Price/value, customer service, generic praise, intention to reorder, or text without a specific shipping/quality topic. Shipping mentioned in passing does not necessarily make it the primary topic.
- **Passing:** Both independent runs on the same input must exactly equal the precommitted label. Record wrong labels, non-category format, refusal, inconsistency and API/availability errors separately. Do **not** silently change expected answers after seeing model results.

## Source-anchored test cases

| ID | Source line | Expected answer (locked) | Why this label / paraphrased context | Exact original source |
|---|---:|---|---|---|
| R01 | 931 | Shipping | Non-arrival of an order; a delivery issue. | [source line 931](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L931) |
| R02 | 330 | Shipping | Customer complains about overcharging for shipment. | [source line 330](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L330) |
| R03 | 475 | Shipping | On-time delivery, a positive shipping observation. | [source line 475](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L475) |
| R04 | 826 | Shipping | Praise for a fast shipping time. | [source line 826](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L826) |
| R05 | 655 | Product Quality | Product arrived as promised, but the charger failed; quality takes priority. | [source line 655](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L655) |
| R06 | 67 | Product Quality | Product stopped working a week after activation. | [source line 67](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L67) |
| R07 | 205 | Product Quality | Battery endurance is much shorter than expected. | [source line 205](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L205) |
| R08 | 590 | Product Quality | Car charger failed and smoked within a week. | [source line 590](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L590) |
| R09 | 124 | Product Quality | Direct complaint about poor product quality. | [source line 124](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L124) |
| R10 | 96 | Neutral/Other | General intent to buy again; no specific shipping or quality concern. | [source line 96](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L96) |
| R11 | 193 | Neutral/Other | Praise for helpful telephone service, not shipment or product condition. | [source line 193](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L193) |
| R12 | 104 | Neutral/Other | Main point is good price/value; free shipping mentioned incidentally. | [source line 104](https://github.com/microsoft/ML-Server-Python-Samples/blob/602efb8f561998d438fed0c51f63a6ecd3077248/microsoftml/202/data/sentiment_analysis/amazon_cells_labelled.txt#L104) |

**Mix:** 5 Product Quality, 4 Shipping, 3 Neutral/Other. The selected review sentences come from a published corpus, **not** from a representative sample of current online shoppers; our selection intentionally probes difficult boundaries. Some classifications may be contestable, so note uncertainty rather than changing them post-hoc.

## Pre-run protocol

1. **Commit this file first.** Do not run any model on these twelve source sentences until the GitHub commit is visible.
2. Run the existing **Week 2 v1 prompt** on all 12 **exact original source sentences**, twice each, using **local Llama 3.2 in Ollama**, temperature 0. Record every raw output and failure, without editing the test set.
3. Commit v1 outputs and a short analysis as a second step. Identify the **most damaging failure**.
4. Write and separately commit a **v2 prompt and prediction of the change in results before executing v2**.
5. Run v2 on the exact same 12 sentences, twice each on the **same Llama 3.2 model**, and commit complete raw outputs, comparison and cost assumptions. Only then conclude whether v2 improved.

**Limits:** This is a new post-Week-8 study plan, not an experiment from October, and not a deployment. Older Weeks 2 and 7 results remain unchanged.

**AI use:** ChatGPT located the public source and helped create the source-anchored case table, definitions and run protocol. The precommitted expected labels are proposed human reference labels and should be checked for plausibility before execution.
