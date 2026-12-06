"""Third battery: task-style and keyword-style queries written fresh (after batteries 7/8 were tuned on). First run = honest estimate."""
import sys

Q = [
("load the file and display the first 10 rows and the shape", ["look-first", "load-read-csv", "load-check"]),
("identify which columns contain missing values and how many", ["missing-count"]),
("remove rows where the sale amount is missing and report how many were removed", ["missing-drop", "filter-retained", "missing-pct-rows"]),
("convert the date column to datetime and extract the month", ["time-parse", "time-dt-parts", "time-read-parse-dates"]),
("create an age group column with bins", ["bin-cut"]),
("calculate the mean sale amount by fuel type and plot as a bar chart", ["group-mean-by", "group-total-by-region", "walk-s3-e1"]),
("which model has the highest median price", ["group-mean-by", "sort-idxmax"]),
("show the proportion of each transmission type within each fuel type", ["crosstab-percent"]),
("plot a histogram of mileage with 20 bins", ["plot-hist"]),
("compute the correlation between age and sale amount", ["model-corr"]),
("resample the daily share prices to monthly averages", ["time-resample", "merge-series-by-date"]),
("plot the 30 day moving average alongside the closing price", ["time-rolling-plot", "time-rolling"]),
("calculate the daily percentage change of the closing price and find the largest drop", ["time-stock-returns", "time-shift-diff", "which-biggest"]),
("which quarter had the highest total sales", ["time-resample", "time-peak", "which-time-summary"]),
("fit a knn classifier with k=7 and report accuracy on a 25 percent test set", ["model-knn", "model-split", "model-penguins-knn"]),
("standardise the features before fitting the model", ["scale-standard", "model-pipeline", "enc-scale-mixed"]),
("build a confusion matrix and calculate precision for the positive class", ["model-confusion", "model-prf", "model-eval-by-hand"]),
("which words have the highest tfidf in the first document", ["text-top-words-doc", "text-tfidf"]),
("decision tree with maximum depth 3 and feature importances", ["model-tree"]),
("number of unique makes before and after standardising the text", ["card-before-after", "card-clean-str"]),
("replace question marks with missing values when loading", ["missing-markers", "load-options"]),
("convert the yes no column to 1 and 0", ["dtype-bool", "enc-ordinal"]),
("stacked bar chart of counts by region and fuel type", ["crosstab-plot", "plot-bar-grouped"]),
("percentage change from the first value to the last", ["time-growth"]),
("display the mean min and max of each column", ["df-world-summary", "stats-basic", "stats-describe-explained"]),
("which calendar month has the most sales over all years", ["time-groupby-periods", "time-seasonal-profile"]),
("count the cars sold in each quarter", ["time-resample", "time-monthly-count", "which-time-summary"]),
("find outliers in the sale amount using the iqr", ["out-iqr"]),
("write a short summary of the findings in a markdown cell", ["py-markdown", "def-interpretation"]),
("rolling", ["time-rolling", "time-rolling-options", "time-rolling-plot"]),
("cut vs qcut", ["bin-cut", "bin-qcut"]),
("loc iloc", ["select-loc-iloc"]),
("isin", ["filter-isin"]),
("idxmax", ["sort-idxmax", "which-biggest"]),
("merge indicator", ["merge-join-types"]),
("get_dummies drop_first", ["enc-dummies"]),
("pct_change", ["time-shift-diff", "time-stock-returns", "time-growth"]),
("strftime", ["time-strftime", "time-format-codes"]),
("nlargest", ["sort-topn"]),
("value_counts normalize", ["freq-table", "freq-topn", "group-share", "which-percent"]),
("read_csv sep", ["load-options", "load-tsv", "load-read-csv"]),
("axis=1 meaning", ["missing-drop", "missing-pct-rows", "merge-series-by-date", "which-combine", "col-create"]),
("what is inplace", ["err-setting-with-copy", "missing-fill-mean", "copy-vs-view", "start-habits"]),
("difference between loc and iloc", ["select-loc-iloc", "which-select"]),
("difference between merge and join", ["merge-basic", "which-combine", "merge-join-types"]),
("difference between count and size", ["group-size-vs-count", "which-count"]),
("difference between apply and map", ["apply-map"]),
("what is the index of a dataframe", ["df-what-is", "index-set-reset"]),
("how to reset the index", ["index-set-reset", "group-reset-index"]),
("add a legend to the plot", ["plot-labels", "plot-multi-lines"]),
("change the colour of the bars", ["plot-axes-options", "plot-bar"]),
("sort bars from largest to smallest in a bar chart", ["plot-bar", "group-total-by-region", "plot-world-frequency"]),
("how to find the best value of k", ["model-choose-k"]),
("how many neighbours should i use", ["model-choose-k", "model-knn"]),
("explain the confusion matrix in words", ["model-confusion", "model-eval-by-hand"]),
("why is recall important", ["model-prf", "model-eval-by-hand"]),
("what does tf idf stand for", ["text-tfidf", "text-tfidf-hand"]),
("how to remove stop words", ["text-stopwords"]),
("what does fit_transform do", ["text-fit-vs-transform", "text-countvectorizer", "scale-standard"]),
("what is the shape of the document term matrix", ["text-vocab-questions", "text-dtm-view", "text-what-is-dtm"]),
("find the date of the highest closing price", ["sort-idxmax", "time-peak", "which-biggest"]),
("compare the closing prices of two companies", ["time-compare-two", "merge-series-by-date", "time-plot-multi"]),
("pandas says ambiguous", ["err-truth-ambiguous"]),
("it prints None", ["py-lists", "err-typeerror", "py-functions", "copy-vs-view"]),
("my plot is empty", ["err-no-plot", "plot-fixes", "err-no-numeric-plot"]),
("result is all NaN", ["err-nan-results", "err-merge", "card-map-nan", "time-shift-diff", "time-rolling", "start-habits", "missing-float-why"]),
("nothing changed after my code", ["start-habits", "which-change-column", "err-setting-with-copy", "copy-vs-view"]),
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
        print(f"battery 9: {n} queries top1 {h1} ({h1/n:.0%}) top3 {h3} ({h3/n:.0%})")
        for m in miss: print("MISS", m)
        b.close()
