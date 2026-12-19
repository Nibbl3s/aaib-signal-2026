# Week 11 — Same Framework, Different Industry: What Manufacturing Taught Me About AI for Entrepreneurs

**Beat:** AI for Entrepreneurs  
**Focus:** Cross-Domain Transfer

## Introduction

Throughout this course, I have primarily evaluated AI from the perspective of a small entrepreneur. This week, I stepped outside my familiar environment and investigated AI-powered quality inspection in automotive manufacturing.

What surprised me was not how different the technology was, but how relevant the same ten evaluation skills remained. However, applying the same framework does not mean making the same recommendations.

## Applying the Ten-Skill Framework to SoloShop

SoloShop is a fictional Belgian online clothing store operated by one entrepreneur. My proposed AI system uses Google Gemini to classify customer enquiries while keeping the entrepreneur responsible for customer relationships and final decisions.

| Skill | Universal question | Application to SoloShop |
|---|---|---|
| Cost literacy | What does the AI cost? | My Week 6 API call used 205 tokens, costing approximately $0.000099. Human supervision and implementation are considerably more important expenses. |
| Capability skepticism | Can the AI reliably perform its task? | My initial classifier achieved 70% agreement across ten inputs, despite producing consistent classifications across both test runs. Consistency does not guarantee correctness. |
| Vendor claim detection | Can the vendor demonstrate its claims? | Platforms such as Tidio offer customer service automation, but their performance must be evaluated using SoloShop's own customer enquiries. |
| Value quantification | Does the investment generate measurable value? | My Week 4 calculation projected an annual net benefit of €495. However, this represents estimated capacity value rather than guaranteed financial savings. |
| Market mechanism thinking | Who controls access to customers? | My Week 5 Perplexity research demonstrated how AI recommendations influence product and software discovery. Entrepreneurs must consider AI visibility alongside traditional SEO. |
| Cost projection | What happens when the business grows? | Increasing monthly calls from 300 to 3,000 raises estimated API costs from approximately $0.03 to $0.30. However, one minute of human review per enquiry would increase supervision from five to fifty hours monthly. |
| Lock-in detection | Can the company switch providers? | Maintaining portable prompts, test datasets and independent classification rules reduces dependency on Google. Alternative models must nevertheless be tested before migration. |
| Design defence | Why is this architecture appropriate? | A supervised classifier is proportionate to a one-person business. Developing a sophisticated independent model would introduce unnecessary complexity. |
| Attack surface thinking | How could the system be manipulated? | Customer emails may contain injected instructions, while incorrect classifications or inappropriate data sharing could undermine the system. |
| Regulatory reasoning | What legal obligations apply? | SoloShop's internal classifier is provisionally non-high-risk under the EU AI Act, but GDPR obligations remain relevant when customer information is processed. |

The manufacturing exercise demonstrated a fundamentally different cost structure. The supplied scenario involved a €200,000 investment and 12,000 components inspected daily. Our preliminary business case estimated €136,000 in annual operating savings, resulting in a payback period of approximately 17.6 months.

Unlike SoloShop, manufacturing involves substantial physical infrastructure and potentially severe consequences when defective products are incorrectly approved. These financial projections are assumptions, not verified factory results.

## Three Sector-Specific Risks for Entrepreneurs

### 1. Limited management capacity

A solo entrepreneur is simultaneously responsible for marketing, finance, operations and customer relationships. Introducing AI also introduces responsibilities for monitoring, maintenance and data protection. An inexpensive system can therefore become costly through the time required to manage it.

### 2. Customer relationships and compensation

Based on my professional experience in hospitality, customer complaints often require judgement, empathy and an understanding of individual circumstances. I would therefore exclude compensation decisions and serious complaints from autonomous processing. An unnecessary escalation is less damaging than incorrectly automating a sensitive enquiry.

### 3. Seasonal demand and brand reputation

Online clothing stores may experience significant increases in enquiries during sales campaigns and holiday periods. Although API costs remain relatively low, the entrepreneur's capacity to supervise the system becomes a constraint. For a small business, losing customer trust can have disproportionate consequences.

## What Transferred and What Did Not

Three principles remained particularly relevant across both industries: calculating total costs, maintaining the ability to change providers, and identifying potential attack surfaces before deployment.

What changed was the importance of individual risks. Manufacturing prioritises defect detection, production continuity and quality standards. SoloShop prioritises customer trust, flexibility and the entrepreneur's available time.

Design defence was the most difficult skill to transfer because I lack practical manufacturing experience. Researching technologies such as Cognex's visual inspection systems helped me understand the possibilities, but it did not provide the expertise necessary to determine manufacturing quality requirements.

My main conclusion is that being able to ask the right questions does not automatically make someone an industry expert. A good advisor must recognise where their knowledge ends and where specialised expertise becomes necessary.

## The Question

Before finalising my capstone recommendation, I want to determine whether SoloShop's classifier genuinely saves entrepreneurial time after accounting for human supervision, error correction and regulatory compliance.

If the AI creates additional responsibilities instead of reducing them, is automation still the right investment?

## Sources

- [Bosch — AI image recognition in manufacturing](https://www.bosch.com/stories/ai-image-recognition-production/)
- [Cognex — In-Sight D900 Visual Inspection System](https://support.cognex.com/en/products/in-sight-d900)
- [IATF 16949 — Automotive Quality Management](https://www.iatfglobaloversight.org/iatf-169492016/about/)
- [Google — Gemini 3.1 Flash-Lite](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-lite/)
- [Tidio — Pricing and AI Customer Service](https://www.tidio.com/pricing/)
- [EU Artificial Intelligence Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng)
- [General Data Protection Regulation](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/)
- My Build test results and Week 4–11 coursework.

**AI-use declaration:** I used ChatGPT to structure and refine this post, assist with desk research and verify calculations. The analysis reflects my own decisions, reflections, professional experience and previously recorded Build experiments. Financial projections are illustrative assumptions.
