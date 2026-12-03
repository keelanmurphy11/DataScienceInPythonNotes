# COMP30760 Exam Notes: Quick Lookup

Dec 1, 2026 · @Keelan Murphy

## Start here: jump table

**How to use this document in the exam.** Press **Ctrl+F** (Cmd+F on a Mac) and search a keyword from the question (`rolling`, `crosstab`, `cardinality`, `resample`), or a section number such as `7.6`. Or find the question wording in the tables below: each row gives the section and the shortest working line. All code is written for a DataFrame called `df`.

**First three minutes of the exam:** read all three tasks, build the notebook skeleton from Section 1.3, load the data (Section 2.1), run the first-look cells (Section 2.2). Then follow the tasks in order.

### Sections at a glance

| Section | Open it when you need to... |
| --- | --- |
| 1. Exam rules, workflow, templates | Plan the time, structure the notebook, write the Markdown answers, run the final check |
| 2. Load, inspect, save | Read a file, look at it, save it |
| 3. Pandas core | Select, filter, sort, create columns, describe |
| 4. Missing values, duplicates, types | Count and fix missing values, duplicates, wrong dtypes, invalid values |
| 5. Clean categories and text | Irregular cardinality, `.str`, mapping, outliers, binning, scaling, encoding |
| 6. Group, count, combine | `value_counts`, `crosstab`, `groupby`, pivot, merge |
| 7. Dates and time series | Parse dates, `.dt`, resample, rolling, shift |
| 8. Plotting | Choose a chart, draw it, label it, describe it |
| 9. Modelling | Correlation, regression, KNN, trees, train/test, cross-validation, pipelines |
| 10. Text mining | Tokens, document-term matrix, TF-IDF, similarity, text classification |
| 11. Data formats | CSV, JSON, XML, pickle, URLs |
| 12. Data science concepts | Definitions, feature types, workflow, responsible data science |
| 13. Python essentials | Syntax, strings, lists, dicts, loops, functions, files |
| 14. Sample exam, worked | The full model solution to follow as a template |
| 15. Errors and fixes | Look up an error message or a wrong-looking result |

### Question wording to recipe: loading and preparing (Tasks 1 type)

| The question says... | Look up | Shortest answer |
| --- | --- | --- |
| Load the tab-separated dataset from a URL | 2.1, 14.1 | `pd.read_csv(url, sep="\t", parse_dates=["date"])` |
| How many rows and columns, which types | 2.2, 2.3 | `df.shape`, `df.info()`, `df.dtypes` |
| Percentage of rows with missing values | 4.1, 14.1 | `df.isnull().any(axis=1).mean() * 100` |
| Remove or fill missing values | 4.2 | `df.dropna()`, `df.fillna(value)` |
| Duplicate rows | 4.3, 6.7 | `df.duplicated().sum()`, `df.drop_duplicates()` |
| Wrong data type, convert a column | 4.4 | `astype(int)`, `pd.to_numeric(s, errors="coerce")`, `pd.to_datetime(s)` |
| Impossible or invalid values | 4.5 | Boolean filter, then report the count |
| Irregular cardinality, unique values before and after cleaning | 5.1, 5.3, 14.1 | `df[col].nunique()` before; `sorted(df[col].unique())`; fix; `nunique()` after |
| Fix case, spaces, misspellings, abbreviations | 5.2, 5.3 | `.str.strip().str.lower()`, then `.map(dict)` or `.replace(dict)` |
| Outliers | 5.6 | IQR rule or z-score; report, then keep or remove and explain |
| Group numbers into categories, age bands | 5.7 | `pd.cut(s, bins, labels=...)`, `pd.qcut` for equal counts |
| Normalise, rescale, standardise | 5.8 | `MinMaxScaler`, `StandardScaler`, or the formula |
| Turn categories into numbers, dummy variables | 5.9 | `pd.get_dummies(df, columns=[...])` |
| Without Pandas, list of dictionaries, plain Python | 5.5, 13 | List comprehension and `csv.DictReader` |

### Question wording to recipe: exploring and grouping (Task 2 type)

| The question says... | Look up | Shortest answer |
| --- | --- | --- |
| Keep only rows where region is A or B; percentage retained | 3.2, 14.3 | `sub = df[df["region"].isin(["A", "B"])]`; `len(sub) / len(df) * 100` |
| Number of rows from each region or category | 6.2 | `df["region"].value_counts()` |
| The 10 most frequently sold models | 6.2 | `df["model"].value_counts().head(10).index` |
| Derive a new feature (age at time of sale) | 3.4, 7.4, 14.2 | `df["date"].dt.year - df["year"]` |
| Summary statistics, describe the numeric columns | 3.6 | `df.describe()`, `df["col"].describe()` |
| Relationship between two categorical features | 6.3, 8.2, 14.2 | `pd.crosstab(a, b, normalize="index")`, stacked bar |
| Total, average or count of X for each Y | 6.4 | `df.groupby("Y")["X"].sum()` (or `.mean()`, `.size()`) |
| Table of totals by two features | 6.5 | `df.pivot_table(index=a, columns=b, values=x, aggfunc="sum")` |
| Combine or join two tables | 6.6 | `pd.merge(left, right, on="key", how="left")`, `pd.concat` |
| Sort, top N, rank | 3.3 | `sort_values(by, ascending=False).head(N)` |
| Select columns or rows by name or position | 3.1 | `df[["a", "b"]]`, `.loc[rows, cols]`, `.iloc[...]` |
| Characterise the dataset, type of each feature | 3.7, 12 | Table: feature, type (numeric, categorical, ordinal, date), levels |
| Describe what a result shows in words | 6.8 | Sentence starters |

### Question wording to recipe: dates and time series (Task 3 type)

| The question says... | Look up | Shortest answer |
| --- | --- | --- |
| Parse or convert dates | 7.1 | `parse_dates=["date"]` or `pd.to_datetime(s, dayfirst=True)` |
| Rows between two dates, one month or year | 7.3 | `df.set_index("date").loc["2024-03":"2024-05"]` |
| Year, month, weekday of each date | 7.4 | `df["date"].dt.year`, `.dt.month`, `.dt.day_name()` |
| Monthly (weekly, yearly) number of sales or total | 7.5 | `df.resample("ME", on="date").size()` or `["x"].sum()` |
| Monthly sales for **each** category as separate series | 7.6, 14.3 | `groupby([pd.Grouper(key="date", freq="ME"), "cat"]).size().unstack(fill_value=0)` |
| Rolling or moving average | 7.7, 14.3 | `monthly.rolling(3).mean()` |
| Change from last period, growth rate | 7.8 | `.diff()`, `.pct_change()`, `.shift(1)` |
| Several series on one figure | 7.9, 8.6 | `monthly.plot()` (one column per line) |
| Discuss trend, seasonality, patterns | 7.10, 8.8 | Three-sentence template |
| Counts for the filtered data only | 14.3 | Build `sub` once, use it for 3a, 3b, 3c |

### Question wording to recipe: plots

| The question says... | Look up | Shortest answer |
| --- | --- | --- |
| Which chart suits this question | 8.2 | Chooser table |
| Plot how total X relates to category Y | 6.4, 8.3, 14.2 | `df.groupby("Y")["X"].sum().plot(kind="bar")` |
| Plot the distribution or age of cars | 8.3, 14.2 | `df["age"].hist(bins=15)` or `.plot(kind="box")` |
| Relationship between two numbers | 8.7, 9.3 | `df.plot.scatter(x=..., y=...)` and a regression line |
| Two or more plots side by side | 8.6 | `fig, axes = plt.subplots(1, 2, figsize=(12, 4))` |
| Title, axis labels, legend, readable ticks | 8.4 | `plt.title`, `plt.xlabel`, `plt.ylabel`, `plt.legend`, `rot=45` |
| Comment on a plot in Markdown | 8.8 | Paragraph template with a number |
| Plot looks wrong or empty | 8.9, 15.6 | Problems table |

### Question wording to recipe: modelling

| The question says... | Look up | Shortest answer |
| --- | --- | --- |
| Which model or metric fits this problem | 9.1 | Table: number or category, metric |
| Build X (features) and y (target) | 9.2 | `X = df[["a", "b"]]`, `y = df["target"]` |
| Correlation between two numeric features | 9.3 | `df["a"].corr(df["b"])`, `df.corr(numeric_only=True)` |
| Linear regression: fit, coefficient, predict | 9.3 | `LinearRegression().fit(X, y)`, `.coef_`, `.intercept_`, `.predict` |
| k-nearest neighbours, decision tree | 9.4 | `KNeighborsClassifier(n_neighbors=5)`, `DecisionTreeClassifier(max_depth=3)` |
| Train/test split, accuracy, confusion matrix, baseline | 9.5 | `train_test_split(..., random_state=42)`, `accuracy_score`, `confusion_matrix` |
| Cross-validation, choose k, compare feature subsets | 9.6 | `cross_val_score(model, X, y, cv=5)` |
| Scale features properly, no leakage | 9.7 | `make_pipeline(StandardScaler(), model)` |
| Overfitting, underfitting, data leakage | 9.8 | Definitions and checks |
| Discuss and evaluate a model in Markdown | 9.9 | Answer template |
| Precision, recall, F1, RMSE, R squared | 9.1, 9.5 | `classification_report`, `mean_squared_error`, `r2_score` |

### Question wording to recipe: text mining

| The question says... | Look up | Shortest answer |
| --- | --- | --- |
| Tokenise, vocabulary, word frequencies | 10.1, 10.2 | `text.lower().split()`, `collections.Counter` |
| Document-term matrix, bag of words | 10.3, 10.4 | `CountVectorizer(stop_words="english")`, `fit_transform(docs)` |
| TF-IDF weights | 10.5 | `TfidfVectorizer()` |
| Which documents are most similar | 10.6 | `cosine_similarity(X)` |
| Classify documents (spam, topic, sentiment) | 10.7 | `make_pipeline(CountVectorizer(), classifier)` and `cross_val_score` |
| Stop words, case, stemming, min\_df | 10.8 | Preprocessing choices and their effect |
| Text results look odd | 10.9, 15.5 | Problems table |

### Question wording to recipe: formats, concepts, Python

| The question says... | Look up | Shortest answer |
| --- | --- | --- |
| Which tool reads this file type | 11.1 | Table: file type, tool |
| Read CSV, JSON, XML, pickle | 11.2 to 11.6 | `csv.reader`, `json.load`, `ElementTree.parse`, `pickle.load` |
| Web scraping or an API (not examined) | 11.7 | Summary only |
| File will not load | 11.8, 15.1 | Separator, encoding, path |
| Define a term, compare two ideas | 12 | Definitions list |
| Steps of the data science workflow | 12, 1.5 | Workflow list |
| Ethics, bias, privacy, responsible data science | 12 | Responsible data science list |
| Syntax: loops, dictionaries, functions, f-strings | 13 | Cheat sheet |
| Write a short explanation cell | 1.5 | Templates: 5.10, 6.8, 7.10, 8.8, 9.9, 10.10 |

### Emergencies

| Situation | Look up |
| --- | --- |
| An error message appears | 15 (by message), then 15.9 |
| The result looks wrong | 15.8 sanity checks |
| Running out of time | 1.2 time budget; skip to the next task and come back |
| Final ten minutes | 1.7 and 14.4 checklists: **Restart and Run All**, every sub-question answered, saved and uploaded |

## 1. Exam rules, workflow and answer templates

Read this section first. It tells you how to run the 2 hours and what a full-mark answer looks like. Everything after it is a lookup reference, ordered the way exam tasks flow: load, clean, explore, plot, time series, model, text.

### 1.1 The rules (from the exam briefing)

| Item | Rule |
| --- | --- |
| When and where | Friday 11 December, 16:30 to 18:30, in person, rooms B002 and B003 on the ground floor of the CS building. Room assignment confirmed in advance. |
| Tasks | Three related tasks, **equal marks**, on one dataset. Worth 60% of the module. |
| Task wording | A PDF on the COMP30760 Brightspace page under Assignments, available at the start of the exam. |
| Submission | **One** Jupyter notebook (`.ipynb`), built from the template on Brightspace, submitted within the 2 hours. |
| Explanations | Short Markdown cells explaining your work. |
| Allowed | Open book: lecture and lab material, and internet resources. |
| Not allowed | Generative AI of any kind (ChatGPT, Gemini, Claude, Copilot, code assistants). No VSCode, no Colab. Web-based Jupyter only. No collaboration. Plagiarism is checked. |
| Equipment | Your laptop with Python installed locally. |
| Topics | Any lecture and lab material. Web APIs and HTML scraping are **not** examined. |

Search engines may show an AI-generated answer at the top. Do not use it. Go to the pandas, scikit-learn or matplotlib documentation directly.

### 1.2 Time budget (120 minutes)

| Block | Minutes | Notes |
| --- | --- | --- |
| Read all three tasks, set up the notebook | 5 | Write the steps for each part as a Markdown list. Run imports and load data. |
| Task 1 | 25 | Usually load, missing values, cleaning. |
| Task 2 | 35 | Exploration and plots, with a Markdown discussion. |
| Task 3 | 35 | Time series or modelling. |
| Check | 20 | Restart and Run All, labels, Markdown, save, submit. |

A rough answer to every part beats a perfect answer to half. Stuck for 10 minutes: write what you tried in Markdown and move on.

### 1.3 Notebook skeleton

