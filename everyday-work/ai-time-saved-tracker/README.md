# AI Time-Saved Tracker

**What you get:** a log for the tasks you do with AI, a dashboard that adds up the hours it saved, and a paste-ready paragraph for your manager or your review, with the honest caveats built in.

**Before:** "AI saves me loads of time", and no answer when someone asks "how much?"
**After:** "2.1 hours saved over 9 tasks, counting only results good enough to use", and a log that backs it up.

## Which one is for me?

- **Lite (`ai-time-saved-tracker.csv`):** eight plain columns. Open it in anything, type one row per task, and paste it into an AI once a month with the prompt below. Pick this if you want to start in one minute or you do not use Excel or Google Sheets.
- **Advanced (`ai-time-saved-tracker.xlsx`):** the full workbook. A dashboard, weekly totals, charts and a status update that writes itself. Pick this if you report to someone regularly.
- Not sure? Start with Lite. You can copy your rows into the Advanced file later: columns A to F line up, and the quality score goes in column H.

## Lite: the plain log

1. Open `ai-time-saved-tracker.csv` in Excel, Google Sheets, Numbers or a text editor. Delete the nine example rows.
2. **Before** each AI task, type the date, the task, the type, the tool and your honest guess of the minutes it would take you alone.
3. **After**, type the real minutes (including checking and fixing) and a quality score: 1 = unusable, 3 = fine after edits, 5 = could use as is.
4. When you need the numbers, paste the whole file under this prompt in Claude, ChatGPT or Gemini:

```
Below is my AI time log. Write an honest summary I can send to my manager.

Rules:
- Use only numbers you can work out from the log. Show the sum behind every total in a short "Working" list at the end, so I can check it.
- "Saved" = minutes without AI minus minutes with AI. A task that took longer with AI counts as a loss and stays in the total.
- Give two totals: all tasks, and "quality-checked" (savings count only where quality is 3 or more; losses always count).
- A row with a missing time or missing quality score: leave it out of the totals and list it under "Rows I could not use".
- If a number looks like a typing mistake (for example 500 minutes for an email), do not correct it. Flag it and give the totals with and without that row.
- Do not turn minutes into money, a percentage of my job, or a yearly forecast.

Write:
1. Three sentences for my manager: tasks logged, hours saved, quality-checked hours saved.
2. The task types where AI helped most and least, with numbers. Say "too few tasks to tell" for any type with fewer than three.
3. One line on how the times were measured (my own estimates written before each task; with-AI times include checking).
4. Working, and Rows I could not use.

Under 200 words before the Working list.

My log:
[paste here]
```

## Advanced: the workbook

Open `ai-time-saved-tracker.xlsx` in Excel, or upload it to Google Drive and open it with Google Sheets.

| Tab | What it does |
|---|---|
| **Dashboard** | Opens first. Hours saved, quality-checked hours, share of time saved, your latest week against the one before, which task types and tools pay off, two charts. Type your hourly rate to see what the time is worth. |
| **Log** | One row per task. Yellow cells are yours; grey cells work themselves out. Lists and checks stop typing mistakes. |
| **Weekly** | 13 weeks of totals. Starts at your first logged week and rolls forward by itself. |
| **Status update** | Writes your update line by line, plus the whole paragraph in one cell to copy. |
| **How to use** | The steps, on one screen. |

**Start in two minutes**

1. On the **Log** tab, select the yellow cells of the nine example rows (A2 to H10, then L2 to L10) and press Delete. Leave the grey cells.
2. Before your next AI task, fill in Date, Task, Type, Tool and **Minutes without AI**.
3. After it, fill in **Minutes with AI**, **Rounds** and **Quality**.
4. Once a week, open **Status update** and copy the paragraph. Add a sentence in the yellow cell about what you did with the time you got back: it is the line managers care about most.

**What the colours tell you**

- Pink: the row is missing something, so it is not counted yet.
- Red: the task took longer with AI.
- Amber: quality 1 or 2, so the saving is not counted in the quality-checked number.

**Example (the made-up rows in the file):** nine tasks over two weeks. All tasks: 2.3 hours saved. Quality-checked: 2.1 hours, because the job advert rated 2 does not count and the spreadsheet clean-up that took 10 minutes longer does. The status update reads: "Week of 14 Dec 2026: I used AI on 5 tasks. I estimate the same work would have taken 2.8 hours on my own. With AI it took 1.9 hours including checking, a difference of 0.9 hours."

## What "quality-checked" means

A saving only counts if the result was good enough to use (rated 3 or better). A task that took longer with AI always counts against you. It is the smaller number, and it is the one that holds up when someone asks how you got it.

## Estimating "minutes without AI" honestly

This number is the weak point, so treat it with care.

- Write it before you start, from how long the same task took you last time.
- When unsure, pick the lower number. A small saving that holds up beats a big one nobody believes.
- Do not log tasks you would never have done without AI. Mention them in Notes instead.

## When it goes wrong

- **A grey cell shows nothing.** The row is missing a date or one of the two times. Look for pink cells.
- **"The value doesn't match the data validation"** (or a similar message). You typed text where a number or date belongs, or a quality score outside 1 to 5.
- **You typed over a grey cell.** Copy the same cell from the row above and paste it back.
- **Dates look like numbers.** Select column A, then Format, Number, Date.
- **Google Sheets shows no charts.** Select the Weekly table, then Insert, Chart.
- **Wrong week in the status update.** Type any date from the week you want in the yellow cell on that tab.
- **You forgot to log for days.** Log what you remember and write "approx." in Notes. Do not rebuild a whole week from guesswork.

## Limits

- It only measures what you log, and "minutes without AI" is your own estimate.
- The quality score is your judgement.
- Weeks start on Monday. The Log holds 500 tasks.
- The Dashboard gives a tool its own row only for the five names in the list; other tools still count in the totals.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
