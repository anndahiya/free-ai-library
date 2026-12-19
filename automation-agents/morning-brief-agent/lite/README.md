# Morning Brief Agent - Lite

Paste today's calendar, your to-do list and the emails you have not answered. Get one short brief: what to do first, where meetings clash, when you can focus, and what each email wants.

No n8n, no accounts to connect, nothing to install. It works in Claude, ChatGPT or Gemini.

## Use it in 2 minutes

1. Open `prompt.txt` and copy all of it into a new chat.
2. Replace the parts in [SQUARE BRACKETS]:
   - **ABOUT ME**: your name, job, who matters most, and your working hours.
   - **TODAY IS**: the day and date.
   - **MY CALENDAR TODAY**, **MY TO-DO LIST**, **EMAILS I HAVE NOT ANSWERED**: paste each one. Rough is fine: "09:30-10:15 1:1 with Priya, Room 4" is enough. Leave a list empty if you have nothing.
3. Send. Read the result, fix what needs fixing, and you are done.

**To try it first:** type in the meetings, tasks and emails from `../sample-data/sample-day.json`.

## What you get

- **A headline** for the day in one sentence.
- **Do first**: up to three items, chosen across meetings, tasks and email.
- **Your schedule with the problems marked**: clashes (with the overlapping minutes), meetings outside your hours, invites you have not answered, and your best focus block.
- **Tasks** sorted overdue first, and **one line per email** saying what the sender wants.
- Nothing invented: if a time is missing, it says so.

## Example (shortened)

```
HEADLINE
Busy morning with a clash at 10:00 and a clear afternoon; decide between the 1:1 and the Q2 review before 10:00.

DO FIRST
- Decide between the 1:1 with Priya and the Q2 planning review, which overlap 10:00-10:15.
- Renew passport (3 days overdue) and book the May offsite flights (due today).
- Send Priya the Q1 numbers by Thursday 12:00, in your 13:30-16:30 block.

SCHEDULE
- 09:30-10:15, 1:1 with Priya, Room 4, CLASH with Q2 planning review (15 min)
- 11:00-11:30, Vendor demo (optional), Zoom, not answered yet
Best focus time: 13:30-16:30 (3 hours).
```

## Save it so you never paste the prompt again

- **Claude:** create a Project, open its instructions, and paste `prompt.txt` up to (not including) the line "MY CALENDAR TODAY:". Then each chat in that Project only needs your pasted text.
- **ChatGPT:** create a custom GPT (needs a paid plan) and paste the same part into Instructions. Or keep the prompt in a note and paste it each time.
- **Gemini:** create a Gem and paste the same part into its instructions.

Fill in the "about me" line once when you save it, and start each chat with today's day and date.

## Lite or Advanced?

- **Lite** is for today, or for now and then: you paste, you get the brief.
- **Advanced** (the n8n workflow in the folder above) fetches your Google Calendar, Gmail and tasks by itself and emails the brief at 7am every day. Clashes and free time are calculated by code there, so they are right even on a very full day.
- On a day with more than about 12 meetings, double-check the clash list in Lite, or use Advanced.

Privacy tip: only paste what you are allowed to share with an AI tool. Remove account numbers and anything confidential first.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