Build the notebook in this order. One import cell, one load, one heading per part (use the exam's own labels), code first and a Markdown cell under it.

```python
# Cell 1: imports (run once, never repeat)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
%matplotlib inline

# Cell 2 (Task 1a): load
df = pd.read_csv("URL_OR_PATH", sep="\t")
df.shape
```

Variable names to keep stable: `raw` (as loaded, optional), `df` (cleaned full dataset after Task 1), `sub` (any filtered subset), `monthly` (time series table). Tasks that say "full dataset" mean the cleaned full dataset: say so in Markdown.

### 1.4 What the task verbs mean

| The task says | Do this |
| --- | --- |
| Load, download | `pd.read_csv(...)` with the right `sep`; print `.shape` and `.head()` |
| Report | `print(...)` the number with a label. A number in a variable is not reported. |
| Remove, drop | Reassign: `df = df.dropna()`. Then print the new row count. |
| Examine, investigate | Look at the data (`value_counts`, `nunique`, `crosstab`, `describe`), then say what you found in Markdown |
| Derive a new feature | `df["new"] = expression` |
| Produce a plot | A chart with title, axis labels with units, legend title if more than one series |
| Restrict to, filter | Boolean mask or `isin`; state the size before and after |
| Discuss, briefly discuss | A Markdown cell: 2 to 4 sentences, with at least one number from your output |
| Number of unique values before and after | Capture counts **before** you change anything, then after |
| Percentage | `x / total * 100`, and state what the total is |

### 1.5 Markdown answer templates

Write these in a Markdown cell directly under the code. Fill the brackets with your own numbers.

**Assumption line (use whenever the wording is ambiguous)**

> I took the percentage relative to \[the cleaned dataset from Task 1\]. If the original file were used instead, the figure would be \[x\].

**Data preparation (Task 1)**

> &#91;x\]% of rows (\[n\] of \[N\]) had at least one missing value and were removed. The columns \[a, b\] were stored as \[text/float\] because of \[missing markers / NaN\], so I converted them to \[int\]. The columns \[c, d, e\] had irregular cardinality caused by \[case, trailing spaces, misspellings, abbreviations\]. I standardised them with \[strip, lower and a mapping\], reducing unique values from \[x\] to \[y\] for \[c\], and so on.

**Chart or table interpretation (three sentences)**

> &#91;Pattern + one number.\] \[Notable detail: peak, trough, outlier, gap, skew.\] \[This may reflect X, but the data cannot show Y.\]

**Time series discussion**

> Sales show \[trend up/down/flat\] over the year, from \[a\] in \[month\] to \[b\] in \[month\]. There is \[seasonality: peaks in months x and y\]. \[Series A\] and \[series B\] move \[together/in opposite directions\]. The rolling average smooths short spikes, so the \[peak\] looks lower and the trend is clearer, but the first \[window - 1\] values are missing.

**Model result**

> I split the data 70/30 and fitted \[model\] on the training part. Test accuracy is \[x\]% against a baseline of \[y\]% for always predicting \[majority class\]. The model is weakest on \[class\] (recall \[z\]). Limitations: \[few features, imbalanced classes, single split\].

### 1.6 Open-book tactics

- Look in this order: this document, the lab notebooks, then the official docs (pandas, matplotlib, scikit-learn).
- Paste a snippet, run it, and **check the output** against the question. Code that runs is not code that answers.
- Keep your slides, labs and this document open in separate tabs before the exam starts.
- Do not spend more than 10 minutes on one problem. Write the attempt as Markdown and move on.

### 1.7 Last-20-minutes checklist

- [ ] Kernel, Restart and Run All gives no errors
- [ ] Every plot has a title, labelled axes with units, and a legend title if there is more than one series
- [ ] Task 1 shows before and after counts for every affected column
- [ ] Each task has a Markdown explanation containing at least one number
- [ ] Every ambiguity is resolved by a stated assumption
- [ ] File saved as `.ipynb` and uploaded before time is up

## 2. Load, inspect and save data

The first five minutes of Task 1. Load the file with the right options, then run the first-look commands, then read what they tell you.

### 2.1 Load a file: `pd.read_csv`

The same function loads from a path or a URL. Options go inside the brackets, separated by commas.

| Situation | Option |
| --- | --- |
| Comma-separated (default) | `pd.read_csv("file.csv")` |
| Tab-separated (`.tsv`, the sample exam) | `sep="\t"` |
| Semicolon-separated | `sep=";"` |
| File is on the web | `pd.read_csv("http://.../cars.tsv", sep="\t")` |
| No header row | `header=None, names=["a", "b", "c"]` |
| Use a column as the row index | `index_col="Country"` |
| Parse a date column | `parse_dates=["date"]` |
| Dates written day/month/year | `parse_dates=["date"], date_format="%d/%m/%Y"` (older pandas: `dayfirst=True`) |
| Date column as the index | `index_col="date", parse_dates=True` |
| Extra tokens that mean missing | `na_values=["??", "unknown", "-"]` |
| Only some columns | `usecols=["date", "region"]` |
| Only the first rows | `nrows=100` |
| Skip junk lines at the top | `skiprows=2` |
| Numbers like `1,200` | `thousands=","` |
| Force a column to text | `dtype={"postcode": str}` |
| Odd characters | `encoding="latin-1"` |
| Read from a string in memory | `import io` then `pd.read_csv(io.StringIO(text))` |

Combine options freely:

```python
df = pd.read_csv("orders.csv", na_values=["??", "unknown"],
                 parse_dates=["order_date"], date_format="%d/%m/%Y")
```

**What pandas already treats as missing:** empty cells and the strings `NA`, `N/A`, `NaN`, `nan`, `null`, `NULL`, `None`, `n/a`, `#N/A`. It does **not** treat `??`, `?`, `unknown`, `-`, `missing` or `0` as missing. If a numeric column loads as text, an unlisted token like `??` is the usual cause.

### 2.2 First look: run these every time

| Command | Tells you |
| --- | --- |
| `df.shape` | (rows, columns) |
| `df.head()` and `df.tail()` | The first and last 5 rows. `df.head(10)` for 10. |
| `df.sample(5)` | 5 random rows (better than `head` if the file is sorted) |
| `df.columns` or `list(df.columns)` | Exact column names (watch for spaces and capitals) |
| `df.dtypes` | Type of each column |
| `df.info()` | Columns, non-null counts and types in one view. A count below the row count means missing values. |
| `df.describe()` | Count, mean, std, min, quartiles, max of **numeric** columns |
| `df.describe(include="object")` | Count, unique, top, frequency of text columns (`include="all"` for both) |
| `df.isnull().sum()` | Missing values per column |
| `df["col"].nunique()` | Number of distinct values (cardinality) |
| `df["col"].unique()` | The distinct values themselves |
| `df["col"].value_counts()` | Each value and how often it appears |
| `df.index` | The row index |

### 2.3 Reading dtypes (clues to problems)

| You see | Likely cause | Fix |
| --- | --- | --- |
| A number column has dtype `object` (or `str` in pandas 3) | Text tokens such as `??`, `N/A`, a currency symbol or a comma are in it | Add the token to `na_values` at load, or `pd.to_numeric(col, errors="coerce")` |
| An integer column has dtype `float64` | It contains `NaN` (older pandas cannot hold NaN in an int column) | Drop or fill the missing values, then `astype(int)` |
| A date column has dtype `object` | Dates were not parsed | `parse_dates=[...]` at load, or `pd.to_datetime(col)` |
| A yes/no column has dtype `object` | Mixed spellings (`Yes`, `YES`, `y`) | Clean the text, then map to a standard label |
| Dates swapped (day and month) | `03/04/2025` read as March 4th | `date_format="%d/%m/%Y"` or `dayfirst=True` |

### 2.4 Save a DataFrame: `to_csv`

| Situation | Code |
| --- | --- |
| Save as CSV | `df.to_csv("clean.csv", index=False)` |
| Save as tab-separated | `df.to_csv("clean.tsv", sep="\t", index=False)` |
| Save as semicolon-separated | `df.to_csv("clean.csv", sep=";", index=False)` |
| Save without the header row | `header=False` |
| Save only some columns | `df[["a", "b"]].to_csv(...)` |

Without `index=False`, pandas writes the row numbers as an extra first column.

### 2.5 Build a small DataFrame or Series by hand

```python
# DataFrame from a dictionary of lists (each list is a column)
d = {"Country": ["Ireland", "Spain"], "Pop": [4.9, 47.4]}
df = pd.DataFrame(d)

# DataFrame from a list of rows
df = pd.DataFrame([["Ireland", 4.9], ["Spain", 47.4]], columns=["Country", "Pop"])

# With a custom row index
df = pd.DataFrame(d, index=["a", "b"])

# Series from a list (default index 0, 1, 2...) or with labels
s = pd.Series([75.77, 82.09, 73.12])
life = pd.Series([75.77, 82.09], index=["Argentina", "Australia"])

# Series from a dictionary: keys become the index
life = pd.Series({"Argentina": 75.77, "Australia": 82.09})
```

### 2.6 Display settings

```python
pd.set_option("display.max_rows", 200)      # show more rows
pd.set_option("display.max_columns", 50)    # show more columns
df.head(10).T                               # transpose: columns become rows (wide tables)
df.describe().round(2)                      # fewer decimals
```

## 3. Pandas core: select, filter, sort, new columns, statistics

Every later section builds on these moves. A **DataFrame** is a table (rows are cases, columns are features); every column is a **Series**. Both have an index of labels. `.loc` selects by label, `.iloc` selects by position.

### 3.1 Select columns and rows

| I want | Code | Returns |
| --- | --- | --- |
| One column | `df["region"]` | Series |
| Several columns | `df[["region", "sale_amount"]]` (double brackets) | DataFrame |
| One column as a DataFrame (for scikit-learn) | `df[["mileage"]]` | DataFrame |
| A row by label | `df.loc["Spain"]` | Series |
| Several rows by label | `df.loc[["Spain", "Ireland"]]` | DataFrame |
| A row by position | `df.iloc[0]` | Series |
| A slice of rows by position | `df.iloc[0:5]` (5 is **not** included) | DataFrame |
| One value by label | `df.loc["Egypt", "Life Exp"]` | value |
| One value by position | `df.iloc[19, 0]` | value |
| Rows and columns together | `df.loc[df["age"] < 5, ["model", "sale_amount"]]` | DataFrame |
| Column names | `list(df.columns)` | list |
| Row labels | `list(df.index)` | list |

Series work the same way: `life.loc["Brazil"]`, `life.iloc[0:2]`, `life.loc[["Brazil", "Canada"]]`. Label slices with `.loc` **include** both ends; position slices with `.iloc` exclude the end.

### 3.2 Filter rows (Boolean conditions)

A condition gives a True/False value for every row. Put it inside `df[...]` or `df.loc[...]` to keep the True rows.

```python
df[df["region"] == "Leinster"]                        # one value
df[df["region"] != "Ulster"]                          # not equal
df[df["age"] > 5]                                     # comparison: > >= < <= == !=
df[df["region"].isin(["Leinster", "Munster"])]        # one of several values
df[~df["region"].isin(["Leinster", "Munster"])]       # NOT one of them (~ means not)
df[df["age"].between(2, 5)]                           # 2 <= age <= 5 (inclusive)
df[df["model"].str.contains("Golf")]                  # text contains
df[df["model"].str.startswith("A")]                   # text starts with
df[df["mileage"].isnull()]                            # rows where mileage is missing
df[df["mileage"].notnull()]                           # rows where it is present

# Two or more conditions: each in brackets; & is AND, | is OR
df[(df["age"] < 5) & (df["mileage"] < 40000)]
df[(df["fuel_type"] == "Diesel") | (df["fuel_type"] == "Hybrid")]

# Same thing with query (column names are written bare)
df.query("age < 5 and mileage < 40000")
```

Count how many rows match: `len(sub)`, or `mask.sum()` where `mask` is the True/False Series. The share of rows that match is `mask.mean()`.

After filtering, the old row labels remain. Use `.reset_index(drop=True)` for a fresh 0, 1, 2 index.

### 3.3 Sort and rank

| I want | Code |
| --- | --- |
| Sort a DataFrame by one column, ascending | `df.sort_values(by="sale_amount")` |
| Descending | `df.sort_values(by="sale_amount", ascending=False)` |
| By several columns | `df.sort_values(by=["region", "sale_amount"], ascending=[True, False])` |
| Sort a Series by value | `s.sort_values(ascending=False)` |
| Sort by the index | `s.sort_index()` |
| Top 10 rows by a column | `df.nlargest(10, "sale_amount")` |
| Bottom 10 | `df.nsmallest(10, "sale_amount")` |
| Top 5 of a Series | `s.sort_values(ascending=False).head(5)` |
| Label of the largest or smallest | `s.idxmax()`, `s.idxmin()` |

### 3.4 Create and change columns

```python
df["age"] = df["date"].dt.year - df["year"]            # from other columns (vectorised: no loop)
df["price_k"] = df["sale_amount"] / 1000               # arithmetic on a column
df["km_per_year"] = df["mileage"] / (df["age"] + 1)    # between columns
df["is_diesel"] = df["fuel_type"] == "Diesel"          # True/False column
df["cheap"] = df["sale_amount"] < 10000

# Conditional value, one of two options
import numpy as np
df["size"] = np.where(df["mileage"] > 100000, "high", "low")

# Change values only in some rows
df.loc[df["mileage"] < 0, "mileage"] = np.nan          # set invalid mileage to missing
df.loc[df["region"] == "Lenster", "region"] = "Leinster"

# Apply your own function to each value or each row
df["len"] = df["model"].apply(len)
df["band"] = df["sale_amount"].apply(lambda x: "high" if x > 20000 else "low")
df["fuel_code"] = df["fuel_type"].map({"Petrol": 0, "Diesel": 1, "Hybrid": 2})   # dictionary lookup
```

**`map` versus `replace`:** `map(dict)` turns any value **not** in the dictionary into `NaN`. `replace(dict)` leaves unlisted values alone. Use `map` when you want a check that nothing was missed; use `replace` for a partial fix.

### 3.5 Rename, drop, reorder, copy

| I want | Code |
| --- | --- |
| Rename columns | `df = df.rename(columns={"old": "new"})` |
| Tidy all names | `df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")` |
| Drop a column | `df = df.drop(columns=["id"])` |
| Drop rows by label | `df = df.drop(index=[0, 1])` |
| Keep and order columns | `df = df[["date", "region", "sale_amount"]]` |
| Make a column the index | `df = df.set_index("date")` |
| Turn the index back into a column | `df = df.reset_index()` |
| Make an independent copy | `sub = df[df["age"] < 5].copy()` (stops "SettingWithCopy" warnings) |
| Convert a Series to a list | `s.tolist()` |
| Unique values as a list | `df["region"].unique().tolist()` |

Most pandas methods return a **new** object. They do not change `df` unless you assign the result back (`df = df.dropna()`).

### 3.6 Summary statistics

| Statistic | Series or column | Whole DataFrame |
| --- | --- | --- |
| Mean | `s.mean()` | `df.mean(numeric_only=True)` |
| Median | `s.median()` | `df.median(numeric_only=True)` |
| Standard deviation | `s.std()` | `df.std(numeric_only=True)` |
| Minimum and maximum | `s.min()`, `s.max()` | `df.min()`, `df.max()` |
| Sum | `s.sum()` | `df.sum(numeric_only=True)` |
| Count of non-missing | `s.count()` | `df.count()` |
| Most common value | `s.mode()[0]` |  |
| Percentile | `s.quantile(0.9)` | `df.quantile([0.25, 0.5, 0.75])` |
| Everything at once | `s.describe()` | `df.describe()` |
| Correlation of two columns | `df["a"].corr(df["b"])` | `df.corr(numeric_only=True)` |
| Running total | `s.cumsum()` |  |
| Month-on-month style change | `s.diff()` |  |

Reading a correlation: close to +1 means they rise together, close to -1 means one falls as the other rises, near 0 means no straight-line relationship. Correlation does not prove one causes the other.

### 3.7 Characterising a dataset (lecture 4 vocabulary)

| Feature type | Examples | What to report |
| --- | --- | --- |
| Numeric | age, mileage, price | Range (min, max), mean and standard deviation, distribution (skew, outliers) |
| Categorical | region, fuel type | **Cardinality** (number of distinct values), frequency and percentage per value, mode, rare categories |
| Ordinal | grade, credit rating | Categorical with a natural order |
| Binary | yes/no, true/false | Two values |
| Date/time | sale date | Range and format |
| Textual | reviews | Unstructured words |

**Analytics Base Table (ABT):** rows are cases (the unit of analysis, such as one car sale), columns are a unique identifier, descriptive features, and (if there is one) a target feature to predict. A **derived** feature is one you create from raw features, such as `age` from the sale date and the year.

## 4. Missing values, duplicates and data types

The usual order for Task 1: **look, count what is missing, drop or fill it, fix the types the drop leaves behind, remove duplicates, then clean categories (Section 5).** Capture "before" numbers first, because the question often asks for them.

### 4.1 Find missing values

Pandas marks missing values as `NaN` (missing number) or `None` (missing anything else). Both count as missing for the commands below.

| I want | Code |
| --- | --- |
| True/False grid of missing cells | `df.isnull()` (opposite: `df.notnull()`) |
| Missing count per column | `df.isnull().sum()` |
| Missing percentage per column | `df.isnull().mean() * 100` |
| Rows with **at least one** missing value (count) | `df.isnull().any(axis=1).sum()` |
| **Percentage of rows** with at least one missing value | `df.isnull().any(axis=1).mean() * 100` |
| Show those rows | `df[df.isnull().any(axis=1)]` |
| Rows missing a value in one column | `df[df["mileage"].isnull()]` |
| Total number of missing cells | `df.isnull().sum().sum()` |

**Percentage of rows versus percentage of cells.** "Percentage of rows with missing values" is `any(axis=1).mean() * 100`. Do not divide the total missing cells by the total cells: that is a different number.

**Hidden missing values.** If a numeric column loads as text, find the culprits:

```python
bad = pd.to_numeric(df["order_value"], errors="coerce").isnull() & df["order_value"].notnull()
df.loc[bad, "order_value"].value_counts()        # shows tokens such as ??
```

Then declare them when loading (`na_values=["??"]`) or convert afterwards:

```python
import numpy as np
df = df.replace(["??", "unknown", "N/A"], np.nan)          # all columns
df["order_value"] = pd.to_numeric(df["order_value"], errors="coerce")   # bad values become NaN
```

### 4.2 Handle missing values: filter or fill

| Approach | Code | Use when |
| --- | --- | --- |
| Drop rows with any missing value | `df = df.dropna()` | Few rows affected (a few percent) and the question says to remove them |
| Drop rows missing a value in specific columns | `df.dropna(subset=["mileage", "region"])` | Only some columns matter |
| Drop rows only if **all** values are missing | `df.dropna(how="all")` | Blank rows |
| Keep rows with at least n real values | `df.dropna(thresh=5)` | Partial rows are still useful |
| Drop columns with missing values | `df.dropna(axis=1)` | A column is mostly empty |
| Fill with a constant | `df.fillna(0)` or `df["fuel_type"].fillna("Unknown")` | A sensible default exists |
| Fill with the column mean | `df["age"] = df["age"].fillna(df["age"].mean())` | Numeric, roughly symmetric |
| Fill with the median | `df["age"].fillna(df["age"].median())` | Numeric with outliers or skew |
| Fill with the most common value | `df["region"].fillna(df["region"].mode()[0])` | Categorical |
| Fill with the group mean | `df["age"].fillna(df.groupby("make")["age"].transform("mean"))` | Groups differ |
| Fill from the previous or next row | `df["price"].ffill()`, `df["price"].bfill()` | Ordered data such as time series |
| Interpolate between neighbours | `df["price"].interpolate()` | Smooth numeric series |

`dropna` and `fillna` return a **copy**. Assign the result back.

**The three standard strategies (lecture 6):** filter (delete rows or columns), fill (constant, mean, median) and predict (use a model such as regression to estimate the value). Filtering throws away other useful values in the row; filling adds guesses. Say which you chose and why.

**Exam recipe (percentage, drop, fix types):**

```python
pct_missing = df.isnull().any(axis=1).mean() * 100
print(f"{pct_missing:.2f}% of rows have at least one missing value")
df = df.dropna().copy()
print("rows remaining:", len(df))
for col in ["year", "mileage", "sale_amount"]:      # these became float because of NaN
    df[col] = df[col].astype(int)
```

### 4.3 Duplicates

| I want | Code |
| --- | --- |
| Count exact duplicate rows (every column identical) | `df.duplicated().sum()` |
| Show the duplicates (both copies) | `df[df.duplicated(keep=False)]` |
| Remove exact duplicates (keeps the first copy) | `df = df.drop_duplicates()` |
| Keep the last copy instead | `df.drop_duplicates(keep="last")` |
| Near-duplicates: same key columns, other values differ | `df.drop_duplicates(subset=["Country", "Region"])` |
| Duplicated IDs | `df["order_id"].duplicated().sum()` |
| One ID per row guaranteed? | `df["order_id"].is_unique` |

`duplicated()` marks the **second and later** copies, not the first. An exact duplicate has every value the same. A near-duplicate matches on key fields but differs elsewhere (a data-entry error, or a genuinely different record): `subset=` removes it, so say you did.

**Order of operations:** removing duplicates first stops them from distorting the missing-value percentage. State your order in Markdown.

### 4.4 Data types

| I want | Code |
| --- | --- |
| See the types | `df.dtypes` |
| Convert to whole numbers (no NaN allowed) | `df["year"] = df["year"].astype(int)` |
| Convert to decimals | `.astype(float)` |
| Convert to text | `.astype(str)` |
| Keep integers **with** missing values | `.astype("Int64")` (capital I) |
| Convert text to numbers, bad values to NaN | `pd.to_numeric(df["col"], errors="coerce")` |
| Strip currency symbols and commas first | `df["price"].str.replace("[€,]", "", regex=True).astype(float)` |
| Convert text to dates | `pd.to_datetime(df["date"])` |
| Dates in day/month/year | `pd.to_datetime(df["date"], format="%d/%m/%Y")` or `dayfirst=True` |
| Bad dates to NaT | `pd.to_datetime(df["date"], errors="coerce")` |
| Yes/No text to True/False | `df["late"].map({"Yes": True, "No": False})` |
| Efficient categories | `df["region"].astype("category")` |
| Select columns by type | `df.select_dtypes(include="number")`, `df.select_dtypes(include="object")` |

`astype(int)` fails with an error if the column still holds `NaN`. Drop or fill first.

### 4.5 Invalid values

A value can be present but impossible (negative mileage, age 150, a year in the future). Find them with a filter, then decide:

```python
df[df["mileage"] < 0]                               # look first
df.loc[df["mileage"] < 0, "mileage"] = np.nan      # mark as missing, then handle as in 4.2
df = df[df["mileage"] >= 0]                         # or remove the rows
```

See Section 5.6 for outliers that are valid but extreme.

## 5. Clean categories and text: cardinality, .str, mapping, outliers, binning, scaling, encoding

Order for a cleaning task: **(1) count unique values before, (2) normalise the text (strip, lower), (3) list the distinct values, (4) fix them with a dictionary, (5) list again to check, (6) count unique values after.** Outliers, binning, scaling and encoding come after the text is clean.

### 5.1 Irregular cardinality: find it

**Cardinality** is the number of distinct values in a column. A categorical column has **irregular cardinality** when it has more distinct values than the real world has categories, because the same thing is written several ways (upper/lower case, extra spaces, misspellings, abbreviations). Typical sign: `Diesel`, `diesel`, ` Diesel  ` and `Diesl` all show up as separate values. Irregular can also mean a **constant** column (one value, no information) or an **ID-like** column (one value per row, useless for modelling).

| I want | Code |
| --- | --- |
| Unique count per column | `df.nunique()` |
| Unique count for chosen columns | `df[["make", "model"]].nunique()` |
| All distinct values of a column | `df["make"].unique()` |
| Distinct values, sorted, ignoring case | `sorted(df["make"].str.lower().unique())` |
| How often each value occurs (typos sit at the bottom) | `df["make"].value_counts()` or `.value_counts().tail(15)` |
| Count NaN as a value too | `df["make"].value_counts(dropna=False)` |
| Unique counts for all non-numeric columns | `df.select_dtypes(exclude="number").nunique()` |

```python
cat_cols = ["make", "model", "transmission", "fuel_type", "region"]   # the text columns
for col in cat_cols:
    print(col, df[col].nunique(), sorted(df[col].dropna().unique()))
```

**Before and after table (the usual question).** Capture the "before" counts first, from the data you are about to clean, and say in Markdown whether that is before or after dropping missing rows:

```python
before = df[cat_cols].nunique()
# ... cleaning steps ...
summary = pd.DataFrame({"unique before": before, "unique after": df[cat_cols].nunique()})
summary["affected"] = summary["unique before"] != summary["unique after"]
summary
```

A column is **affected** when before differs from after. Report every affected column, and name the ones that were already clean.

### 5.2 Text clean-up with .str

`.str` applies a text method to every value in a column. Missing values stay NaN. It only works on text columns (`df["year"].str...` fails on numbers).

| I want | Code |
| --- | --- |
| Remove leading and trailing spaces | `df["c"].str.strip()` (`.str.lstrip()` or `.str.rstrip()` for one side) |
| Lower, UPPER, Title Case, First letter only | `.str.lower()`, `.str.upper()`, `.str.title()`, `.str.capitalize()` |
| Replace plain text | `.str.replace("-", " ", regex=False)` |
| Replace by pattern (regex) | `.str.replace(r"\s+", " ", regex=True)` collapses repeated spaces |
| Remove punctuation | `.str.replace(r"[^\w\s]", "", regex=True)` |
| Contains, starts with, ends with (True/False) | `.str.contains("man", case=False, na=False)`, `.str.startswith("Merc")`, `.str.endswith("e")` |
| Rows whose text matches | `df[df["make"].str.contains("merc", case=False, na=False)]` |
| Length of the text | `.str.len()` |
| First n characters | `.str[:3]` |
| Split into pieces | `.str.split(" ", expand=True)` gives columns 0, 1, ...; `.str.split(" ").str[0]` gives the first word |
| Pull out a number | `.str.extract(r"(\d+)")[0]` first run of digits |
| Count a character | `.str.count("★")` |

Regex reminders: `\d` digit, `\w` letter/digit/underscore, `\s` whitespace, `+` one or more, `*` zero or more, `[abc]` any of these, `[^abc]` none of these, `^` start, `$` end, `.` any character, `( )` capture group.

**Standard first pass for every text column:**

```python
for col in cat_cols:
    df[col] = df[col].str.strip().str.lower()
```

**Title-case trap.** `.str.title()` turns `BMW` into `Bmw`, `RAV4` into `Rav4` and `i30` into `I30`. For names with special capitals, map to the exact spelling you want (5.3).

### 5.3 Fix values with a mapping dictionary

| Tool | What happens to values not in the dictionary | Code |
| --- | --- | --- |
| `replace` with a dict | They stay unchanged | `df["c"].replace({"hundai": "hyundai"})` |
| `map` with a dict | They become **NaN** (dangerous) | `df["c"].map({"hundai": "hyundai"})` |
| `map` with `dict.get` | They stay unchanged (safe) | `df["c"].map(lambda v: fix.get(v, v))` |
| Several columns at once | Unchanged | `df.replace({"transmission": {"man": "Manual"}, "fuel_type": {"diesl": "Diesel"}})` |
| Many variants to one value | Unchanged | `df["c"].replace(["vw", "volkswagon"], "Volkswagen")` |
| By condition | Unchanged | `df.loc[df["make"].str.startswith("merc"), "make"] = "Mercedes-Benz"` |

**Full recipe (use this in the exam):**

```python
col = "make"
df[col] = df[col].str.strip().str.lower()                      # 1. normalise
print(sorted(df[col].unique()))                               # 2. read the list, spot the variants
fix = {"vw": "Volkswagen", "volkswagon": "Volkswagen",         # 3. every variant -> the final spelling
       "hundai": "Hyundai", "mercedes": "Mercedes-Benz",
       "mercedes benz": "Mercedes-Benz", "bmw": "BMW"}
df[col] = df[col].map(lambda v: fix.get(v, v.title()))        # 4. unlisted values: Title Case
print(sorted(df[col].unique()), df[col].nunique())            # 5. check, then count after
```

**Which spelling is the correct one?** Use the real-world spelling, or the most frequent one (`value_counts()`), and say which rule you used.

**Many typos? Let difflib suggest the fix** (standard library):

```python
from difflib import get_close_matches
valid = ["Leinster", "Munster", "Connacht", "Ulster"]            # the real categories
def fix_region(v):
    m = get_close_matches(v.strip().title(), valid, n=1, cutoff=0.7)
    return m[0] if m else v                                   # leave unmatched values visible
df["region"] = df["region"].apply(fix_region)
df["region"].value_counts()                                   # anything not in valid is still wrong
```

Raise `cutoff` (up to 1.0) to be stricter, lower it to catch more. Always check the result: a wrong merge is worse than a typo left in.

### 5.4 Other common column problems

| Problem | Fix |
| --- | --- |
| Yes/No in many forms (`yes`, `Y`, `1`, `TRUE`) | `bool_map = {"yes": True, "y": True, "1": True, "true": True, "no": False, "n": False, "0": False, "false": False}` then `df["c"] = df["c"].str.strip().str.lower().map(bool_map)` |
| Numbers stored as text (`€1,200`) | `pd.to_numeric(df["c"].str.replace("[€,]", "", regex=True), errors="coerce")` (bad values become NaN) |
| Symbols that stand for numbers (star ratings) | `df["stars"].str.count("★")` or `.str.len()` |
| Many rare labels (high cardinality) | `top = df["c"].value_counts().head(8).index` then `df["c"] = df["c"].where(df["c"].isin(top), "Other")` |
| Numeric code that is really a category (1, 2, 3) | `df["c"] = df["c"].astype("category")` or `.astype(str)` |
| Constant column (`nunique()` is 1) | `df = df.drop(columns=["c"])` |
| ID column (one value per row) | Drop it before modelling or grouping |
| Impossible numbers (age 250, negative price) | See outliers, 5.6 |
| Dates stored as text | Section 7 |

### 5.5 Pure-Python version (Lab 2 style: list of dicts, no Pandas)

Use this when the question says to use the standard library or the data came from `csv.DictReader` (reading and writing files: Section 11).

```python
missing = {"", "???"}                                          # tokens that mean missing
print(sum(1 for r in rows if r["city"].strip() in missing))   # missing count for one feature
clean = [r for r in rows if not any(v.strip() in missing for v in r.values())]   # drop rows with any
for r in clean:
    r["city"] = r["city"].strip().title()
    norm = r["cuisine"].strip().lower()
    r["cuisine"] = cuisine_map.get(norm, norm.title())        # dict.get(key, default)
    r["has_delivery"] = bool_map.get(r["has_delivery"].strip().lower(), r["has_delivery"])
    v = r["star_rating"].strip()
    r["star_rating"] = star_map[v] if v in star_map else int(v)   # star_map = {"★": 1, "★★": 2, ...}
print(sorted({r["cuisine"] for r in clean}))                  # set of distinct values
```

### 5.6 Outliers

An **outlier** is a value far from the rest of its column. Decide which kind it is:

- **Invalid** (an error): age 250, price -500, a car built in 2090. A typo or faulty measurement. Correct it, set it to NaN and treat it as missing (Section 4), or remove the row.
- **Valid but extreme**: a 250,000 supercar in a data set of family cars, a genuinely old car. These are real, so deleting them misrepresents the data. Keep them, cap them, or report robust statistics (median, IQR) and say what you did.

Statistics only **flag candidates**; domain knowledge decides valid or invalid. Always write one sentence on what you decided and why.

**Detect:**

| I want | Code |
| --- | --- |
| Min, max, quartiles at a glance | `df["price"].describe()` |
| The extreme rows | `df.nlargest(10, "price")` and `df.nsmallest(10, "price")` |
| Box plot (dots beyond the whiskers are outliers) | `df["price"].plot(kind="box")` or `df.boxplot(column="price", by="region")` |
| Histogram | `df["price"].hist(bins=30)` |
| Scatter plot for pairs | `df.plot(kind="scatter", x="mileage", y="price")` |

**IQR rule** (the rule box plots use): an outlier is below Q1 - 1.5 x IQR or above Q3 + 1.5 x IQR.

```python
q1, q3 = df["price"].quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
mask = (df["price"] < low) | (df["price"] > high)
print(f"{mask.sum()} outliers ({mask.mean() * 100:.1f}%), limits {low:.0f} to {high:.0f}")
df[mask].sort_values("price")                         # look at them before deciding
```

**Z-score rule:** `z = (df["price"] - df["price"].mean()) / df["price"].std()` then `df[z.abs() > 3]`. It suits roughly bell-shaped data; the IQR rule copes better with skewed data.

**Fixed domain limits** (invalid values): `df[(df["age"] < 0) | (df["age"] > 110)]`.

**Handle:**

| Choice | Code | When |
| --- | --- | --- |
| Remove the rows | `df = df[~mask]` or `df[df["price"].between(low, high)]` | Invalid values, or the question says remove |
| Set to missing, then fill or drop | `df.loc[mask, "price"] = np.nan` | Invalid, but the rest of the row is useful |
| Cap (clamp) at the limits | `df["price"] = df["price"].clip(lower=low, upper=high)` | Valid but extreme, and every row must stay |
| Reduce the skew | `np.log1p(df["price"])` | Heavy right tail, before modelling or plotting |
| Keep and report robustly | median and IQR instead of mean and std | Valid extremes |

Report how many rows you changed or removed (count and percentage).

### 5.7 Binning: turn numbers into categories

`pd.cut` uses edges **you** choose. `pd.qcut` makes bins with equal numbers of rows.

```python
bins = [16, 20, 30, 40, 50, 65]
df["AgeCategory"] = pd.cut(df["Age"], bins=bins, right=False)          # Lab 4: [16,20) [20,30) ...
labels = ["16-19", "20-29", "30-39", "40-49", "50-64"]
df["AgeCategory"] = pd.cut(df["Age"], bins=bins, right=False, labels=labels)
df["AgeCategory"].value_counts().sort_index()                          # sort_index keeps the bin order
```

| Argument | Effect |
| --- | --- |
| `bins=[a, b, c]` | The edges. n edges make n-1 bins |
| `bins=4` | 4 equal-width bins between min and max |
| `right=False` | Bins are `[a, b)`: left edge included. Default is `(a, b]`: right edge included |
| `include_lowest=True` | With the default, also includes the lowest edge so the minimum is not NaN |
| `labels=[...]` | One label per bin, so `len(bins) - 1` labels |
| `np.inf` as last edge | Open-ended top bin, for example `50+` |
| `pd.qcut(x, 4, labels=["Q1", "Q2", "Q3", "Q4"])` | Quartiles: equal counts per bin |

**Gotchas:**

- Default bins are **right-inclusive** `(16, 20]`, so a value of exactly 16 becomes NaN unless you add `include_lowest=True`.
- With `right=False` the **last edge is excluded**: an age of 65 above becomes NaN. End the list beyond the maximum (66) or use `np.inf`.
- Values outside every bin become NaN: check `df["AgeCategory"].isnull().sum()`.
- The result has dtype `category`: use `groupby(..., observed=False)` to keep empty bins (Section 6).
- Make the edges match the question's wording, for example "16-19, 20-29" means edges 16, 20, 30 with `right=False`.

### 5.8 Scaling and normalisation

**Why:** distance-based models (KNN) and regression coefficients are distorted when features are on different scales (mileage in the 100,000s, engine size 1 to 3). Decision trees do not need scaling. Scale only the **input features**, never the target label.

| Method | Result | Formula | Pandas | scikit-learn |
| --- | --- | --- | --- | --- |
| Min-max | Range 0 to 1 | (x - min) / (max - min) | `(s - s.min()) / (s.max() - s.min())` | `MinMaxScaler()` |
| Z-score | Mean 0, std 1 | (x - mean) / std | `(s - s.mean()) / s.std()` | `StandardScaler()` |

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler
cols = ["mileage", "engine_size", "age"]
scaler = StandardScaler()
scaled = scaler.fit_transform(df[cols])                          # returns a numpy array
df_scaled = pd.DataFrame(scaled, columns=cols, index=df.index)   # back to a DataFrame
df_scaled.describe().round(2)                                    # check: mean 0, std 1
```

- `fit` on the **training** data only, then `transform` the test data (or put the scaler in a Pipeline, Section 9).
- Z-score scaling makes regression coefficients comparable (Lab 6): the largest absolute coefficient is the strongest relationship, with the caveat that correlated features make coefficients unreliable.
- Pandas `std()` divides by n-1 and `StandardScaler` by n, so the values differ slightly.

### 5.9 Encode categories as numbers

Models need numbers, not text.

| I want | Code |
| --- | --- |
| One 0/1 column per category (**one-hot**) | `pd.get_dummies(df, columns=["fuel_type", "transmission"], dtype=int)` |
| One fewer column per category (avoids redundancy) | add `drop_first=True` |
| Dummies for one column only | `pd.get_dummies(df["fuel_type"], prefix="fuel", dtype=int)` |
| Add them next to the original columns | `df = pd.concat([df, pd.get_dummies(df["fuel_type"], prefix="fuel", dtype=int)], axis=1)` |
| Ordered categories (small < medium < large) | `df["size_num"] = df["size"].map({"small": 1, "medium": 2, "large": 3})` |
| Yes/no to 1/0 | `df["has_delivery"].map({"yes": 1, "no": 0})` |

- Clean the text first (5.3), or you get one dummy column per typo.
- Do **not** one-hot encode the target label, an ID column or free text. scikit-learn classifiers accept string labels directly.
- Many distinct values means many columns: group rare labels into `Other` first (5.4).
- Encode before the train/test split, or align the columns afterwards with `X_test.reindex(columns=X_train.columns, fill_value=0)`.

### 5.10 Markdown answer template

> I counted the distinct values of each text column with `nunique()` and by listing them. Columns **make, model, transmission, fuel\_type and region** had irregular cardinality, caused by upper/lower-case differences, extra spaces and misspellings. I stripped whitespace, converted to lower case, mapped every variant to one spelling with a dictionary, and listed the values again to confirm. The table shows the number of unique values before and after for each column; columns with no change were already clean. I assumed the "before" counts are taken after removing rows with missing values.

## 6. Group, count and combine: groupby, value\_counts, crosstab, pivot, merge, concat

This is the section for questions like "how does X relate to Y", "total per region", "number of sales for each fuel type", "compare models by transmission". **Pick the tool by what you have:** one categorical column and a count: `value_counts`. Two categorical columns and a count: `crosstab`. A number summarised per category: `groupby`. Two tables sharing a key: `merge`.

### 6.1 Which tool?

| Question looks like | Tool | Then plot with |
| --- | --- | --- |
| How many rows per category? | `df["c"].value_counts()` | bar, pie |
| How many rows for each combination of two categories? | `pd.crosstab(df["a"], df["b"])` | stacked or grouped bar |
| Share of each category inside every row | `pd.crosstab(a, b, normalize="index")` | 100% stacked bar |
| Total, mean, max, ... of a number per category | `df.groupby("c")["num"].sum()` | bar |
| Same, for two categories at once | `df.groupby(["a", "b"])["num"].mean().unstack()` or `pivot_table` | grouped bar, heat map |
| Several statistics per category | `df.groupby("c")["num"].agg(["count", "mean", "max"])` | table |
| Count per month or year | `df.groupby(pd.Grouper(key="date", freq="ME")).size()` (Section 7) | line |
| Add columns from another table | `pd.merge(df1, df2, on="key", how="left")` | - |
| Stack tables with the same columns | `pd.concat([df1, df2], ignore_index=True)` | - |

### 6.2 Frequency tables: value\_counts

| I want | Code |
| --- | --- |
| Count per category, largest first | `df["region"].value_counts()` |
| Percentage per category | `df["region"].value_counts(normalize=True) * 100` |
| Count including NaN | `df["region"].value_counts(dropna=False)` |
| In alphabetical or bin order | `df["region"].value_counts().sort_index()` |
| Top 10 most frequent values | `df["model"].value_counts().head(10)` |
| Names of the top 10 (to filter by them) | `df["model"].value_counts().head(10).index` |
| As a DataFrame | `df["region"].value_counts().reset_index()` (columns: region, count) |
| Number of distinct values | `df["region"].nunique()` |
| Count of one value | `(df["region"] == "Leinster").sum()` |
| Percentage of rows meeting a condition | `(df["price"] > 20000).mean() * 100` |

**Restrict to the top n, then analyse (typical 2b):**

```python
top10 = df["model"].value_counts().head(10).index        # names of the 10 most frequent models
sub = df[df["model"].isin(top10)]                         # keep only those rows
pd.crosstab(sub["model"], sub["transmission"])
```

### 6.3 Cross-tabulation: crosstab

A crosstab counts rows for every combination of two categories (rows: first argument, columns: second argument).

| I want | Code |
| --- | --- |
| Counts | `pd.crosstab(df["Province"], df["Gender"])` |
| Row and column totals | `pd.crosstab(a, b, margins=True)` |
| Each row sums to 1 (share within the row) | `pd.crosstab(a, b, normalize="index")` |
| Each column sums to 1 | `pd.crosstab(a, b, normalize="columns")` |
| Whole table sums to 1 | `pd.crosstab(a, b, normalize="all")` |
| Percentages | `pd.crosstab(a, b, normalize="index") * 100` then `.round(1)` |
| A statistic of a number instead of counts | `pd.crosstab(a, b, values=df["price"], aggfunc="mean")` |
| Bin a number first | `pd.crosstab(df["AgeCategory"], df["Gender"])` (bins from 5.7) |

**Which `normalize`?** Ask "share of what?". "For each model, what share are automatic?" is `normalize="index"` (rows = models, each row adds to 1). Normalising matters when the groups differ in size, because raw counts then compare unfairly.

```python
ct = pd.crosstab(sub["model"], sub["transmission"], normalize="index")
ct.plot(kind="bar", stacked=True, figsize=(9, 5))
plt.legend(title="Transmission", loc="upper left", bbox_to_anchor=(1, 1))   # legend outside the plot
plt.tight_layout()
```

### 6.4 Group and aggregate: groupby

`groupby` splits the rows into groups, applies a function to each group and combines the results. Nothing is computed until you apply a function.

```python
groups = df.groupby("Province")
groups["Place"].mean()                      # one column, one statistic -> Series
groups[["Swim", "Cycle", "Run"]].mean()     # several columns -> DataFrame
```

| I want | Code |
| --- | --- |
| Total of one column per group | `df.groupby("region")["sale_amount"].sum()` |
| Sorted, biggest first | `... .sum().sort_values(ascending=False)` |
| Top 3 groups | `... .sum().nlargest(3)` |
| Rows per group (including NaN) | `df.groupby("region").size()` |
| Non-missing values per group | `df.groupby("region")["price"].count()` |
| Several statistics at once | `df.groupby("region")["price"].agg(["count", "mean", "min", "max"])` |
| Named statistics (clean column names) | `df.groupby("region").agg(n=("price", "size"), avg_price=("price", "mean"), max_km=("km", "max"))` |
| Different statistic per column | `df.groupby("region").agg({"price": ["mean", "max"], "km": "sum"})` |
| Group by two columns | `df.groupby(["region", "fuel_type"])["price"].mean()` |
| Turn the second level into columns | `... .mean().unstack()` (add `fill_value=0` for counts) |
| Counts per two columns as a table | `df.groupby(["region", "fuel_type"]).size().unstack(fill_value=0)` |
| Group labels back as a normal column | `... .reset_index()` |
| Group on a binned number | `df.groupby("AgeCategory", observed=False)["Swim"].mean()` |
| Median, standard deviation, variance | `"median"`, `"std"`, `"var"` as function names |
| Number of distinct values per group | `df.groupby("region")["model"].nunique()` |

**Which row is the best in each group?**

```python
df.loc[df.groupby("region")["price"].idxmax()]                      # the most expensive sale in each region
df.sort_values("price", ascending=False).groupby("region").head(3)  # top 3 rows per region
```

**Add a group statistic to every row (`transform`):**

```python
df["region_total"] = df.groupby("region")["price"].transform("sum")
df["share_of_region"] = df["price"] / df["region_total"]            # each sale as a share of its region
df["vs_region_mean"] = df["price"] - df.groupby("region")["price"].transform("mean")
```

**Custom function per group:** `df.groupby("region")["price"].apply(lambda s: s.max() - s.min())` (range of prices per region).

**Keep only groups that satisfy a condition:** `df.groupby("model").filter(lambda g: len(g) >= 50)` keeps rows of models with at least 50 sales.

**Gotchas:**

- `groupby("c")["num"]` returns a **Series** indexed by the group. Use `.reset_index()` for a DataFrame, or `.plot(kind="bar")` directly.
- `groups.mean()` on a DataFrame with text columns fails or warns: select the numeric columns first, `groups[["a", "b"]].mean()`, or use `numeric_only=True`.
- `size()` counts rows including NaN, `count()` counts non-missing values only.
- Rows whose group key is NaN are **left out** unless you pass `dropna=False`.
- For a binned (category dtype) column pass `observed=False` to keep empty groups, otherwise a warning or missing bins appear.
- The group column becomes the index. Pass `as_index=False` or `.reset_index()` if you want it as a column.

### 6.5 Pivot tables

A pivot table is groupby plus unstack in one call:

```python
df.pivot_table(index="region", columns="fuel_type", values="price", aggfunc="mean", fill_value=0, margins=True)
```

| Argument | Meaning |
| --- | --- |
| `index` | Categories down the rows |
| `columns` | Categories across the top |
| `values` | The numeric column to summarise |
| `aggfunc` | `"mean"` (default), `"sum"`, `"count"`, `"max"`, or a list such as `["mean", "count"]` |
| `fill_value` | Replacement for empty cells |
| `margins=True` | Adds an `All` row and column of totals |

Crosstab counts; pivot\_table summarises a number; they give the same layout.

### 6.6 Merge and concatenate

```python
df_merged = pd.merge(df1, df2, how="inner", on="Country")
```

| `how` | Rows kept |
| --- | --- |
| `inner` (default) | Only keys present in **both** tables |
| `left` | Every row of `df1`; `NaN` where `df2` has no match |
| `right` | Every row of `df2` |
| `outer` | Every key from either table |

| I want | Code |
| --- | --- |
| Key has different names | `pd.merge(df1, df2, left_on="country", right_on="name")` |
| Match on several columns | `on=["country", "year"]` |
| Match on the index | `pd.merge(df1, df2, left_index=True, right_index=True)` or `df1.join(df2)` |
| See where each row came from | `pd.merge(df1, df2, on="id", how="outer", indicator=True)` (column `_merge`: both, left\_only, right\_only) |
| Same column name in both tables | `suffixes=("_x", "_y")` (default) or your own |
| Stack tables with the same columns | `pd.concat([df_a, df_b], ignore_index=True)` |
| Put tables side by side | `pd.concat([df_a, df_b], axis=1)` (aligned on the index) |

**Check after every merge:** compare `len()` before and after. An inner join drops unmatched rows; a key that repeats in the second table **multiplies** rows. Keys must match exactly: clean the key column (5.2) before merging. Keys in different types (int versus text) never match: convert with `astype`.

### 6.7 Duplicates, in one line

`df.duplicated().sum()` counts repeated rows and `df = df.drop_duplicates()` removes them (details and `subset=` in Section 4).

### 6.8 Reading a result: sentence starters for the Markdown answer

- "**Leinster** has the highest total sale amount (about X million, Y% of the total), followed by ..."
- "Within each model the share of automatic cars ranges from A% (model) to B% (model)."
- "The mean differs between groups (X in group 1, Y in group 2), but groups also differ in size (n = ...), so this may be partly chance."
- Always name the **unit** (EUR, seconds, years) and the **base** the percentage is out of (all rows, cleaned rows, or the row total).

## 7. Dates and time series: parse, slice, resample, rolling, shift

A **time series** is a set of numeric observations recorded over time, where the **order matters**. In pandas it is a DataFrame or Series with a **date index**. Standard route: **parse the dates, make them the index, slice by date, resample to a coarser frequency, smooth with a rolling mean, plot.** Plot recipes are in Section 8.

### 7.1 Load and parse dates

| Situation | Code |
| --- | --- |
| ISO dates (`2025-01-31`), date as the index | `pd.read_csv("f.csv", parse_dates=["date"], index_col="date")` |
| Same, in two steps | `df = pd.read_csv("f.csv", parse_dates=["date"])` then `df = df.set_index("date")` |
| Day-first dates (`31/01/2025`), Lab 9 | `pd.read_csv("f.csv", index_col="date", parse_dates=True, date_format="%d/%m/%Y")` |
| Day-first, older pandas without `date_format` | `parse_dates=["date"], dayfirst=True` |
| Convert a text column afterwards | `df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")` |
| Date and time | `pd.to_datetime(df["ts"], format="%d/%m/%Y %H:%M")` |
| Bad values become NaT (missing date) | `pd.to_datetime(df["date"], errors="coerce")` |
| Make an existing column the index | `df = df.set_index("date")` (and `df.reset_index()` to undo) |
| Make sure the order is by time | `df = df.sort_index()` |
| Check it worked | `df.dtypes` shows `datetime64[ns]`; `df.index` shows `DatetimeIndex` |

**Format codes:** `%Y` 4-digit year, `%y` 2-digit year, `%m` month number, `%d` day, `%H` hour (24h), `%M` minute, `%S` second, `%b` Jan, `%B` January. Example: `15/01/2024` is `%d/%m/%Y`; `2024-01` is `%Y-%m`.

**Gotcha:** without `parse_dates` the dates are plain text and slicing, resampling and `.dt` all fail. Day-first versus month-first: `03/02/2024` is 3 February with `%d/%m/%Y`. Check by looking at a date with a day above 12. If a plot shows dates out of order, the column is still text or the data is unsorted.

### 7.2 Explore a time series first

| Question | Code |
| --- | --- |
| Time span covered | `df.index.min()`, `df.index.max()` |
| Number of observations | `len(df)` |
| Frequency (daily, monthly, ...) | `pd.infer_freq(df.index)` (None means irregular or gaps) |
| Gaps between observations | `df.index.to_series().diff().value_counts()` |
| Missing dates | `pd.date_range(df.index.min(), df.index.max(), freq="D").difference(df.index)` |
| Summary statistics | `df.describe()` |
| Plot it | `df["close"].plot(figsize=(10, 5))` |

What to look for when you describe a series: **trend** (long-term rise or fall), **seasonality** (a pattern repeating every year, week, ...), **peaks and troughs**, **outliers or abrupt changes**, **variability** (does it grow or shrink?), **missing observations**. A series is **stationary** if its mean and variance stay roughly constant over time; most real series (prices, growing counts) are **non-stationary**.

### 7.3 Select by date

With a `DatetimeIndex`, `.loc` accepts partial date strings. Slices include **both** end points.

| I want | Code |
| --- | --- |
| One day | `df.loc["2025-03-01"]` |
| A whole year | `df.loc["2021"]` |
| A whole month | `df.loc["2021-06"]` |
| A range | `df.loc["2025-06":"2025-09"]` |
| From a date onwards | `df.loc["2025-10-01":]` |
| Up to a date | `df.loc[:"2025-03"]` |
| One column in a range | `df.loc["2021", "close"]` or `df.loc["2021"]["close"]` |
| First or last n rows | `df.head(5)`, `df.tail(5)` |
| Most expensive day | `df["close"].idxmax()` (the date) and `df["close"].max()` |

When the dates are an ordinary **column** (not the index), filter with a comparison:

```python
df[(df["date"] >= "2024-01-01") & (df["date"] < "2025-01-01")]    # calendar year 2024
df[df["date"].dt.year == 2024]                                    # same, using .dt
```

### 7.4 Pull parts out of a date: the .dt accessor

Works on a datetime **column**. For a date **index** use `df.index.year`, `df.index.month`, and so on.

| I want | Code |
| --- | --- |
| Year, month number, day | `df["date"].dt.year`, `.dt.month`, `.dt.day` |
| Quarter | `.dt.quarter` |
| Day of week (Monday = 0) | `.dt.dayofweek` |
| Month or day name | `.dt.month_name()`, `.dt.day_name()` |
| Week of year | `.dt.isocalendar().week` |
| Monthly period (`2024-01`) | `.dt.to_period("M")` |
| Text in a chosen format | `.dt.strftime("%Y-%m")` |
| Just the date, no time | `.dt.date` |
| Days between two dates | `(df["end"] - df["start"]).dt.days` |
| Span of the whole series in days | `(df["date"].max() - df["date"].min()).days` |

**Age at the time of sale** (Mock A, task 2c): `df["age"] = df["date"].dt.year - df["year"]` where `date` is the sale date and `year` the year of manufacture.

**Seasonality by calendar month** (all Januaries together): `df.groupby(df["date"].dt.month)["amount"].sum()`, or `df.groupby(df["date"].dt.month_name())` for names.

### 7.5 Resample: change the frequency

`resample` needs a **date index** and **an aggregation function**. Going from daily to monthly is **downsampling**.

```python
df_monthly = df.resample("ME").mean()          # average per month (Lab 9)
df["rainfall"].resample("QE").sum()            # total per quarter (lecture)
df["sales"].resample("ME").agg(["sum", "mean"]) # several statistics
```

| Code | Period | Note |
| --- | --- | --- |
| `"D"` | Day |  |
| `"W"` | Week (ends Sunday) | `"W-MON"` for other weekdays |
| `"ME"` | Month end | label is the last day of the month. Older pandas (before 2.2): `"M"` |
| `"MS"` | Month start | label is the 1st of the month |
| `"QE"` | Quarter end | Older pandas: `"Q"` |
| `"YE"` | Year end | Older pandas: `"Y"` or `"A"` |
| `"h"` | Hour |  |

If you get `ValueError: Invalid frequency: ME`, your pandas is older: use `"M"`.

| Aggregation | Use for |
| --- | --- |
| `.mean()` | Prices, temperatures, rates: a level |
| `.sum()` | Counts, sales amounts, rainfall: a total |
| `.count()` or `.size()` | Number of observations (sales) per period |
| `.max()`, `.min()`, `.first()`, `.last()` | High, low, opening, closing value |

Resampling to a **finer** frequency (upsampling, monthly to daily) creates gaps: fill them with `.ffill()` or `.interpolate()`.

### 7.6 Count or total per period, split by a category

This is the pattern behind "monthly number of sales for each fuel type" (Mock A, task 3b). Two equivalent ways:

```python
# A. date is a column: group by (month, category), count rows, put categories in columns
monthly = (df.groupby([pd.Grouper(key="date", freq="ME"), "fuel_type"])
             .size().unstack("fuel_type", fill_value=0))
monthly = monthly.resample("ME").sum()      # makes sure months with no sales at all still have a row (zeros)

# B. date is the index: group by category, resample each group, put categories in columns
monthly = df.groupby("fuel_type").resample("ME").size().unstack(0, fill_value=0)
```

`monthly` is now a DataFrame with one **column per fuel type** and one **row per month**, ready for `monthly.plot()`. `fill_value=0` records a category with no sales in a month as 0 (not NaN). Without the `resample("ME").sum()` line, a month with no sales for **any** category is missing from version A (the line then jumps over it and a rolling window counts rows, not months). Totals instead of counts: replace `.size()` with `["amount"].sum()`.

Another recipe, a count per year and category using `.dt`:

```python
df.groupby([df["date"].dt.year, "fuel_type"]).size().unstack(fill_value=0)
```

### 7.7 Rolling (moving) average

A **moving average** averages each observation with the ones before it inside a fixed-size **window**. It smooths short-term noise so the trend is visible. **Bigger window means smoother line.**

```python
rm = df["close"].rolling(7).mean()                 # 7-observation moving average
df_rm = df_combined.rolling(7).mean()              # every column at once (Lab 9)
rolling = monthly.rolling(3).mean()                # 3-month average of monthly counts (Mock A, 3c)
```

| I want | Code |
| --- | --- |
| Window of n observations | `.rolling(n).mean()` |
| No NaN at the start (use what exists) | `.rolling(7, min_periods=1).mean()` |
| Window by time (7 days, with date index) | `.rolling("7D").mean()` |
| Centred window | `.rolling(7, center=True).mean()` |
| Rolling sum, max, std | `.rolling(7).sum()`, `.max()`, `.std()` |
| Running average from the start | `.expanding().mean()` |

**Gotchas:**

- The first `window - 1` values are **NaN**, because the window is not full yet (3-month window: first 2 values missing). Say so if the plot starts later than the original.
- The window counts **rows, not days**. `rolling(7)` on a monthly series is 7 months. Resample first, then roll, if the question says "3-month rolling average" of daily data: `df.resample("ME").mean().rolling(3).mean()`.
- `rolling("7D")` looks at a time span and (unlike `rolling(7)`) gives values from the first row.

### 7.8 Changes between periods: diff, shift, pct\_change

| I want | Code |
| --- | --- |
| Change from the previous row | `s.diff()` |
| Percentage change from the previous row | `s.pct_change() * 100` |
| Previous value alongside the current | `df["prev"] = df["close"].shift(1)` |
| Value from a year ago (monthly data) | `s.shift(12)` |
| Change from a year ago | `s - s.shift(12)` or `s.pct_change(12)` |
| Monthly growth rate | `df["close"].resample("ME").last().pct_change() * 100` |
| Cumulative total | `s.cumsum()` |
| Largest rise in a day | `s.diff().idxmax()` |

The first value of `diff`, `shift` and `pct_change` is NaN. `pct_change` divides by the previous value, so a previous value of 0 gives `inf`.

### 7.9 Multiple time series and comparisons

```python
df_combined = pd.DataFrame({"Meta": meta_2021, "Amazon": amazon_2021})   # Lab 9: two Series, same date index
df_combined.plot(figsize=(11, 5.5))                                       # one line per column
```

- Build the DataFrame from Series with a dictionary: the keys become the column names and the rows align on the date index (dates missing in one series become NaN).
- Series on very different scales: plot one on a secondary axis, `df["a"].plot()` and `df["b"].plot(secondary_y=True)`, or rescale each to start at 100: `df / df.iloc[0] * 100`.
- Combine two files: `pd.concat([df1, df2], axis=1)` or `pd.merge(df1, df2, left_index=True, right_index=True)`.

### 7.10 Describing a time series in Markdown (3 sentences)

1. **Overall shape:** "Sales rise from about X in January to Y in December, an increase of Z%." (trend)
2. **Pattern:** "There is a clear seasonal pattern: peaks in January and July, lows in spring." (seasonality) and compare the series ("diesel falls while hybrid rises and overtakes it in October").
3. **Caveat or cause:** "The 3-month average smooths the spikes but its first two values are missing. Possible links to registration periods cannot be confirmed from this data."

Quote **at least one number** and name the **time period**.

## 8. Plotting: choose the chart, draw it, label it, interpret it

Every exam plot needs: **the right chart type, a title, labelled axes with units, a legend if there is more than one series, readable tick labels, and one or two sentences of interpretation.** Unlabelled plots lose marks even when the data is right.

### 8.1 Setup and rules

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# older Jupyter only (harmless otherwise); keep it alone on its line, a comment after it breaks the magic:
%matplotlib inline
```

- **Create, customise and show the plot in the same cell**: `plot(...)`, then `plt.title(...)`, `plt.xlabel(...)`, and finally `plt.show()`.
- Pandas `.plot()` is built on Matplotlib, so `plt.xlabel`, `plt.ylabel`, `plt.title`, `plt.ylim`, `plt.legend` work straight after it.
- To put several plots in one cell, call `plt.figure()` before each one, or use subplots (8.6).
- `plt.savefig("name.png", dpi=300)` goes **before** `plt.show()`.

### 8.2 Which chart for which question?

| Question | Chart | Data you plot |
| --- | --- | --- |
| How many per category / compare categories | **Bar** (`barh` if names are long) | `value_counts()` or `groupby(...).sum()` |
| Share of a whole, up to about 5 categories | **Pie** | `value_counts()` |
| Share of each category within another category | **Stacked bar** (100%) | `crosstab(..., normalize="index")` |
| Compare counts of two categories side by side | **Grouped bar** | `crosstab(a, b)` or `groupby([a, b]).size().unstack()` |
| Distribution of one number | **Histogram** | the numeric column |
| Spread, median, outliers of a number (by group) | **Box plot** | the column, or `df.boxplot(column="x", by="g")` |
| Relationship between two numbers | **Scatter** | two numeric columns |
| Change over time | **Line** | Series with date index |
| Several series over time | **Line, many columns** | DataFrame with date index |
| Relationship plus model | **Scatter plus fitted line** | 8.7 |

Do not use a pie for many categories or for numbers that are not parts of a whole. Do not use a line for unordered categories.

### 8.3 Pandas plot recipes

```python
df["region"].value_counts().plot(kind="bar", figsize=(6, 4.5), color="teal", rot=0)    # counts per category
df.groupby("region")["amount"].sum().sort_values().plot(kind="barh")                 # totals, horizontal
pd.crosstab(a, b).plot(kind="bar")                                                    # grouped bars
pd.crosstab(a, b, normalize="index").plot(kind="bar", stacked=True)                   # 100% stacked
df["age"].hist(bins=15, figsize=(7, 4), color="green", grid=False, rwidth=0.9)         # histogram
df.plot(kind="scatter", x="Swim", y="Cycle", s=40, color="darkblue", alpha=0.7)        # scatter
df["region"].value_counts().plot(kind="pie", autopct="%.1f%%", ylabel="")              # pie
df["close"].plot(figsize=(10, 5), lw=2)                                                # line
df[["price", "km"]].plot(kind="box")                                                  # box plots
df.boxplot(column="price", by="region")                                               # box plot per group
```

| Argument | Effect |
| --- | --- |
| `kind=` | `"line"` (default), `"bar"`, `"barh"`, `"hist"`, `"box"`, `"pie"`, `"scatter"`, `"area"` |
| `figsize=(w, h)` | Size in inches, for example `(8, 5)` |
| `title=` | Chart title (or `plt.title`) |
| `color=` | One colour name or a list: `["darkred", "orange", "teal"]` |
| `rot=` | Rotate x tick labels, for example `rot=0` or `rot=45` |
| `fontsize=` | Tick label size |
| `width=` | Bar width, 0 to 1 |
| `stacked=True` | Stack the bars or areas |
| `bins=` | Number of histogram bins |
| `rwidth=0.9`, `grid=False` | Histogram: gaps between bars, remove grid |
| `alpha=` | Transparency 0 to 1 (overlapping points or histograms) |
| `s=`, `marker=` | Scatter point size and shape (`"o"`, `"x"`, `"^"`, `"+"`) |
| `lw=` or `linewidth=` | Line thickness |
| `legend=True/False` | Show or hide the legend |
| `xlim=`, `ylim=`, `logy=True` | Axis range, log axis |
| `secondary_y=True` | Second y-axis for a series on another scale |
| `subplots=True` | One panel per column |
| `ax=ax` | Draw on an existing axes (8.6) |
| `autopct="%.1f%%"` | Pie: show percentage labels |

**Plotting rules of thumb**

- `value_counts()` returns the biggest first; `.sort_index()` sorts by label (use it for age bands or months), `.sort_values()` by size.
- Bars from a **DataFrame** (several columns): one group of bars per **row**, one colour per **column**. Use `.T` to swap them.
- Line plots use the **index** as the x axis, so the index must be sorted dates for a time series.
- A histogram takes one numeric column; a bar chart takes already-counted values.
- Overlay two groups on one histogram: `df[df["h"] == "m"]["x"].hist(alpha=0.5, label="m")` then the same for `f`, then `plt.legend()`.

### 8.4 Labelling and styling checklist

```python
plt.title("Total sale amount by region", fontsize=13)
plt.xlabel("Region", fontsize=12)
plt.ylabel("Total sale amount (EUR)", fontsize=12)          # always give units
plt.legend(title="Fuel type", loc="upper left", bbox_to_anchor=(1, 1))   # legend outside the plot
plt.xticks(rotation=45, ha="right")                          # long labels
plt.ylim(0, None)                                            # start bars at zero
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()                                           # stops labels being cut off
plt.show()
```

| I want | Code |
| --- | --- |
| Numbers on top of bars | `ax = counts.plot(kind="bar")` then `ax.bar_label(ax.containers[0])` |
| Remove the odd `y` label on a pie | `ylabel=""` or `ax.set_ylabel(None)` |
| Horizontal reference line | `plt.axhline(0, color="grey", linestyle="--")` |
| Vertical reference line (a date or value) | `plt.axvline(x, color="red")` |
| Label one point | `plt.annotate("peak", xy=(x, y), xytext=(x2, y2), arrowprops=dict(arrowstyle="->"))` |
| Axis range | `plt.xlim(0, 100)`, `plt.ylim(0, 1000)` |
| Log scale | `plt.yscale("log")` |
| Colour palette for categories | `color=["darkred", "orange", "teal"]` or `colormap="tab10"` |
| Save to file | `plt.savefig("chart.png", dpi=300, bbox_inches="tight")` (before `plt.show()`) |

### 8.5 Plain Matplotlib (lecture 7)

The steps: create the figure, add the plot, customise, show.

```python
plt.figure(figsize=(7, 5))
plt.plot(x, y, color="darkgreen", marker="o")                      # line (label="name" for a legend)
plt.scatter(x, y, s=100, c="darkblue", marker="^")                 # scatter
sc = plt.scatter(x, y, s=100, c=values, cmap="RdYlGn")             # colour points by a third variable
plt.colorbar(sc, label="Goal difference")
plt.bar(labels, values, color="coral")                             # vertical bars
plt.barh(labels, values, color="navy")                             # horizontal bars (use plt.tight_layout())
plt.pie(values, labels=labels, colors=colours, autopct="%.2f%%")   # pie
plt.hist(values, bins=10)                                          # histogram
plt.xlabel("x"); plt.ylabel("y"); plt.title("Title")
plt.show()
```

### 8.6 Several plots at once

```python
fig, axes = plt.subplots(1, 2, figsize=(11, 4))            # 1 row, 2 columns
df["age"].hist(ax=axes[0], bins=10)
axes[0].set_title("Age"); axes[0].set_xlabel("Years")
df.plot(kind="scatter", x="age", y="price", ax=axes[1])
axes[1].set_title("Price against age")
fig.tight_layout()
plt.show()
```

Two series on the same axes: `ax = a.plot(label="A")`, then `b.plot(ax=ax, label="B")` and `ax.legend()`. For three time series from a wide DataFrame, `df.plot()` already draws one coloured line per column.

### 8.7 Scatter plot with a regression line (Lab 6)

```python
from sklearn.linear_model import LinearRegression
x = df[["gdp"]].values                  # 2D input
y = df["health"].values
model = LinearRegression().fit(x, y)
plt.figure(figsize=(8, 5.5))
plt.scatter(x, y, alpha=0.7)
xs = np.array([[x.min()], [x.max()]])   # two end points
plt.plot(xs, model.predict(xs), "r", linewidth=2)     # fitted line
plt.xlabel("GDP per capita"); plt.ylabel("Health (life expectancy)"); plt.title("GDP vs health")
plt.show()
```

The slope is `model.coef_[0]` and the intercept `model.intercept_` (Section 9). Use `import numpy as np` first.

### 8.8 Interpreting a plot (the Markdown paragraph)

Answer these in order, with numbers:

1. **What is plotted** (variables, unit, period or group).
2. **The main pattern:** the biggest and smallest bars, the typical value and spread of a histogram, a trend or seasonal peaks in a line, the direction and strength of a scatter (positive, negative, none; tight or loose).
3. **A caveat or exception:** outliers, a skewed distribution, a small group, correlation is not causation, the data may not represent all sales.

Words that fit: **right-skewed** (long tail of high values), **symmetric**, **bimodal** (two peaks), **outlier**, **upward or downward trend**, **seasonal**, **positively correlated**.

### 8.9 When the plot looks wrong

| Symptom | Likely cause and fix |
| --- | --- |
| Two plots merged into one picture | Add `plt.figure()` before the second plot |
| Blank or text-only output | `plt.show()` missing, or the plot is in a different cell from its labels |
| Time series plotted against 0, 1, 2, ... | The dates are not the index: `df.set_index("date")` |
| Lines connect in a zigzag | Data not sorted: `df.sort_index()` |
| Bars in an odd order | `value_counts()` sorts by size: add `.sort_index()` |
| `TypeError: no numeric data to plot` | The column is text: convert (`pd.to_numeric`) or you passed the wrong column |
| Category labels overlap | `rot=45`, `plt.xticks(rotation=45, ha="right")`, `barh`, or a larger `figsize` |
| Legend hides the data | `plt.legend(loc="upper left", bbox_to_anchor=(1, 1))` then `plt.tight_layout()` |
| Pie shows `y` on the side | `ylabel=""` |
| Stacked bar errors with negative numbers | Stacking needs same-sign values: use plain bars |

## 9. Modelling and prediction: correlation, regression, classification, evaluation

**Supervised learning** learns from labelled examples. **Regression** predicts a **number** (price, profit, tip). **Classification** predicts a **class label** (spam or not, Pop or Rock, species). Every scikit-learn model uses the same three steps: **create, fit, predict**.

```python
model = SomeModel(parameter=value)   # 1. create
model.fit(X_train, y_train)          # 2. learn from training data
y_pred = model.predict(X_new)        # 3. predict for new rows (same columns as X)
```

### 9.1 Which model, which metric?

| Task | Model | Import | Key parameter | Report |
| --- | --- | --- | --- | --- |
| Predict a number | `LinearRegression()` | `sklearn.linear_model` | none | coefficients, intercept, R squared, predictions |
| Classify, similarity-based | `KNeighborsClassifier(n_neighbors=k)` | `sklearn.neighbors` | `k` (choose by cross-validation) | accuracy, confusion matrix, F1 |
| Classify, rules | `DecisionTreeClassifier(max_depth=d)` | `sklearn.tree` | `max_depth` (limits overfitting) | accuracy, confusion matrix, tree rules |

### 9.2 Prepare X and y

- **X** = the input (descriptive) features: a **DataFrame with 2 dimensions**, numeric only, no missing values. Even one feature must be `df[["col"]]` (double brackets), not `df["col"]`.
- **y** = the target: one column, `df["col"]`. Never include y (or a column derived from y) in X.

```python
y = df["genre"]                                        # target label
X = df.drop(columns=["genre", "artist_name", "track_name"])   # keep numeric inputs only (Lab 7)
X = df[["gdp", "social_support", "freedom"]]           # or choose the features explicitly
X = pd.get_dummies(X, columns=["fuel_type"], dtype=int)  # text features to 0/1 columns (5.9)
X = X.dropna()                                         # models cannot take NaN (keep y aligned: use df.dropna() first)
```

| Need | Do |
| --- | --- |
| Text feature | one-hot encode with `pd.get_dummies` (5.9) |
| Features on different scales (KNN, comparing coefficients) | scale with `StandardScaler` or `MinMaxScaler` (5.8) |
| IDs, names, free text | drop them |
| Missing values | drop or fill first (Section 4) |

### 9.3 Correlation and regression

**Correlation** (Pearson) measures the strength and direction of a **linear** relationship between two numbers: +1 strong positive, -1 strong negative, 0 none.

```python
df.corr(numeric_only=True)                                 # all pairs
df[["total_bill", "tip"]].corr()                           # chosen columns
df.corr(numeric_only=True)["health"].sort_values(ascending=False)   # everything against one target
```

Rough guide: about 0.7 and above strong, 0.4 to 0.7 moderate, below 0.3 weak (as a sign, not a rule). **Correlation is not causation**: a confounder (heatwave drives ice cream sales and sunburn), reverse causality, or chance can produce it.

**Simple linear regression** (one input): `y = intercept + slope x`.

```python
from sklearn.linear_model import LinearRegression
X = df[["gdp"]]                     # 2D
y = df["health"]
model = LinearRegression()
model.fit(X, y)
print(f"Intercept: {model.intercept_:.3f}")
print(f"Slope: {model.coef_[0]:.3f}")        # change in y for +1 in x
model.predict([[1.2], [1.5]])               # predictions for new x values (list of rows)
model.score(X, y)                           # R squared
```

**Multiple linear regression** (several inputs): `y = b0 + b1 x1 + b2 x2 + ...`. Same code with a wider X.

```python
predictors = ["gdp", "social_support", "freedom", "corruption"]
X = df[predictors]
model = LinearRegression().fit(X, df["health"])
pd.Series(model.coef_, index=predictors)             # one coefficient per feature
```

**Compare which input matters most (Lab 6):** raw coefficients depend on the units, so **standardise first**, then compare absolute sizes:

```python
from sklearn.preprocessing import StandardScaler
X_scaled = StandardScaler().fit_transform(df[predictors])
model = LinearRegression().fit(X_scaled, df["health"])
for name, coef in zip(predictors, model.coef_):
    print(f"{name}: {coef:.4f}")                      # largest absolute value = strongest relationship
```

Caveat to state: if the features are strongly correlated with each other, coefficients are unreliable as a measure of importance.

| I want | Code |
| --- | --- |
| Predicted values for the training rows | `model.predict(X)` |
| Residuals (actual minus predicted) | `y - model.predict(X)` |
| R squared (share of variance explained, 0 to 1) | `model.score(X, y)` or `r2_score(y, y_pred)` |
| Mean absolute error | `mean_absolute_error(y, y_pred)` |
| Root mean squared error | `np.sqrt(mean_squared_error(y, y_pred))` |
| Plot with the fitted line | 8.7 |

(`from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error`.) A slope is read as: "each extra unit of x goes with an average change of slope units in y." An R squared of 0.76 means the model explains about 76% of the variation in y.

### 9.4 Classification: KNN and decision tree

**KNN (k-nearest neighbours)** is a lazy learner: it stores the training data and classifies a new case by **majority vote of its k closest training cases** (Euclidean distance on the features). Small k: flexible but noisy (can overfit). Large k: smoother (can underfit). **Features must be on comparable scales**, because large-valued features dominate the distance.

**Decision tree** is an eager learner: it learns a tree of rules (`feature <= value`) that splits the training data into purer groups. Needs no scaling. An unrestricted tree can memorise the training data (overfit), so limit `max_depth`.

```python
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
knn = KNeighborsClassifier(n_neighbors=3).fit(X_train, y_train)
tree = DecisionTreeClassifier(max_depth=4, random_state=0).fit(X_train, y_train)
knn.predict(X_test)                       # predicted labels
knn.predict([[51.0, 15.6, 235.0, 5400.0]])[0]   # one new case: same columns, same order as X
knn.predict_proba(X_test)                 # class probabilities
knn.classes_                              # label order used in matrices and reports
```

| Tree extra | Code |
| --- | --- |
| Feature importance | `pd.Series(tree.feature_importances_, index=X.columns).sort_values(ascending=False)` |
| Rules as text | `from sklearn.tree import export_text` then `print(export_text(tree, feature_names=list(X.columns)))` |
| Draw the tree | `from sklearn.tree import plot_tree` then `plt.figure(figsize=(12, 7))` and `plot_tree(tree, feature_names=X.columns, class_names=tree.classes_, filled=True)` |
| Training versus test accuracy | `tree.score(X_train, y_train)` and `tree.score(X_test, y_test)` |

### 9.5 Evaluate with a train/test split

```python
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)
```

- `test_size=0.4` means 40% test, 60% train (Lab 7: "60/40 split"). `random_state=1` makes the split repeatable; without it every run differs (Lab 8).
- `stratify=y` keeps the class proportions equal in both parts.
- Order of the four outputs: **X\_train, X\_test, y\_train, y\_test**.
- **Never evaluate on the training data**: it overstates performance (overfitting).

```python
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, f1_score, precision_score, recall_score
y_pred = model.predict(X_test)
accuracy_score(y_test, y_pred)                          # fraction correct
confusion_matrix(y_test, y_pred)                        # rows = actual, columns = predicted
print(classification_report(y_test, y_pred))            # precision, recall, F1 per class
f1_score(y_test, y_pred, pos_label="Rock")              # binary: F1 of the class you name
f1_score(y_test, y_pred, average="macro")               # multiclass: average over classes
```

**Confusion matrix.** `sklearn` orders rows and columns by **sorted label** (see `model.classes_`). Rows are the actual class, columns the predicted class. For labels `No`, `Yes` (positive = `Yes`):

|  | Predicted No | Predicted Yes |
| --- | --- | --- |
| **Actual No** | TN (true negative) | FP (false positive) |
| **Actual Yes** | FN (false negative) | TP (true positive) |

With the Yes class as positive: **accuracy** = (TP + TN) / all; **precision** = TP / (TP + FP) (of those predicted positive, how many are right); **recall** = TP / (TP + FN) (of the real positives, how many were found); **F1** = 2 x precision x recall / (precision + recall). In a multiclass matrix, the diagonal is correct; read a row to see where a class is mistaken for others.

| Metric | Use when | In code |
| --- | --- | --- |
| Accuracy | Classes roughly balanced | `accuracy_score` |
| Precision | False alarms are costly (spam filter) | `precision_score(y, p, pos_label="Yes")` |
| Recall | Missing a case is costly (disease) | `recall_score(y, p, pos_label="Yes")` |
| F1 | One number for an imbalanced problem | `f1_score(y, p, pos_label="Yes")` |

**Always compare with a baseline:** the accuracy of always predicting the most frequent class is `y.value_counts(normalize=True).max()`. If a model barely beats it, it has learned little (and on imbalanced data accuracy alone misleads: 95% accuracy is useless if 95% of rows are one class).

Display the matrix as a picture:

```python
from sklearn.metrics import ConfusionMatrixDisplay
ConfusionMatrixDisplay.from_predictions(y_test, y_pred, cmap="Blues")
plt.title("Confusion matrix"); plt.show()
```

As a labelled table: `pd.DataFrame(confusion_matrix(y_test, y_pred), index=model.classes_, columns=model.classes_)`.

### 9.6 Cross-validation (more reliable than one split)

A single random split can give a lucky or unlucky score. **k-fold cross-validation** splits the data into k folds, tests on each fold in turn (training on the rest) and **averages** the k scores. Every row is used for both training and testing.

```python
from sklearn.model_selection import cross_val_score
scores = cross_val_score(KNeighborsClassifier(n_neighbors=3), X, y, cv=5, scoring="accuracy")
print(scores)                                   # one score per fold
print(f"Mean accuracy: {scores.mean():.3f}")    # the answer
pd.Series(scores, index=[f"Fold {i}" for i in range(1, 6)])    # Lab 8 layout
```

`cross_val_score` takes the **raw** `X` and `y` (not the split data) and fits the model itself. Other scoring options: `"f1"` (needs `pos_label` handling: use `"f1_macro"` or `"f1_weighted"` for multiclass), `"precision"`, `"recall"`.

**Choose k (Lab 7): loop, store, plot, pick the best.**

```python
mean_acc = {}
for k in range(1, 11):
    knn = KNeighborsClassifier(n_neighbors=k)
    mean_acc[k] = cross_val_score(knn, X, y, cv=5, scoring="accuracy").mean()
