# Receipts to Expense Sheet Agent

An n8n workflow that finds receipts and invoices in your Gmail, reads each one with AI, and adds a clean row to a Google Sheet: **vendor, date, amount, currency, category**. It flags duplicates and missing amounts, and emails you a **monthly summary** on the 1st.

## Which one is for me?

- **Lite** (`lite/`): no n8n. Paste a batch of receipts into Claude, ChatGPT or Gemini and get rows you can paste straight into a spreadsheet. Best for a shoebox of receipts once a month or at tax time.
- **Advanced** (this page): the n8n workflow. It watches Gmail every day, fills the Sheet by itself and emails a monthly summary.
- Not sure? If you get fewer than about 20 receipts a month, Lite is enough.

## What you get

- **One clean row per receipt**: date, vendor, amount, currency, category, tax, invoice number, payment method, and a link back to the email.
- **Amounts you can trust.** Code checks that the amount the AI read is actually written in the email or PDF. If not, the row is flagged.
- **Duplicates caught**, including a resent invoice with a different subject line, and left out of the totals.
- **Refunds as negative numbers**, foreign currencies kept separate and never converted.
- **Nothing logged twice.** Every row remembers its email, so running the workflow again is safe.
- **A monthly summary email** with totals added up by code, and a short list of rows to double-check.

## Before and after

**Before:** at tax time you search "receipt" in Gmail, open 140 emails, and type numbers into a spreadsheet.

**After:** rows like these appear by themselves.

| date | vendor | amount | currency | category | flags | status |
|---|---|---|---|---|---|---|
| 2025-03-03 | Cloudbox | 24.00 | USD | Software | | OK |
| 2025-03-03 | Cloudbox | 24.00 | USD | Software | duplicate_of:... | Needs review |
| 2025-03-05 | Cafe Verde | 38.40 | USD | Meals | | OK |
| 2025-03-07 | Riverside Hotel | 214.50 | GBP | Travel | foreign_currency | Needs review |
| 2025-03-10 | PrintPro Services | | | Other | missing_amount | Needs review |
| 2025-03-13 | OfficeMart | -59.99 | USD | Office | refund | Needs review |
| 2025-03-14 | PixelWorks | 59.99 | EUR | Software | foreign_currency | Needs review |

A "50% off printer paper" promotion is recognised as not a receipt and marked Skipped. On the 1st you get an email with last month's totals per currency and category, and a list of the rows to double-check, each with a link to the original email.

## What you need

- **n8n**: n8n Cloud (easiest, from about $20 a month, with a free trial) or self-hosted n8n (free software, you run it yourself). Use a recent version of n8n (2025 or newer).
- **A Google account** (the one that owns the Gmail, Sheets or Drive you want to automate).
- **An Anthropic API key** (pay as you go; see cost below). Prefer OpenAI? Use the ready-made `workflow-openai.json` instead (see "Use OpenAI instead of Claude").
- **Rough monthly cost**: about $3 to $10 for the AI if you get 30 to 100 receipts a month (about a cent each). n8n Cloud is the main cost; self-hosting is free. Prices change, so check the current price pages.
- A Google Sheet for the expenses. Gmail only needs to be **read**; this workflow never changes your mail.

## Setup, step by step

### 1. Make the Sheet
Create a Google Sheet. Name the first tab **Expenses**. In row 1 put the headers from `sample-data/expense-sheet-template.csv` exactly (or File, Import that file): `message_id, date, vendor, description, amount, currency, category, payment_method, invoice_number, tax_amount, flags, confidence, status, source_subject, source_from, source_link, logged_on`. Copy the Sheet ID (the text between `/d/` and `/edit` in the address bar). `sample-data/expense-sheet-example.csv` shows what filled rows look like.

### 2. Import
1. In n8n, click **Create workflow** (or the + button), then the **...** menu at the top right, then **Import from file**, and pick `workflow.json`.
2. The workflow opens with colored sticky notes that explain every step. Read them as you go.

### Connect Google (one time)

Every Google node (they have the Google icon) needs an account. Click one, open the **Credential** box, click **Create new credential**.

