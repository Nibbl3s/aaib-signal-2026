# Week 7  Lock-in detection

**Beat:** AI in Business Consulting · **Author:** Subhan Naeem

Build evidence for Part 1 is in `Build/log.md` (Runs 4 and 5) and `Build/set-b-prompt-v1-raw-answers.md`. Signal post 7 and Recorded Pitch 1 are submitted separately.

## Part 1: My Build on a model I own

**Test:** Set B (15 real snippets), Prompt v1 unchanged, each snippet run twice (30 answers per model). Expected answers were committed before any run. A first Gemini run was discarded because my script read the source column instead of the snippet. I fixed the parser and re-ran all 30 calls.

|                                 | Model A · Cloud | Model B · Yours |
| ------------------------------- | --------------- | --------------- |
| **Model**                       | Gemini 3.1 Flash-Lite (Google, free-tier API key) | llama3.2 3B, local via Ollama |
| **Success rate, same test set** | 24 of 30 (80%), main risk correct | 19 of 30 (63%), main risk correct |
| **Cost per run**                | About $0.000122 per call (average 294.8 input and 32.4 output tokens over 30 calls), so about $0.0018 (about €0.0017) for the 15 snippets | €0 in money. The call is free, but the laptop, the electricity and my time are not, and I am now the operations team. First token after about 2.4 seconds, a full answer (R01) after about 5 seconds on my laptop |
| **How it failed differently**   | Format perfect in 30 of 30 answers, and the same category in both runs for all 15 snippets. It failed on category boundaries: in R02, R04 and R05 it chose Economic or Political where I expected Legal/Regulatory or Economic, in both runs. No invented facts counted. | Less stable. 15 answers drifted on format (for example Category and Reason on one line). It invented a detail once ("aluminium" in R09) and gave different categories between runs on R05. It read the Dutch climate law (R13) as "No Major Risk". Wrong in both runs on R04, R08, R09, R13 and R14. |
| **Where the data went**         | To Google's servers. I sent only public text. Under the Gemini API terms (effective 23 March 2026), unpaid use may be used by Google to improve its products, but in the EEA the paid-service data terms apply to unpaid quota too. Details in Part 1B. | It never left my machine. |

**Failure codes (30 answers each).** Gemini: F1 6, F2 0 (4 borderline, not counted: R05 B, R13 A and B, R14 A), F3 7, F4 0, F6 0. llama3.2: F1 11, F2 1 (plus 2 borderline), F3 8, F4 15 (minor), F6 1 snippet (R05). Per-snippet marking: `log.md`, Runs 4 and 5.

**What this shows**
1. **The headline number understates the switch.** Moving from Gemini to my local model costs 5 more wrong answers in 30 (80% to 63%) and saves almost no money, because the cloud cost is about €0.0017 per 15 snippets.
2. **The failure profile differs.** Gemini kept the format and repeated its choice, so its mistakes are in the same places each time and I know which boundary cases to double-check. llama3.2 failed in several ways (format, invention, inconsistency), so every answer needs checking. A switch that looks free on a pricing page would add review time for the consultant.
3. **Owning the weights means owning the ceiling.** The local model gives me control over the data and a price of €0, but its accuracy on my task is lower. The model I rent improves without any work from me. The model I own stays frozen at the version I downloaded, and upgrading it means re-downloading and re-testing.
4. **F3 is partly a prompt effect.** Prompt v1 asks for exactly one category, so a missed second risk is expected. That is why I made Prompt v2.
5. **The error rate depends on the model.** On the same test, ChatGPT (GPT-6 free) got 28 of 30 on the main risk. So my Week 6 error rates (measured on ChatGPT) and this Gemini rate (20.0% main wrong) are both correct for their own model.

## Part 1B: What Google actually puts in writing

Sources, all read on 3 December 2026: Gemini API deprecations page (last updated 22 October 2026), Gemini API Additional Terms (effective 23 March 2026) and the Gemini Developer API pricing page (last updated 2 June 2026), all on ai.google.dev.

