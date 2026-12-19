# Everyday Work Skill Pack for Claude (12 skills, free)

Twelve skills for ordinary office jobs. Each one is a plain text file of instructions. Nothing in the pack runs code of its own, connects to an account or sends anything anywhere. Open any `SKILL.md` in a text editor and you can read every word Claude will be given.

| Skill | You paste | You get back |
|---|---|---|
| meeting-notes-to-actions | messy meeting notes or a transcript | decisions, actions with owner and date, open questions |
| invoice-check | a supplier invoice and its purchase order or quote | PAY, HOLD or QUERY, with each problem and the amount it is off by |
| email-reply | an email you received and a few rough notes | a reply that answers every question and marks what it does not know |
| week-plan | a to-do list and your fixed meetings | a day-by-day plan that fits, and a list of what will not fit |
| thread-catch-up | a long email chain or chat you missed | what you need to do, what was decided, what is still open |
| contract-plain-english | a contract or terms | total cost, renewal and exit dates, penalties, questions to ask |
| expense-report | a list of receipts | a categorised table, totals, and flagged items |
| spreadsheet-check | a spreadsheet export (CSV) | every problem by row number, and "safe to send: yes or no" |
| firm-polite-message | an angry draft | a firm, polite message with the same facts and the same ask |
| proofread-only | your own writing | errors fixed, nothing rewritten, every change listed |
| quote-compare | two or three supplier quotes | a 12-month comparison with the arithmetic and a pick |
| handbook-answer | a policy document and a question | the answer with the section quoted, or "the handbook doesn't say" |

## What is in the download
- `install/everyday-work-skills.zip`: all twelve in one file. Use this one if you want the whole pack.
- `install/one-skill-at-a-time/`: one zip per skill, if you only want a few.
- `skills/`: the same twelve as plain folders, to read or edit.

## Install in the Claude app (web or desktop)
1. Do not unzip the file. Some browsers and Macs unzip downloads for you. If you end up with a folder and not a `.zip`, download it again, or right-click the folder and compress it.
2. In Claude, open Settings, then Capabilities, and check that "Create and edit files" is on. Skills need it.
3. Open the Plugins page (the "+" button in the chat box, then Plugins, then "Add or manage plugins").
4. Choose Add, then "Upload plugin", and pick `everyday-work-skills.zip`. For a single skill, pick its zip from `one-skill-at-a-time`.
5. Start a new chat. Paste your material and ask the way you normally would, or type `/` and pick the skill by name.

## Install in Claude Code
Copy the folders inside `skills/` into `.claude/skills/` in your project, or into `~/.claude/skills/` to have them everywhere.

## Make them yours
Every skill starts with a short block called "My details". It holds the things you would otherwise retype every time: your sign-off, your word limit, your tax rate, your working hours. The pack ships with example details for a made-up coordinator called Dana. Change them before you rely on a skill. You can edit the file in any text editor, or open the skill in Claude and ask it to change the details for you.

## Honest limits
- A skill does not make Claude right. Check the numbers on anything that involves money before you act on it.
- firm-polite-message assumes the other side is at fault. If the mistake is your own, it can keep the complaint in. Do not use it when you are the one in the wrong.
- contract-plain-english looks for one-sided terms and finds some even in a fair contract. Read its "Unusual or one-sided" section as a list of questions.
- The contract skill tells you what a document says. It does not tell you whether to sign.
