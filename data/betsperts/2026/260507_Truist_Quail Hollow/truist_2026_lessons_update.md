## Week 3 — Truist Championship at Quail Hollow (May 2026)

**Course profile:** Par-71, 7,583 yds, Signature Event (72 players, no cut). Driver-heavy (85.5% driver usage), long approaches (60% from 175+), fast Poa trivialis greens (13+ stimp), Bermuda/rye rough at 2". Tom Fazio design.

**Result:** Kristoffer Reitan won (114 UD pts). Hojgaard 2nd (109.5), Fowler 3rd (107), Sungjae Im 4th (100), Alex Fitzpatrick 5th (99).

**SG correlations with finish:** TOT r=0.943, T2G r=0.791, BS r=0.745, APP r=0.574, OTT r=0.531, P r=0.469, ARG r=0.210. Ball-striking dominated. Putting mattered more than at RBC (0.469 vs ~0.27 at Masters). ARG irrelevant.

**R² vs Score / vs ADP:**
- JBB: 0.032 / 0.611. BS-Combo: 0.040 / 0.667. Main: 0.037 / 0.542. Mayo: 0.012 / 0.657. Ron: 0.029 / 0.627. Noonan: 0.045 / 0.568. Andy: 0.033 / 0.577.
- Best Score predictor: L12 SG:T2G at 0.072. All models < 0.05 vs Score.

**Model accuracy (adjusted BS models):**
- Avg rank error: Andy 20.8 (best), Mayo 22.0, Noonan 22.2, Ron 22.3, Main 23.6.
- Top-20 hits: Andy 8/20, Mayo 8/20, Noonan 7/20, Ron 6/20, Main 6/20.
- Top-20 avg rank error: Andy 18.0 (best by wide margin), others 22.9-24.1.

---

### Lesson 1: Models tracking ADP, not scoring (2nd consecutive week)
**What happened:** All models scored r² > 0.54 vs Start ADP but < 0.05 vs actual Score. Same pattern as RBC. Models explain who the market thinks is good, not who scores well in a given week.
**Action:** Not a fixable model problem — this is golf's inherent single-week variance. ADP governs draft strategy regardless. The practical edge is in mid-tier diversification and late-round volume, not in trying to make models more scoring-independent.
**Transferability:** Expect Score r² < 0.05 at most Signature events with strong fields. Major-championship weeks (Masters) may produce higher Score r² due to course-specificity filtering out more of the field.

### Lesson 2: Andy's T2G-heavy model validated again
**What happened:** Andy had the best avg rank error (20.8), best top-20 hits (tied at 8), and best top-20 avg rank error (18.0) by a wide margin. His 30% SG:T2G weight directly captured the most predictive stat this week (T2G r=0.791).
**Action:** At long/difficult courses (Quail Hollow profile), Andy's model deserves elevated composite weight. The T2G-forward approach is now validated at 2 of 3 courses (Masters T2G r=0.86, Truist r=0.791).
**Transferability:** Strong signal at any course where T2G separates the field — long courses, difficult approach conditions, firm greens.

### Lesson 3: Mayo's model weakest this week
**What happened:** Mayo scored lowest Score r² of all models (0.012) despite 30% ball-striking weight. His comp-course history categories (Quail Hollow 4yr, Torrey/Bay Hill/etc.) and Par 4 efficiency (451-500 yds) didn't translate to scoring.
**Action:** No immediate composite change — Mayo's historical/trend approach is designed for longer-horizon signal. But at courses where he leans heavily on comp-course history, flag the risk that history may not predict the current week's conditions.
**Transferability:** Mayo's model likely stronger at courses with more stable year-over-year conditions (Augusta, Harbour Town) vs courses that get set up differently for different events (Quail Hollow rotates between regular Tour, PGA Championship, Presidents Cup).

### Lesson 4: ADP 30+ outperformance is base-rate driven, not structural alpha
**What happened:** 8 of 20 top finishers came from ADP 30+, but ADP 30+ comprised 58% of the field (41 of 71 players). Expected random hit rate: 11.5 in top 20. Actual: 8. Tier 5 actually underperformed the base rate.
**Action:** The "Tier 5 outperforms" narrative was overstated. What's actually happening: ADP is a weak predictor (top-ADP players underperform their implied rank, back-ADP players overperform theirs). This benefits GPP diversification but isn't a standalone Tier 5 edge. Continue mixing multiple late-round picks for leverage, but don't skip chalk at value ADP spots.
**Transferability:** At any Signature event with 35+ players bunched at ADP 35-36, the back of the board produces top-20 finishers at roughly the base rate, not above it.

