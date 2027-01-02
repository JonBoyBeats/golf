# RickRunGood 2026: every pick, every entry
`rickrungood_2026.json.gz`: 5,556 entries x 31 events, golfer used and dollars, from Splash (`../splash_pull.py`, run by Jon). Weekly dollars match the final score for every entry within $3.
`claims.py`, `popularity.py`: checks of what PoolGenius wrote. One season, so a few winners swing everything.

- **PoolGenius's averages check out:** top 1% had 3.4 winners, 6.0 weeks over $1M, 4.4 zeros; middle 0.7, 2.1, 6.7.
- **Big-event winners are the whole game:** entries with no winner at a big event almost never cashed. One winner 13%, two 65%, three 100%.
- **"Popular picks win" mostly rests on a few popular winners.** Popular fifth cashed 15.2%, unpopular fifth 5.0%. Without the Miami Championship (Young, 17.6%) it is 11.0% and 8.1%; without RBC Heritage too it is gone.
- **What holds up:** picks under 1% popular made $143K less than that week's average [85K, 204K less]. From 1% up, popularity made no clear difference.
- **Not confirmed:** their "most popular golfer made more than twice as much as golfers outside the top 10". Here it is $368K against $273K per pick, and $249K against $272K without Miami. They may count it differently.
- **Quitters:** 921 entries missed four or more picks; 17% made no pick at the last event.
- **Two to four entries** (`multi.py`, 749 people who kept picking): most already differ nearly every week (9% the same golfer). How alike a person's entries were made no clear difference to cashing: at least one cashed 16%, 27%, 22%, 25% from most spread to most alike. 88% used Scheffler at different events.
- **Segments** (`segments.py`): 25th place needed $4.6M to $9.0M, 1st $6.1M to $9.8M. 92% or more of each segment's top 25 had a big-event winner, and one event supplied 39% to 78% of their money. Before the segment they sat around 2,150th to 2,850th on average, so a bad season does not hurt the chance. Only 4 of 146 entries did it twice. 44% to 84% of them also cashed the season.
