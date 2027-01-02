# One and Done reading notes

Our own takeaways only; no article text. New = first time we have heard it. Test = check with our data before relying on it.

## Running list
| Idea | Heard from | Applies to | Status |
|---|---|---|---|
| Spend the best golfers where the most money is: majors and signature events | 1, 2, 5, 7, 8, 12, 14, 17 | both | Test: needs purse by event |
| Two picks in one event: split the top names up, do not pair them | 1 | Mayo majors | Their maths checks out; the gain is small |
| A good second pick at a major beats a top pick at a small event | 1 | Mayo majors | Test |
| Hold back enough top golfers for the big events: 15 picks for RickRunGood (playoffs count), 17 for Mayo (two at each major), or 19 if its first two playoff events count | 1, 14 | both | Test |
| Big contest or trailing: chase several winners. Small contest or leading: play it tighter | 1, 4, 6 | both, late season | Test |
| Course history adds nothing once you have a good golfer number; it mostly shows who will be popular | 2, 7 | both | Checked, both halves hold: no extra money, and about 18% more popular for a clear step better history (2026 picks) |
| No experience at a harder course is a small negative | 2 | both | Partly seen in our data, not steady; tiebreaker only |
| Popularity: near ignore Jan to Mar, tiebreaker Apr to early Jun, a main factor from the U.S. Open | 6, 7, 10 | both | Test, mainly whether early is really "ignore" when first place pays most |
| In a segment, lean to the less picked golfer when two are close | 4 | RickRunGood | 2026 picks: winners' picks were a little less popular in four of six segments, much more in one. No clear rule |
| An entry out of the season race can stack its top golfers into one segment | 4 | RickRunGood | Possible, but one big-event winner usually decides a segment; mid-pack entries win them all the time without planning |
| Late on, count who the entries just ahead of you still have left, not overall popularity | 6 | both | Likely right; needs standings with used golfers |
| Give several entries different paths through the season | 5, 8 | both | Test when we pick an entry count |
| Match golfer rank to event rank: if 26 bigger events are left, use about your 27th best golfer | 7 | both | Good starting rule. Test against a plan built on expected dollars |
| Look for golfers whose odds this week beat their season rank | 7 | both | Test: the gap may just mean the rank is wrong |
| Use the same star at different events across entries, not all in one week | 8, 11 | both | Test with entry count |
| Spread only among golfers who are close; pile up when one is clearly best | 8 | both | Sensible; "close" needs a number |
| Price each pick by the season dollars it gives up, after re-planning the rest of the season | 8, 10, 17 | both | Best frame so far; build with purse data |
| Trailing but with top golfers left is not really behind | 8, 10, 14, 16, 17 | both | Likely right; track what each entry has left |
| Avoid forcing very unpopular picks (under 2%) in the first half | 10, 16 | both | Checked on the full 2026 RickRunGood picks (`history/`): only picks under 1% clearly did worse. From 1% up popularity made no clear difference; the "popular wins" pattern was mostly Young at Miami and Fitzpatrick at RBC Heritage |
| Rank events by what a golfer should earn there, not by first prize: small-field signature events can beat majors | 11, 12 | both | Shown in their table; test with our own numbers |
| Use former LIV golfers still shut out of the PGA Tour (Rahm, DeChambeau, Hatton) only at majors, since they have no other use | 11, 18 | both, most for Mayo's two picks | Likely right, but no secret: DeChambeau was 34.2% at the 2025 PGA |
| The season is decided by about five big weeks, so give every big event a real shot at a winner | 16, 17 | both | Strong evidence; build the plan around it |
| Keep a strong golfer for the last scored event | 16 | both | One winner's story; test, and confirm the last event |
| Late on, aim for popularity of about 1 divided by the entries you must pass (10 to pass = 10%) | 18 | both, late season | Sensible rough rule; ignores how much worse the unpopular golfer is |
| Recent form is mostly a warning sign: golfers falling over three events keep falling short | 18 | both | Test against the Data Golf number, which already holds some form |

## 1. Multiple picks (PoolGenius, Jason Lisk, Dec 9 2026)
- **For us:** matters for the Mayo Cup, and only at the four majors. RickRunGood is one golfer a week.
- **Checked:** their table is right. Splitting top golfers gives 2+ winners 6.0% of the time against 5.6%, and 3+ 0.45% against 0.34%. That is about a third more, not "nearly doubling". Average winners are identical (0.43): splitting buys swing, not value.
- **Gaps:** counts winners only, not prize money for second to tenth; looks at one entry, not up to 25; purse examples are from the 2024 season.

