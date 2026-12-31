# First look: Betsperts experts and Data Golf course fit (2026-12-31)

Exploratory. Five events can suggest ideas, not prove them. Score used: rank correlation with actual strokes gained (SG:TOT), 0 = no use, 1 = perfect.

## Files (data/betsperts/2026)
- **Cadillac adjusted file is a copy of the Truist adjusted file** (all five tabs identical). Not used.
- RBC: published models saved for Main only, so the adjusted versions were used for Main, Mayo, Noonan and Andy. Ron came from `RBC Heritage Results.xlsx`.
- Byron Nelson: Ron's tab is blank in the files; his numbers came from Jon's Google Sheet.
- Truist and PGA Championship results hold ranks, not strokes. Usable for ranking tests only.

## Experts against results
| Event | Golfers | Average of five | Main | Ron | Mayo | Noonan | Andy |
|---|---|---|---|---|---|---|---|
| RBC | 81 | 0.34 | 0.20 | 0.26 | 0.30 | 0.32 | 0.39 |
| Cadillac | 69 | 0.26 | 0.24 | 0.24 | 0.09 | 0.29 | 0.33 |
| Truist | 71 | 0.15 | 0.06 | 0.16 | 0.16 | 0.10 | 0.17 |
| PGA Championship | 138 | 0.37 | 0.43 | 0.38 | 0.20 | 0.33 | 0.34 |
| Byron Nelson | 133 | 0.37 | 0.39 | 0.38 | 0.35 | 0.33 | 0.17 |
| **Mean** | | **0.30** | 0.26 | 0.28 | 0.22 | 0.28 | 0.28 |

Experts agree with each other at 0.68 to 0.81.

## By tier of the five-expert average (chance of a top-quarter finish is 25%)
| Tier | Finished in the top quarter |
|---|---|
| Top 10% | 52% |
| 75th to 90th percentile | 32% |
| 50th to 75th | 25% |
| 25th to 50th | 29% |
| Bottom 25% | 11% |

## Stat families inside the models (mean over events; four or more events)
SG:BS 0.25, SG:TOT 0.22, SG:OTT 0.21, SG:APP 0.18, BoB% 0.17, Bogey avoidance 0.16, SG:ARG 0.13, Good Drive% 0.09, Scoring opps inside 15% 0.06, 201+ scoring opps 0.05, SG:P 0.04 (19 putting categories, five events).

## Data Golf course adjustments
Public preview of the predictions archive: top seven golfers per event, 2020 to 2026; 1,772 golfer-events in 295 events with both versions and a result. Top-20 chances, scored by log loss.
- Course-adjusted beat baseline in 157 of 295 events; the average gain is small and its 90% range includes zero.
- In the biggest fifth of adjustments (3.5 points or more) the direction was right: raised golfers finished top 20 6.6 points more often than baseline said (raised 5.4 on average); lowered ones 6.0 less often (lowered 5.4).
- Favorites only, so it says nothing about the middle or bottom of a field.

Data Golf's terms say personal use only, no redistribution. Jon decided on 2026-12-31 that its files can go in this repo (see NOTES.md).
