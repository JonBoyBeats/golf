# Round 7: result levels and tournament types (2026-12-31)

Jon's two ideas. 2020 to 2024 only, 195 events. 2025 and 2026 not opened. Ranges are 90%, counting events. Labels are proposals; Jon decides.

## 1. Which stats beat Data Golf at every level? (`levels.py`)
Percent better than Data Golf's own chance, per step. Bold means the range clears zero. "Up every level" also needs the same sign at all five.

| Stat | Made cut | Top 30 | Top 20 | Top 10 | Top 5 | Reads as |
|---|---|---|---|---|---|---|
| Our score | **+3.0** | **+4.3** | **+5.4** | **+5.4** | +5.3 | Both |
| More double bogeys | **+1.8** | **+4.4** | **+7.1** | **+9.1** | +4.9 | Ceiling |
| Driving distance | +0.2 | **+2.9** | **+4.3** | **+5.4** | **+7.5** | Ceiling |
| 3+ rounds, last 12 | **+1.3** | +2.1 | **+3.6** | +5.5 | **+7.4** | Ceiling |
| Short putting | **+1.6** | **+3.2** | **+3.7** | **+4.5** | +0.3 | Both, not top 5 |
| Tee to green form | **+2.0** | **+2.6** | **+3.4** | +2.3 | +1.1 | Floor |
| Played last week | **+3.3** | **+3.6** | +3.2 | +1.6 | +6.8 | Floor |
| Course history | +0.7 | +1.5 | **+5.2** | +4.7 | -1.0 | Mixed |
| Good drive % | -1.1 | **-2.6** | **-3.4** | **-4.8** | -2.4 | Wrong way at every level |

Also same sign at every level but weaker: fewer 3-putts, short grass scrambling (both up). Not consistent: birdie rate, great shots, poor shots, putts 25+ ft, chances inside 15 ft.
- **Luck check:** shuffled, meaningless stats point the same way at all five levels 32% of the time, because the levels overlap. Same way and clear at three or more levels: 4%. So agreement alone proves little; agreement plus clear ranges is the useful signal.
- Most of these stats were picked on these same years.

## 2. Do pieces matter more at some tournaments? (`events.py`, `course_types.py`)
Eight stats across six splits: majors, hard vs easy, strong vs weak fields, long vs short, technical vs open, penalty-heavy vs clean. Labels use earlier years only.
- **14 of 120 gaps cleared zero; luck alone gives about 12.** So separate weights by tournament type are not supported.
- **One pattern does hang together:** our score adds less at tough setups. Strokes a round per step: majors 0.01 vs 0.07 elsewhere, hard 0.03 vs easy 0.10, long 0.06 vs short 0.13, technical 0.04 vs open 0.11. At majors it was -0.8 top 20 points. Those groups overlap, so this is one finding, not four.
- **Watch:** course history at long courses, +2.1 top 20 points vs -0.1 at short ones.
- Technical means hard-to-hit fairways and greens on a short course (RBC Heritage, Colonial).

## 3. Does course history repeat more at some courses?
2017 to 2024, before Data Golf's adjustment. Share of a golfer's earlier edge at a course that shows up on the next visit:
- Masters 0.17 (+/-0.17), fourth of 26 courses, against an average of 0.05 (+/-0.03). Puerto Rico 0.40, Sony 0.27 and Honda 0.19 were higher.
- Differences between courses could be luck (about 9% of the time), so Jon's Masters read is plausible, not proven. Only five Masters are in the 2020 to 2024 window.
- Data Golf's history-and-fit number already includes course history.
