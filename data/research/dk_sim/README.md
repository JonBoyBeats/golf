# DraftKings golf sim, field and cut: first research (2027-01-01)

Research only; nothing here is the DK tool. 204 full-field cut events, 2020 to 2026, real DraftKings points and ownership. Ranges are 90%, counting events.

**Corrected later on 2027-01-01:** the first field builder came up short on a few weeks with a very expensive favorite. It was replaced (all 204 slates now match real ownership within 5 points a golfer) and everything was rerun. The numbers below are the rerun.

**Short answer:** a golf sim is buildable and matches real scoring well. Ranking single lineups by sim payout may find more top 1% lineups; it did not help top 10%. Choosing the 20 as a group (so they don't all need the same golfers to make the cut) gave more weeks with a big lineup, at a small cost in the average lineup.

| Question | Script | What we found |
|---|---|---|
| Does the sim look like real golf? | `calibrate.py` | Average points 49.3 vs real 51.6; spread 26.2 vs 27.1; cut rates match by Data Golf tenths; 110+ points 2.6% vs 3.0% |
| Is golf swingier than other sports? | `calibrate.py` | Typical miss as a share of a player's average: golf 47%, college basketball 47%, NBA 35% (407 player-games only). No NFL or MMA data |
| Do golfers move together? | `wave.py` | Hardly: +0.008 in the same tee-time wave, about 0.06 in the biggest tenth of weeks (271 events) |
| Does 6/6 through the cut matter? | `cuts.py` | 9% of field lineups get 6/6, but 50% of the top 10%, 84% of the top 1%, 96% of the top 0.1%. A 6/6 lineup is top 1% 14% of the time; 5/6, 0.8% |
| Do popular golfers bust more? | `cuts.py` | No: top five missed 23.2%, Data Golf expected 24.3%. At least one of the five missed in 68% of weeks; two or more in 38% |
| Rank lineups by sim, projection or 6/6 chance? | `portfolio.py` | By sim payout: more top 1% finishes (1.6% vs 1.05%, +0.5 [+0.1, +1.0]), top 10% no better (-0.7 [-2.0, +0.6]). First version of this run showed +0.25, so treat as a lead. 6/6 chance: no clear gain |
| Build lineups with popular golfers assumed out? | `portfolio.py` | One lineup at a time: no clear gain (top 10% +0.1 [-0.4, +0.7]) |
| Tight or loose? | `portfolio.py` | 80% cap vs 30%: top 20% rate +2.6 points for tight, top 1% the same; week to week swing in top 10% rate 14.0 vs 9.1 |
| Pick the 20 as a group? **(did not hold up in the later cut test, see `../dk_cut`)** | `cover.py` | Against projection with a 50% cap: weeks with a top 10% lineup 89% vs 76% (+12 [+6, +18]), with a 6/6 76% vs 64%, with a top 1% 22% vs 18% (+3 [-3, +9], not proven). Share of lineups in the top 10% 12.6% vs 14.1%. Just capping at 30% gets much of it (82%, 73%, 23%) |
| When studs miss, who gains? | `stud_misses.py` | Everyone who makes the cut, about equally: each one's chance to win goes up about 9% when the best golfer misses and 12 to 15% when three of the top five do. Studs gain more in raw win chance (5.6% to 6.0%) but that is only about +0.2 DraftKings points. Real weeks are too few to tell |
| What does a popular miss do to the contest? | `stud_misses_field.py` | In the sim, when the most popular golfer misses, lineups without him go from a 1.0% to a 1.4% shot at the top 1%, and the line drops about 7 points. Same lift with other studs in the lineup or not |

Limits
- The field is made up to match real ownership; we have no real PGA contest lineups. Real opponents build better than this, so the returns shown are too rosy. The payout curve is also made up.
- **The sim's own return claims are not believable:** it expected about +500% on its picks. They returned +33% in the first run and -7% in the rerun, which also shows how little return tells us. It said 47% of weeks would have a top 1% lineup; 22% did. Use it to compare and spread lineups, never as a promised return.
- "More weeks with a hit" is partly what spreading always does. It is smoother results, not extra edge.
- Several rules were compared on the same weeks. Only large, repeated gaps deserve trust; the group result has not had a fresh test.
- Average return is too noisy to rank any of these: a few first places decide it.
- No-cut events are not covered.
