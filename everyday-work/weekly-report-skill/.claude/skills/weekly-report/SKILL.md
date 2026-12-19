---
name: weekly-report
description: Write the Support Team weekly report for a week folder (e.g. /weekly-report week2) from its meeting notes, numbers.csv and tasks.csv, following report-format.md, and save it as <folder>/report.md.
argument-hint: <week folder, e.g. week2>
---

Write the weekly team report for the folder named in the argument (`$ARGUMENTS`, e.g. `week2`). If no folder is given, ask which one.

## Inputs
- `report-format.md` in the project root: the required section order. Follow it exactly, one page.
- `<folder>/meeting-notes.txt`, `<folder>/numbers.csv`, `<folder>/tasks.csv`. Read all three in full.
- `.claude/skills/weekly-report/example.md`: a corrected report to match for tone, length and layout.

## Steps
1. Read the format and the three files.
2. Run the sums script (do not add up by hand):
   `python3 -I .claude/skills/weekly-report/sums.py <folder>/numbers.csv [<previous folder>/numbers.csv]`
   Pass the previous week's `numbers.csv` only if that folder exists (week2 -> week1). If it doesn't, leave "Last week" and "Change" as `n/a` and say in one line that last week's figures weren't in the files. Never invent them.
3. Work out the Monday date for "week of" from the dates in `numbers.csv`.
4. Write `<folder>/report.md` in the format's section order, then tell the user what you assumed.

## Rules learned the hard way
- **Only claim what the files say.** Don't add causes, dependencies or links the notes don't state (e.g. don't say one task is "blocked" by a decision unless the notes say so). Don't add best/worst-day commentary; it was wrong once and isn't in the format.
- **Done this week = completed inside this week's dates.** Check the `Completed` column; something completed the week before (e.g. headsets, done 5 Nov) is not this week's.
- **tasks.csv is messy.** Status spellings vary (Done / done / Complete), and rows can be duplicated: count each task once.
- **Late means past due and not complete.** If the notes give a new target date, show that and mention it missed the original due date.
- **Owners:** every Done and Still open bullet names its owner. Open items also carry a due date.
- **Needs your decision:** only things the boss must decide (the notes flag them, e.g. "need boss to say yes"). Leave out anything else.
- **Next week:** at most 3 bullets, taken from the notes' "next wk" line.
- **Ambiguity:** if a date or detail is unclear in the notes (e.g. which Monday someone starts), pick the likeliest reading and flag it in your reply to the user, not in the report.
- Averages are simple daily averages; note that under the table.
- If the sums script prints a `Note:` line (blank cells skipped), say under the table which measure is missing days and how many days it covers (e.g. "rating covers 4 of 5 days"); if the notes give a reason, state it.
