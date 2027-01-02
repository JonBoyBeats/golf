# One and Done reading notes

Our own takeaways only; no article text. New = first time we have heard it. Test = check with our data before relying on it.

## Running list
| Idea | Heard from | Applies to | Status |
|---|---|---|---|
| Spend the best golfers where the most money is: majors and signature events | 1, 2, 5 | both | Test: needs purse by event |
| Two picks in one event: split the top names up, do not pair them | 1 | Mayo majors | Their maths checks out; the gain is small |
| A good second pick at a major beats a top pick at a small event | 1 | Mayo majors | Test |
| Hold back about 20 top golfers for the majors' and signature picks | 1 | both | Test |
| Big contest or trailing: chase several winners. Small contest or leading: play it tighter | 1, 4, 6 | both, late season | Test |
| Course history adds nothing once you have a good golfer number; it mostly shows who will be popular | 2 | both | Checked: first half holds. Popularity half needs pick data |
| No experience at a harder course is a small negative | 2 | both | Partly seen in our data, not steady; tiebreaker only |
| Popularity: near ignore Jan to Mar, tiebreaker Apr to early Jun, a main factor from the U.S. Open | 6 | both | Test, mainly whether early is really "ignore" when first place pays most |
| In a segment, lean to the less picked golfer when two are close | 4 | RickRunGood | Test: needs segment dates and payouts |
| An entry out of the season race can stack its top golfers into one segment | 4 | RickRunGood | Test: same |
| Late on, count who the entries just ahead of you still have left, not overall popularity | 6 | both | Likely right; needs standings with used golfers |
| Give several entries different paths through the season | 5 | both | Test when we pick an entry count |

## 1. Multiple picks (PoolGenius, Jason Lisk, Dec 9 2026)
- **For us:** matters for the Mayo Cup, and only at the four majors. RickRunGood is one golfer a week.
- **Checked:** their table is right. Splitting top golfers gives 2+ winners 6.0% of the time against 5.6%, and 3+ 0.45% against 0.34%. That is about a third more, not "nearly doubling". Average winners are identical (0.43): splitting buys swing, not value.
- **Gaps:** counts winners only, not prize money for second to tenth; looks at one entry, not up to 25; purse examples are from the 2024 season.

## 2. Is course history overrated? (PoolGenius, Jason Lisk, Dec 9 2026)
- **Says:** past results at an event barely predict the next one, but they drive who gets picked. Small exceptions: harder courses and the U.S. Open.
- **Checked** (`data/research/oad/course_history_check.py`, 164 events, 2020-24): against the Data Golf number, the best third for history came in at 0.00 strokes a round [-0.05, +0.04]; the worst third +0.02 [-0.02, +0.07]. That number already holds a little history, so this says "nothing to add", not "history is worthless".
- **Differs:** golfers with no history did slightly worse for us (-0.04 [-0.07, -0.01]), -0.07 at the harder half of courses but only -0.01 at the hardest fifth. They had newcomers doing best, from one season.
- **Not checked:** the U.S. Open exception (one event a year, could be luck) and whether history picks are over-picked.

## 3. Five best ways to play fantasy golf (PoolGenius, Dec 10 2026)
- Nothing to use. Claims these pools have softer opponents than DraftKings; no evidence given.

## 4. Segment prizes (PoolGenius, Jason Lisk, Dec 10 2026)
- **For us:** RickRunGood only; no segments listed for Mayo. In 2026 its first segment was nine events, then four or five each. 2027 not confirmed.
- **Pulls against article 1:** it allows a top golfer at a smaller event to win a segment. Only worth it if the segment prize covers the money given up later.

## 5. Survivor players have an edge (PoolGenius, Dec 10 2026)
- Mostly a sales piece. Same skills as survivor: save, spend, popularity, several entries.
- **Key difference:** a bad week does not knock you out, so safety is worth less than in survivor.
- "43% finished in the money" is their own subscriber survey, not proof.

## 6. When pick popularity matters (PoolGenius, Jason Lisk, Dec 13 2026)
- **Says:** popularity grows in importance through the season; play the standings from the U.S. Open on. Advice only, no numbers shown.
- **Pulls against article 4:** early popularity does not matter for the season, but does inside a segment. For RickRunGood both apply at once from week 1.