## 2. Is course history overrated? (PoolGenius, Jason Lisk, Dec 9 2026)
- **Says:** past results at an event barely predict the next one, but they drive who gets picked. Small exceptions: harder courses and the U.S. Open.
- **Checked** (`data/research/oad/course_history_check.py`, 164 events, 2020-24): against the Data Golf number, the best third for history came in at 0.00 strokes a round [-0.05, +0.04]; the worst third +0.02 [-0.02, +0.07]. That number already holds a little history, so this says "nothing to add", not "history is worthless".
- **Differs:** golfers with no history did slightly worse for us (-0.04 [-0.07, -0.01]), -0.07 at the harder half of courses but only -0.01 at the hardest fifth. They had newcomers doing best, from one season.
- **Not checked:** the U.S. Open exception (one event a year, could be luck).
- **Checked later** (`data/research/oad/history_popularity.py`, 20 events of the 2026 RickRunGood): between golfers with the same Data Golf number, a clear step better history (one standard deviation) made a golfer 18% more popular [12%, 25%], in 16 of 20 events. It did not make him play better.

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

## 7. Six stats that matter (PoolGenius, Dec 13 2026)
- **Says:** purse, golfer ranking, win odds and popularity first; course history and recent form only refine.
- **New:** event rank sets golfer rank. 2026 Sony example: 15 bigger-tier picks plus 11 bigger first prizes left, so use about the 27th best golfer.
- **What their grades show:** the top-10 golfers in that field get no grade (save them), even the favorite. The best grade is the 29th ranked golfer with the joint second best odds and low popularity. A very popular pick still grades 91, so popularity barely counts in January.
- **Push back:** they call a 1 to 2 point odds gap tiny. 5.6% against 3.3% is about 70% more chance to win. The reason to pass is what he is worth later, not that the gap is small.
- **Push back:** a golfer ranked 29th but priced like a top-5 golfer may simply be better than 29th, so worth saving too.
- **Check purses ourselves:** their Sony page pairs a $9.1M purse with a $1.566M first prize. The usual 18% would be $1.638M; $1.566M fits $8.7M, so one number looks out of date.

## 8. Multiple entries (PoolGenius, Jason Lisk, Dec 13 2026)
- **For us:** both contests allow 25 entries, so this is one of the most useful so far.
- **Says:** spread golfers within a week and spread each star across different events. Let entries drift apart, then choose for each by its place and who it has left.
- **New:** judge a pick by the season earnings it costs, not just this week's odds.
- **Caveat:** more entries do not make a bad pick good (they say so too). Spreading gives more ways to win; it does not raise an entry's average score.
- **Weak spot:** the low-popularity case rests on one winner (Hovland, 2025 Valspar), picked after the fact.

## 9. Pool formats (PoolGenius, Brock Bormann, Dec 28 2026)
- Mostly a rules explainer. Two picks at a major needs more golfers; it is not the same as double points.
- **Still to confirm for our two contests:** full event list including team event and playoffs, whether a new segment gives golfers back (often not), and tiebreakers.

## 10. How their pick grades work (PoolGenius, Jason Lisk, Dec 28 2026)
- **For us:** the closest thing yet to a blueprint. Expected dollars per golfer per event; best season plan; cost of using him now; then popularity, standings and prizes.
- **Key point:** the cost is not this week against his best week. You re-plan the whole season without him. Their Scheffler example: $630K now, $1.50M at the Masters, but the true cost is $540K because someone else fills the Masters spot.
- **Evidence:** in a large contest, 2025 and 2026, top finishers picked more popular golfers than the field in the first half and had fewer picks under 2%. They did have some well-timed less popular hits. Caveat: looking back from who finished on top; two seasons; no numbers given.
- **Reading their grid:** cost drives the grade most. At about the same $50K cost, 2.2% popular grades 90 and 10.2% grades 81, so popularity still counts some in an even pool.
- **Push back:** many golfers sit within $10K to $30K of each other. Projections for events months away are not that exact, so treat those as ties.
- **Not shown:** any record of how the grades have done. The grades are new for 2027.

