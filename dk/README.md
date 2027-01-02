# DK PGA board

The DraftKings golf board: the college board's look and steps (`br_rankings/dk.html`), running the locked golf process (`data/research/dk_exam/LOCKED.md`). Open `index.html`; nothing to install, everything runs in the browser.

**Each week**
1. `python3 dk/make_slate.py --live` puts the event on the board: Data Golf, JBB Score, Floor, Ceiling, tags. Not run for a live event yet.
2. Load source files: DraftKings entries file (salaries, IDs, contests), Betsperts, Data Golf, ETR. Any order. Settings shows which columns were used.
3. Tag golfers C, P, F or X, press COST if wanted, then BANK, CUT, FILL, Export DK entries.
4. Save build before lock. It holds the calls and their reasons, for grading. Do not put it in this repo until lock.

**Showdown** is its own slate in the same dropdown, same steps. `python3 dk/make_showdown.py --live 2` adds a round from what `data/showdown/save.py` stored (not run on a live event yet); `--past` makes an example.
- One round, no cut: lineups rank by projection alone, the sim plays one round, and the bank's settings are scaled to one-round points. Field, fill, tags, COST and export are unchanged.
- Chase: each loaded source is measured against how much of this week's play really lasts. If it clearly chases, the extra is taken out of our projection; the field's guessed ownership keeps it. Settings can turn this off.
- Columns Tee, Pos, Wk and Drv replace Cut, JBB, Flr and Ceil. HOT and cold mark the extremes.
- A DraftKings file opens the slate whose prices it matches.
- The market pull for one round was fit on 2020 and 2021 prices. Guessed ownership is rough; real ownership in a source replaces it.

**Files:** `engine.js` the maths (in a worker), `board.js` the page, `make_slate.py` the weekly data, `slates/slates.js` the slates, `test.js` and `test_showdown.js` the end-to-end tests (`node dk/test.js`).

**Same as college:** theme, top bar, Bank / Cut / Fill / Swap, Settings, COST with Nat and Worth, tags, Fill settings, entries file in and out, Save and Load build.

**Different, on purpose**
- F is new: light, 20% at most. X is none. A core is held to 40 to 50% of the ten, not 60%.
- The cut ranks by projection and six of six, averaged, not cash %. The sim's odds are shown beside it.
- Swap is for a withdrawal before lock. There is no late swap after the start.
- Team buttons became price buttons. Worth compares one best lineup with and without him, not the best 50.

**Checked:** on the 155 slates from 2020 to 2024 the browser engine gives the Python results: kept lineups top 10% 12.7% vs 12.6%; the week's money 12.7% vs 12.8% (two fresh draws each).

**Not done or not proven**
- The real Betsperts, Data Golf and ETR files have not been seen. Columns are found by name and may need a fix.
- The market pull was fit on Data Golf's odds alone; with three sources it may be too strong.
- The three-round cut and no-cut settings run but have no backtest.
- Copied lineups are not estimated. Sync between devices is not built; work is kept in one browser.
- The +6 points a core gets comes from the value-of-calls test, not from graded calls.
