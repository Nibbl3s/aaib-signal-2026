# Set B, Prompt v1: raw answers from all three models

Snippet text is in `test-set.md`. Expected answers were committed before any run. Model 1 (ChatGPT) is Run 2 in `log.md`, Model 2 (Gemini) is Run 4 and Model 3 (llama3.2) is Run 5.

## Model 1: ChatGPT (GPT-6, free tier), 29 November 2026
### Run A

| ID | Category | Reason |
|---|---|---|
| R01 | Economic Risk | Persistently high inflation of around 30% weakens purchasing power and consumer confidence, creating economic instability in the market. |
| R02 | Legal/Regulatory Risk | The scandal raises concerns about weak regulatory oversight and the authorities' failure to intervene, indicating potential weaknesses in regulatory enforcement. |
| R03 | Economic Risk | Low foreign exchange reserves covering less than two months of imports and a widening current account deficit indicate external financial vulnerability and economic instability. |
| R04 | Political Risk | The bank's seizure and dissolution triggered significant political instability, resulting in the rapid unravelling of President Santiago Peña's presidency. |
| R05 | Legal/Regulatory Risk | Irregular lending practices and the resulting criminal investigation indicate potential weaknesses in financial regulation and compliance. |
| R06 | No Major Risk | The stable political risk outlook and expectation of continued market-friendly policies suggest no significant additional political risk in the short to medium term. |
| R07 | Operational Risk | Export disruptions are causing supply chain shortages, production delays and increased production costs across several key sectors. |
| R08 | Operational Risk | Heavy reliance on aluminium imports from the Gulf and declining inventories create supply chain vulnerabilities that could disrupt manufacturing operations. |
| R09 | Operational Risk | Limited production capacity, equipment shortages, transportation constraints and Qatar's inability to fulfil LNG contracts create significant supply chain and energy supply disruptions. |
| R10 | Political Risk | Anti-government protests across multiple regions indicate political instability that could create uncertainty for businesses operating in affected markets. |
| R11 | Political Risk | Large-scale demonstrations across Italy and other European capitals indicate political and social unrest that could create uncertainty for businesses. |
| R12 | Political Risk | Widespread student protests, trade union involvement and a nationwide strike call indicate significant social and political unrest that could disrupt business activities. |
| R13 | Legal/Regulatory Risk | The Dutch Climate Act establishes legally defined greenhouse gas emission reduction targets that businesses may need to consider when operating in the Netherlands. |
| R14 | Political Risk | Russia's threats to suspend Armenia from the EEU, restrict imports and cut discounted gas supplies demonstrate geopolitical pressure that could destabilise Armenia's economic and trade relations. |
| R15 | Legal/Regulatory Risk | The recommendation for stronger sector regulations indicates potential regulatory weaknesses and the possibility of stricter legal requirements. |



### Run B

| ID | Category | Reason |
|---|---|---|
| R01 | Economic Risk | Persistently high inflation of around 30% reduces purchasing power and creates economic instability, posing a significant risk to businesses entering the market. |
| R02 | Legal/Regulatory Risk | The scandal raises concerns about weak regulatory oversight and the authorities' failure to intervene, indicating potential weaknesses in the enforcement of regulations. |
| R03 | Economic Risk | Low foreign exchange reserves and a widening current account deficit increase the country's external financial vulnerability and economic instability. |
| R04 | Political Risk | The bank's seizure and dissolution triggered significant political instability, resulting in the rapid collapse of President Santiago Peña's presidency. |
| R05 | Legal/Regulatory Risk | Irregular lending practices and the resulting criminal investigation indicate potential weaknesses in financial regulation and compliance. |
| R06 | No Major Risk | The stable political risk outlook and expectation of continued market-friendly policies suggest no significant immediate political threat to businesses. |
| R07 | Operational Risk | Export disruptions are damaging supply chains through shortages, production delays and increased production costs across multiple sectors. |
| R08 | Operational Risk | Limited aluminium deliveries and declining inventories create supply chain vulnerabilities that could disrupt production for manufacturers reliant on imports. |
| R09 | Operational Risk | Production constraints, equipment shortages and limited transportation options restrict alternative supply, while Qatar's force majeure declaration disrupts existing LNG delivery contracts. |
| R10 | Political Risk | Anti-government protests across multiple regions indicate political unrest that could create instability and uncertainty for businesses. |
| R11 | Political Risk | Large-scale demonstrations across multiple cities indicate political and social unrest that could create uncertainty for businesses operating in the affected markets. |
| R12 | Political Risk | Widespread student and trade union protests, combined with calls for a nationwide strike, indicate political and social unrest that could disrupt business activities. |
| R13 | Legal/Regulatory Risk | The Dutch Climate Act establishes legally binding emissions reduction targets that may require businesses to comply with stricter environmental regulations. |
| R14 | Political Risk | Russia's threats to suspend Armenia from the EEU, restrict imports and cut discounted gas supplies represent political pressure that could destabilise Armenia's trade and energy relationships. |
| R15 | Legal/Regulatory Risk | The study highlights the need for stronger sector regulations, indicating potential regulatory requirements or changes. |

