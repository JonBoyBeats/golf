# Step 3: the cut (2027-01-01)

2020 to 2024 only: 78 slates to try things, 77 to confirm. 2025 and 2026 stay closed. Marks: `PASS_MARKS.md`. Bank: 30,000 lineups in layers (15,000 / 10,000 / 5,000). "Projection" here is the toned-down blend: Data Golf pulled toward salary and projected ownership.

**Short answer:** the cut works, a plain projection does it as well as or better than the sim, and 30,000 lineups is enough. The edge is real but thin.

Confirming half, 2,000 kept of 30,000. An average opponent's lineup is top 1% 1.0% of the time and top 10% 10% of the time.

| Keep by | Top 1% | Top 10% | Top 1%, minus random from the bank |
|---|---|---|---|
| Random from the bank | 0.92% | 10.0% | |
| **Projection** | **1.20%** | **12.7%** | +0.28 [+0.08, +0.49] |
| Chance of 6/6 through the cut | 1.26% | 12.7% | +0.34 [+0.13, +0.56] |
| Sim top 10% and projection, averaged | 1.15% | 12.3% | +0.23 [+0.08, +0.39] |
| Sim: top 10% | 1.08% | 11.7% | +0.15 [+0.04, +0.28] |
| Must look good to Data Golf and the market | 1.06% | 11.1% | +0.14 [+0.02, +0.26] |
| Sim: payout | 1.03% | 10.9% | +0.10 [0.00, +0.22] |
| Sim: top 1% | 1.00% | 10.8% | +0.08 [-0.03, +0.19] |

Against the marks
1. **Pass.** The locked rule (sim top 10% and projection averaged) kept lineups that beat the thrown away: top 1% +0.24 [+0.09, +0.41], top 10% +2.5 [+1.5, +3.6].
2. **Miss.** No sim ranking beat projection, on either half or at 50,000. By the mark's own rule, use projection.
3. **Miss.** The two-source rule trails the projection. Against the sim's own top 1% ranking it is a little better (+0.06 [0.00, +0.13]), so it does steady a sim ranking.
4. Keeping fewer helps top 10% a bit (projection: 12.7% at 2,000, 14.1% at 100). Top 1% does not reliably improve (tuning half flat at 1.28%).
5. Layers survive in about the share they started with. Kept missed-cut lineups did as well as the rest (top 1% 1.20% and 1.46%, small groups); the "own numbers" layer was lowest on both halves (1.20% and 1.02%).
6. **No.** 50,000 minus 30,000: top 1% -0.01 [-0.08, +0.06], top 10% +0.03 [-0.18, +0.25].

Final 20, a first look only
- **The group pick did not hold up.** On the tuning half it gave more weeks with a top 10% lineup (91% vs 78%); on the confirming half 84% vs 81%, with fewer good lineups (10.8% vs 13.6% top 10%). At 50,000 it looked good again. Treat it as unproven. This replaces the stronger claim in `../dk_sim`.
- Random picks from the kept lineups did about as well as any rule on the confirming half (weeks with a top 10% lineup 87%).

Also
- 1,000 simulated tournaments is too few to rank 30,000 lineups: two runs agree only 0.73 on a lineup's top 10% chance. 3,000 sorted better; 9,000 added nothing (`more_sims.py`).
- The sim's payout and top 1% rankings push toward low-owned lineups (total ownership about 70% vs 93% for projection). Real results did not reward that.

Limits
- "Edge" is before DraftKings' fee, against simulated opponents, with only Data Golf and the market as sources.
- Gains are lumpy: kept lineups beat a random draw in a bit under half of weeks, and win by more when they do.
- 77 slates is a small exam for top 1% rates.
