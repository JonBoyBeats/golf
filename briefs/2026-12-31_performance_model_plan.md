# Player performance model: test plan (agreed with Jon, 2026-12-31)

**Goal:** a stack of small edges that ranks golfers better than Data Golf alone, plus a read on each golfer's upside and blowup risk. Not one magic stat.
**Structure:** Data Golf is the starting point. Betsperts is where we dig deeper.

## Two questions for every golfer
1. **Level:** will he play better or worse than Data Golf says?
2. **Shape:** is he more likely than Data Golf says to go low (top 10, top 20) or blow up (missed cut)?
A stat can earn its place on either one. Data Golf already allows for some volatility (skill, driving distance, a golfer's own past spread), so shape stats must add to that.

## Five rounds, one at a time
| Round | Question | Starting stats |
|---|---|---|
| 1. Data Golf's blind spots | Where does it miss, by tier and golfer type? | Little data, long or short hitters, time off, middle of the field |
| 2. Form and regression | Is recent play real or luck? | Last 12 rounds vs last 50 for approach and tee to green; putting running hot or cold; Jon's Recent Form model |
| 3. Upside | Who can go low? | Birdie rate, eagle rate, rounds gaining 3+, great shots |
| 4. Blowups | Who can wreck a card? | Double bogeys, poor shots, 3-putts, penalty-heavy courses; Jon's Doral tiebreaker |
| 5. Course match | Who suits this course? | A few Betsperts stats and filters chosen from what rounds 1 to 4 show |

Data limits: neither source shows out of bounds or 4-putts by golfer. Data Golf has penalties by course. Closest by golfer: double bogeys, poor shots, miss direction, 3-putts.

## Stones still to turn (proposed 2026-12-31, Jon to add his own)
Jon wants every reasonable angle covered before 2025 and 2026 are opened.
- **Round 4, blowups:** double bogeys, poor shots, 3-putts, good drive %; then the same stats at penalty-heavy courses.
- **Round 5, course match:** approach by yardage against what the course asks for, bombers at long courses, putting by grass, results at similar courses, wind.
- **Round 6, sharpen and combine (new):** form adjusted for field strength, short game by lie, putting by distance, tee time waves, and whether signals stack (hot and played last week, for example).
- **Can't be backtested:** Betsperts expert models. Save weekly and grade live.

## How each round goes
1. Before: Jon and Claude agree on up to five stats, why each should work, and which direction.
2. Test on 2020 to 2024 only. Look overall, by tier, by golfer type, and among golfers Data Golf rates about the same.
3. Bring back everything tested, near misses included.
4. Decide together: **keep** (use for everyone), **tiebreaker** (only certain golfers or close calls), **watch** (unclear, track weekly), or **drop**. Unclear is not the same as failed.

**Betsperts comes in before the final check (Jon, 2026-12-31).** Its own stats are tested in rounds 3 to 5 on 2020 to 2024, using one file per view per calendar year, where each year's file is only used for the next year's events. 2025 and 2026 stay closed until both sources are in the stack.

## Success
After round 5, stack the keepers, freeze it, then open 2025 and 2026 once. It succeeds if:
- where our stack and Data Golf disagree on two closely rated golfers, ours is right more than half the time in both years, by more than luck would explain across events; or
- our upside and blowup reads improve on Data Golf's top 20 and missed cut chances in both years.

## The end
- Freeze version 1 by 2027-01-15, before The American Express (2027-01-21), with whatever rounds are finished. Then move to DK, One and Done and Underdog.
- If the stack does not beat Data Golf, use Data Golf as the base, keep the watch list, and say so plainly.
- After that, grade weekly. No more tuning on 2025 and 2026.

## Pass, promising or fail (PROPOSED 2026-12-31, not agreed)
Freeze the recipe in `data/research/score_v1`, then open 2025 and 2026 once (about 65 events, without the five 2026 events already looked at). Two measures:
1. **Close calls outside Data Golf's top 30:** how often our lean is right.
2. **Liked and tagged golfers:** top 20s beyond Data Golf's odds.
- **Pass:** both above Data Golf over the two seasons, and at least one by more than luck. Use it as built.
- **Promising:** both above, neither clear of luck. Use it as a light tiebreaker and grade weekly.
- **Fail:** either one at or below Data Golf. Drop that part and say so.
With this few events, luck alone moves close calls about 1.5 points and the tagged group about 2.5, so "promising" is the likeliest honest result even if the edge is real.
