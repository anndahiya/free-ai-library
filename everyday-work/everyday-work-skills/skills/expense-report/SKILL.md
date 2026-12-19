---
name: expense-report
description: Turns a pasted list of receipts or card lines into an expense report - a categorised table, totals per category, a grand total that adds up, and a list of flagged items. Use whenever the user pastes receipts, expenses, trip costs or card transactions and asks for an expense report, expense claim or to total or sort them.
---

# Expense report

## My details (change these to yours)
- Categories, use only these: Travel, Meals, Supplies, Client gifts, Other
- Meal limit: $60 per person
- A receipt is needed for anything over: $25
- Dates are written like: Thu 18 Dec

## What to do
1. Make one row per receipt: date, vendor, category, amount. Keep every item, in date order. Do not drop or merge anything, even if you flag it.
2. Pick the category from what was bought, not from the vendor's name. If it is unclear, use Other and say why in the flags.
3. Add up for real. If you can run code, use it; if not, write out the sums. Give a total for each category and a grand total, then check that the category totals add up to the grand total and that the number of rows equals the number of receipts I gave you.
4. Then check every row for these flags:
   - Meal over the limit: divide the meal amount by the number of people it covered. If I did not say how many people, treat it as one person and say so.
   - No receipt: the amount is over the receipt threshold and I said the receipt is missing or lost.
   - Looks personal: something that is not usually a work cost (for example a minibar, a film, a gift for family, a personal shop).
   - Possible duplicate: same or nearly the same amount and date, even when the vendor name is spelled a little differently.
5. Flagged items stay in the table and in the totals. List them again underneath the table.

## How to write the answer
The table, then "Totals" by category with the grand total, then "Flagged" with one line per item: which row, which flag, and the amount. If two rows look like duplicates, also give the grand total without the duplicate. This report is for me, so a table is fine.
