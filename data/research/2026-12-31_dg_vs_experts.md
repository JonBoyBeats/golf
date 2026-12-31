# Do the Betsperts experts add to Data Golf? (2026-12-31)

**On these five events, no sign that they do.** Exploratory: five events can miss a small or uneven edge.
Script and full output: `dg_vs_experts/`. 491 golfer-events; golfers missing from any expert's list are dropped, mostly long shots.

## What Data Golf has
- Key works. Full-field past predictions (baseline, and with course history and fit) start in 2020; the 2020 Sony was the earliest found. No 2016 to 2018; the 2019 events tried were missing.
- Round-by-round PGA Tour data: majors only from 1983, most events from 2004; strokes gained by category from 2004 where tracked, fuller stats from about 2015.
- Saved for the five events: `data/datagolf/predictions` and `data/datagolf/rounds`.

## Results
Rank correlation with strokes gained (0 = no use, 1 = perfect):

| | RBC | Cadillac | Truist | PGA | Nelson | Mean |
|---|---|---|---|---|---|---|
| Data Golf baseline | 0.37 | 0.31 | 0.15 | 0.48 | 0.43 | 0.34 |
| Data Golf with history and fit | 0.36 | 0.28 | 0.18 | 0.47 | 0.42 | 0.34 |
| Average of five experts | 0.33 | 0.25 | 0.14 | 0.36 | 0.39 | 0.29 |
| Half and half | 0.35 | 0.28 | 0.16 | 0.42 | 0.42 | 0.33 |

- Experts and Data Golf agree at 0.81 to 0.90, so there is little separate opinion to use.
- Holding Data Golf fixed, one step (1 SD) of expert opinion was worth +0.02 strokes a round, 90% range -0.23 to +0.26.
- Middle half of the field: +0.07, range -0.26 to +0.37, and nearly all from Byron Nelson; the other four were negative. Data Golf barely sorted the middle either (0.07).
- Top 20s: expert weight came out negative; gains were tiny and mixed. Made cuts (two events only): no change.
- Every tier's range includes zero.

## Limits
- The ranges treat golfers as independent and only five events are behind them, so real uncertainty is wider.
- RBC uses Jon's adjusted expert files because the published ones were not saved.
- Weekend rounds after a cut got a small bump for the stronger field; using rounds 1 and 2 only gives the same answer.

## Proposed backtest (not agreed, nothing run)
1. Pull Data Golf predictions and results for 2020 to 2026, about 290 events.
2. Find where Data Golf misses, by golfer type and tier: little data, long or short hitters, recent form, middle of the field.
3. Test a short list of stats, fixed in advance, from rounds before each event. Build on 2020 to 2024.
4. Check once on 2025 and 2026. Keep only what beats Data Golf in both, counting events, not golfers.

Betsperts experts can't go in it, since their past models aren't kept. Save theirs weekly and grade them live.
