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

## Betsperts: known only from Jon's files for five events
- 48 different stats seen in the expert models: strokes gained, approach by yardage, scoring chances, driving, scrambling, putting, par 3/4/5, big-round rates (`SG TOT 3+`).
- Filters seen: time frame, last N rounds, course list, length, region, type, architect, green size, grass, club off the tee, field strength, scoring difficulty, difficulty by skill, minimum rounds.
- **Custom start and end dates exist** (Noonan's RBC and Cadillac models). If they work on past dates and exports hold values as well as ranks, Betsperts stats can be backtested. Not confirmed.
- Past expert models are not kept, as far as we know.

**Unknown:** the full stat and filter menus, how far back it goes, whether golfers outside the current field can be exported, export limits.
