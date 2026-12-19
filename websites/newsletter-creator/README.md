# Newsletter Landing Page Kit

**What you get:** A loud, friendly one-page sign-up page: a headline that says what arrives and when, a sign-up box that works, a "what's inside" strip, recent issues, an about block and an FAQ. The page has one job, and every part pushes toward it.

**Before:** "subscribe to my newsletter" in your bio, pointing at a generic platform page that says nothing about why.
**After:** one link that tells a stranger exactly what lands in their inbox, shows a real issue, and takes their email in one step.

## Which one is for me?

- **Lite (`lite.html`):** one screen with your name, one line, and one button. Edit about ten values and you are done in 5 minutes, no AI needed. Pick this if you need a link today.
- **Advanced (`index.html`):** the full page with every section, a working form and the AI recipe that fills it in for you. Pick this if the page has to win someone over.
- Both look like the same brand, so you can start with Lite and move up later.

One folder, one file to edit, nothing to install. No fonts, scripts or trackers are loaded from anywhere else, so the page opens fast and keeps working offline. The newsletter in the template, The Sunday Spark, and its writer are made up. Every word is example text for you to replace.

## What's inside

- `index.html`: the full website. Double-click it to see it in your browser.
- `lite.html`: the one-screen version. Its own short CONFIG block is at the top. To use it as your site, see "Lite in 5 minutes" below.
- `build-my-site-prompt.md`: the recipe. Paste it into Claude, ChatGPT or Gemini and it interviews you, then writes your CONFIG block.
- `404.html`: a small "page not found" page. Hosts pick it up automatically.
- `preview.png`: what the page looks like on a desktop screen.

## Lite in 5 minutes

1. Open `lite.html` in a text editor. Change the values in the CONFIG block at the top. To drop a line, empty it (`""` or `[]`).
2. Change the title and description lines just above it.
3. Double-click the file to check it. Then rename the big `index.html` to `full.html`, rename `lite.html` to `index.html`, and put the folder online (see "Put it online for free").

The button opens an email to you, or goes to the link you put in `buttonUrl`. There is no form to set up.

The rest of this page is about the Advanced version.

## How it works: one block called CONFIG

Open `index.html` in any text editor (Notepad, TextEdit, VS Code). Near the top is a block that starts with `var CONFIG = {`. **Every word on the page comes from that block.** Change a value, save, refresh the browser.

Three rules:

1. Keep the quote marks and commas where they are. Change only the text between the quote marks.
2. **To remove something, empty it:** `""` for text, `[]` for a list. That part of the page disappears cleanly. There is nothing to delete in the code below.
3. Put *stars* around words in the headline to highlight them.

If the page ever shows "This page could not load its CONFIG block", a quote mark or comma went missing in your last edit. Undo it, or paste the block into an AI and ask "find the typo".

| Part of the page | Comes from | Hidden when |
|---|---|---|
| Headline, intro | `headline`, `intro` | never |
| Fact chips and scrolling strip | `promise` | the list is empty |
| Reader count | `readers` | empty (leave it empty until the number is real) |
| "Read a sample issue" link | `sampleIssueUrl` | empty |
| Free extra line | `bonus` | empty |
| Sign-up box | `formEndpoint` or `subscribeUrl`, else `email` | all three empty |
| What's inside | `inside` | the list is empty |
| Recent issues | `issues`, `archiveUrl` | the list is empty |
| Reader quotes | `quotes` | the list is empty |
| About you | `author`, `about`, `photo`, `links` | `about` is empty |
| FAQ | `faq` | the list is empty |

`accent` is your colour as a hex code. Pick any colour; the page adjusts button and link text by itself so it stays readable.

## Quick start (about 10 minutes)

1. **Fill in CONFIG.** By hand, or let the recipe do it (next section).
2. **Edit the four HEAD FACTS lines** just above CONFIG (title, description, and the two `og:` lines) so they say the same as your page. Search engines and link previews read these.
3. **Double-click `index.html`** and check it. Make the window narrow to see the phone layout.
4. **Put it online** (see below), then come back and do the "After it is online" list.

