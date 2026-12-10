# Data Science Notes

A **search-first** set of notes for Data Science in Python: the pandas, plotting, modelling, text-mining and date/time syntax you need to solve a question, with plain-English explanations, runnable code and the real output.

**Live site:** https://keelanmurphy11.github.io/DataScienceInPythonNotes/ (GitHub Pages, branch `main`, folder `/ (root)`)

Unofficial student notes written from the lecture slides and lab notebooks. If anything here disagrees with the course material, the course material wins.

## How to use it

Press `/`, then type what you want to do ("remove duplicates", "days between two dates", "merge two dataframes"), a function name (`groupby`) or paste the last line of an error message (`KeyError`). Spelling mistakes are fine, and you do not need to know the technical word: every entry carries a line of small print ("Also searchable as ...") with the plain-language ways people describe it, and the results page suggests **Related searches** to click. If you are not sure what the thing is called, the home page has a **Not sure what it is called?** section with eight "Which one do I need?" guides (combine tables, missing values, chart type, model, and so on). Every result shows a snippet of the code and its real output. Each page has: a plain-English explanation, code you can copy with its real output and plots, common mistakes, and links to related pages.

Start with **The 8 habits** and **Quick lookup** on the home page. The **Common jobs** panel lists the usual tasks and where the code is.

## What is inside (615 entries)

| Topic | What it covers |
| --- | --- |
| Basics and quick lookup | habits, the setup cell, version differences, search tips, "I want to..." quick lookup, topic index, "Which one do I need?" guides |
| Python basics | lists, dicts, loops, functions, f-strings, errors |
| Load, save and file formats | CSV/TSV/URL, JSON, XML, pickle, file handling, encodings |
| Look at, select and filter | head/shape, loc/iloc, filters, sorting, new columns |
| Clean and prepare data | missing values, duplicates, data types, cardinality, outliers, scaling, encoding |
| Count, group and combine | value_counts, groupby, named aggregation, crosstab, pivot, merge |
| Dates and time series (90) | date types, the plain Python `datetime` module (create, parse, format, `timedelta`, calculations, time zones), durations in minutes between two timestamps, format codes, messy and mixed formats, Unix time, `.dt` parts, strftime, Timedelta and age, DateOffset, `date_range`, time zones, business days, relative filters (last 30 days, year to date), group by month/weekday/hour, seasonal profile, hour-by-weekday heatmap, resample (aggregations, week anchors, upsampling), gaps and checks, running totals, rolling windows, lags and time-based train/test splits, spikes, growth and CAGR, trend/seasonality, autocorrelation, date features for models, simple forecasts, readable date axes, marked events, use cases (monthly report, late deliveries, stock risk) and an index that maps each date task to its entry |
| Plotting | which chart, labels, bar/hist/scatter/box/line, subplots, annotations |
| Modelling and evaluation | correlation, linear regression, KNN, trees, split, accuracy, confusion matrix, CV, overfitting |
| Text mining | CountVectorizer, TF-IDF, stop words, n-grams, similarity, text classification |
| Data science concepts | definitions and discussion topics from the lectures |
| Errors and warnings | about 55 error messages with the cause and the fix (including duplicate labels, shapes not aligned, format codes, empty train set) |
| Full solutions (51 + 6) | complete model answers that start "Full solution: ..." (question, plan, step-by-step code with real output, the sentence for the Markdown cell, common mistakes): the car sales task in all its parts, counting, groups and tables, cleaning and preparing data, plots, dates and time series, regression and classification, text mining, Python functions and JSON/XML/file handling; searching `full solution` lists them all, `full solution: count` (or `missing`, `plot`, `time series`, ...) narrows them. Also includes the 6 worked-project solutions |
| Lab tasks (22 full solutions + 18 technique entries + the index) | every task of labs 1 to 9 (JSON and XML from the web, cleaning without pandas, Olympics medals, triathlon, plots, happiness regression, music KNN, language detection, stock prices), listed in the "Lab tasks index" (search `lab 4`): full solutions in the "Lab tasks: ..." groups plus the technique entries they use (urllib download, key checks, printing tables, plain-Python cleaning, `observed=False`, plot arguments, ranked correlations, 2-D regression input, confusion-matrix plot, feature subsets, language detection, year selection, float format) |
| Worked practice questions | full worked solutions to 9 practice sets and 2 larger worked projects |

Every code example is **run when the site is built**, so the outputs and plots you see are real (pandas 3, scikit-learn 1.9). See *Version differences* in the site for older pandas.

## Rebuild

```bash
pip install -r requirements.txt
python src/build.py          # runs every example, writes index.html (about 15-25 s with the cache, a few minutes without)
python src/build.py --fast   # reuse cached outputs
```

