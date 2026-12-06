"""Confused-student battery: vague wording, no function names, written before the keyword work was tuned on it.
First run = honest estimate; afterwards it is a regression set."""
import sys

Q = [
# combining / reshaping
("how do i put two tables together", ["merge-basic", "merge-concat", "merge-series-by-date", "which-combine"]),
("join two csv files that share an id", ["merge-basic", "merge-join-types", "which-combine"]),
("stick the rows of one dataframe under another", ["merge-concat", "which-combine"]),
("match customers with their orders from another file", ["merge-basic", "merge-join-types", "which-combine"]),
("get a column from a second table", ["merge-basic", "which-combine"]),
("vlookup in python", ["merge-basic", "which-combine"]),
("put two stock price columns next to each other", ["merge-series-by-date", "merge-concat", "which-combine"]),
("my merge lost some rows", ["merge-join-types", "err-merge"]),
("the table got twice as many rows after combining", ["err-merge", "merge-join-types"]),
("turn rows into columns", ["time-pivot-wide", "pivot-table", "df-transpose"]),
# summarising
("average of something for each type", ["group-mean-by", "group-agg-named"]),
("total money per region", ["group-total-by-region", "group-mean-by"]),
("how many of each kind are there", ["freq-table", "crosstab-basic", "group-size-vs-count"]),
("count by two things at once", ["crosstab-basic", "group-multiple-keys", "pivot-table"]),
("the percentage of each category", ["group-share", "freq-topn", "crosstab-percent"]),
("what is the biggest one", ["sort-idxmax", "sort-topn", "stats-basic"]),
("which one has the most", ["sort-idxmax", "freq-topn", "sort-topn"]),
("show me the 5 worst", ["sort-topn"]),
("put them in order from highest to lowest", ["sort-values"]),
("give every row a position number", ["rank-values"]),
("add up as we go along", ["stats-percent-cumulative", "time-cumulative"]),
("compare each row with the average of its group", ["group-transform"]),
# selecting / filtering
("only keep the rows where price is more than 5000", ["filter-boolean"]),
("show me just two of the columns", ["select-columns"]),
("get the third row", ["select-loc-iloc", "access-single-value"]),
("one number from the table at row 2 column price", ["access-single-value", "select-loc-iloc"]),
("rows that are either diesel or petrol", ["filter-isin", "filter-multiple"]),
("anything between 10 and 20", ["filter-between"]),
("find rows containing a word", ["str-contains"]),
("get rid of a column", ["rename-drop"]),
("change a column name", ["rename-drop"]),
("make a new column by multiplying two others", ["col-create"]),
("label rows high or low depending on a number", ["col-conditional", "bin-cut"]),
("change the values in a column using my own rule", ["apply-map", "col-conditional", "card-mapping"]),
# cleaning
("there are empty boxes in my data", ["missing-count", "missing-drop", "missing-fill-mean", "missing-markers"]),
("fill the blanks with the average", ["missing-fill-mean"]),
("some rows appear twice", ["dup-exact"]),
("the same word is written in capitals and lowercase", ["card-clean-str", "card-what"]),
("there are spelling mistakes in the category names", ["card-mapping", "card-fuzzy", "card-what"]),
("the numbers have euro signs", ["dtype-to-numeric"]),
("my numbers are being treated as text", ["dtype-to-numeric", "dtype-astype", "dtype-check"]),
("really weird values far away from the rest", ["out-iqr", "out-zscore", "out-handle"]),
("turn ages into groups like young middle old", ["bin-cut"]),
("make four equal sized groups", ["bin-qcut"]),
("get all my numbers on the same scale", ["scale-minmax", "scale-standard"]),
("turn text categories into numbers the model can use", ["enc-dummies", "enc-ordinal"]),
("how many different values are in a column", ["look-unique", "card-find"]),
# dates
("only the data from march 2021", ["time-select-dates"]),
("how many days between two dates", ["time-timedelta", "time-between-dates"]),
("my dates are just text", ["time-parse", "time-read-parse-dates"]),
("get the month out of a date", ["time-dt-parts", "time-dt-all"]),
("add up sales for every month", ["time-resample", "time-groupby-periods"]),
("quarterly totals", ["time-resample", "time-freq-aliases", "time-groupby-periods"]),
("which month did sales jump the most", ["time-shift-diff", "time-peak"]),
("how much did it change compared with last month", ["time-shift-diff"]),
("smooth out the jumpy line", ["time-rolling", "time-rolling-plot"]),
("is there a pattern that repeats every year", ["time-decompose", "time-seasonal-profile", "time-describe", "time-autocorr"]),
("busiest day of the week", ["time-weekday", "time-seasonal-profile"]),
("the date axis is a mess", ["time-plot-dates"]),
("what does ME mean", ["time-freq-aliases", "err-future-m"]),
# plots
("draw a bar chart", ["plot-bar"]),
("which chart should i use", ["plot-choose"]),
("show how spread out the numbers are", ["plot-hist", "plot-box"]),
("do these two things move together", ["plot-scatter", "model-corr"]),
("put a line through the dots", ["plot-scatter-regression"]),
("two graphs next to each other", ["plot-subplots"]),
("make my chart bigger", ["plot-axes-options", "plot-fixes"]),
("the labels on the bottom overlap", ["plot-fixes", "plot-labels", "time-plot-dates"]),
("add a title and names for the axes", ["plot-labels"]),
("save the picture", ["plot-savefig"]),
("what does autopct do", ["plot-pie", "py-percent-format"]),
("add numbers on top of the bars", ["plot-annotate"]),
# models
("predict a number from other numbers", ["model-linear", "model-linear-multiple", "model-which"]),
("predict which category something belongs to", ["model-knn", "model-tree", "model-which", "model-overview"]),
("how good is my model", ["model-accuracy", "model-regression-metrics", "model-eval-by-hand", "model-which"]),
("split the data so i can test", ["model-split"]),
("is my accuracy actually good", ["model-baseline", "model-accuracy"]),
("where did my model go wrong", ["model-confusion", "model-prf"]),
("pick the best number of neighbours", ["model-choose-k"]),
("my model is great on training but bad on new data", ["model-overfit"]),
("use the model on a new example", ["model-predict-new", "text-classify-new"]),
("what is the difference between precision and recall", ["model-prf", "model-eval-by-hand"]),
("which inputs matter most to the tree", ["model-tree"]),
# text
("turn sentences into numbers", ["text-countvectorizer", "text-what-is-dtm", "text-overview"]),
("count how often words appear", ["text-count-words", "text-countvectorizer"]),
("get rid of words like the and and", ["text-stopwords"]),
("which two documents are most alike", ["text-similarity"]),
("work out if a review is good or bad", ["text-classify", "text-classify-pipeline"]),
("give rare words less weight", ["text-tfidf"]),
("use two word phrases", ["text-ngrams"]),
# loading
("open my file", ["load-read-csv", "load-working-dir"]),
("python cannot find my file", ["err-filenotfound", "load-working-dir"]),
("read a spreadsheet", ["load-excel", "load-read-csv"]),
("save my cleaned data", ["load-save-csv"]),
("open a file where values are separated by semicolons", ["load-options", "load-read-csv", "load-decimal"]),
("get data from a website", ["load-web-api", "load-html-scrape", "load-url", "load-web-concepts"]),
("data written with curly brackets and colons", ["load-json-module", "load-json-pandas", "load-json-nested"]),
("data with angle brackets and tags", ["load-xml-etree", "load-xml-pandas", "load-xml-more"]),
# python basics
("loop through a list", ["py-loops", "py-lists"]),
("make my own function", ["py-functions"]),
("what is a dictionary", ["py-dicts"]),
("print a number with two decimals", ["py-fstrings"]),
("why do i have to use two equals signs", ["py-operators"]),
("what is the difference between a list and a tuple", ["py-tuples", "py-lists", "py-brackets"]),
("change the case of text", ["str-ops", "card-clean-str", "py-strings"]),
("write a loop that adds up numbers", ["py-loops"]),
("remove duplicates from a list", ["py-sets"]),
# errors in plain words
("it says KeyError", ["err-keyerror"]),
("object has no attribute", ["err-attribute-series", "err-str-accessor", "err-dt-accessor"]),
("it says not callable", ["err-not-callable"]),
("my program wont stop running", ["err-recursion-kernel"]),
("expected 2d array", ["err-expected-2d"]),
("warning about copy of a slice", ["err-setting-with-copy", "copy-vs-view"]),
("model says it contains nan", ["err-nan-sklearn"]),
("cannot find module", ["err-modulenotfound"]),
# concepts
("what are the steps of a data science project", ["def-workflow"]),
("what does one row stand for", ["def-unit-of-analysis", "def-abt"]),
("types of variables", ["def-feature-types"]),
("does this prove one thing causes the other", ["def-correlation-causation"]),
("what is the difference between supervised and unsupervised", ["def-supervised"]),
("fairness and privacy in data science", ["def-responsible"]),
# exam-style variants (no wording of the real paper, just tasks of the same kind)
("total sale amount for each month as a bar chart", ["walk-s4-e7", "time-resample", "recipe-time-series", "plot-bar"]),
("which month had the largest increase in sales compared with the previous month", ["walk-s4-e9", "time-shift-diff", "time-peak"]),
("resample the daily prices to quarterly averages and plot", ["time-resample", "merge-series-by-date", "time-freq-aliases"]),
("select the prices for the year 2021 only", ["time-select-dates", "merge-series-by-date"]),
("normalise both stocks to start at 100 and plot them together", ["time-compare-two", "merge-series-by-date"]),
("the top 5 makes with at least 50 sales by average price", ["walk-s2-e8", "group-agg-named", "group-topn-within"]),
("cars younger than 5 years that are automatic", ["walk-s2-e7", "filter-multiple"]),
("number of cars for each fuel type per region as stacked bars", ["crosstab-plot", "walk-s3-e4", "plot-bar-grouped"]),
]

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    verbose = "-v" in sys.argv
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto("file://" + sys.argv[1]); pg.wait_for_timeout(500)
        h1 = h3 = 0; miss = []
        for q, ok in Q:
            res = pg.evaluate("q => window.__search(q).list.slice(0,10).map(r => r.e.id)", q)
            r = next((i for i, x in enumerate(res) if x in ok), None)
            h1 += r == 0; h3 += (r is not None and r < 3)
            if r is None or r >= 3: miss.append((q, ok, res[:4], r))
            elif verbose and r > 0: print("  rank", r + 1, q, "->", res[:3])
        n = len(Q)
        print(f"confused-student battery: {n} queries top1 {h1} ({h1/n:.0%}) top3 {h3} ({h3/n:.0%})")
        for m in miss: print("MISS", m)
        b.close()
