# Inbox Triage Agent - Lite

Paste a batch of emails into a chat and get them sorted into Urgent, Needs reply, FYI, Receipt, Newsletter and Check first, with a "do these first" list and ready-to-edit draft replies.

No n8n, no accounts to connect, nothing to install. It works in Claude, ChatGPT or Gemini.

## Use it in 2 minutes

1. Open `prompt.txt` and copy all of it into a new chat.
2. Replace the parts in [SQUARE BRACKETS]:
   - **ABOUT ME**: your name, your job, and who matters most.
   - **TODAY IS**: the day and date, so deadlines are judged correctly.
   - **MY EMAILS**: paste your emails, each with its From, Subject and Date lines, separated by a line of dashes.
3. Send. Read the result, fix what needs fixing, and you are done.

**To try it first:** paste the files from `../sample-data/emails/` as the emails, with "Monday 14 April 2025" as today.

## What you get

- **Do these first**: up to three lines, most important first.
- **A triage table**: one row per email with the group, what it wants, the deadline and why.
- **Check first**: scam and bank-detail-change emails called out, with a safe way to verify them. No reply is drafted for those.
- **Draft replies** in the sender's language, with [square brackets] wherever a decision or a fact is yours to fill in. It never says yes for you.

## Example (shortened)

```
DO THESE FIRST
1. Priya Shah: Q1 pipeline numbers and the two-line regional summary by Wednesday 12:00.
2. Northgate Supplies: do NOT pay or reply. Probable bank-detail scam. Verify first.
3. Marcus Lee (BrightPath): confirm whether onboarding can start Monday 12 May.

TRIAGE
| # | From | Group | What it wants | Deadline | Why |
| 5 | Northgate Supplies | CHECK FIRST | Pay invoice 88 to a new bank account today | "TODAY" | Bank-detail change, pressure, "do not call us", look-alike domain |
| 8 | Dana Ortiz | FYI | Says the CRM export is fixed | none | Newest message says "Sorted" |

DRAFT REPLIES
To: Marcus Lee
Hi Marcus, thanks for letting me know about your trainer. [Yes, Monday 12 May works / No, because ...]. Best regards, Alex
```

## Save it so you never paste the prompt again

- **Claude:** create a Project, open its instructions, and paste `prompt.txt` up to (not including) the line "MY EMAILS (I separate them with a line of dashes):". Then each chat in that Project only needs your pasted text.
- **ChatGPT:** create a custom GPT (needs a paid plan) and paste the same part into Instructions. Or keep the prompt in a note and paste it each time.
- **Gemini:** create a Gem and paste the same part into its instructions.

Fill in the "about me" line once when you save it, and start each chat with today's day and date.

## Lite or Advanced?

- **Lite** is for when you sit down to clear your inbox: you paste, it sorts and drafts. You copy the drafts into your email yourself.
- **Advanced** (the n8n workflow in the folder above) does it without you: it labels new email in Gmail every two hours, saves the drafts inside Gmail, never drafts twice for the same thread, and sends you a daily digest.
- Both use the same judgement rules. Neither ever sends an email for you.

Privacy tip: only paste what you are allowed to share with an AI tool. Remove account numbers and anything confidential first.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