| Field | Mine |
| ----- | ---- |
| **Vendor** | Google, Gemini API, model `gemini-3.1-flash-lite`, used with a free-tier key from Google AI Studio |
| **Data export: self-service, standard format?** | Not documented. The terms and the pricing page say nothing about exporting prompts or responses. I did not read Google's separate "Logs and datasets" page. In practice my data portability is high only because I kept everything myself: the prompts, test set and answers are plain .md files on GitHub. |
| **Published deprecation policy? How long?** | Yes, a public deprecations page, but with no fixed notice period. Its listed shutdown dates are the earliest possible dates, and Google says it will give "advance notice" without a number. My model, released 7 May 2026, has a listed shutdown of 7 May 2027 (12 months), with `gemini-3.5-flash-lite` as the replacement. Track record on the same page: `gemini-3.1-flash-lite-preview` was released 3 March 2026 and shut down 25 May 2026 (under 3 months), and `gemini-2.0-flash-lite` (released 25 February 2025) was shut down 1 June 2026. |
| **Price change notice period?** | 30 days after posting, for paid services, "unless otherwise specified" (new paid services take effect immediately). Continued use counts as consent. The free tier has no contractual price at all. |
| **Promotional rate? Expiry date?** | No promotional rate or expiry date found. The free tier is free with no stated end date, but it comes with limited model access, and the pricing page says rate limits are subject to change. Paid list price for my model: $0.25 input and $1.50 output per 1M tokens (same as my Week 6 numbers). |
| **Something they conspicuously do not commit to** | A fixed notice period before a model is shut down. Price changes get 30 days, model shutdowns get "advance notice" with no number. Also, for some models (for example `gemini-3.5-flash`, replaced by `gemini-3.6-flash`) the page says the endpoint is not shut down but automatically routes requests to the newer model. So the same model name can start behaving differently without me changing anything. |

**Two data findings that matter for my Build**
1. **Free tier.** The pricing page says free-tier content is used to improve Google's products and the paid tier's is not. The terms add that human reviewers may read free-tier inputs and outputs, and that I should not submit sensitive or confidential data. I sent only public snippets.
2. **EEA exception.** The terms say that in the EEA (including Belgium), the paid-services data terms apply even to unpaid quota. The pricing page does not mention this, so the two pages read differently for a user in Belgium. The same terms also say that making an application available to users in the EEA requires paid services only. That would apply if my Risk Detector became a product for consultants.

## Part 2: Scenario 2, GhentAccounting (worked)

**The firm:** a Belgian accounting firm, 24 employees, 300 SME clients, 15,000 invoices and receipts a month. Three staff extract data, categorise expenses, match invoices to purchase orders and flag anomalies by hand. Needs: OCR and classification in Dutch, French and English, Exact Online integration (it has an API), 0 engineers, €2,000 to €5,000 a month, working in 2 months.

### The five questions, in order

1. **Is this capability our competitive advantage?** No. The firm's value is advice and relationships with 300 clients. Reading an invoice is work they must do, not what clients pay them for. So I do not consider Build. Go to Q2.
2. **Is this a commoditized problem with good off-the-shelf solutions?** Yes. Invoice data extraction and expense classification in three languages is a standard product category, and the scenario's own systems (scanned invoices, Exact Online) are standard. This is the first clear yes, so the framework points to **Buy**.
3. **Do we need several AI capabilities that no single vendor provides well?** No. They need one capability (invoice processing), so Connect would be over-engineering.
4. **Will our needs change significantly in the next 12 months?** Not significantly. The task is stable: more invoices, same fields.
5. **Do we have the engineering capacity to build or maintain?** No, they have 0 engineers. Building would mean hiring before they can start, and they need this in 2 months. **Buy is the path.**

### Lock-in scorecard (Buy: a hosted invoice-processing product connected to Exact Online)

The scenario names no vendor, so these scores assume a typical product and the contract terms I would require. The evidence column says where each score would move.

