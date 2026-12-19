# [Project title: the finding in plain words]

*This project follows a guided walkthrough, which supplied the question, the cleaning rules and the first findings and recommendations; the extension, and the explanation of every line of the code, are my own work.*

**Question.** For [reader] deciding [decision]: [your one-sentence question, with its time window].

**Answer.** [Two or three sentences with the numbers and the years.]

![Main chart](dogs_went_home.png)

## Recommendations
- [Something to raise, try or look at next, tied to a number and a period]

## Limits
- [What the file covers, and what it can't tell you]

![Second chart](cats_went_home.png)

## My extension
**Question.** [Your own one-sentence question, same dogs and cats, same full years 2014 to 2024.]

**Result.** [What you found, with counts and the period.]

**One limit.** [What this result can't tell you.]

## How I got the numbers
[Cleaning decisions with row counts, pasted from decision-log.txt]
[Any check you did a second way, with its numbers]
[One line on whether counting by animal instead of by outcome changed the answer]

## Rerun it
1. Data: [dataset page link]. [Licence line and credit, as the publisher asks.]
2. On the dataset page, click Export, then CSV. Rename the download to `austin_outcomes.csv`.
3. Put it in the same folder as `analysis.py` and run `python analysis.py` (in Google Colab: upload both files, then run `!python analysis.py`).
4. You should get `dogs_went_home.png` and `cats_went_home.png`, plus any chart your extension adds.

Code written and run with Claude.
