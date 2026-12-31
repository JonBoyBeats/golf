# Round 1: where does Data Golf miss? (2026-12-31)

2020 to 2024 only: 195 events, 25,846 golfer-events. 2025 and 2026 were downloaded but not opened. Ranges are 90%, counting events rather than golfers.
**Jon's response (2026-12-31): the calls make sense. He is tracking three tiebreakers: golfers trying to qualify, bombers, grinders.**

**Short answer:** no big hole. Three small leads, each in the same direction in four or five of the five years.

| Cut | What we found | Size | Same direction | Proposed |
|---|---|---|---|---|
| Time off | Golfers who played last week beat those 4 to 7 weeks off, beyond what Data Golf said | 0.17 strokes a round (0.07 to 0.27); 3.7 points of made cut | 4 of 5 years; reversed in 2024 | Tiebreaker |
| | Same, against 2 to 3 weeks off | 0.10 (0.04 to 0.16) | 5 of 5 | |
| Driving distance | Longer 60% finish top 20 more than Data Golf said, shortest 40% less. No difference in average score, so it is upside, not level | 1.5 points of top 20 (0.8 to 2.2) | 5 of 5 | Carry into round 3 |
| Some data, not much | Golfers with 51 to 100 rounds in two years beat Data Golf's number | 0.11 strokes a round (0.03 to 0.19) | 5 of 5 | Watch |
| Very little data (0 to 20 rounds) | Did worse than expected in 2020 to 2022, not in 2023 or 2024; nearly all in the bottom quarter of fields | -0.21 (-0.31 to -0.11) | 4 of 5, gone lately | Drop |
| Tier | No tier is rated clearly too high or too low, bar a slight overrating of the top 10% (-0.09, +/-0.06) | | | Drop |

## The middle of the field
Data Golf sorts the middle half at 0.135. If its ratings were exactly right and the rest luck, it would only manage 0.150. So the middle looks messy mostly because those golfers are close: about 1 stroke a round separates the 75th and 25th percentile golfer. This does not prove there is nothing left; it means simple cuts won't find it.

## Read with care
- About 25 groups were looked at, so one or two would look real by luck. All three leads need the 2025 and 2026 check.
- Data Golf changes its model. It now lists a timing adjustment, and in 2026 gave longer hitters more volatility, so leads 1 and 2 may already be partly fixed.
- 51 to 100 rounds mostly shows in the bottom quarter; above that it is +0.08, +/-0.10.
- Rounds counted: PGA, Korn Ferry, DP World and LIV only. Level uses rounds 1 and 2, so everyone counts.
- Fields under 40, and events without a course-fit prediction, are left out. Data Golf's baseline version gives the same picture for little data and time off.
- For the final check, leave out the five 2026 events already looked at (RBC, Cadillac, Truist, PGA Championship, Byron Nelson).

Files: `analyze.py`, `leads.py`, and their outputs. History: `data/datagolf/pull_history.py`.

## Follow-ups on Jon's reads (`followups.py`, still 2020 to 2024)
Strokes a round against Data Golf, golfers with 51+ rounds. "Time off" here is 2 to 7 weeks.
- **Played last week vs time off:** +0.12 (0.07 to 0.17), positive all five years.
- **Signature event idea:** in 2023 and 2024 the edge is gone for the top quarter of fields (0.00) and still there for the rest (+0.09, 0.00 to 0.19). That fits Jon's read. But it was there for both groups in 2020 to 2022, before signature events, so they are not the whole cause. Who was actually pre-qualified was not checked.
- **A heavy schedule by itself is not an edge:** 6+ events in 10 weeks vs 3 or fewer, +0.02 (-0.03 to 0.08).
- **Grinders idea:** golfers with 51 to 100 rounds who played at least half on Korn Ferry or DP World: +0.17 (0.04 to 0.30), 4 of 5 years. Mostly PGA Tour or LIV: +0.09 (-0.01 to 0.18). Leans Jon's way; the two ranges overlap.
- **Older or part-time golfers were not worse:** established golfers with 51 to 100 rounds +0.14, newer ones +0.07. Age is not in the history, so this uses earlier PGA Tour rounds.
