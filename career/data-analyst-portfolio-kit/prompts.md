# Prompts, in order (paste them into Claude after uploading austin_outcomes.csv)
Data: the HISTORICAL Austin Animal Center Outcomes dataset (Oct 2013 to May 2025), not the newer one that starts May 2025. Click Export, choose CSV, then rename the download to austin_outcomes.csv.
Plan note: a long, file-heavy project like this can use up the Free plan's limits partway through; the $20/month Pro plan has more room. On Free, try a smaller sample (one year).

1. Describe the file
"Don't analyse anything yet. List every column with a few example values, and tell me what you think one row represents."

2. Push on your question (fill in your own question and reader)
"Here's my rough question and who it's for. Using only the columns in this file, tell me which parts of it this file can't answer, and for the parts it can answer, what she would do differently depending on the answer."

Decision log: a plain text file (Notepad, TextEdit, or a Google Doc) called decision-log.txt. Add a line each time you decide something, with the row count it left. See decision-log.txt in this folder for an example.

3. Cleaning (one at a time)
"How many rows are there, and how many different animal IDs?"
"How many values are missing in each column?"
"What are the most common breeds in Other, how many rows are Other, and how do those animals' outcomes end?"
"List every Outcome Type value with its row count and the first year it appears."
"Using the pandas library, apply these rules together: remove the rows where Outcome Type is blank, keep only dogs and cats, count Return to Owner and Rto-Adopt as went home, and make a year column from the first four characters of DateTime. Show me how many rows are left after each step." (you should see 173,775, then 173,729, then 163,865; if yours differ, ask Claude which rule it applied differently)
"Explain the code you just ran, line by line, in plain English."
"What share of dogs went home as things stand, counting Return to Owner and Rto-Adopt, for all years and for 2024? Show me the counts and the code you ran."
"Change just the line that decides what counts as going home so only Return to Owner counts, and rerun the dog share for all years, for 2024 and for 2014." (then put it back)
"What are the first and last dates in the file, and how many dog and cat rows fall in 2013 and in 2025?"
"Keep only the full years 2014 to 2024, and show me how many rows are left." (you should see 156,201)

4. The answer
"For dogs and for cats separately, what share of outcome rows went home, counting Return to Owner and Rto-Adopt, across the cleaned data? Show me the counts and the code you ran."
"Now count by animal instead of by outcome: of all the different dogs, and of all the different cats, what share went home to their owner at least once?"
"For dogs and for cats, what share of outcome rows went home in each full year from 2014 to 2024? Show me the counts."
If a number comes back without code, ask: "Run the code on the file and show me the code and its output."

5. Charts
"Make a line chart of the share of dogs leaving the shelter that went home, by year, for the full years 2014 to 2024, with the year along the bottom and the percentage up the side starting at zero. Use this title, and save it as a PNG."

(Cats: ask for the same chart for cats, with a title that states the finding, for example "Few cats leaving the shelter went home: 4.9% in 2014, 2.9% in 2024.")

6. One script
"Combine every step we've done, from reading the CSV through each cleaning rule to saving both charts, into one Python script called analysis.py. It should read austin_outcomes.csv from the same folder, need nothing typed after its name, and save the charts as dogs_went_home.png and cats_went_home.png next to it. Put a comment above each cleaning rule saying what it does, and print how many rows are left after each one."
Then download analysis.py and both PNGs from the chat into one folder, austin-shelter-returns, with your decision-log.txt.

7. Your own extension (after the charts, before you publish)
Pick one new question this same file can answer, with the same dogs and cats and the same full years 2014 to 2024. First ask: "Here's my rough question and who it's for. Using only the columns in this file, tell me which parts of it this file can't answer." Write your prediction down, then ask Claude to run it and show you the counts and the code. Add any new rule and its row count to decision-log.txt, and add a My extension section to the README. Ask Claude to add the step to analysis.py and download the new version.

Your folder before GitHub:
austin-shelter-returns/
  analysis.py
  dogs_went_home.png
  cats_went_home.png
  decision-log.txt
  (austin_outcomes.csv stays on your computer; the README says where to download it)

What you should see (2014 to 2024, Return to Owner + Rto-Adopt): dogs about 25% (22,728 of 90,003 rows), cats about 4.5%; dogs 27.9% in 2014 to about 15% in 2024; cats 4.9% to 2.9%.
