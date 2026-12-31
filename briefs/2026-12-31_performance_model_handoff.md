# Player performance model: handoff, 2026-12-31

For the next golf board / data chat. Read `CLAUDE.md`, `NOTES.md`, this file, then `data/research/2026-12-31_first_look.md`.
`briefs/2026-12-31_golf_board.md` came first; where they differ, this file and `NOTES.md` win.

## The job
Predict which golfers are likely to play well this week, from **Data Golf and Betsperts only**. Not inputs: salaries, ownership, fantasy projections, Vegas odds, One and Done popularity, ADP. Contests come later.
Jon wants research and testing first, not a build. Don't originate a model from scratch: use Data Golf and the Betsperts experts as the sharp starting point, then combine and tweak. It will end up as a multi-step process like CBB (Core / Piece / Fade), graded by golfer type and tier.

## Where it stands
- Jon bought Data Golf Scratch PLUS yearly. The key is in the environment as `DATAGOLF_API_KEY`; `datagolf.com` and `feeds.datagolf.com` are allowed. **No API call has been made yet.** Limit: 45 requests a minute. The key goes in the URL, so never print or save full request URLs.
- Jon's call, 2026-12-31: Data Golf files can go in this public repo. He was told their terms say personal use, no redistribution. Save what we pull under `data/datagolf/`. The API key never goes in the repo.
- Five Betsperts events are in `data/betsperts/2026`. File problems are listed in the first-look note (Cadillac adjusted is a copy of Truist's).
- Betsperts does not appear to keep past expert models, so save each week's from here on.

## What we think so far (five events, so ideas, not proof)
- The plain average of the five experts beat each single expert on average, but not every week.
- Experts sort the top and bottom of a field, barely the middle. The middle is where there's room.
- Putting stats barely tracked results; ball striking and total strokes gained did best.
- Data Golf's articles: long game predicts better than putting; recent rounds count, with older ones still used; course fit is usually small, mostly distance and accuracy; golfers with little data are pulled toward a below-average rating.

## Next, in order
1. Check the key works, and how far back round data and past predictions go.
2. Pull full-field past predictions (baseline, and with course fit) for RBC Heritage, Cadillac, Truist, PGA Championship and Byron Nelson 2026.
3. Test: do the experts add anything to Data Golf's own prediction, overall and by tier? Target: strokes gained against the field, plus made cuts and top 20s. Data Golf alone is the bar to beat.
4. Bring Jon a short backtest plan on the longer history before running anything bigger: where Data Golf is weakest by golfer type, then which stats add to it. Build on older seasons, check on newer ones, count events rather than golfers.

## Working with Jon
Not a programmer. Short plain answers, answer first, one real question at a time with a recommendation. The golf hub chat plans and reviews; send it a short note when the design is agreed or you are blocked.
