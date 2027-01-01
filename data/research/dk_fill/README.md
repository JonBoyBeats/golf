# Step 4: the fill (2027-01-01)

Same 155 slates, 2020 to 2024: 78 to try, 77 to confirm (that half was already used in the bank and cut steps, so this is a check, not a clean exam). 2025 and 2026 stay closed. Ranked by projection and 6/6 chance, averaged, unless stated. Marks: `PASS_MARKS.md`.

**Short answer:** Jon's 10 / 30 / 110 plan works. The choice of the ten decides the week (they carry 60% of the money in the $405 example). How many others go in the 20-max contests, and how deep we sample, barely matters.

**1. How many to keep.** Quality falls slowly: top 10% rate 13.0% / 13.4% (try / confirm) for the top 500, 12.5% / 12.7% for the top 2,000, 12.0% / 12.2% for 5,000, 9.9% / 10.0% for the whole bank. By the mark (within 0.3 points of the best), that is about 500 on the try half and nearer 50 to 200 on the confirm half. Broader than 2,000 only adds worse lineups. Practical: keep 2,000, draw from the top 500 (about 54 golfers).

**2. Nearer the top is better: yes.** Top 10% rate by rank, projection: 1-10 14.6% / 16.2%, 11-50 12.4% / 14.3%, 51-200 13.2% / 13.7%, 201-500 12.9% / 13.0%, 501-2,000 12.4% / 12.4%. Keeping the top 50, 200 or 500: 12.9 / 13.1 / 13.0% on the try half, 14.6 / 14.0 / 13.4% on the confirm half. So the strict order held on one half only; the slope is real but gentle. Top 1% does not sort this finely.

**3. Low ownership among good lineups: no.** At the same projection, in the top 200, the lowest-owned third finished top 10% less often than the highest-owned third (-3.1 points [-5.0, -1.3]) and top 1% less often (-0.58 [-0.99, -0.18]). Same direction on both halves. Caution: our stand-in for projected ownership is real ownership with random error, so it carries late news a projection would not have. Copies and split prizes are not counted, and those are the real case for lower ownership.

**4. The ten.** Both halves:

| Rule | Lineups top 10% | Weeks with a top 10% | Weeks with a top 1% | Most used golfer |
|---|---|---|---|---|
| Ten best | 15.9% / 17.7% | 54% / 58% | 12% / 12% | 96% |
| At least 3 golfers different, 50% max | 15.4% / 14.5% | 67% / 66% | 13% / 16% | 50% |
| Random from top 50 | 13.9% / 14.9% | 59% / 59% | 10% / 12% | 92% |
| Random from top 500 | 13.4% / 13.5% | 65% / 64% | 13% / 11% | 80% |

No rule passed the mark (more live weeks at a cost of 1 point or less). "3 different, 50% max" gave +10 points [+5, +17] more weeks with a top 10% lineup for 1.8 points [-0.1, +3.9] of top 10% rate. It is a trade, not a free win.

**5. The whole plan** ($15 x 10 flagship, three $3 20-max, one $0.50 150-max; fees are examples). Money finishing top 10%: 14.4% / 14.2%. Using 10, 20 or 30 extra lineups in the 20-maxes, or sampling deeper or shallower, changed it by 0.1 points. Using the ten best straight: +1.1 points [-0.1, +2.3], with bigger swings (16 vs 12). Weekly return came out +70% and -1% on the two halves, which shows it cannot be used to judge anything here (made-up payouts, simulated opponents).

Not covered: copied lineups, real golf opponents, three real projections, no-cut events.

Run: `cache.py`, then `depth.py` and `fill.py`.
