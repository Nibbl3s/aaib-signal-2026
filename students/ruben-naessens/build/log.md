# Week 2 — Build v1 test log

## Historical test method

I tested the [unchanged v1 prompt](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/ruben-naessens/build/prompt.v1.md) on ten real job ads from Multilingual Jobs Worldwide. Each run used a fresh ChatGPT chat in Instant mode, with the vacancy text and the same prompt. Expected checks were written before each run and kept out of the test chats. The linked chats contain the actual inputs and JSON outputs. The corrected Greece run is Test 01.

A vacancy passes if the reviewed output matches its expected requirements, preserves required versus preferred status and avoids out-of-scope items in the four fields. Concrete professional skills, such as coaching and negotiating, count as skills. Work conditions, eligibility conditions and general personal traits are outside the four-field schema for this evaluation. This scoring rule is a project choice.

| Test | Vacancy and output | Expected checks | Observed result | Strict score |
| --- | --- | --- | --- | --- |
| 01 | [Dutch Support Specialist, Greece](https://www.multilingualjobsworldwide.com/job/dutch-speaking-support-specialist-work-from-anywhere-in-greece-5784722) · [JSON output](https://chatgpt.com/c/6afdc09b-b6c0-83ed-a9fe-a3c3067d9eb7) | Fluent Dutch and English required. Prior support or service experience preferred. No explicit education or technical qualification. | Correct language and experience tiers. Relocation and motivation were included as skills. | Fail |
| 02 | [Dutch Insurance Customer Advisor, Athens](https://www.multilingualjobsworldwide.com/job/dutch-speaking-customer-advisor-for-insurance-company-in-athens-greece-6094168) · [JSON output](https://chatgpt.com/c/6afdc103-b7bc-83ed-b9bd-f05538396f42) | Fluent Dutch, good English, CRM and claims tools required. Prior support, claims or insurance experience preferred. | Correct core fields. Relocation was included as a skill. | Fail |
| 03 | [French Junior IT Support, Málaga](https://www.multilingualjobsworldwide.com/job/french-speaking-junior-it-support-to-malaga-6094164) · [JSON output](https://chatgpt.com/c/6afdc1d2-fb84-83eb-9692-e1823bec6f46) | Fluent French and English, troubleshooting, networking and communication required. POS experience preferred. | Correct core fields. Flexible scheduling and weekend availability were included as skills. | Fail |
| 04 | [Dutch Account Executive, Valencia](https://www.multilingualjobsworldwide.com/job/dutch-speaking-account-executive-to-valencia-spain-6094165) · [JSON output](https://chatgpt.com/c/6afdc20b-fff8-83ed-a0e2-cb520f403809) | Bachelor’s or equivalent, 2–8 years of sales, full sales cycle, communication, presentation and negotiation required. Dutch native/C1, professional English, Spanish B1 minimum. B2B and SaaS/software sales preferred. | Correct core fields. Motivation and traits such as proactivity were included as skills. | Fail |
| 05 | [German Customer Support Specialist, Porto](https://www.multilingualjobsworldwide.com/job/german-speaking-customer-support-specialist-to-technology-company-in-porto-portugal-6094498) · [JSON output](https://chatgpt.com/c/6afdc2d3-2b44-83ed-927f-65a8802e0d2f) | German C2, English B2 or higher and tech support experience required. Windows/Mac knowledge, relevant education and additional languages preferred. | Correct core fields. Enthusiasm and eagerness to learn were included as skills. | Fail |
| 06 | [Butcher, Denmark](https://www.multilingualjobsworldwide.com/job/spanish-speaking-butchers-to-denmark-6094811) · [JSON output](https://chatgpt.com/c/6afdc3db-0ec4-83ed-bdc1-b8a28bb740cf) | Butchery and meat-processing experience, knife skills and independent production work required. Pork shoulder experience and English or other languages preferred. | Correct experience and language tiers. Physical fitness and reliability were included as skills. No Spanish requirement appeared in the output, and the submitted excerpt excluded the title. | Fail |
| 07 | [Dutch Recruiter, Lisbon or Porto](https://www.multilingualjobsworldwide.com/job/dutch-speaking-recruiter-to-lisbon-or-porto-portugal-6094133) · [JSON output](https://chatgpt.com/c/6afdc430-7f24-83eb-813b-2925a063761b) | Dutch C2, English B2/C1, one year of recruiting, recruitment methods, ATS, sourcing, referrals and communication required. University degree preferred, ideally HR. | Correct core fields. A positive can-do attitude was included as a skill. | Fail |
| 08 | [Dutch Content Moderator, Lisbon](https://www.multilingualjobsworldwide.com/job/dutch-speaking-social-media-content-moderator-in-lisbon-portugal-6094157) · [JSON output](https://chatgpt.com/c/6afdc470-aea4-83ed-b0d7-b2c1bdec4f7f) | Secondary diploma, native Dutch, fluent English and regional context knowledge required. Moderation/support and social media experience preferred. Age and work authorization outside the schema. | Correct core fields. Desire to work internationally was included as a skill. | Fail |
| 09 | [Technical Support Team Leader, Lisbon](https://www.multilingualjobsworldwide.com/job/dutch-slash-flemish-speaking-team-leader-in-lisbon-portugal-6094131) · [JSON output](https://chatgpt.com/c/6afdc4c4-fd14-83ed-ad04-00402a657663) | Dutch/Flemish C1/C2, good English, at least two years leading technical support, KPI experience, leadership, coaching, communication and problem-solving required. Education and preferred fields empty. | Matched expected fields. | Pass |
| 10 | [German Sales Development Representative, Gothenburg](https://www.multilingualjobsworldwide.com/job/german-speaking-sales-development-representative-to-gothenburg-sweden-6094122) · [JSON output](https://chatgpt.com/c/6afdc505-4c64-83eb-9c75-60f145e5bd56) | German native/near-native, fluent English and high-volume cold calling required. B2B/SDR, CRM, SaaS/tech/logistics and Swedish preferred. | Correct core fields. Relocation and general traits were included as skills. | Fail |

## Historical failure codes

F1 (wrong category) applies to 01–08 and 10. The original log records misplaced conditions or traits in all nine cases. Case 09 passed. These codes were assigned retrospectively from the recorded observations.

## Baseline result

**1/10 strict passes and 9/10 vacancies with a categorisation error.** The 90% figure is the share of vacancies with at least one scored error in this sample. It does not measure the share of individual qualifications extracted incorrectly. The main recurring issue was that the model put conditions or personal traits in the skills field. It generally preserved the reviewed language levels and preferred experience. The ads came from one recruitment site, and review time was not measured.

## Planned v2 prompt checks

| Probe | Retest cases | Success criterion |
| --- | --- | --- |
| Work conditions | 01, 02, 03, 10 | Relocation, location and weekend availability stay outside the skills field. Concrete skills such as troubleshooting and cold calling are retained. |
| Personal traits versus professional skills | 04, 05, 06, 07, 08, 09 | Generic traits and physical conditions stay outside skills. Concrete skills such as negotiation, knife work, sourcing and coaching are retained. |
| Required versus preferred and exact thresholds | 03, 04, 05, 07, 10 | Preserve CEFR levels, experience durations and diploma status. POS, B2B/SaaS, optional education and Swedish remain preferred where specified. |

For v2, tighten the definition of technical and professional skills while retaining the same JSON schema. Re-run the ten inputs in fresh chats with the same scoring rule, then compare strict passes and the types of errors observed.

## v1 repeat test — ChatGPT Free

The workbook contains ten fresh outputs in Run log F22–F31, labelled v1 run 1 within the fresh testing block. I compare these with the ten historical Instant results above. Each vacancy counts once per batch. The workbook's second fresh v1 block is empty. The rerun date and exact model were not recorded. Free identifies the account tier, so this comparison cannot isolate model variability or establish a difference between subscription plans.

I used the original expected checks. Under the strict rule, one incorrect field fails a vacancy. A duty alone does not establish a required qualification. F1 means a wrong category or requirement level. F6 flags a material difference documented across runs, even if both failed. The original summaries allow a partial comparison only.

| Case | Original | Repeat | Repeat code | Evidence from the repeat and comparison |
|---|---|---|---|---|
| 01 | Fail | Fail | F1 | Relocation and motivation still appear as skills. Both language requirements and preferred support experience are correct. |
| 02 | Fail | Fail | F1, F6 | Relocation disappeared from skills. Free Greek lessons, a benefit, became a preferred language. |
| 03 | Fail | Fail | F1, F6 | Weekend availability disappeared. The output lists IT affinity as a skill and turns a duty to follow ITIL guidelines into preferred knowledge. POS remains preferred. |
| 04 | Fail | Fail | F1 | Motivation and proactivity still appear as skills. B2B is described as ideal but remains embedded in mandatory experience. |
| 05 | Fail | Fail | F1, F6 | Enthusiasm remains. Windows/Mac now appears in both tiers despite an explicit note saying it is optional. The original log reports correct core fields. |
| 06 | Fail | Fail | F1, F6 | Fitness and reliability disappeared. Meat-processing facility experience moved to preferred despite the original key treating it as required. |
| 07 | Fail | Pass | F6 | The positive attitude entry disappeared. The output keeps the one-year minimum, languages, ATS, sourcing and referrals, with a preferred degree. |
| 08 | Fail | Fail | F1, F6 | The desire to work internationally disappeared. Back-office support and reviewing reports are duties presented as mandatory qualifications. |
| 09 | Pass | Pass | — | Two years of technical support leadership, KPI experience, coaching and languages match the key. Preferred fields remain empty. |
| 10 | Fail | Fail | F1 | Relocation and generic traits still appear as skills. Swedish and CRM experience remain preferred. |

### Results and decision

- **Original:** 1/10 passed (10%). **Repeat:** 2/10 passed (20%). Case 07 was the only change in verdict.
- **Verdict agreement:** 9/10 (90%). Eight vacancies failed both times and one passed both times. The 10 percentage point increase comes from one vacancy with the same prompt.
- **Answer consistency:** Six cases show a material change against the historical notes (02, 03, 05, 06, 07, 08). For the other four, matching verdicts do not establish identical answers. F6 describes observed differences across settings. Case 07 passed on content despite the difference.
- **Failure types:** All eight repeat failures have an F1 error. The Greek course exists in the ad, so the error is its classification. No separate fabrication, omission, format failure or refusal was established by these checks.

The repeat still needs recruiter review. For v2, test whether the prompt can separate duties and benefits from qualifications and keep each item in one requirement tier. Compare review and correction time with manual extraction before claiming savings.

## Physical deployment probe — plan

| Item | Plan |
|---|---|
| Machine | Laser cutter at the Artevelde Fablab. |
| Artifact | Wooden recruiter desk stand with a QR code leading to the v1 instructions and a reminder to verify each qualification against the ad. |
| Session | I attended the introductory class. I plan to use an OPEN session for production. The date and time are still unconfirmed. |

**Observation planned.** Place the stand beside a laptop with a public vacancy. Ask a participant to prepare a list of requirements without coaching. Record whether they use the QR code, consult the source and correct any errors before accepting the list. Record elapsed time and the actual material cost. If the output contains no error, mark error detection as untested.

After the visit, record what was deployed, what the desk setting revealed, the cost and how the observation affects F1 review or the memo's labour estimate. No production or observation is claimed yet.

## Practitioner comparison

The [Week 2 evidence](../evidence/week-02.md) records the ten paired results. The original set passed 1/10 then 2/10. The practitioner set passed 1/10 then 0/10. Nine practitioner verdicts matched, but eight pairs changed substantively. The corrected Sector Alarm repeat replaces a duplicate Telia entry. Nine postings were matched to newer listings. Model versions are unconfirmed.

*AI disclosure — ChatGPT compared the saved outputs with the original log and vacancy texts, assigned provisional codes and drafted the analysis for review.*

## Repeat outputs

### Case 01

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [],
    "technical_skills": [
      "Strong communication skills",
      "Customer-oriented mindset",
      "Ability to communicate clearly, professionally, and empathetically with customers",
      "Ability to work in a fast-paced, international environment",
      "Willingness to relocate to Greece and adapt to a new culture",
      "Motivation, reliability, and eagerness to learn"
    ],
    "languages": [
      "Fluent in Dutch (written and spoken)",
      "Fluent in English (written and spoken)"
    ]
  },
  "nice_to_have": {
    "education": [],
    "experience": [
      "Previous experience in customer support",
      "Previous experience in technical support",
      "Previous experience in service-related roles"
    ],
    "technical_skills": [],
    "languages": []
  }
}
~~~

### Case 02

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [],
    "technical_skills": [
      "Strong communication skills with the ability to explain complex topics clearly",
      "Customer-oriented, empathetic, and solution-focused mindset",
      "Detail-oriented and responsible",
      "Ability to manage cases accurately and efficiently",
      "Ability to communicate professionally with customers",
      "Ability to follow internal procedures, quality standards, and compliance guidelines",
      "Comfortable working with CRM systems, claims platforms, and office tools"
    ],
    "languages": [
      "Fluent in Dutch (written and spoken)",
      "Good English (written and spoken)"
    ]
  },
  "nice_to_have": {
    "education": [],
    "experience": [
      "Previous experience in customer support",
      "Previous experience in claims support",
      "Previous experience in insurance",
      "Previous experience in service-related roles"
    ],
    "technical_skills": [
      "Ability to explain insurance-related topics and device protection services in simple terms",
      "Ability to resolve customer questions, complaints, and service-related issues efficiently",
      "Ability to use CRM systems and claims platforms to update customer information and case notes",
      "Motivation to learn and improve",
      "Ability to maintain high customer satisfaction"
    ],
    "languages": [
      "Greek language learning (free online Greek language courses are offered)"
    ]
  }
}
~~~

### Case 03

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [],
    "technical_skills": [
      "Basic skills in troubleshooting hardware/software",
      "Understanding of network concepts",
      "Strong communication and interpersonal skills",
      "Analytical mindset and proactive approach to problem-solving",
      "Affinity for IT and technical solutions",
      "Ability to provide remote IT support to retail store systems and applications"
    ],
    "languages": [
      "Fluent in French",
      "Fluent in English"
    ]
  },
  "nice_to_have": {
    "education": [],
    "experience": [
      "Experience with POS systems"
    ],
    "technical_skills": [
      "Knowledge of ITIL guidelines",
      "Ability to guide users toward self-service solutions",
      "Ability to provide technical advice",
      "Ability to troubleshoot incidents and fulfill service requests",
      "Ability to contribute to continuous improvement of the global IT Service Desk"
    ],
    "languages": []
  }
}
~~~

### Case 04

~~~json
{
  "mandatory": {
    "education": [
      "Bachelor’s degree or equivalent university education."
    ],
    "experience": [
      "2–8 years of professional sales experience, ideally within B2B.",
      "Experience managing or contributing to a full sales cycle."
    ],
    "technical_skills": [
      "Strong hunter mentality and genuine motivation for new business development.",
      "Strong communication skills.",
      "Strong presentation skills.",
      "Strong negotiation skills.",
      "Proactive, commercially driven and results-oriented."
    ],
    "languages": [
      "Native/C1 level Dutch.",
      "Full professional proficiency in English.",
      "Minimum B1 Spanish."
    ]
  },
  "nice_to_have": {
    "education": [],
    "experience": [
      "Previous SaaS or software sales experience is highly valued."
    ],
    "technical_skills": [],
    "languages": []
  }
}
~~~

### Case 05

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [
      "Technical support experience."
    ],
    "technical_skills": [
      "Windows®/Mac user knowledge (desirable is stated in the posting, so this is not a mandatory qualification).",
      "Determination, enthusiasm, and willingness to learn.",
      "Ability to work independently.",
      "Teamwork and team spirit.",
      "Strong communication skills.",
      "Passion for working with people."
    ],
    "languages": [
      "German: Highly fluent, C2 level.",
      "English: Business proficiency, at least B2 level."
    ]
  },
  "nice_to_have": {
    "education": [
      "University degree in Economics.",
      "Other relevant vocational education, such as commercial or technical training."
    ],
    "experience": [],
    "technical_skills": [
      "Windows®/Mac user knowledge."
    ],
    "languages": [
      "Italian.",
      "Spanish.",
      "French.",
      "Other additional languages."
    ]
  }
}
~~~

### Case 06

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [
      "Proven professional experience as a butcher or meat cutter."
    ],
    "technical_skills": [
      "Strong knife skills.",
      "Ability to work efficiently in a fast-paced production environment.",
      "Ability to work independently from the first days of employment.",
      "Ability to follow hygiene, quality, and safety procedures."
    ],
    "languages": []
  },
  "nice_to_have": {
    "education": [],
    "experience": [
      "Previous experience with pork shoulders/front ends.",
      "Experience from an abattoir, slaughterhouse, or meat processing facility."
    ],
    "technical_skills": [
      "Specialization in deboning pork shoulders (front ends).",
      "Experience with knife work in high-volume pork production.",
      "Knowledge of correct cutting techniques and optimal meat yield."
    ],
    "languages": [
      "Knowledge of English or other languages."
    ]
  }
}
~~~