s = pd.Series(mean_acc)
ax = s.plot(marker="o", figsize=(8, 5), color="darkorange")
ax.set_xlabel("Number of neighbours (k)"); ax.set_ylabel("Cross-validation accuracy"); ax.yaxis.grid()
plt.show()
best_k = s.idxmax()                              # k with the highest accuracy
print(s.sort_values(ascending=False).head(), best_k)
```

**Compare feature subsets (Lab 7, task 4):**

```python
subsets = {"rhythm_mood": ["danceability", "energy", "tempo", "valence"],
           "acoustic_vocal": ["acousticness", "instrumentalness", "liveness", "speechiness"]}
for name, cols in subsets.items():
    acc = cross_val_score(KNeighborsClassifier(n_neighbors=best_k), X[cols], y, cv=5).mean()
    print(f"{name}: {acc:.3f}")
```

Same loop idea for tree depth: `DecisionTreeClassifier(max_depth=d)` for `d` in 1 to 10.

**Variants:** `cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=1)` keeps class balance and shuffles. If the rows are **sorted** (by date or by class), plain `cv=5` can put whole classes in one fold: shuffle with `KFold(5, shuffle=True, random_state=1)`.

### 9.7 Pipelines: scale (and model) without leaking

If you scale the whole data set first and then cross-validate, information from the test fold leaks into the scaling. A **Pipeline** scales **inside each fold**, using only the training part.

```python
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import StandardScaler
pipe = Pipeline([("scale", StandardScaler()), ("knn", KNeighborsClassifier(n_neighbors=5))])
print(cross_val_score(pipe, X, y, cv=5).mean())          # scaling happens inside every fold
pipe.fit(X_train, y_train); pipe.predict(X_test)         # or with a train/test split
pipe2 = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))   # shorter, auto-named steps
```

Text classification uses the same idea with a vectoriser as the first step (Section 10).

### 9.8 Overfitting, leakage and good practice

- **Overfitting**: great training score, much worse test score (tree with no depth limit; KNN with k=1). Fix: test on unseen data, cross-validate, simplify (smaller depth, larger k).
- **Data leakage**: information from the test set or from the target sneaks into training (scaling before splitting, a feature derived from the target, duplicate rows in both sets). Symptom: suspiciously high accuracy.
- Keep the **same columns, same order** for training and prediction. Scale new inputs with the **same fitted scaler** (`scaler.transform`, not `fit_transform`).
- Run the final answer on test or cross-validated data, **not** on the data the model was tuned on.
- Report with the metric **and what it is out of**: "5-fold cross-validated accuracy of 0.87 (baseline 0.60)."

### 9.9 Markdown answer templates

- **Regression:** "I fitted a linear regression of health on GDP. Slope X means each extra unit of GDP goes with an average rise of X in health (intercept Y). R squared is Z, so the model explains about Z% of the variation. This shows association, not causation."
- **Comparing features:** "After Z-score scaling, social\_support has the largest coefficient (X), so it has the strongest relationship with health. Features are correlated with each other, so coefficients may be unreliable."
- **Classifier evaluation:** "A KNN (k=5) classifier scored accuracy A on a 70/30 split, against a baseline of B for always predicting the majority class. The confusion matrix shows most errors are class P predicted as Q (n cases), so recall for P is R."
- **Choosing k:** "The best cross-validated accuracy was A at k=K. Larger k smoothed the predictions but accuracy fell beyond k=M."

### 9.10 Typical errors in modelling code

| Error or warning | Cause and fix |
| --- | --- |
| `Expected 2D array, got 1D array instead` | X was a Series: use `df[["col"]]`, or `.values.reshape(-1, 1)` |
| `could not convert string to float: 'Diesel'` | A text column is in X: drop it or one-hot encode (5.9) |
| `Input X contains NaN` | Drop or fill missing values first (Section 4) |
| `Found input variables with inconsistent numbers of samples` | X and y have different lengths: drop NaN rows from the whole DataFrame before splitting |
| `X has feature names, but ... was fitted without feature names` (warning) | Fitted on a numpy array but predicting with a DataFrame (or the reverse): be consistent |
| `n_neighbors <= n_samples` error | k is larger than the training set |
| Different accuracy on every run | No `random_state` in `train_test_split`: set one, or use cross-validation |
| `pos_label=... is not a valid label` | The label text does not match: check `y.unique()` (case and spelling) |
| Accuracy near 100% | Look for leakage (target-derived feature, duplicates, scaling before splitting) |

## 10. Text mining: tokens, document-term matrix, TF-IDF, similarity, text classification

**Pipeline:** raw documents, then **tokenise** (split into terms), **preprocess** (lower case, stop words, rare terms), **vectorise** (numbers), then **analyse** (similarity, classification). Text must become a numeric **document-term matrix** before any scikit-learn model can use it.

### 10.1 Vocabulary

| Term | Meaning |
| --- | --- |
| Document | One text item (an email, a post, a review) |
| Corpus | The whole collection of documents |
| Token or term | One word after splitting the text |
| Vocabulary | The set of distinct terms in the corpus (m terms) |
| Bag of words | Each document is a vector of term counts; word order and context are lost |
| Document-term matrix (DTM) | Rows = documents, columns = terms, cells = counts. Size: n documents x m terms |
| Sparse | Almost all cells are 0 (often more than 98%), so scikit-learn stores it as a sparse matrix |
| n-gram | n adjacent tokens as one term. Bigram: `"new dublin"`. Keeps some word order but makes the vocabulary much larger |
| Stop words | Very common words (`the`, `and`, `of`) carrying little meaning |
| Stemming or lemmatisation | Reduce words to a root (`computing`, `computer` become `comput`) to cut the vocabulary |
| TF-IDF | Term frequency x inverse document frequency: up-weights terms frequent in this document but rare in the corpus |
| Cosine similarity | Similarity of two documents as the cosine of the angle between their vectors: 1 identical direction, 0 no shared terms |
| Synonymy, homonymy, polysemy | Different words with one meaning (residence, abode); one word with unrelated meanings (jaguar); one word with related meanings (bank). They make bag-of-words matching imperfect |

### 10.2 Plain Python first: tokens and word counts

```python
text = "IMF cuts global growth outlook"
tokens = text.lower().split(" ")                          # split on spaces: ['imf', 'cuts', ...]
from collections import Counter
Counter(tokens).most_common(5)                            # word frequencies
from sklearn.feature_extraction.text import CountVectorizer
tokenize = CountVectorizer().build_tokenizer()            # scikit-learn's tokeniser
tokenize("Bad-news ahead? The IMF cuts outlook")          # ['Bad', 'news', 'ahead', 'The', 'IMF', 'cuts', 'outlook']
```

The default tokeniser keeps runs of two or more letters or digits and drops punctuation and single letters. For hashtags, mentions and URLs it is not ideal (`#Career` becomes `Career`, a URL splits into pieces). `str.split()` is crude: it leaves punctuation attached.

