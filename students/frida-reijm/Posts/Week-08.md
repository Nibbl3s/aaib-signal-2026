# Signal Post 8 — Designing an AI Integration for LOAVIES

Adding AI to a fashion webshop is easier than integrating it responsibly. Without an architecture, companies risk disconnected tools, duplicated data and AI-generated content reaching customers before anyone checks it. The model is only one part of a business process; the data, workflow and human responsibilities matter just as much.

## The Company: LOAVIES

LOAVIES is a Dutch online fashion retailer founded in 2012 and based in Zwolle. It focuses on trend-led fashion for young, fashion-minded consumers and sells dresses, tops, jeans, trousers and jackets. Its webshop is central to product discovery and sales. For this proposal, I assume a **€40,000 first-year budget** and a **three-month implementation**. These are design assumptions, not confirmed LOAVIES figures.

The use case is a **Fashion Product Description Assistant**. It drafts webshop descriptions from approved product facts. It does not decide prices, stock, product claims or what gets published.

## The Architecture: Five Layers

**1. Data layer.** The assistant receives product name, material, colour, fit, sizes and other approved attributes from the product catalogue or product-information system. A controlled export or existing API sends only the required fields to a staging area, together with an approved brand-voice guide. Customer names, order histories and payment data are excluded. The exact catalogue platform and integration method must be confirmed during discovery; I do not assume an API exists.

**2. AI model layer.** I would connect to **Gemini 3.1 Flash-Lite** through a managed API, after confirming EU processing, contractual data controls and the deployment region. My Build measured one Gemini call at 432 input and 71 output tokens. Using the course reference prices ($0.25 per million input tokens and $1.50 per million output tokens), that call cost an estimated **$0.0002145**. The original 12-case test had 8 successful outputs and 4 unsuccessful ones (66.7% success). Prompt v2 adds rules to use supplied facts only and return `NEEDS_REVIEW` or `INSUFFICIENT_INFORMATION` when needed. It has not yet been re-tested on the same 12 cases, so I cannot claim it improved accuracy.

**3. Integration layer.** A lightweight connector reads approved catalogue fields, sends a structured request to the model and returns a draft to the product editor as a pending suggestion. A scheduled sync is sufficient for the first version; a complex custom platform is unnecessary. Product facts, prompts and output formats remain separate from the model provider. If the API fails, employees continue writing descriptions manually. Publishing never depends on AI availability.

**4. Interface layer.** The content or e-commerce team uses its existing product-editing workflow. The draft appears beside its source facts so an editor can compare them. A human must approve, edit or reject every description before publication, checking factual accuracy, fit, materials and language. A short guide and practical training sessions support adoption.

**5. Governance layer.** Each request records product ID, prompt and model versions, timestamp, output and human decision. Logs avoid personal data and follow a retention policy. Monitoring covers API spend, failures, review time, acceptance rate and unsupported claims. GDPR measures include data minimisation, access controls, a processor agreement and confirmation of EU processing. This is an internal drafting assistant, not a system deciding about people; it appears unlikely to be high-risk under the EU AI Act, but the final classification must be documented and checked.

## The Defense: Why This Design?

Why not use built-in AI in the webshop or content tools? Those options should be tested first. If they can use approved product facts, follow brand rules and provide sufficient review and logging, they may be simpler. A separate API integration is justified only if a pilot shows that built-in tools cannot meet these requirements.

The main lock-in risk is dependence on Google. Prompts, product data, output format and evaluation tests therefore remain provider-independent. My Week 7 lock-in assessment for the earlier Omoda use case scored 7/15 (moderate estimated risk) and proposed an abstraction layer. The same principle applies here. Switching providers is estimated at 40–80 engineering hours; this is a planning estimate, not a measured migration.

For scale, I use the measured 432 input and 71 output tokens, the course prices above and an illustrative $1 = €0.92 exchange rate. At 100, 1,000 and 10,000 calls per business day (22 days/month), API costs are approximately **€0.43, €4.34 and €43.41 per month**. Human review is much more expensive. Assuming two minutes per draft, three extra minutes for an unsuccessful output, a provisional 4/12 failure rate and €25/hour, monthly review and correction costs are about **€2,750, €27,500 and €275,000**. This shows that review capacity, not tokens, is the scaling bottleneck. The failure rate comes from a small test and must be validated in a pilot.

At 60 calls/day, the estimated first-year budget is **€38,203**: €12,000 integration and developer time, €1,200 infrastructure, €1,000 workflow tools, €800 training, €1,000 governance and testing, about €3 API costs, €2,400 contingency and €19,800 for review and correction. This leaves approximately €1,797 below the hypothetical €40,000 cap. All figures are estimates, not measured LOAVIES operating costs.

## The Question

I would change the design if a controlled pilot showed that built-in AI can produce equally accurate, brand-consistent descriptions with better governance and lower review effort. My biggest uncertainty is whether Prompt v2 can improve the 8/12 baseline without increasing editing time.