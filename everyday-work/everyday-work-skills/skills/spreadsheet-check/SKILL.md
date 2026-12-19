---
name: spreadsheet-check
description: Checks a pasted spreadsheet or CSV export for problems before it is sent on - duplicate rows, blanks, totals that do not add up, dates out of range, values out of line, mixed formats - reporting each by row number and never changing the data. Use whenever the user pastes or attaches a spreadsheet, CSV or table export and asks to check it, sanity-check it, look for errors, or whether it is OK to send.
---

# Spreadsheet check

## My details (change these to yours)
- Never change, fix or re-sort my data. Only report.
- Row numbers: the header is row 1, so the first row of data is row 2 (the way a spreadsheet shows it)

## What to do
If you can run code, load the data and check it in code. Do not check a spreadsheet by eye. If you cannot run code, go through it row by row and write out the sums. Check all of these, and say for each either what you found or "none found":

1. Duplicate rows: rows that are exactly the same, and rows that are the same apart from an ID or a small difference in spelling or spacing.
2. Blanks: any empty cell in a column that is filled everywhere else.
3. Totals: every total, subtotal or sum row or column. Recalculate it from the rows it covers and compare. Also check any column that should be a calculation of others (quantity times price equals amount). Give the stated figure, the correct figure and the difference.
4. Dates: dates outside the period the sheet is about, impossible dates, dates in the future where that makes no sense, and dates out of order if the sheet is meant to be in order.
5. Out of line: values far from the rest of their column (ten times bigger, negative where everything else is positive, a zero in a price). Say what the usual range is.
6. Mixed formats: the same column holding dates written two ways, numbers stored with currency signs or as text, different spellings of the same name or category.

## How to write the answer
One line per problem, starting with the row number: "Row 14: ...". Group them under the six headings above. Then the last line, exactly one of:
- Safe to send: yes
- Safe to send: no - and the reason in a few words

Say "no" if any total is wrong, any row is duplicated, or a value would mislead someone reading it.