---

## Model 2: Gemini 3.1 Flash-Lite (cloud API)

`gemini-3.1-flash-lite` via the Google Gemini API with a free-tier key, called from a Python loop in Google Colab. Prompt v1 was sent unchanged as the system instruction, and each snippet was sent twice (Run A, then Run B). Token counts come from the response's usage object.
**Discarded run:** my first 30-call run was invalid because my script read the source column instead of the snippet column. I fixed the parser and re-ran all 30 calls. Only the valid re-run is below.

### Run A

| ID | Answer | Input tokens | Output tokens |
|---|---|---:|---:|
| R01 | Category: Economic Risk. Reason: The input focuses on macroeconomic variables such as high inflation, central bank policy rates, and weakening consumer confidence, which directly impact the market's financial stability. | 317 | 38 |
| R02 | Category: Economic Risk. Reason: The input explicitly states that the scandal has had significant negative repercussions for the Turkish economy. | 283 | 24 |
| R03 | Category: Economic Risk. Reason: The information highlights concerns regarding foreign exchange reserves, rising costs, and a widening current account deficit, which are key indicators of macroeconomic instability. | 302 | 34 |
| R04 | Category: Political Risk. Reason: The seizure of a major financial institution triggered a rapid collapse of the national presidency, demonstrating severe political instability and government volatility. | 306 | 31 |
| R05 | Category: Political Risk. Reason: The involvement of a former President in the ownership structure of a company currently under criminal investigation for irregular lending highlights potential risks related to political influence and government scrutiny. | 308 | 38 |
| R06 | Category: No Major Risk. Reason: The information indicates a stable political outlook and expects the continuation of market-friendly policies, suggesting an absence of significant threats to entry. | 283 | 34 |
| R07 | Category: Operational Risk. Reason: The disruption of exports is directly impairing supply chains, causing production delays and increased costs for businesses. | 279 | 27 |
| R08 | Category: Operational Risk. Reason: The information describes a supply chain bottleneck and a shortage of raw material availability that directly threatens the practical production processes of manufacturers. | 292 | 31 |
| R09 | Category: Operational Risk. Reason: The identified challenges—specifically equipment shortages, limited transportation options, and the inability to fulfill long-term supply contracts—directly hinder the functional logistics and production capabilities of the business. | 315 | 42 |
| R10 | Category: Political Risk. Reason: The presence of anti-government protests indicates potential political instability and social unrest that could disrupt business operations in the affected regions. | 268 | 31 |
| R11 | Category: Political Risk. Reason: Widespread protests and civil mobilization indicate potential political instability that could disrupt business operations in the region. | 290 | 26 |
| R12 | Category: Political Risk. Reason: The information describes widespread civil unrest, student protests, and nationwide strikes driven by geopolitical grievances and dissatisfaction with government policies, which can disrupt business continuity. | 316 | 36 |
| R13 | Category: Legal/Regulatory Risk. Reason: The Dutch Climate Act imposes specific compliance obligations and environmental targets that businesses must adhere to within the jurisdiction. | 281 | 29 |
| R14 | Category: Political Risk. Reason: The threat by Russia to suspend Armenia from a regional trade bloc and restrict the flow of essential goods represents a coercive government action used as a tool of geopolitical pressure. | 325 | 39 |
| R15 | Category: Legal/Regulatory Risk. Reason: The need for stronger regulations implies potential changes to the legal framework or compliance requirements that businesses in this sector will be required to follow. | 257 | 35 |

### Run B

