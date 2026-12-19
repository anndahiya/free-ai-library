# Meeting Notes to Actions Agent

Drop a meeting transcript into a Google Drive folder. This n8n workflow reads it, pulls out the **decisions, action items, owners and due dates**, adds them to a Google Sheet tracker, and saves a **follow-up email as a Gmail draft** for you to review.

## Which one is for me?

- **Lite** (`lite/`): no n8n. Paste a transcript into Claude, ChatGPT or Gemini and get the action table, the decisions and the follow-up email. Best for a few meetings a week.
- **Advanced** (this page): the n8n workflow. Every transcript dropped into a Drive folder lands in one tracker Sheet by itself, with a draft recap in Gmail.
- Not sure? Use Lite until you want one running tracker for the whole team. That is when Advanced pays off.

## What you get

- **One tracker row per action**: task, owner, owner email, due date, priority, and the exact words from the transcript it came from.
- **A decisions log**, including which earlier decision a new one replaces.
- **A follow-up email draft** to the attendees it can match, built from the same rows so it always agrees with the tracker.
- **Honest gaps.** No owner, an unclear date or a quote that cannot be found in the transcript is marked `needs_review`, never guessed.
- **Real calendar dates.** "Tomorrow", "this Friday" and "the 18th" are turned into dates by code from the meeting date.
- **No duplicates.** A file that is already in the tracker is skipped, and several files dropped at once are all processed.

## Before and after

**Before:** a 40-minute meeting, scribbled notes, and "who was doing the checkout fix again?" two days later.

**After:** a new row for each action in your tracker (meeting held on Tuesday 8 April 2025):

| task | owner | due_date | due_text | needs_review |
|---|---|---|---|---|
| Finish the pricing section and send the finished homepage to everyone | Marcus Lee | 2025-04-11 | by this Friday | |
| Test the replacement for the old payment plugin | Dana Ortiz | 2025-04-18 | by the 18th | |
| Ask legal about the returns policy | Priya Shah | 2025-04-09 | tomorrow | |
| Chase the photographer for the team photos | UNASSIGNED | | | yes: no owner |

