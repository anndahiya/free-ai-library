# Ontology Starter Kit

▶ **Watch the walkthrough:** [Ontology starter kit walkthrough](https://www.youtube.com/watch?v=DIRcJBbRRUo)

A guide and a ten-tab workbook for mapping what your organization's data means: the terms people use, the things they refer to, how those things connect, the rules that must hold, and where each one lives in your systems. Useful before you let an AI agent answer questions about your business numbers.

**Who it is for:** analysts, data and product people, and anyone whose team argues about what "customer" or "active user" means.

## What is in this folder
- `ontology-starter-kit-guide.pdf`: a three-page guide. How taxonomy, ontology, semantic model, semantic layer and knowledge graph fit together; the families of relationships and the behaviors you mark on them; and one question worked start to finish.
- `ontology-starter-workbook-blank.xlsx`: the empty workbook. Each tab has a gray example row to show the format.
- `ontology-starter-workbook-university-example.xlsx`: the same workbook filled in for a university, so you can see good entries.
- `build-it-automatically-with-ai-guide.pdf`: a 24-page step-by-step companion for when you want AI to draft the ontology for you instead of filling the workbook by hand. It walks through installing NVIDIA's open-source Auto Ontology on a sample company, checking what it drafts, and then taking that draft into a catalog where the right people review and approve it before an AI agent relies on it. It is more technical than the rest of the kit: you will need Docker, a terminal and a free NVIDIA API key. Skip it until you have tried the workbook.

## How to use the workbook (start with the guide)
1. Read the guide, pages 1 and 2.
2. Open the blank workbook in Excel, or upload it to Google Sheets and choose File > Make a copy. Keep the University Example open next to it.
3. Pick one business question you cannot answer today. Do not model the whole business.
4. Fill the tabs in order: Terms, Concepts, Relationship types (read it, add your own if needed), Relationships, Rules, Data mapping, Metrics, Graph facts, Change log.
5. Check yourself against the red flags on page 3 of the guide: every relationship saying "is a kind of" means you have a taxonomy, not yet an ontology; an empty Data mapping tab means no query or AI will ever use it.

## Speed up the first draft with AI
Paste your table and column names into any AI chat with this prompt, then correct what it drafts:

> Here are my table and column names: [paste]. Using the tabs Terms, Concepts, Relationships and Rules, draft rows for each. Use only these relationship types: [paste the Relationship types tab]. Flag anything you're guessing from names alone.

Always have someone who knows the business check the draft. Table names alone do not tell the AI what a word means to your company.

## Limits
- The workbook does not connect to your database. It is the plan you and your team agree on.
- The University Example is made up and meant to show the format, not to be copied.

---
Chai & AI · Aanchal Dahiya — YouTube: https://www.youtube.com/@its_aanchal_dahiya · Substack: https://chaiandai.substack.com · LinkedIn: https://www.linkedin.com/in/aanchaldahiya
