# Step 2: the bank (2027-01-01)

2020 to 2024 only, 155 slates: 78 to try settings, 77 to confirm. 2025 and 2026 stay closed. Marks: `PASS_MARKS.md`. "Top 10" is from a simulated 10,000-entry field on real points.

**Short answer:** play out one tournament at a time, two ways, half and half: once leaning from projected ownership, once from our own numbers. Separate missed-cut lineups are not needed.

Confirming half (77 slates), 20,000 and 50,000 lineups:

| Bank | Within one golfer of the top 10 (20k / 50k) | Lineups that beat the real top 0.1% line (50k) |
|---|---|---|
| Plain (our numbers) | 20% / 38% | 51 |
| Popular golfer misses | 20% / 36% | 52 |
| Two or more studs miss | 21% / 41% | 54 |
| Right shapes | 22% / 39% | 52 |
| One tournament at a time | 23% / 39% | 55 (58 in a second draw) |
| Built like the public | 23% / 40% | 43 |
| Start from ownership, lean our way | 28% / 44% | 49 |
| Same, one tournament at a time | 29% / 44% | 49 (47 in a second draw) |
| Same, popular golfer misses | 30% / 45% | 49 |
| Same, studs miss | 29% / 43% | 51 |
| **Half and half (the two tournament types)** | **28% / 43%** | **53** |
| All four (adds both missed-cut types) | 29% / 45% | 51 |

Against the marks
1. Passed by every "lean" type and the mixes (+8 points or so over plain at 20,000, ranges above zero). Missed-cut and shape types on our own numbers did not pass.
2. Lean types did not make more winning-level lineups than plain. One tournament at a time did (+4.3 [+1.9, +6.6], and +7.0 in a second draw). The top 10 is drawn from an ownership-built field, so it flatters ownership-based banks; this second count does not.
3. Plain did not beat the public-style bank on closeness; leaning did (+4 to +7 points at 20,000).
4. The half and half mix ties the best single type on closeness. Winning-level lineups: 53 vs 47 on the confirming half, 56 vs 56 on the tuning half. A lean, not proof.
5. Bigger banks get closer, but winning-level lineups stay about 1 in 1,000 at any size. More good lineups, same odds of picking one.

Also
- Letting each simulated week's luck in at full strength was worst (6% at 20,000 on tuning slates); about a quarter strength was best.
- In weeks when two or more popular golfers missed (31), missed-cut lineups gained nothing clear over the others.
- With ownership off by 50% instead of 30%, leaning still beat the public-style bank (+5 [+2, +8] at 50,000; +2 [-1, +6] at 20,000).
- Bug fixed: the first plain runs shared random numbers with the field and looked twice as good. Thrown out.
- The mixes were added after the confirming half was first opened, so their check is a second look at the same slates.
- Lineups in the bank are all different. Copies by other people are still not modelled.

Run: `banks.py tune|confirm type type ...`; settings in `PASS_MARKS.md`.

## First look

`first_look.py`, 78 slates from 2020 to 2024, run before the test to choose the measure.

- Lineups that really finish top 10 are about as balanced as the field, maybe slightly more: stars and scrubs 8% vs 10%, balanced 19% vs 16% (ranges touch zero). A plain bank leans the other way: 13 to 27% stars and scrubs, 2 to 9% balanced.
- Exact top 10 lineups are almost never in the bank (0.4% at 50,000). Within one golfer (5 of 6): 10% at 10,000, 34% at 50,000. Four of six is too easy to mean anything: 81% even for a bank with no opinion.
- The top 10 comes from a simulated 10,000-entry field scored on real points, not a real contest. Stars and scrubs = two or more golfers at $10,000+ and at least one under $7,000. Balanced = nobody at $10,000+ and nobody under $7,000.