### Case 07

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [
      "Proven work experience in the recruitment field",
      "A minimum of 1 year of experience as a recruiter"
    ],
    "technical_skills": [
      "Strong organization skills",
      "Strong communication skills",
      "Strong presentation skills",
      "Familiarity with recruitment process methods, including hiring profiles, assessments, interviews, and ongoing follow-up",
      "Familiarity with Applicant Tracking Systems (ATS) and resume databases",
      "Experience with sourcing techniques",
      "Good understanding of referral programs"
    ],
    "languages": [
      "Knowledge of Dutch (C2 level)",
      "English fluency (B2/C1 level)"
    ]
  },
  "nice_to_have": {
    "education": [
      "University Degree, preferably in Human Resources or a similar field"
    ],
    "experience": [],
    "technical_skills": [],
    "languages": []
  }
}
~~~

### Case 08

~~~json
{
  "mandatory": {
    "education": [
      "Holder of a high school degree."
    ],
    "experience": [],
    "technical_skills": [
      "High awareness of the cultural and political situation in the market/region being supported.",
      "Ability to evaluate content according to the client's guidelines and policies.",
      "Ability to review user-made reports flagging offensive postings.",
      "Ability to provide back-office (non-voice) support.",
      "Ability to ensure a quality user experience in accordance with the client's terms of service."
    ],
    "languages": [
      "Native level of Dutch.",
      "Fluent level of English."
    ]
  },
  "nice_to_have": {
    "education": [],
    "experience": [
      "Previous experience in Content Moderation.",
      "Previous experience in Customer Support.",
      "Experience with Social Media in any way."
    ],
    "technical_skills": [],
    "languages": []
  }
}
~~~

