# JBB Score version 1: LOCKED 2026-12-31 (Jon's go)

The whole recipe is `locked.py`. No changes after 2025 and 2026 are opened; anything new is version 2.

- **Base:** Data Golf's prediction with course history and fit.
- **JBB Score:** four pieces added with equal weight. Tee to green form (last 12 vs last 50 rounds), 3+ rounds in the last 12 adjusted for field strength, putting from 3 to 10 ft (Betsperts, last year), and time off (played last week +1, off 2 to 7 weeks -1).
- **Arrows:** strong like = top tenth of the field, like = top fifth, dislike = bottom fifth. Quiet for Data Golf's top 30 and at majors.
- **Tags, only when the score likes him:** Bomber (top fifth in distance), Volatile (top fifth in doubles), Course history (top fifth, middle half of the field). Grinder, qualifier and steady are notes, not graded.
- **Floor:** top fifth of tee to green form + time off + short putting. **Ceiling:** top fifth of 3+ rounds + distance + doubles + short putting. Can be both.

## On the years it was built on (195 events, 2020 to 2024). Expect less on new years.
| | Result | Range |
|---|---|---|
| **1. Close calls won, ranked 31+, no majors** | 52.7% | 51.7 to 53.7, above 51% every year |
| **2. Liked and tagged, extra top 20 points** (5 a week) | +3.1 | 1.2 to 5.0, up every year |
| Strong like: top 20 / made cut | +2.4 / +2.5 | both clear zero |
| Dislike: made cut | -2.3 | -3.5 to -1.0 |
| Floor read only: made cut | +0.9 | -0.5 to 2.2 |
| Ceiling read only: top 10 | +0.8 | 0.1 to 1.6 |
| Both floor and ceiling: made cut / top 10 | +3.1 / +1.3 | both clear zero |

Floor or ceiling alone is a weak read; both together is the useful one.

## Pass rule for 2025 and 2026 (up to 78 events, 71 without majors)
The five 2026 events already looked at are left out.
- **Pass:** both measures beat Data Golf, and at least one by more than luck (about 51.6% on the first, or +3.0 on the second).
- **Promising:** both beat it, neither by more than luck. Use lightly and grade weekly.
- **Fail:** either one doesn't beat it. Drop that part.

## Checks
- `locked.py` was rebuilt from scratch and matches the research code: 0.9997 on the score, 99% the same likes.
- 2025 and 2026 are closed: the script refuses without the four Betsperts files and `--jon-said-go`. While building it, the switch was triggered once by mistake; its output was discarded and the files it needs were missing, so no results were seen.
