# One and Done
The One and Done tab: https://jonboybeats.github.io/golf/oad/ (linked from the DK PGA page).

**Each week**
1. `python3 oad/make_board.py` refreshes `board_data.js`. Once Data Golf posts odds for the next event it gets their win, top 5, top 10 and cut chances, the real field, JBB Score, Floor and Ceiling. Until then, and for every later event, the numbers are our estimates. Nothing runs by itself yet.
2. Review the save list, then pick a golfer and an alternate for each entry. **The page does not enter picks on Splash.**

**Files**
- `index.html` the page; `board_data.js` its numbers; `state.json` Jon's saves, picks, alternates, field tags and entry counts, written by the page (made on the first save).
- `test.js`: `node oad/test.js [data file]`, two devices against a fake GitHub. `make_board.py --test 2026_2 FILE` makes a data file with a past event standing in for live odds.
- `PLAN.md` the plan, `CONTESTS.md` the contests, `READING_NOTES.md` articles, `history/` 2026 picks, `splash_pull.py` pulls a contest from Splash.

**Sync:** each device needs a GitHub token that can write to this repo (Settings on the page), or the DFS sync token if it covers `golf`. Without one the page still shows what is synced and keeps changes on that device. Two devices merge item by item, newest wins.

**The numbers**
- Estimates: Data Golf ratings, last year's field and rank for who plays (`data/research/oad/field_guess.py`), 2026 payouts by finish. `--check`: for the 15 best golfers at each 2026 event our top 10 chance averages 24.0%, Data Golf's 22.7%; typical miss 1.7 points.
- Later: the most he should earn at any other event left where he is Likely or Maybe.
- Exp $ is always ours, including in a live week.
- Rough spots: 2027 major purses are 2026's; the Sentry uses the Farmers field and Sompo the Rocket Classic's; golfers outside Data Golf's top 500 are left out; lock times follow the pattern Splash has shown (4:00 AM Pacific, 5:00 AM in summer) and need checking there; Mayo is assumed to play the same schedule from the Sentry on.

**What each big event is worth** (our estimate, average for the 15 best golfers after Scheffler, 2026 major purses): BMW $472K, Genesis $460K, Palmer $456K, Memorial $453K, Players $441K, St. Jude $428K, Masters $418K, Truist, Travelers, Cadillac, Pebble and Heritage $405K to $415K, U.S. Open $344K, PGA $278K, The Open $242K.
