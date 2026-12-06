"""Unseen battery: written after the tuning of battery 1-4, different wording, exam-style tasks on other datasets."""
import sys

Q = [
# exam style tasks on a different dataset (houses, movies, tips, penguins)
("Load the dataset from the URL and show the first five rows", ["load-url", "load-read-csv", "look-first"]),
("Report the percentage of missing values in each column", ["missing-count", "missing-pct-rows"]),
("Remove all rows that contain missing values and report how many rows were removed", ["missing-drop", "missing-pct-rows"]),
("How many unique values does each column have", ["look-unique", "card-find", "stats-characterise"]),
("Some of the categories are written in different ways, clean them up", ["card-what", "card-clean-str", "card-mapping"]),
("Convert the date column to a proper date type", ["time-parse", "time-read-parse-dates"]),
("Create a new column with the year of each sale", ["time-dt-parts"]),
("Calculate the price per square metre as a new feature", ["new-ratio-features", "col-create"]),
("Plot the average rating for each genre", ["group-mean-by", "plot-bar"]),
("Show the five most common categories as a bar chart", ["freq-topn", "plot-bar", "plot-world-frequency"]),
("Is there a relationship between price and size? Show a plot", ["plot-scatter", "model-corr", "plot-scatter-regression"]),
("Create a heat map of the correlations between the numeric columns", ["plot-heatmap"]),
("Compare the price of houses in different counties using a box plot", ["plot-box"]),
("Count the number of films released each decade", ["bin-cut", "time-dt-parts", "time-groupby-periods", "new-decade-bins"]),
("Which director has made the most films", ["freq-topn", "freq-table", "sort-idxmax"]),
("what percentage of customers are female", ["group-share", "freq-table"]),
("average tip by day of the week", ["group-mean-by"]),
("total sales for each month in 2024", ["time-monthly-count", "time-resample", "time-select-dates"]),
("sales in the last 30 days of the data", ["time-last-n-days", "time-before-after"]),
("compare weekdays and weekends", ["time-weekday", "time-hour-weekday", "time-date-features"]),
("Which day of the week has the most orders", ["time-weekday", "time-hour-weekday"]),
("year over year growth", ["time-yoy", "time-growth"]),
("percentage change from the previous month", ["time-shift-diff", "time-growth", "time-yoy"]),
("running total of sales", ["time-cumulative", "stats-percent-cumulative"]),
("fill in months that have no data", ["ts-missing-dates", "time-find-gaps", "time-upsample"]),
("forecast next month using the last three months", ["time-forecast-basic", "time-rolling"]),
("split a time series into train and test by date", ["time-train-test-split"]),
# modelling
("Build a linear regression model to predict price from size and age", ["model-linear-multiple", "model-linear"]),
("what is the predicted price for a house of 120 square metres", ["model-predict-new", "model-linear"]),
("how well does the model fit the data", ["model-regression-metrics"]),
("build a classifier to predict the species", ["model-penguins-knn", "model-knn", "model-tree"]),
("What accuracy does the decision tree achieve on the test set", ["model-accuracy", "model-tree", "model-split"]),
("which features are most important in the tree", ["model-tree"]),
("choose the best value of k", ["model-choose-k"]),
("which model performs better knn or decision tree", ["model-compare"]),
("report precision recall and f1 for each class", ["model-prf"]),
("the classes are unbalanced what should I do", ["model-imbalance"]),
("predict whether a customer will churn", ["model-which", "model-penguins-knn", "model-knn", "model-overview"]),
("scale the features before training", ["scale-minmax", "scale-standard", "model-pipeline", "scale-minmax-world"]),
("convert categorical columns to numbers before modelling", ["enc-dummies", "enc-scale-mixed", "model-xy"]),
("why do I get an error when fitting with a text column", ["err-str-to-float", "enc-dummies"]),
("my accuracy on the training set is 100 percent but only 70 percent on test", ["model-overfit"]),
# text
("convert the reviews to a document term matrix", ["text-countvectorizer", "text-what-is-dtm"]),
("What are the 10 most frequent words in the reviews", ["text-top-words-class", "text-count-words", "text-plot-top-words", "text-term-frequency-corpus"]),
("remove stop words and words that appear in fewer than 3 reviews", ["text-stopwords", "text-min-df", "text-preprocess-choose"]),
("classify the reviews as positive or negative", ["text-classify", "text-classify-pipeline"]),
("which words are most associated with negative reviews", ["text-top-words-class", "text-tree-words"]),
("find the review most similar to a new sentence", ["text-similarity", "text-classify-new"]),
("predict the sentiment of a new review", ["text-classify-new", "text-classify"]),
("use bigrams as features", ["text-ngrams"]),
("evaluate the text classifier using cross validation", ["text-classify", "model-cv", "text-classify-pipeline"]),
("how many words are in the vocabulary", ["text-vocab-questions"]),
# python / formats
("write a function that returns the mean of a list", ["py-functions"]),
("count how many times each word appears in a string", ["text-count-words", "py-dicts", "py-strings"]),
("read a json file into a dataframe", ["load-json-pandas", "load-json-module"]),
("convert a dataframe to json", ["load-json-pandas", "load-json-module"]),
("save the cleaned data to a csv file", ["load-save-csv"]),
("read the xml file and put the books into a table", ["load-xml-more", "load-xml-pandas", "load-xml-etree"]),
("loop over the rows of a csv with the csv module", ["csv-module"]),
("sum a column in a for loop", ["py-loops", "iterate-rows"]),
("list of squares using a comprehension", ["py-comprehensions"]),
("what is the difference between a list and a set", ["py-sets", "py-lists"]),
("get the keys of a dictionary", ["py-dicts"]),
("catch an exception when a file is missing", ["py-try-except"]),
# plotting detail
("change the colour of the bars", ["plot-axes-options", "plot-bar", "plot-pandas-sales"]),
("title and axis labels for a pandas plot", ["plot-labels"]),
("show the percentage on each pie slice", ["plot-pie", "py-percent-format", "plot-plt-bar-pie"]),
("plot the histogram of ages with 20 bins", ["plot-hist"]),
("plot two columns against each other", ["plot-scatter", "plot-pandas-sales"]),
("overlay a trend line", ["plot-scatter-regression", "time-rolling-plot"]),
("make the x axis show months", ["time-plot-dates", "plot-fixes", "plot-labels"]),
("limit the plot to the first 20 rows", ["plot-fixes", "look-first", "sort-topn"]),
# stats and misc
("standard deviation of a column", ["stats-basic"]),
("is the distribution skewed", ["stats-mean-vs-median", "plot-hist"]),
("percentage of each category", ["group-share", "freq-table", "crosstab-percent"]),
("cumulative percentage", ["stats-percent-cumulative"]),
("row count of a dataframe", ["look-first", "methods-vs-attributes"]),
("select rows 10 to 20", ["select-loc-iloc", "py-slicing"]),
("select rows where the name starts with S", ["str-contains", "filter-boolean", "str-ops"]),
("sample 100 random rows", ["random-sample"]),
("transpose a dataframe", ["time-pivot-wide", "access-single-value", "group-reset-index", "df-transpose"]),
("apply a function to every value in a column", ["apply-map"]),
("rank the values", ["rank-values"]),
("number of rows in each group", ["group-size-vs-count", "freq-table", "group-mean-by"]),
("group by two columns and take the mean", ["group-multiple-keys"]),
("average of each numeric column by category", ["group-mean-by", "group-object", "group-agg-named"]),
("sort the countries by population", ["sort-values"]),
("countries with life expectancy over 80", ["filter-boolean", "look-world-examples", "group-world-examples"]),
# concepts
("what is supervised learning", ["def-supervised"]),
("difference between classification and regression", ["model-overview", "def-supervised", "model-which"]),
("what is overfitting", ["model-overfit", "def-eval"]),
("explain the data science process", ["def-workflow"]),
("what is big data", ["def-four-vs", "def-data-science"]),
("explain stationarity", ["time-stationary", "time-concepts"]),
("what is a feature", ["def-abt", "def-feature-types"]),
("what is tokenisation", ["text-tokenise"]),
# errors
("KeyError when selecting a column", ["err-keyerror"]),
("ValueError could not convert string to float", ["err-str-to-float"]),
("AttributeError Series object has no attribute", ["err-attribute-series", "err-str-accessor"]),
("ModuleNotFoundError no module named sklearn", ["err-modulenotfound"]),
("TypeError unsupported operand", ["err-typeerror"]),
("my plot is empty", ["err-no-plot", "plot-fixes"]),
("SettingWithCopyWarning", ["err-setting-with-copy"]),
("ValueError found input variables with inconsistent numbers of samples", ["err-inconsistent-samples"]),
("NotFittedError", ["err-not-fitted"]),
("IndexError list index out of range", ["err-index"]),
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
        print(f"unseen battery: {n} queries top1 {h1} ({h1/n:.0%}) top3 {h3} ({h3/n:.0%})")
        for m in miss: print("MISS", m)
        b.close()
