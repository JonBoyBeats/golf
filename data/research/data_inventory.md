# What data we have to work with (checked 2026-12-31)

## Data Golf: checked against its API page and live calls
**Has real history, so it can be backtested**
| What | From | Notes |
|---|---|---|
| Pre-event predictions, full field, with and without course history and fit | 2020 | Finish chances, not strokes |
| PGA Tour rounds: strokes gained by category, score, tee time, course | 2004 | Categories only where shots are tracked |
| Fuller round stats: distance, accuracy, greens, proximity, scrambling, great and poor shots | about 2015 | Same limit; patchy before then |
| Rounds on 20-plus other tours (Korn Ferry, DP World, LIV and more) | 2017 | Mostly scores; helps with golfers new to the PGA Tour |
| Course table (website) | 2015 | How each course played |

**Current numbers only; the API offers no past dates. Save weekly from The American Express.**
- Skill ratings and rankings.
- Breakdown of each golfer's prediction: course fit, course history, age, recent timing, expected volatility.
- Approach skill by yardage and lie, last 12 or 24 months.
- Field, tee times and waves; live stats.

**Website only, not in the API:** course fit tool, trend table, pressure tool, performance table.

**There, but not inputs to this model (Jon's rule):** betting odds, fantasy projections, salaries, ownership.

No shot-by-shot data. Data Golf changed its model for 2026 (shot-level adjustments, new volatility method), so its misses before and after may differ.

## Betsperts: 17 views, 149 different stats (all saved in `data/betsperts/views/2026-12-31_L50`)
Checked against Data Golf on about 89 PGA Tour regulars with 50 tracked rounds. Strokes gained correlates 0.97 to 0.99 and the typical gap is about 0.01 a round, so it looks like the same underlying data. Some golfers differ more, likely because different rounds are counted.

**We can rebuild from Data Golf's rounds, so can be backtested now:** strokes gained by category over any window, birdie rate, big-round rates (`SG TOT 3+`). These matched closely. Morning/afternoon scoring should work from tee times; not checked.

**Only Betsperts has it:** approach by yardage from fairway and rough, scoring chances by yardage, putting by distance, short game by lie, par 3/4/5 by hole length, club speed, ball speed, spin, height, miss direction, distance from fairway edge. Data Golf has approach by yardage too, but current numbers only.
- Backtesting these needs past dates to work. **Still not tested.** Custom dates appear in Noonan's models.

**Watch for:** many golfers with 2 to 4 rounds at the top of every list; ball-flight numbers missing for 47% of golfers; two repeated golfer names per file; bogey rate is defined differently from Data Golf's.

**Filters:** time frame, last N rounds (up to 200, per Jon), year, tour, course list, region, type, length, architect, green size, grass, club off the tee, field strength, scoring difficulty, difficulty by skill, minimum rounds. Past expert models are not kept, as far as we know.