## 11. Season planner (PoolGenius, Jason Lisk, Dec 28 2026)
- Mostly a how-to for their product, but the sample table is useful: projected dollars for 10 golfers at 7 big events.
- **What we found in the table** (`data/research/oad/planner_table_check.py`): average for the nine golfers other than Rahm is Memorial $696K, Arnold Palmer $694K, Masters $686K, Genesis $642K, Players $632K, U.S. Open $573K, PGA Championship $486K. All nine are worth more at Genesis, Arnold Palmer and Memorial than at the U.S. Open, despite its bigger first prize. Likely reason: smaller fields.
- **Where a star goes matters less than using him at a big event.** Re-planning these seven events, moving McIlroy to any of them costs $40K or less. Scheffler costs $30K to $210K against the Masters. So spreading stars across entries is cheap.
- **Rahm:** only eligible at majors here, so use him at one. Best spot in this table is the U.S. Open, with Scheffler at the Masters.
- **Caveats:** their estimates, not ours; assumes everyone plays; first prizes marked as estimates; only 10 golfers and 7 events.

## 12. 2027 purses (PoolGenius, Brock Bormann, Dec 28 2026)
- **For us:** the purse list we needed, saved in `oad/purses_2027.csv`. Their total of $477.2M across 38 events adds up. First prizes are their estimates. Majors are not announced; 2026 first prizes were Masters and U.S. Open $4.5M, PGA $3.69M, Open $3.2M.
- **Shape of the season:** 13 big events before the playoffs (Players, 8 signature, 4 majors). Regular events pay about half or less: $1.6M to $1.93M to win. Nine of them are now at least $10M, so ordinary weeks are close to equal.
- **Front-loaded:** five of the 13 fall by March 18 (Pebble, Genesis, Cadillac, Players, Arnold Palmer). RickRunGood's first segment ended after the Players in 2026 (see 18); 2027 is the same: eight events, holding four of the five (see CONTESTS.md).
- **Differs from our article 11 finding:** they rank by first prize, so the U.S. Open is in the top tier. Their own planner table has nearly every golfer worth more at the signature events shown. Example: Fitzpatrick $770K at RBC Heritage, $470K at the U.S. Open.
- **Warning on their projections:** between the article 11 and 12 screenshots Fitzpatrick at Genesis went from $530K to $670K while first prize rose only 5%. The screenshots also use $4.2M and $3.78M signature first prizes, above the $4.0M and $3.6M in this article. Use our own numbers.

## 13. What's new for 2027 (PoolGenius, Jason Lisk, Dec 28 2026)
- A product tour. Repeats articles 8, 10 and 11; no new strategy.
- **American Express early look** (from their grid; before betting odds were in): Burns 10.2% popular, Cantlay 8.4%, Si Woo Kim 7.7%, Bridgeman 6.7%, Blades Brown 5.8%, Scheffler 1.0%. Nobody shown is above about 10%. Top grades go to golfers with little later value: Brown 100, Clark 99, Benjamin James 96.
- **Scheffler in their sample entries:** used at RBC Heritage, Memorial (twice) and Cadillac; none shown at a major. Fits the article 11 finding, but these look like demo entries, so weak evidence.
- **Sample standings after the Scottish Open:** 1st $22.0M, 20th and last paid $14.0M, 67th $9.6M. Pool size not shown and may be a demo. 67th to the money is about $4.4M, a bit more than one signature win.
- **What we cannot easily make ourselves:** their popularity estimates. Everything else in the tool we can attempt with Data Golf and the purse list.
- Three years in, still no results shown for the grades.

## 14. 2027 cheat sheet (PoolGenius, Brock Bormann, Dec 28 2026)
- **Most useful part:** count pick slots, not events. Before the playoffs: 13 big picks in RickRunGood, 17 in Mayo. Whether playoffs count is still to confirm.
- **Dates:** The Sentry runs Wednesday to Saturday, so picks are due earlier than usual. Affects both contests.
- **Cold streaks are normal:** in one large contest (9,200+ entries, 2025 and 2026), over three quarters of the top 1% had four or more straight events without a result above $200K.
- **Caveat:** no figure for the other 99%. Simple odds say an entry clearing $200K one week in four would have such a streak in nearly every 30-event season, so this shows streaks do not rule you out, nothing more.
- Rest repeats articles 8, 10 and 12.

