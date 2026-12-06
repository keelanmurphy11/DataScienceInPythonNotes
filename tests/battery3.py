import sys
sys.path.insert(0, "tests")
import battery2 as b2
Q = [
("percentage of cars with no mileage recorded", ["missing-pct-rows", "missing-count"]),
("delete rows with empty values", ["missing-drop"]),
("replace blanks with average", ["missing-fill-mean"]),
("same car listed twice", ["dup-exact", "dup-subset"]),
("what is the right way to read dates", ["time-parse", "time-read-parse-dates"]),
("convert 2021-03-04 to a date", ["time-parse"]),
("get the month number from a date column", ["time-dt-parts"]),
("every week total", ["time-resample", "time-resample-options", "time-groupby-periods"]),
("compare this month to last month", ["time-shift-diff", "time-yoy"]),
("capital letters in column values", ["card-clean-str", "str-ops"]),
("list of all different values in a column", ["look-unique", "card-find"]),
("how many of each fuel type", ["freq-table"]),
("5 most common models", ["freq-topn"]),
("proportion of manual cars per model", ["crosstab-percent"]),
("count by two columns table", ["crosstab-basic", "pivot-table"]),
("average price by make sorted highest first", ["group-mean-by", "sort-values"]),
("which make has the highest average sale amount", ["sort-idxmax", "group-mean-by"]),
("keep only petrol cars", ["filter-boolean"]),
("cars between 2015 and 2020", ["filter-between"]),
("cars that are petrol or diesel", ["filter-isin", "filter-multiple"]),
("new column with 1 if over 20000 else 0", ["col-conditional"]),
("combine two tables on a key column", ["merge-basic"]),
("rotate x axis labels", ["plot-fixes", "plot-labels"]),
("make the plot bigger", ["plot-fixes", "plot-setup", "plot-labels"]),
("how to label the axes", ["plot-labels"]),
("compare distributions across groups", ["plot-box"]),
("plot proportion of each category", ["plot-pie", "crosstab-plot", "plot-bar"]),
("fit a line through points", ["model-linear"]),
("what does the slope mean", ["model-linear"]),
("do i need to scale for knn", ["model-knn", "scale-standard", "model-pipeline"]),
("predict category from numbers", ["model-knn", "model-tree", "model-which"]),
("how accurate is my model", ["model-accuracy"]),
("cross validation score", ["model-cv"]),
("tree depth too deep", ["model-overfit", "model-tree"]),
("test accuracy lower than training accuracy", ["model-overfit"]),
("bag of words", ["text-what-is-dtm", "text-countvectorizer"]),
("turn text into numbers", ["text-countvectorizer", "text-what-is-dtm"]),
("rare words weigh more", ["text-tfidf"]),
("find the most similar review", ["text-similarity"]),
("lower case and remove punctuation", ["text-clean-regex", "text-preprocess-choose"]),
("fit_transform vs transform", ["text-fit-vs-transform", "text-classify-new", "text-countvectorizer", "model-pipeline"]),
("parse json string", ["load-json-module"]),
("get a value out of nested json", ["load-json-nested"]),
("find all tags in xml", ["load-xml-etree"]),
("write json to file", ["load-json-module"]),
("open file for writing", ["load-file-open"]),
("file with no column names", ["load-no-header"]),
("semicolon separated file", ["load-options", "load-read-csv"]),
("excel sheet", ["load-excel"]),
("define a function with default argument", ["py-functions"]),
("loop with index and value enumerate", ["py-loops"]),
("check if key in dictionary", ["py-dicts"]),
("round a number", ["py-builtins", "py-operators", "py-fstrings"]),
("python version check", ["start-version-notes"]),
("what does 'nan' mean", ["py-none-nan", "missing-count"]),
("remove duplicates from a list", ["py-sets", "py-lists"]),
("big data volume velocity variety", ["def-four-vs"]),
("what is a feature", ["def-abt", "def-feature-types", "def-data-science"]),
("bias in data ethics", ["def-responsible"]),
("train a model then use it on new data", ["model-predict-new", "model-pipeline"]),
]
b2.battery.Q = Q
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto("file://" + sys.argv[1]); pg.wait_for_timeout(500)
        h1 = h3 = 0; miss = []
        for q, ok in Q:
            res = pg.evaluate("q => window.__search(q).list.slice(0,10).map(r => r.e.id)", q)
            r = next((i for i, x in enumerate(res) if x in ok), None)
            h1 += r == 0; h3 += (r is not None and r < 3)
            if r is None or r >= 3: miss.append((q, ok, res[:4], r))
        n = len(Q)
        print(f"fresh: {n} queries top1 {h1} ({h1/n:.0%}) top3 {h3} ({h3/n:.0%})")
        for m in miss: print("MISS", m)
        b.close()