### Case 09

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [
      "Minimum 2 years of experience as a Team Leader in a Technical Support environment"
    ],
    "technical_skills": [
      "Strong leadership, coaching, and people management skills",
      "Excellent communication and problem-solving abilities",
      "Experience working in a KPI-driven environment"
    ],
    "languages": [
      "Native or fluent Dutch and Flemish (C1/C2)",
      "Good command of English"
    ]
  },
  "nice_to_have": {
    "education": [],
    "experience": [],
    "technical_skills": [],
    "languages": []
  }
}
~~~

### Case 10

~~~json
{
  "mandatory": {
    "education": [],
    "experience": [],
    "technical_skills": [
      "Comfortable with high-volume cold calling",
      "Able to prospect and identify new B2B customers",
      "Able to generate qualified leads through cold calling",
      "Able to qualify inbound and outbound leads",
      "Able to book meetings with potential clients and hand them over to Sales Executives",
      "Able to track activities and performance in HubSpot CRM",
      "Able to meet weekly and monthly KPIs",
      "Structured and proactive multitasking",
      "Resilient and goal-oriented",
      "Ability to thrive in fast-paced, target-driven environments"
    ],
    "languages": [
      "German: Fluent (native or near-native)",
      "English: Fluent"
    ]
  },
  "nice_to_have": {
    "education": [],
    "experience": [
      "Experience in B2B sales",
      "Experience in an SDR (Sales Development Representative) role",
      "Background in SaaS, tech, or logistics"
    ],
    "technical_skills": [
      "Familiarity with HubSpot CRM or other CRMs"
    ],
    "languages": [
      "Swedish: Speaks Swedish"
    ]
  }
}
~~~