### 10.3 Build the document-term matrix: CountVectorizer

```python
from sklearn.feature_extraction.text import CountVectorizer
df = pd.read_csv("social-media.tsv", sep="\t").set_index("ID")    # tab-separated file (Lab 8)
documents = df["Content"]                                          # the texts (Series or list of strings)
target = df["English"]                                             # the class labels

vectorizer = CountVectorizer(min_df=10, stop_words=None)
X = vectorizer.fit_transform(documents)         # learn the vocabulary AND build the matrix
print(X.shape)                                  # (number of documents, number of terms)
terms = vectorizer.get_feature_names_out()      # array of all terms, in column order
print(f"Vocabulary has {len(terms)} distinct terms")
vectorizer.vocabulary_["world"]                 # which column holds this term
```

| Parameter | Effect |
| --- | --- |
| `stop_words="english"` | Remove built-in English stop words (`None` keeps them) |
| `stop_words=["and", "the"]` | Your own stop list |
| `min_df=5` | Keep terms found in at least 5 documents (an integer count); `min_df=0.01` means at least 1% |
| `max_df=0.9` | Drop terms found in more than 90% of documents (a float is a proportion) |
| `ngram_range=(1, 2)` | Use single words and bigrams; `(2, 2)` only bigrams |
| `lowercase=True` | Default: converts to lower case |
| `binary=True` | 1 if the term appears, instead of a count |
| `max_features=1000` | Keep only the 1000 most frequent terms |
| `token_pattern=...` | Change what counts as a token (regular expression) |

