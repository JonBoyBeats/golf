# Round 4: who blows up more than Data Golf says? (2026-12-31)

2020 to 2024 only. 2025 and 2026 not opened. Ranges are 90%, counting events. Data Golf's rating and odds held fixed. Stats are turned so one step means SAFER. A blowup is a round 4+ strokes worse than the field in rounds 1 or 2 (16.6% of golfer-events). Labels are proposals; Jon decides.

**Short answer:** avoiding double bogeys is not a plus overall. Steady golfers finish top 20 less than Data Golf says, and mistake-prone golfers more. Steadiness helps in one place: fewer blowup rounds at penalty-heavy courses.

| One step safer | Top 20 points | Made cut points | Blowup points (minus = fewer) | Proposed |
|---|---|---|---|---|
| Fewer double bogeys, last 50 | **-1.1** (-1.5 to -0.6), all 5 years | -0.9 (-1.5 to -0.2) | -0.4 (-0.8 to 0.1) | Keep, flipped: more doubles is an upside tag |
| Fewer poor shots, last 50 | -0.1 (-0.6 to 0.3) | +0.2 (-0.6 to 0.8) | -0.8 (-1.2 to -0.3), 4 of 5 | Watch; overlaps doubles (0.66) |
| Fewer 3-putts, Betsperts prior year | +0.4 (-0.1 to 0.8) | +0.6 (0.0 to 1.2), mostly 2024 | -0.3 (-0.8 to 0.1) | Watch |
| Good drive %, Betsperts prior year | -0.5 (-0.9 to -0.1) | -0.5 (-1.2 to 0.1) | -0.4 (-0.9 to 0.0) | Drop as a safety stat |

## Penalty-heavy courses (41 of 121 events with a label; Jon's Doral idea)
- **Fewer doubles:** blowups -1.8 points (-2.6 to -0.7), all five years, against +0.4 (-0.3 to 1.1) elsewhere. So the Doral idea works for avoiding disaster.
- **But not for upside:** at those courses, fewer doubles meant -1.1 top 20 points and good drive % meant -1.9 (-2.8 to -0.8), both all five years. Made cuts did not clearly move for any stat.
- Labels use penalties per round in earlier years at that course, so new courses have none.

## Is it just short hitters? No
With driving distance held fixed, fewer doubles is still -1.2 top 20 points (-1.8 to -0.7), 4 of 5 years, and still -1.4 blowup points at penalty-heavy courses (`recheck_distance.py`).

## Read with care
- This is the biggest effect so far, but it was found in the opposite direction to the one we expected. That makes it more likely to be luck than a call made beforehand, so the 2025 and 2026 check matters more here.
- Part of it may be Data Golf overrating steady golfers in general, since made cuts lean the same way.
- 20 stat and outcome pairs, then again by course type and tier: a few would look real by luck.
- Data Golf changed its volatility method in 2026, so some of this may already be fixed.
- Betsperts files are the prior calendar year. The five Putting files matched their years at 99.6% or better.

