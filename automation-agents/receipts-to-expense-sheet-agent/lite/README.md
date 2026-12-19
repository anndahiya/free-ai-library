# Receipts to Expense Sheet Agent - Lite

Paste a batch of receipts, invoices or payment emails into a chat and get clean spreadsheet rows: date, vendor, amount, currency, category, with duplicates, refunds and missing amounts flagged, and totals per currency.

No n8n, no accounts to connect, nothing to install. It works in Claude, ChatGPT or Gemini.

## Use it in 2 minutes

1. Open `prompt.txt` and copy all of it into a new chat.
2. Replace the parts in [SQUARE BRACKETS]:
   - **MY HOME CURRENCY**: for example USD. Anything else is flagged as foreign.
   - **MY CATEGORIES**: your own list, or keep the example.
   - **MY RECEIPTS**: paste the text of each receipt or email, separated by a line of dashes. Copy and paste from the email is fine, layout does not matter.
3. Send. Read the result, fix what needs fixing, and you are done.

**To try it first:** paste the files from `../sample-data/receipts/` as the receipts, with USD as the home currency.

## What you get

- **Rows you can paste into a spreadsheet**: one per receipt, in a fixed column order. In Google Sheets, paste, then choose Data, Split text to columns.
- **Flags** on anything doubtful: `missing_amount`, `missing_date`, `check_date`, `foreign_currency`, `refund`, `duplicate_of_#N`, `unsure`.
- **Promotions and reminders recognised** as not receipts and marked Skipped, so a "your plan renews soon" email is not counted as spending.
- **Totals per currency and per category**, added twice to check, with duplicates left out. Currencies are never mixed or converted.
- **A "check these" list** telling you exactly what to look at.

## Example (shortened)

```
ROWS
item,date,vendor,description,amount,currency,category,payment_method,invoice_number,tax_amount,flags,status
1,2025-03-03,Cloudbox,Team storage monthly plan,24.00,USD,Software,Visa ending 4242,CB-10443,2.00,,OK
2,2025-03-03,Cloudbox,Copy of invoice CB-10443,24.00,USD,Software,,CB-10443,,duplicate_of_#1,Needs review
5,2025-03-10,PrintPro Services,Payment received for order PP-3390,,,Other,,,,missing_amount missing_currency,Needs review
7,2025-03-13,OfficeMart,Refund keyboard order OM-88213,-59.99,USD,Office,Visa ending 4242,,,refund,Needs review

TOTALS
USD: 24.00 + 38.40 - 59.99 = 2.41 (check: -59.99 + 38.40 + 24.00 = 2.41)
EUR: 59.99    GBP: 214.50
```

## Save it so you never paste the prompt again

- **Claude:** create a Project, open its instructions, and paste `prompt.txt` up to (not including) the line "MY RECEIPTS (I separate them with a line of dashes):". Then each chat in that Project only needs your pasted text.
- **ChatGPT:** create a custom GPT (needs a paid plan) and paste the same part into Instructions. Or keep the prompt in a note and paste it each time.
- **Gemini:** create a Gem and paste the same part into its instructions.

Fill in the "about me" lines once when you save it.

## Lite or Advanced?

- **Lite** is for a batch now and then: month end, tax time, a trip. You paste, it makes the rows.
- **Advanced** (the n8n workflow in the folder above) watches Gmail every day, fills a Google Sheet by itself, never logs the same email twice, reads PDF attachments, and emails you a monthly summary. There the totals are added up by code, and code checks that each amount is really written in the email.
- In Lite the AI does the adding. It shows its sums so you can check them. For more than about 30 receipts at once, paste them in batches.
- PDF or photo receipts: attach them to the chat if your tool reads files, or copy the text out first.

Privacy tip: only paste what you are allowed to share with an AI tool. Remove account numbers and anything confidential first.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
