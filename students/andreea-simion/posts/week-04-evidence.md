---
week: 4
title: "ROI, Value Quantification & Pilot Sizing — Lab Results & Submission"
author: Andreea Simion
beat: The Psychology of AI Adoption in the Workplace
skill: ROI & value quantification
date: 2026-10-13
---

# Week 4: ROI, Value Quantification & Pilot Sizing — Lab Results & Submission

## 1. Pilot Scope & Assumptions (TechCorp Belgium)

- **Pilot Scope:** 30-day lean pilot using anonymized employee feedback exports (EN/FR/NL) and HR spot-checking every comment during the trial.
- **Volume:** 300 comments/month (3,600/year).
- **Loaded HR Labor Rate:** €44/hour (€2.20 per 3-minute error fix).
- **Time Saved Baseline:** 20 hours/month at baseline (sensitivity tested at 10 hours/month).
- **Year 1 Direct Costs (Lean Pilot):** €500 setup + €100 maintenance + €5 API tokens = €605 fixed/direct baseline.

## 2. Error-Rate & Sensitivity Model

| Scenario | Annual Gross Value | Year 1 Costs (Setup €500 + Maint €100 + Tokens €5 + Errors) | Net Year 1 Benefit |
| :--- | :---: | :---: | :---: |
| Baseline (30% errors, 20 hrs/mo saved) | €10,710 | €2,981 (€605 + €2,376 errors) | €7,729 |
| 50% error rate (150 errors/mo) | €10,710 | €4,565 (€605 + €3,960 errors) | €6,145 |
| 100% error rate (300 errors/mo) | €10,710 | €8,525 (€605 + €7,920 errors) | +€2,185 |
| Half time saved (10 hrs/mo saved, 30% errors) | €5,430 | €2,981 | €2,449 |

## 3. Threshold Interpretation

- **Quality & Trust Limit (10%):** Financial break-even does not occur at a 10% error rate—even at 50% errors, the model remains positive at €6,145/year under current assumptions. Treat 10% strictly as a quality and trust threshold: above 10%, misclassifying job-security or surveillance fear as usability erodes employee trust even when spreadsheet ROI is still positive.
- **Actual Financial Break-Even Drivers (one variable at a time):**
  - Time saved drops to ~5.4 hours/month (from 20 hours/month).
  - Error review time rises to ~12.8 minutes per fix at 30% errors (from 3 minutes).
  - One-time setup rises to €8,229 (from €500).
  - Monthly volume drops below ~22 comments/month (excluding any turnover buffer).

## 4. Notes for Capstone Alignment

- If scaling beyond a manual/CSV pilot to connected Slack/Teams middleware, re-budget integration engineering, hosting, and formal legal/DPIA review separately from the €2,981 lean baseline.
- Keep the HR checking rule explicit across the memo, Transfer Brief, and defense.
