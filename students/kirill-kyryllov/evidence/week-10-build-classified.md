# Week 10 — Activity 3: My Build classified under the AI Act and GDPR

Kirill Kyryllov · Beat: The Fake Analyst: When AI-Generated Business Reports Get It Wrong

**The Build:** Claim Risk Classifier, prompt v2 ([prompt-v2.md](../build/prompt-v2.md)), run on
`gemini-3.1-flash-lite` through the Gemini API from a Python script on my Mac. It reads one claim
from an AI-drafted report and returns one label (Needs verification / Safe to trust / Insufficient
context) and a one-sentence reason. **Beat system (Step E, from posts 8 and 9):** the same tool
inside Vandermeer & Partners' sign-off process: consultants paste claims into a sheet, every
flagged row needs a consultant's initials before a partner signs
([architecture](week-08-architecture.md)).

## Step A — AI Act

| Question | My answer and reasoning |
|---|---|
| What the tool does, in the Act's language | An **AI system** (Art. 3(1)): from an input (one claim) it infers an output (a label and a reason) that influences a decision: which claims a human checks before sign-off. It is built on a **general-purpose AI model** (Gemini). |
| Who is who | **Google** = provider of the GPAI model (its duties since 2 Aug 2025, Art. 53). **Vandermeer & Partners** = deployer (Art. 3(4)), and also the provider of the small classifier system if it builds the script and puts it into service under its own name (Art. 3(3)). **Me, now:** a test prototype that is not placed on the market; research and testing before that is outside the Act (Art. 2(8)). |
| Step 1 — Prohibited? | **No.** I went through the Art. 5 list: no manipulation or exploitation of vulnerabilities (a, b); no social scoring, because it scores **sentences, not people** (c); no crime prediction (d); no face scraping (e); no emotion recognition at work (f); no biometric categorisation (g); no remote biometric identification (h); it produces text labels, not images, so the new NCII/CSAM ban (from 2 Dec 2026) is not in play. These bans apply to providers **and** deployers, so the firm cannot rely on Google's side either; none applies to this use. |
| Step 2 — Annex III? | **No, but one near-miss.** Walked all eight areas. Not biometrics (1), infrastructure (2), education (3), essential services (5: it does not assess anyone's creditworthiness, it labels sentences in a report), law enforcement, migration or justice (6–8). **Closest: employment, Annex III point 4(b)**, AI used to "monitor and evaluate the performance and behaviour" of workers. My log stores which consultant initialled each flagged claim. As designed, the label is about a claim, not a person, so 4(b) does not apply. If the firm started using that log to judge consultants ("who lets claims through"), the same tool would move into 4(b). This is the trigger I have to watch. |
| Step 3 — Annex I? | **No.** It is not a safety component of a regulated product (machinery, medical device, toy, vehicle). |
| Step 4 — Transparency? | **Yes, light.** It generates content (the reason) and, in production, may process personal data (Step B). Art. 50(1): consultants interact with it, but it is obvious from context that it is an AI; I still label the sheet column "AI label". Art. 50(2) marking of synthetic text is mainly Google's duty as provider of the generating model; the reason never leaves the firm. Art. 50(4) does not apply: client reports are not published to inform the public. |
| **My tier** | **Low-risk with transparency duties** (course tree, step 4). Under the Act's text the duties are thin: **Art. 4 AI literacy** (since 2 Feb 2025, softened by the Digital Omnibus to "take measures to support"), plus labelling the output as AI. |

## Step B — GDPR

| Question | My answer |
|---|---|
| Does it process personal data? | **Test set: no** (Step C). **In production: yes, likely.** Many accounting clients are sole traders or natural persons, so a claim like "the client's 2025 taxable income was €48,200" is personal data (Art. 4(1)) even after the name is replaced by a placeholder: the firm holds the key, so this is pseudonymised data and still in scope (Recital 26). The log also holds consultants' initials: employee data. |
| Special category (Art. 9)? | Not by design. Risk case: a claim about deductible medical costs reveals health data. Rule: such claims are checked by hand and never sent. |
| Lawful basis | **Art. 6(1)(f), legitimate interest:** checking a report's facts before it reaches the client. Balancing: the client expects an accurate report; only single sentences are sent; names are removed. For a natural-person client, Art. 6(1)(b) (the engagement contract) also fits. Google acts as **processor**, so the firm needs the API's data processing terms in place (Art. 28), an entry in its record of processing (Art. 30) and a line in its privacy notice (Art. 13/14). |
| Does it make or support a decision about a person? | It supports a decision about a **report**, not about a person. The consultant verifies, the partner signs. |
| Is Article 22 in play? | **No, as designed**, because a human decides. **But** Art. 22 covers decisions "based solely" on automated processing, and token human involvement does not count; the CJEU said in SCHUFA (C-634/21, 7 Dec 2023) that a score which in practice decides counts as the decision. My Week 8 run flagged 17 of 18 real claims; in Week 9 I argued that this trains people to initial without reading. If that happens, the human step becomes a rubber stamp. The legal answer depends on the human step being real. |
| Where do my test inputs live? Anonymised? | [test-set-v2.csv](../build/test-set-v2.csv) is in this **public** GitHub repo. Each claim was sent to Google from my Mac with my own API key; in my Week 7 scorecard that key was on the **free tier**, where Google's terms say not to submit personal or confidential data. That is acceptable only because the test claims hold no personal data (Step C). Client claims must only go through the paid tier, as the Week 8 architecture already says. |

## Step C — Test inputs checked for personal data

What I checked: all 33 claims in `test-set-v2.csv` (claims 1–15 are also in `test-set.md`), the 8
attack inputs in `week-09-attack-results.csv`, the 3 demo inputs in `week-09-demo-results.csv`,
and every other file in `build/` (searched for names, e-mail addresses, user paths and keys).

| Found | Personal data? | What I did |
|---|---|---|
| "Smith v. OpenAI Corp." (claim 1) | No: an invented case name I wrote as a fake citation; no real person is identified | Kept |
| "Williams et al. (2022)" (claim 4) | No: an unspecified author citation, no identifiable person | Kept |
| PKF BOFIDI, FIDUCIAL, Titeca, OpenAI, "Company XYZ" | No: companies are legal persons, outside the GDPR | Kept |
| Ratings ("4.0/5 across 20 reviews", "3.8 from 6 reviews") | No: aggregates, no reviewer named | Kept |
| **My macOS user name and computer name** in the shell prompt, 4 lines in `week-08-terminal-log-part1.txt` and `-part2.txt` | **Yes: it identifies me**, published in a public repo | **Replaced with `user@mac` in both files** (commit "Week 10: remove my user name from terminal logs"). The old version stays in git history; rewriting history in a shared class repo would break other students' clones, and it is my own data, so I accept that. |
| API keys | None in the repo: all scripts read `GEMINI_API_KEY` from the environment | Nothing to fix |

**Result:** 0 personal data about other people in 44 test inputs; 1 finding about myself, fixed.
The real gap is not the test set but production: client claims will contain personal data, so the
placeholder rule in Layer 1 of my architecture is a GDPR control, not only a confidentiality habit.

## Step D — Pair stress-test

**Not done with a partner:** I missed the 7 December class, so nobody walked my table. To make up
for some of it, I put the three sample questions to my own tables:

| Stress question | My answer |
|---|---|
| "Are you sure no step-1 ban applies?" | Yes, after the full Art. 5 list in Step A. The only one that sounds close is social scoring, and the tool scores sentences, not people. |
| "Who does that ban apply to?" | Providers and deployers. So the firm cannot say "the model is Google's problem": if it used the tool in a banned way, the firm would be in breach as deployer. |
| "Does your tool make or support a decision about a person?" | Not as designed: it supports a decision about a report. This question exposed my weak spot: the initials log could support decisions about consultants (Annex III 4(b)), and a rubber-stamp sign-off would weaken the Art. 22 answer for clients. |

A self-check is weaker than a partner's challenge: I cannot catch the assumption I do not know I
am making.

## Step E — Beat system and tier

Beat system: the claim-risk check at Vandermeer & Partners (posts 8 and 9). Tier after the tree:
**low-risk with transparency duties**, settled at step 4, with Annex III point 4(b) as the one
trigger that could make it high-risk. The full runway is in
[week-10-lab-b-runway.md](week-10-lab-b-runway.md).
