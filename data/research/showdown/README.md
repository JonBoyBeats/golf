# Showdown: what this week's rounds tell us (2027-01-02)

174 full-field cut events, 2020 to 2024. 2025 and 2026 stay closed for showdown. Questions were written first: `PLAN.md`.

**Short answer:** stick to the pre-tournament number in every round. Chasing who is hot costs 2 to 3 points a golfer. The one part of a round 1 that carries over is driving. Playing early in round 2 helps.

**1. Round scores can be rebuilt.** Classic hole points from our round data match DraftKings on 99.9% of 25,336 golfer-events. Streaks need the order of holes, which we do not have; estimated, and about 12% too high (0.36 vs 0.32 a golfer-event).

**2. Weight on this week's play** (strokes next round for each stroke a round better than expected so far, tee time counted)

| Round | Pre-tournament number | This week so far |
|---|---|---|
| 2 | +1.00 [0.97, 1.04] | +0.06 [0.05, 0.07] |
| 3 | +0.84 [0.78, 0.90] | +0.02 [-0.02, 0.06] |
| 4 | +0.82 [0.76, 0.89] | +0.03 [-0.02, 0.07] |

It does not grow as the week goes on.

**3. By type of play, into round 2:** off the tee +0.18 [0.15, 0.21], around the green +0.06, approach +0.05, putting +0.03. Into round 3 off the tee is still positive (+0.11 [0.03, 0.20]); into round 4 it is +0.09 [0.00, 0.19]. Nothing else clears zero. Likely reason: driving is the least lucky part of golf, and Data Golf's number already holds the rest.

**4. Leaders:** no boost. Top 5: -0.14, -0.15, -0.14 strokes in rounds 2, 3, 4, all ranges touching zero. Places 6 to 15 in round 4: -0.20 [-0.34, -0.03].

**5. Tee times:** early half better than late half in round 2 by 0.34 strokes [0.23, 0.44], about 1.3 points, positive in all five years and in 71% of weeks. Rounds 3 and 4: 0.14 and 0.16. Round 1: 0.05 to 0.32 by year.

**6. Worth** (average points above the field, top 12 golfers by each method)

| Method | Round 2 | Round 3 | Round 4 |
|---|---|---|---|
| Pre-tournament number | +5.8 | +3.7 | +4.0 |
| Best blend with this week | +5.9 | +3.7 | +4.0 |
| Half weight on this week | +3.7 | +2.0 | +2.3 |
| Best so far only | +2.6 | +0.7 | +0.6 |

The blend, the split by type and the tee time nudge did not clearly beat the plain pre-tournament number on top-12 points (round 2 tee time +0.24 [-0.04, +0.50]; round 4 -0.22). They are tiebreakers.

**Not known:** showdown salaries and ownership. Without them we cannot say whether the public overreacts, or whether the salaries already do. That is the whole edge question. Data Golf's feed has live showdown projections but no showdown archive.

Scoring came from a search summary of DraftKings' help page; check it in a contest before building.

Run: `build.py`, `carry.py`, `tee.py`.
