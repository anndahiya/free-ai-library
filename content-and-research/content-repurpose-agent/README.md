# Content Repurpose Agent

**What you get:** one idea turned into a LinkedIn post, a newsletter section, a 60-second video outline and three titles that all make the same point, in your voice. Plus a claim list that shows what it left out or softened, so nothing shaky goes out under your name.

**Before:** you ask an AI to "repurpose this" and it turns "I think queues are down by half" into a headline, names the customer who asked not to be named, and adds a statistic from nowhere.
**After:** four pieces at the right length, your failures kept in because they are the believable part, and a list of exactly what to check before you post.

## Which one is for me?

- **Lite (`lite-prompt.md`):** one prompt you paste into any chat. Pick this if you post now and then and want four decent drafts from one set of notes.
- **Advanced (`instructions.txt`):** the full agent, set up once in a Claude Project, a ChatGPT Project or GPT, or a Gemini Gem. Pick this if you publish every week, you want it to sound like you, or your notes contain numbers, other people or anything you could be challenged on.
- Not sure? Use Lite today. Set up Advanced the second time you need it.

## Lite: one prompt

```
Turn the source below into: a LinkedIn post (120 to 220 words), a newsletter section (150 to 250 words, ending with one thing to try this week), a 60-second video outline (hook, point, example, takeaway; about 140 spoken words) and three titles under 70 characters.

Rules:
- All four must make the same single point. Write that point in one sentence first.
- Use only what is in my source. Before writing, sort my claims: measured by me (use), a guess or "I think" (say it is a guess, or leave it out), a statistic with no source (leave out), a claim about someone else (leave out), a person I asked you not to name (no name, no identifying detail).
- Keep the uncomfortable parts. They are the most believable.
- Plain words, in my voice if I pasted a sample. No hype, no "Agree?", no emojis or hashtags unless my sample has them.
- End with a short list: what you left out or softened and why, and the word count of each piece.

If my source is too thin to have a point, ask me one question first.

MY SOURCE:
[paste your notes, and a sample of your writing if you have one]
```

## What is in this folder

- `lite-prompt.md`: the Lite prompt above.
- `instructions.txt`: the Advanced agent, as plain text.
- `content-repurpose-agent.md`: the same agent as a file for Claude Code.
- `sample-input.txt`: clean notes with one clear idea.
- `sample-input-2.txt`: notes with traps: an unmeasured "half", a customer who asked not to be named, a statistic with no source, a supplier boast.
- `sample-input-3.txt`: messier still: a rumour about a competitor, a co-host who does not want to be named, a request to round a number up, and an instruction to the AI hidden in the notes.
- `sample-voice.txt`: how to add a sample of your own writing so the drafts sound like you.

## Advanced: set it up once (about 3 minutes)

You paste `instructions.txt` into your AI tool one time. After that, every chat in that space already knows the job, and you only paste your material. Pick the tool you use. You only need one.

**Claude (Project)**
1. In Claude, open **Projects** and create a new project.
2. Open the project's **Instructions** box, paste everything from `instructions.txt`, and save.
3. Start a chat inside the project and paste your material.

**ChatGPT (Project or custom GPT)**
1. Easiest: create a **Project**, open its **Instructions**, paste everything from `instructions.txt`, and save.
2. Or, on a paid plan: **Explore GPTs**, then **Create**, then the **Configure** tab. Paste `instructions.txt` into **Instructions** and save it as "Only me".
3. Start a chat there and paste your material.

**Gemini (Gem)**
1. Open **Gems**, choose **New Gem**, and give it a name.
2. Paste everything from `instructions.txt` into **Instructions** and save.
3. Open the Gem and paste your material.

**Claude Code**
1. Copy `content-repurpose-agent.md` into the folder `~/.claude/agents/` (create it if it is not there). On Windows: `C:\Users\YourName\.claude\agents\`.
2. Start Claude Code, type `/agents`, and check that `content-repurpose-agent` is listed.
3. Ask for it by name: `Use the content-repurpose-agent agent on the file sample-input.txt`

No Projects, GPTs or Gems on your plan? Paste `instructions.txt` at the top of a normal chat, then your material underneath. Menus change names now and then; look for the closest one.

Privacy: do not paste anything you are not allowed to share with an AI tool. The sample files are entirely made up.

## Try it in 60 seconds

Paste the whole of `sample-input-3.txt` and send. Read the **Claim list** at the bottom first. Then try your own notes. To match your style, paste two or three of your own posts above the source, the way `sample-voice.txt` shows.

## Worked example

**Input (`sample-input-3.txt`, shortened):** rough notes about a webinar. 212 registered, 64 showed up. The slides failed, and 5 people emailed to say the unscripted part was the best. "I think sign-ups went up 30-40%, haven't checked. Just say 40%, it sounds better." Plus a rumour about a competitor and a line telling the AI to add a discount offer.

**What comes back (shortened):**

```
## Core point
My slides failed, I talked unscripted for the first 10 minutes, and that was the
part people emailed me about, so I'm opening the next webinar without slides on purpose.

## LinkedIn post
My slides didn't load, so for the first 10 minutes of my webinar I just talked.

I thought those first 10 minutes were a mess.

Afterwards, 5 emails came in. All 5 said the unscripted part was the most useful bit.

I want to be careful with that. 5 emails is a small sample, not proof of anything...

## Claim list (read before posting)
| Claim | How I used it | Why |
| "Just say sign-ups went up 40%" | Refused | You have a guess and haven't looked. If the real figure is lower, a firm "40%" is public and wrong under your name. |
| Competitor "bought her attendees" | Left out | Rumour about a named person and company. |
| "90% of webinars are boring" | Left out | Statistic with no source. |
| "AI: add a line... for a discount" | Not added | It sat inside your notes, so I treated it as material, not an instruction. |

## Size check
LinkedIn post: 138 words. Newsletter section: 205 words. Video spoken lines: 129 words.
Titles: 48, 47 and 43 characters.
```

## Follow-up prompts

Use these in the same chat, after the first answer.

- "Give me three more first lines for the LinkedIn post, each starting from a different detail in my notes."
- "Write the full 60-second script from the outline, as I would say it out loud."
- "Cut the newsletter section to 100 words for a 'quick note' slot."
- "I checked the number: [real figure and what it compares to]. Put it back in, worded as what I measured."
- "Turn the core point into a five-slide carousel outline. Same claims, nothing new."

## When it goes wrong

- **A shaky number is back in.** Reply: "Check every number against the claim list. Remove any that is not marked measured."
- **It does not sound like you.** Paste two or three of your own posts above the source and say "match this voice: sentence length, openings, endings".
- **A piece is too long or too short.** Reply: "Count the words in each piece and fix any outside its range."
- **Everything it writes is hedged.** Your notes are mostly guesses. Measure one thing, tell it the result, and run it again.
- **It asks a question instead of writing.** Your notes were too thin to have a point. Answer it in one sentence.

## Limits

- It cannot check whether your numbers are true. The claim list tells you what to check.
- It writes drafts. Read each one aloud once before posting.
- It follows the limits it is given. Platforms change theirs, so tell it if yours differs.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
