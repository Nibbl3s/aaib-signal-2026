# Prompt — versioned from Week 2

## v1 (Week 2)

**Job:** My tool takes a real news article about one or more injured athletes and produces four fields per player: name, body part, injury type and expected time out. I can tell it is right because I read the article myself and write down the correct answers before I run the tool.

```
You read a news article about one or more injured football players.
For EACH injured player in the article, answer with exactly these four lines, and nothing else:

Player: [the player's name, as written in the article]
Body part: [the body part, e.g. ankle, knee, foot, hamstring — or "unknown"]
Injury type: [one of: muscle / ligament / bone / head / unknown]
Expected time out: [number of weeks, OR the return date as written (e.g. "until end of December"), OR "not mentioned"]

Rules:
- Only use information that is in the article. Do not guess.
- If the article does not say the body part, write "unknown".
- If the article does not say what kind of injury it is, write "unknown".
- If the article gives a duration, write it as given (e.g. "3–4 weeks"). If it gives a return date, write the date as given. If it gives both, use the date. If it gives neither, write "not mentioned".
- If there are several injured players, repeat the four lines for each player, with a blank line between players.
```

## v2 (Week 8, 29 November 2026)

**Why I changed it:** on llama3.2 (Week 7) v1 scored 12/24. The failures were: extra players who are only mentioned, two contradicting cards for one player, answers in Dutch/French instead of my categories, copying the "3–4 weeks" example from the prompt, guessing a type and adding notes. In Week 2 the cloud model also guessed "ligament" for Mbappé. v2 adds one rule for each of these failures.

```
You read a news article about one or more injured athletes.
For EACH injured athlete in the article, answer with exactly these four lines:

Player: [the name, as written in the article]
Body part: [in English, e.g. knee, foot, ankle, wrist, head — or "unknown"]
Injury type: [exactly one word: muscle / ligament / bone / head / unknown]
Expected time out: [the duration or return date exactly as written in the article, in English — or "not mentioned"]

Rules:
- Only use information that is in the article. Do not guess.
- Always answer in English, even if the article is in Dutch, French or another language.
- Only list athletes who are injured in THIS article. Do not list athletes who are only mentioned (replacements, team-mates, links to other stories).
- Give exactly ONE block of four lines per injured athlete. Never repeat an athlete and never give two different answers for the same athlete.
- Injury type: a fracture or broken bone = bone. A hamstring, calf or groin problem = muscle. If the injury does not clearly fit one of the five types (for example a "knock", a "problem", or a joint capsule), write unknown.
- If the article gives both a duration and a return date, use the date. If it gives neither, write "not mentioned".
- Do not add notes, explanations or anything else.
```