| Dimension | Score (0-3) | Evidence |
| --- | :---: | --- |
| 1. Data portability | 1 | The extracted data ends up in Exact Online, which the firm already owns, so the system of record is not at the vendor. The vendor will also hold scans and extracted fields. Score is 1 if the contract guarantees self-service export in a standard format (CSV or JSON) of both; it becomes 2 if export is a paid request. Invoices are legal accounting records, so I would also check the statutory retention period and who must hold the originals. |
| 2. API stability | 1 | GhentAccounting has no engineers and writes no code against the vendor's API. The vendor maintains the Exact Online connector, so an API change is their problem first. The risk is a connector that breaks without notice, so I would ask for a published deprecation policy and a notice period in writing. |
| 3. Pricing control | 2 | A per-document or per-seat subscription can be changed by the vendor. At 15,000 documents a month, even a 30% increase matters inside a €2,000 to €5,000 budget. Falls to 1 with an annual contract and a capped increase clause. |
| 4. Feature dependency | 2 | With no custom code, vendor-specific code is not the risk. The risk is the configured rules: the expense categories and purchase-order matching logic would live in the vendor's tool, as in OmniRetail where prompts and workflows sat in the vendor's builder. I would keep a copy of these rules in a document. |
| 5. Migration cost | 1 | My estimate for leaving: about 104 hours (rebuilding and testing rules 40, retraining 24 staff at 2 hours each 48, data export and re-import 16) at €57.75 an hour (my Week 4 loaded rate) is about €6,000, plus one or two months of paying both vendors at €2,000 to €5,000 a month. Total about €8,000 to €11,000 and 1 to 2 months. The cost is in the 0 band (under €20K), but the duration puts it at 1. |
| **Total** | **7/15** | **Moderate risk (5-8): partly locked in. Fix the highest single dimension (pricing control) in the contract.** |

### Why moderate lock-in is acceptable here

GhentAccounting is structurally different from the other two scenarios:

- **Unlike FlandersBio**, the capability is not the firm's core IP. FlandersBio's genomic analysis is its competitive advantage, and its health data may not leave its infrastructure, so it must own the core. GhentAccounting would be renting something it does not need to own.
- **Unlike OmniRetail**, the lock-in is not spread across the whole business. OmniRetail ran six AI components on one vendor, with fine-tuned models, proprietary embeddings and no export, and faced about €400,000 and 6 months to leave. GhentAccounting uses one commodity function, keeps its records in Exact Online, and could leave for about €8,000 to €11,000 in 1 to 2 months (my estimate).
- **The alternative is worse.** With 0 engineers and a 2-month deadline, Build would mean hiring first, and Connect would mean maintaining an integration layer nobody can maintain. The lock-in is the price of speed, and here it is a small price.
- **The migration path is costed and the exit is realistic.** The data lives in a system the firm owns, the task is common, and I can reduce the highest score with three contract terms.

**What would make it unacceptable:** the vendor holding the only copy of the scans or extracted data in a proprietary format, a price change with no cap, or GhentAccounting adding more AI functions from the same vendor over time (that is how OmniRetail started).

### What I would put in writing before signing
1. Self-service export of all scans and extracted data in a standard format, included in the price.
2. A price cap on increases for the contract term, and at least 60 days' notice for any change.
3. A published deprecation policy for the Exact Online connector, with a notice period.
4. A test on at least 50 of the firm's own invoices in Dutch, French and English, each run twice, with expected answers written first, exactly as I tested my own Build. The vendor's claimed accuracy is not evidence.

### 90-day exit plan (if GhentAccounting had to leave its vendor)

1. **Move to:** another hosted invoice-processing product with a ready-made Exact Online connector, because invoice extraction is a commodity and several vendors offer it. During the switch, the three staff fall back to processing the most urgent invoices by hand, as they do today.
2. **The work:** about 104 hours (my estimate from the scorecard: 40 to rebuild and test rules, 48 to retrain 24 staff at 2 hours each, 16 for export and re-import), about €6,000 at €57.75 an hour, plus one to two months of paying both vendors. Total about €8,000 to €11,000. No developer-weeks, because GhentAccounting has no engineers: the new vendor does the connector work.
3. **The piece with no clean equivalent:** the configured rules (expense categories and purchase-order matching) and any corrections the old tool has learned from the firm's staff. Our answer: keep the rules in a document from day one, so they can be rebuilt rather than rediscovered.
4. **What we would lose permanently:** any correction history or tuning the vendor holds in a format it does not export, and the staff's familiarity with the old tool.
5. **The trigger:** any one of these. (a) A price increase above the contract cap, or with less than 60 days' notice. (b) The Exact Online connector breaks or is withdrawn without notice. (c) Accuracy on the firm's own invoices falls below the level agreed at signing. (d) The vendor refuses or charges for a full data export.