**Three methods, never mix them up:**

- `fit_transform(train_docs)`: learn the vocabulary **from the training documents** and return the matrix.
- `transform(new_docs)`: build the matrix for new or test documents **with the existing vocabulary** (terms not in the vocabulary are ignored).
- `fit(...)`: only learn the vocabulary.

Never call `fit_transform` on the test set: it would learn a different vocabulary and the columns would not line up.

### 10.4 Look inside the matrix

```python
dtm = pd.DataFrame(X.toarray(), columns=terms, index=documents.index)    # sparse to a readable table (small corpora only)
dtm.sum().sort_values(ascending=False).head(10)             # the 10 most frequent terms overall
dtm.loc[5].nlargest(5)                                      # top terms in one document
dtm.groupby(target.values).sum().T                          # term counts per class (columns = classes)
dtm.groupby(target.values).sum().T[1].nlargest(10)          # top terms of class 1
(dtm > 0).sum().sort_values(ascending=False).head(10)       # document frequency: in how many documents each term appears
1 - X.nnz / (X.shape[0] * X.shape[1])                       # sparsity (share of zero cells)
```

On a **large** corpus avoid `toarray()` (memory); use `np.asarray(X.sum(axis=0)).ravel()` to get term totals and `pd.Series(totals, index=terms)`.

