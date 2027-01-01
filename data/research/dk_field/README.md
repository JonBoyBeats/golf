# Step 1: the field (2027-01-01)

Simulated opponents for DraftKings golf. Research, not the tool. Tinkered on 2020 to 2024 only; 2025 and 2026 were used only to check the builder runs (no results opened in this step). The marks were written first: `PASS_MARKS.md`.

**Short answer:** the field is ready for the bank step. The sim's odds were overconfident; that is mostly fixed for the top 10% and only partly for the top 1%.

| Mark | Result |
|---|---|
| 1. Always works | **Pass.** 204 of 204 slates, worst golfer miss 1.8 points, $14,900 favorites included |
| 2. Looks like real golf | **Pass, on thin evidence.** All six through: 2020 Memorial 9.1% vs about 7% published; 2020 Workday 3.6% vs "less than 5%" (five of six 17.0% vs 15%); average 9.1% vs about 9% by one analyst. Published figures came from search summaries |
| 3. Looks like real opponents | **Pass on average.** 78 college and NBA contests: average miss at the top 20%, 10%, 1% and 0.1% lines within 1.2%; random lineups at the same ownership were up to 7% off. A single contest can miss by 2% or so at the 0.1% line |
| 4. Honest odds | **Top 10% pass, top 1% miss.** Before: said 18.7%, happened 11.8%. After: every top 10% group within 16%. Top 1%: said 1.67%, happened 1.15%; said 0.43%, happened 0.86% |
| 5. Survives bad ownership | **Pass.** At 30% error the top 1% line moves 1.6% (1.1% of that is sampling noise); lineup order 0.94 for top 10%, 0.82 for top 1% |

What the builder does (`field.py`, `golf_field.py`)
- Draws legal lineups, then weights them until every golfer's ownership and the amount of salary spent both match.
- Real average spend is known each week: ownership times salary. Golf entries leave about $190 to $250 unspent on average. The shape around that average is borrowed from college and NBA.
- A small push toward all-popular and all-unpopular lineups, which real people build more than chance would give. It barely moves score lines.

Why the odds were too sure (`why.py`, `odds.py`)
- When Data Golf and the salary disagree about a golfer, about 64% [56, 73] of the gap holds up. The sim used all of it. Golfers are now pulled toward salary and projected ownership, with weights fitted on other years.

Limits
- Copied lineups are not modelled yet: the builder makes too many repeats. This matters for flagships and belongs in the cut and fill steps.
- We still have no real golf lineups.
- The earlier cut and group results (`../dk_sim`) used the overconfident sim and the old field; they need a rerun in the cut step.
- "Before" and "after" odds were both seen on 2020 to 2024, so 2025 and 2026 remain the check.

Run: `real_fields.py` then `compare_real.py` (read `br_rankings`, never change it), `golf_field.py`, `why.py`, `odds.py` (`before` for the old sim), `own_error.py`.