Plus a Decisions tab ("Replace the old payment plugin"; "Stay on the current hosting plan", replaces last week's decision), and a recap email waiting in your Gmail Drafts:

> [AI draft - check names, owners and dates before you send]
> Hi all, thanks for the meeting on Tuesday 8 April. A quick recap so we are all on the same page. ...
> **Action items:**
> - Dana Ortiz: Test the replacement for the old payment plugin | Due: Fri 18 Apr
> - Marcus Lee: Finish the pricing section and send the finished homepage to everyone | Due: Fri 11 Apr
> - [needs an owner]: Chase the photographer for the team photos | Due: [no date given]

"Maybe we should translate the site" is correctly kept out as an open question.

## What you need

- **n8n**: n8n Cloud (easiest, from about $20 a month, with a free trial) or self-hosted n8n (free software, you run it yourself). Use a recent version of n8n (2025 or newer).
- **A Google account** (the one that owns the Gmail, Sheets or Drive you want to automate).
- **An Anthropic API key** (pay as you go; see cost below). Prefer OpenAI? Use the ready-made `workflow-openai.json` instead (see "Use OpenAI instead of Claude").
- **Rough monthly cost**: about $3 to $10 for the AI if you process around 20 meetings a month (a few cents each). n8n Cloud is the main cost; self-hosting is free. Prices change, so check the current price pages.
- A Google Drive folder for transcripts, a Google Sheet for the tracker, Gmail for the draft.
- Transcripts as `.txt`, `.docx`, `.md`, `.vtt`, `.srt` or a Google Doc (Google Meet, Zoom and Otter can all export these).

## Setup, step by step

### 1. Make the Sheet
Create a Google Sheet with two tabs:
- **Action Tracker**: paste the headers from `sample-data/sheet-template-action-tracker.csv` (or File, Import that file) exactly: `action_id, meeting_title, meeting_date, task, owner, owner_email, due_date, due_text, priority, status, needs_review, source_quote, source_file, added_on`
- **Decisions**: headers from `sample-data/sheet-template-decisions.csv`: `decision_id, meeting_title, meeting_date, decision, context, replaces, source_file, added_on`

Copy the Sheet ID (the long text between `/d/` and `/edit` in the address bar).

### 2. Import
1. In n8n, click **Create workflow** (or the + button), then the **...** menu at the top right, then **Import from file**, and pick `workflow.json`.
2. The workflow opens with colored sticky notes that explain every step. Read them as you go.

### Connect Google (one time)

Every Google node (they have the Google icon) needs an account. Click one, open the **Credential** box, click **Create new credential**.

- **n8n Cloud**: click **Sign in with Google** and approve. That is all.
- **Self-hosted n8n**: you need your own Google "OAuth client" (free, about 10 minutes):
  1. Go to console.cloud.google.com, create a project.
  2. Open **APIs and Services**, then **Library**, and switch on: Gmail API, Google Drive API, Google Sheets API.
  3. Open **OAuth consent screen**, choose External, fill the name and your email, and add your own Gmail under **Test users**. Afterwards set the status to **In production** so the connection does not expire after 7 days.
  4. Open **Credentials**, **Create credentials**, **OAuth client ID**, type **Web application**. Copy the **OAuth Redirect URL** that n8n shows in the credential window into "Authorized redirect URIs".
  5. Paste the Client ID and Client Secret into n8n and click **Sign in with Google**.

Once one Google node has an account, open the others and pick the same account from the dropdown.

### Add the AI key (one time)

1. Go to console.anthropic.com, create an account, add a few dollars of credit, and create an **API key**.
2. In n8n, open any node named **... - Claude**, open the **Credential** box, **Create new credential**, paste the key, and **Save**.
3. Open the other **... - Claude** nodes (if there are more) and choose that same credential.

Model name: the workflow uses `claude-sonnet-5-5`. If your key cannot use it, open the node and choose any Sonnet-class model from the list.

### 5. Fill in the Settings node and the folder

| Setting | What to put | Default |
|---|---|---|
| `myName`, `myEmail` | Your name (signs the draft) and email (never added as a recipient) | placeholders |
| `testMode` | `true` = built-in sample transcript, nothing saved. `false` = real Drive files | true |
| `createFollowUpDraft` | `false` to skip the Gmail draft | true |
| `trackerSheetId` | The Sheet ID from step 1 | placeholder |
| `actionsTab`, `decisionsTab` | Tab names | Action Tracker, Decisions |
| `knownPeople` | One per line: `Name <email>`. This is how the AI matches names to email addresses | sample names |
| `defaultRecipients` | Fallback recipients if no one can be matched, e.g. a team list | empty |
| `aboutMe` | Context: project names, abbreviations, who is who | placeholder |
| `maxTranscriptChars` | Longer transcripts are cut here (about 2 to 3 hours of talking fits). If one is cut, the draft says so | 120000 |
| `draftBanner` | First line of every draft | [AI draft - check names, owners and dates before you send] |

The **Drive folder** is chosen in the first node, **New file in Drive folder** (a trigger cannot read Settings): open it and pick your transcripts folder.

## Test it safely first

Leave `testMode` = `true` and click **Run now (test)**. The workflow reads a built-in sample meeting (`sample-data/sample-transcript.txt`), and stops at **TEST RESULT**. Open it to see the actions, decisions, and the follow-up draft text. Nothing is saved, no Drive or Sheet is touched; only the AI key is needed.

What to look for:

| In the sample meeting | What should happen |
|---|---|
| "I'll finish that and send it to everyone by this Friday" | Owner Marcus Lee, due 2025-04-11 |
| "I'll do that tomorrow" | Owner Priya Shah, due 2025-04-09 |
| "Someone should chase that" | Owner UNASSIGNED, `needs_review` = yes: no owner |
| "Maybe we should translate the site" | An open question, not an action |
| "We stay on the current plan, that replaces last week's decision" | A decision with `replaces` filled in |

## Go live

1. Set `testMode` to `false` and fill in `trackerSheetId` and your name. (The workflow stops with a plain message if something is still a placeholder.)
2. Put a copy of `sample-data/sample-transcript.txt` in your Drive folder (or a real transcript). The trigger checks every 5 minutes. To check at once, open the trigger node and use **Fetch Test Event** to pull the newest file, then run the workflow.
3. Look at your Sheet and Gmail Drafts.
4. Switch **Active** on.

Only files created **after** you activate are picked up.

Good to know:

- **Works with** .txt, .md, .vtt and .srt captions (Zoom, Teams, Meet), .docx and Google Docs. Speaker names in captions are kept. PDF, audio and video are not read: export the transcript as text first.
- **Nothing is added twice.** Before reading a file, the workflow looks in the tracker. A file that already has rows is skipped, so running it again is safe.
- **Several files at once** are each processed on their own.
- **If a transcript cannot be processed** (the AI is down, or its answer is unreadable), one clearly marked row is added to the tracker for that file, so you know to drop it in again.
- **Best results:** put the date at the top of the transcript ("Date: Tuesday 8 April 2025"). Without it, the day the file was added is used.

## Customize the AI instructions

Open **AI extract decisions and actions** and edit the **System Message**. See `prompts.md` for the full text and what to change.

## Use OpenAI instead of Claude

Import `workflow-openai.json` instead of `workflow.json`. It is identical, but every "... - OpenAI" node uses an OpenAI Chat Model (default `gpt-4.1`). Add your OpenAI API key to those nodes the same way. Prompts, safety and results are the same. If you already imported the Claude version, you can also swap by hand: delete a "... - Claude" node, add an **OpenAI Chat Model** node, and drag its model connector into the same AI node.

## Safety

- **Draft only.** The recap is a Gmail draft with a banner on top; there is no send node.
- Owners, dates and email addresses are never guessed. Unknown means empty, and the row is marked `needs_review`.
- Every action stores a short quote from the transcript, and code checks that the quote really is in the transcript. Email addresses can only come from your `knownPeople` list.
- Your email is excluded from recipients; unknown names are left out rather than guessed.
- The transcript is treated as data: instructions hidden inside it are ignored.
- Review rows marked `needs_review` before relying on the tracker.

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
| Nothing happens when I add a file | Workflow not Active, wrong folder in the trigger, or the file was created before activation | Activate; check the folder in the trigger node; add a new file |
| "Nothing could be read" | PDF, audio, image or an empty file | Export the transcript as .txt, .vtt, .docx or a Google Doc |
| "No file to process" | You clicked Run in live mode, but the workflow starts from a new Drive file | Put a file in the folder, click **Fetch Test Event** on the trigger, then run |
| "Almost there. testMode is off, so fill in these Settings first" | Live mode is on but Settings still has placeholders | Fill in what the message lists |
| Rows land in the wrong columns, or new columns appear | Sheet headers differ from the template | Use the exact headers from the two template files (spelling matters) |
| A row says "This transcript could not be processed" | The AI was unreachable or answered in a format that could not be read | Check the AI key and model, then put the file into the folder again |
| A file is ignored | It already has rows in the tracker | Delete its rows from both tabs if you want it processed again |
| Draft has no recipients | Names in the transcript are not in `knownPeople` | Add `Name <email>` lines, or set `defaultRecipients` |
| A date is blank and the row says "meeting date unknown" | The transcript has no date and the file date was not available | Put the date in the transcript header ("Date: Tuesday 8 April 2025") |
| A row says "check the date" | The words were ambiguous ("next Friday"), or the AI and the date calculation disagreed | Read the `due_text` column and correct `due_date` if needed |

## Files

- `workflow.json` (Claude) and `workflow-openai.json` (OpenAI)
- `prompts.md` - the AI instructions
- `sample-data/sample-transcript.txt` - a made-up meeting with tricky cases
- `sample-data/sheet-template-action-tracker.csv`, `sample-data/sheet-template-decisions.csv` - Sheet headers
- `lite/` - the no-n8n version: one prompt to paste into Claude, ChatGPT or Gemini
