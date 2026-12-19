# Morning Brief Agent

An n8n workflow that wakes up at 7am, looks at today's Google Calendar, your important unread Gmail and your to-do list, and emails you **one short brief** you can read in a minute.

## Which one is for me?

- **Lite** (`lite/`): no n8n. Paste your calendar, emails and to-dos into Claude, ChatGPT or Gemini and get the same brief. Best if you want it today, or only now and then.
- **Advanced** (this page): the n8n workflow. It fetches everything itself and the brief is in your inbox at 7am, every day.
- Not sure? Start with Lite for a week. Move to Advanced when you are tired of pasting.

## What you get

- **A "do first" list** of up to three things, chosen from today's meetings, tasks and email.
- **Your schedule with the problems marked**: clashing meetings, three or more meetings in a row, invites you have not answered, meetings outside your working hours.
- **Your best focus block** and the total time you will spend in meetings.
- **What each waiting email wants**, in one line, with a link to open it.
- **Tasks that are overdue, due today or due in the next 3 days**, from Google Tasks or a Google Sheet.
- Times, clashes and due dates are worked out by code, so they are right every time. The AI only adds the judgement on top.

## Before and after

**Before:** you open the calendar, then Gmail, then your task list, and still miss that two meetings overlap.

**After (the brief for the built-in sample day):**

> **Meetings are packed from 9:30 to 11:30 and two overlap at 10:00; settle that first, then clear the overdue passport and today's flights.**
>
> **Do first**
> 1. Choose between the 1:1 with Priya and the Q2 planning review, which overlap 10:00-10:15.
> 2. Renew the passport, now 3 days overdue, in the 11:30-12:30 block.
> 3. Book the May offsite flights, due today, in the 13:30-16:30 block.
>
> **Schedule**
> 9:00-9:15 Team standup, Zoom, 6 people
> 9:30-10:15 1:1 with Priya, Room 4 **[CLASH]**
> 10:00-11:00 Q2 planning review, Boardroom, 9 people **[CLASH]**
> 11:00-11:30 Vendor demo (optional), Zoom **[not answered yet]**
> 12:30-13:30 Lunch with Marcus (BrightPath), Cafe Verde
> 16:30-17:15 Dentist
> 3 meetings in a row with no real break, 9:30-11:30.
> Best focus time: 13:30-16:30 (3 h). Time in meetings: 4 h 15 min.
>
> **Emails waiting for you**
> Priya Shah: Wants Q1 pipeline numbers and a two-line regional summary by Thursday 12:00.
>
> **Tasks**
> Renew passport (overdue by 3 days) / Book flights for the May offsite (due today)

## What you need

- **n8n**: n8n Cloud (easiest, from about $20 a month, with a free trial) or self-hosted n8n (free software, you run it yourself). Use a recent version of n8n (2025 or newer).
- **A Google account** (the one that owns the Gmail, Sheets or Drive you want to automate).
- **An Anthropic API key** (pay as you go; see cost below). Prefer OpenAI? Use the ready-made `workflow-openai.json` instead (see "Use OpenAI instead of Claude").
- **Rough monthly cost**: about $2 to $5 for the AI (one small call per day, a few cents). n8n Cloud is the main cost; self-hosting is free. Prices change, so check the current price pages.
- Google Calendar, Gmail and **either** Google Tasks **or** a Google Sheet as your to-do list (or neither).
- Optional: a Telegram bot, if you want the brief as a chat message too.

## Setup, step by step

### 1. Import
1. In n8n, click **Create workflow** (or the + button), then the **...** menu at the top right, then **Import from file**, and pick `workflow.json`.
2. The workflow opens with colored sticky notes that explain every step. Read them as you go.

### Connect Google (one time)

Every Google node (they have the Google icon) needs an account. Click one, open the **Credential** box, click **Create new credential**.

- **n8n Cloud**: click **Sign in with Google** and approve. That is all.
- **Self-hosted n8n**: you need your own Google "OAuth client" (free, about 10 minutes):
  1. Go to console.cloud.google.com, create a project.
  2. Open **APIs and Services**, then **Library**, and switch on: Gmail API, Google Calendar API, Google Tasks API, Google Sheets API (only if you use a Sheet).
  3. Open **OAuth consent screen**, choose External, fill the name and your email, and add your own Gmail under **Test users**. Afterwards set the status to **In production** so the connection does not expire after 7 days.
  4. Open **Credentials**, **Create credentials**, **OAuth client ID**, type **Web application**. Copy the **OAuth Redirect URL** that n8n shows in the credential window into "Authorized redirect URIs".
  5. Paste the Client ID and Client Secret into n8n and click **Sign in with Google**.

Once one Google node has an account, open the others and pick the same account from the dropdown.

### Add the AI key (one time)

1. Go to console.anthropic.com, create an account, add a few dollars of credit, and create an **API key**.
2. In n8n, open any node named **... - Claude**, open the **Credential** box, **Create new credential**, paste the key, and **Save**.
3. Open the other **... - Claude** nodes (if there are more) and choose that same credential.

Model name: the workflow uses `claude-sonnet-5-5`. If your key cannot use it, open the node and choose any Sonnet-class model from the list.

### 4. Fill in the Settings node