### 10.5 TF-IDF weighting

Raw counts treat every word equally. TF-IDF multiplies the count (TF) by an **inverse document frequency** that is small for terms present in almost every document, so distinctive terms stand out. Example: a term used 3 times in a document and found in 50 of 1000 documents is more important than a term used 4 times but found in 250 of 1000.

```python
from sklearn.feature_extraction.text import TfidfVectorizer, TfidfTransformer
tfidf = TfidfVectorizer(stop_words="english", min_df=5)       # same preprocessing arguments as CountVectorizer
X = tfidf.fit_transform(documents)
pd.Series(X[0].toarray().ravel(), index=tfidf.get_feature_names_out()).nlargest(5)   # most distinctive terms of document 0
# equivalently, in two steps: counts first, then reweight
X_counts = CountVectorizer().fit_transform(documents)
X_tfidf = TfidfTransformer().fit_transform(X_counts)
```

`TfidfVectorizer` = `CountVectorizer` + `TfidfTransformer` in one object. TF-IDF rows are also length-normalised.

### 10.6 Document similarity: cosine

```python
from sklearn.metrics.pairwise import cosine_similarity
cosine_similarity(X[0], X[1])[0, 0]                 # two documents (rows 0 and 1) -> one number
S = cosine_similarity(X)                            # all pairs: n x n matrix, diagonal = 1
np.fill_diagonal(S, 0)                              # ignore each document's similarity with itself
sim = pd.DataFrame(S, index=documents.index, columns=documents.index)
sim["doc_id"].sort_values(ascending=False).head(5)  # the 5 documents most similar to doc_id
sim.stack().idxmax()                                # the most similar pair (row id, column id)
cosine_similarity(vectorizer.transform(["my query text"]), X)[0]   # a new text against every document
```

- 1 means identical term distribution, 0 means no terms in common. Counts never go negative, so the range is 0 to 1.
- Documents about the same thing in different words score low (synonymy): `jaguars are expensive cars` against `a jaguar is a costly vehicle` is 0.0 without stemming.
- Higher similarity needs preprocessing that matches the question: stop words and TF-IDF usually give more meaningful scores than raw counts.

### 10.7 Text classification (Lab 8)

The training documents are vectorised, then any classifier (KNN, logistic regression, SVM) is trained on the matrix as with numeric data.

**Step by step, with a train/test split.** The split happens on the **documents**, and the vectoriser is fitted on the **training** documents only.

```python
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
train_docs, test_docs, train_y, test_y = train_test_split(documents, target, test_size=0.3, random_state=1)

vectorizer = CountVectorizer(min_df=10)
train_X = vectorizer.fit_transform(train_docs)       # fit on training documents only
test_X = vectorizer.transform(test_docs)             # reuse the training vocabulary
model = KNeighborsClassifier(n_neighbors=3).fit(train_X, train_y)
predicted = model.predict(test_X)
print(f"Accuracy = {accuracy_score(test_y, predicted):.4f}")
model.predict(vectorizer.transform(["a new document"]))     # classify a new text
```

(Lab 8 vectorised **all** documents once and then split the matrix. That is acceptable when the question says so, but fitting the vocabulary on the training documents only is the stricter method; mention which you used.)

**Cross-validation of the whole process with a Pipeline** (best practice; the vectoriser is re-fitted inside every fold):

```python
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score
p = Pipeline([("vec", CountVectorizer(stop_words="english")),
              ("tfidf", TfidfTransformer()),
              ("clf", KNeighborsClassifier(n_neighbors=3))])
scores = cross_val_score(p, documents, target, cv=5, scoring="accuracy")      # raw documents in, no matrix needed
print(scores, scores.mean())
p.fit(train_docs, train_y); p.predict(test_docs)                                # or with a hold-out split
```

If the matrix `X` is already built, `cross_val_score(KNeighborsClassifier(n_neighbors=3), X, target, cv=5)` is the Lab 8 version.

**Evaluation:** same as Section 9.5: accuracy, `confusion_matrix`, `classification_report`, and the baseline (`target.value_counts(normalize=True)`). Repeating a **random** split gives a different accuracy each time; cross-validation averages that out.

### 10.8 Which preprocessing for which task?

| Choice | Use | Avoid |
| --- | --- | --- |
| `stop_words="english"` | Topic and content tasks (news categories, spam) | **Language detection**: common words such as `the` or `de` are strong clues (Lab 8) |
| `min_df` of 5 to 10 | Remove typos and one-off words, cut dimensions and noise | Very small corpora |
| `ngram_range=(1, 2)` | Phrases matter (`not good`, `new york`) | Memory limits: the vocabulary grows a lot |
| TF-IDF | Distinctive terms matter (similarity, long documents of differing length) | - |
| `lowercase=True` | Almost always | Case carries meaning (names, acronyms) |
| Custom tokeniser or `token_pattern` | Hashtags, mentions, emojis carry meaning | - |

### 10.9 Typical problems

| Problem | Fix |
| --- | --- |
| `ValueError: empty vocabulary` | Every term was filtered out: lower `min_df`, drop `stop_words`, or check the input is a Series of strings |
| `AttributeError: 'float' object has no attribute 'lower'` | Missing text (NaN) in the documents: `df["Content"].dropna()` or `.fillna("")` |
| Test matrix has different columns | You called `fit_transform` on the test set: use `transform` |
| `MemoryError` or very slow | Too many terms or `toarray()` on a big matrix: raise `min_df`, use `max_features`, skip `toarray()` |
| Accuracy suspiciously high | Duplicate texts in train and test, or the label is hidden in the text |
| Passed one string, not a list | `fit_transform("some text")` treats the string as characters: pass `["some text"]` |

### 10.10 Markdown answer template

> I tokenised the 5,000 posts with `CountVectorizer` (lower case, terms in at least 10 documents), giving a document-term matrix of 5,000 documents x 412 terms. I kept stop words because common words help identify the language. A kNN classifier (k=3) with 5-fold cross-validation reached a mean accuracy of 0.91 (folds ranged from 0.89 to 0.93), against a baseline of 0.52 for always predicting the majority class. A single 70/30 split gave different accuracies on different random splits, which is why I used cross-validation.

## 11. Data formats and collection: CSV, JSON, XML, pickle, downloads

**Structured** data is a consistent table (CSV). **Semi-structured** data has flexible, nested fields (JSON, XML). **Unstructured** data is free-form (text, images, audio). The exam loads data with pandas (Section 2) but may give you JSON or XML, or ask for the standard-library `csv` module. Web scraping and web APIs are not examined: a short summary is in 11.7.

### 11.1 Which format, which tool?

| Format | Looks like | Python (standard library) | Pandas |
| --- | --- | --- | --- |
| **CSV** (comma), **TSV** (tab) | Rows of values split by `,` or tab, header line first | `csv.DictReader`, `csv.DictWriter`, `csv.reader`, `csv.writer` | `pd.read_csv(...)`, `df.to_csv(...)` |
| **JSON** | `{"key": value}` objects and `[...]` arrays, nested | `json.loads`, `json.load`, `json.dumps`, `json.dump` | `pd.DataFrame(list_of_dicts)`, `pd.json_normalize`, `pd.read_json`, `df.to_json` |
| **XML** | `<tag>value</tag>` tree with optional attributes | `xml.etree.ElementTree` | `pd.read_xml` (needs `lxml`) |
| **Pickle** | Binary dump of Python objects (not human readable) | `pickle.dump`, `pickle.load` | `df.to_pickle`, `pd.read_pickle` |

### 11.2 CSV with the csv module (Lab 2)

```python
import csv
rows = []
try:
    with open("restaurants.csv", "r", encoding="utf-8", newline="") as fin:
        reader = csv.DictReader(fin)               # each row becomes a dict keyed by the header
        for row in reader:
            rows.append(row)                       # ALL values are strings, even numbers
except IOError as e:
    print(f"File Error: {e}")
print(len(rows), list(rows[0].keys()))             # number of rows, feature names

fields = ["code", "name", "population"]
with open("output.csv", "w", encoding="utf-8", newline="") as fout:
    writer = csv.DictWriter(fout, fieldnames=fields)    # you must name the fields
    writer.writeheader()
    for row in rows:
        writer.writerow(row)                       # or writer.writerows(rows)
```

| I want | Code |
| --- | --- |
| Rows as lists instead of dicts | `r = csv.reader(fin)`, then `header = next(r)` and `for row in r:` |
| Tab or semicolon separated | `csv.DictReader(fin, delimiter="\t")` and the same for `DictWriter` |
| Write plain rows | `csv.writer(fout).writerow(["a", "b"])` |
| Convert a value to a number | `int(row["population"])`, `float(row["life_expect"])` |
| Number of features | `len(rows[0])` |
| Print an aligned table | `print(f"{row['name']:<25} {row['city']}")` (`<25` = left-aligned in 25 characters) |

- `with open(...) as f:` closes the file automatically. Without `with`, call `f.close()` yourself. Modes: `"r"` read, `"w"` write (overwrites!), `"a"` append; add `"b"` for binary (`"wb"`, `"rb"`).
- Always pass `newline=""` when using the csv module, and `encoding="utf-8"` for names with accents.
- Cleaning list-of-dicts data without pandas: 5.5.

### 11.3 CSV with pandas

| I want | Code |
| --- | --- |
| Read a local file | `pd.read_csv("data.csv")` |
| Read from a URL (no download step) | `pd.read_csv("http://mlg.ucd.ie/modules/python/triathlon.csv")` |
| Tab-separated (`.tsv`) | `pd.read_csv("social-media.tsv", sep="\t")` |
| Semicolon-separated, decimal comma | `pd.read_csv("f.csv", sep=";", decimal=",")` |
| A column as the row index | `pd.read_csv("f.csv", index_col="ISO")` |
| Parse dates | `pd.read_csv("f.csv", parse_dates=["date"])` (Section 7) |
| No header row | `pd.read_csv("f.csv", header=None, names=["a", "b"])` |
| Skip junk lines at the top | `pd.read_csv("f.csv", skiprows=2)` |
| Only some columns | `pd.read_csv("f.csv", usecols=["a", "c"])` |
| First n rows only | `pd.read_csv("f.csv", nrows=1000)` |
| Declare odd missing markers | `pd.read_csv("f.csv", na_values=["??", "unknown"])` |
| Force a type | `pd.read_csv("f.csv", dtype={"zip": str})` |
| Odd characters | `pd.read_csv("f.csv", encoding="latin-1")` |
| Save | `df.to_csv("out.csv", index=False)` (`index=False` stops an extra index column) |

### 11.4 JSON

**JSON types and their Python equivalents:** object `{ }` is a **dict**; array `[ ]` is a **list**; string is `str` (always double quotes); number is `int` or `float`; `true` and `false` are `True` and `False`; `null` is `None`. The outermost value can be an array or an object, and they can nest in each other (an array inside an object, objects inside an array). Whitespace does not matter.

```python
import json
s = json.dumps(["Steve", "Maria"])           # Python object -> JSON string
d = json.loads(s)                           # JSON string -> Python object

with open("books.json", "r") as fin:
    data = json.load(fin)                   # read a file directly (load, no s)
with open("out.json", "w") as fout:
    json.dump(data, fout, indent=2)         # write a file directly (dump, no s)
```

**The names:** `loads` and `dumps` work on **s**trings; `load` and `dump` work on **files**. Lecture version: `s = fin.read()`, then `data = json.loads(s)`.

Navigate the result with ordinary list and dict indexing:

```python
data[0]["name"]                  # first book's name (array of objects)
data[0]["category"][1]           # second item of an array stored under a key
data["students"][2]["city"]      # object that holds an array of objects
for book in data:
    print(book["name"], book.get("price", "n/a"))     # .get avoids KeyError when a field is missing
```

Fields can be **missing in some records** (semi-structured data): use `.get(key, default)`.

| I want | Code |
| --- | --- |
| JSON array of flat objects into a DataFrame | `pd.DataFrame(data)` |
| Nested objects flattened (`meta.pages`) | `pd.json_normalize(data)` |
| JSON object holding an array, into a DataFrame | `pd.DataFrame(data["students"])` |
| Read a JSON file directly | `pd.read_json("books.json")` |
| DataFrame to JSON file | `df.to_json("out.json", orient="records", indent=2)` |
| DataFrame to list of dicts | `df.to_dict(orient="records")` |
| Pretty-print a structure | `print(json.dumps(data, indent=2))` |
| Sort keys in output | `json.dumps(d, sort_keys=True)` |

A list column (such as `category: ["book", "paperback"]`) stays as a Python list in a DataFrame cell: `df["category"].str[0]` takes the first item.

### 11.5 XML

A tree of tags. The outermost tag is the **root**; tags containing tags are **parents**; tags holding only text are **leaves**. Tags can carry **attributes**: `<price currency="eur">30.5</price>` has text `30.5` and attribute `currency`.

```python
import xml.etree.ElementTree as ET
tree = ET.parse("products.xml")            # parse a file
root = tree.getroot()                      # the root element (booklist)

rows = []
for book in tree.iterfind("book"):         # each <book> that is a direct child of the root
    rows.append({
        "name": book.findtext("name"),                       # text of a child tag (None if absent)
        "price": float(book.findtext("price")),              # convert the text: it is always a string
        "currency": book.find("price").attrib["currency"],   # attribute of a tag
        "pages": int(book.findtext("pages")),
    })
df = pd.DataFrame(rows)
```

| I want | Code |
| --- | --- |
| Parse XML held in a string | `root = ET.fromstring(xml_string)` |
| Direct children named `book` | `root.findall("book")` or `tree.iterfind("book")` |
| First child named `name` | `book.find("name")` |
| Text of a child | `book.findtext("name")`, or `book.find("name").text` |
| An attribute | `elem.attrib["currency"]` or `elem.get("currency")` |
| All tags of a name at any depth | `root.iter("price")` or `root.findall(".//price")` |
| Name of a tag | `elem.tag` |
| Loop over the children of an element | `for child in book:` |
| Straight to a DataFrame | `pd.read_xml("products.xml")` (needs the `lxml` package) |

Gotchas: `find` returns `None` when the tag is missing, so `.text` on it raises `AttributeError`: use `findtext`. All XML text is a string. XML that declares a **namespace** (`xmlns=...`) needs the namespace in every search path, or use `.//{*}name`. HTML is similar to XML but meant for display and often badly structured, so it needs a forgiving parser.

### 11.6 Pickle and downloading files

```python
import pickle
with open("clean.pkl", "wb") as fout:       # binary mode
    pickle.dump(clean_rows, fout)           # save any Python object
with open("clean.pkl", "rb") as fin:
    clean_rows = pickle.load(fin)           # load it back unchanged

import urllib.request
urllib.request.urlretrieve(url, "data.csv")                   # download a file to disk
html = urllib.request.urlopen(url).read().decode()            # download text into a string
```

Pickle keeps the exact Python types (dict of lists, dates, DataFrames) but is **binary** and Python-only; never load a pickle from a source you do not trust. CSV and JSON are readable by other tools.

| Compare | CSV | JSON | XML | Pickle |
| --- | --- | --- | --- | --- |
| Human readable | Yes | Yes | Yes | No |
| Structure | Flat table | Nested | Nested tree | Any Python object |
| Types kept | All text | str, number, bool, null | All text | All Python types |
| Typical use | Tabular data, spreadsheets | Web data, APIs | Documents, older web services | Saving Python work |

### 11.7 Collecting data from the web (summary; not examined)

- **Web scraping:** download a web page (`urllib.request.urlopen(url).read().decode()`) and extract data from its HTML. Steps: identify the data in the page source, collect (download) the page, extract (BeautifulSoup: `bs4.BeautifulSoup(html, "html.parser")` then `for m in parser.find_all("h3"): m.get_text()`), then clean. Fragile: sites change layout; check terms and conditions and do not send too many requests.
- **Web APIs:** an official way to request data from a service. Send an HTTP request to an **endpoint** URL with parameters and receive **JSON** (or XML), which you parse with `json.loads`. APIs may have **rate limits** and need an **authentication token**.
- A web API is more reliable than scraping, because the response format is documented.

### 11.8 Common file problems

| Error | Cause and fix |
| --- | --- |
| `FileNotFoundError` | Wrong path or the file is not in the notebook folder: check `os.listdir(".")`, or give the full URL |
| `UnicodeDecodeError` | Wrong encoding: try `encoding="utf-8"`, then `"latin-1"` |
| `ParserError: Error tokenizing data` | Wrong separator or ragged rows: set `sep="\t"`, or look at the first lines with `open(f).read()[:500]` |
| One giant column after loading | The separator is not a comma: use `sep="\t"` or `sep=";"` |
| `JSONDecodeError` | Not valid JSON: single quotes, trailing commas, or a missing bracket; print the start of the string |
| `KeyError` in a JSON dict | The key is missing in that record: use `.get(key)` |
| `AttributeError: 'NoneType' ... 'text'` | An XML tag is missing: use `findtext` |
| Numbers are strings after `csv.DictReader` | Convert with `int()` or `float()`, or use pandas |

## 12. Data science concepts: definitions and the workflow

The exam tasks are practical, but the **Markdown explanations** are marked on understanding. Use the correct terms below and tie them to the data in front of you.

### 12.1 Core definitions

| Term | Definition |
| --- | --- |
| **Data science** | Extracting insight from data by finding patterns and building methods that support prediction and decisions, using automated or semi-automated techniques with human oversight |
| **Four goals** | **Describe** (what happened), **Explain** (why: relationships and associations), **Predict** (what is likely to happen), **Inform** (turn insight into action and decisions) |
| **4 Vs of big data** | **Volume** (scale), **Velocity** (speed of arrival), **Variety** (text, images, time series, ...), **Veracity** (noise, bias, incompleteness, unreliability) |
| **Dataset** | Collection of recorded information, organised around one type of entity |
| **Unit of analysis** | The key entity each record represents (customer, policy, claim, sale). It fixes what questions you can answer; each record needs a unique identifier |
| **Feature** | A piece of information recorded for each record (a column) |
| **Analytics Base Table (ABT)** | The standard table: **rows are cases** (one per unit of analysis); columns are a **unique identifier**, **descriptive features** and (not always) a **target feature** |
| **Target feature** | What you try to predict or analyse (the label) |
| **Structured / semi-structured / unstructured** | Consistent tabular fields (CSV) / some consistent fields but the set varies per record (JSON, XML) / free-form content (text, images, audio, video) |
| **Baseline** | A simple reference solution (existing method, majority class, mean) to judge whether a model adds value |
| **Reproducibility** | The same analysis can be re-run and gives the same results |

### 12.2 Feature types

| Type | Meaning | Examples | Typical handling |
| --- | --- | --- | --- |
| Numeric | Integer or decimal numbers | Age, income, price | Statistics, histograms, scaling |
| Categorical | Distinct levels with no order | Fuel type, payment method | `value_counts`, check cardinality, one-hot encode |
| Ordinal | Categorical **with** an order | Grade F to A, credit rating | Map to ordered numbers |
| Binary | Two values | Yes/No, True/False, 1/0 | Map to 1/0 |
| Date/time | A date or timestamp | Date of sale | Parse (Section 7), extract parts |
| Textual | Free text | Reviews, addresses | Text mining (Section 10) |

Characterising data before analysis: for **numeric** features look at the range and distribution (`describe()`, histogram); for **categorical** features look at the frequency of each value and the **cardinality** (`value_counts()`, `nunique()`).

### 12.3 The data science workflow (iterative)

