# DG New Team sales dashboard (Jan 2027)

Live page: https://danielrahaley22-cmyk.github.io/dg-new-team/

**This repo is public.** It holds only code, state, first name and sales numbers.
No phones, emails, Instagram handles, notes or statuses, ever. Jan 2027 only.

## How to refresh (one step)

Tell Claude **"refresh"** (drop the new Megatix export in Downloads first, if there is one).
Claude then:

1. Reads the New Team tab of *DG Discount Code Sales* and the ONBOARDING tabs of
   *DANIEL'S PROMOTER TEAM 1* and *2* directly (no downloads needed from you).
2. Runs `refresh.py`, updates the figures, and fixes the roster (see rule below).
3. Checks the page, then replies with the new totals, anything that needs your call, and **"push?"**.
   Nothing goes live until you say yes.

## Roster rule

A code goes on the Links & codes roster once CODE CREATED = TRUE on the team's ONBOARDING tab,
whether or not they're in the chat. One entry per state for multi-state promoters.
Anyone whose STATUS is Removed comes off.

## Weekly incentives

Each week's incentive goes in `WEEK_RULES` in `index.html`. Until it's added, the page shows
"Details coming soon" but still counts the week's tickets. Weeks run Monday to Sunday
(Week 1 = w/c 19 Oct). The rules for finished one-off incentives are fixed in `index.html`.

## Doing it by hand (if Claude isn't available)

```bash
python3 refresh.py ~/Downloads/"DG Discount Code Sales - New Team.csv" \
  --onboarding ~/Downloads/"DANIEL'S PROMOTER TEAM 1 - ONBOARDING.csv" \
               ~/Downloads/"DANIEL'S PROMOTER TEAM 2 - ONBOARDING.csv"
```

Keep the CSVs in Downloads, never in this folder. Add any `ROSTER MISSING` lines to `ROSTER` in
`index.html`, check and remove any `ROSTER EXTRA` lines, then `git add -A && git commit -m "..." && git push`.
`python3 refresh.py --check` runs the privacy scan; the pre-commit hook runs it too.

## Automatic daily refresh (from the Megatix email)

`megatix_email.py` turns the daily Megatix "Order Completed Report" attachment into the export
`refresh.py` reads, using the Links & codes ROSTER for who counts. A scheduled Claude task runs it
after the email lands (~12pm Melbourne) and opens a PR for review. Keep the report CSV outside this folder.
