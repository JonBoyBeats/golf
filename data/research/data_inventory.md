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
- **Past dates work (tested 2026-12-31).** Jon's calendar 2024 file against Data Golf's 2024 rounds: strokes gained total correlates 0.994 over 204 golfers, typical gap 0.004 a round; the categories 0.986 to 0.995. Round counts match for 73% of golfers; most of the rest are short by a few rounds, cause not checked. Only the strokes gained view was tested.
- The limit is now hand downloads: one file per view per date range.

**Watch for:** many golfers with 2 to 4 rounds at the top of every list; ball-flight numbers missing for 47% of golfers; two repeated golfer names per file; bogey rate is defined differently from Data Golf's.

**Filters:** 42 advanced ones plus the main menu, with cutoffs, in `data/betsperts/filters.md`. Past expert models are not kept, as far as we know.
- **Can be rebuilt for past seasons** from Data Golf's course table (by course and year, mostly 2015 on): length, par, fairway and green difficulty, par 3/4/5 scoring, and how hard driving, approach, short game and putting played.
- **Only Betsperts has:** grass types, green size and speed, rough height, water, bunkers, wind, temperature, architect.
- **Two cautions.** That many filters makes lucky patterns easy to find, so pick a few with a reason first. And how hard a course played, or the wind, is only known afterwards: this week's course must be labelled from past years or a forecast.
