# DS in Python Notes

A **search-first** set of open-book notes for COMP30760 Data Science in Python.

**Live site:** https://keelanmurphy11.github.io/DataScienceInPythonNotes/ (GitHub Pages, branch `main`, folder `/ (root)`)

Unofficial student notes written from the lecture slides and lab notebooks. If anything here disagrees with the course material or the exam instructions, the course material wins.

## How to use it

Press `/`, then type what you want to do ("remove duplicates"), the exam wording ("percentage of rows with missing values"), a function name (`groupby`) or paste the last line of an error message (`KeyError`). Spelling mistakes are fine. Every result shows a snippet of the code and its real output. Each page has: the exam wording it answers, a plain-English explanation, code you can copy with its real output and plots, common mistakes, a ready-made Markdown sentence for the answer, and links to related pages.

Start with **Exam plan** and **The 8 habits** on the home page.

## What is inside (415 entries)

| Topic | What it covers |
| --- | --- |
| Start here | exam-day plan, notebook skeleton, Markdown answer templates, exam wording to recipe map, habits, "I am stuck" ladder, study plan |
| Clean and prepare data | missing values, duplicates, data types, cardinality, outliers, scaling, encoding |
| Look at, select and filter | head/shape, loc/iloc, filters, sorting, new columns |
| Count, group and combine | value_counts, groupby, named aggregation, crosstab, pivot, merge |
| Dates and time series | to_datetime, resample, rolling, shift, describing patterns |
| Plotting | which chart, labels, bar/hist/scatter/box/line, subplots, how to describe a plot |
| Modelling | correlation, linear regression, KNN, trees, split, accuracy, confusion matrix, CV, overfitting |
| Text mining | CountVectorizer, TF-IDF, stop words, n-grams, similarity, text classification |
| Load and save data | CSV/TSV/URL, JSON, XML, pickle, file handling, encodings |
| Python basics | lists, dicts, loops, functions, f-strings, errors |
| Concepts | the definitions and "discuss" topics from the lectures |
| Errors | about 50 error messages with the cause and the fix |
| Exam | the sample exam part by part, and worked walkthroughs of 9 practice sets and 2 mock exams |

Every code example is **run when the site is built**, so the outputs and plots you see are real (pandas 3, scikit-learn 1.9). See *Version differences* in the site for older pandas.

## Rebuild

```bash
pip install -r requirements.txt
python src/build.py          # runs every example, writes index.html (about 15 s with the cache, a few minutes without)
python src/build.py --fast   # reuse cached outputs
```

* `content/*.txt` holds the entries. One entry looks like:

```
=== group-mean-by | Mean of a column for each group
topic: group
sub: Group
data: clean              # which practice data the code runs on (raw, clean, cleandt, text, orders, stocks, none)
level: Essential
tags: average per group, group by and mean   # search phrases: add the ways YOU would search
exam: Plot how the total sale amount relates to region   # exam wordings this answers
err: KeyError                                   # error messages this answers
plain: Plain-English explanation.
```python
df.groupby("region")["sale_amount"].mean()
```
note: Something good to know.
md: A sentence to paste into a Markdown cell.
see: group-agg-named, crosstab-basic
```

* `src/addtags.py` appends extra search phrases to existing entries (edit the `TAGS` dict, run it, rebuild).
* `src/gen_walkthrough.py` regenerates `content/97_walk.txt` from `practice/solutions/*.ipynb`.
* `src/build.py` also holds the synonym list used by search (`SYN`).
* `tests/battery*.py` run a few hundred example searches in a headless browser and report where the right page ranks (`python tests/battery.py $PWD/index.html`).
* `archive/old-site/` is the previous single-page Markdown version.

The build reports any code example that fails and any broken cross-link (both should be 0).
