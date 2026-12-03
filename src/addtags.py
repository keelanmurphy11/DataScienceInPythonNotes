#!/usr/bin/env python3
"""Append extra search phrases to entries' tags: python3 src/addtags.py   (idempotent; reads TAGS below)"""
import glob, re, sys
TAGS = {
 "look-first": ["show first rows", "show the first few rows", "display first rows", "first 5 rows", "view the data", "see the data", "preview the data", "print the dataframe", "what does df.shape return", "number of rows and columns", "how many rows and columns"],
 "group-mean-by": ["group by and mean", "group by mean", "average per group", "mean per group", "groupby mean", "mean of each category", "group by and sum", "group by and count", "sum per group"],
 "group-total-by-region": ["group by and sum", "groupby sum", "total per group", "sum per category", "total for each category"],
 "text-classify": ["classify reviews as positive or negative", "sentiment classification", "positive or negative", "classify text", "text classification", "sentiment analysis", "spam or not spam"],
 "load-formats-compare": ["which file format should I use", "csv or json or xml", "difference between csv json xml", "which format"],
 "py-errors-first-aid": ["what does this error mean", "read an error message", "how to read a traceback", "i got an error", "error message help", "my code does not work"],
 "dtype-to-numeric": ["convert string to number", "text to number", "string column to numeric", "pd.to_numeric"],
 "dtype-check": ["loop over columns and print dtype", "for col in df.columns", "col.dtype vs df[col].dtype", "type of each column"],
 "tpl-markdown-answers": ["what should I write in markdown", "what to write in a markdown cell", "how to explain my answer", "how long should explanations be"],
 "new-age-at-sale": ["how old was the car when it was sold", "age of the car at sale", "age at the time of sale", "years between two columns", "difference between two years", "how many years old"],
 "card-what": ["unique values are wrong", "wrong number of unique values", "too many unique values", "categories look duplicated", "why are there 39 makes"],
 "model-baseline": ["is my classifier better than guessing", "better than random guessing", "majority class baseline", "no skill baseline", "is my model any good", "compare to a dummy model"],
 "model-confusion": ["where does the model make mistakes", "which classes get confused", "misclassified examples", "wrong predictions by class", "true positive false positive", "errors by class"],
 "text-stopwords": ["remove the and of", "ignore common words", "words like the a and", "remove filler words", "stop_words=english"],
 "load-working-dir": ["where is my file saved", "where did my file go", "file location", "current folder", "os.getcwd", "path of the notebook", "notebook not in file explorer", "find my notebook"],
 "start-habits": ["my changes did not save", "nothing happened", "dataframe did not change", "result not stored", "forgot to assign", "why did nothing change", "df['x'] = df.fillna", "call the method on the column not the dataframe"],
 "err-str-to-float": ["model won't fit because of strings", "sklearn string column error", "text columns in a model", "cannot fit model with text", "ValueError could not convert string"],
 "err-feature-names": ["feature names mismatch", "feature names should match those that were passed during fit", "columns in a different order for predict", "sklearn feature names"],
 "exam-day-plan": ["how long should I spend on each task", "time per task", "how many minutes per task", "how to manage time in the exam", "what to do in the last 20 minutes", "can I use chatgpt in the exam", "is the exam open book", "can I use AI"],
 "freq-table": ["how many of each", "number of each category", "count each category", "frequency of each value", "how many of each fuel type"],
 "filter-isin": ["petrol or diesel", "value is one of a list", "match any of several values", "either this or that", "in a list of values", "cars that are petrol or diesel"],
 "filter-between": ["between two numbers", "between 2015 and 2020", "in a range", "greater than and less than", "from x to y"],
 "model-which": ["predict a category from numbers", "predict a number from numbers", "do I need regression or classification", "what type of problem is this"],
 "text-what-is-dtm": ["turn text into numbers", "convert text to numbers", "words as numbers", "bag of words", "rows are documents columns are words"],
 "text-countvectorizer": ["turn text into numbers", "convert text to numbers", "bag of words"],
 "load-options": ["semicolon separated file", "sep=';'", "pipe separated", "other delimiter", "european csv"],
 "def-feature-types": ["what is a feature", "feature vs variable vs column", "what is a target", "what is an attribute"],
 "missing-pct-rows": ["no value recorded", "percentage of cars with no mileage recorded", "share of incomplete rows"],
 "card-clean-str": ["capital letters in column values", "mixed case", "upper and lower case", "uppercase", "title case"],
 "plot-fixes": ["make the plot bigger", "rotate x axis labels", "labels overlap", "figure too small", "cut off labels"],
 "missing-fill-mean": ["df['x'] = df.fillna", "fillna on the whole dataframe", "fill one column only", "df[col] = df.fillna wrong", "assign fillna result to the column"],
}
def main():
    todo = dict(TAGS)
    for f in sorted(glob.glob("content/*.txt")):
        s = open(f).read()
        changed = False
        for eid, add in list(todo.items()):
            m = re.search(r"(?m)^=== " + re.escape(eid) + r" \|.*$", s)
            if not m:
                continue
            start = m.end()
            nxt = re.search(r"(?m)^=== ", s[start:])
            end = start + nxt.start() if nxt else len(s)
            block = s[start:end]
            tm = re.search(r"(?m)^tags:(.*)$", block)
            if not tm:
                print("no tags line in", eid); del todo[eid]; continue
            have = [t.strip().lower() for t in tm.group(1).split(",")]
            new = [a for a in add if a.lower() not in have]
            if new:
                block = block[:tm.end()] + ", " + ", ".join(new) + block[tm.end():]
                s = s[:start] + block + s[end:]
                changed = True
            del todo[eid]
        if changed:
            open(f, "w").write(s)
    for k in todo: print("not found:", k)
main()