- **n8n Cloud**: click **Sign in with Google** and approve. That is all.
- **Self-hosted n8n**: you need your own Google "OAuth client" (free, about 10 minutes):
  1. Go to console.cloud.google.com, create a project.
  2. Open **APIs and Services**, then **Library**, and switch on: Gmail API and Google Sheets API.
  3. Open **OAuth consent screen**, choose External, fill the name and your email, and add your own Gmail under **Test users**. Afterwards set the status to **In production** so the connection does not expire after 7 days.
  4. Open **Credentials**, **Create credentials**, **OAuth client ID**, type **Web application**. Copy the **OAuth Redirect URL** that n8n shows in the credential window into "Authorized redirect URIs".
  5. Paste the Client ID and Client Secret into n8n and click **Sign in with Google**.

Once one Google node has an account, open the others and pick the same account from the dropdown.

### Add the AI key (one time)

1. Go to console.anthropic.com, create an account, add a few dollars of credit, and create an **API key**.
2. In n8n, open any node named **... - Claude**, open the **Credential** box, **Create new credential**, paste the key, and **Save**.
3. Open the other **... - Claude** nodes (if there are more) and choose that same credential.

Model name: the workflow uses `claude-sonnet-5-5`. If your key cannot use it, open the node and choose any Sonnet-class model from the list.

### 5. Fill in the Settings node

| Setting | What to put | Default |
|---|---|---|
| `myEmail` | Where the monthly summary is sent | you@example.com |
| `testMode` | `true` = 8 built-in sample receipts, nothing saved. `false` = your real Gmail and Sheet | true |
| `expenseSheetId`, `expenseTab` | Sheet ID and tab name | placeholder, Expenses |
| `gmailSearch` | Which emails count as receipts. Easiest: create a Gmail filter that labels receipts `receipts`. The default also searches words like receipt and invoice from the last 7 days | see node |
| `maxEmailsPerRun` | Safety cap | 30 |
| `maxBodyChars` | How much of a long email is read (the start and the end are kept, because totals are usually at the bottom) | 4000 |
| `readPdfAttachments` | `true` to also read the first PDF attached to each email. Logos and other images are ignored. Scanned PDFs (photos of paper) have no text and stay blank | false |
| `homeCurrency` | Your usual currency; anything else is flagged `foreign_currency` | USD |
| `categories` | Comma-separated list the AI must choose from | Software, Travel, Meals, ... |
| `aboutMe` | One line on your business, for context | placeholder |
| `summaryMonth` | Leave empty for "last month", or type `2025-03` to summarize a specific month | empty |

## Test it safely first

Leave `testMode` = `true`.
1. Click **Run scan now (test)**. Open **TEST RESULT: rows**. You should see: the duplicate Cloudbox invoice flagged, the hotel flagged as foreign currency, PrintPro with a blank amount and `missing_amount`, OfficeMart's refund as -59.99, the euro invoice read as 59.99 EUR, and the promotion marked Skipped.
2. Click **Run summary now (test)**. Open **TEST RESULT: summary email** to read the monthly email built from the example rows. The USD total is small (2.41) because the sample month includes a 59.99 refund.

No Gmail, no Sheet: only the AI key is needed.

## Go live

1. Set `testMode` to `false` and fill in `expenseSheetId`.
2. Click **Run scan now (test)** once. Check the Sheet.
3. Switch **Active** on. It scans every day at 6am, and the summary arrives on the 1st at 8am.

Already-logged emails are never read twice (checked by `message_id`), so running it again is always safe. To back-fill older receipts, temporarily change `newer_than:7d` in `gmailSearch` to `newer_than:90d`, raise `maxEmailsPerRun`, and run it a few times until no new rows appear.

Good to know:

- **What each flag means:** `duplicate_of` (same purchase as another row), `missing_amount`, `missing_date`, `missing_currency`, `amount_not_in_email` (the number the AI gave is not written in the email: check it), `check_date` (date in the future or very old), `check_tax` (tax larger than the total), `foreign_currency`, `refund`, `low_confidence`, `ai_parse_failed` (fill the row in by hand).
- **If the AI service is down**, nothing is written for those emails and the next run picks them up. Nothing is lost.
- **HTML-only emails** (most shop receipts) are turned into plain text before they are read.
- **A leading apostrophe** in a cell (for example `'5521`) just tells the Sheet "this is text", so invoice numbers keep their leading zeros.