**First week**
- Run a full export of scans and extracted data, to prove the export works before it is needed.
- Copy all configured rules into a document the firm owns.
- List two alternative vendors with an Exact Online connector.
- Check the contract's notice period and exit terms.

**First month**
- Test the leading alternative on the same 50 of the firm's own invoices (Dutch, French and English), each run twice, with expected answers written first.
- Compare accuracy and cost per document with the current vendor.
- Plan the staff retraining.

**First quarter**
- Run both vendors in parallel on part of the invoices for two to four weeks.
- Switch, retrain the 24 staff, and stop the old contract.
- Re-score the lock-in scorecard for the new vendor.

## Part 3: My own stack — lock-in scorecard and 90-day exit plan

**Stack scored:** my Build as it runs today: Prompt v1 and the 15-snippet test set in GitHub .md files, a Python loop in Google Colab, calling Google's Gemini API (`gemini-3.1-flash-lite`, free-tier key) with plain REST requests. The local model (llama3.2 via Ollama) is the exit route.

| Dimension | Score (0-3) | Evidence |
| --- | :---: | --- |
| 1. Data portability | 0 | I hold all my data myself: prompt, test set, expected answers and raw answers are plain .md files on GitHub. I stored nothing at Google (no tuning, no files, no embeddings). Google's terms and pricing page do not describe an export of prompts or responses, which does not matter here because I never relied on one. This would be a 2 if I had tuned a model on Google's platform. |
| 2. API stability | 2 | Google publishes a deprecations page (good), but gives no fixed notice period, only "advance notice" and earliest-possible dates. My model has a listed shutdown of 7 May 2027, 12 months after its release on 7 May 2026, about 5 months from today, so migration is forced. A preview model of the same family lasted under 3 months, and some model names are rerouted to a newer model without shutting down. The docs also list a page on breaking changes to the Interactions API (May 2026), which I did not read. A compatible alternative exists (I ran the same prompt on llama3.2), but it was less accurate. |
| 3. Pricing control | 2 | Paid list price ($0.25 input, $1.50 output per 1M tokens) can change on 30 days' notice, "unless otherwise specified", under the 60 days the framework calls reasonable. On the free tier I use, Google makes no price commitment at all. Nothing in the terms I read passes price cuts on to me, and the price of the replacement model (`gemini-3.5-flash-lite`) is not on the version of the pricing page I read (last updated 2 June 2026). Exposure is tiny for this Build: about €0.0017 per 15-snippet run. |
| 4. Feature dependency | 2 | Only one function in my Colab code is Google-specific (endpoint, key header, request body, response parsing), so the code side is small. The bigger dependency is capability: Prompt v1 works well on Gemini (24/30, correct format in 30/30) but degraded on the model I own (19/30, format drift in 15 answers, one invented detail). My prompt assumes a stronger model than a small local one. No abstraction layer yet. |
| 5. Migration cost | 1 | Switching the code is a small change, and I have already done one full migration test: the same 30 calls on llama3.2. The real cost is re-evaluation and performance, not money: main risk correct drops from 24/30 (80%) to 19/30 (63%). The forced move to `gemini-3.5-flash-lite` in 2027 means re-running all 30 calls and re-marking them. |
| **Total** | **7/15** | **Moderate risk (5-8): partly locked in. Fix the highest single dimension first.** |

**The lock-in point I fear most:** Dimension 2. My measured 80% belongs to this exact model version. It is shut down in about 5 months, the replacement is untested on my test set, and Google commits to no fixed notice period. A silent change in behavior would change my error rate without any warning on a pricing page.

### What switching would cost me

**Question from class:** if this provider tripled the price tomorrow, what would switching cost me, in hours and in performance?

