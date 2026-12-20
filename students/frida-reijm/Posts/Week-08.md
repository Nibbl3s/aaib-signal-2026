# Signal Post 8 — Designing an AI Integration for LOAVIES

Adding an AI tool to a fashion webshop is easy compared with integrating it responsibly into the way a company actually works. Without an architecture, teams can end up with disconnected tools, duplicated data, unclear ownership and AI-generated content that reaches customers before anyone checks it. The design matters because the model is only one component of a business process.

## The Company: LOAVIES

LOAVIES is a Dutch online fashion retailer founded in 2012 and based in Zwolle. It focuses on trend-led fashion for young, fashion-minded consumers and sells products such as dresses, tops, jeans, trousers and jackets. Its webshop is central to product discovery and sales, and the brand regularly introduces new collections. For this proposal, I use a hypothetical first-year AI budget of **€40,000** and a three-month implementation period. These are planning assumptions for the design, not confirmed figures from LOAVIES.

The selected use case is a **Fashion Product Description Assistant**. It creates a first draft of a webshop description from approved product facts. This is a narrow, repeatable task with a clear human owner. It does not decide prices, stock, product claims or what should be published.

## The Architecture: Five Layers

**1. Data layer.** The assistant receives structured product information from LOAVIES’ product catalogue or product-information system: product name, material, colour, fit, available sizes and other approved attributes. A controlled export or existing API sends only the fields needed for writing to a staging area. The prompt also uses an approved brand-voice guide. Customer names, order histories and payment data are excluded. The exact catalogue platform and available integration method must be confirmed during discovery; I would not assume an API exists.

**2. AI model layer.** I would connect to **Google Gemini 3.1 Flash-Lite** through a managed API, subject to confirming EU processing, contractual data controls and the correct deployment region before launch. The current Build measured a Gemini API call with 432 input tokens and 71 output tokens. Using the course pricing reference of $0.25 per million input tokens and $1.50 per million output tokens, the estimated cost was **$0.0002145 per call**. The original 12-case test achieved 8 fully successful outputs and 4 that were not fully successful (66.7% success). Prompt v2 adds stricter rules: use supplied facts only, return `NEEDS_REVIEW` for contradictions and `INSUFFICIENT_INFORMATION` when facts are missing. Prompt v2 still needs to be re-tested on the same 12 cases; I would not claim an improvement before measuring it.

**3. Integration layer.** A lightweight connector reads approved catalogue fields, sends a structured request to the model and returns the draft to the product editor as a pending suggestion. The first version uses a simple API-based workflow and scheduled catalogue sync rather than a complex custom platform. Product facts and prompts remain stored separately from the model provider. If the API fails, the editor continues using the existing manual writing process; no product publishing depends on the AI being online.

**4. Interface layer.** The content or e-commerce team works in its existing product-editing workflow. The assistant displays the generated description beside the source facts, so an editor can compare them. A human must approve, edit or reject every description before publication. A person checks translation, factual accuracy, fit and material claims. Training can be delivered through a short guide and practical sessions for the small group of editors using the tool.

**5. Governance layer.** Each request records the product ID, prompt version, model version, timestamp, output and human decision. Logs should avoid personal data and follow a defined retention period. A dashboard tracks API spend, processing failures, review time, acceptance rate and unsupported-claim rate. GDPR controls include data minimisation, access restrictions, a processor agreement and confirmation of EU data processing. This is an internal drafting assistant, not a system making decisions about people; it appears unlikely to be a high-risk use case, but the final EU AI Act classification must be documented and checked. Human approval remains mandatory.

## The Defense: Why This Design?

Why not use built-in AI in the existing webshop or content tools? Those features should be tested first. If they can use LOAVIES’ approved product facts, follow its brand rules and provide the required review and logging, they may be simpler. The proposed API integration is justified only if a pilot shows that the built-in option cannot meet those requirements or cannot be evaluated consistently.

The main lock-in risk is dependence on Google’s model and platform. Prompts, product data, output format and evaluation tests therefore remain provider-independent. The Week 7 lock-in assessment for the earlier Omoda use case scored 7/15 (moderate estimated risk) and proposed an abstraction layer; the same principle applies here. A provider switch is estimated at 40–80 engineering hours, but that is a planning estimate, not a measured migration.

For a transparent scale estimate, I use the measured 432 input and 71 output tokens per description, the course prices above and an illustrative exchange rate of $1 = €0.92. At 100, 1,000 and 10,000 calls per business day (22 days per month), monthly API costs are approximately **€0.43, €4.34 and €43.41**. The larger cost is human review: at two minutes per description and €25 per hour, review costs are **€1,833, €18,333 and €183,333 per month**. This shows that token costs are not the scaling problem; manual review capacity is. At 60 calls per day, review costs about €1,100 per month.

The first-year budget at 60 calls per day is estimated at approximately €31,603: €12,000 integration and developer time, €1,200 infrastructure, €1,000 workflow tools, €800 training, €1,000 governance and testing, about €3 API costs, €2,400 contingency (15% of setup and operating costs), and €13,200 for human review. This leaves approximately €8,396 below the hypothetical €40,000 cap. All figures are estimates to validate in a pilot, not measured LOAVIES operating costs.

## The Question

I would change the design if a controlled pilot showed that the existing content platform’s built-in AI can produce equally accurate, brand-consistent descriptions with better governance and lower total review effort. The biggest uncertainty is whether Prompt v2 can materially improve the 8/12 baseline without increasing editing time.