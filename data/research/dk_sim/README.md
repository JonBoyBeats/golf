# DraftKings golf sim, field and cut: first research (2027-01-01)

Research only; nothing here is the DK tool. 204 full-field cut events, 2020 to 2026, real DraftKings points and ownership. Ranges are 90%, counting events.

**Short answer:** a golf sim is buildable and matches real scoring well. Ranking single lineups by the sim did not beat ranking by projection. Choosing the 20 as a group (so they don't all need the same golfers to make the cut) gave more weeks with a big lineup, at a small cost in the average lineup.

| Question | Script | What we found |
|---|---|---|
| Does the sim look like real golf? | `calibrate.py` | Average points 49.3 vs real 51.6; spread 26.2 vs 27.1; cut rates match by Data Golf tenths; 110+ points 2.6% vs 3.0% |
| Is golf swingier than other sports? | `calibrate.py` | Typical miss as a share of a player's average: golf 47%, college basketball 47%, NBA 35% (407 player-games only). No NFL or MMA data |
| Do golfers move together? | `wave.py` | Hardly: +0.008 in the same tee-time wave, about 0.06 in the biggest tenth of weeks (271 events) |
| Does 6/6 through the cut matter? | `cuts.py` | 9% of field lineups get 6/6, but 50% of the top 10%, 84% of the top 1%, 96% of the top 0.1%. A 6/6 lineup is top 1% 14% of the time; 5/6, 0.8% |
| Do popular golfers bust more? | `cuts.py` | No: top five missed 23.2%, Data Golf expected 24.3%. At least one of the five missed in 68% of weeks; two or more in 38% |
| Rank lineups by sim, projection or 6/6 chance? | `portfolio.py` | No clear winner. Sim ranking put fewer lineups 6/6 (-1.5 points) and top 1% +0.25 [-0.12, +0.59] |
| Build lineups with popular golfers assumed out? | `portfolio.py` | One lineup at a time: no clear gain (top 10% +0.4 [-0.2, +1.0]) |
| Tight or loose? | `portfolio.py` | 80% cap vs 30%: top 20% rate +1.9 points for tight, top 1% the same; week to week swing in top 10% rate 13.9 vs 9.1 |
| Pick the 20 as a group? | `cover.py` | Against projection with a 50% cap: weeks with a top 10% lineup 87% vs 76%, with a top 1% 22% vs 16% (+6 [+0.5, +12]), with a 6/6 74% vs 64%. Share of lineups in the top 10% 12.5% vs 14.1%. Just capping at 30% gets much of it (82%, 22%, 73%) |

Limits
- The field is made up to match real ownership; we have no real PGA contest lineups. Real opponents build better than this, so the returns shown are too rosy. The payout curve is also made up.
- **The sim's own return claims are not believable:** it expected +503% on its picks and they made +33%. Its chance of a top 1% week was also high (47% said, 22% happened). Use it to compare and spread lineups, never as a promised return.
- "More weeks with a hit" is partly what spreading always does. It is smoother results, not extra edge.
- Several rules were compared on the same weeks. Only large, repeated gaps deserve trust; the group result has not had a fresh test.
- Average return is too noisy to rank any of these: a few first places decide it.
- No-cut events are not covered.
