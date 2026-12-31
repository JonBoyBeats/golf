# Round 5: does course match add to Data Golf? (2026-12-31)

2020 to 2024 only. 2025 and 2026 not opened. Ranges are 90%, counting events. The base is Data Golf's prediction that already includes course history and fit, so this asks what is left. Labels are proposals; Jon decides.

**Short answer:** matching a golfer's skills to the course added nothing. How he has actually played at that course did add a little, mostly in the middle of the field.

| Per step | Top 20 points | Strokes a round | Proposed |
|---|---|---|---|
| Distance, extra at long courses (102+ yards per par) | +0.1 (-0.9 to 1.1) | 0.00 (-0.06 to 0.05) | Drop the match; the bomber tag applies everywhere |
| Approach from the distances asked for | -0.4 (-1.0 to 0.1); made cut -0.8 (-1.5 to -0.2) | -0.02 (-0.05 to 0.01) | Drop |
| Accuracy, extra where fairways are hard to hit (under 57% hit) | +0.1 (-1.1 to 1.3) | -0.05 (-0.11 to 0.01) | Drop |
| Better at this course than elsewhere | **+0.8** (0.3 to 1.3), 4 of 5 years | 0.00 (-0.02 to 0.03) | Keep as a tiebreaker in the middle half |

## Course history up close (`recheck_history.py`)
- Middle half of the field: +1.4 top 20 points (0.7 to 2.1), all five years. Top quarter +0.3 and bottom quarter -0.2, both unclear.
- Mostly golfers with 4 to 8 rounds there (+1.0, 0.3 to 1.7); with 9 or more it is +0.2 (-0.6 to 1.0). Data Golf may be discounting short histories too much.
- In plain counts: the best fifth finished top 20 20.4% of the time against 19.4% predicted; the worst fifth 14.2% against 14.9%.
- Holding rounds played there fixed, it falls to +0.6 (0.0 to 1.2). Top 10s: +0.4 (0.0 to 0.7).

## Read with care
- The middle-half result was found by splitting after the fact, so it needs the 2025 and 2026 check.
- Course history is a golfer's strokes gained there minus elsewhere, since 2017, needing 4+ rounds there, and trimmed when there are few.
- No source gives the approach distances each course asks for. Length stood in: long courses 176+, middle 151 to 200, short 50 to 150. That is a rough test, so it rules out a big edge, not every edge.
- Skill numbers are Betsperts' prior calendar year. Grass and wind were not tested.

