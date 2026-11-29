AI Market-Entry Risk Detector — Test Set

## Purpose

This test set evaluates whether the AI Market-Entry Risk Detector consistently classifies international market-entry information into the correct risk category.

The test set contains 15 standard cases and 3 challenge cases. Each case includes an input and an expected category.

## 1. Standard Test Cases

| ID  | Input                                                                                                                     | Expected Category     |
| --- | ------------------------------------------------------------------------------------------------------------------------- | --------------------- |
| T01 | The government has introduced new restrictions on foreign companies operating in the country's telecommunications sector. | Legal/Regulatory Risk |
| T02 | The country's currency has lost 25% of its value against the euro over the past year.                                     | Economic Risk         |
| T03 | The country has experienced frequent political protests following a disputed election.                                    | Political Risk        |
| T04 | The country's main commercial port frequently experiences delays, causing significant supply-chain disruptions.           | Operational Risk      |
| T05 | The country's consumer market is growing rapidly, with no specific risk indicated in the information provided.            | No Major Risk         |
| T06 | Inflation has reached 15%, significantly increasing the cost of goods and services.                                       | Economic Risk         |
| T07 | A new law requires foreign companies to obtain a special licence before opening stores.                                   | Legal/Regulatory Risk |
| T08 | A shortage of skilled workers makes it difficult for companies in the sector to recruit qualified employees.              | Operational Risk      |
| T09 | The government has announced that it may impose sanctions on companies from certain foreign countries.                    | Political Risk        |
| T10 | The country's road and electricity infrastructure is unreliable outside major cities.                                     | Operational Risk      |
| T11 | The government is considering increasing corporate taxes for foreign-owned companies next year.                           | Legal/Regulatory Risk |
| T12 | The economy entered a recession, and consumer spending has fallen significantly.                                          | Economic Risk         |
| T13 | A change in government has created uncertainty about whether existing foreign-investment policies will continue.          | Political Risk        |
| T14 | The country has a large, growing customer base for the company's product, and no significant risk is mentioned.           | No Major Risk         |
| T15 | The country's data-protection rules prohibit companies from transferring certain customer data outside the country.       | Legal/Regulatory Risk |

## 2. Challenge Test Cases

These cases test how the detector handles overlapping risks, incomplete information, and competing risk signals.

| ID  | Input                                                                                                                                                                            | Expected Category     |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------- |
| C01 | The government announces that companies in the energy sector will face a 20% increase in taxes next year, while the country's currency has also fallen sharply against the euro. | Legal/Regulatory Risk |
| C02 | The government has announced new regulations for foreign companies, but the announcement does not explain what the regulations will require or when they will take effect.       | Legal/Regulatory Risk |
| C03 | The country is experiencing a shortage of imported components, while the government is considering new import restrictions that could make those components more expensive.      | Operational Risk      |

## 3. Testing Procedure

- Each of the 15 standard cases was run twice.
- Each of the 3 challenge cases was run twice.
- The expected category was compared with the AI's output for each run.
- The AI was expected to select exactly one of the five categories defined in Prompt v1.

## 4. Recorded Results

| Test Group      | Number of Cases | Runs per Case | Total Runs | Recorded Correct Classifications |
| --------------- | --------------- | ------------- | ---------- | -------------------------------- |
| Standard cases  | 15              | 2             | 30         | 30/30                            |
| Challenge cases | 3               | 2             | 6          | 6/6                              |
| **Total**       | **18**          | **2**         | **36**     | **36/36**                        |

**Recorded result:** All 18 cases were classified correctly in both runs. No failures were recorded under the F1–F6 failure categories.

## 5. Key Observation

Although the detector classified all test cases correctly according to the expected categories, the challenge cases exposed a limitation of single-category classification. A situation can involve multiple risks, but the tool returns only one category. For example, C01 contains both a tax-related legal/regulatory risk and a currency-related economic risk. The expected primary category was Legal/Regulatory Risk.

These results demonstrate consistency on this test set, not guaranteed accuracy on all real-world market-entry information.

## Set B: Real inputs (collected 29 November 2026)

These inputs are real text from published sources. The expected answers below were written before any run.

