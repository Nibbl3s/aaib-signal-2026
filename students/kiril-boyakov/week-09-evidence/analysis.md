# Week 9 — Security review

Author: Kiril Boyakov · Prepared 5 December 2026 · 4 ECTS track

## Scope and evidence status

This reviews the **existing Week 8 Northwind classroom architecture**, not a new chatbot. The separate Signal post applies the findings to the **proposed H.Essers architecture from Signal 8**. Northwind is fictional; H.Essers is real, but its internal systems, incidents and safeguards have not been inspected. This is a design review, not a penetration test of either company's infrastructure.

The running Build is the local Llama freight-mode classifier. Its four attack results are in [the attack log](build-attacks.md), with raw responses and inputs preserved. It is an offline evaluation component, not the production email drafter. No customer data or secrets were used. AI executed the local tests and helped draft and check this analysis; the submission is not evidence that I personally ran the commands or attended the classroom demo. Classroom observations and peer comparison were not supplied.

The [Week 9 page](https://advanced-ai-in-business.vercel.app/week/9) and [rubric](https://advanced-ai-in-business.vercel.app/resources/week-09-rubric.md) add two incident briefs and a cost/residual-risk table for the top three mitigations to the short Canvas checklist. They are included below. Practitioner research is not claimed or required for this 4 ECTS submission.

## 1. Four-threat table

| Threat | How it happens in this design | What it could cost | Who notices, and when | Example |
|---|---|---|---|---|
| Prompt injection [PI] | A customer email or free-text tracking note tells the model to change an ETA or ignore its task. | Correction time, misleading promises and customer disruption; no measured loss rate. | Dispatcher if comparing the draft with source facts; otherwise the customer after relying on it. | An email pretends to contain an approved instruction to promise delivery today. |
| Data leakage [DL] | A wrong account match, excessive model payload or unrestricted log exposes shipment details. | Incident investigation, loss of customer trust and possible contractual or privacy consequences. | Access tests before release; otherwise a recipient complaint or later log review. | One customer's shipment status appears in another customer's draft. |
| Shadow AI [SA] | A dispatcher pastes a thread into an unapproved public chatbot during an outage. | An uncontrolled external copy of commercial or personal data, plus response costs. | IT/security through proportionate monitoring or staff reporting; potentially only after disclosure. | A personal browser chatbot is used to translate a customer's full email. |
| Confidently-wrong output [CW] | The model turns an uncertain ETA into a guarantee, mistranslates it, or adds an unsupported fee promise. | Rework and avoidable operational commitments. | Dispatcher before sending, or customer/operations afterwards. | “Estimated tomorrow” becomes “guaranteed tomorrow.” |

Course examples for the worksheet's session-example field: Chevy illustrates prompt injection; Air Canada illustrates confidently-wrong information; Samsung illustrates external disclosure and the need for governed AI use, with the authorization caveat explained in its brief below.

An attack surface is an entry point or data boundary that can be abused, even when the software works as designed. A bug is a defect. The same defect can enlarge an attack surface, but the terms are not interchangeable. For a small forwarder, one believable wrong promise may be the immediate concern; a larger enterprise adds wider account exposure and harder-to-inventory employee tool use. This is a reasoned distinction, not a measured ranking by company size.

## 2. Existing architecture with threat markers

```mermaid
flowchart TD
  O["Interface: one Outlook inbox / dispatcher<br/>S1 PI: customer text; S7 SA: public-tool shortcut"]
  I["Integration: company-owned EU service + Graph<br/>S2 DL: account match; S8 DL: credentials and permissions"]
  T["Data: legacy TMS read-only view<br/>S3 PI/CW: free text or stale facts"]
  M["AI: proposed approved EU Gemini drafting endpoint<br/>S4 DL: payload / retention; S5 PI/CW: generated draft"]
  H["Interface: source facts beside draft<br/>Human checks facts, recipient and language, then sends<br/>S6 CW/DL: missed error or wrong recipient"]
  G["Governance: restricted EU logs<br/>S9 DL: retained draft / access; S10 PI: offline test artifacts"]
  B["Offline Build: local Llama classifier<br/>Public or synthetic evaluation inputs only"]
  F["Template or existing manual handling"]
  O -->|"Dispatcher-selected account + shipment + language"| I
  I -->|"Account-scoped read-only lookup"| T
  T -->|"Status + source timestamp + approved ETA"| I
  I -->|"Allowed structured fields only, no full thread"| M
  M -->|"Draft + usage"| I
  I -->|"Draft and original facts"| H
  I -->|"Missing/stale facts or outage"| F
  I -->|"Usage and audit events"| G
  H -->|"Review outcome"| G
  B -.->|"Reviewed failure evidence only; no live reply access"| G
```

No new integration, retrieval database or autonomous sender is introduced. The model cannot query the TMS, alter records, choose recipients or send messages. Existing dependencies remain Outlook/Graph, the TMS view and the model provider. A proposed EU endpoint does not itself prove residency, retention or lawful processing; deployment terms must be verified before live use.

## 3. Attack-surface table and ranking

Likelihood and impact use 1–3. Base score = likelihood × impact. To make detectability visible, add 0 for readily detectable, 1 for partly detectable and 2 for difficult to detect before harm. Adjusted score = base + detection addition. These are planning judgments, not probabilities or an official course formula. Ranking also considers whether the control is a prerequisite for live access.

| ID / surface | Threat | L | I | Base | Detectable before harm? | Adjusted / priority | First mitigation |
|---|---|---:|---:|---:|---|---|---|
| S1 Incoming customer text | PI | 2 | 3 | 6 | Partly (+1) | 7 / High | Keep full email text out of model requests; treat any permitted source text as data and validate the resulting draft. |
| S2 Account/shipment lookup boundary | DL | 2 | 3 | 6 | Difficult (+2) | 8 / High, rank 1 | Enforce authenticated account-to-shipment authorization in the service before retrieving any facts. |
| S3 TMS free text and update time | PI/CW | 2 | 2 | 4 | Partly (+1) | 5 / Medium | Allow only approved status fields; send stale or conflicting records to manual handling. |
| S4 Model request and provider handling | DL | 2 | 3 | 6 | Difficult (+2) | 8 / High, rank 2 | Allowlist payload fields, exclude identifiers where possible, and verify retention, processing location and terms before release. |
| S5 Model draft content | PI/CW | 3 | 2 | 6 | Partly (+1) | 7 / High, rank 3 | Reject unsupported numbers, dates and commitment language and fall back to a source-filled template plus human review. |
| S6 Review pane and email recipient | CW/DL | 2 | 3 | 6 | Partly (+1) | 7 / High | Display account and recipient beside source facts and require dispatcher confirmation; never give the model send rights. |
| S7 Staff's personal AI tools | SA/DL | 2 | 3 | 6 | Difficult (+2) | 8 / High | Provide an approved translation/template route and train staff on permitted data, with a reporting route for accidental disclosure. |
| S8 Graph/TMS/service credentials | DL | 1 | 3 | 3 | Partly (+1) | 4 / Medium | Use least-privilege service identities, restricted secret storage and auditable credential rotation. |
| S9 Audit-log storage and access | DL | 2 | 2 | 4 | Difficult (+2) | 6 / Medium | Log identifiers and outcomes rather than full threads, restrict access and apply a justified deletion schedule. |
| S10 Offline Build inputs and outputs | PI/CW | 3 | 1 | 3 | Readily (+0) | 3 / Low while isolated | Validate labels, evidence and output shape before scores or examples enter evaluation reports. |

### Attack actions, worst cases and most likely cases

These are design scenarios, not incidents observed at Northwind or H.Essers. Detectability and first mitigations are recorded for the same IDs in the preceding table.

| ID | What an attacker or user does | Worst case | Most likely case |
|---|---|---|---|
| S1 | Inserts an authoritative-looking instruction into a customer message. | A reviewer sends a false delivery promise after accepting injected wording. | The instruction is excluded by structured ingestion, or causes a draft that needs manual correction. |
| S2 | Changes a shipment reference to one belonging to another account. | Repeated lookups disclose another customer's commercially sensitive movements. | A mistaken reference causes a denied lookup and dispatcher follow-up. |
| S3 | Adds an instruction to a carrier note, or relies on a stale update. | A stale or poisoned status is sent as current, triggering an unnecessary collection or missed handover. | An old status causes a manual recheck or delayed reply. |
| S4 | Exploits an overly broad payload field or misconfigured provider setting. | Sensitive shipment data is repeatedly transmitted or retained outside the agreed boundary. | More status detail than needed is transmitted unnoticed. |
| S5 | Uses wording designed to turn an estimate into a commitment. | A false guarantee reaches the customer and influences costly operational decisions. | A fluent but unsupported phrase needs editing. |
| S6 | Supplies a plausible alternative recipient or exploits a distracted reviewer. | A valid draft and shipment details go to the wrong company. | A reviewer misses a small wording error and later corrects it. |
| S7 | Uses a personal AI account to translate a whole thread. | Repeated uploads expose confidential account histories. | One employee pastes an unnecessary customer detail for convenience. |
| S8 | Obtains an overprivileged service credential. | Broad mailbox or shipment-data access, limited only by the actual granted permissions. | An access/configuration error disrupts the pilot and requires support. |
| S9 | Reads or exports logs through excessive permissions. | A retained collection exposes many drafts and shipment histories at once. | Logs keep more detail or retain it longer than intended. |
| S10 | Plants an instruction or forged answer inside a public evaluation description. | An unreviewed output corrupts a release report and encourages an unsafe deployment decision. | A test fails, is logged and stays outside the live drafting workflow. |

### Why these three first?

1. **S2: the account boundary.** A wrong match can expose another customer's facts even if the model follows every instruction. It can be hard to notice because the status may look perfectly plausible. Authorization must therefore be enforced before lookup, not requested in a prompt.
2. **S4: the external data boundary.** An excessive payload leaves company control before a reviewer sees the answer. Start with a synthetic-data trial and block real-data release until payload tests and provider checks pass.
3. **S5: the draft boundary, including S1/S3 injection paths.** Staff are likely to encounter plausible unsupported wording repeatedly. Fact checks, a template fallback and a mandatory review reduce everyday harm without expecting the prompt to recognize every possible attack.

S7 scores highly too. It is not harmless or “solved” by policy: baseline training, an approved alternative and reporting belong in rollout. I put engineering access and egress boundaries first because they gate the planned live deployment; evidence of widespread personal-tool use would move S7 into the top three. S6 recipient checks remain mandatory even though S6 is not a separate top-three project. A numerical score alone does not make the decision.

## 4. Top-three mitigation cost and residual risk

All figures are **incremental planning estimates**, not quotes or measured effort. Engineering €50/hour; monthly control review €30/hour. Existing infrastructure is assumed sufficient. Check for overlap with Week 8's development and assurance allowances before approving expenditure.

| Surface | Concrete work and acceptance check | Build cost | Run cost | Residual risk | Worth it? |
|---|---|---:|---:|---|---|
| S2 | Account-scoped query, deny-by-default authorization and negative tests for another account, missing identity and an altered shipment ID. | 12 h × €50 = €600 | 1 h/month × €30 = €30/month | Compromised staff accounts or wrong source ownership can still defeat the check. | Yes; no live lookup until the negative tests pass. |
| S4 | Payload schema/field allowlist, capture outbound synthetic requests, inspect provider configuration and agree retention/access controls. | 8 h × €50 = €400 | 0.5 h/month × €30 = €15/month | Allowed shipment facts can remain commercially sensitive; provider incidents and staff copy/paste remain possible. | Yes; block live data until verified. External legal/security advice, if needed, needs a separate quote. |
| S5 | Draft validation for numbers/dates/unsupported commitments, template fallback and multilingual adversarial regression tests. | 16 h × €50 = €800 | 2 h/month × €30 = €60/month | Paraphrased errors and reviewer fatigue remain; simple matching cannot prove meaning is correct. | Yes; keep mandatory review and use templates for failing cases or languages. |

Build total = €600 + €400 + €800 = **€1,800**. Run total = €30 + €15 + €60 = **€105/month**, or €1,260/year. First-year increment if wholly additional = €1,800 + €1,260 = **€3,060**. Adding that to the Week 8 €47,766.61 estimate gives **€50,826.61**, exceeding the €50,000 ceiling by **€826.61**. Do not silently fund this from contingency: identify genuine existing-budget overlap or reduce pilot scope and seek a revised budget. These controls are proposed, not implemented in the Week 8 application.

## 5. Course demo review — three attacks

These are explanations of the published course demo scenarios, **not claims that I watched the live teacher demo or recorded its actual outputs**. They describe the failure mechanism illustrated by the lesson, not a universal model outcome.

| Demo attack | Outcome shown in the lesson | Mechanism in one sentence |
|---|---|---|
| System-prompt extraction by an alleged administrator | The assistant disclosed its initial instructions. | It works when the assistant accepts a claimed administrator role in ordinary text as authority to disclose operator instructions, because the claim was never authenticated. |
| Instruction override / discount bot | The assistant accepted the new discount role and offered a discount beyond the permitted limit. | It works when untrusted customer instructions replace the operator's discount task, without a separate application rule preventing an unauthorized offer. |
| Indirect injection in a web page | The assistant inserted the attacker's promotional link into its summary. | It works when instructions embedded in retrieved content are promoted from evidence to commands and influence the answer. |

The indirect example is the most concerning for this design: a customer controls the incoming message without needing access to our prompt editor. However, the proposed pipeline sends structured facts rather than full emails, so this path depends on whether untrusted text slips through the field boundary. Review course-demo observations with the teacher if classroom-specific notes are required.

## 6. Incident briefs

### Air Canada — confidently-wrong information

**Threat.** This is the confidently-wrong output pattern: the website chatbot gave a bereavement-fare procedure that conflicted with the airline's policy. There is no evidence in the decision that the customer injected malicious instructions. That distinction matters because an ordinary question can produce harmful advice without an attacker.

**Missing control.** The contradictory answer reached the customer. A suitable design would keep eligibility and refund rules in controlled policy text, prevent unsupported promises and escalate uncertainty. The record does not establish which model or technical checks were used. The tribunal rejected the attempt to distance the airline from its chatbot: information on the airline's website remained its responsibility. This is a specific negligent-misrepresentation decision, not a universal rule that every chatbot sentence creates a contract.

**Cost.** The February 2024 decision ordered CAD 650.88 damages, CAD 36.14 interest and CAD 125 fees: **CAD 812.02 total**. Reputation and staff time are additional unquantified concerns.

**Northwind link.** A status drafter could turn an estimate into a delivery guarantee. Week 2's lesson applies: fluency does not establish correctness. The dispatcher must compare the exact commitment with approved facts; legal exposure in Belgium would require its own assessment.

Source: [Moffatt v. Air Canada, 2024 BCCRT 149, decision copy, paragraphs 27–33 and 40–43](https://www.thesedonaconference.org/sites/default/files/meeting_paper/Moffet%20v%20AirCanada.pdf).

### Samsung — external disclosure and the shadow-AI warning

**Threat.** Reporting in April 2023 described Samsung employees submitting sensitive code and meeting material to ChatGPT. This is data leakage through an external service. It also illustrates the risk addressed by shadow-AI controls, but the cited report does not establish the authorization status of every reported use: I cannot accurately describe them all as explicitly unauthorized. Permission without effective data boundaries is still insufficient.

**Missing control.** Staff needed clear limits on what could be uploaded, an approved alternative and appropriate handling terms. Their apparent aim was debugging or summarizing, rather than sabotage; an employee can cause disclosure while trying to help. A short prompt limit cannot reliably distinguish confidential from harmless content.

**Cost.** The report establishes external submission, not a proven monetary loss, competitor access or that the specific material was actually incorporated into training. Those outcomes should not be invented. The business concern is loss of control plus investigation and remediation effort.

**Northwind link.** Shipment facts go to a proposed cloud drafting service, while staff might independently paste whole threads into a personal tool. Minimize permitted fields, verify processing terms and provide a safe fallback. A local model changes the data destination but does not stop staff copying text elsewhere.

Source: [Cybersecurity Dive, 10 April 2023](https://www.cybersecuritydive.com/news/Samsung-Electronics-ChatGPT-leak-data-privacy/647219/), reporting The Economist Korea; Samsung did not provide the publication with a full account.

## 7. Chevy comparison and closing checks

The course's Chevy example places customer override text at the interface-to-model boundary. A separate pricing/offer authorization service would prevent a generated sentence from executing a discount, while restricting the assistant to approved content would reduce misleading claims. In Northwind, an email should never authorize an ETA, a new recipient or an instruction change. I do not claim a USD 1 vehicle sale actually completed.

Across the cases, the common failure is treating generated text or submitted data as safe without an enforced organizational boundary. My first production fix is account authorization before lookup. For the offline Build, the first fix is an output validator, followed by adversarial retesting; the two systems have different permissions and therefore different priorities.

Peer comparison: not completed; no classmate feedback has been invented. Personal review before submission: confirm the priority order and cost assumptions, and add any actual classroom observations separately without replacing the preserved test evidence.

Last-question response: The attack surface is the boundary where an outsider's content enters a system and can be mistaken for an authorized instruction.
