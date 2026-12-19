# Claude Personal Assistant: Prompt Pack

The prompts and steps to turn Claude into a personal assistant that reads your inbox, checks your calendar, keeps a to-do list, plans easy dinners on busy evenings and leaves a short morning brief waiting. No code. Everything is buttons in the Claude app plus plain sentences you copy.

The examples follow a made-up person, Alex, through one busy week in December. Alex has a job, a partner called Sam and an eight-year-old called Leo. Swap in your own details.

**Who it is for:** anyone who has chatted with Claude but never connected it to their email or calendar, and wants to stay in control of what it can do.

**What you need:** the Claude app, a Gmail or Google account for the connectors, and a paid plan (Pro or higher) only for the automatic morning run in step 8. Connectors and menu names change, so use the "look for" hints.

## What is in this folder
- `README.md`: this overview and the safety setup.
- `prompts.md`: every prompt in order, with fill-in blanks and what to check in each answer.

## Step 0: decide what Claude may do alone
A connector is like handing someone the key to one room. Claude can go into Gmail or Google Calendar and nowhere else.
1. In the sidebar, open Plugins (some accounts still say Customize) > Connectors. Add Gmail, Google Calendar and Google Docs (Google Docs is separate from Google Drive and is the one that lets Claude create and edit a doc).
2. Open each connector's own page and find **Tool permissions**. Each action (read, draft, send, create, edit, delete) can be Always allow, Needs approval or Blocked.
3. Suggested setup: let Claude read and draft freely; set sending, replying and forwarding to **Blocked**; set creating, changing and deleting calendar events to **Blocked**; leave Google Docs editing on.
4. Why Blocked and not Needs approval: in Auto mode Claude can go ahead on "Needs approval" without asking. Blocked means it cannot do it at all. A stranger's email can try to give your assistant orders, and Blocked is what stops that from sending mail or changing your calendar.
5. If Claude shows an "Always allow" button, read what it is for before you tap it. It changes your setting.

## The eight steps
1. Connect and set permissions (above).
2. Ask what needs a reply, and draft one reply without sending it.
3. Review your week in the calendar and spot clashes.
4. Pull everything into one to-do list in a Google Doc.
5. Home: busy evenings, easy dinners, a grocery list minus what you already have.
6. Shopping research for something that is not groceries.
7. Join it all into a saved "morning brief" skill.
8. Run the brief on a schedule (paid plan).
The prompts for each step are in `prompts.md`.

## Check every answer
These made-up cases are in Alex's week. Look for the same kind in yours, and check Claude found them:
- A to-do buried near the bottom of a newsletter.
- A promotional email wrongly marked urgent.
- A reply that says yes to a plan on a day you are busy.
- Two things booked at the same time.
- A grocery list that includes things you already have.

## Limits
- Claude's output can be wrong. Read drafts before you send, and check prices and delivery dates on the shop's own page.
- Claude does the research and drafting. You press send, move events and pay.
- Scheduled runs happen without you. Anything that needs approval can make a run wait. Check the first morning's run under Scheduled in the sidebar.
- To stop, open a connector's page and click Disconnect.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
