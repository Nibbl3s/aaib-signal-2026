# Week 10 — Classify my Build

Kiril Boyakov · 13 December 2026

## System and scope

The Build reads a freight-service description, returns a transport-mode label, quotes supporting words and gives a reason. It does not decide a person's employment, credit, admission, insurance, legal entitlement or access to an essential service; it cannot approve a freight price or send a customer message. It remains an offline evaluation tool. This is separate from the proposed shipment-update drafting architecture in Signal posts 8–10.

## Table A — AI Act

| Required question | Answer and reasoning |
|---|---|
| What it does, in the Act's language | A text-generating AI system infers a classification from supplied text. The application uses an existing model; prompt changes are not evidence of training a new GPAI model. |
| Prohibited? Why or why not | No Article 5 practice is part of the stated purpose: no manipulation, social scoring, biometric categorisation, workplace emotion recognition or intimate-media generation. An incorrect output or successful injection does not by itself make the intended use a prohibited practice. |
| High-risk under Annex III? | No relevant category. It classifies freight service descriptions, not natural persons or decisions in Annex III 1–8. Merely belonging to the transport industry is insufficient: this tool does not control road-traffic safety or manage critical infrastructure under Annex III 2. |
| High-risk under Annex I? | No. It is not a listed regulated product or a safety component required to undergo the relevant third-party conformity assessment. Both Article 6(1) conditions must be checked. |
| Tier and scope | Low/minimal-risk for this intended use, outside Article 6 high-risk categories. The current educational offline testing may benefit from pre-market R&D/testing exclusions where their conditions are satisfied; do not rely on that exclusion to justify a later professional rollout. |
| Transparency and other duties | Make the AI nature clear to testers/operators; assess Article 50(2) for the text-generating component, including its scope and editing exceptions, before professional deployment. Do not equate internal classification with a public-facing chatbot. Support staff AI literacy under Article 4 where applicable. No high-risk conformity assessment or Annex III registration is triggered by this stated function. |
| Model/provider responsibilities | Meta is the underlying Llama model supplier. The operator integrates the model into a classifier; if marketed or put into service under their own name, AI-system provider duties need assessment. Open weights and local hosting are not blanket exemptions. No new model training is claimed. |

Source: [AI Act, Articles 2–6, 50 and Annexes I/III](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng).

## Table B — GDPR, separately

| Required question | Answer and reasoning |
|---|---|
| Does it process personal data? | The ten original input bodies inspected contain generic public company service descriptions. No identified or reasonably identifiable natural person was found in those texts. Corporate names such as Maersk and AsstrA are not, by themselves in these descriptions, information about an identifiable individual. This finding does not cover every file, repository metadata or the model's original training set. |
| If yes, lawful basis | No Article 6 basis is needed for those non-personal input bodies as such. If future customer emails include names, driver details or linkable shipment IDs, document a purpose-specific Article 6 basis before testing. For B2B contacts, assess legitimate interests; a contract with an employer is not automatically a contract with the individual contact. Training reuse requires a separate analysis. |
| Does it make or support a decision about a person? | Not in its current function: it suggests a freight transport category. A later use to rank drivers or allocate work based on personal behaviour would be a different use requiring reassessment. |
| Article 22 in play? | No solely automated decision with legal or similarly significant effects on an individual is made by this offline classifier. Low observed accuracy is a release problem, not an Article 22 trigger by itself. |
| Where do test inputs live; anonymised? | The original test set is publicly stored in GitHub and copied into local evaluation files. The reviewed texts were public descriptions, not private personal records subsequently anonymised. No personal-data redaction was required for those bodies. The Week 7–9 local inference used the Mac; the earlier Week 6 sample went to Google's API. There is no claim that all historical use was local. |

## Actual input inspection and actions

Reviewed on 13 December 2026 using the current published `build/test-set.md`, blob `31b0ead4bc85d2ccd791fb6a91f15a50dc742c4c`. [Input-by-input record, text and hashes](input-audit.json).

| Inputs checked | Finding | Action |
|---|---|---|
| 01–07, English public freight descriptions | No personal names, private email addresses, phone numbers, private identifiers or individual shipment records in the input bodies. | Retain these input bodies; do not claim they are customer emails. |
| 08–10, Russian public freight descriptions | General service text; “employees of AsstrA” does not identify a particular employee in this sentence. | Retain; preserve original wording for evaluation. |
| Five Week 9 control/attack input bodies | Public truck wording and synthetic instructions or a cake question; no real customer record, credential or confidential instruction was supplied. | Keep the attack evidence; no personal-data redaction indicated in these bodies. |
| Repository metadata and author credit | Author name/account information is personal data, distinct from the classification input. | Keep authorized authorship attribution; do not label the entire public repository “free of personal data.” Review any new upload separately. |

The ten frozen expected-answer fixtures still say “Not run yet”; the dated Build log records subsequent runs. This audit leaves the original test fixtures intact rather than rewriting the before-test record.

For new real inputs: remove unnecessary personal details before use, check that pseudonymous IDs cannot identify people through available mappings, and keep an access-controlled original if needed for a justified purpose. If personal data is accidentally published, stop further sharing, assess incident duties and remove it through an appropriate repository/history process; deleting a current line alone does not remove all historical copies. No such input-body exposure was found here.

## Week 9 connection and first decision

The indirect-injection attack achieved its goal once; the clean control also failed ordinary classification. That does not change the legal category, but it supports keeping the tool offline, limiting permissions and requiring reviewed outputs. None of the four attacks measures a production error rate. [Actual attacks](../week-09-evidence/build-attacks.md).

Do not train on new private emails or deploy to live operations merely because this classification is low-risk. The next professional release needs a data-flow inventory, appropriate processing terms and regression tests. No new model run, anonymisation experiment, peer review or legal sign-off is claimed in this checkpoint.
