---
week: 8
title: "How I Would Integrate AI into Drewes Freight Forwarding"
author: "Janis Krainis"
beat: "AI and Communication Automation in European Freight Forwarding"
skill: "Design defense"
date: 2026-11-29
---

# How I Would Integrate AI into Drewes Freight Forwarding

### The problem

In freight forwarding, adding AI to a business does not automatically make it more efficient. If the integration is poorly designed, employees might spend more time correcting AI mistakes than doing the work themselves.

This week, I wanted to design a system around the AI tool I have been developing throughout this course.

### The company

I chose Drewes Logistics, an international freight-forwarding company headquartered in Bremen with offices in several countries, including Belgium. The company provides ocean freight, air freight and project logistics services. In February 2025, the group reported around 80 employees across its logistics and shipping divisions.

For my proposed integration, I assume a budget of €50,000 and an implementation period of three months. I would start with one operational team rather than introducing AI across the entire company. The budget, email volumes and software choices are my planning assumptions, not confirmed internal information from Drewes.

### My architecture

I divided my integration into five layers.

**Data layer:** I would use incoming customer emails containing shipment requests. Only information relevant to the shipment would be sent to the AI. Unnecessary personal information and confidential commercial details would be removed.

**AI model layer:** I would use Gemini 3.1 Flash-Lite with my revised V3 prompt to extract the origin, destination, weight and cargo type. I ran Qwen locally and sent Gemini API requests from my MacBook using the same ten test emails twice per model. After revising the prompt, Gemini improved from 45% to 90% overall success, while Qwen improved from 25% to 70%.

**Integration layer:** I would use Python to connect the email system to the AI API. Simple rules would check the output format and weight units. I would avoid directly connecting the AI to the transport management database because an incorrect extraction could create operational problems. If Gemini becomes unavailable, employees can continue processing emails manually.

**Interface layer:** Employees would see the original email next to the extracted information. They would review and correct the four fields before manually entering them into the existing transport management system.

**Governance layer:** I would record AI errors, token usage, model versions and employee corrections. Before using real customer data, I would check the provider's data-processing terms and retention policies. I would also monitor whether the system actually saves employees time.

### Defending my design

The first question I expect is why Drewes should not simply use existing AI tools such as Microsoft Copilot. I would test any available built-in tools first. My proposed approach offers more control over the extraction format, validation rules and ability to change AI providers.

Based on my V3 tests, Gemini costs approximately €0.000127 per completed request using the course pricing reference from 7 September 2026.

However, the API is not the main expense. At an assumed employee cost of €33 per hour, one minute of routine review costs €0.55. With a 10% unsuccessful attempt rate and ten additional minutes per failure, expected remediation also costs €0.55 per attempt.

At 50 emails per working day, my monthly variable cost is approximately €1,146. At 150 emails per day, it increases to €3,438. Including development, infrastructure, training and contingency, my estimated first-year cost is €47,844.

Vendor lock-in is another concern. During my latest Gemini benchmark, one request timed out and another returned a service unavailable error. I would keep the prompt, test set and validation rules separate from the provider. Qwen could become an alternative, but its current results do not justify automatic deployment.

### What changed in my thinking

My biggest takeaway is that improving an AI prompt can reduce costs more than choosing a cheaper model. However, my improved results come from the same examples that helped me revise the prompt. They do not prove that the system will achieve the same accuracy with real customer emails.

I would therefore start with a supervised pilot and measure the actual time saved before expanding.

### My question

Would employees save enough time reviewing AI-generated shipment details to justify the integration, or would the review process make manual extraction more efficient?

### Sources

- [Drewes Group — Logistics](https://drewes-group.com/logistics/)
- [Drewes company size, 1 February 2025](https://drewes-group.com/news/bremen-based-logistics-service-provider-establishes-new-branch-in-vietnam/)
- Course AI Pricing Reference, 7 September 2026.
- [My Build log](../build/log.md)

### AI-use declaration

I ran the local and cloud benchmarks myself and collected the results. I used ChatGPT to help revise my prompt, prepare the testing scripts, analyse the results, calculate costs, and structure and formulate the post.
