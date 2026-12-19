# First Agent: Trip Planner (Claude Code, no coding)

Build a real AI agent in the Claude desktop app that plans a trip you have already booked. It works around the fixed things (flights, hotel, work hours), checks opening days on each place's official site with a link, saves the plan as a file on your computer, lists what it could not verify, and never books anything. Then you save the job so next trip is one line: `/plan-trip Lisbon`.

The example is a made-up work trip to Lisbon. Swap in your own facts.

**Who it is for:** curious non-coders who want to see what makes something an agent and not just a prompt on a timer.

**What you need:**
- The Claude desktop app (claude.ai/download). Claude Code needs a paid plan: it starts at Pro, which is $20 a month at the time of writing. Check Claude's pricing page.
- A new, empty folder called Trips.
- Optional: Gmail and Google Calendar connectors, and a scheduled check (see Optional extras).

## What is in this folder
- `README.md`: this overview.
- `prompts.md`: the goal prompt, the five travel rules, the skill request, the follow-up prompts and the skill outline.

## Is it really an agent? Two questions
1. When you hand it a job, does it do the job step after step (searching, opening pages, saving files), or give you an answer and wait?
2. When something surprises it halfway, does it choose its own next step, or follow steps someone set?
Describe what done looks like and let it work out the steps. That is what makes it an agent.

## The steps
1. **Set up.** Open the desktop app, click Code in the sidebar, pick Local (it works on your computer), and open your empty Trips folder with the folder control. Say yes if it asks whether to trust a folder you just made.
2. **Pick Manual mode** near the message box, so it asks before it saves or changes anything and you see every file first.
3. **Give it the goal** (`prompts.md`, prompt 1). Each line does a job: official sites for opening days, because travel blogs often disagree; "ask me first" so it fills gaps with you; "never book" so the click that costs money stays yours.
4. **Watch the run.** On Manual it asks before searching and opening pages. If it offers to allow reading for the session, that is fine, because it is only reading. When it saves the plan, allow once.
5. **Read the plan** for what is missing. Look at any place that is closed on the day you will be there (many European museums close on Mondays).
6. **Send the five travel rules** (prompt 2) and ask it to update the plan file. The most useful rule is the final list, "What I couldn't verify": that list is your to-do before you fly.
7. **Save the rules and the job.** Ask it to save the rules in CLAUDE.md (a note it reads every time you open the folder), then turn the job into a skill called plan-trip (prompt 3). Check the skill's last step is the unverified list before you approve it. If something has to happen every time, make it a step, not only a rule.
8. **Prove it worked.** Start a new session on Local with Trips open and type `/plan-trip Lisbon`. Check the new file, not only the chat reply: the closed-day table and the "What I couldn't verify" section come from the skill's steps; links next to opening times come from your CLAUDE.md rules.

## Optional extras
- **Gmail connector:** next to the message box click the plus and open Connectors (some versions use Plugins in the sidebar). Add Gmail, then ask `/plan-trip` to take the trip facts from your booking confirmation emails. Only connect accounts you are comfortable with.
- **Google Calendar connector:** ask it to add the plan to your calendar, but to show you the events and ask first.
- **A check before you fly:** ask in the chat for a scheduled task that re-runs the closed-day check the morning before you leave and tells you only what changed (prompt 5). Set it to your Trips folder. Click Run now once while you watch and choose always allow for anything it asks, such as searching the web, so the real run does not sit waiting. This kind of schedule runs on your computer: the app has to be open and the computer awake.
- **A news check for strikes and big events:** prompt 6. Its key line is "don't change my plan because of one weak report".

## Limits
- It plans and checks. It never books, buys or reserves anything for you.
- Opening hours and closures change. Follow the links and check before you go. Read "What I couldn't verify" first.
- Menu names in the app change. Use the "look for" hints.
- The Lisbon details in the example are made up for the demo.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