| Setting | What to put | Default |
|---|---|---|
| `myEmail` | Where the brief is sent | you@example.com |
| `testMode` | `true` = made-up sample day, nothing is sent. `false` = your real data | true |
| `calendarId` | `primary` for your main calendar, or a calendar's email-style ID | primary |
| `taskSource` | `googleTasks`, `sheet`, or `none` | googleTasks |
| `googleTaskListId` | `@default` is your main list | @default |
| `todoSheetId` | The long ID in your Sheet's address, between /d/ and /edit (only if taskSource is sheet) | placeholder |
| `todoSheetTab` | The tab name, default `Tasks` | Tasks |
| `sheetDateOrder` | Only for Sheet dates typed like 4/5/2025: `month-first` (US) or `day-first` | month-first |
| `emailQuery` | Any Gmail search for "important" mail | is:unread is:important in:inbox newer_than:2d |
| `maxEmails` | How many emails to include at most | 10 |
| `workDayStartHour` / `workDayEndHour` | Used to find free focus blocks | 9 / 17 |
| `timeFormat` | `24h` (16:30) or `12h` (4:30 pm) | 24h |
| `skipEmptyDays` | `true` = send nothing on a day with no meetings, no important email and no tasks | false |
| `aboutMe` | 1 to 3 sentences about your work and what matters most | placeholder |
| `telegramChatId` | Only for the optional Telegram step | placeholder |

Also set your time zone: open the workflow menu (three dots, top right), **Settings**, **Timezone**. Otherwise "7am" and "today" follow the server's time zone.

### 5. Using a Google Sheet as your to-do list (optional)
Create a Sheet, import `sample-data/todo-sheet-template.csv` (File, Import) and keep the headers `task, due, priority, status, notes` (capital letters do not matter). Dates work best as YYYY-MM-DD; 4/16/2025, 16.04.2025 and 16 Apr 2025 are understood too, and a date that cannot be read is mentioned in the brief instead of being dropped. Rows with status `done` are ignored.

## Test it safely first

Leave `testMode` = `true`, click **Run now (test)**. The workflow uses a made-up day (the file `sample-data/sample-day.json`), writes the brief, and stops at **TEST RESULT: brief (not sent)**. Open that node: `text` is the plain version, `html` is what the email looks like. Only the AI key is needed.

What to look for: the 1:1 and the planning review are marked **[CLASH]**, the vendor demo shows **[not answered yet]**, the passport task is overdue by 3 days, and the best focus block is 13:30-16:30.

## Go live

1. Set `testMode` to `false`, put your own address in `myEmail`, and pick your `taskSource`. (The workflow stops with a plain message if something is still a placeholder.)
2. Click **Run now (test)** once. The brief arrives in your inbox.
3. Switch **Active** on. It runs every day at 7am (change it in the **Every day at 7am** node).

Want it on weekdays only? In that node, switch the rule to **Weeks** and tick Monday to Friday.

Good to know:

- Meetings you declined, cancelled meetings and "working from home" markers are left out. Events marked as "free" are shown but never counted as a clash.
- Several unread emails in one thread count as one.
- If the AI is down at 7am, the brief still arrives. It is built from the calculated facts and says so at the bottom.

### Optional: Telegram
Create a bot with @BotFather in Telegram, copy the token into a Telegram credential in n8n, message your bot once, and find your chat ID (message @userinfobot). Put the ID in `telegramChatId`. Then right-click the grey node **Also send to Telegram (optional, off)** and choose **Activate**. It is off by default, and it sends the plain-text version of the same brief.

## Customize the AI instructions

Open **Write the brief** and edit the **System Message**. The full text, and a table of which parts are written by code and which by the AI, are in `prompts.md`. The easiest way to steer it is the `aboutMe` setting: say who matters most and when you do your best work.

## Use OpenAI instead of Claude

Import `workflow-openai.json` instead of `workflow.json`. It is identical, but every "... - OpenAI" node uses an OpenAI Chat Model (default `gpt-4.1`). Add your OpenAI API key to those nodes the same way. Prompts, safety and results are the same. If you already imported the Claude version, you can also swap by hand: delete a "... - Claude" node, add an **OpenAI Chat Model** node, and drag its model connector into the same AI node.

## Safety

- The brief is sent only to **your own** address (`myEmail`). The workflow can read your calendar, mail and tasks, and it changes none of them.
- Reading is limited to today's events, a capped number of unread messages, and open tasks.
- Clashes, free time and due dates are calculated by code, not guessed. Each thing the AI adds must point at a real meeting, email or task from today, and may not mention a time that is not in your data, or it is dropped.
- Text inside emails is treated as data, not instructions.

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
| The brief says "No meetings today" but you have meetings | Wrong `calendarId`, or the workflow time zone differs from yours | Use `primary`; set the workflow Timezone |
| No tasks appear | `taskSource` does not match where your tasks live, or the Sheet headers differ | Check `taskSource`; use the exact headers `task, due, priority, status, notes` |
| The brief says "The AI was not available for this brief" | Wrong key, no credit, a model your key cannot use, or an answer that could not be read | Open **Read the brief** and look at `aiProblem`; fix the credential or choose a Sonnet-class model |
| "Almost there. Fix these in the Settings node" | A setting is still a placeholder or has a typo (`taskSource` must be exactly `googleTasks`, `sheet` or `none`) | Fix what the message lists |
| A task shows "could not be read as a date" | The `due` cell is text like "next week" | Type a real date, best as 2025-04-16 |
| A meeting is missing | You declined it, it was cancelled, or it is on another calendar | Check the invite; set `calendarId` to that calendar |
| Brief arrives at the wrong hour | Workflow time zone | Set it in Workflow settings |
| Telegram does nothing | The Telegram node is still switched off | Right-click it, **Activate**, and fill `telegramChatId` |

## Files

- `workflow.json` (Claude) and `workflow-openai.json` (OpenAI)
- `prompts.md` - the AI instructions
- `sample-data/sample-day.json` - the made-up day used by test mode
- `sample-data/todo-sheet-template.csv` - the to-do Sheet template
- `lite/` - the no-n8n version: one prompt to paste into Claude, ChatGPT or Gemini