## Customize the AI instructions

Open **AI extract expense** (and **AI summary note**) and edit the **System Message**. Full text and ideas: `prompts.md`.

## Use OpenAI instead of Claude

Import `workflow-openai.json` instead of `workflow.json`. It is identical, but every "... - OpenAI" node uses an OpenAI Chat Model (default `gpt-4.1`). Add your OpenAI API key to those nodes the same way. Prompts, safety and results are the same. If you already imported the Claude version, you can also swap by hand: delete a "... - Claude" node, add an **OpenAI Chat Model** node, and drag its model connector into the same AI node.

## Safety

- The workflow only **reads** Gmail and **adds rows** to your Sheet. It never edits or deletes rows, labels, or emails.
- The only email it sends is the monthly summary, to your own address.
- Totals in the summary are added up by code, not by the AI. Different currencies are never mixed or converted.
- Anything the AI is unsure about becomes a blank plus a flag, never a guess. Rows with a flag have status **Needs review**.
- Duplicates are flagged and left out of the totals, but the row stays so you can check it.
- This is a bookkeeping helper, not tax advice. Check numbers before filing anything.

## When something goes wrong

| Problem | Why it happens | Fix |
|---|---|---|
| A node shows a red "Credentials" warning | You have not picked an account for that node yet | Open the node, choose your account in the Credential box (or click Create new) |
| "The model `...` does not exist" or a 404 from the AI node | The model name in the Claude (or OpenAI) node is not available to your key | Open the "... - Claude" node and pick a model from the list your key can use |
| 401 or "invalid x-api-key" from the AI node | The Anthropic key is wrong, expired, or has no credit | Create a new key in the Anthropic console, check billing has credit, update the credential |
| "Access blocked" or "app not verified" when connecting Google | Your Google app is in Testing mode and your account is not a test user | In Google Cloud, open OAuth consent screen, add your Gmail address under Test users |
| Google connection works for a week, then stops | Apps in Testing mode expire tokens after 7 days | Set the OAuth consent screen to "In production" (fine for personal use), then reconnect |
| "Insufficient permissions" or "API has not been used in project" | The Gmail / Sheets / Drive / Calendar API is not switched on | In Google Cloud, open APIs and Services, Library, enable that API |
| Nothing happens on the schedule | The workflow is saved but not active | Switch the Active toggle (top right) on |
| "Unable to find sheet" or "Range not found" | The tab name in the Settings node does not match the tab in your Sheet | Copy the tab name exactly, including capitals and spaces |
| Rows appear in the wrong columns or extra columns appear | Sheet headers differ from the template | Use the exact headers above |
| Receipt missing from the Sheet | Gmail search did not match it, or it is older than the search window | Widen `gmailSearch`, or label it `receipts` |
| Amount is blank for a PDF-only receipt | The email body has no numbers | Set `readPdfAttachments` to `true` |
| Same email logged twice | `message_id` column was deleted or renamed | Restore the `message_id` header; the workflow uses it to remember |
| "Almost there. testMode is off, so fill in these Settings first" | Live mode is on but Settings still has placeholders | Fill in what the message lists |
| "The AI could not be reached for any email" | Wrong key, no credit, or the AI service is down | Fix the key or wait, then run again. No email was skipped |
| A row has `amount_not_in_email` | The AI returned a number that is not written in the email (or the total is only in an image) | Open the email with the link in the row and correct the amount |
| Summary says "No expenses were logged" | `summaryMonth` or the date column does not match, or dates are blank | Check the date column has real dates; leave `summaryMonth` empty for last month |
| Wrong date (day and month swapped) | An ambiguous date like 03/04/2025 | Add a line to the prompt: "My emails use DD/MM/YYYY" |

## Files

- `workflow.json` (Claude) and `workflow-openai.json` (OpenAI)
- `prompts.md` - the AI instructions and the checks the code runs on every answer
- `lite/` - the no-n8n version: one prompt to paste into Claude, ChatGPT or Gemini
- `sample-data/receipts/` - eight sample receipt emails (.txt)
- `sample-data/expense-sheet-template.csv` - the Sheet headers
- `sample-data/expense-sheet-example.csv` - example filled rows
