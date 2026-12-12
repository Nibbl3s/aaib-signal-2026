# Data note for the ScoutLab Build

**Written:** 12 December 2026 (Week 10). **Owner:** Gaetan Werbrouck.

## What personal data this folder holds

- Names of real professional footballers, with age, position, minutes played, goals and assists per 90 and (in `test-set.md` only) an estimated market value.
- Used as test inputs and in test logs for a coursework project. No contact details, no health data, no data about anyone under 18, no data about club staff.

## Where it comes from

- FBref (Belgian Pro League 2025-26 statistics) and Transfermarkt (market value estimates), accessed September 2026.
- The Premier League 2023/24 dataset the app downloads when it runs (339 rows). It is not stored in this repository.

## Basis and limits

- Legitimate interest (GDPR Article 6(1)(f)): learning and testing with public professional statistics. Market values are Transfermarkt's own estimates, not facts about the player, and may be wrong.
- Nothing here is a scouting verdict, and ScoutLab is not affiliated with any club.

## If a player (or his representative) asks

- I will remove or replace his name in the current files with a code (Player A, B and so on) and correct or delete the market value.
- Older versions stay in the repository's history. I cannot promise to remove those.

## Rule for new test inputs

- Use player codes plus statistics, not names. Record the source and the date for every value.
