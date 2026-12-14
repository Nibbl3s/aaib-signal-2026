# Signal 10 — Low-Risk AI Does Not Mean a Risk-Free Business

**Beat: How AI Enables the One-Person Business**

## The Regulatory Reality

For a one-person business, AI can reduce operational costs without requiring additional employees. However, even a small entrepreneur must consider European regulations before implementing AI. Being classified as low-risk does not mean that a system is automatically compliant.

## The Use Case

A real-world example is Jiffy.com, an online apparel retailer using Tidio's Lyro AI to handle customer enquiries. According to Tidio, the system achieves a 70% resolution rate without human intervention. Although this is a vendor-reported figure, it demonstrates the potential of AI customer service.

My hypothetical business, SoloShop, would implement a similar concept on a smaller scale, initially classifying customer emails and drafting responses while maintaining human oversight.

## Classification Under the EU AI Act

To determine SoloShop's regulatory classification, I applied the four-step decision tree.

**Step 1 — Prohibited practices:** The system does not manipulate customers, perform social scoring or engage in prohibited biometric practices. Its purpose is limited to customer-service assistance.

**Step 2 — Annex III:** The system does not operate in a listed high-risk area such as recruitment, education or creditworthiness assessment. It does not independently decide whether customers receive refunds or compensation.

**Step 3 — Annex I:** The AI is not a safety component of a regulated product, such as a medical device or industrial machine.

**Step 4 — Low-risk:** The system supports ordinary commercial activities and therefore falls within the low-risk category of our course framework. If SoloShop introduces direct AI-customer interaction, Article 50 transparency requirements must be considered.

Nevertheless, my Week 9 security testing demonstrated that low-risk systems can still create operational problems. Three of five completed security tests resulted in inappropriate classifications, while two additional attempts produced technical errors.

My main concern is confidently wrong outputs. Incorrect information could be communicated to customers, creating complaints, financial losses or reputational damage. I would therefore retain human approval before sending AI-generated responses.

## The GDPR Overlap

Customer emails may contain names, addresses, contact information and order details. Contractual necessity under Article 6(1)(b) could justify processing necessary to fulfil customer orders. Other processing may require a separate lawful basis.

Article 22 is unlikely to apply to the proposed architecture because the entrepreneur retains meaningful control over consequential decisions.

My biggest regulatory uncertainty is the reliability of removing personal identifiers. If the system fails to remove unnecessary information before transmitting emails to an external AI provider, customer data could be exposed.

I would test this process before deployment, verify the provider's privacy conditions and manually process emails that cannot be safely anonymised.

## Compliance Timeline and Cost

GDPR has applied since 25 May 2018, AI literacy requirements since 2 February 2025, and general AI Act transparency requirements since 2 August 2026.

The Digital Omnibus postpones relevant Annex III and Annex I high-risk requirements until December 2027 and August 2028 respectively. These deadlines do not exempt SoloShop from its existing obligations.

For a hypothetical March 2027 launch, I would begin preparations in January.

My estimated compliance budget is:

| Expense | Estimated cost |
|---|---:|
| Documentation | €150 |
| Human oversight design | €200 |
| Data audit and anonymisation | €250 |
| Legal review | €400 |
| AI literacy and training | €100 |
| **Total** | **€1,100** |

I would outsource specialist work if the opportunity cost of completing it myself exceeded the external fees.

## My Takeaway

AI allows entrepreneurs to operate with fewer resources, but it does not remove their responsibilities. Compliance should be included in the initial business budget rather than treated as an unexpected expense. For SoloShop, the objective is not maximum automation, but reliable automation that protects both the entrepreneur and the customer.

## Sources

- European Union. (2024). [Artificial Intelligence Act — Regulation (EU) 2024/1689, consolidated version](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng). Articles 4, 5, 6, 50 and 113; Annexes I and III.
- European Union. (2016). [General Data Protection Regulation — Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj). Articles 5, 6, 22 and 32.
- European Union. (2026). [Digital Omnibus on AI — Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj).
- Tidio. (n.d.). [Jiffy.com achieves a 70% resolution rate with Lyro AI](https://www.tidio.com/customers/jiffy/).

**AI-use declaration:** I used ChatGPT to structure this post, improve my English, research regulatory sources and identify a real-world business example. The risk priorities, compliance timeline, outsourcing preference and regulatory uncertainty are based on my own decisions during Week 10. The compliance budget is an AI-assisted planning estimate, not a supplier quotation.
