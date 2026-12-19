# Career Coach App

A single web page (`career-coach-app.html`) that works like a career coach you can talk to: mock interviews, negotiation strategy, building a promotion case, career check-ins, career pivots, job loss, workplace conflict, or any situation you describe yourself. It can remember your profile and your past sessions, so each session builds on the last.

**Who it is for:** anyone comfortable following setup steps who wants a longer, more structured coaching conversation than a one-off chat. You do not need to write code.

## What you need first (please read)
This app is **not free to run**, and it is not powered by a Claude or ChatGPT subscription.

- It sends your messages to Anthropic's API using **your own API key**. Get one at https://console.anthropic.com. That is a separate pay-as-you-go account from a claude.ai subscription: you add a small amount of credit and each conversation uses a little of it.
- Typical cost is small per session (a normal back-and-forth conversation), but long sessions with a lot of pasted text cost more. Set a low monthly spend limit in the console when you create the key.
- The page needs an internet connection and a recent version of Chrome, Edge or Safari. Voice mode uses your browser's built-in speech tools and works best in Chrome or Edge.

## How to use it
1. Download `career-coach-app.html` and double-click it. It opens in your browser. Nothing is installed.
2. Paste your API key into the key box. The key is **not saved**: you paste it again each time you open the page. It is only sent to Anthropic.
3. Choose where your profile and history should be saved:
   - **This browser, no setup.** Works instantly. If you clear your browser data or switch computers, it is gone, so use "Download backup" after any session that matters, and "Load a backup" to bring it back.
   - **Your own free Firebase project.** Survives clearing your browser and works on any device. Steps are below.
4. Optional: click Edit under "Your profile" and write your background, current role and goals. The coach reads this at the start of every session.
5. Pick a mode (for example Mock Interview) and start talking. Choose Text Chat or Voice Chat. When you are done, click "Save & end session" so it is kept for next time.

## Setting up your own Firebase storage (optional, about 5 minutes)
Firebase is a free Google service. You only need this if you want your profile saved across devices.
1. Go to https://console.firebase.google.com and sign in with a Google account. Click "Add project", name it anything, and skip Google Analytics.
2. In the project, open Build > Authentication > Get started, open the Sign-in method tab, and turn on **Anonymous**.
3. Open Build > Firestore Database > Create database. Choose a location. Then open the Rules tab and replace the rules with the following, so only your own signed-in session can read and write your data, then Publish:
```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{collection}/{userId}/{document=**} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
  }
}
```
4. Click the gear icon > Project settings. Under "Your apps" click the web icon (</>), register an app, and copy the `firebaseConfig` object it shows (the part inside the curly brackets, including them).
5. In the Career Coach page, choose the Firebase option and paste that block into the box. You paste it each time you open the page.
Note: because sign-in is anonymous and tied to your browser, a different browser or device starts a new empty profile unless you load a backup. The Firebase option protects you from clearing your browser data on the same device; use the backup buttons to move between devices.

## What it is not
- It is not a person. It is an AI coach and can be wrong or too confident. Treat advice on pay, contracts or legal matters as a starting point and check it.
- It is not private from Anthropic: your messages go to Anthropic's API when you chat. Do not type passwords, account numbers or other people's private details.

## What is inside the file
Everything is in one HTML file: the page, the coach's instructions for each mode, and the code that talks to the API. You can open it in a text editor to read or change the coach's instructions.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
