# Week 1 — Cost literacy

Ruben Naessens · 6 ECTS · AI in international recruitment

## 1. Week 1 evidence

### EuroShop cost model

#### 1. Volume & Baseline Assumptions
* **Volume:** 1,000 emails/day × 30 days = **30,000 emails/month**
* **Tokens per email:** 200 input tokens + 400 output tokens
* **Total monthly volume:**
  * Input: $30,000 \times 200 = 6,000,000\text{ tokens}$ (6M)
  * Output: $30,000 \times 400 = 12,000,000\text{ tokens}$ (12M)
* **Human Error Correction Cost:** €5 per error
* **Exchange Rate:** $\$1.00 = €0.92$

#### 2. Full Calculation Table

| Tier | Input Rate | Output Rate | Token Cost (USD) | Token Cost (EUR) | Error % | Error Cost (EUR) | Total Cost / Month | Total Cost / Year | Cost per Email |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Budget** | $0.01 / 1k | $0.02 / 1k | $300 | €276 | 30% | €45,000 | **€45,276** | **€543,312** | **€1.51** |
| **Standard** | $0.03 / 1k | $0.06 / 1k | $900 | €828 | 15% | €22,500 | **€23,328** | **€279,936** | **€0.78** |
| **Premium** | $0.06 / 1k | $0.12 / 1k | $1,800 | €1,656 | 5% | €7,500 | **€9,156** | **€109,872** | **€0.31** |

#### 3. Recommendation & Justification for the CMO
> **Recommendation:** I advise EuroShop to select the **Premium Tier**.
> 
> **Justification:** Although the Premium tier incurs the highest API token expense ($1,800/month), it delivers the lowest total system cost at **€9,156/month (€0.31 per email)**. The Budget tier appears cheap on API pricing alone, but its 30% failure rate incurs €45,000 in monthly human correction costs, inflating total expenses to **€45,276/month (€1.51 per email)**. The core business metric is the *cost per correctly processed query*, not the raw token price.

---

### Multilingual token comparison

#### 1. Token Comparison Table (English vs. Dutch)
*Calculated at $0.03 per 1,000 input tokens.*

| Document | English Tokens | English Cost | Dutch Document | Dutch Tokens | Dutch Cost (USD) | Difference (USD) | % Increase |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Doc 1: Customer Support** | 138 | $0.00414 | Customer Support Email | 185 | $0.00555 | +$0.00141 | **+34.1%** |
| **Doc 2: Product Description** | 98 | $0.00294 | Product Description | 134 | $0.00402 | +$0.00108 | **+36.7%** |
| **Doc 4: Legal Clause** | 118 | $0.00354 | Legal Contract Clause | 162 | $0.00486 | +$0.00132 | **+37.3%** |

#### 2. Analysis & Trade-off Questions

1. **Which document increased the most in tokens when translated?**  
   **Document 4 (Legal Clause)** had the highest percentage increase (+37.3%). One possible reason is that the tokenizer splits Dutch compound terms into multiple tokens.

2. **Annual cost difference for the most expensive document (1,000 runs/year):**  
   * **English:** $1,000 \times \$0.00414 = \$4.14 / \text{year}$  
   * **Dutch:** $1,000 \times \$0.00555 = \$5.55 / \text{year}$  
   * **Annual difference:** $5.55 − $4.14 = **$1.41 per 1,000 runs** for this example.

3. **The Trade-off Question:**  
   * *Should a company force customers to use English to reduce costs?*  
   * **Answer:** No. Forcing customers to communicate in English to save on API tokens introduces severe customer friction, increases churn, and damages brand trust. Because API token costs represent a tiny fraction of total workflow costs (as proven in the EuroShop model), the small savings in token fees are far outweighed by the loss of customer retention and revenue.

---

### Declared beat

* **Declared Beat:** AI-Driven Efficiency & Multilingual Compliance in International Candidate Screening  
* **Why I Chose It:** International recruitment agencies handle massive volumes of multi-format, multilingual CVs while navigating strict regional compliance rules. I chose this beat because token economics, error costs, and multilingual taxes interact directly with core business revenue and legal risks in HR tech.

## 2. Signal post 1

[Screening AI Costs More Than You Think: A Global Recruiter’s Real Numbers](../posts/week-01.md)

## 3. 6 ECTS extension — Get a Real Quote

### Workable

**Subject:** Student inquiry about pricing for AI-assisted recruitment workflows

Hi Workable team,

I’m a student at Artevelde University of Applied Sciences in Belgium, researching AI pricing for an Advanced AI for Business assignment.

I’m modelling a small international recruitment team that processes around 100 multilingual job ads per month. The workflow I’m evaluating extracts mandatory and preferred qualifications from each ad into structured fields for a recruiter to review.

Does your platform support this workflow through a built-in feature, an integration, or an API? If so, could you share an indicative price or explain how it’s billed? I’d also like to know whether API access or AI features require a specific plan or add-on. If this exact workflow isn’t supported, I’d be interested in the closest feature you offer.

This is for coursework, so a rough price range or a link to the relevant pricing page would be enough.

Thank you,  
Ruben Naessens

**Sent** 25 September 2026  
**Last checked** 13 December 2026  
**Outcome** No response received.

### Zoho Recruit

**Subject:** Student inquiry about pricing for AI-assisted recruitment workflows

Hi Zoho team,

I’m a student at Artevelde University of Applied Sciences in Belgium, researching AI pricing for an Advanced AI for Business assignment.

Could you please forward this inquiry to the Zoho Recruit sales team?

I’m modelling a small international recruitment team that processes around 100 multilingual job ads per month. The workflow I’m evaluating extracts mandatory and preferred qualifications from each ad into structured fields for a recruiter to review.

Does your platform support this workflow through a built-in feature, an integration, or an API? If so, could you share an indicative price or explain how it’s billed? I’d also like to know whether API access or AI features require a specific plan or add-on. If this exact workflow isn’t supported, I’d be interested in the closest feature you offer.

This is for coursework, so a rough price range or a link to the relevant pricing page would be enough.

Thank you,  
Ruben Naessens

**Sent** 25 September 2026  
**Last checked** 13 December 2026  
**Outcome** No response received.

### What this tells me about pricing

I could estimate the self-serve API bill by multiplying token usage by the published rates. For the recruitment platforms, I first had to ask whether the workflow was supported and which plan, add-on, or integration it would require. That matters for a team processing around 100 multilingual job ads per month, because a fixed platform fee would change the cost per ad even if usage stays low. As of 13 December 2026, neither vendor had replied. I cannot confirm whether either platform supports the workflow or compare their prices with a direct API implementation.
