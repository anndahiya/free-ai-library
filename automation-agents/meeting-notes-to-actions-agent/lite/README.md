# Meeting Notes to Actions Agent - Lite

Paste a meeting transcript (or your rough notes) and get the decisions, the action items with owners and due dates, the open questions, and a follow-up email ready to send.

No n8n, no accounts to connect, nothing to install. It works in Claude, ChatGPT or Gemini.

## Use it in 2 minutes

1. Open `prompt.txt` and copy all of it into a new chat.
2. Replace the parts in [SQUARE BRACKETS]:
   - **WHO IS WHO** (optional): names and emails of the people in the meeting.
   - **MEETING DATE**: only needed if the transcript does not say it. It is used to turn "tomorrow" and "this Friday" into real dates.
   - **MY NAME**: signs the follow-up email.
   - **TRANSCRIPT**: paste the transcript or notes. Zoom, Teams and Meet transcripts all work.
3. Send. Read the result, fix what needs fixing, and you are done.

**To try it first:** paste `../sample-data/sample-transcript.txt` as the transcript.

## What you get

- **A summary** in two or three sentences for someone who missed the meeting.
- **An action table**: task, owner, due date, the words that were said, and an exact quote from the transcript so you can check each one.
- **Honest gaps**: "Someone should chase that" becomes UNASSIGNED, never a guess. "Maybe we should..." becomes an open question, not a task.
- **Decisions**, including which earlier decision a new one replaces.
- **A follow-up email** that matches the table, with [needs an owner] and [no date given] where something is missing.

## Example (shortened)

```
ACTIONS
| # | Task | Owner | Due date | Words used | Exact quote | Check? |
| 1 | Finish the pricing section and send the homepage to everyone | Marcus Lee | Fri 11 April 2025 | "this Friday" | "I'll finish that and send it to everyone by this Friday." | |
| 3 | Ask legal for the returns policy text | Priya Shah | Wed 9 April 2025 | "tomorrow" | "I'll do that tomorrow." | |
| 4 | Chase the photographer for the team photos | UNASSIGNED | | none | "the photographer still hasn't sent the team photos" | no owner, no deadline said |

OPEN QUESTIONS
- Whether to translate the site into Spanish (postponed until after launch).
```

## Save it so you never paste the prompt again

- **Claude:** create a Project, open its instructions, and paste `prompt.txt` up to (not including) the line "TRANSCRIPT:". Then each chat in that Project only needs your pasted text.
- **ChatGPT:** create a custom GPT (needs a paid plan) and paste the same part into Instructions. Or keep the prompt in a note and paste it each time.
- **Gemini:** create a Gem and paste the same part into its instructions.

Fill in the "about me" lines once when you save it.

## Lite or Advanced?

- **Lite** is for a few meetings a week: paste the transcript, copy the table and the email where you need them.
- **Advanced** (the n8n workflow in the folder above) watches a Google Drive folder. Every transcript dropped there is added to one tracker Sheet with a decisions log, and the follow-up lands in Gmail as a draft. Quotes and due dates are double-checked by code, and a file is never processed twice.
- Very long meetings (over about two hours of transcript) may not fit in one chat message. Paste it in two halves and ask for one combined result, or use Advanced.

Privacy tip: only paste what you are allowed to share with an AI tool. Remove account numbers and anything confidential first.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
