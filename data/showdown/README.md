# Showdown: saving and grading

**Why:** DraftKings sets round 2 and 3 showdown salaries before the event, so a hot round 1 does not change the price. If the sources or the public chase it anyway, that is the edge. This folder saves what is needed to find out.

**Each round, before lock**
- `python3 data/showdown/save.py before`: DraftKings salaries, contests and payout tables, and Data Golf's showdown projections. Runs by itself the evening before (9:43pm ET, Wed to Sat) and the morning of (5:47am ET, Thu to Sun) each round, from American Express week; Jon said yes 2027-01-02. In weeks with no event it does nothing.
- Betsperts and ETR showdown files: `save.py add FILE bp 2`. Jon downloads them.

**After the round**
- The contest standings file (real ownership and every lineup): `save.py add FILE standings 2`. Only Jon can download it.

**The chase meter** (`chase.py`): how much a source's round 2 number moves for a golfer who beat his number in round 1. Right is about 0.06. Checked on made-up sources with a known answer. About 140 golfers a round is enough to spot real chasing in one event; rounds 3 and 4 have half that.

**History:** `history/salaries.jsonl`, past round-by-round salaries from DraftKings' public lists (`data/research/showdown/scan.py`). No ownership in it.

Jon's own lineups and entries stay out until lock. Standings files go in after the round.
