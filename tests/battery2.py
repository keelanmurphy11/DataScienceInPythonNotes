import sys
sys.path.insert(0, "tests")
import battery
battery.Q = [
("how do i get rid of blank cells", ["missing-drop", "missing-fill-mean", "missing-count"]),
("percent of missing data", ["missing-pct-rows", "missing-count"]),
("rows where any value is empty", ["missing-which-rows", "missing-pct-rows"]),
("my year column is 2022.0 why", ["missing-float-why", "err-int-nan"]),
("same row appears twice", ["dup-exact"]),
("change text column to dates", ["time-parse"]),
("date in dd/mm/yyyy format", ["time-parse", "err-time-mismatch"]),
("how old was the car when it was sold", ["new-age-at-sale"]),
("Make Model unique values are wrong", ["card-what", "card-find"]),
("volkswagen vw volkswagon", ["card-mapping", "card-what"]),
("lowercase all text", ["card-clean-str", "str-ops"]),
("remove spaces from strings", ["card-clean-str", "str-ops"]),
("how many different regions are there", ["look-unique", "card-find", "freq-table"]),
("average sale amount for each region", ["group-mean-by"]),
("which region sold the most", ["group-total-by-region", "sort-idxmax", "freq-table"]),
("total sales per month", ["time-monthly-count", "time-resample"]),
("sales by fuel type each month", ["time-monthly-by-category"]),
("smooth a noisy line", ["time-rolling"]),
("plot two lines together", ["plot-multi-lines", "time-plot-multi"]),
("bars side by side for each category", ["plot-bar-grouped"]),
("distribution of ages", ["plot-hist"]),
("is there a relationship between mileage and price", ["plot-scatter", "model-corr"]),
("how strongly are two variables related", ["model-corr"]),
("draw best fit line", ["plot-scatter-regression", "model-linear"]),
("how good is my regression model", ["model-regression-metrics"]),
("split data into train and test", ["model-split"]),
("my model is too good on training data", ["model-overfit"]),
("how many neighbours", ["model-choose-k", "model-knn"]),
("is my classifier better than guessing", ["model-baseline"]),
("where does the model make mistakes", ["model-confusion"]),
("words in a review as numbers", ["text-countvectorizer", "text-what-is-dtm", "text-tfidf"]),
("how similar are two documents", ["text-similarity", "text-cosine-hand"]),
("which words matter most in a document", ["text-tfidf", "text-top-words-doc"]),
("ignore very rare words", ["text-min-df"]),
("remove the, and, of", ["text-stopwords"]),
("read a json file", ["load-json-module", "load-json-pandas"]),
("convert json to dataframe", ["load-json-pandas", "load-json-nested"]),
("read xml file", ["load-xml-etree", "load-xml-pandas"]),
("write a csv file with python csv module", ["csv-module"]),
("file will not open", ["err-filenotfound", "load-working-dir"]),
("where is my file saved", ["load-working-dir"]),
("loop through a list and add up", ["py-loops"]),
("make a function that returns a value", ["py-functions"]),
("what is the difference between list and tuple", ["py-tuples", "py-lists"]),
("get value from dictionary by key", ["py-dicts"]),
("print a number with 2 decimal places", ["py-fstrings"]),
("what does df.shape return", ["look-first", "methods-vs-attributes"]),
("why do i need brackets", ["methods-vs-attributes", "py-brackets"]),
("my changes to dataframe did not save", ["start-habits", "copy-vs-view", "py-copy-alias"]),
("assign the result", ["start-habits"]),
("column not found", ["err-keyerror"]),
("after groupby column disappears", ["err-keyerror", "group-reset-index"]),
("replace is not working", ["err-attribute-series", "err-str-accessor", "card-mapping"]),
("str.replace vs replace", ["err-attribute-series", "err-str-accessor", "card-mapping"]),
("to_datetime gives 1970", ["err-datetime-1970"]),
("total_years does not exist", ["new-age-at-sale", "err-attribute-series"]),
("warning FutureWarning", ["err-future-m", "err-setting-with-copy"]),
("model won't fit because of strings", ["err-str-to-float", "enc-dummies"]),
("features names mismatch sklearn", ["err-feature-names"]),
("what is the point of the baseline", ["model-baseline"]),
("difference between supervised and unsupervised learning", ["def-supervised"]),
("what are the 4 goals of data science", ["def-goals-questions", "def-data-science"]),
("describe the data science process", ["def-workflow"]),
("nominal ordinal interval ratio", ["def-feature-types"]),
("what is an outlier valid vs invalid", ["def-outliers", "out-handle"]),
("what goes in the last 20 minutes", ["exam-day-plan"]),
("how long should i spend on each task", ["exam-day-plan"]),
("can i use chatgpt in the exam", ["exam-day-plan", "start-study-plan"]),
("is the exam open book", ["exam-day-plan"]),
("what version of pandas", ["start-version-notes"]),
("how should i revise", ["start-study-plan"]),
("i am stuck", ["start-stuck-ladder"]),
("what topics are on the exam", ["start-coverage-map"]),
("how do i search", ["start-search-tips"]),
]
battery.__dict__["Q"] = battery.Q
if __name__ == "__main__":
    # reuse the runner
    from playwright.sync_api import sync_playwright
    path = sys.argv[1]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto("file://" + path); pg.wait_for_timeout(500)
        h1 = h3 = 0; miss = []
        for q, ok in battery.Q:
            res = pg.evaluate("q => window.__search(q).list.slice(0,10).map(r => r.e.id)", q)
            r = next((i for i, x in enumerate(res) if x in ok), None)
            h1 += r == 0; h3 += (r is not None and r < 3)
            if r is None or r >= 3: miss.append((q, ok, res[:4], r))
        n = len(battery.Q)
        print(f"held-out: {n} queries top1 {h1} ({h1/n:.0%}) top3 {h3} ({h3/n:.0%})")
        for m in miss: print("MISS", m)
        b.close()
