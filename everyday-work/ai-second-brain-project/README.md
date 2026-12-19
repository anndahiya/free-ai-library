# AI Second Brain Project

A template for a Claude Project, ChatGPT Project or Gemini Gem that knows your numbers, your people, your limits and what you have already decided or tried, so you stop re-explaining yourself in every chat and the AI stops giving you advice that ignores your real situation.

**Who it is for:** anyone who uses an AI tool every week and is tired of starting from zero.

## What is in this folder
- `project-instructions.txt`: paste this into the project's or Gem's instructions box.
- `about-me-template.md`: the facts that change answers: what you are judged on, numbers you keep retyping, people and what they care about, hard limits, where your time goes, what you tried that failed.
- `how-i-write-template.md`: samples of your real writing, plus "fix-ups" (an AI draft and what you changed it to), which teach the AI your voice faster than anything else.
- `decisions-log-template.md`: choices you have made and things that failed, each with "what would change my mind".
- `start-here-template.md`: a short "read this first" file that tells the AI which file to use for which job, how you like answers, and what to do when something is missing or files disagree.
- `build-it-by-interview-prompts.md`: prompts that let the AI interview you and write your files from your answers, learn your real writing voice, check that the setup works, and keep it current. Use these if the blank templates feel hard to start.
- `build-your-ai-second-brain-guide.pdf`: a 55-page step-by-step guide to building the whole thing in ChatGPT (a Project and Custom GPT experts) or Claude (a Project and Skills): who you are, your voice, where to save the files, and how to keep it updated, with a tiny AI glossary.
- `sample-about-me-filled.md`, `sample-how-i-write-filled.md`, `sample-decisions-log-filled.md`: made-up filled examples ("Alex Morgan", a small landscaping company) to copy the style from.

## Why the templates ask what they ask
A project with only "I am a coordinator, I like short answers" gives a slightly better answer than no project. The big gains come from facts the AI cannot guess: a cap on overtime, who your boss is and what she cares about, a calendar idea that already failed. So the templates ask for those, and the instructions make the AI say which of your facts it used.

## Set it up (about 30 minutes)
1. Fill in `about-me-template.md`. The sections people skip (numbers, people, limits, what failed) are the ones that matter most. Sentences are fine. Skip what does not apply. Do not include passwords, account numbers or other people's private details.
2. Paste 2 or 3 real things you wrote into `how-i-write-template.md`. If you have an AI draft you rewrote, add it as a fix-up.
3. Add one or two entries to `decisions-log-template.md`: a decision you do not want to argue again, and something you tried that failed.
4. Create the project in the tool you use:
   - **Claude:** in Claude, open Projects and create a new project (look for "Projects" in the menu and a "New project" button). Paste `project-instructions.txt` into the project's instructions (look for "Set project instructions" or "Instructions"). Add the three files as project knowledge (look for "Add content" or "Add files").
   - **ChatGPT:** create a new Project (look for "Projects" or "New project" in the sidebar). Paste `project-instructions.txt` into the project's instructions box and upload the three files (look for "Add files"). Project features can differ by plan.
   - **Gemini:** go to gemini.google.com, look for Gems (for example "Explore Gems"), choose "New Gem", paste `project-instructions.txt` into Instructions and add the three files under Knowledge (look for "Add files").
5. Start a chat inside the project and ask something real. Check the last line of the answer ("Used from your files"). If it missed a fact that matters, that fact is not in your files yet: add it.

## Two optional upgrades
- **Add START-HERE.** Fill in `start-here-template.md` and add it to the project as a fourth file. It makes the AI choose the right file for the job.
- **Build by interview.** Use `build-it-by-interview-prompts.md` to let the AI ask you the questions and draft the files, and to test them.
If you want the long, guided version for ChatGPT or Claude, follow the PDF guide.

## Keeping it alive (2 minutes a week)
At the end of a useful chat type `wrap up`. The AI gives you a ready-to-paste decision-log entry, any new fact for About Me, and asks for a fix-up if you rewrote its draft. Paste them into your files and re-upload the changed file (replace the old one). The AI cannot edit your files itself. Do this on a Friday.

## Worked example (made up)
**Setup:** the filled "Alex Morgan" files. Alex's boss Dee cares about margin and overtime cost and likes emails of five lines or fewer; overtime is capped at 6 hours a week per person; a shared calendar for crews failed last spring.

**Alex asks:** "A new commercial client wants a crew every Saturday for 8 weeks starting in January. Draft the email to the boss asking to take it on, and tell me how to fit it into the rota."

**The project answers (shortened):** "Take it, and rotate the 4 crews so each does 2 of the 8 Saturdays. Overtime cost is the issue, not capacity. Email: Hi Dee, quick one. New commercial client wants one crew every Saturday for 8 weeks from [start date]. Price: [blank]. Estimated overtime: [hours] per person at 1.5x, so [blank]. Margin after overtime: [blank]. I recommend we take it. I will rotate the crews so nobody goes over the 6-hour cap. Can you confirm by [date]? Thanks, Alex. I left price, hours and margin blank because they are not in your files. Add a column to the Sheet for overtime hours per person per week. Call Marcus before you put his crew down, and do not send a long WhatsApp. Used from your files: crews, overtime cap, Dee's and Marcus's preferences, your wording."


## Limits
- The AI only knows what is in the files and the current chat. Out-of-date files give out-of-date answers: review them every few months.
- You paste updates yourself. It does not save to the files on its own.
- It can still leave a fact unused. Read the "Used from your files" line.
- Memory and project features differ between tools and plans, and menu names change. Use the "look for" hints.
- Do not store anything sensitive in the files.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
