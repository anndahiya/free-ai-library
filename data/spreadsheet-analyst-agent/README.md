# Spreadsheet Analyst Agent

Give it a CSV and a question. It checks the data for blanks, duplicates and odd values first, then answers with the calculation shown, and tells you when the data cannot answer.

**Who it is for:** Anyone who gets spreadsheet exports and needs a number they can trust, without being a data person.

## Which one is for me?

- **Lite** (`lite-prompt.txt`): one prompt you paste into any chat with your data. No setup. Good for a quick question on a small file.
- **Advanced** (the agent, `instructions.txt`): a saved assistant that runs the full check every time, reconciles every row, shows the answer under each choice, and gives you the spreadsheet formula.
- Not sure? Start with Lite. Set up the agent when you ask spreadsheet questions every week or the number goes in front of other people.

## What you get

- **The data is checked before the answer**: total rows hiding in the data, duplicates, mixed currencies, numbers stored as text, blanks, impossible dates, likely typos, and instructions hidden in cells.
- **The sum is shown and checked twice**, with a line proving every row was either counted or left out.
- **"It depends" made concrete**: when a duplicate, refund or typo changes the answer, you get the number both ways.
- **No guessing**: it says when the file cannot answer, especially for "why" questions.

**Before:** "Total March sales were 1,660.50" (copied from the file's own wrong Total row). **After:** "1,280.50 USD, plus 300.00 EUR kept separate. The file's Total row is wrong: it adds euros to dollars and counts order 2006 twice." 

## Try it in 60 seconds
1. Open a new chat in the tool where you saved the agent.
2. Attach `sample-input.csv` (or paste its text) and paste `sample-question.txt`.
3. Read **Data problems found** before the answer. The file has a duplicate, a blank, a negative, an impossible date and a suspicious price.

No setup at all? Open `lite-prompt.txt`, replace the two parts in square brackets with the question and the file's text, and paste it into any chat.
4. For a harder test use `sample-input-hard.csv` with `sample-question-hard.txt`. A good answer says: USD 1,280.50 and EUR 300.00 are reported separately and never added together, the file's own TOTAL row (1,660.50) is wrong, the duplicate of order 2006 is counted once, the N/A is left out, and "(45.00)" is read as a refund.

Your own file: save it as CSV (File, Download, Comma-separated values in Google Sheets; Save As, CSV in Excel), remove anything private, and ask a question with a period in it, for example "total sales per region for March".

## What is in this folder
- `spreadsheet-analyst-agent.md`: the agent file for Claude Code.
- `instructions.txt`: the same instructions as plain text, for a Claude Project, a ChatGPT custom GPT or a Gemini Gem.
- `lite-prompt.txt`: the Lite version. One prompt to paste into any chat, no setup.
- `sample-input.csv`: made-up practice input.
- `sample-question.txt`: the question to ask about the practice file.
- `sample-input-hard.csv` and `sample-question-hard.txt`: a second practice file with a wrong Total row, mixed currencies and numbers stored as text.

## How to install and use it

Pick the tool you already use. You only need one.

### Option 1: Claude Code (the Claude app for your terminal)
1. Copy `spreadsheet-analyst-agent.md` into the folder `~/.claude/agents/` (this makes it available in every project). On Windows that is `C:\Users\YourName\.claude\agents\`. If the folder does not exist, create it. To use it in only one project, put it in a folder called `.claude/agents/` inside that project instead.
2. Start Claude Code. Type `/agents` and check that `spreadsheet-analyst-agent` is in the list.
3. Ask for it by name, for example: `Use the spreadsheet-analyst-agent agent on the file sample-input.csv and answer the question in sample-question.txt`

### Option 2: Claude Project (claude.ai or the Claude desktop app)
1. In Claude, open Projects and create a new project (look for "Projects" in the left menu, then a "New project" or "Create project" button).
2. Open the project's instructions box (look for "Set project instructions" or "Instructions") and paste everything from `instructions.txt`. Save.
3. Start a chat inside that project and paste your input (or attach the file).

### Option 3: ChatGPT custom GPT
1. Creating your own GPT needs a paid ChatGPT plan. In ChatGPT, open Explore GPTs and choose Create (look for a "+ Create" button).
2. Switch to the Configure tab. Give it a name, then paste everything from `instructions.txt` into the Instructions box. Save it as "Only me".
3. Start a chat with your new GPT and paste your input. No paid plan? Paste `instructions.txt` at the top of a normal chat, then your input underneath.

### Option 4: Gemini Gem
1. Go to gemini.google.com and look for "Gems" (for example "Explore Gems") in the menu, then choose "New Gem".
2. Give it a name and paste everything from `instructions.txt` into the Instructions box. Save.
3. Open the Gem and paste your input.

Menus change often. If a button has a slightly different name, look for the closest one. Everything the agent needs is in the instructions text.

Privacy tip: do not paste anything you are not allowed to share with an AI tool. For practice, use `sample-input.csv` which is entirely made up.

## Worked example

**Input:** A small made-up sales file (12 rows with a duplicate, blanks, a negative number, an impossible date and a suspicious price) and the question in `sample-question.txt`.

**What the agent gives back (shortened):**

```
## Answer
Sales by region, January 2026, as the file stands: North 91.50, South 468.00, East 84.00, West unknown. Total of the known rows: 643.50. South is only large because of order 1009: if its price of 45.00 is a typo for 4.50, South is 144.00 and the total is 319.50.
Top rep: Ben, with 420.00 if order 1009's price is right. If it is a typo, Ben has 96.00 and Ana 91.50, which is too close to call.
Why sales went up in the second week: this data cannot answer that. A file shows what happened, not why.

## Calculation
North: 45 + 22.50 + 24 = 91.50
South: 60 + 48 + 360 = 468.00
East: 36 - 24 + 72 = 84.00
Check, adding order by order: 45 + 60 + 22.5 + 36 + 48 + 24 - 24 + 360 + 72 = 643.50
Rows: 9 counted + 3 left out (1006 twice, 1011) = 12 data rows

## What I left out or changed
- 1006 (both copies): units are blank, so the value is unknown, not 0. That is why West is "unknown".
- 1011: dated 2026-02-30, which is not a real date.
- 1008: "east" counted as East; the -20 units (a return) kept in.
- 1005: counted in South, but no rep is named.

## How much to trust it
Order 1009's price moves South and the total by 324.00 and decides whether Ben clearly wins. Check that first.
```

## Follow-up prompts
- "Show me the rows you left out as a table, so I can check them against my file."
- "Give the answer both ways: with refunds and without. Which would you put on a slide, and why?"
- "Write the one-sentence caption for a slide, with the condition built in."
- "Now answer the same question per month, and flag any month with fewer than 5 rows."
- "Give me the exact formula and tell me which cells to select, so I can repeat this in my own sheet."

## When it goes wrong
- **It counts the Total row.** Reply: "Exclude summary rows and compare their figure with your own total."
- **It adds two currencies.** Reply: "Never add different currencies. Report each separately, or use this rate: [rate]."
- **The numbers differ from your spreadsheet.** Reply: "Show the row-by-row sum for the region that differs, then tell me which rows you excluded."
- **It says why sales rose.** A CSV shows what happened, not why. Reply: "List what data would be needed to answer why."
- **Big file.** Chat tools can only hold so many rows. Paste a month or a sample, or use an option that can run code. If the paste is cut off, the agent says so and labels every total "for the rows I can see".

## Limits
- If your tool cannot run code, it adds up by hand and says so. Double-check big totals in your spreadsheet.
- Very large files may not fit in a chat. Paste a sample or use the Claude Code option, which can run calculations.
- It points out suspicious values but does not decide for you which are mistakes.
- A CSV tells you what happened. It rarely tells you why, and the agent says so.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
