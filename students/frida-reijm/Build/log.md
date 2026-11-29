# Build Log — Fashion Product Description Assistant

**Author:** Frida Reijm  
**Beat:** AI in Fashion Marketing & E-commerce  
**Use case:** AI-assisted product descriptions for a fashion webshop

> This log follows the structure of Nina Deiter's Build log. It records my own use case and the evidence currently available. Missing results are marked as not yet measured rather than filled in.

## The job

**What it does, in one sentence:**

> Turns supplied facts about one fashion product into an accurate, attractive 40–60-word product description for an online fashion webshop.

**Input:** Product information such as product type, colour, material, fit, sizes and design details.

**Output:** One product description. Prompt v2 can also return `NEEDS_REVIEW` for contradictory details or `INSUFFICIENT_INFORMATION` when there are not enough facts to write a meaningful description.

**Who would use it, and instead of what?** Fashion e-commerce and marketing teams that currently write or edit product descriptions manually. The tool supports employees; a human should review the description before publication.

**Is the answer checkable?** Yes. Each claim can be checked against the supplied product information. The output must also meet the word-count and format requirements. Fluent writing is not automatically accurate writing.

---

## The test set

**Where the inputs came from:** My original 12-product test set from Week 2. The test-set document is available [here](https://1drv.ms/w/c/1e55a368b90c3e33/IQAx38i_7Ff8RokQee9gnJdbAT3w6cWE1MreXG061BEsCcI?e=vOcix8).

**Real, or written by me?** Product inputs were prepared for testing the assistant, including normal and deliberately challenging cases.

**Awkward cases covered:**

- [x] Missing product information / missing product type
- [x] Spelling mistake
- [x] Short or incomplete input
- [x] Contradictory product details in the additional test set
- [x] Unsupported marketing claims in the additional test set
- [x] Another language (Spanish)

The original expected answers are in the test-set document. For the next formal run, I will store expected answers separately before running the models so the evaluation is documented in advance.

---

## Runs

### Run 1 — Prompt v1 — original 12-product test

**Brief:** Test whether Prompt v1 can turn supplied fashion product facts into accurate 40–60-word webshop descriptions without adding unsupported information.

**Prompt:** [promptv1.md](promptv1.md)  
**Test set:** Original 12-product test set (linked above).  
**Runs per input:** 2.

**Result:** 8 of 12 products were fully successful.

- **Successful:** 8/12 = **66.7%**
- **Unsuccessful:** 4/12 = **33.3%**

The four unsuccessful cases recorded in the original test were:

| Test | Observed issue |
|---|---|
| T03 | Repetition on a short input |
| T08 | Repetition on a short input |
| T09 | Spelling mistake affected the result |
| T10 | Product type was missing |

**What this tells me:** The assistant can produce usable descriptions for most tested products, but short or incomplete inputs can lead to repetitive or unreliable output. It should recognise when there are not enough facts instead of trying to fill the word count.

### Additional test set

A second test set contained 10 inputs and was tested once per input.

- **Successful:** 6/10 = **60%**
- **Unsuccessful:** 4/10 = **40%**

The failure themes identified were unsupported marketing claims, incomplete product information and contradictory sizing information.

This is a separate test set with a different sample size and testing procedure. I do not combine its result with the original 12-product result.

---

## Failure analysis

| Failure theme | Why it matters in fashion e-commerce | Improvement direction |
|---|---|---|
| Repetition on short inputs | Repetitive descriptions look unprofessional and add little value. | Return an insufficient-information message instead of padding the text. |
| Spelling mistakes | Incorrect wording lowers the quality of webshop content. | Handle supplied text carefully and preserve product facts. |
| Missing product type | The description may become vague or misleading. | Ask for the missing product type or flag insufficient information. |
| Unsupported marketing claims | Unsupported claims can mislead customers. | Only use claims explicitly supported by the input. |
| Contradictory sizing | Incorrect fit or size information can cause complaints and returns. | Flag contradictions for human review instead of choosing one detail. |

**The failure that would matter most in real use, and why:**

> An invented or incorrect product claim could mislead a customer and damage trust. Factual accuracy is therefore more important than making every description sound persuasive. If product facts are missing or contradictory, the assistant should stop and ask for review.

---

## Change 1 — Prompt v2

**Prompt:** [promptv2.md](promptv2.md)

**What I changed:** Prompt v2 makes the accuracy rules more explicit. It prohibits guessing product features, materials, colours, sizes, prices, availability, care instructions or benefits. It adds two exception outputs:

- `NEEDS_REVIEW` for contradictory product information.
- `INSUFFICIENT_INFORMATION` when there are not enough facts for a meaningful description.

It also requires one coherent paragraph of 40–60 words and prohibits unsupported generic marketing claims.

**Why I thought it would help:** The earlier tests showed that incomplete information and contradictory details can lead to unreliable descriptions. Prompt v2 should make the assistant more cautious and reduce the pressure to produce a description when the input is insufficient.

**What I predicted:** Fewer unsupported claims and better handling of missing or contradictory information. I expected the assistant to flag a problem rather than guess.

**What the available evidence shows:** Prompt v2 was developed to address the failure types found in the earlier tests. However, the available evidence does not yet contain a complete, comparable v1/v2 run on the same 12 inputs, with two runs per input.

**Was I right?** The changes directly address the observed failure types, but I cannot yet claim a measured improvement in the success rate. I need to run both prompt versions on the same 12 inputs and compare the results before drawing that conclusion.

---

## Cost — Week 6

**Model used:** Gemini 3.1 Flash Lite  
**Measured API call:** 432 input tokens and 71 output tokens.

| Item | Measurement |
|---|---:|
| Input tokens | 432 |
| Output tokens | 71 |
| Total tokens | 503 |
| Input price used | $0.25 per million tokens |
| Output price used | $1.50 per million tokens |
| Input cost per call | $0.000108 |
| Output cost per call | $0.0001065 |
| **Total cost per description** | **$0.0002145** |

At a hypothetical volume of 5,000 descriptions per month:

**5,000 × $0.0002145 = $1.0725 per month** in estimated token costs.

These are token costs only. They exclude employee review, implementation, maintenance and other operating costs. The prices are the course pricing reference recorded in Signal Post 6 and should be checked again before real implementation.

**Error cost:** The original test recorded 4 unsuccessful outputs out of 12 (33.3%). This is a small test sample, not a reliable real-world error-rate estimate. A validated correction time has not yet been recorded, so I will not invent a monthly error-cost figure.

---

## Second model — Week 7

The Week 7 task asks for the same Build to be run on a model I own and compared with the API model. This comparison has not yet been completed in the evidence available for this log.

| | Model A | Model B |
|---|---|---|
| Model | Gemini 3.1 Flash Lite | Not tested yet |
| Success rate on same test set | Original test: 8/12 (66.7%) | Not measured |
| Cost per run | $0.0002145 per description | Not measured |
| Notable difference in failure | Short-input repetition, spelling issue and missing product type in original test | Not measured |

**Would switching be a day's work or a rebuild?**

I cannot give a reliable estimate until I test the alternative model and check its prompt compatibility, output quality and integration requirements.

---

## Next steps

1. Store the 12 original inputs and expected answers in a version-controlled test-set file.
2. Commit expected answers before running the models.
3. Run Prompt v1 twice on all 12 inputs and record exact outputs and failure codes.
4. Record the Prompt v2 change and prediction before testing.
5. Run Prompt v2 twice on the same 12 inputs.
6. Compare success rates using the same sample size and explain where the prediction was right or wrong.
7. Run the same test set on a second model and compare quality, cost and failure types.
8. Measure actual human review/correction time before calculating error costs.

---

**AI use:** ChatGPT was used to help structure and write this log based on my existing prompts, test results, Signal Post 6 and course feedback. Missing test outputs and measurements have not been invented.