| ID | Answer | Input tokens | Output tokens |
|---|---|---:|---:|
| R01 | Category: Economic Risk. Reason: The input focuses on macroeconomic factors such as persistent high inflation, interest rate fluctuations, and their impact on consumer purchasing power. | 317 | 31 |
| R02 | Category: Economic Risk. Reason: The input specifically highlights that the scandal and its aftermath have had significant negative repercussions for the Turkish economy. | 283 | 27 |
| R03 | Category: Economic Risk. Reason: The input details concerns regarding foreign exchange reserves, rising costs, and a widening current account deficit, which are key indicators of macroeconomic instability. | 302 | 34 |
| R04 | Category: Political Risk. Reason: The seizure of a major financial institution triggered a rapid collapse of the national presidency, demonstrating extreme governmental instability. | 306 | 28 |
| R05 | Category: Political Risk. Reason: The involvement of a former President in the ownership structure of a company currently under criminal investigation creates potential for political scandal, conflict of interest, and reputational fallout. | 308 | 39 |
| R06 | Category: No Major Risk. Reason: The information indicates a stable political outlook and expects the continuation of market-friendly policies, suggesting no significant immediate threats. | 283 | 31 |
| R07 | Category: Operational Risk. Reason: The information describes direct disruptions to supply chains, production schedules, and logistics, which fall under the practical operation of a business. | 279 | 32 |
| R08 | Category: Operational Risk. Reason: The information describes a supply chain bottleneck involving raw material shortages and inventory depletion that directly impacts the practical ability of businesses to maintain production. | 292 | 33 |
| R09 | Category: Operational Risk. Reason: The constraints regarding project cycle times, equipment shortages, transportation limitations, and the declaration of force majeure directly impede the company's ability to maintain logistics and supply chain operations. | 315 | 41 |
| R10 | Category: Political Risk. Reason: The presence of anti-government protests indicates civil unrest and potential political instability that could disrupt business operations. | 268 | 27 |
| R11 | Category: Political Risk. Reason: Widespread protests and civil unrest can lead to political instability and potential disruptions to business environments. | 290 | 25 |
| R12 | Category: Political Risk. Reason: The information describes widespread civil unrest, student protests, and nationwide strikes driven by geopolitical tensions and dissatisfaction with government policies. | 316 | 30 |
| R13 | Category: Legal/Regulatory Risk. Reason: The Dutch Climate Act imposes specific environmental compliance targets that mandate businesses to adapt their operations or face potential regulatory requirements. | 281 | 31 |
| R14 | Category: Political Risk. Reason: The threat of suspension from an international trade bloc and the weaponization of trade and energy supplies represent state-level geopolitical actions intended to exert pressure on Armenia. | 325 | 38 |
| R15 | Category: Legal/Regulatory Risk. Reason: The need for stronger regulations directly implies potential changes to the legal framework or compliance requirements that businesses in this sector will be required to follow. | 257 | 29 |

**Totals over 30 calls:** average 294.8 input tokens, 32.4 output tokens, 0 thinking tokens.

---

## Model 3: llama3.2 3B (local, Ollama), 1 Dec 2026

llama3.2 3B running on my laptop via Ollama (not a cloud model). Prompt v1 unchanged, snippets sent one at a time in two separate chats (Run A and Run B). In Run B the model printed "Category" and "Reason" on one line every time (counted as F4, minor). They are split into two columns below, with the wording unchanged.

### Run A

