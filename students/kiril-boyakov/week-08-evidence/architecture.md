# Northwind Logistics — architecture and board evidence

## Use case
Start with one shared Microsoft 365 inbox for shipment status questions. Compare manual replies, a company-owned four-language template, and AI drafting from the same verified shipment facts. Routine replies are repetitive and checkable. Carrier assignment and routing change operations directly, while customs work raises the cost of mistakes.

| Layer | Decision |
|---|---|
| Data | Use the legacy TMS through a read-only SQL view with a verified customer-and-shipment match. Return state, last update and any approved ETA only. If the match fails, the ETA is absent, or the record is stale, withhold uncertain facts and route difficult cases to a dispatcher. |
| AI model | Try paid standard Gemini 3.5 Flash-Lite through an approved EU configuration. Send only status facts and language. Use the same fact schema for templates and alternative providers, then test Dutch, French, German and English separately. |
| Integration | One small EU-hosted service queries the TMS on request and sends the draft to a restricted Outlook review pane through Microsoft Graph. The service first checks the account match, then loads permitted facts. It can fall back to the template and, if the service or lookup fails, the existing manual process. |
| Interface | A dispatcher initiates the lookup and reads the source facts next to the draft. Staff confirm the recipient, facts and language before sending, and can discard any draft. Train eight pilot users for 45 minutes, including outage practice. |
| Governance | Keep a restricted EU audit log with lookup time, draft outcome, model version, staff edits and counts. Review time per correct reply, errors reaching customers, language quality and spending weekly, with limited retention and access. Verify residency, processor arrangements and the proposed low-risk drafting classification before live use. |

```mermaid
flowchart TD
  O["Interface · Outlook / Microsoft 365 (L)<br/>Dispatcher selects verified customer and shipment"]
  I["Integration · EU internal service and Graph connection (L)<br/>Match, freshness check, template and model adapter<br/>€14,000 development + €2,500 support"]
  T["Data · Legacy TMS and read-only SQL view (L)<br/>No change to live records"]
  M["AI model · Gemini 3.5 Flash-Lite, approved EU endpoint (L)<br/>€36.18 projected annual usage"]
  R["Interface · Dispatcher reviews facts, recipient and language<br/>Edits or sends · €2,000 rollout and €16,500 review/correction"]
  U["Manual fallback · Existing TMS and Outlook"]
  B["Build component · Local Llama freight-mode classifier<br/>Offline evaluation of ambiguous descriptions only"]
  G["Governance · Restricted EU log and monitoring<br/>€2,500 infrastructure + €4,000 assurance"]
  O -->|"Verified account, shipment ID and reply language"| I
  I -->|"Read-only query scoped by customer and shipment"| T
  T -->|"Status, update time and approved ETA"| I
  I -->|"Minimum verified facts and language as JSON"| M
  M -->|"Draft text and usage metadata"| I
  I -->|"Draft plus original facts · template if model fails"| R
  I -->|"Invalid, stale or unavailable lookup"| U
  O -->|"Service unavailable"| U
  I -->|"Lookup result, usage and model version"| G
  R -->|"Review outcome and edits"| G
  B -.->|"Failure examples inform reviewer checks"| G
```

(L) marks dependencies. The adapter isolates provider-specific code. Northwind owns the prompt, templates, JSON schema, regression tests and audit records. Keep SAP, Salesforce, Power BI and WhatsApp outside the pilot. Contingency is a reserve across the project. The offline Build uses existing hardware and evaluation time within development, with no production model calls or new subscription.

The Week 7 Build often got a plausible answer wrong, such as confusing several offered modes with one multimodal shipment. For this design, the classifier is isolated in offline evaluation. Public test descriptions go to local Llama; the evaluator holds the prewritten expected labels and compares them with the returned answers. The evaluator consumes the scores and reviews the raw outputs before they inform the design. Wrong labels cannot populate a customer reply. If the Build is unavailable, record the skipped test and retain the current release decision. Test files and responses stay local until reviewed for portfolio publication. Production uses authoritative TMS facts. Staff compare the draft with those facts because a fluent sentence can still imply an unsupported delivery promise.

## Board defense
1. **Copilot or Einstein.** Test existing tools first. Both must meet the same read-only TMS lookup requirement and preserve dispatcher approval. If a tool already licensed by Northwind can meet those conditions, use it.
2. **Growth.** Tripling from 100 to 300 drafts per business day raises estimated total monthly cost from €2,710 to €3,962 before the annual reserve. Model fees at that point are about €4 a month.
3. **Vendor change.** Switch immediately to the verified template. Compare a candidate replacement through the same JSON interface on the four-language test set before enabling drafts again.
4. **Languages.** Measure factual accuracy, editing time and token use separately in Dutch, French, German and English. Keep any language that fails the template benchmark on the template.
5. **Hidden risk.** A correct update can still go to the wrong person. Confirm the customer and shipment match before lookup and the recipient before sending. Escalate uncertain matches manually.

[Cost model and scale](cost-at-scale.md) · [Week 8 Build retest and prediction delta](build-checkpoint.md) · [Peer critique status](critique-status.md)
