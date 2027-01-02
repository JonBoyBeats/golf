# One and Done plan, 2027
One page, from the PoolGenius reading and the full 2026 RickRunGood picks. Detail: `READING_NOTES.md`, `history/README.md`, `CONTESTS.md`.

**Goal:** first place.

## Agreed with Jon (2027-01-02)
1. **Save stars for seven events:** Genesis, Players, Arnold Palmer, Masters, Memorial, U.S. Open, BMW Championship.
2. **Save list of about 10 golfers,** one or two for each of the seven. Chosen by how good he is, then course fit. Course history is not used.
3. **Every other week is played as it comes:** the best golfer who is not being saved. No season-long planning.
4. **Not too contrarian, but pick spots.**
5. **Weekly review** of the save list before the pick: who moved, who still belongs, Jon's read.
6. **No planning for segments.** Before a segment's last big event, check whether an entry is within one big win.

## Suggested, not settled
- Popularity: ignore it unless a golfer is under about 1%.
- Other eight big events: no plan, but use a strong golfer.
- Several entries: put stars at different events.
- Mayo majors: one star plus one good second golfer.

## Open
- How many entries, and in which contests (RickRunGood deadline Jan 21, Mayo Jan 27; high stakes contests possible).
- Names for the save list.
- Mayo's event list, including whether the BMW counts.
- U.S. Open as a save event. Our estimates (average for the 15 best golfers after Scheffler): BMW $472K, Genesis $460K, Palmer $456K, Memorial $453K, Players $441K, St. Jude $428K, Masters $418K, the other five signature events $405K to $415K, U.S. Open $344K, PGA $278K, The Open below the better regular events. Six of Jon's seven hold up. Uses 2026 major purses; an estimate, not results.
- Whether 2026's patterns hold in 2025 (Jon is looking for that contest's ID).
- The tool's layout: being agreed, see below.
- Outside sources that keep projected fields: look into later (Jon, 2027-01-02).
- Alternates: pick a real one every week in both contests; he plays only if the golfer withdraws before the start. The tool should have a spot for him and show the lock time.

## The tool, as Jon described it (2027-01-02, not built)
One tab, one screen. Less is more.
- Contest and entry dropdown. All entries in a contest share one save list until he splits one off.
- A row of every tournament. Key events, other big events and regular events look different. Clicking one shows the player grid for it, and a golfer can be saved there.
- Player grid: Data Golf win, top 5, top 10 and cut chances (their model, not betting odds), expected money, JBB Score, Floor, Ceiling, worth later.
- Worth later looks at every event left, not only the seven.
- Saved golfers greyed out, used golfers blacked out.
- Syncs through this repo, so it works on every device.

**What Data Golf gives:** odds for the current event only. For later events we have the 2027 schedule with courses, and ratings for 450 golfers, so those grids are our own estimate from Data Golf ratings. How far ratings move (`data/research/oad/rating_drift.py`, 2022 to 2024): correlation 0.94 after a week, 0.89 a month, 0.82 three months, 0.73 six months; of an event's top 10, about 6 are still top 10 three months later.

**Who plays what, in advance:** the Data Golf feed gives the field for the current event only. Jon wants a starting field for every event, so until the real field is posted each golfer gets Likely, Maybe or Unlikely, which Jon can change. Check on 2026 (`data/research/oad/field_guess.py`), using only what was known 8 weeks before, top 60 golfers:

| Event | Top 20 golfers played | Top 60, if he played it last year | Top 60, if he did not |
|---|---|---|---|
| Majors and Players | 100% | 89% | 74% |
| Signature | 91% | 87% | 63% |
| First two playoff events | 98% | 82% | 60% |
| Regular | 22% | 64% | 17% |

Golfers shut out of the PGA Tour (Rahm, DeChambeau and others) need their own marking. PGA Tour entries close Friday 5pm ET the week before.
