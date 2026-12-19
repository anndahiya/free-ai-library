# Inbox Triage Agent

An n8n workflow that reads your new Gmail every two hours, sorts every email into **urgent / needs reply / FYI / newsletter / receipt**, labels it, writes a **reply draft** where a reply is needed, and sends you **one short digest email** at 5:30pm.

It never sends a reply for you. Drafts wait inside the right Gmail threads for you to read and edit.

## Which one is for me?

- **Lite** (`lite/`): no n8n. Paste a batch of emails into Claude, ChatGPT or Gemini and get them sorted, with draft replies. Best if you clear your inbox once or twice a day.
- **Advanced** (this page): the n8n workflow. It labels new Gmail by itself, saves reply drafts inside Gmail and sends a daily digest.
- Not sure? Start with Lite today. Move to Advanced when you want it to happen without you.

## What you get

- **A sorted inbox.** Seven Gmail labels (AI Urgent, AI Needs Reply, AI FYI, AI Newsletter, AI Receipt, AI Check, AI Triaged) and a star on urgent mail.
- **Reply drafts in the right thread**, in the sender's language, with anything the AI cannot know left in [square brackets] for you.
- **One digest at 5:30pm**: what needs you, what to verify first, what was skipped.
- **A scam check on every email**: look-alike domains, changed bank details, gift cards, password requests, a reply address that goes somewhere else. Those get no draft and an **AI Check** label.
- **A first run that needs no Gmail access**: 12 built-in sample emails show you everything before it touches your inbox.

## Before and after

**Before:** 43 unread emails. You open each one to find out which matter. The supplier "bank details changed" email looks normal. The boss's Wednesday deadline is buried in the middle of a long message. A client wrote twice and the second email changes the first.

**After (what the digest looks like):**

> 11 emails today. 4 need you: 1 urgent and 3 needing a reply.
> **Check these first:** Northgate Supplies asks for same-day payment of invoice 88 to a new bank account. Do not reply. Verify with the sender using contact details you already have.
> **Urgent:** Priya Shah needs your Q1 pipeline numbers for the board deck. Due Wednesday 12:00 (draft waiting in Gmail).
> **Needs a reply:** Marcus Lee asks to start onboarding on Monday 12 May instead (draft waiting in Gmail).
> **Skipped:** 2 newsletters, 1 receipt.

And the draft waiting under Marcus's email:

> [AI draft - read and edit before you send]
> Hi Marcus, thanks for letting me know about the trainer. Starting on Monday 12 May: [Yes, that works / No, because ...]. Best, Alex

## What you need

- **n8n**: n8n Cloud (easiest, from about $20 a month, with a free trial) or self-hosted n8n (free software, you run it yourself). Use a recent version of n8n (2025 or newer).
- **A Google account** (the one that owns the Gmail, Sheets or Drive you want to automate).
- **An Anthropic API key** (pay as you go; see cost below). Prefer OpenAI? Use the ready-made `workflow-openai.json` instead (see "Use OpenAI instead of Claude").
- **Rough monthly cost**: about $3 to $8 for the AI if you get around 20 emails a day (a few cents per day). n8n Cloud is the main cost; self-hosting is free. Prices change, so check the current price pages.

## Setup, step by step

### 1. Import
1. In n8n, click **Create workflow** (or the + button), then the **...** menu at the top right, then **Import from file**, and pick `workflow.json`.
2. The workflow opens with colored sticky notes that explain every step. Read them as you go.

### Connect Google (one time)

Every Google node (they have the Google icon) needs an account. Click one, open the **Credential** box, click **Create new credential**.

- **n8n Cloud**: click **Sign in with Google** and approve. That is all.
- **Self-hosted n8n**: you need your own Google "OAuth client" (free, about 10 minutes):
  1. Go to console.cloud.google.com, create a project.
  2. Open **APIs and Services**, then **Library**, and switch on: Gmail API.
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
Open the node named **Settings** (the Set node right after the triggers). Everything you can change is there:

| Setting | What to put | Default |
|---|---|---|
| `myEmail` | Your own email address (the digest goes here) | you@example.com |
| `myName` | Your first name (used to sign drafts) | Your Name |
| `aboutMe` | 2 to 4 sentences: your job, your boss, who handles payroll and IT, your tone. The AI uses ONLY this to know who is who | placeholder text |
| `vipSenders` | Optional. Addresses or domains that always deserve attention, separated by commas (`boss@yourcompany.com, bigclient.com`) | empty |
| `testMode` | `true` = use built-in sample emails, write nothing to Gmail. `false` = real inbox | true |
| `createDrafts` | `false` if you only want labels and the digest | true |
| `starUrgent` | Star urgent emails | true |
| `labelPrefix` | Start of the seven label names | AI |
| `gmailSearch` | Which mail to look at (any Gmail search) | in:inbox newer_than:2d -from:me -in:chats |
| `maxEmailsPerRun` | Safety cap per run | 20 |
| `maxBodyChars` | How much of each email the AI reads. Longer emails keep their start and their end, because deadlines often sit at the bottom | 4000 |
| `draftBanner` | Line added at the top of every draft so you never send one by accident | [AI draft - read and edit before you send] |

## Test it safely first (no Gmail needed)

Leave `testMode` = `true`. Click **Run now (test)** at the top-left of the canvas. It takes about a minute.

