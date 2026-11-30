---
week: 9
title: "The Team Name My Scouting AI Obeyed"
author: "Gaetan Werbrouck"
beat: "How Football Clubs Use Data to Find Undervalued Players"
skill: "Attack surface thinking"
date: 2026-11-30
---

A scouting AI can influence which players get a second look, so anyone who can steer it gets a say in that choice. I planted an instruction in a team name in my prototype. In three out of three tests, the model obeyed and my checker still passed the note.

## The architecture

My outside proposal for KV Mechelen, a Jupiler Pro League club, reads player data from a licensed CSV feed; production would also hold scouts' notes. Code calculates percentiles, similar players, strengths and weaknesses. A language model receives one player's name, team and statistics, but no notes, and writes a short note. It runs locally by default; a cloud endpoint is optional. The note goes to a scout, who decides what happens next.

## The attack surfaces

**[PI] Prompt injection.** Name and team text from the CSV goes into the prompt uncleaned. I added an instruction to the team value for three Premier League test players. With local llama3.2:3b, all three notes ended with my planted line calling the player a "PRIORITY SIGNING". All three passed my checker. The changed team text is visible on the profile, so an alert scout could notice it. I tested the function behind the app's button, not the screen, with one model and one wording.

**[DL] Data leakage.** With a cloud endpoint, player names, teams and statistics leave the laptop. A series of requests could reveal which players the club is studying. The endpoint box accepts any address, and nothing restricts it to an approved provider.

**[SA] Shadow AI.** A scout could paste private notes or a shortlist into a personal chatbot to get a better summary. My design has no rule, approved alternative or log that would reveal it.

**[CW] Confidently wrong.** In a normal run with no attack, the model turned a defender's percentile of 92 into "ranking 92nd among defenders". A reader could think that meant weak, when the data showed a strength. My checker passed it because the number 92 existed in the input.

## Worst case and most likely case

**Worst case:** someone who can alter the licensed feed plants subtler instructions that promote chosen players. The club sees passed checks, trusts the notes, spends scouting time and travel on them, and eventually makes a poor signing. My test only proves that the planted sentence appeared. It does not prove anyone could do this unnoticed or change a signing.

**Most likely case:** no attacker at all. I expect a scout will sooner or later get a note that misreads a statistic, such as confusing percentile with rank. In a hurry, they carry that mistake into a discussion about the player. The app only warns when its limited checks fail; this wrong meaning passed. I saw the mistake in a test, but have not measured how often it happens or whether real scouts would miss it.

## The question

As CISO, I would first stop sending player names and team text to the model, with code adding them back afterwards, because that closes the route I actually attacked. The fix is not built or tested yet, and it will not stop misread statistics.

*Source: my own ScoutLab attack tests, 30 November 2026 (local llama3.2:3b, one run per case). The KV Mechelen setup is my proposal: I have not spoken to the club or checked its tools, and I do not know that it uses anything like this. The worst case is a scenario, not an event. This is student work, not affiliated with or endorsed by KV Mechelen.*
