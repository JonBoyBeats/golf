# Copied lineups (2027-01-02)

**Short answer:** don't dodge copies in golf. We can tell which lineups get copied, but the ten have only about one other person on them, splitting prizes costs 1 to 2% of their payout, and every way of avoiding it gave up more than that. No rule or column added.

Marks: `PASS_MARKS.md`.

| Mark | Result |
|---|---|
| 1. Predict copies on college | **Narrow miss.** Order is right (most-copied fifth 1.30 others, least 0.03) and four of five groups are close, but one group was predicted 0.52 and came in at 0.75 |
| 2. Carry to NBA | **Pass on order** (18.1 vs 0.03). Counts are far too low there: top 5% predicted 6, real 42. So golf gets a low (college) and a high (NBA) estimate |
| 3. Worth money in golf | **Fail.** See below |

Golf, 155 slates from 2020 to 2024, flagship payout per $1 on the ten, prizes split:
- Average others on each of the ten: 0.3 to 0.6 in a 5,000-entry flagship, about 1 at 20,000, 1.4 to 1.8 at 60,000.
- Cost of splitting: about 1.34 alone against 1.32 split on one half, 0.96 against 0.95 on the other.
- Our most-copied lineups are also our best: top 10% 14.8% vs 11.3% for the least-copied quarter.
- Skipping the most-copied quarter: -0.03 [-0.17, +0.11]. Skipping half: -0.15 [-0.28, -0.01]. Ranking copied lineups lower: -0.11 [-0.20, -0.03].
- Leaving $200 or more unspent looked better on return (+0.31 [-0.13, +0.91]) but lost 2.9 points of top 10% rate, and $500 or more was clearly worse. Read as luck.

Limits: no real golf lineups, so copy counts are borrowed from basketball; a big first prize shared by several optimizer users could cost more than this. Payouts are made up. One bank draw per slate. Real golf standings would settle it.

Run: `real_copies.py` (needs the lineup file from `../dk_field/real_fields.py`), `predict.py`, `golf_copies.py`.
