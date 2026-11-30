# Week 8 — Architecture for Vandermeer & Partners: the claim-risk check

**Decision it serves (capstone):** should Vandermeer & Partners (composite Ghent accounting firm,
~40 consultants) require an automated claim-risk check before a partner signs off an
AI-assisted client report? This file designs what that check would look like if the pilot goes
ahead, and defends each layer with a figure I measured myself.

**Job to be done:** before sign-off, every factual claim in an AI-drafted client report gets a
label (Needs verification / Safe to trust / Insufficient context). The tool does not verify
anything; it decides **which claims a human must check first**.

## 1. The five layers

| Layer | Choice | Boundary and human checkpoint | My figure behind it |
|---|---|---|---|
| **1. Data** | The consultant pastes the claims (one sentence each) from the draft report. Client names and amounts that identify a client are replaced with placeholders before sending. Each check is logged: date, claim, label, reason, who checked it, outcome. | H1: the consultant decides what leaves the firm. No automatic upload of whole client files, no connection to the accounting package. | One claim = 284 input tokens with v1 (Week 6); the prompt, not the client data, is most of what is sent. Sending only single claims keeps the data that leaves the firm minimal. |
| **2. AI model** | `gemini-3.1-flash-lite` through the **paid** Gemini API, prompt v2 (`build/prompt-v2.md`). The model version the API reports is written into every log row. | Paid tier because the Gemini API terms allow only Paid Services for apps used by EEA clients (Week 7). Model choice is provisional until it passes the pilot gate (section 3). | Gemini 14/15 vs Llama 3.2 3B 7/15 on the same claims (Week 7): the local model is not good enough to carry a sign-off rule. |
| **3. Integration** | A small Python script (`build/run_v2.py` pattern): one API call per claim, up to 4 retries on HTTP 429/500/503, the label parsed from the "Classification:" line. Anything unparseable ("Other") is treated as **Needs verification**. | No answer, no pass: if the API is down the claim falls back to manual checking. The tool never writes into the report. | Week 6: one HTTP 503 during 30 calls; the retry worked after 30 s. A production check without retry logic would silently drop claims. |
| **4. Interface** | A shared sheet per report: claims in, label and one-sentence reason out. A partner can sign off only when every "Needs verification" and "Insufficient context" row has a reviewer's initials and an outcome (confirmed / corrected / removed). | H2: the consultant checks every flagged claim. H3: the partner checks that no flagged row is open before signing. "Safe to trust" rows are spot-checked (1 in 10). | Error cost vs token cost ≈ 3,900× (Week 6). The money is in the human step, so the interface is built around the human checkpoint, not around the model. |
| **5. Governance** | Owner: the Managing Partner. Monthly regression run of the fixed test set (`build/test-set-v2.csv`); if accuracy on real AI claims drops or a dangerous miss appears, the rule pauses and checks go manual. Every dangerous miss found in practice is added to the test set. | The rule is "the tool prioritises, a person verifies". Nobody may write "verified by AI" in a client file. | Google re-routes old model names to newer models (Week 7 lock-in, highest risk): the same name can mean a different model next month, so the test set is the only way to notice. |

## 2. Architecture sketch

```
Consultant                       Firm side                         Google (paid API, EEA terms)
----------                       ---------                         ---------------------------
AI-drafted report
   | copies claims, removes client identifiers (H1)
   v
Claim sheet  ──► script: prompt v2 + claim ──► gemini-3.1-flash-lite
   ^                 |  retry on 429/500/503        |
   |                 |  parse label, "Other" = NV   |
   |                 ◄──────── label + reason ◄─────┘
   |                 |
   |            log row (date, model version, label, reason)
   v
Consultant checks every NV / IC row (H2) ──► Partner: no open flags? (H3) ──► sign-off
                                                         |
Managing Partner: monthly regression on test set ◄───────┘ (pause rule if it fails)
```

## 3. Pilot gate (what would change my recommendation)

The check becomes **mandatory** only if, after one quarter of running it next to the normal
manual check:
- no dangerous miss (a claim that needed verification marked "Safe to trust") on real report claims;
- accuracy on real AI-generated claims stays at or above the figure measured in this week's
  Build run (see `build/log.md`, Checkpoint 2);
- review time per report, logged during the pilot, is not higher than the manual check alone.

If any of the three fails, the firm keeps the manual check and the tool stays optional.

## 4. Lock-in and exit

- **Code:** one line to change the endpoint (Week 7). **Accuracy:** does not move with it
  (14/15 → 7/15 on Llama 3.2 3B). Exit route: the test set and log are the firm's own files,
  so any replacement model can be measured on the same claims before switching.
- **Prompt and test set** live in the firm's repository, not in a vendor tool.

## 5. Evidence boundaries

- Vandermeer & Partners is a composite firm; volumes and roles are assumptions, labelled as such.
- Accuracy figures come from my own test set (15 self-written claims plus the real AI claims
  added this week), not from real client reports.
- I have no measured review times yet; the 5 minutes per claim used in the cost model is my
  Week 4 estimate, and the pilot is where it gets measured.
