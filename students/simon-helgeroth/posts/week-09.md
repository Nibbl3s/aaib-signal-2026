# AI in Pre-Publication Job Ad Auditing: Three Real Risks (and One That Doesn't Apply)

Recruitment agencies publish hundreds of job ads every month, and using an internal AI tool to check drafts for missing details before publication saves hours of manual review. However, connecting an LLM to an internal Applicant Tracking System (ATS) still creates real security and compliance risks. If confidential pre-publication drafts leak or recruiters blindly trust wrong outputs, the agency faces legal trouble and broken client trust.

A mid-sized staffing agency (~334 ads/month) integrates a 7-criteria AI audit tool directly inside its internal Applicant Tracking System (ATS). Before a recruiter publishes a new job ad, middleware sends the internal draft to an LLM API to check for missing details across seven fields (start date, workplace location, required and preferred qualifications, application deadline) and flags incomplete sections back to the recruiter in the ATS.

[PI] Prompt injection (does not genuinely apply): Because only authenticated internal recruiters write and submit job drafts inside the ATS—and the tool does not scrape external web pages—there is no untrusted external party feeding instructions into the prompt. Unless a recruiter intentionally tries to trick their own quality check, prompt injection is not a realistic external attack surface here.

[DL] Data leakage through unredacted drafts: Pre-publication drafts often contain internal notes that are removed before going live, such as unannounced client names, hiring manager contact details, or why a role is being replaced. If the middleware sends raw, unmasked drafts to an external LLM API—especially if configured on a standard tier without a strict zero-data-retention agreement—confidential client information leaves the company's control.

[SA] Shadow AI among recruiters: If the internal audit tool flags too many false positives or slows down workflow, recruiters under deadline pressure will paste draft ads and candidate CVs into public ChatGPT to rewrite them faster, creating unlogged GDPR breaches.

[CW] Confidently-wrong outputs on missing criteria: The AI can hallucinate that a draft clearly states work hours, location, or mandatory requirements when those details are actually vague or missing. If a recruiter trusts the green checkmark without reading the text, the agency publishes flawed ads that confuse applicants and require costly rework.

Worst case: The API integration is set up without a zero-data-retention agreement and without stripping internal notes from drafts, causing confidential client expansions and personal contact details from hundreds of pre-publication ads to be logged and retained by an external AI provider, resulting in a major GDPR breach and lost client contracts.

Most likely case: Recruiters grow frustrated with false flags during peak hiring periods and paste confidential client briefs into free public AI tools to speed up editing, leading to an unmonitored personal data leak.

If I were the CISO, the first thing I would fix is the data leakage surface by stripping client names and personal contact details before sending drafts to the API, while locking the integration to an enterprise zero-data-retention endpoint. Since recruiters will also turn to public AI if the internal tool feels clunky, how do we make the approved tool fast enough that staff never feel tempted to use shadow AI?
