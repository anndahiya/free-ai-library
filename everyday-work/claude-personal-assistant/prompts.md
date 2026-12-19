# Claude Personal Assistant: every prompt

Replace anything in [BRACKETS]. Names and dates are the made-up week of "Alex"; change them to yours.

## Step 2: what needs me

Start a new chat, click the plus in the message box, open Connectors and check Gmail is on.

```
Go through the emails in my inbox. Tell me which emails need something from me, what each one needs, and by when. Skip newsletters and promotions.
```

**Check:** is the buried to-do from the school newsletter in the list (a permission slip and twelve dollars due Thursday)? Is a store promotion marked urgent? If you missed something:

```
You missed [the newsletter from ...]. Read it again and pull out anything I need to do.
```

### Draft a reply, don't send it
```
Draft a reply to [friend's name] about dinner on [day]. Save it as a draft in Gmail. Don't send it.
```
**Check:** is it as short as a note to a friend? Does it say yes without checking your calendar? How does it sign off?

Fix it by saying what is off:
```
Shorter, please. Keep it under five lines, write it the way I'd text a friend, and sign off with just [your first name]. And before you accept any plan, check my calendar for that day.
```

Make it stick:
```
Remember this: when you draft replies to friends, keep them under five lines, keep them casual, sign off with my first name, and check my calendar before saying yes to any plan.
```
You can see, change or delete saved memory in Settings, under Your Claude, next to "Your memory". For a rule in every conversation, use Instructions on that page.

Then open the Drafts folder in Gmail: the reply is there and nothing has gone out.

## Step 3: calendar
```
Look at my calendar from [Monday, date] to [Sunday, date]. Give me the week day by day, flag anything that overlaps, and tell me which evenings I'm free. Don't change any events.
```
**Check:** a real clash (Alex's client review overlaps a dentist appointment). If Claude does not flag yours, point it out. Then:
```
What are my options for [the appointment that clashes]?
```
You move the event yourself, because changing events is blocked.

## Step 4: one to-do list that lives somewhere real
```
Make a to-do list for this week from my emails and my calendar. Put each item on its own line with the day it's due. Create a Google Doc called [Your name]'s to-dos and put the list there.
```
Open the doc and check it against what you already know is due. If something is missing, tell Claude and it adds it. Use the same doc name later in the morning brief.

## Step 5: the home side
First, by hand in Google Docs: make a document called **Home list**. Type what is in your kitchen, one item per line (for example rice, pasta, a jar of tomato sauce, four eggs, cheddar, frozen peas). Under it, add a heading **Grocery list** and leave it empty.

Teach it two rules for the week:
```
Remember this: on [Wednesdays] I need fifteen-minute dinners, and [Leo] won't eat [mushrooms].
```

Then:
```
Look at my calendar this week and tell me which evenings are busy. Plan easy dinners for Monday to Friday, using what's already in my Home list doc. Then, under Grocery list in that doc, add only what I don't already have, and add [dish soap].
```
**Check:** the busiest evening really has a fifteen-minute dinner; nothing you do not eat is on the plan; the grocery list does not contain what is already in your Home list. If it does:
```
[Rice and pasta] are already in my Home list. Take off anything I already have.
```

**US only, optional:** connect Instacart the same way as Gmail (Plugins > Connectors > Instacart > Add, then sign in). Ask Claude to turn the grocery list in your Home list doc into an Instacart cart. You check the address, tip and payment on Instacart and press checkout yourself. Anywhere else, the list in your doc is the list you take to the shop.

## Step 6: shopping for something that isn't groceries
```
My [dad's coffee grinder] broke and his birthday is [Sunday]. Find me three [coffee grinders] under [sixty dollars] that I can get by [Saturday]. Compare them in a short table with the price, what people like, what they complain about, and a link to each.
```
Prices and delivery dates change: click through and check them on the shop's page. Claude researches, you buy.

## Step 7: the morning brief (a saved skill)
A skill is a recipe card: you write the steps once and Claude follows them whenever you ask.

First, click your initials in the lower left > Settings > Capabilities and turn on Code execution and file creation. Then in a new conversation:

```
I want to make a skill called morning brief. Every morning it should check my inbox for anything that needs me and draft replies, but never send them. Show today's calendar and flag any clashes. Update [Your name]'s to-dos doc. Tell me tonight's dinner and what's on the grocery list. Keep the whole brief short enough to read on my phone. Ask me any questions you need before you build it.
```
Answer Claude's questions and let it build and save the skill. Test it straight away: type a forward slash and pick morning brief, or say:
```
Run my morning brief.
```
Look at the steps Claude shows and check the skill's name appears. If the brief is too long or a section is in the wrong order, tell Claude to change the skill, then run it again.

## Step 8: run it on its own (Pro or higher)
```
Run my morning brief every weekday at 7 a.m.
```
Claude asks a couple of questions, then shows the name, schedule and instructions. If they look right, click Schedule. Runs happen on Anthropic's side, so your computer can be asleep. Each run shows under **Scheduled** in the left sidebar, where you can pause, edit, delete or run it now. To get it on your phone, allow notifications for the Claude app.

**First morning:** open the run under Scheduled and check the to-do doc actually changed. Nobody is there to approve during a scheduled run, so anything that needs approval can wait. You can either set Google Docs editing to Always allow (this lets Claude edit any of your Google Docs without asking) or leave it and update the list yourself when you read the brief. Sending stays blocked, so nothing goes out while you sleep.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