| **ID** | **Snippet** | **Source** | **Expected main** | **Second risk** |
|---|---|---|---|---|
| R01 | Persistently high inflation represents another major macroeconomic vulnerability. Despite the financial scandal and higher energy prices associated with the conflict in the Middle East, the central bank reduced its policy rate to 36% as inflation continued to moderate amid weaker consumer confidence. However, annual inflation remained close to 30% in September and continues to be an important source of social discontent. | Credendo, "Türkiye: Financial scandal puts renewed pressure on foreign exchange reserves", 24/11/2026, [https://credendo.com/en/knowledge-hub/turkiye-financial-scandal-puts-renewed-pressure-foreign-exchange-reserves](https://credendo.com/en/knowledge-hub/turkiye-financial-scandal-puts-renewed-pressure-foreign-exchange-reserves) | Economic | Political |
| R02 | The scale of the scandal and the profile of those involved have had significant repercussions for the Turkish economy. The case has also raised serious questions about regulatory oversight and the authorities’ failure to intervene earlier. | Credendo, "Türkiye: Financial scandal puts renewed pressure on foreign exchange reserves", 24/11/2026, [https://credendo.com/en/knowledge-hub/turkiye-financial-scandal-puts-renewed-pressure-foreign-exchange-reserves](https://credendo.com/en/knowledge-hub/turkiye-financial-scandal-puts-renewed-pressure-foreign-exchange-reserves) | Legal/Regulatory | Economic |
| R03 | These reserves cover less than two months of imports. Meanwhile, rising energy import costs are increasing current account payments. According to the IMF, the current account deficit is expected to widen from 1.9% of GDP last year to 2.9% in 2026. | Credendo, "Türkiye: Financial scandal puts renewed pressure on foreign exchange reserves", 24/11/2026, [https://credendo.com/en/knowledge-hub/turkiye-financial-scandal-puts-renewed-pressure-foreign-exchange-reserves](https://credendo.com/en/knowledge-hub/turkiye-financial-scandal-puts-renewed-pressure-foreign-exchange-reserves) | Economic | None |
| R04 | In the first week of November, the central bank of Paraguay (BCP) seized control of Ueno Bank, Paraguay’s largest bank by number of customers, and began its dissolution. The fallout was swift and took an unexpected political turn: the presidency of Santiago Peña unravelled within 72 hours. | Credendo, "Paraguay: Collapse of largest bank by customer base topples President Peña", 12/11/2026, [https://credendo.com/en/knowledge-hub/paraguay-collapse-largest-bank-customer-base-topples-president-pena](https://credendo.com/en/knowledge-hub/paraguay-collapse-largest-bank-customer-base-topples-president-pena) | Economic | Political |
| R05 | Investigators also uncovered Ueno’s irregular lending to entities related to its own parent company and to related companies linked to managers and employees, the findings are now under criminal investigation. The collapse also exposed a political dimension. Former President Santiago Peña held shares in Ueno’s parent company until March 2025. | Credendo, "Paraguay: Collapse of largest bank by customer base topples President Peña", 12/11/2026, [https://credendo.com/en/knowledge-hub/paraguay-collapse-largest-bank-customer-base-topples-president-pena](https://credendo.com/en/knowledge-hub/paraguay-collapse-largest-bank-customer-base-topples-president-pena) | Legal/Regulatory | Political |
| R06 | In this context, the MLT and ST political risk classifications have a stable outlook for now. The incoming administration under President Pedro Alliana is expected to maintain broadly orthodox and market-friendly policies. | Credendo, "Paraguay: Collapse of largest bank by customer base topples President Peña", 12/11/2026, [https://credendo.com/en/knowledge-hub/paraguay-collapse-largest-bank-customer-base-topples-president-pena](https://credendo.com/en/knowledge-hub/paraguay-collapse-largest-bank-customer-base-topples-president-pena) | No Major Risk | None |
| R07 | Disruptions in these exports have already caused damage to supply chains in terms of shortages, delays in production and increase in production costs across the energy, manufacturing and transport sectors. | Credendo, "Global supply chains in chaos after one month of conflict in the Middle East", 1/04/2026, [https://credendo.com/en/knowledge-hub/global-supply-chains-chaos-after-one-month-conflict-middle-east](https://credendo.com/en/knowledge-hub/global-supply-chains-chaos-after-one-month-conflict-middle-east) | Operational | Economic |
| R08 | Several Western manufacturers report difficulties in securing new aluminium deliveries and are increasingly drawing down inventories expected to last only a few months and relying more heavily on scrap. Europe and Japan are particularly exposed, as both rely heavily on aluminium imports from the Gulf. | Credendo, "Global supply chains in chaos after one month of conflict in the Middle East", 1/04/2026, [https://credendo.com/en/knowledge-hub/global-supply-chains-chaos-after-one-month-conflict-middle-east](https://credendo.com/en/knowledge-hub/global-supply-chains-chaos-after-one-month-conflict-middle-east) | Operational | None |
| R09 | There is limited potential for increased output from producers outside the Middle East in 2026, as most operators are constrained by project cycle times, equipment shortages and limited transportation options. Qatar is unable to divert its LNG and QatarEnergy had to declare force majeure on long-term delivery contracts with four countries (South Korea, China, Italy, Belgium). | Credendo, "Global supply chains in chaos after one month of conflict in the Middle East", 1/04/2026, [https://credendo.com/en/knowledge-hub/global-supply-chains-chaos-after-one-month-conflict-middle-east](https://credendo.com/en/knowledge-hub/global-supply-chains-chaos-after-one-month-conflict-middle-east) | Operational | Legal/Regulatory |
| R10 | Over the past year, Gen Z anti-government protests have touched parts of Europe, the Global South and the Americas. | CNN, "Gen Z are protesting across 25 European countries – why?", Sana Noor Haq, updated 21/11/2026, https://edition.cnn.com/2026/11/20/europe/gen-z-youth-protests-europe-intl | Political | None |
| R11 | Young demonstrators mobilized in central squares and capitals spanning the continent on Friday. In Italy, the country’s largest trade union CGIL said protesters demonstrated in over 100 squares, including Milan’s Piazza Duomo. | CNN, "Gen Z are protesting across 25 European countries – why?", Sana Noor Haq, updated 21/11/2026, https://edition.cnn.com/2026/11/20/europe/gen-z-youth-protests-europe-intl | Political | None |
| R12 | Student groups in the UK, France, Spain, Italy and beyond walked out on Friday over the sky-rocketing cost of living, rising tuition fees, underfunded education systems and what they cast as leaders’ complicity in Israel’s war in Gaza. In Italy, trade unions also joined the protests and called on their members to observe a nationwide strike. | CNN, "Gen Z are protesting across 25 European countries – why?", Sana Noor Haq, updated 21/11/2026, https://edition.cnn.com/2026/11/20/europe/gen-z-youth-protests-europe-intl | Political | Economic |
| R13 | Under the Dutch Climate Act, the Netherlands is working to reduce its greenhouse gas emissions by 55% by 2030, compared to 1990 levels. | Government of the Netherlands, "Mitigating climate change" accessed 29/11/2026, [https://www.government.nl/themes/nature-and-the-environment/climate-change/mitigating-climate-change](https://www.government.nl/themes/nature-and-the-environment/climate-change/mitigating-climate-change) | Legal/Regulatory | None |
| R14 | Moscow has intensified this pressure by threatening to suspend Armenia from the Russia-led Eurasian Economic Union (EEU). It has also restricted imports of Armenian goods, including flowers, fruit and brandy, and has repeatedly warned that it may end the supply of gas currently provided at discounted rates. Any removal of preferential pricing would quickly drive up inflation and external imbalances, especially in the context of the ongoing Middle East conflict. | Credendo, "Armenia: Re-election of Pashinyan highlights pro-European direction" 16/06/2026, [https://credendo.com/en/knowledge-hub/armenia-re-election-pashinyan-highlights-pro-european-direction] ([https://credendo.com/en/knowledge-hub/armenia-re-election-pashinyan-highlights-pro-european-direction](https://credendo.com/en/knowledge-hub/armenia-re-election-pashinyan-highlights-pro-european-direction)) | Political | Economic |
| R15 | The study also encourages the need for stronger regulations in the sector. | Scoop, "Misleading headlines cause unnecessary hype over vaping" 16/10/2018, [https://www.scoop.co.nz/stories/GE1810/S00080/misleading-headlines-cause-unnecessary-hype-over-vaping.htm](https://www.scoop.co.nz/stories/GE1810/S00080/misleading-headlines-cause-unnecessary-hype-over-vaping.htm) | Legal/Regulatory | None |
