# Trip Planner: every prompt

Swap in your own trip facts for the made-up Lisbon trip.

## 1. The goal
```
Plan my Lisbon trip. I land Saturday 6 February 2027 at 11:40 and fly home Wednesday 10 February at 17:05. My hotel is in Baixa, check-in from 15:00. It's a work trip: I need about an hour each day for work, and Monday 8 February is completely free. I'd love to see Belém and the MAAT museum. Check opening days on each place's official site and give me a link for each place. Never book anything, just give me the links. Ask me anything you need before you start, and save the plan as a file in this folder.
```
Your version: change the city, dates, times, hotel area, work hours and places. Keep the last four lines (official site and links, never book, ask first, save a file).

## 2. Your travel rules
Send this as one message, and end it with: `Update the plan file with these.`
```
My travel rules:
1. Sources: For every opening time, closed day, price or ticket rule, give the link where you read it. Use the place's official website first. Only name a website for a fact you actually saw on that website. If the official page won't open, say so, and say where the fact came from instead.
2. Nothing from memory: Don't state a time, price, travel time or "free entry" from memory. Look it up, or put it on the unverified list.
3. Closed-day check: Before you finish, check every place against the exact date and weekday I'll be there. Show a short table: place, day, open that day (yes/no), link. Move anything that's closed.
4. Unverified list: End every plan with "What I couldn't verify": each fact that came from a search summary, a third-party site or nowhere, and what I should check before I go.
5. Never book: Don't book, buy, reserve or sign up for anything. Give me the links and I'll do it.
```

## 3. Save the rules and the job
```
Save these as my travel rules in CLAUDE.md.
```
Then:
```
Turn this into a skill called plan-trip, and make its last step: end the file with a section called What I couldn't verify.
```
If it tries to save to your personal skills, ask it to put the skill in this Trips folder instead. Before you approve the save, check the skill's steps look like this (the rules stay in CLAUDE.md):
1. Ask for the trip facts if they aren't given.
2. Research each place and the travel between them.
3. Closed-day check: show the table and move anything that's closed.
4. Write the plan as a file in the Trips folder.
5. Last step: end the file with a section headed exactly "What I couldn't verify" (write "Nothing" if it's empty).

A skill is a folder (plan-trip) with a SKILL.md file inside it. Claude reads its name and one-line description when you open the folder, and the steps when you call it.

## 4. Use it next trip
In a new session (Local, Trips folder open):
```
/plan-trip Lisbon
```
Replace Lisbon with your next destination. If it asks for trip facts, give flight and hotel details only. To read facts from your emails (Gmail connector on):
```
/plan-trip [city]. Take the trip facts from my booking confirmation emails.
```

## 5. Add it to your calendar, and check before you fly
```
Add the plan to my calendar, but show me the events and ask me before adding them.
```
```
The morning before I leave, at 8, re-run the closed-day check on my [city] plan and only tell me what changed. Don't edit any bookings.
```
Check the scheduled task points at your Trips folder, then click Run now once while you watch. Afterwards, read what it did in its History.

## 6. News check for strikes and big events (optional)
```
Check the news for strikes, closures or big events in [city] on my dates. For each warning, give me the source, the date it was published and how confident you are. Don't change my plan because of one weak report, just tell me about it.
```
To make it permanent:
```
Add the news check as a step in my plan-trip skill, and to the scheduled check's instructions too: check the news for strikes and big events on my dates, with a source, date and confidence for each one, and never change the plan on one weak report.
```
Then click Run now on the scheduled task once more and allow anything new it asks for.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
