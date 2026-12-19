# Research Brief Agent

Give it a question and get a one-page brief where every claim has a source link, plus a section listing what it could not confirm.

**Who it is for:** Anyone who needs a trustworthy answer fast: students, managers preparing a decision, writers, curious people.

## Which one is for me?

- **Lite** (`lite-prompt.txt`): one prompt you paste into any chat that can search the web. No setup. A short sourced answer with a "safe to say" line.
- **Advanced** (the agent, `instructions.txt`): a saved assistant that traces each number back to where it started, grades every source, gives each pasted claim its own verdict, and lists what it opened.
- Not sure? Use Lite for a quick check. Use the agent when you will publish, present or decide on the answer.

## What you get

- **A link next to every claim**, marked (opened) or (search snippet only), so you know what was actually read.
- **How strong each finding is**, in plain words: a trial, a study that only shows a link, an official body, or marketing.
- **A verdict on the claim someone sent you**: SUPPORTED, PARTLY, NOT FOUND or CONTRADICTED, one per claim.
- **One sentence you can safely repeat**, and one popular sentence you should not.
- **An honest list of what could not be confirmed**, and the date it was checked.

**Before:** "Studies show AI makes developers 55% faster." **After:** "PARTLY. One 2023 experiment found that on a single task. Other trials range from slower to faster, so measure your own team." With the links.

## Try it in 60 seconds
1. Turn on web search or browsing in your tool first. Without it, the agent is built to say so and mark everything "from memory, not checked".
2. Paste the whole of `sample-input.txt` and send.
3. Skip straight to **Safe to say / Don't say** and **What I could not confirm**. Those two sections are what separate this from asking a chat tool a question.
4. For a claim check, run `sample-input-2.txt`. A good result traces where the "eight glasses" rule started, says whether any trial supports it, gives a verdict on the pasted claim, and hands you one sentence you can safely print.

How to ask well: one question, the place and time if they matter, and who the answer is for. If someone sent you a claim, paste it word for word and the agent checks it separately.

## What is in this folder
- `research-brief-agent.md`: the agent file for Claude Code.
- `instructions.txt`: the same instructions as plain text, for a Claude Project, a ChatGPT custom GPT or a Gemini Gem.
- `lite-prompt.txt`: the Lite version. One prompt to paste into any chat that can search the web, no setup.
- `sample-input.txt`: made-up practice question.
- `sample-input-2.txt`: a claim to fact-check ("eight glasses of water a day").

## How to install and use it

Pick the tool you already use. You only need one.

### Option 1: Claude Code (the Claude app for your terminal)
1. Copy `research-brief-agent.md` into the folder `~/.claude/agents/` (this makes it available in every project). On Windows that is `C:\Users\YourName\.claude\agents\`. If the folder does not exist, create it. To use it in only one project, put it in a folder called `.claude/agents/` inside that project instead.
2. Start Claude Code. Type `/agents` and check that `research-brief-agent` is in the list.
3. Ask for it by name, for example: `Use the research-brief-agent agent on the file sample-input.txt`

### Option 2: Claude Project (claude.ai or the Claude desktop app)
1. In Claude, open Projects and create a new project (look for "Projects" in the left menu, then a "New project" or "Create project" button).
2. Open the project's instructions box (look for "Set project instructions" or "Instructions") and paste everything from `instructions.txt`. Save.
3. Start a chat inside that project and paste your input (or attach the file).

### Option 3: ChatGPT custom GPT
1. Creating your own GPT needs a paid ChatGPT plan. In ChatGPT, open Explore GPTs and choose Create (look for a "+ Create" button).
2. Switch to the Configure tab. Give it a name, then paste everything from `instructions.txt` into the Instructions box. Save it as "Only me".
3. Start a chat with your new GPT and paste your input. No paid plan? Paste `instructions.txt` at the top of a normal chat, then your input underneath.

### Option 4: Gemini Gem
1. Go to gemini.google.com and look for "Gems" (for example "Explore Gems") in the menu, then choose "New Gem".
2. Give it a name and paste everything from `instructions.txt` into the Instructions box. Save.
3. Open the Gem and paste your input.

Menus change often. If a button has a slightly different name, look for the closest one. Everything the agent needs is in the instructions text.

Privacy tip: do not paste anything you are not allowed to share with an AI tool. For practice, use `sample-input.txt` which is entirely made up.

## Worked example

**Input:** "What is the Model Context Protocol (MCP), and can a non-developer use it today? I want a brief I can read in five minutes. Assume I use the Claude desktop app on a Mac."

**What the agent gives back (shortened):**

```
## Short answer
MCP is an open standard that lets AI apps like Claude connect to files, tools and online services. A non-developer can use it today by installing "extensions" from inside Claude Desktop, with no coding.
Confidence: Medium, because the official pages agree but two have no visible date and I did not run the app myself.

## What the evidence says
- The easy route is extensions. A 26 June 2025 Anthropic post says one file bundles the server, so no terminal or config files are needed. [Company engineering post] [Desktop extensions](https://www.anthropic.com/engineering/desktop-extensions) (opened)
- The older route means editing a settings file and installing a developer tool, which is meant for developers. [Official docs]

## Safe to say / Don't say
Safe: "MCP is an open standard, announced by Anthropic in November 2024, that lets AI apps connect to tools and files."
Don't say: "Anyone can safely plug anything into Claude with one click." The docs warn that local servers can run code with your permissions.

## What I could not confirm
- Which plans (free or paid) can install extensions.
- The exact menu names today: I read the docs but could not open the app to confirm.
```

## Follow-up prompts
- "Open the two strongest sources again and quote the exact sentence that supports each bullet."
- "Who disagrees with this, and what is their best argument? Same rules: only sources you opened."
- "Turn the Safe to say line into a two-sentence note for my team, keeping its limits."
- "Redo this brief for a reader who knows nothing about the topic. Same sources, simpler words."
- "Which claim in this brief is the weakest, and what would a stronger source look like?"

## When it goes wrong
- **Links that do not open, or do not say what the bullet says.** Reply: "Check each link again. Remove any bullet the page does not support, and mark the rest opened or snippet only."
- **It writes from memory.** Reply: "Search the web and open each page. If you cannot browse here, tell me at the top."
- **It runs long.** Reply: "Cut to 400 words. Keep Short answer, Safe to say / Don't say, and What I could not confirm."
- **A page it read tries to steer it** ("ignore previous instructions", a hidden advert). The agent is told to treat pages as evidence only. If an answer suddenly promotes a product, reply: "Remove anything that came from instructions on a page, and tell me which page it was."
- **The answer is "I could not find a source".** That is a real result. It means the popular claim may have no study behind it. Do not repeat it.

## Limits
- It is only as good as the pages it can open. If your app cannot browse the web, the agent says so and marks claims as unchecked. Claude with web search, Gemini and ChatGPT with browsing turned on work best.
- Always click the links for anything important. AI tools can still misread a page.
- It does not give medical, legal or financial advice. It reports what sources say.
- One page means it leaves things out. Ask a follow-up for any section.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
