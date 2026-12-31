# Our score, version 1 (2026-12-31)

Built and tested on 2020 to 2024 only, 195 events. 2025 and 2026 not opened. Each year is scored with weights learned from the other four. Ranges are 90%, counting events.
**Read this first:** the pieces were chosen on these same five years, so expect the real edge to be smaller. Only 2025 and 2026 can settle it.

**Recipe:** Data Golf's number plus a small nudge from four pieces, equal weight: tee to green form (last 12 vs 50), field-adjusted 3+ rounds (last 12), short putting (3 to 10 ft, last year), and time off (played last week +1, off 2 to 7 weeks -1, otherwise 0). Missing pieces count as average.

## Does it beat Data Golf?
| Version | Close calls won | Strokes delivered per stroke promised |
|---|---|---|
| Equal weights | **52.4%** (51.6 to 53.2), 52% or better every year | 0.89 (0.52 to 1.28) |
| One fitted set for everyone | 52.0% (51.2 to 52.8) | 0.84 (0.52 to 1.13) |
| Separate weights by tier | 51.7% (51.0 to 52.4) | 0.58 (0.33 to 0.84) |
| Halfway between | 51.9% (51.1 to 52.6) | 0.75 (0.47 to 1.05) |

Close calls: Data Golf has two golfers within 0.15 strokes and our score leans at least 0.08 one way; judged on rounds 1 and 2. Ordering the whole field did not improve (+0.0006 on 0.374). It is a tiebreaker, not a new ranking.

## Jon's cohort question
- **Different recipes by tier: no.** They did worse on years they had not seen. Too few golfers per slice.
- **Leaning on it more in some places: yes.** In 100+ golfer fields, strokes delivered per stroke promised:
  - Ranked 1 to 30: 0.36 (-0.35 to 1.01). Little there beyond Data Golf.
  - Ranked 31 and below: 1.43 (0.97 to 1.87), positive all five years; close calls 52.8% (51.9 to 53.9).
  - Gap between them 1.06 (0.30 to 1.84), so more than luck on these years.
- Jon guessed this shape before it was tested; the cutoff of 30 was set after seeing the ranks.

## The funnel: base, then score, then tags
| Group | A week | Top 20: Data Golf said / got | Extra (range) | Made cut extra |
|---|---|---|---|---|
| Liked by score (top fifth) | 29 | 21.4% / 23.4% | +1.8 (1.0 to 2.5) | +2.2 |
| Liked, no tag | 21 | 20.5% / 21.8% | +1.1 (0.3 to 1.9) | +2.3 |
| Tag, not liked | 32 | 13.6% / 13.8% | 0.0 (-0.5 to 0.5) | -0.9 |
| **Liked and tagged** | 9 | 23.6% / 27.1% | **+3.4** (1.9 to 4.9), up all 5 years | +2.0 |
| Least liked, no tag | 17 | 12.5% / 12.1% | -0.6 (-1.3 to 0.2) | -1.7 |

- Extra is after removing the average error, so it differs slightly from said and got.
- Tags here: bomber (top fifth in distance), volatile (top fifth in doubles), course history (top fifth, middle half of the field). They do nothing alone; they help when the score agrees.
- Bomber alone was -0.9 points in both 2023 and 2024. Volatile alone was +1.3 (0.7 to 2.0). Grinder and steady were not tested here.
- "Played last week" is already in the score, so qualifier does not count again as a tag.

Files: `score.py`, `lean_and_examples.py` and their outputs.