* `content/*.txt` holds the entries. One entry looks like:

````
=== group-mean-by | Mean of a column for each group
topic: group
sub: Group
data: clean              # which practice data the code runs on (raw, clean, cleandt, text, orders, stocks, none, or a lecture file: world, penguins, tips, startup, names, rain, births, airline)
level: Essential
tags: average per group, group by and mean   # search phrases: add the ways YOU would search
ask: Which region has the highest average sale?   # a question this answers (searchable, not displayed)
err: KeyError                                   # error messages this answers
plain: Plain-English explanation.
```python
df.groupby("region")["sale_amount"].mean()
```
note: Something good to know.
mistake: df.groupby("region").mean -> df.groupby("region").mean()
see: group-agg-named, crosstab-basic
````

* `content/aka/*.txt` holds the plain-language search phrases ("aka") for every entry, one line per entry: `entry-id: phrase; phrase; ...`. Add the way YOU would describe the task and rebuild; the build shows them as the small print on cards, topic lists and entry pages, and search weights them just below the title and tags. The build reports any entry with no aka line (`NO AKA`) and any id that does not exist (`BROKEN AKA`).
* `src/addtags.py` appends extra search phrases to existing entries (edit the `TAGS` dict, run it, rebuild).
* `src/make_extra_data.py` creates the seeded practice files in `data/` (world data, penguins, tips, startup, rainfall, names, births, airline) that stand in for the lecture datasets: the numbers are close to the lectures' but not identical.
* `src/make_lab_data.py` writes the stand-in lab files in `data/lab_*` (Europe JSON, contacts XML, restaurants, Olympics, triathlon, happiness, music, social media posts, two stock files). The real lab files sit on a university server that cannot be reached when the site is built, so the build maps the short file names and the `mlg.ucd.ie` addresses used in the labs (`FIXTURE_FILES`, `URL_MAP`, and a patched `urllib.request.urlopen` in `src/build.py`) to these copies. File names, columns and the kinds of mess match the labs; the numbers are made up, and every lab entry says so.
* `src/make_trip_data.py` writes `data/scooter_trips.csv` (420 made-up scooter trips with a `start_time` and an `end_time` stored as text, plus deliberate problems: missing end times, end before start, trips longer than a day, trips that cross midnight). It is the practice data for the duration entries (`dur-*`, `fs-dur-trips`).
* `src/make_sample_cars.py` writes `data/cars_sample.tsv`, a stand-in for the real `cars.tsv` (which cannot be downloaded when the site is built): row counts, make/model/transmission/fuel/region totals and monthly counts come from the figures printed in a real run, while mileage, prices, ages and days are simulated. The build redirects `pd.read_csv("http://mlg.ucd.ie/modules/python/sample/cars.tsv", sep="\t")` to this file, so the code shown in the "Full solution" entries for the car sales task is exactly what a student types, and the counts match, but prices and mileage figures will differ from the real file.
* `src/gen_walkthrough.py` regenerates `content/97_walk.txt` from `practice/solutions/*.ipynb`.
* `src/build.py` also holds the synonym list used by search (`SYN`) and the order of the sub-sections on a topic page (`SUB_ORDER`).
* `tests/battery*.py` and `tests/battery_time.py` run about 1,300 example searches in a headless browser and report where the right page ranks (`python tests/battery.py $PWD/index.html`). Only the first run of a new battery is an honest estimate (the set is then tuned against). First-run results on fresh sets of vague, plain-language searches: battery 7 64% top-1 / 84% top-3, battery 8 61% / 76%, battery 9 66% / 91%. After tuning, the whole set scores about 86% top-1 and 100% top-3, but that figure is no longer independent. `tests/battery10.py` (50 queries for the unstack/normalize explanations and the "full solution" searches) runs with `python tests/run_battery.py battery10 -v`: 86% top-1 and 100% top-3 on its first run. The "full solution" search is a special case in `src/app.js` (`search()` wraps `searchCore()`): the phrase `full solution` (also `complete solution`, `worked solution`, `model answer`) switches to listing only full-solution entries, and any other words narrow them. Full solutions are ranked below the ordinary recipes for queries that do not ask for them, so they do not crowd out the short recipes. `tests/battery11.py` (87 lab-task queries written in the labs' own wording) scores 83% top-1 and 100% top-3; full solutions of the labs are damped less than other full solutions (factor 0.5 instead of 0.35 in `searchCore`) because lab wording matches them exactly, and the words `lab` and `labs` count as asking for solutions. `tests/visual.py` takes screenshots on desktop, mobile and dark mode.

The build reports any code example that fails and any broken cross-link (both should be 0).