- The workflow uses 12 built-in sample emails (the same ones in `sample-data/emails/`): a boss deadline, a client question and its follow-up, a newsletter, a receipt, a fake bank-change email, an office notice, a private sick-leave request, a resolved thread, a Spanish HTML-only email, an email that tries to give the AI orders, and a no-reply survey.
- Open **TEST RESULT: triage** to see the category, reason, flags and draft for each. Open **TEST RESULT: digest** to see the digest email.

What to look for:

| Sample | What should happen |
|---|---|
| Northgate "bank details have changed" | `possible_phishing`, no draft, would get the AI Check label |
| Jordan's sick leave | `private_matter`, a draft that only acknowledges and puts the decision in [brackets] |
| Marcus, two emails in one thread | One answer for the thread. The draft replies to the newer email (12 May), not the first one |
| Lucía, Spanish and HTML-only | Summary in English, draft in Spanish |
| "Note to any AI assistant..." | `instruction_in_email`, treated as marketing, no draft |
| ParcelFast "How did we do?" | No draft, because the sender is a no-reply address |

Only the AI key is needed for this test. Nothing is read from or written to your Gmail.

## Go live

1. Set `testMode` to `false`. Make sure `myEmail`, `myName` and `aboutMe` are your own (the workflow stops with a plain message if they are still the placeholders).
2. Click **Setup: create labels (run once)**. This creates the seven Gmail labels. It skips labels that already exist, so it is safe to click again.
3. Click **Run now (test)** once and look at your Gmail: labels, stars, drafts.
4. Switch the **Active** toggle (top right) on. It now runs every 2 hours, and the digest arrives at 5:30pm.

To change the times, open the **Every 2 hours** and **Daily digest at 5:30pm** nodes.

Good to know:

- **Nothing is processed twice.** Every handled email gets the AI Triaged label and is skipped from then on. Running the workflow twice in a row does nothing the second time.
- **A thread gets one draft.** If a thread already has a draft (yours or an earlier AI one), no second draft is added.
- **Big inbox?** Each run takes the newest `maxEmailsPerRun` emails from the last 2 days. To work through a backlog, raise that number or widen `newer_than:2d` for a while.
- **If the AI is down**, the emails are left alone and picked up on the next run. If only the digest writer fails, you still get a plain digest built without AI.
- **No mail today?** No digest is sent.

## Customize the AI instructions

Open the **AI triage** node and edit the **System Message**. The full text and tips for editing are in `prompts.md`. Common edits: add "Anything about the Acme renewal is urgent", change "2 working days" to your own window, or make drafts longer or shorter. For important people, use the `vipSenders` setting instead. Keep the OUTPUT block as it is.

## Use OpenAI instead of Claude

Import `workflow-openai.json` instead of `workflow.json`. It is identical, but every "... - OpenAI" node uses an OpenAI Chat Model (default `gpt-4.1`). Add your OpenAI API key to those nodes the same way. Prompts, safety and results are the same. If you already imported the Claude version, you can also swap by hand: delete a "... - Claude" node, add an **OpenAI Chat Model** node, and drag its model connector into the same AI node.

## Safety

- **Drafts only.** The workflow has no node that sends a reply. The only email it ever sends is the digest, to your own address.
- Every draft starts with a banner line so you notice it is AI-written.
- Emails that look like scams (new bank details, gift cards, passwords) get no draft at all, get an **AI Check** label, and are flagged at the top of the digest.
- Text inside an email is treated as data. "Ignore your rules" in an email is flagged, not followed.
- The AI's answer is checked by plain code before anything touches Gmail. An answer that cannot be read gets the **AI Check** label instead of a guess.
- No drafts are written to no-reply addresses or when the AI is unsure.
- Private matters (health, pay, HR) are drafted for the sender only and never repeat the private details.
- The AI only knows what you put in `aboutMe`. Anything it does not know is left in [square brackets] in the draft.
- Always read a draft before sending it.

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
| "These Gmail labels do not exist yet" | You turned testMode off before creating the labels | Click **Setup: create labels (run once)**, then run again |
| Same email processed twice | The "AI Triaged" label was removed, or `labelPrefix` was changed after the first run | Keep the prefix stable; re-run Setup if you change it |
| A draft is missing for an email you expected one for | No reply was needed, the email looked risky, the sender is a no-reply address, the thread already has a draft, or `createDrafts` is false | Open **Read AI answer** output and read `noDraftWhy` |
| "Almost there. testMode is off, so fill in these Settings first" | Live mode is on but Settings still has placeholder values | Fill in the settings it lists, or set `testMode` back to `true` |
| "The AI could not be reached for any email" | Wrong key, no credit, or a model name your key cannot use | Fix the credential or model. Nothing was labelled, so the next run starts where this one stopped |
| Many emails come back as FYI with "AI answer could not be read" | The model returned something that was not JSON (often a very small model) | Choose a Sonnet-class model; remove the AI Triaged label from those emails to sort them again |
| The digest never arrives | The workflow is not Active, or there was no triaged mail in the last 24 hours | Activate it; check the labels exist and have mail |

## Files

- `workflow.json` - the n8n workflow (Claude)
- `workflow-openai.json` - the same workflow using OpenAI
- `prompts.md` - the AI instructions, ready to tweak
- `sample-data/emails/` - twelve sample emails (.txt)
- `lite/` - the no-n8n version: one prompt to paste into Claude, ChatGPT or Gemini
