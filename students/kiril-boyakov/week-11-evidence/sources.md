# Week 11 — Sources and assumptions

Research/preparation date: **21 December 2026**. The app supplied this date and Europe/Vilnius as the current local timezone. The course guide lists a **20 December 2026, 23:59** deadline; this package is not backdated or described as on-time.

## Course requirements

- [Week 11 lesson](https://advanced-ai-in-business.vercel.app/week/11): ten-skill field sheet, seven-row record, five transfer reflections, own-beat transfer brief, two lists of three, 600–800-word Signal post and separate Recorded Pitch 2.
- [Week 11 rubric](https://advanced-ai-in-business.vercel.app/resources/week-11-rubric.md): full framework, explicit universal/local distinction and deep-marked post.
- [Five supplied sector scenarios](https://advanced-ai-in-business.vercel.app/resources/week-11-sector-scenarios.md): the manufacturing option is the fictional automotive-parts case used for the numerical exercise.
- [Recorded Pitch brief/rubric](https://advanced-ai-in-business.vercel.app/resources/recorded-pitch-rubric.md): recommendation within fifteen seconds, sourced figures, weakest assumption and delivery inside three minutes.

## Field research: primary company/vendor sources

| Source | Finding used | Limitation |
|---|---|---|
| [Niko company information](https://www.niko.eu/en/about-niko) | Belgian electrical-products business with headquarters and production facilities in Sint-Niklaas. | Public company description; no inspection of its internal costs or evaluation data. |
| [Eurocircuits company description](https://www.eurocircuits.com/about-us/) and [Belgian headquarters/product explanation](https://www.eurocircuits.com/who-are-we-and-why-have-we-made-this-film/) | PCB prototype/small-series manufacturing, Mechelen headquarters and engineer-facing procurement/production context. | Do not assign the fictional automotive plant's daily volume or budget to Eurocircuits. |
| [Robovision manufacturing offering](https://robovision.ai/services/manufacturing) | Visual inspection and deployment options, including on-premises. The phrase “100% of the products” concerns inspection coverage, not 100% correctness. | Sales material does not prove offline activation, achieved latency, a price, or my scenario's defect performance. |
| [Robovision Niko case](https://robovision.ai/resources/success-story/ai-powered-quality-control-in-injection-molding) | Vendor reports relative reductions of 33% in misshapen pieces passing and 72% in good pieces wrongly rejected. | Vendor-authored evidence; no underlying confusion matrix, sample selection or local performance validation was obtained. Do not recast these as absolute accuracy or independent measurements. |
| [Robovision Eurocircuits case](https://robovision.ai/resources/success-story/eurocircuits_high_mix_low_volume) | A high-mix/low-volume deployment linked to PIXpect, existing captured images and domain-expert labelling/validation. | Evidence for workflow dependence, not proof another line can be copied without integration work. |
| [Robovision deployment options](https://robovision.ai/no-code-computer-vision-solution/cloud-or-on-premises) | A range of cloud/on-premises/hybrid options is advertised. | No written quote or complete air-gap operating/licensing commitment was obtained. |

## Legal / regulatory sources

- [Machinery Regulation (EU) 2023/1230, consolidated](https://eur-lex.europa.eu/eli/reg/2023/1230/en): Article 54 gives the general application date of 20 January 2027, with specific earlier provisions. Current machinery obligations and any transitional issues remain relevant. This review does not certify a particular installation.
- [AI Act, consolidated](https://eur-lex.europa.eu/eli/reg/2024/1689): Article 6(1) and Annex I require checking the actual product/safety role and conformity conditions; Annex III depends on intended use. Manufacturing is not inherently one tier. Some direct EUR-Lex requests were challenged; official indexed text and the Commission's prior verified timetable supported the limited statements used here.
- [Union Customs Code, Regulation 952/2013](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=celex%3A32013R0952), Article 15: accuracy/completeness and supporting-document responsibilities. This is a separate freight compliance context, not an ability of the proposed status drafter.
- [Commission UCC overview](https://taxation-customs.ec.europa.eu/customs/union-customs-code_en): EU customs framework and electronic-system context.
- [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679): assess whether images/logs actually identify people, and the processing purpose; product photographs are not automatically personal data, and local hosting is not a blanket exemption.

## Existing coursework reused, with scope limits

| Existing evidence | Permitted use in Week 11 |
|---|---|
| [Week 6 actual API request/usage](../week-06-evidence/analysis.md) | 352 input + 42 output tokens; historical paid-equivalent pricing checked 2 November 2026. A single classifier request is not a full-email average or today's price quotation. |
| [Corrected Week 8 classifier retest](../week-08-evidence/build-checkpoint.md) | 6/20 strict responses on ten repeated selected cases, local model/prompt v2. Not a drafting or manufacturing benchmark. |
| [Week 8 Northwind cost model](../week-08-evidence/cost-at-scale.md) | Classroom assumptions: 55,000 annual replies, two-minute manual baseline and €47,766.61 first-year cost. Not H.Essers operational evidence. |
| [Week 9 attack log](../week-09-evidence/build-attacks.md) | Four selected attacks; one goal achieved; control also misclassified. Not a production attack rate. |
| [Week 10 compliance runway](../week-10-evidence/compliance-runway.md) and [consistency review](../week-10-evidence/final-review.md) | €5,100 estimated compliance work; proposed H.Essers workflow unconfirmed; original EuroRoute scope and personal measurement gaps stay disclosed. |
| [Week 5 GEO audit](../week-05-evidence/analysis.md) | A Freightos audit that demonstrates the method; no claim it measures H.Essers, Niko or Eurocircuits. |

No new classifier/vision model run was conducted for this lab. The manufacturing cost allocations, 40% recoverable benefit, 250 operating days and 0.02% incremental scrap stress are labelled assumptions. Recorded or source-reported results are not silently mixed with them. No practitioner interview, classroom pooling result, personal stopwatch measurement or recorded video is claimed.