## Let AI fill it in (the recipe)

Typing "make me a website" into an AI gets you a page full of confident guesses: invented numbers, made-up testimonials, a headline that could be anyone's. The recipe does it the other way round.

1. Open `build-my-site-prompt.md`, copy everything below the line, and paste it into Claude, ChatGPT or Gemini. If you have a CV, bio or old page, paste it underneath.
2. The AI asks you up to nine questions. Answer in one reply. "None" and "skip" are fine answers.
3. It sends back your **CONFIG block**, the four **HEAD FACTS** lines, a **Still to do** list and two other headline options.
4. In `index.html`, select the old block from `var CONFIG = {` down to the closing `};` and paste the new one over it. Paste the four head lines over the old ones. Save and refresh.

What the recipe will not do, on purpose: invent a number, a quote, a client or a link. If you did not say it, that part of the page stays hidden and shows up under "Still to do" instead. If you ask it to "just make something up for now", it will say no and tell you why.

Want changes afterwards? In the same chat, say "make the headline plainer" or "add this project: ..." and it sends the whole block again.

## Make the sign-up box work

Out of the box, with only your `email` filled in, the form opens the visitor's own email app with their message ready to send. That works with no setup, but some visitors have no email app on the device they are using.

For a form that sends from the page itself (about 3 minutes):

1. Create a form at a form service such as Formspree, Basin or Getform. Free plans are enough for a personal site.
2. It gives you an address that starts with `https://`. Paste it into `formEndpoint` in CONFIG.
3. Put the site online, send yourself a test message and check it arrives. New sign-ups arrive in your inbox, or go straight into your email tool.

The form has a hidden trap field that catches most spam robots, checks the email address before sending, and tells the visitor clearly whether the message went through. If sending fails, it shows your email address as a fallback.

## Already use Substack, beehiiv, Kit or Mailchimp?

You have two good choices:

- **Easiest:** paste your sign-up page address into `subscribeUrl`. The sign-up box becomes one big button that opens it. Nothing else to set up.
- **Keep people on your page:** most tools give you a "form action" address in their embed settings. Paste that into `formEndpoint` and the built-in box sends emails straight to your list. The box sends a field called `email` (and `name` if you set `askName: true`). If your tool expects other field names, use `subscribeUrl` instead.

Make `thanksText` match what really happens. Only mention a confirmation email if your tool sends one.

## Put it online for free (about 10 minutes)

**Easiest: Netlify Drop**

1. Go to app.netlify.com/drop and sign up (free).
2. Drag this whole folder onto the page.
3. About a minute later you get a live address. Rename it under Site settings, or connect your own domain there.

To update later: change the file, then drag the folder onto the "Deploys" page of your site.

**Also free: GitHub Pages**

1. Create a new public repository on github.com and upload the files from this folder.
2. Go to Settings, then Pages. Under "Branch" choose `main` and Save.
3. Your address appears on that page after a minute or two.

**After it is online (5 minutes, do not skip)**

1. In `index.html`, use Find and Replace to change every `YOUR-SITE-ADDRESS` to your real address without `https://` (for example `yourname.netlify.app`), and set `siteUrl` in CONFIG to the full address with `https://`.
2. Make a share picture: a 1200 x 630 image saved as `share.png` in the folder. A screenshot of the top of your page works well. This is the picture people see when you post your link.
3. Upload again, then open the site on your phone and send yourself a message through the form.
4. Paste your link into a chat with a friend and check the preview shows your title and picture.

## Good to know

- **Accessibility is built in:** readable contrast, full keyboard use, a skip link, labelled form fields, and animation switched off for people who ask their device for less motion. Keep it that way by describing any picture you add.
- **Privacy:** the page sets no cookies and loads nothing from other sites. If you add analytics yourself, tell your visitors.
- **Limits:** it is one page. There is no blog, no shop and no login. For most people that is the point.
- **Honesty:** numbers, quotes and client names on your page should be ones you can back up. An empty section is invisible. A made-up one gets found.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
