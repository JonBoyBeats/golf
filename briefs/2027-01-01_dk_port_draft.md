# DraftKings golf: porting the college and NBA process (DRAFT, not agreed, nothing built)

Read on 2027-01-01: `br_rankings` (`dk.html`, `dk_sim.js`, `analysis/cbb/dk`), `ops` notes to 2026-12-31, and the DK salary chat's own review (12-31). Copy the NBA version: same page and steps, but projections come from outside files, as golf's will.

| Step today | Golf | Why |
|---|---|---|
| 1. Load projections | Keep: Data Golf, Betsperts, ETR. Use their average until graded | No evidence yet which is best |
| 2. Minutes sheet | Replace with the golf Board: Data Golf, JBB, Floor, Ceiling, tags | It is where Jon forms his view; nothing like minutes exists |
| 3. Ownership and field | Simplify: outside ownership first, no field model of our own yet | Needs graded golf slates to fit |
| 4. Tag core / piece / fade | Keep, the heart of it. Own, Nat (share the optimizer gives with no tags) and Worth (points he is worth to a lineup) carry over | Matches how Jon wants to play golf |
| 5. Bank | Keep, much simpler: 6 golfers, $50,000, no positions or team rules | |
| 6. Cut | Skip at first | Ranks by a simulation golf does not have yet |
| 7. Fill | Keep A-list plus spread | 22-build replay: all fill options within noise, so take the simple one |
| 8. Late swap | Drop; replace with a withdrawal check before lock | DraftKings has it off for golf |
| 9. Save and grade | Keep, from week 1 | |

Starting tag rules from college: core 60%+ (Jon said 50%+ for golf), piece 10% or 20%+ capped at 40%, fade zero, untagged capped at 40%.

## What is different in golf (our DraftKings history, 232 full-field cut events)
- 51% make the cut. They average 77 points; those who miss average 26. Golfers weighted by ownership make it 67% of the time, so all six get through about 11% of the time and five or more about 38% (treating golfers as independent).
- A core golfer who misses the cut hurts half or more of the entries at once. Five cores at 67% each all make it about 13% of the time.
- No stacks. Golfers are close to independent apart from tee-time wave and weather.
- About 45 slates a year against one or more a day, so grading takes far longer.

## Lessons to bring over
- College is at -17% return over 49 graded slates, and most late-December changes are ungraded. This ports a workflow, not a proven edge.
- Luck-removed study: mains, 1,000+ entry fields, 20+ entries and low fees paid best; top-heavy flagships were where the money went.
- The simulation reads our own lineups' chances too high (17% said, 10% got, early top-10%). Don't size from simulated odds.
- Design agreed first, then build; no changes on a live slate.

## Order (proposed)
1. By 01-21: load files, tagging board, build and fill, withdrawal check, export, save everything.
2. After about 5 slates: which projection is best; ownership misses.
3. Later: golf simulation from Data Golf's odds, then a cut step and wave edges.

Open with Jon: weekly budget and contests (the DK salary chat suggested $50: 10 entries at $5). One chat should own the build.