## 15. Rules and scoring for beginners (PoolGenius, Brock Bormann, Dec 28 2026)
- Nothing new on strategy. Rule to pin down for both contests: when the alternate steps in if a golfer withdraws, and whether the first golfer then counts as used.
- Small payout fact for our planner: second place at the 2026 WM Phoenix paid $1.046M of a $9.6M purse (10.9%), about 60% of a win.

## 16. What actually wins (PoolGenius, Jason Lisk, Dec 28 2026)
- **For us:** the most valuable article. Real results: 9,200+ entries over two seasons of one large contest, with a case study from RickRunGood itself.
- **Big weeks decide it.** Top 1% against the middle: tournament winners 3.5 and 3.4 against 0.7; $1M+ weeks 5.4 and 6.0 against 1.8 and 2.1. Over two thirds of the top entries' money came from five events.
- **Going unpopular early did badly.** Chance of finishing in the top 1%, by first-half picks: most unpopular fifth 0.1% and 0.3%; middle 1.0% and 1.2%; most popular fifth 1.5% and 1.8%. The week's most popular golfer earned over twice as much per pick as golfers outside the top 10 in popularity.
- **RickRunGood 2026:** 5,555 entries; winner scored $25.01M; was 1,536th entering the Masters with no winners, then 18th three picks later. Winning picks were 3.0%, 10.0% and 17.6% popular. The BMW Championship was the last scored event, so that year had 15 big picks, not 13. Confirm for 2027.
- **Caveats:**
  - Top entries having more winners is partly just what the top means. At 0.7 winners on average, luck alone gives about 1 entry in 170 four or more and 1 in 30 three or more.
  - The gap between the middle and most popular groups is only a handful of entries a year. The unpopular group's poor result is the solid part, and some of those may be careless entries.
  - "None of 131 rare big winners finished in the top 1%" is weak: an average group that size would show none about a quarter of the time.
  - Top entries also had fewer zero weeks (4.0 and 4.4 against 6.0 and 6.7), so avoiding blanks is not worthless.

## 17. Six strategy tips (PoolGenius, Jason Lisk, Dec 28 2026)
- Their main guide; mostly pulls articles 7 to 16 together.
- **New:** in one pool about 10% of entries had missed a pick by halfway. Showing up every week is a small free edge.
- **New:** in 2024 and 2025 picks, most weeks nobody topped 20%, and over 30% was rare. Over 30 events entries separate on their own.
- **Changes article 6:** no set date to get aggressive. It depends on the gap to the money, big events left and golfers left.
- **Payout shape:** 2025 Masters paid $4.2M, $2.27M, $1.43M, $1.01M for first to fourth. First to third is a bigger drop than second to nothing.
- Subscribers finishing in the money: 33% over three years, by their own survey. Article 5 quoted only the better 2025 figure, 43%.

## 18. Full strategy guide, 2026 edition (PoolGenius, 38 pages)
- Mostly the same material as the articles. Out of date: the 2026 schedule, top 10 golfers and LIV list.
- **RickRunGood segments in 2026:** six, over 31 events: 9, 4, 4, 5, 4, 5. Starts Jan 15, Mar 19, Apr 16, May 21, Jun 25, Jul 23. Payouts not shown.
- **2025 RickRunGood winner** (3,700 entries): ten best picks made $22.9M, $19.0M of it from five wins. All ten were at big events. Nine of the ten were among that week's five most popular golfers; the exception was Straka at 1.2%.
- **Money gap guide, late season:** about $1M back is very live; $3M needs a win or so; $5M a win plus another strong finish; $7M or more needs several winners.
- **Numbers that do not match article 16:** for 2025 it says typical entries averaged 0.3 winners and 4.6 missed cuts; the article says 0.7 and 6.0 zero weeks. Different groups or a later recount. The direction agrees; do not lean on the exact size.

## LIV update (Jon raised it; checked from search summaries, 2027-01-02)
LIV has collapsed. Rahm, DeChambeau, Hatton and Niemann are reported on the DP World Tour for 2027. Rahm, Hatton and DeChambeau are reported out of PGA Tour events until late August 2027, which is after the last scored event, so majors only if they qualify. Koepka (already back) and Reed (2027 card) can be used in any week they play. Reports conflict in places; check each name and whether the Scottish Open, run with the DP World Tour, is open to them.
