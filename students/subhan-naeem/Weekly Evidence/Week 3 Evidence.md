# Week 3 Evidence — Vendor Claim Detection

## 1. NexusAI Claims Analysis

| **#** | **Claim** | **Tag** | **Reason** |
|---:|---|---|---|
| 1 | Over 200 European companies use NexusAI | Avoidance (changed from fact) | This could be true, but they don't give a list of the companies to prove it. |
| 2 | Cost reductions of 25–30% | Aspiration | It sounds good, but not every company will save this much money. |
| 3 | Up to 94% forecast accuracy | Aspiration | They say “up to”, so it might only happen in the best situations. |
| 4 | Proprietary machine-learning models |Avoidance (changed from fact) | "Proprietary" is a category word instead of an answer. It doesn't say what kind of model it is or how it was tested or evaluated, so there's nothing to check. |
| 5 | The system continuously learns and adapts | Aspiration | It is not clear how the system learns or how often it gets updated. |
| 6 | Fuel costs can be reduced by 22% | Aspiration | This could happen, but they don't show enough proof of these savings. |
| 7 | On-time deliveries improve by 35% | Aspiration | There is no clear evidence showing that all customers can get this result. |
| 8 | Picking time is reduced by 40% in three months | Aspiration | This seems possible, but it probably depends on the warehouse and how it operates. |
| 9 | The interface works in Dutch, French and English | Fact | This should be easy to test by using the system in these languages. |
| 10 | The 94% accuracy comes from internal benchmarking | Avoidance | They use their own tests, but don't explain exactly how they tested the system. |
| 11 | Performance results are reported by clients themselves | Avoidance | Clients might report good results, but there is no independent check. |
| 12 | Models are trained on over 10 years of European supply-chain data | Avoidance (changed from fact)| It sounds specific, but it doesn't say whose data, how many companies in which regions, so I can't tell how much it covers. I'd ask where the data came from. |
| 13 | The platform uses leading LLM technology | Avoidance | They don't mention which AI model they use, so it is difficult to judge. |
| 14 | The company has SOC 2 Type II and ISO 27001 | Fact | These can be checked, although we need to see the actual certificates. |
| 15 | Money-back guarantee if there is no improvement after 90 days | Aspiration (changed from fact) | This is a promise about the future, and "improvement" is not defined. The real conditions would be in the contract.
| 16 | Only two pilot slots are left for Q2 2026 | Avoidance | This creates pressure to decide quickly, but they don't prove that only two places are left. |

### Top 5 Avoidances in the NexusAI Proposal

| # | What the proposal avoids | Why it matters | Question I'd ask NexusAI |
|---|---|---|---|
| 1 | **Internal benchmarking:** The 94% forecast accuracy is mentioned, but the testing methodology is not explained. | Up to 94%" from the vendor's own tests says nothing about the accuracy a client would actually get. | "What was the average accuracy on a held-out test set, and can an independent party verify it? |
| 2 | **Client-reported results:** The results come from clients themselves, with no independent verification. | Clients who are unhappy may not report, and clients who want to justify the purchase may over-report. | "Can I speak to three named clients and see before-and-after data?" |
| 3 | **Unspecified LLM technology:** The proposal says it uses "leading LLM technology" but doesn't say which model. | The model affects quality, cost and data privacy, so the buyer can't judge the platform without knowing it. | "Which LLM do you use, who hosts it, and who pays for the usage?" |
| 4 | **Limited pilot availability:** Only two pilot slots are said to remain, with no evidence that this is true. | It creates pressure to decide quickly and skip proper due diligence. | "When does the next pilot slot open, and why is the offer limited?" |
| 5 | **Missing costs beyond the €252,000:** The proposal quotes Year 1 pricing but doesn't say who pays for LLM usage, model retraining, support after onboarding, or switching costs. | The real total cost is higher than the quoted figure, so the buyer can't compare it with the expected benefits. | "What is the full cost over three years, including everything not listed?" |

## 2. Applying the FOMO Framework

| **Question** | **Answer** |
|---|---|
| **1. What business problem does it solve?** | NexusAI helps companies with forecasting, delivery routes and warehouse work. It could save time and money, but the company needs to know which problem it actually wants to solve. |
| **2. Is there a real reason to buy it now?** | Not necessarily. The claim that only two pilot slots are left could pressure companies to decide quickly. They should first check if they really need the software. |
| **3. Can the results be verified?** | Not completely. The company makes claims about accuracy and cost savings, but some results come from internal tests and customer reports without much detail or verifiable data. |
| **4. Is the price worth the benefits?** | The proposal quotes €252,000 for Year 1, but this leaves out several costs. My rough assumptions: staff time for integration and training about €12,000 (3 employees for 10 days, 8 hours, 50 euro an hour) data preparation about €6,000, LLM usage about €6,000 and retraining about €20,000 (5000 euros each quarter). That brings the estimated Year 1 total to about €296,000, around 17% more than quoted, and switching costs would come on top if the company left after two years. These are my own assumptions, not quotes, so I would ask NexusAI to confirm who pays customer or firm for each of these before signing. |
| **5. Are there simpler alternatives?** | Yes. The company could improve its existing forecasting tools or warehouse processes first, before paying for a new AI system. |

Verdict: I think I would go for pilot first and not buy the full system immediately. The proposal quotes €252,000 for Year 1, but my rough estimate with the costs it leaves out is about €296,000, and its results come from internal benchmarking and client self reporting. NexusAI might be useful, but I would first run a small pilot on the company's own data with its own success measures. Only if the pilot proves the results then the company should commit to the full cost.

## 3. GhentBakery vs. FlandersTextiles

| **Dimension** | **GhentBakery (Bought too much)** | **FlandersTextiles (Missed real value)** |
|---|---|---|
| **What did they evaluate?** | They focused on the vendor's promises about AI and 92% accuracy instead of checking how much better it was than their current system, which was already at 89%. | They focused on the risks of AI and ignored the potential savings from detecting more fabric defects. |
| **Did they use the FOMO framework?** | No. They didn't properly check the business problem. | They rejected AI without properly checking the benefits and costs. |
| **Did they assess modality fit (Week 2)?** | No. They didn't check whether the AI features were suitable or whether they needed them. Their existing spreadsheet was already very effective. | No. They treated all AI as the same. Computer vision is suitable for identifying patterns and defects in fabric images. |
| **Did they calculate total cost (Week 1)?** | No. They overlooked the full cost, including the subscription, implementation, staff training and consultant fees. | Not properly. They focused on the €80,000 implementation and €3,000 monthly cost without comparing them with the potential savings they could have had. |
| **What was the root cause of the mistake?** | They trusted the vendor's promises and bought the product because it sounded innovative and modern. | They were too scared about AI because of their reputation and rejected a potentially useful solution based on general fears rather than evidence. |
| **What question should they have asked first?** | “What specific problem are we trying to solve, and how much better is this system than our current method?” | “How much are missed defects costing us, and can we verify that AI will reduce these losses?” |

Both companies made mistakes because they did not properly evaluate the vendor's claims. GhentBakery trusted the promises too easily, while FlandersTextiles rejected AI without even checking much about it. Businesses should compare the expected benefits, total costs and actual performance before making a decision.


---

*AI use: I used ChatGPT to help structure this document and improve the wording. After teacher feedback, Claude suggested the rough cost figures in my Q4 answer (staff time, data preparation, LLM usage, retraining), which I checked and kept as my own assumptions. The tags, the avoidances, the questions to NexusAI and the verdict are my own.*