| ID | Category | Reason |
|---|---|---|
| R01 | Economic Risk | The information highlights risks related to inflation, a key economic indicator, and its impact on the country's economy and society. |
| R02 | Legal/Regulatory Risk | The information indicates that the financial scandal has raised serious questions about regulatory oversight and the authorities' failure to intervene earlier, suggesting a need for reform and improvement in legal and regulatory frameworks. |
| R03 | Economic Risk | The information highlights risks related to the current account deficit and increasing energy import costs, which could have significant economic implications for the country. |
| R04 | Political Risk | The sudden and unexpected seizure of control of a major bank by the central bank and its swift impact on the presidency of the country indicates a high level of political instability and potential for further upheaval. |
| R05 | Political Risk | The investigation into Ueno Bank's irregular lending and the connection of the former President to the bank's parent company creates a clear link between the banking scandal and the government, indicating a high level of political corruption. |
| R06 | No Major Risk | The information suggests that the new administration is expected to maintain market-friendly policies, indicating a stable and predictable economic environment, and therefore a low level of risk. |
| R07 | Operational Risk | The information highlights risks affecting the practical operation of businesses in the energy, manufacturing, and transport sectors, such as supply chain disruptions, production delays, and increased costs, which are operational in nature. |
| R08 | Economic Risk | The information indicates that disruptions in aluminium imports are likely to have significant economic implications, particularly for industries that rely heavily on aluminium, such as manufacturing, and could lead to shortages, delays, and increased costs. |
| R09 | Economic Risk | The information highlights risks related to a potential shortage of aluminium imports from the Gulf, which could lead to increased costs, shortages, and delays, particularly for industries that rely on aluminium, such as manufacturing. |
| R10 | Political Risk | The information suggests that the protests are not limited to the country itself but have spread to other parts of the world, indicating a potential for global instability and unrest that could have implications for the country's politics and economy. |
| R11 | Political Risk | The information indicates that the protests have spread across the continent, including major cities and central squares, suggesting a high level of public discontent and potential for widespread unrest. |
| R12 | Political Risk | The information highlights the involvement of student groups and trade unions in protests across multiple countries, indicating a high level of social unrest and potential for coordinated action against the government, which could have significant political implications. |
| R13 | No Major Risk | The information provides a specific and ambitious target for reducing greenhouse gas emissions, which is a positive step towards reducing environmental risks, and does not indicate any significant risks or uncertainties. |
| R14 | Economic Risk | The information highlights potential economic risks for Armenia, including the threat of suspended membership in the EEU, restricted imports, and potential disruptions to gas supplies, which could lead to inflation and external imbalances. |
| R15 | Legal/Regulatory Risk | The information suggests that there is a need for stronger regulations in the sector, indicating a potential for non-compliance and a risk of legal or regulatory issues. |

### Run B

| ID | Category | Reason |
|---|---|---|
| R01 | Economic Risk | The information highlights risks related to inflation, which is a key economic indicator that could affect the business. |
| R02 | Legal/Regulatory Risk | The information suggests that the scandal has raised questions about regulatory oversight and the authorities' failure to intervene earlier, indicating a risk related to laws, regulations, or governance. |
| R03 | Economic Risk | The information highlights risks related to economic instability, specifically a current account deficit and increasing current account payments, which could affect the business. |
| R04 | Political Risk | The information describes a significant political event, the seizure of a major bank and the subsequent swift downfall of the president, indicating a risk caused by political instability and government actions. |
| R05 | Legal/Regulatory Risk | The information highlights a risk related to laws, regulations, or governance, specifically the irregular lending practices and the potential criminal investigation, which are related to regulatory non-compliance and possible white-collar crimes. |
| R06 | No Major Risk | The information suggests that the incoming administration is expected to maintain market-friendly policies, indicating a stable political environment with no significant risks to entering the market. |
| R07 | Operational Risk | The information highlights disruptions to exports, which are affecting practical operations of businesses in the energy, manufacturing, and transport sectors, such as supply chain shortages and delays. |
| R08 | Economic Risk | The information highlights risks related to economic instability, specifically disruptions to global supply chains, shortages, and reliance on scrap, which could affect businesses that rely on imported aluminum. |
| R09 | Economic Risk | The information highlights risks related to economic instability, specifically limited potential for increased output from global producers, constraints on production, and reliance on limited transportation options, which could affect businesses that rely on imported materials. |
| R10 | Political Risk | The information suggests that anti-government protests, likely related to Gen Z, have spread to multiple regions, indicating a potential risk caused by political instability and social unrest. |
| R11 | Political Risk | The information describes widespread protests in central squares and capitals across the continent, indicating a significant risk caused by political instability and social unrest. |
| R12 | Political Risk | The information suggests that the protests are driven by social and political grievances, including education funding and government actions in the Middle East, indicating a risk caused by political instability and social unrest. |
| R13 | No Major Risk | The information provides a specific target for reducing greenhouse gas emissions, which suggests a proactive and transparent approach to addressing climate change, and does not indicate a significant risk. |
| R14 | Economic Risk | The information highlights risks related to economic instability, specifically the threat of gas supply disruptions and the potential impact on Armenian inflation and external imbalances, which could affect the business. |
| R15 | Legal/Regulatory Risk | The information suggests that there is a need for stronger regulations in the sector, indicating a risk related to laws, regulations, or governance that could affect businesses in the sector. |

---

*AI use: Claude formatted the raw answers in this file into tables. For Gemini, Claude also wrote the Colab loop that made the calls. I copied the llama answers from my Ollama chats; Claude removed interface text. The models' wording and the token counts are unchanged.*