**Hours.** About 4 hours in total (all estimates): 1 hour to change the one Google-specific function in my Colab code, about 15 minutes to run the 30 calls (my local-model run took 10 to 15 minutes), about 1.5 hours to mark the 30 answers against my expected answers, and about 1 hour to update the Build log and files. At the loaded €57.75 per hour from my Week 4 consultant cost assumption, that is about €231.

**Performance.** This is where the real cost sits. Moving to the model I own drops the main risk correct from 24 of 30 (80%) to 19 of 30 (63%). In error terms, main category wrong goes from 20.0% to 36.7% (11 of 30). At my pilot volume of 40 analyses a month and €9.625 per correction (10 minutes at €57.75 per hour), that is 8.0 errors (€77.00 a month) against 14.67 errors (€141.17 a month): about **€64 more per month** in correction time.

**Money saved.** A tripled price would raise my API cost from about €0.005 to about €0.014 per month at 40 analyses. Switching to save that money would cost me about €64 a month in extra corrections. So a price rise is not my real trigger. The shutdown date and silent behaviour changes are.

### If we had to leave this vendor in 90 days

1. **Move to:** `gemini-3.5-flash-lite` first, because Google names it as the replacement for my model and I would keep almost the same code. The model I own (llama3.2 3B, kept warm) is my second route, because it costs €0 per call and keeps data on my machine. I would pick between them with the numbers from re-running the 30 calls, not by guessing.
2. **The work:** about 4 hours, roughly €231 at loaded rates (estimate above), plus review time if the new model's failure profile is worse.
3. **The piece with no clean equivalent:** Gemini's accuracy on my test set. The only model I own scored 63% against 80%, and I have not yet tested a larger open-weights model or the paid price of `gemini-3.5-flash-lite`. My answer for now: keep a human check on every answer (as in my Week 4 memo), and re-measure before switching.
4. **What I would lose permanently:** nothing stored at Google, because I kept my prompts, test set and answers in GitHub. I would lose the measured 80%, which belongs to this exact model version, and the free quality improvements Google makes without my work.
5. **The trigger:** any one of these. (a) Google announces a shutdown earlier than 7 May 2027, or reroutes the model name so behaviour changes. (b) A price change notice that raises my cost above what one corrected error costs me (€9.625 a month already dwarfs my API bill, so this is unlikely). (c) I need to send non-public data, which would require the paid tier or the model I own.

### Plan

**First week**
- Put the Google call in one function (`classify`) with the model name and URL as settings at the top. This is my own thin abstraction layer.
- Save everything in GitHub: Prompt v1, the 15 snippets, expected answers, the 30 Gemini answers and the 30 llama answers. (Done: `set-b-prompt-v1-raw-answers.md`.)
- Keep llama3.2 installed and run one snippet each month so the second model stays warm.
- Write down the baseline: Gemini 24/30 and llama3.2 19/30 on the main risk.

**First month**
- Re-run the 30 calls on `gemini-3.5-flash-lite` with Prompt v1 unchanged and mark them with the same F-codes. Compare with 24/30 and with the error cost per month.
- Look up the paid price of `gemini-3.5-flash-lite` and record the date.
- Set a monthly reminder to check Google's release notes and deprecations page for new announcements.
- Check whether Google's OpenAI-compatible endpoint (listed in its docs, which I have not read) would let the same code talk to both Gemini and Ollama, so a switch means changing one URL.

**First quarter (by early March 2027, two months before the earliest shutdown on 7 May 2027)**
- Decide on the replacement by comparing main correct, F-codes and error cost per month for `gemini-3.5-flash-lite` and the model I own.
- Run the old and new model in parallel for two weeks before switching.
- Re-score the lock-in scorecard after the switch.
- If any real client data is ever involved, move to the paid tier or to the model I own before sending anything.

---

**AI use:** I used Claude as a helper. It wrote the Python code in Google Colab that sent my test snippets to Gemini for Run 4, used my F-codes to mark the Gemini answers, calculated the rates and token averages, and helped draft Part 1 from my results. I defined the F-codes, wrote the expected answers before any run, ran the tests and chose the F3 rule. All the decisions and judgements in this document are my own.

