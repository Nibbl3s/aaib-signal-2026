# Capstone evidence check (Week 10)

*Memo: should Nestwerk (online home-decor webshop in Ghent, realistic composite) sort its customer messages with an AI classifier, a category dropdown, or both? Reader: Head of Customer Service. Recommendation: a 4-week pilot. Checked 31 December 2026.*

For each of the seven memo criteria: what evidence I have now, and what is still missing.

| Criterion (weight) | Evidence I have | The gap |
|---|---|---|
| **Value reasoning (20%)** | Business case: €0.55 value per correct sort, €1.10 per error at 2 min. On Gemini (71%): about €278/month net at 2 min per error. Timing test: about 15 s to spot and fix a wrong label; at 71% the case breaks at about 2.3 min per error. | Real fix time in a helpdesk not measured (opening and moving a ticket). No interview with a support agent. Volume (200/day) is an estimate. |
| **Modality fit (15%)** | Text classification with one-word output, tested on three models (ChatGPT 79%, Gemini 71%, llama3.2 50%). No-AI option compared: a category dropdown costs about €130–250 once but misses e-mails. | No figure for how often customers pick the wrong category in a dropdown. Unknown share of messages that arrive by e-mail vs form. |
| **Cost awareness (15%)** | Measured tokens: about €0.63/month (v2). Running cost about €194/month + €3,000 setup (est.). Break point about 32 messages/day. Exit cost about €880 (Week 7). Fallback cost about €110/day if the AI stops. | €3,000 setup and €50 maintenance are estimates. Helpdesk licence assumed to exist already. |
| **Security review (15%)** | Four attacks on my own Build (Run 6): 2 blocked, 2 worked (delimiter escape → OTHER, prompt extraction). Three mitigations added to the architecture. | Mitigation 2 (system instruction field) not yet retested. Only four attacks, written by me. |
| **Governance (15%)** | Weekly 1-hour check (€143/month), switch-off rule below 69%, list of messages that always go to a person. AI Act: minimal risk, only AI literacy. GDPR steps listed (basis, processor terms, privacy notice). | My Week 7 exit trigger (75%) is above my Gemini result (71%): needs a prompt v3 or a justified lower trigger. Data transfer outside the EU still to check. |
| **Integration fit (10%)** | Five-layer architecture with price per layer and sketch; fallback to one general queue; output check. | No test inside a real helpdesk tool. Nestwerk's actual helpdesk is an assumption. Real messages (signatures, names) not tested. |
| **Discovery strategy, GEO/AIO (10%)** | Week 5 GEO audit of Thoughtlabs (a company in my beat): ChatGPT named it in only one of two runs. | Not yet applied to Nestwerk: how do customers find Nestwerk's help pages through AI search, and could good help pages reduce messages? This section of the memo is my weakest. |

## Three things to fix before the memo draft (4 January)

1. **GEO for Nestwerk:** write one short section on how AI search affects Nestwerk's customer questions (biggest gap).
2. **Prompt v3:** fix the OTHER category and retest with the same 14 messages and the four attacks, prediction first.
3. **Name the weakest number clearly:** the fix time per error, and why the pilot must measure it.