| Stage | What happens | Pandas and Python for it |
| --- | --- | --- |
| **1. Data collection** | Define the problem and the unit of analysis; find sources (databases, files, web services, logs, open data); respect permissions and legal limits; store reproducibly | `pd.read_csv`, `json`, `xml.etree`, `urllib` (Sections 2 and 11) |
| **2. Data preparation** | Turn raw data into a consistent analysis-ready ABT: fix types, standardise category labels, remove duplicates, handle missing values and outliers, validity checks (ranges, allowed values), merge sources (keys and definitions must agree) | Sections 4 to 6 |
| **3. Analysis and modelling** | Exploratory analysis (distributions, relationships), then models linking inputs to an outcome; **evaluate** with suitable metrics against a **baseline**; iterate | Sections 6 to 10 |
| **4. Interpretation** | Explain what results mean and imply for the problem: key trends, strengths, **limitations**, assumptions, expected impact; communicate with visuals | Plots (Section 8) and the Markdown cells |

**Data quality problems to look for in preparation:** duplicates, irregular cardinality, missing values, outliers, wrong data types, inconsistent labels, impossible values, inconsistent keys when merging.

### 12.4 Example: map a question onto the four goals

Car sales dataset (unit of analysis: one sale).

| Goal | Example question | Method |
| --- | --- | --- |
| Describe | Which region has the most sales? How old are the cars sold? | `groupby`, `value_counts`, histogram |
| Explain | Is higher mileage associated with a lower sale amount? | correlation, scatter, regression |
| Predict | What price will a new car with these features sell for? | regression or classification model |
| Inform | Which regions should get more stock next quarter? | rankings, time series trends, a written recommendation |

### 12.5 Responsible data science

| Principle | Meaning |
| --- | --- |
| **Privacy** | Collect, store and use personal data in line with people's rights and regulations |
| **Bias and fairness** | Models can reflect or amplify bias in the data and disadvantage groups |
| **Transparency** | People affected by decisions deserve to understand how they were made |
| **Accountability** | It must be clear who is responsible when a decision causes harm |
| **Human oversight** | Important decisions need human review and a way to challenge them |

**Reproducibility**: keep code and documented steps so the analysis can be re-run; track the data (versions, dates, preparation steps); record assumptions, model choices and evaluation settings; document findings. In the exam: a notebook that runs top to bottom, with every assumption stated in Markdown.

### 12.6 Common challenges (useful for the "limitations" sentence)

- Wrong initial assumptions about the problem or the data.
- Biased, incomplete or **non-representative** data collection (for example, sales from only some dealerships).
- Data quality issues: errors, missing values, inconsistencies.
- Unsuitable features or an inappropriate model or settings.
- Flawed or incomplete evaluation (testing on training data, no baseline).
- Misinterpretation or **spurious patterns** (correlation is not causation).
- Poor communication of findings.

**Limitation sentences you can adapt:** "This data covers only X, so the findings may not generalise to Y." "The pattern is an association; the data cannot show the cause." "The result depends on the assumption that ..." "A larger or more recent sample could change the conclusion."

### 12.7 Words for the Markdown cells

| To say | Use |
| --- | --- |
| What you did | "I removed ... because ...", "I assumed ..." |
| What you found | "... is highest (X, Y% of the total)", "there is a positive association (r = ...)" |
| What it means | "This suggests ...", "This is consistent with ..." (not "this proves") |
| What is uncertain | "This may be due to ...", "the data cannot tell us whether ..." |

## 13. Python essentials: quick reference

### 13.1 Variables, types, operators

| Topic | Code and notes |
| --- | --- |
| Assignment | `price = 3.47`, `name = "Alice"`. Names: start with a letter or `_`, then letters, digits, `_`; case-sensitive; not a keyword (`class`, `for`, ...) |
| Types | `int` (25), `float` (3.57, `1.5e6`), `bool` (`True`, `False`, equal to 1 and 0), `str` (`"text"` or `'text'`), `None` (no value) |
| Check a type | `type(x)`, `isinstance(x, int)` |
| Convert | `int("145")`, `float("1.325")`, `str(27)`, `bool(0)`. `int("Hello")` raises `ValueError`; `int("3.5")` also fails: use `int(float("3.5"))` |
| Arithmetic | `+ - * /` (always float), `//` floor division, `%` remainder, `**` power; `4 + 10 / 2` is 9.0 (division first); brackets change the order |
| Compound assignment | `total += 50`, `total *= 2` |
| Comparison | `==`, `!=`, `>`, `<`, `>=`, `<=` give `True` or `False` |
| Boolean | `a and b`, `a or b`, `not a` |
| Membership | `"a" in text`, `3 in nums`, `"key" in d` (checks dict **keys**) |
| Numbers | `abs(-5)`, `round(3.1415, 2)`, `min(a, b)`, `max(a, b)`, `sum(nums)`; `import math` then `math.sqrt(9)`, `math.floor(2.7)` |
| Print | `print("Total:", total)` |

`=` assigns, `==` compares. Using one `=` in an `if` is a SyntaxError.

### 13.2 Strings

```python
campus = "Belfield"
campus[0]      # 'B'          first character
campus[-1]     # 'd'          last character
campus[1:4]    # 'elf'        from index 1 up to, NOT including, 4
campus[:3]     # 'Bel'        first three
campus[3:]     # 'field'      from index 3 to the end
len(campus)    # 8
```

| I want | Code (strings are immutable: methods **return a new string**) |
| --- | --- |
| Case | `s.lower()`, `s.upper()`, `s.title()`, `s.capitalize()` |
| Trim spaces and newlines | `s.strip()`, `s.lstrip()`, `s.rstrip()` |
| Replace | `s.replace("@", "_")` |
| Split into a list, join a list | `"a,b,c".split(",")`, `" ".join(["a", "b"])` |
| Count, find | `s.count("e")`, `s.find("fi")` (-1 if absent), `s.index("fi")` (error if absent) |
| Starts, ends, contains | `s.startswith("Bel")`, `s.endswith("d")`, `"fie" in s` |
| Test the content | `s.isdigit()`, `s.isalpha()`, `s.isspace()` |
| Reverse | `s[::-1]` |
| Repeat, concatenate | `"ab" * 3`, `"Hello " + name` |

**f-strings** (prefix `f`, expressions in braces):

```python
print(f"Hello, {name}! Cost: {price * qty:.2f}")     # .2f = 2 decimal places
f"{x:,.0f}"        # thousands separator: 1,234,567
f"{p:.1%}"         # percentage: 0.256 becomes 25.6%
f"{name:<20}"      # left-aligned in 20 characters (> right, ^ centre)
f"{n:05d}"         # zero-padded integer
f"{'a' + 'b'}"     # any expression; use the other quote type inside
```

### 13.3 Lists, tuples, sets, dictionaries

|  | List | Tuple | Set | Dictionary |
| --- | --- | --- | --- | --- |
| Create | `[1, 2, 3]` | `(1, 2, 3)` | `{1, 2, 3}` or `set(x)` | `{"a": 1, "b": 2}` |
| Ordered, indexable | Yes | Yes | **No** | By key |
| Mutable | Yes | **No** | Yes | Yes |
| Duplicates | Allowed | Allowed | **Removed** | Keys unique |
| Use for | Sequences you change | Fixed values (GPS point) | Unique values, set maths | Look-ups, records |

**List operations:**

```python
x = [18.5, 21.0, 19.3, 22.1, 20.8]
x[0]; x[-1]; x[1:4]; x[:2]; x[3:]      # indexing and slicing (stop index excluded)
x.append(25.0)                           # add one at the end
x.extend([1, 2]);  x = x + [3]           # add several
x.insert(0, 99)                          # insert at a position
x.remove(21.0)                           # remove the first occurrence of a value
x.pop();  x.pop(0)                       # remove and return the last, or the item at an index
x.sort(); x.sort(reverse=True)           # sort IN PLACE (returns None)
sorted(x)                                # NEW sorted list
x.reverse()                              # reverse in place
len(x); min(x); max(x); sum(x)           # sum(x) / len(x) is the mean
x.index(19.3); x.count(19.3)
nested = [[102, 98], [95, 120]]; nested[1][0]    # 95: two indexes for nested lists
```

**Dictionary operations:**

```python
capitals = {"Ireland": "Dublin", "France": "Paris"}
capitals["Ireland"]                  # 'Dublin'; a missing key raises KeyError
capitals.get("Norway", "unknown")    # safe look-up with a default
capitals["Italy"] = "Rome"           # add or change
"Ireland" in capitals                 # True (tests keys)
del capitals["France"]               # delete a key
capitals.keys(); capitals.values(); capitals.items()      # items() gives (key, value) tuples
for country, city in capitals.items():
    print(f"{country} -> {city}")
sorted(counts.items(), key=lambda kv: kv[1], reverse=True)   # dict sorted by value, biggest first
```

**Sets:** `x = {1, 2, 3, 4}`, `y = {3, 4, 5}`: `x.intersection(y)` is `{3, 4}` (`x & y`); `x.union(y)` is `{1, 2, 3, 4, 5}` (`x | y`); `x.difference(y)` is `{1, 2}` (`x - y`); `x.add(7)`. The fastest way to deduplicate or list distinct values: `set(my_list)`; `sorted(set(my_list))` gives them in order.

**Tuples:** `p = (53.349, -6.260)`; `p[0]`; `lat, lon = p` (unpacking). Assigning to `p[0]` raises `TypeError`.

### 13.4 Control flow

**Indentation defines blocks** (4 spaces; do not mix tabs and spaces). Each block header ends with a colon.

```python
if score >= 70:
    grade = "A"
elif score >= 40 and attendance >= 75:       # and / or combine conditions
    grade = "Pass"
else:
    grade = "Fail"

for name in ["Kate", "Mark"]:                # loop over any collection
    print(f"Hello {name}")
for i in range(4): ...                       # 0, 1, 2, 3
for x in range(11, 15): ...                  # 11, 12, 13, 14 (stop excluded)
for year in range(2010, 2030, 5): ...        # 2010, 2015, 2020, 2025 (step 5)
for i, v in enumerate(values): ...           # index and value together
for a, b in zip(list_a, list_b): ...         # two lists in step

attempts = 1
while attempts < 5:                          # repeat while the condition is True
    if attempts == 3:
        break                                # leave the loop (continue skips to the next round)
    attempts += 1
```

**Comprehensions** build a list in one line: `[x ** 2 for x in nums if x > 0]`; dictionary: `{w: len(w) for w in words}`; set: `{r["city"] for r in rows}`.

**Typical loop patterns:**

```python
total = 0
for v in values:                 # accumulate
    total += v
counts = {}
for w in words:                  # count occurrences
    counts[w] = counts.get(w, 0) + 1
big = [r for r in rows if float(r["price"]) > 100]     # filter a list of dicts
best = max(rows, key=lambda r: float(r["price"]))       # the dict with the highest price
rows.sort(key=lambda r: r["name"])                      # sort a list of dicts by a field
```

### 13.5 Functions, errors, modules

```python
def area(width, height=1.0):             # parameters; height has a default
    """Return the area of a rectangle."""
    return width * height                # without return, the function returns None

area(5.5, 3.0); area(height=3.0, width=5.5)    # positional, then keyword arguments (keywords after positional)
square = lambda x: x ** 2                       # small anonymous function, used in sort keys, map, apply

try:
    value = int(text)
except ValueError:                       # catch one error type
    value = None
except Exception as e:                   # any other error
    print(f"Unexpected: {e}")
```

| Import style | Use |
| --- | --- |
| `import math` | `math.sqrt(9)` (dot notation) |
| `from math import sqrt` | `sqrt(9)` (no prefix) |
| `import pandas as pd` | `pd.DataFrame()` (alias) |
| `import numpy as np` | `np.array`, `np.nan`, `np.log1p` |
| Standard modules | `math`, `random`, `os`, `csv`, `json`, `pickle`, `collections`, `datetime`, `urllib.request`, `difflib` |

### 13.6 Reading and writing text files

```python
with open("data.txt", "r") as f:             # "r" read, "w" write (overwrites), "a" append
    text = f.read()                          # whole file as one string
    # lines = f.readlines()                  # list of lines (each ends with a newline)
for line in text.split("\n"):
    print(line.strip())                      # strip() removes the trailing newline and spaces

with open("out.txt", "w") as f:
    for name in names:
        f.write(name + "\n")                 # write() needs an explicit newline
```

Without `with`, call `f.close()` when finished. More on CSV, JSON and pickle files: Section 11.

### 13.7 Jupyter notebook habits

- Run all cells top to bottom before submitting (**Kernel, Restart and Run All**): a notebook that only works in a different run order fails the marker's run.
- The last expression in a cell is displayed automatically (`df.head()`); earlier ones need `print()` or `display()`.
- Markdown cells: `#` heading, `**bold**`, `*italic*`, ` -  ` bullets, ` 1.  ` numbered, `` `code` `` inline, a blank line between paragraphs.
- A variable overwritten in a later cell changes every cell below it: use new names (`df_clean`) when you need the original later.
- `df.copy()` gives an independent copy, so changing the copy does not change the original.
- `?function_name` or `help(function_name)` shows documentation; `Tab` completes names; `Shift+Tab` shows a function's arguments.

### 13.8 Common Python errors

| Error | Meaning and fix |
| --- | --- |
| `SyntaxError` | Missing colon, bracket, quote, or `=` instead of `==` |
| `IndentationError` | Inconsistent indentation: use 4 spaces |
| `NameError: name 'x' is not defined` | Typo, or the cell that defines it has not been run yet |
| `TypeError: unsupported operand` | Mixing types (`"5" + 3`): convert with `int()` or `str()` |
| `ValueError: invalid literal for int()` | The text is not a number: clean it or catch the error |
| `KeyError` | Dictionary key (or DataFrame column) does not exist: print `.keys()` or `df.columns` |
| `IndexError: list index out of range` | Index beyond the end; indexes start at 0 |
| `AttributeError` | Method does not exist for that type (for example `.str` on numbers, `.append` on a tuple) |
| `FileNotFoundError` | Wrong path or file name |
| `ZeroDivisionError` | Dividing by 0 |

## 14. The sample exam, worked through (copy the structure)

The sample exam is a car-sales data set (`date`, `make`, `model`, `year`, `transmission`, `fuel_type`, `mileage`, `region`, `sale_amount`) with three related tasks. The real exam will have the **same shape**: load and prepare, explore and plot, then a time series, each part with a short Markdown explanation. This section is the model answer in the order you would write it.

- Numbers in the Markdown answers are shown as `[X]`: fill them in from **your** output. Never write a number you did not see.
- The dictionaries of spelling fixes below are **examples**. In the exam you find the real variants yourself from the printed lists of distinct values.
- Budget: about 30 minutes for Task 1, 35 for Task 2, 35 for Task 3, 20 for checking.
- Each task part can be answered with the recipes in the sections noted in brackets.

### 14.0 Setup cell

```python
import pandas as pd
import matplotlib.pyplot as plt
```

If plots do not appear inline, add `%matplotlib inline` on its own line.

### 14.1 Task 1: Data preparation (Sections 2, 4, 5)

**1a. Load the tab-separated file from the URL.**

```python
url = "http://mlg.ucd.ie/modules/python/sample/cars.tsv"
df = pd.read_csv(url, sep="\t", parse_dates=["date"])     # add dayfirst=True if the dates are DD/MM/YYYY
print(df.shape)
display(df.head())
print(df.dtypes)
df.isnull().sum()
```

If `read_csv(url)` fails, download the file first: `import urllib.request`, `urllib.request.urlretrieve(url, "cars.tsv")`, then `pd.read_csv("cars.tsv", sep="\t", ...)`. Check that `date` is `datetime64` and the numeric columns are numeric.

**1b. Percentage of rows with missing values, then remove them.**

```python
n_before = len(df)
pct_missing = df.isnull().any(axis=1).mean() * 100         # rows with at least one missing value
print(f"{pct_missing:.2f}% of rows have at least one missing value")
df = df.dropna().copy()
print(f"Rows: {n_before} -> {len(df)}")
for col in ["year", "mileage", "sale_amount"]:             # became float because of NaN: back to whole numbers
    if df[col].dtype == "float64":
        df[col] = df[col].astype(int)
```

**1c. Irregular cardinality: before counts, find the variants, fix, after counts.**

```python
cat_cols = ["make", "model", "transmission", "fuel_type", "region"]
before = df[cat_cols].nunique()                  # BEFORE any cleaning (capture it first)
for col in cat_cols:
    print(col, before[col], sorted(df[col].unique()))

for col in cat_cols:                              # normalise: strip spaces, lower case
    df[col] = df[col].str.strip().str.lower()
for col in cat_cols:
    print(col, sorted(df[col].unique()))          # read these lists and spot the variants

fixes = {                                         # EXAMPLES ONLY: build this from the lists you see
    "make": {"vw": "Volkswagen", "volkswagon": "Volkswagen", "hundai": "Hyundai", "bmw": "BMW"},
    "model": {"quashqai": "Qashqai", "3-series": "3 Series", "rav4": "RAV4", "i30": "i30"},
    "transmission": {"man": "Manual", "auto": "Automatic", "semi-auto": "Semi-Automatic"},
    "fuel_type": {"diesl": "Diesel", "hybird": "Hybrid"},
    "region": {"lenster": "Leinster", "munstar": "Munster", "connaught": "Connacht"},
}
for col in cat_cols:
    m = fixes.get(col, {})
    df[col] = df[col].map(lambda v: m.get(v, v.title()))     # listed variants -> fixed; the rest -> Title Case

summary = pd.DataFrame({"unique before": before, "unique after": df[cat_cols].nunique()})
summary["affected"] = summary["unique before"] != summary["unique after"]
display(summary)
for col in cat_cols:
    print(col, sorted(df[col].unique()))          # check by eye: no leftover variants
```

**Sanity checks before moving on:** `fuel_type` should have 3 values (the question talks about "all three time series"), `transmission` 3 (manual, automatic, semi-automatic), `region` 4 (Leinster, Munster, Connacht, Ulster). If a column still shows more values than the real world has, you have a variant left.

> **Task 1 answer (Markdown).** \[X\]% of the rows contained at least one missing value; I removed them, leaving \[N\] rows. The numeric columns had been loaded as floats because of the missing values, so I converted them back to integers. \[List the columns\] had irregular cardinality, caused by \[upper/lower case, trailing spaces, misspellings, abbreviations\]. I stripped spaces, converted to lower case, mapped each variant to a single spelling with a dictionary, and listed the distinct values again to confirm. The table shows the number of unique values before and after cleaning for every column; \[list the unaffected columns\] were already clean. The "before" counts are taken after removing the missing rows.

### 14.2 Task 2: Feature exploration (Sections 6, 7, 8)

"The full dataset" means the cleaned data from Task 1, not the subsets used later. Say so in a Markdown line.

**2a. Total sale amount by region.**

```python
totals = df.groupby("region")["sale_amount"].sum().sort_values(ascending=False)
totals.plot(kind="bar", figsize=(7, 4.5), rot=0, color="teal")
plt.title("Total sale amount by region")
plt.xlabel("Region")
plt.ylabel("Total sale amount (EUR)")
plt.show()
print((totals / totals.sum() * 100).round(1))             # each region's share of the total (for the text)
```

**2b. Relationship between model and transmission, top 10 models.**

```python
top10 = df["model"].value_counts().head(10).index
sub = df[df["model"].isin(top10)]
display(pd.crosstab(sub["model"], sub["transmission"]))                           # counts
ct = pd.crosstab(sub["model"], sub["transmission"], normalize="index") * 100       # share within each model
ct.round(1)
ct.plot(kind="bar", stacked=True, figsize=(9, 5))
plt.title("Transmission mix of the 10 most frequently sold models")
plt.xlabel("Model")
plt.ylabel("Percentage of the model's sales")
plt.legend(title="Transmission", loc="upper left", bbox_to_anchor=(1, 1))
plt.tight_layout()
plt.show()
```

**2c. Age of each car at the time of sale, plot, and discussion.** Three deliverables: the new column, a plot, a Markdown discussion.

```python
df["age"] = df["date"].dt.year - df["year"]               # sale year minus year of the car
print(df["age"].describe())
print((df["age"] < 0).sum(), "rows with a negative age")  # impossible values? inspect them
df["age"].hist(bins=15, figsize=(7, 4), color="green", grid=False, rwidth=0.9)
plt.title("Age of cars at time of sale")
plt.xlabel("Age at sale (years)")
plt.ylabel("Number of cars")
plt.show()
print(f"{(df['age'] <= 5).mean() * 100:.0f}% of cars are 5 years old or younger")
```