### Lesson 5: Putting correlation higher at Quail Hollow than prior weeks
**What happened:** SG:P r=0.469 with finish — meaningfully higher than Masters (0.27) and RBC. Klos and Noonan both flagged this as a "difficult to gain strokes putting" course (6th toughest on Tour), which proved correct.
**Action:** At venues ranked in the top-10 for putting difficulty (Quail Hollow, TPC Sawgrass, etc.), putting separates more than usual. Still unprojectable pre-tournament, but the *variance* of putting outcomes is higher — meaning the best putters of the week gain more and the worst lose more. Expect wider model error at these courses.
**Transferability:** Bank the Rabbit Hole filter "Gain Putting: Very Difficult" as a course flag for higher-than-normal P correlation weeks.

### Lesson 6: Noonan's carry distance emphasis directionally correct
**What happened:** OTT r=0.531, and Noonan's model (15% carry distance, 5% total driving) was the best-scoring individual model at r²=0.045. At Quail Hollow's 85.5% driver usage rate, distance inputs earned their weight.
**Action:** At driver-heavy courses (80%+ driver usage), Noonan's distance-forward categories are a strength. Note for TPC Southwind, Torrey Pines South, Bay Hill.
**Transferability:** Cross-reference the Rabbit Hole "OTT Club: Driver Heavy" filter with model weight decisions.

### Lesson 7: Adjusted models produced zero rank changes this week
**What happened:** Base and adjusted Betsperts ranks were identical across all five models. Score adjustments moved (e.g., Alex Fitzpatrick Main total 37.6 → 61.2) but not enough to change ordinal position.
**Action:** The adjustment framework is working at the score level but not producing rank movement in most cases. This is fine — the adjustments are designed for edge cases (LIV blanks, tenure bias), and this field didn't have the same blank/tenure concentration as the Masters. No methodology change needed.
**Transferability:** At non-major Signature events with mostly full-data PGA Tour fields, expect minimal rank movement from adjustments. Reserve adjustment energy for major championship weeks with LIV players in the field.

---

### Rolling Player Flags (Updated through 3 tournaments)

| Player | Flag | Masters | RBC | Truist | Status |
|--------|-------|---------|-----|--------|--------|
| Fleetwood | Underperforms top-5 model rank | 2/2 underperformed | — (not in field) | Finished 6th (model avg ~10) | Tentatively resolving — first week near model level. Downgrade to watch. |
| Fitzpatrick (Matt) | Beats model rank | 2/2 beat | — | Finished 50th (model avg ~5). Big miss. | Inconclusive: 2/3 beat, 1/3 massive miss. Keep monitoring. |
| Cam Young | Elite T2G, bottom-half putting | T2G top-5, P bottom half | Won (T2G elite, P cooperated) | T2G 4th, P 54th, finished 15th | 3/3 T2G top-5. Putting is the cap. When putter works = wins. When it doesn't = mid-pack. |
| Xander | NEW | — | — | Model avg rank ~3, actual 62nd | One-week catastrophe. Note but no flag yet. Monitor next 2 weeks. |
| Ben Griffin | NEW | — | — | Noonan 13th, Andy 7th, actual 68th. T2G dead last. | One-week catastrophe. Andy ARG weight may be overvaluing. Monitor. |
| Sungjae Im | NEW | — | — | Model avg rank ~54, actual 4th. | Potential systematic undervaluation at certain profiles. Monitor. |

### Rolling Model Flags (Updated)

| Model | Flag | Status |
|-------|-------|--------|
| Andy T2G weight (30%) | Best single-model predictor | Validated 2/3 weeks (Masters, Truist). Strongest at long/difficult courses. |
| Andy Bogey Avoidance | Best pre-tourney predictor at RBC (r=0.39) | Not separately testable at Truist (rolled into T2G correlation). Elevate at Pete Dye / tight tracks. |
| Main SG:P weight (20%) | Likely too high | 3/3 weeks putting unpredictable. P weight adds noise, not signal. |
| Mayo comp-course history | Weakest model this week (r²=0.012) | May underperform at courses with variable setup conditions. Strongest at stable-history venues. |
| Noonan carry distance (15%) | Best Score r² this week (0.045) | Validated at driver-heavy course. Note for similar profiles. |

---

### Quail Hollow Course Card (for future reference)

- **Profile:** Long (7,583 yds), par-71, driver-heavy (85.5%), difficult scoring, fast Poa/Bermuda greens
- **SG hierarchy:** T2G > BS > APP > OTT > P > ARG
- **Key Rabbit Hole filters:** Southeast, Difficult scoring, Very Long, Strong field, Signature/No-Cut, Fast greens, Driver Heavy, Difficult APP, Very Difficult Putting, Difficult Par 4s
- **Model weight guidance:** Elevate Andy (T2G) and Noonan (carry distance). Mayo comp-course cats less reliable due to variable setup history.
- **Winners profile:** Ball-strikers who putt well. Distance off the tee creates scoring opps. Top finishers need T2G top-15 or elite putting to compensate.
- **Klos's closing stretch ("Green Mile"):** Holes 16-17-18 play +0.87 over par with 29.7% bogey-or-worse rate. Bogey avoidance and course management matter in the finish.
