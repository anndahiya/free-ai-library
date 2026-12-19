# StackNotes: Chrome extension for Substack Notes

**Grab it:** download [`stacknotes-free-v0.3.0.zip`](stacknotes-free-v0.3.0.zip) (the green "Code" button on GitHub won't load in Chrome, use this zip).

StackNotes is a side panel in Chrome that turns YOUR Substack into a steady stream of Notes.

**What makes it different**
- **It learns from your own Substack.** Connect your publication and it pulls in your public posts (up to 500), so every Note idea comes from things you actually wrote, with the source post attached.
- **It learns your voice as you go.** Tell it your voice, audience and niche once (paste a few writing examples). Every draft you approve or reject teaches it what sounds like you.
- **Turn one post into many Notes.** Pick a post or type a quick idea, get a batch of Note drafts in different formats and lengths.
- **Your whole Notes workflow in one place.** A Notes library, edit-and-approve review, warnings before you post, and suggested times to schedule.
- **Any AI, your choice, or none at all.** Use your own key for OpenAI, Claude, Gemini or OpenRouter, or run it completely free with no key using a model on your own computer (Ollama).
- **Private.** No account, nothing to pay me. Everything stays in your browser, and your key only goes to the AI company it belongs to.
- **It never posts for you.** The final Publish or Schedule click on Substack is always yours.

## Install (free, about 5 minutes)


You do not need to know how to code. It takes about five minutes.

### 1. Download and unzip

1. Download `stacknotes-free-v0.3.0.zip`.
2. Double-click the file to unzip it. You get a folder called `stacknotes-free-v0.3.0`.
3. Move that folder somewhere it can stay, for example your Documents folder. Chrome loads the extension from this folder, so do not delete it later.

(Use the release zip, not GitHub's green "Code → Download ZIP" button. That one is the source code and will not load in Chrome.)

### 2. Add it to Chrome

1. Open Chrome and type `chrome://extensions` in the address bar, then press Enter.
2. Turn on **Developer mode** (switch in the top-right corner).
3. Click **Load unpacked** (top-left).
4. Pick the `stacknotes-free-v0.3.0` folder (the one that has `manifest.json` inside) and click **Select**.
5. StackNotes now shows in your extensions list. Click the puzzle-piece icon in Chrome's toolbar and pin StackNotes so it is easy to find.
6. Click the StackNotes icon. The side panel opens.

Chrome may show a note about developer-mode extensions when it starts. That is normal for extensions installed this way.

### 3. Choose your AI

Open the StackNotes side panel and go to **Settings → AI**. Pick one from the dropdown:

| Choice | What you need | Where to get it |
|---|---|---|
| **OpenAI** | An API key starting with `sk-` and a little prepaid credit | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) |
| **Claude (Anthropic)** | An API key starting with `sk-ant-` and prepaid credit. A Claude.ai chat subscription does not include API access. | [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys) |
| **Google Gemini** | An API key. Has a free tier with daily limits. | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) |
| **OpenRouter** | An API key starting with `sk-or-` and credit. One key works for models from many companies. | [openrouter.ai/keys](https://openrouter.ai/keys) |
| **Ollama (free, on your computer)** | No key. Install Ollama, then download a model, for example `ollama pull llama3.2` in Terminal. Needs a reasonably recent computer. | [ollama.com/download](https://ollama.com/download) |
| **Other (OpenAI-compatible URL)** | The service's API URL, model name and key if it needs one. Works with LM Studio, Groq, Mistral, Together and similar. | Your provider |

Then:

1. Paste your key (if your choice needs one). Change the model only if you want to; each provider has a sensible default.
2. Click **Save**. StackNotes checks the connection right away and tells you if it works.
3. Use **Test connection** any time to check again, or **Clear key** to remove a key.

Keys are stored only in this browser on this computer, and each key is sent only to the company it belongs to. Treat a key like a password: do not share it or post it anywhere.

### What it costs

StackNotes itself is free. With OpenAI, Claude, Gemini or OpenRouter, each batch of Notes costs whatever that company charges for the words sent and received. With their smaller models (the defaults) a batch of a few Notes is usually well under one cent and at most a few cents; bigger models cost more. Most writers spend less than a dollar or two a month. Check exact prices on the provider's pricing page. Ollama is completely free because it runs on your computer, but drafts can take longer and small models write less well.

Writing Notes by hand, the Notes library and scheduling do not use AI and cost nothing.

### If something goes wrong

StackNotes explains every problem in plain words. The common ones:

- **"did not accept your API key"**: the key was mistyped, deleted or belongs to a different provider. Create a new one and paste it again.
- **"out of credit or reached its spending limit"**: add credit or raise the limit with your provider.
- **"limiting requests right now"**: wait a minute and try again, or ask for fewer Notes at once.
- **"cannot use the model"**: pick another model in **Settings → AI**.
- **"could not reach Ollama"**: open the Ollama app and try again. If it says a model is missing, run the `ollama pull` command it shows.

### Updating

Download the new zip, unzip it, and replace the old folder with the new one (same location). Then go to `chrome://extensions` and click the reload arrow on StackNotes. Your Notes and settings stay.
