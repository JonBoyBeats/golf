# Weekly golf sheet

`build_sheet.py` makes one Excel file per event in `board/sheets/`. It opens in Google Sheets with the colors.
- **Board tab:** golfer, Data Golf, JBB Score, Floor, Ceiling, Tags. Green is good in all four number columns. Blank JBB means no opinion.
- **Details tab:** ranks, odds, what is behind each score, and why a JBB is blank.
- **How to read tab:** the tested rules of thumb.

Each event week, once Data Golf posts its predictions (usually early in the week) and the field is set:
1. `python3 board/build_sheet.py --live` (refreshes round history, then builds). It stops if Data Golf is still showing last week.
2. Rebuild if golfers withdraw.
3. Save Betsperts, Data Golf and ETR projections before lock. ETR stays out of this public repo unless Jon says otherwise.

**Needed before The American Express (2027-01-21):** Betsperts Off the Tee and Putting Ranges for calendar 2026, in `data/betsperts/views/2026_full_year/` as `off_the_tee_PGA.csv` and `putting_ranges_PGA.csv`.
Example: `sheets/2026-11-22_The_RSM_Classic.xlsx`, built only from what was known beforehand. The recipe is version 1, locked in `data/research/score_v1`.