> **Task 2 answer (Markdown).** (2a) \[Region\] has the largest total sale amount (\[X\] EUR, \[Y\]% of the total), followed by \[..\]; the order mostly follows the number of cars each region sells. (2b) I restricted to the 10 most frequently sold models and plotted the percentage of each transmission within every model, so that models with different numbers of sales compare fairly. \[Models A and B\] are almost always \[manual\]; \[model C\] is mostly \[automatic\]. (2c) Age is the sale year minus the car's `year` (an assumption: `year` is the year of manufacture). The median age is \[X\] years and \[Y\]% of cars are 5 years old or younger; the distribution is right-skewed with a thin tail up to \[Z\] years, so these dealerships mainly sell recent cars. The data cannot show whether old cars are rare in the market or only rarely sold through these dealers.

### 14.3 Task 3: Time series (Sections 6, 7, 8)

**3a. Filter to Leinster and Munster, percentage retained, count per region.**

```python
sub = df[df["region"].isin(["Leinster", "Munster"])]
print(f"{len(sub) / len(df) * 100:.1f}% of rows retained ({len(sub)} of {len(df)})")
print(sub["region"].value_counts())
```

The question does not say what the percentage is out of: I use the cleaned dataset from Task 1 and **state this assumption** (the original file is the alternative; the two differ by the rows dropped in Task 1b).

**3b. Monthly number of sales per fuel type, three series on one figure.**

```python
monthly = (sub.groupby([pd.Grouper(key="date", freq="ME"), "fuel_type"])
              .size().unstack("fuel_type", fill_value=0))
monthly = monthly.resample("ME").sum()               # guarantees a row for every month
monthly.plot(figsize=(9, 5), marker="o")
plt.title("Monthly sales by fuel type (Leinster and Munster)")
plt.xlabel("Month")
plt.ylabel("Number of sales")
plt.legend(title="Fuel type")
plt.show()
```

If `"ME"` raises an error your pandas is older than 2.2: use `"M"`. You must see **three** lines; more means a fuel type variant is left from Task 1.

**3c. 3-month rolling average, one figure, and discussion.**

```python
rolling = monthly.rolling(3).mean()
rolling.plot(figsize=(9, 5), marker="o")
plt.title("3-month rolling average of monthly sales")
plt.xlabel("Month")
plt.ylabel("Average number of sales")
plt.legend(title="Fuel type")
plt.show()
```

> **Task 3 answer (Markdown).** (3a) Assumption: the percentage is relative to the cleaned data set from Task 1. \[X\]% of the rows were retained: \[N1\] sales in Leinster and \[N2\] in Munster. (3b, 3c) Monthly sales \[rise/fall/are seasonal\]: \[fuel type\] is the largest category throughout, \[fuel type\] \[falls from A to B\] and \[fuel type\] \[rises from C to D, overtaking it in month M\]. The 3-month rolling average smooths the month-to-month spikes, making the \[trend\] easier to see; its first two values are missing because the window is not full. Possible reasons (for example registration periods) cannot be confirmed from this data set.

### 14.4 Last 20 minutes: check list

| Check | How |
| --- | --- |
| Runs top to bottom | **Kernel, Restart and Run All**: no errors, no cell that depends on a later one |
| Every sub-question has code **and** a short Markdown answer | Walk through 1a, 1b, 1c, 2a, 2b, 2c, 3a, 3b, 3c |
| Every number in the text is in your output | Search the Markdown for digits and compare |
| Task 1 report | % missing, rows dropped, before and after counts for **every** affected column |
| Task 2c | New age column **and** a plot **and** a discussion |
| Task 3 | Percentage, **both** counts, three lines on one figure, rolling plot, discussion |
| Plots | Title, axis labels with units, legend where needed, labels readable |
| Assumptions | Written down: what the percentage is out of, what `year` means, which rows were removed |
| File | Saved as `.ipynb`, correct name, uploaded to Brightspace **before** the time limit |

### 14.5 Where marks are usually lost

- Reporting only the cardinality **after** cleaning, or only for one column.
- Percentages without a stated base, or cells without any explanation.
- Plots without titles, axis labels or a legend; three series drawn in three separate figures.
- Using the Task 3 subset for Task 2 (or the other way round).
- A new column created but not plotted, or a plot with no discussion.
- Unfixed variants (a fourth fuel type line, a fifth region).
- A notebook that errors on Restart and Run All.

## 15. Errors and fixes: look up by message

**Read the last line of the traceback first.** It names the error type and the cause. The arrow `---->` points at the failing line. After fixing, always run **Kernel, Restart and Run All** to confirm the notebook works from the top.

### 15.1 Python and Jupyter

| Message | Usual cause | Fix |
| --- | --- | --- |
| `NameError: name 'df' is not defined` | Cell not run yet, typo, or cells run out of order | Run the cell that creates it; **Restart and Run All** |
| `SyntaxError: invalid syntax` | Missing colon, bracket or quote; `=` used instead of `==` in an `if` | Look at the line above the arrow as well |
| `IndentationError` | Mixed tabs and spaces, or a body not indented | Use 4 spaces everywhere |
| `TypeError: unsupported operand type(s) for +: 'int' and 'str'` | Adding a number and a string | `int(x)`, `str(x)`, or an f-string |
| `TypeError: 'str' object is not callable` (or `'list'`, `'int'`) | You reused a built-in name (`str`, `list`, `max`, `sum`) as a variable | Rename the variable, then restart the kernel |
| `ValueError: could not convert string to float: 'abc'` | Text inside a numeric column | `pd.to_numeric(df["col"], errors="coerce")`, then count the new NaN |
| `ModuleNotFoundError: No module named 'x'` | Package not installed, or wrong import name | `%pip install name` in a cell, then restart the kernel. Import name `sklearn`, install name `scikit-learn` |
| `KeyError: 'col'` | Column name is misspelt, differs in case, or has a stray space | `print(df.columns.tolist())`; `df.columns = df.columns.str.strip()` |
| `IndexError: list index out of range` | Index beyond the end, or an empty list | `len(x)` first; print the list |
| `AttributeError: 'DataFrame' object has no attribute 'x'` | Misspelt column or method; a Series method used on a DataFrame | Check `df.columns`; use `df["x"]` rather than `df.x` for odd names |
| `AttributeError: Can only use .str accessor with string values` | The column is numeric, or entirely NaN | Check `df["col"].dtype`; `astype(str)` only if you really want text |
| `AttributeError: Can only use .dt accessor with datetimelike values` | The date column is still text | `df["date"] = pd.to_datetime(df["date"])` or `parse_dates=[...]` in `read_csv` |
| `FileNotFoundError` | Wrong path or wrong working directory | `import os; os.getcwd(); os.listdir()`; use the exact name; check Jupyter's file browser |
| `UnicodeDecodeError` | File is not UTF-8 | `encoding="latin-1"` or `"utf-8-sig"` |
| `ParserError: Error tokenizing data` | Wrong separator or a damaged line | Set `sep="\t"` (or `";"`); then `on_bad_lines="skip"` as last resort |
| `HTTPError` or `URLError` on a URL | Network problem or the server refused the request | Open the URL in the browser, save the file, upload it to Jupyter and read the local copy |
| `JSONDecodeError` | The text is not JSON (often an HTML error page) | `print(text[:200])` to see what you actually got |
| Cell shows `In [*]` forever | Infinite loop or very slow step | Kernel, **Interrupt**; test on `df.head(1000)` |

In Jupyter, `pd.read_csv?` shows the docstring and **Shift+Tab** inside the brackets shows the argument list.

### 15.2 pandas: selecting, cleaning, converting

| Message or symptom | Usual cause | Fix |
| --- | --- | --- |
| `ValueError: The truth value of a Series is ambiguous` | `and`, `or`, `not` or a bare `if series:` used on a Series | Use `&`, the vertical-bar operator and `~`, each condition **in brackets**; or `.any()` / `.all()` |
| Filter returns **0 rows** | Case or spaces in the text (`"leinster"` versus `"Leinster"`), or the cleaning step was not applied | `df["region"].unique()`; clean first; `.str.strip().str.lower()` |
| `SettingWithCopyWarning`, or a change that silently does not stick | Assigning into a slice (`df[df.x > 0]["y"] = 1`) | `sub = df[mask].copy()`; or `df.loc[mask, "y"] = 1` in one step |
| `df` has become `None` | Wrote `df = df.dropna(inplace=True)` | `inplace=True` returns None: use **either** `df = df.dropna()` **or** `df.dropna(inplace=True)` |
| `ValueError: cannot convert float NaN to integer` | `astype(int)` while NaN is still present | `dropna()` first, or use the nullable type `"Int64"` |
| `DtypeWarning: Columns (3) have mixed types` | A column mixes numbers and text | `low_memory=False`; or `dtype=str` then `pd.to_numeric(..., errors="coerce")` |
| `ValueError: time data ... doesn't match format` | Dates in a different order or an odd entry | `dayfirst=True`, an explicit `format="%d/%m/%Y"`, or `errors="coerce"` (then check the NaT count) |
| `.str.replace(".", "")` removes nothing special | In pandas 2 and later `regex=False` is the default | Add `regex=True` when you mean a pattern, and escape the dot as `r"\."` |
| `.map(dict)` gives NaN for some rows | `map` returns NaN for keys that are not in the dictionary | Use `.replace(dict)`, or `.map(lambda v: d.get(v, v))` |
| `.str.title()` ruined `BMW`, `RAV4`, `i30` | Title case lower-cases the rest of every word | Put those in the mapping dictionary instead |
| `pd.cut` gives NaN at the edges | Bins are right-inclusive and the first edge is excluded | `include_lowest=True`; make sure edges cover min and max; with `right=False` the **last** edge is excluded |
| `value_counts().reset_index()` has different column names than expected | pandas 2 and later: columns are the original name and `count` | `.rename(columns={...})` or `rename_axis("col").reset_index(name="n")` |
| `ValueError: Length of values does not match length of index` | Assigning a list or array of the wrong length | Compare `len(x)` with `len(df)`; build the column from the same frame |
| `sort_values` gives surprising order | Numbers stored as text sort alphabetically (`"10"` before `"2"`) | Convert to numeric first |

Boolean filters, written out:

```python
df[(df["region"] == "Leinster") & (df["sale_amount"] > 20000)]      # AND
df[(df["region"] == "Leinster") | (df["region"] == "Munster")]       # OR (or use isin)
df[~df["region"].isin(["Ulster"])]                                   # NOT
```

### 15.3 pandas: groupby, merge, pivot, dates

| Message or symptom | Usual cause | Fix |
| --- | --- | --- |
| `TypeError: could not convert string to float` after `groupby(...).mean()` | The mean is applied to text columns too | Choose the column: `df.groupby("g")["x"].mean()`; or `numeric_only=True` |
| Result is a Series with a two-level index | Grouped by two keys | `.reset_index()` for a table; `.unstack()` to turn the second key into columns |
| Merge result has **more rows** than the left table | Duplicate keys on the right | `right.duplicated("key").sum()`; `drop_duplicates`; `validate="many_to_one"` |
| `ValueError: You are trying to merge on object and int64 columns` | Key dtypes differ | `astype` both keys to the same type |
| Columns `x_x` and `x_y` appear after a merge | Same column name in both tables | `suffixes=("_left", "_right")` or drop one column before merging |
| `ValueError: Index contains duplicate entries, cannot reshape` | `pivot` on a key pair that is not unique | `pivot_table(..., aggfunc="sum")` |
| `TypeError: Only valid with DatetimeIndex...` on `resample` | Dates are a column, not the index | `df.resample("ME", on="date")` or `set_index("date")` |
| Frequency string rejected, or `FutureWarning` about `'M'` | pandas 2.2 and later wants `"ME"`, `"QE"`, `"YE"`; older versions want `"M"`, `"Q"`, `"Y"` | Try the other spelling; a warning does not stop the code |
| Date slicing `df.loc["2024-03":"2024-05"]` fails or is wrong | Index is not sorted or not a datetime | `df = df.sort_index()` and check `df.index.dtype` |
| A month is **missing** from the monthly counts | No sales that month, so no group exists | `.resample("ME").sum()` or `.reindex(full_range, fill_value=0)` after counting |
| Monthly series has **more or fewer lines** than expected | A category variant survived cleaning (fourth fuel type) | `df["fuel_type"].unique()` and fix the mapping |
| First rows of `rolling(3).mean()` are NaN | The window is not full yet (this is correct) | `min_periods=1` if you want values from the first row; **mention it** in the Markdown |
| `rolling("7D")` has values from row one but `rolling(7)` does not | Time-based windows use whatever is inside the time span | Use the one that matches the question; say which |
| Percentages add to more than 100 | Wrong denominator (rows versus groups) | `normalize="index"`, `"columns"` or `"all"` in `crosstab`; state the base |
| `age` has negative values | Sale year before car year, or a data entry error | `(df["age"] < 0).sum()`; inspect, then report or remove with a Markdown note |

### 15.4 scikit-learn

| Message or symptom | Usual cause | Fix |
| --- | --- | --- |
| `Expected 2D array, got 1D array instead` | `X = df["x"]` is a Series | `X = df[["x"]]` (double brackets); `y` stays 1D |
| `Input X contains NaN` | Missing values reach the model | `dropna()` on X and y **together**, or impute (Section 4) |
| `could not convert string to float: 'Diesel'` | A text column is in X | `pd.get_dummies(X)` or `OneHotEncoder` in a pipeline |
| `Found input variables with inconsistent numbers of samples` | `X` and `y` lost different rows | Drop NaN on the combined frame, then split into X and y |
| `NotFittedError` | `predict` or `transform` before `fit` | Call `.fit(...)` first; for a scaler use `fit` on train only |
| `X has feature names, but ... was fitted without feature names` (or the reverse) | Trained on a DataFrame but predicting with an array (or reverse) | Use the same type for both |
| `X has 12 features, but the model is expecting 14` | `get_dummies` run separately on train and test | One-hot **before** splitting, or `X_test.reindex(columns=X_train.columns, fill_value=0)`, or a `Pipeline` with `OneHotEncoder(handle_unknown="ignore")` |
| `n_neighbors > n_samples_fit` | `k` is larger than the training set | Use a smaller `k` |
| Accuracy is 99 to 100 percent | Target or an ID column is inside X (leakage) | Print `X.columns`; drop anything that encodes the answer |
| Accuracy is about the baseline | Model has learnt little | Compare with the majority-class rate; report it honestly |
| `ConvergenceWarning` (logistic regression) | Features on very different scales | `StandardScaler` in a pipeline, and `max_iter=1000` |
| `UndefinedMetricWarning: Precision is ill-defined` | A class was never predicted | `zero_division=0`, and mention it |
| `The least populated class in y has only 1 member` | Too few rows in a class for stratified folds | Fewer folds (`cv=3`), or merge rare classes |
| Confusion matrix reads the wrong way round | Rows are the **true** class and columns the **predicted** one | Label axes yourself; say so in the Markdown |
| Scores differ between runs | Random split or random tie-breaking | `random_state=42` in `train_test_split` and in tree models |
| Scaled test data looks wrong | Scaler was fitted on the whole data or on the test set | `fit_transform` on train, `transform` on test; or put it in a `Pipeline` |
| `get_feature_names()` not found | Renamed in newer versions | `get_feature_names_out()` |

### 15.5 Text mining

| Message or symptom | Usual cause | Fix |
| --- | --- | --- |
| `AttributeError: 'list' object has no attribute 'lower'` | You gave `CountVectorizer` lists of tokens | Give it a list of **strings**: `" ".join(tokens)` |
| `TypeError: expected string or bytes-like object, got 'float'` | NaN in the text column | `df["text"].fillna("")` or `dropna` |
| `ValueError: empty vocabulary; perhaps the documents only contain stop words` | `min_df` too high, or stop-word and token filters removed everything | Lower `min_df`; check the input is not empty |
| Matrix prints as `<Compressed Sparse Row ...>` | A sparse matrix is the normal output | `X.toarray()` or `pd.DataFrame(X.toarray(), columns=vec.get_feature_names_out())` |
| Vocabulary has junk tokens (numbers, `aa`, `00`) | Default tokenizer keeps them | `token_pattern=r"[a-zA-Z]{2,}"`, `min_df=2`, `stop_words="english"` |
| Test accuracy much lower than expected | Vectoriser fitted on all documents | Fit on training documents only (use a `Pipeline`) |
| `cosine_similarity` shape error | Passed a 1D array | Pass a 2D matrix; one document is `X[i]` (kept 2D) |
| Everything is highly similar | Stop words dominate | `stop_words="english"`; TF-IDF instead of counts |

### 15.6 Matplotlib and pandas plots

| Symptom | Fix |
| --- | --- |
| Nothing is displayed | `%matplotlib inline` on **its own line** (no comment on the same line) in the first cell; end with `plt.show()` |
| Two plots drawn on top of each other | `plt.figure(figsize=(8, 5))` before each plot and `plt.show()` after each |
| Title or labels missing | Put `plt.title`, `plt.xlabel`, `plt.ylabel` **after** the plot call and **before** `plt.show()` |
| Labels overlap or are cut off | `rot=45` in the pandas plot, `plt.tight_layout()`, bigger `figsize`; for a date axis `plt.gcf().autofmt_xdate()` |
| Legend covers the data | `plt.legend(title="...", loc="upper left", bbox_to_anchor=(1, 1))` then `plt.tight_layout()` |
| `TypeError: no numeric data to plot` | The column is text: convert with `pd.to_numeric`, or choose a numeric column |
| `ValueError: x and y must be the same size` | Different lengths after filtering |
| Empty plot | The filter returned no rows, or the values are all NaN |
| Bars in a random order | `sort_values()` for size order, `sort_index()` for natural order |
| Months or categories in the wrong order | Reindex by the order you want: `.reindex(["Jan", "Feb", ...])` |
| Time series is one flat line | The Series has the wrong index: set the dates as the index first |
| Colour clash or unreadable categories | `color=[...]` list, or `colormap="tab10"`; fewer categories (top 10 plus `Other`) |
| Plot uses too much of the page | `figsize=(8, 5)` is usually enough |

### 15.7 Warnings: ignore or act

| Warning | Action |
| --- | --- |
| `FutureWarning` about a renamed option or frequency | Output is still correct; change the spelling if it is quick |
| `SettingWithCopyWarning` or a chained assignment warning | **Act**: your change may not have been saved (use `.copy()` or `.loc`) |
| `ConvergenceWarning` | **Act**: scale the features |
| `UndefinedMetricWarning` | **Act**: set `zero_division=0` and explain |
| `UserWarning` about fonts or glyphs | Ignore |
| To hide warnings in the final notebook | `import warnings` then `warnings.filterwarnings("ignore")` in a **setup cell only after** you have read them |

### 15.8 The output looks wrong: sanity checks

- **Empty result** after a filter: print the distinct values of that column; case, spaces or a spelling variant is the usual cause.
- **Row count changed** after a merge, drop or filter: print `len(df)` before and after, and say why in Markdown.
- **A count equals the total row count** or is exactly 0: the condition is wrong, or the column has a single value.
- **A percentage is above 100 or tiny**: the denominator is wrong; write the base in words.
- **Many NaN after a conversion** with `errors="coerce"`: compare `isnull().sum()` before and after.
- **Group counts do not add up** to the total: NaN keys are dropped by `groupby` (use `dropna=False` to keep them).
- **Metrics look too good**: leakage. **Metrics look too bad**: unscaled features, wrong target, or k far too small or large.
- **Different answer from a classmate**: different base data (cleaned versus original) or a different order of steps. State your choice.

### 15.9 If you are stuck

1. Read the **last line** of the error and search for that exact message plus `pandas` or `sklearn`.
2. Print what the failing line is working with: `print(type(x), x.shape, x.dtypes)` and `display(x.head())`.
3. Break a long chained expression into steps and print after each.
4. Try it on a small piece: `df.head(20)`.
5. Restart the kernel and run all cells in order.
6. After about 5 minutes, write a Markdown cell saying what you tried and what you expect the result to show, then **move on**. A partial answer with a clear explanation earns marks; a blank cell earns none.
