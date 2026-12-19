# Claude Projects Launch Kit: messages and settings

Replace anything in [BRACKETS] when you use your own launch. The first run works as is with the practice files in `project-files/`.

## 1. Project name and goal
Name: `Plan Your Week Launch`

"What do you want to work on?" (optional):
```
Write the launch kit for a two-day online workshop.
```

## 2. Upload the context
In the Context tab, upload the three files from `project-files/`: `product-brief.md`, `brand-voice.md`, `dates-and-prices.md`.

## 3. Settings (gear at the top right > General)
- **Coordinator:** leave the model as it is, or pick a different one. Its effort is fixed.
- **Threads:** for short writing jobs, pick a smaller model and set effort to Low.

**Project instructions** (paste, then click Save changes):
```
Use the files in Context. If something you need is missing, say what is missing and stop instead of guessing. Before changing any file you already delivered, propose the change in one short list and wait for my go-ahead.
```
Three things this tells it: what the project is for, what to do when something is missing, and what needs your go-ahead first.

## 4. The one message
Tell the main chat who it is for, then send:
```
This workshop is for working parents and freelancers. Make a launch kit: a one-page landing page, a short support FAQ (5 questions), and a short announcement email. Keep all three outputs short to save usage. Please don't start the agenda or reminder-email threads.
```
The last sentence stops Claude starting extra threads you did not ask for. Every thread costs usage.

What to expect: the coordinator starts a thread, which shows as "Working" in the Threads tab with a checklist inside.

**Check:** the dates and prices match your files; the tone matches the brand voice file; the FAQ has no invented refund policy (there is none in the files, so it should say so instead of making one up).

## 5. Steer the thread (if you want separate files)
Click the thread. In its "Steer this thread..." box type:
```
Save each piece as its own file: the landing page, the FAQ and the announcement email.
```

## 6. Change the date, safely
```
The workshop is now Saturday 23 and Sunday 24 January, and early bird now runs until Saturday 16 January. Please update the landing page, FAQ and email.
```
Because of your project instructions, Claude should list exactly what it will change and wait ("Waiting on you"). Read the whole list, including copies you forgot about, then reply, for example:
```
Go ahead with the landing page, the FAQ and the email. Remove the combined file.
```
Afterwards, check each file and any original upload that still shows the old date.

## 7. A weekly check (optional)
Scheduled tasks are created by asking in a thread, not with a button.
```
Every Monday at 9am, check that every file in the launch-kit folder matches the dates in memory, and tell me about anything that does not. Only read the files; don't change anything. Don't run it now.
```
Open it in the Scheduled list to see its instructions, change the frequency, or switch it on and off.

## 8. Try this next: the missing-detail test
Give Claude a job where one detail is missing from your files, just one, and see whether it asks you or makes something up. That tells you whether you can hand it real work.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
