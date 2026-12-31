# Golf board / data sub chat: brief, 2026-12-31

**Goal (Jon, 12-31):** figure out how to turn the Betsperts data into a weekly model he can act on.

**Success for the first stage:** a short written design Jon has agreed to: what goes in, how it is
blended, what comes out each week, and how we will know if it works. No building before his yes.

## Read first
`CLAUDE.md`, `NOTES.md`, `briefs/2026-12-30_plan.md`. Then attach `JonBoyBeats/ops` (read only) and
read `CONVENTIONS.md` and "Who you are" in its `CLAUDE.md`; the same sharp check applies here.

## Start from
- Jon's Google Sheet "Underdog - PGA Projections" (Drive, read only). The plan covers only its MAIN tab;
  read the rest and work out how the JBB score is built and which columns are #REF!.
- Betsperts is blocked from the cloud, but its tables and models are said to export to CSV
  (unconfirmed). Ask Jon for one sample export of each kind he uses.

## Work out with Jon
1. Is his Betsperts subscription active, and which models and tables does he actually use?
2. What should the weekly output be? It feeds DK and One and Done, so likely one row per golfer.
   DK will need a DK points projection; One and Done will need win and finish chances.
3. How to blend the five Betsperts models. By the sheet's own rows they look alike and track ADP
   (0.35 to 0.45) more than score (0.096 to 0.124); sample and method were not checked. Five similar
   models may be worth little more than one.
4. The baseline to beat: betting odds. Grade by tournament, not by golfer.
5. The simplest weekly routine: what Jon uploads, when, and what he gets back before lock.

## Limits
- Work only in `data/` and `board/`. Contest strategy belongs to the other sub chats.
- No spending. Data Golf ($30 a month listed) is undecided; don't assume it.
- Save every source before lock, from week 1. First event: The American Express, 2027-01-21.
