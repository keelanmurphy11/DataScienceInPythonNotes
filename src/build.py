#!/usr/bin/env python3
"""Build the Data Science Notes site.

content/*.txt  ->  parse entries  ->  run every code block against the practice data
(so every output shown on the site is real)  ->  index.html (single file, no server needed).

Usage:  python src/build.py            (writes index.html, artifact.html, build_report.txt)
        python src/build.py --fast     (do not run code; reuse outputs cached in .cache/)
"""
import ast, base64, contextlib, hashlib, html, io, json, os, pathlib, re, shutil, sys, tempfile, traceback, warnings

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
CONTENT = ROOT / "content"
DATA = ROOT / "data"
CACHE = ROOT / ".cache"
FAST = "--fast" in sys.argv

from pygments import highlight
from pygments.lexers import PythonLexer, TextLexer
from pygments.formatters import HtmlFormatter

# ---------------------------------------------------------------- topics
SUB_ORDER = {
    "fullsol": ["Car sales task: all parts", "Counting", "Clean and prepare", "Groups and tables", "Plots", "Dates and time series",
                "Models", "Text", "Python and file formats",
                "Lab tasks: files and plain Python", "Lab tasks: tables and groups", "Lab tasks: plots", "Lab tasks: models",
                "Lab tasks: text", "Lab tasks: time series"],
    "time": ["Start here", "Dates basics", "The datetime module", "Formats and parsing", "Date parts and arithmetic", "Durations", "Time zones and calendars",
             "Selecting by date", "Grouping by time", "Resampling", "Rolling and changes", "Reading time series",
             "Analysis with dates", "Stationarity and exploring", "Prediction with dates", "Plotting time series", "Use cases"],
}

# The recipes a student reaches for most often (the sample-exam style tasks plus the core lecture operations).
# They get a small boost in the search ranking so that, when many entries match, the most likely answer comes first.
LIKELY = set("""
load-tsv load-url load-read-csv load-check load-options load-json-module load-xml-etree csv-module load-file-open load-excel
missing-pct-rows missing-drop missing-count missing-fill-mean missing-which-rows dup-exact dup-subset dtype-to-numeric dtype-astype dtype-check
card-what card-find card-clean-str card-mapping card-before-after out-iqr bin-cut scale-minmax scale-minmax-world enc-dummies new-age-at-sale str-ops
look-first select-columns select-loc-iloc filter-boolean filter-multiple filter-isin filter-retained sort-values sort-topn col-create col-conditional
rename-drop index-set-reset freq-table freq-topn series-basics access-single-value df-build
group-mean-by group-agg-named group-total-by-region group-multiple-keys group-reset-index group-object crosstab-basic crosstab-percent crosstab-plot
pivot-table merge-basic merge-join-types stats-basic
time-parse time-read-parse-dates time-set-index time-select-dates time-resample time-monthly-count time-monthly-by-category time-rolling time-rolling-plot
time-plot-multi time-dt-parts time-describe time-peak time-rainfall-lecture time-names-lecture time-stationary time-moving-average-lecture time-explore-questions
plot-line plot-bar plot-barh plot-hist plot-box plot-scatter plot-pie plot-labels plot-savefig plot-plt-line-scatter plot-plt-bar-pie plot-pandas-sales
plot-axes-options plot-bar-grouped plot-multi-lines plot-fixes plot-world-frequency
model-xy model-corr model-linear model-linear-multiple model-predict-new model-regression-metrics model-split model-knn model-tree model-accuracy
model-confusion model-cv model-pipeline model-overfit model-tips-regression model-startup-regression model-penguins-knn model-knn-by-hand model-eval-by-hand
text-countvectorizer text-what-is-dtm text-stopwords text-min-df text-ngrams text-tfidf text-similarity text-classify text-classify-pipeline
text-classify-new text-vocab-questions text-term-frequency-corpus text-challenges-jaguar
py-lists py-dicts py-loops py-functions py-fstrings py-strings py-slicing py-sets py-tuples py-percent-format
def-workflow def-four-vs def-abt def-feature-types def-supervised def-correlation-causation
""".split())

TOPICS = [
    ("start", "Basics and quick lookup", "Habits that prevent most mistakes, the setup cell, version differences, a quick lookup by task and an index of every topic."),
    ("fullsol", "Full solutions", "Complete, explained answers to whole questions: every part of the car-sales task, plus counting, grouping, cleaning, plotting, time series, modelling, text and Python questions. Search Full solution, or Full solution: count."),
    ("py", "Python basics", "Variables, strings, lists, dictionaries, loops, functions and files. Lecture 1."),
    ("load", "Load, save and file formats", "CSV and TSV, JSON, XML, pickle, downloading files. Lecture 3."),
    ("look", "Look at, select and filter data", "Inspect a DataFrame, pick columns and rows, filter, sort, add columns, summary statistics. Lectures 5 and 6."),
    ("prep", "Clean and prepare data", "Missing values, duplicates, data types, irregular categories, outliers, binning, scaling, encoding. Lecture 4."),
    ("group", "Count, group and combine", "value_counts, groupby, crosstab, pivot tables, merge and concat. Lectures 5 and 6."),
    ("time", "Dates and time series", "Date types and formats, parsing, the .dt accessor, the plain Python datetime module, durations (minutes between two times), offsets, time zones, resample, rolling and cumulative values, gaps, seasonality and plotting. Lecture 11."),
    ("plot", "Plotting", "Choose the chart, draw it, label it, read it. Lecture 7."),
    ("model", "Modelling and evaluation", "Correlation, regression, KNN, decision trees, train/test, metrics, cross-validation. Lectures 8 and 9."),
    ("text", "Text mining", "Tokens, document-term matrix, TF-IDF, similarity, text classification. Lecture 10."),
    ("concepts", "Data science concepts", "Definitions and short-answer material. Lecture 2."),
    ("err", "Errors and warnings", "Look up an error message: what it means and how to fix it."),
    ("worked", "Worked practice questions", "Practice questions with complete worked answers and real output, including two multi-task projects."),
]
TOPIC_IDS = [t[0] for t in TOPICS]

# ---------------------------------------------------------------- parsing
KEYS = {"topic", "sub", "data", "tags", "ask", "err", "plain", "note", "mistake", "see", "trouble", "level", "step", "kind", "chain"}


def parse_file(path):
    entries, cur, items, buf, fence = [], None, None, None, None
    lines = path.read_text(encoding="utf-8").split("\n")
    i = 0
    key = None

    def finish():
        nonlocal cur
        if cur is not None:
            entries.append(cur)
        cur = None

    while i < len(lines):
        ln = lines[i]
        if fence is not None:
            if ln.strip() == "```":
                cur["items"].append(("code", "\n".join(buf), fence))
                fence = None
                buf = None
            else:
                buf.append(ln)
            i += 1
            continue
        if ln.startswith("=== "):
            finish()
            m = re.match(r"=== ([a-z0-9-]+) \| (.+)$", ln)
            if not m:
                raise SystemExit(f"{path.name}:{i+1}: bad entry header: {ln}")
            cur = {"id": m.group(1), "title": m.group(2).strip(), "items": [], "f": {}, "file": path.name, "line": i + 1}
            key = None
            i += 1
            continue
        if cur is None:
            i += 1
            continue
        if ln.startswith("```"):
            fence = ln[3:].strip()
            buf = []
            key = None
            i += 1
            continue
        m = re.match(r"([a-z]+):\s?(.*)$", ln)
        if m and m.group(1) in KEYS and not ln.startswith(" "):
            key = m.group(1)
            val = m.group(2)
            if key == "step":
                cur["items"].append(("step", val, ""))
                cur["_laststep"] = True
            else:
                cur["f"].setdefault(key, []).append(val)
            i += 1
            continue
        if key and ln.strip() != "":  # continuation: any non-blank line (indented or not) belongs to the open field
            text = ln[2:] if ln.startswith("  ") else ln
            if key == "step":
                it = cur["items"][-1]
                cur["items"][-1] = ("step", it[1] + "\n" + text, "")
            else:
                cur["f"][key][-1] += "\n" + text
            i += 1
            continue
        if ln.strip() == "":
            key = None
        i += 1
    finish()
    if fence is not None:
        raise SystemExit(f"{path.name}: unclosed code fence")
    return entries


# ---------------------------------------------------------------- inline formatting
LINKS_SEEN = []


def fmt(s):
    """Tiny inline markdown: `code`, **bold**, [[id]] / [[id|label]], newlines, '- ' lists."""
    if not s:
        return ""
    blocks, cur_list, para = [], None, []

    def flush_para():
        nonlocal para
        if para:
            blocks.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []

    for ln in s.split("\n"):
        if ln.startswith("- "):
            flush_para()
            if cur_list is None:
                cur_list = []
                blocks.append(cur_list)
            cur_list.append(inline(ln[2:]))
        else:
            if cur_list is not None:
                cur_list = None
            if ln.strip() == "":
                flush_para()
            else:
                para.append(ln.strip())
    flush_para()
    out = []
    for b in blocks:
        if isinstance(b, list):
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in b) + "</ul>")
        else:
            out.append(b)
    return "".join(out)


def inline(s):
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return f"\x00{len(codes)-1}\x00"

    s = re.sub(r"`([^`]+)`", keep, s)
    s = html.escape(s, quote=False)

    def link(m):
        target, _, label = m.group(1).partition("|")
        LINKS_SEEN.append(target)
        return f'<a class="xref" href="#/e/{target}" data-ref="{target}">{label or "@@" + target + "@@"}</a>'

    s = re.sub(r"\[\[([^\]]+)\]\]", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: "<code>" + html.escape(codes[int(m.group(1))], quote=False) + "</code>", s)
    return s


def strip_md(s):
    s = re.sub(r"\[\[([^\]|]+)\|?([^\]]*)\]\]", lambda m: m.group(2) or m.group(1), s)
    return s.replace("`", "").replace("**", "")


# ---------------------------------------------------------------- code execution
FIXTURE_FILES = {
    "cars.tsv": "cars_practice.tsv",
    "cars_sample.tsv": "cars_sample.tsv",
    "cars_clean.tsv": "cars_clean.tsv",
    "reviews.csv": "reviews_practice.csv",
    "orders.csv": "orders_practice.csv",
    "stock_alpha.csv": "stock_alpha.csv",
    "stock_beta.csv": "stock_beta.csv",
    "world_data.csv": "world_data.csv",
    "penguins.csv": "penguins.csv",
    "tips.csv": "tips.csv",
    "startup.csv": "startup.csv",
    "names.csv": "names.csv",
    "rainfall.csv": "rainfall.csv",
    "births.csv": "births.csv",
    "airline.csv": "airline.csv",
    "scooter_trips.csv": "scooter_trips.csv",     # start and end times of trips (src/make_trip_data.py), used by the duration entries
    # stand-ins for the lab files (src/make_lab_data.py): same names and columns as the lab files, plausible but not identical numbers
    "europe.json": "lab_europe.json",
    "contacts.xml": "lab_contacts.xml",
    "restaurants.csv": "lab_restaurants.csv",
    "olympics2024.csv": "lab_olympics2024.csv",
    "triathlon.csv": "lab_triathlon.csv",
    "triathlon_clean.csv": "lab_triathlon_clean.csv",
    "happiness2024.csv": "lab_happiness2024.csv",
    "music.csv": "lab_music.csv",
    "social-media.tsv": "lab_social_media.tsv",
    "stock-meta.csv": "lab_stock_meta.csv",
    "stock-amazon.csv": "lab_stock_amazon.csv",
}
# data: <kind> in a content file loads df from one of these files (read_csv, no parsing)
FILE_KINDS = {"world": "world_data.csv", "penguins": "penguins.csv", "tips": "tips.csv", "startup": "startup.csv",
              "names": "names.csv", "rain": "rainfall.csv", "births": "births.csv", "airline": "airline.csv"}
URL_MAP = {"http://mlg.ucd.ie/modules/python/sample/cars.tsv": "cars_sample.tsv",
           "https://mlg.ucd.ie/modules/python/sample/cars.tsv": "cars_sample.tsv"}
for _n in ("europe.json", "contacts.xml", "triathlon.csv", "triathlon_clean.csv", "happiness2024.csv"):    # lab files (stand-in copies)
    for _scheme in ("http", "https"):
        URL_MAP[f"{_scheme}://mlg.ucd.ie/modules/python/{_n}"] = _n
_mods = {}


def mods():
    if not _mods:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np
        import pandas as pd
        pd.set_option("display.width", 104)
        pd.set_option("display.max_columns", 12)
        pd.set_option("display.max_rows", 20)
        pd.set_option("display.max_colwidth", 60)
        plt.rcParams.update({"figure.figsize": (6.2, 3.5), "figure.dpi": 80, "axes.grid": False, "font.size": 9})
        # the course data lives at a web address that cannot be reached when the site is built: code that reads it
        # runs on the stand-in copy with the same columns (see src/make_sample_cars.py)
        orig = pd.read_csv

        def read_csv(path=None, *a, **k):
            if isinstance(path, str) and path in URL_MAP:
                path = URL_MAP[path]
            return orig(path, *a, **k)
        pd.read_csv = read_csv
        # urllib.request.urlopen on a course URL reads the stand-in copy instead (lab 1 downloads a JSON and an XML file)
        import urllib.request as _ur
        _orig_urlopen = _ur.urlopen

        def urlopen(url, *a, **k):
            if isinstance(url, str) and url in URL_MAP:
                return io.BytesIO(open(URL_MAP[url], "rb").read())
            return _orig_urlopen(url, *a, **k)
        _ur.urlopen = urlopen
        _mods.update(pd=pd, np=np, plt=plt)
    return _mods


def make_ns(kind):
    m = mods()
    pd, np, plt = m["pd"], m["np"], m["plt"]
    ns = {"pd": pd, "np": np, "plt": plt, "__name__": "__main__"}
    pd.reset_option("display.float_format")   # an entry that sets display.float_format must not change the next entry's output
    if kind == "raw":
        ns["df"] = pd.read_csv("cars.tsv", sep="\t")
    elif kind == "clean":
        ns["df"] = pd.read_csv("cars_clean.tsv", sep="\t")
    elif kind == "cleandt":
        d = pd.read_csv("cars_clean.tsv", sep="\t")
        d["date"] = pd.to_datetime(d["date"])
        ns["df"] = d
    elif kind == "text":
        ns["df"] = pd.read_csv("reviews.csv")
    elif kind == "orders":
        ns["df"] = pd.read_csv("orders.csv")
    elif kind == "stocks":
        ns["alpha"] = pd.read_csv("stock_alpha.csv")
        ns["beta"] = pd.read_csv("stock_beta.csv")
    elif kind in FILE_KINDS:
        ns["df"] = pd.read_csv(FILE_KINDS[kind])
    elif kind == "none":
        pass
    else:
        raise SystemExit("unknown data fixture: " + kind)
    return ns


def figs_to_webp():
    from PIL import Image
    plt = mods()["plt"]
    out = []
    for n in plt.get_fignums():
        fig = plt.figure(n)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", bbox_inches="tight", dpi=80)
        buf.seek(0)
        im = Image.open(buf).convert("RGB")
        wb = io.BytesIO()
        im.save(wb, format="WEBP", quality=80, method=6)
        out.append("data:image/webp;base64," + base64.b64encode(wb.getvalue()).decode())
    plt.close("all")
    return out


def run_block(code, ns, opts):
    """Run one code block. Returns dict(out=str, err=bool, figs=[...], warns=[...])."""
    res = {"out": "", "err": False, "figs": [], "warns": []}
    # IPython magics (%matplotlib inline) are valid in Jupyter but not in plain Python
    code = "\n".join("pass" if l.lstrip().startswith("%") else l for l in code.split("\n"))
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        if "raises" in opts:            # a deliberate syntax error: show the real message
            res["err"] = True
            res["out"] = f"SyntaxError: {e.msg}"
            return res
        raise
    last = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last = ast.Expression(tree.body.pop().value)
    buf = io.StringIO()
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(tree, "<entry>", "exec"), ns)
                if last is not None:
                    val = eval(compile(last, "<entry>", "eval"), ns)
                    if val is not None and not type(val).__module__.startswith("matplotlib") and not (
                        isinstance(val, (list, tuple)) and val and type(val[0]).__module__.startswith("matplotlib")
                    ):
                        print(repr(val))
        except Exception as e:
            if "raises" not in opts:
                res["fatal"] = "".join(traceback.format_exception_only(type(e), e)).strip()
            res["err"] = True
            buf.write(f"{type(e).__name__}: {e}\n")
        else:
            if "raises" in opts:
                res["fatal"] = "block was expected to raise but did not"
        res["warns"] = [f"{x.category.__name__}: {x.message}" for x in w if x.category is not ResourceWarning]
    out = buf.getvalue().rstrip("\n")
    if "warn" in opts:
        for x in res["warns"]:
            out += ("\n" if out else "") + x
    lines = out.split("\n") if out else []
    if len(lines) > 26:
        lines = lines[:22] + ["..."]
    res["out"] = "\n".join(l if len(l) < 130 else l[:127] + "..." for l in lines)
    if "noplot" not in opts:
        res["figs"] = figs_to_webp()
    else:
        mods()["plt"].close("all")
    return res


import atexit
CHAINS = {}   # chain id -> dict(ns=..., work=Path): entries of one chain share a namespace and a working folder
atexit.register(lambda: [shutil.rmtree(c['work'], ignore_errors=True) for c in CHAINS.values()])
ALL_DATA = ["cars_sample.tsv", "cars_clean.tsv", "cars_practice.tsv", "orders_practice.csv", "reviews_practice.csv", "stock_alpha.csv", "stock_beta.csv",
            "world_data.csv", "penguins.csv", "tips.csv", "startup.csv", "names.csv", "rainfall.csv", "births.csv", "airline.csv"]


def new_workdir():
    """work/nb is the working directory (short fixture names + the original names); work/data mirrors the practice pack."""
    work = pathlib.Path(tempfile.mkdtemp(prefix="ds_"))
    (work / "nb").mkdir()
    (work / "data").mkdir()
    for dst, src in FIXTURE_FILES.items():
        shutil.copy(DATA / src, work / "nb" / dst)
    for name in ALL_DATA:
        shutil.copy(DATA / name, work / "nb" / name)
        shutil.copy(DATA / name, work / "data" / name)
    return work


def run_entry(e, report):
    chain = (e["f"].get("chain") or [""])[0].strip()
    sig = hashlib.sha1(json.dumps([e["f"].get("data", ["none"]), e["items"]]).encode()).hexdigest()
    cache_f = CACHE / f"{e['id']}.json"
    if FAST and not chain and cache_f.exists():
        c = json.loads(cache_f.read_text())
        if c.get("sig") == sig:
            return c["results"]
    kind = (e["f"].get("data") or ["none"])[0].strip()
    if chain:
        if chain not in CHAINS:
            CHAINS[chain] = dict(work=new_workdir(), ns=None)
        work = CHAINS[chain]["work"]
    else:
        work = new_workdir()
    old = os.getcwd()
    os.chdir(work / "nb")
    results = []
    try:
        if chain:
            if CHAINS[chain]["ns"] is None:
                CHAINS[chain]["ns"] = make_ns(kind)
            ns = CHAINS[chain]["ns"]
        else:
            ns = make_ns(kind)
        for it in e["items"]:
            if it[0] != "code":
                results.append(None)
                continue
            opts = it[2].split()
            lang = opts[0] if opts else "python"
            if lang != "python" or "noexec" in opts:
                results.append(None)
                continue
            r = run_block(it[1], ns, opts)
            if r.get("fatal"):
                report.append(f"FAIL {e['id']} (line {e['line']}): {r['fatal']}\n    code: {it[1][:200]!r}")
            elif r["warns"] and "warn" not in opts:
                report.append(f"WARN {e['id']}: {r['warns'][0][:160]}")
            results.append(r)
    finally:
        os.chdir(old)
        if not chain:
            shutil.rmtree(work, ignore_errors=True)
    CACHE.mkdir(exist_ok=True)
    cache_f.write_text(json.dumps({"sig": sig, "results": results}))
    return results


# ---------------------------------------------------------------- rendering
FMT = HtmlFormatter(nowrap=True, classprefix="t-")


def code_html(src):
    return highlight(src.rstrip("\n"), PythonLexer(), FMT).rstrip("\n")


def render_code_block(src, opts, r):
    lang = opts[0] if opts else "python"
    if lang == "text":
        h = f'<div class="cb"><pre><code>{html.escape(src)}</code></pre></div>'
        return h, h
    show = "hidden" not in opts
    parts = []
    if show:
        parts.append(f'<div class="cb"><button class="copy" type="button" aria-label="Copy code">Copy</button><pre><code>{code_html(src)}</code></pre></div>')
    if r and "quiet" not in opts:
        if r["out"]:
            cls = "out err" if r["err"] else "out"
            lab = "Error you will see" if r["err"] else "Output"
            parts.append(f'<div class="{cls}"><span class="olab">{lab}</span><pre>{html.escape(r["out"])}</pre></div>')
        for f in r["figs"]:
            parts.append(f'<div class="fig"><span class="olab">Plot you will see</span><img alt="Example plot produced by the code above" loading="lazy" src="{f}"></div>')
    return "".join(parts), (parts[0] if show else "")


def extract_funcs(code_blocks):
    names = set()
    for src in code_blocks:
        for m in re.finditer(r"\.([A-Za-z_][A-Za-z0-9_]*)", src):
            names.add(m.group(1))
        for m in re.finditer(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*\(", src):
            names.add(m.group(1))
        for m in re.finditer(r"\b(?:from|import)\s+([A-Za-z_][A-Za-z0-9_.]*)", src):
            names.add(m.group(1).split(".")[-1])
    names -= {"print", "len", "df", "pd", "np", "plt", "str", "int", "float", "list", "set", "dict", "range", "type"}
    return sorted(n for n in names if len(n) > 1)


def build_entry(e, report):
    f = e["f"]
    one = lambda k, d="": (f.get(k) or [d])[0].strip()
    topic = one("topic")
    if topic not in TOPIC_IDS:
        raise SystemExit(f"{e['file']}:{e['line']} {e['id']}: bad topic {topic!r}")
    results = run_entry(e, report)
    body = []
    first_snip = ""
    codes = []
    pending_step = ""
    n_code = 0
    for it, r in zip(e["items"], results):
        if it[0] == "step":
            pending_step = it[1]
            continue
        src, fence = it[1], it[2]
        opts = fence.split()
        h, snip = render_code_block(src, opts, r)
        if pending_step:
            body.append(f'<div class="step">{inline(pending_step)}</div>')
            pending_step = ""
        body.append(h)
        if "hidden" not in opts and (opts[:1] or ["python"])[0] == "python":
            codes.append(src)
            n_code += 1
            if not first_snip:
                first_snip = snip
                if r and r["out"] and "quiet" not in opts:
                    first_snip += f'<div class="{"out err" if r["err"] else "out"}"><pre>{html.escape(r["out"][:600])}</pre></div>'
                for fg in (r["figs"] if r else [])[:1]:
                    first_snip += f'<div class="fig"><img alt="" loading="lazy" src="{fg}"></div>'
    sections = []
    if f.get("plain"):
        sections.append('<div class="plain"><span class="lab">In plain English</span>' + fmt("\n\n".join(f["plain"])) + "</div>")
    sections.append('<div class="code-area">' + "".join(body) + "</div>")
    if f.get("note"):
        sections.append('<div class="notes"><span class="lab">Good to know</span><ul>' + "".join(f"<li>{inline(n.replace(chr(10), ' '))}</li>" for n in f["note"]) + "</ul></div>")
    if f.get("mistake"):
        rows = []
        for mk in f["mistake"]:
            bad, _, good = mk.partition(" -> ")
            rows.append(f"<tr><td>{inline(bad.strip())}</td><td>{inline(good.strip())}</td></tr>")
        sections.append('<div class="mistakes"><span class="lab">Common mistakes</span><table><thead><tr><th>If you wrote or saw</th><th>Do this instead</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table></div>")
    see = [s.strip() for x in f.get("see", []) for s in x.split(",") if s.strip()]
    for s in see:
        LINKS_SEEN.append(s)
    tags = [t.strip() for x in f.get("tags", []) for t in x.split(",") if t.strip()]
    asks = [p.strip() for x in f.get("ask", []) for p in x.split(";") if p.strip()]
    err = [p.strip() for x in f.get("err", []) for p in x.split(";") if p.strip()]
    plain_txt = strip_md(" ".join(f.get("plain", [])))
    extra = strip_md(" ".join(f.get("note", []) + [m.replace(" -> ", " ") for m in f.get("mistake", [])] + [it[1] for it in e["items"] if it[0] == "step"]))
    return {
        "id": e["id"], "t": e["title"], "tp": topic, "sub": one("sub"),
        "tags": tags, "ex": asks, "er": err, "pl": plain_txt, "xt": extra,
        "fn": extract_funcs(codes), "tr": one("trouble") == "yes", "lv": one("level"),
        "see": see, "html": "".join(sections), "snip": first_snip, "nc": n_code,
        "kind": one("kind", "entry"), "pr": 1 if e["id"] in LIKELY else 0,
    }


# ---------------------------------------------------------------- synonyms (single words; phrases live in tags)
SYN = [
    "average mean avg",
    "median middle",
    "remove drop delete exclude discard omit eliminate",
    "missing null nan na blank empty isna isnull notna dropna fillna nulls",
    "duplicate duplicates dupe dupes repeated copies redundant",
    "plot chart graph figure visual visualise visualize draw diagram",
    "percent percentage proportion share fraction ratio pct",
    "group groupby aggregate summarise summarize breakdown",
    "count tally frequency frequencies occurrences",
    "unique distinct nunique",
    "sort order rank arrange",
    "top largest highest biggest max maximum most best",
    "bottom smallest lowest min minimum least worst",
    "column feature variable field col",
    "row record observation case",
    "table dataframe frame",
    "text string",
    "number numeric integer int float decimal",
    "date datetime timestamp",
    "month monthly",
    "year yearly annual annually",
    "week weekly",
    "day daily",
    "convert cast change transform",
    "combine join merge concatenate concat append stack",
    "filter select subset restrict keep",
    "fix correct clean tidy repair standardise standardize normalise normalize",
    "typo typos misspelling misspellings misspelled spelling mistakes irregular inconsistent variants variant",
    "cardinality categories category categorical levels",
    "outlier outliers extreme anomaly anomalies unusual",
    "bin binning bucket buckets discretise discretize band bands cut",
    "scale scaling standardise minmax zscore",
    "encode encoding dummy dummies onehot",
    "correlation correlate relationship association related",
    "predict prediction forecast",
    "classify classification classifier",
    "accuracy score",
    "rolling moving window smoothing smooth",
    "resample resampling downsample",
    "lag shift previous prior",
    "difference diff delta",
    "cumulative cumsum running",
    "save export write dump",
    "load import read open",
    "download fetch retrieve",
    "separator sep delimiter",
    "error exception traceback bug crash fail failed",
    "warning warn",
    "capital capitals uppercase lowercase upper lower case letters",
    "bigger larger size figsize resize wider taller big small",
    "unrecorded absent gaps incomplete",
    "semicolon comma pipe tab delimiter separator separated",
    "between range within",
    "age old years elderly",
    "guess guessing random chance baseline majority dummy",
    "mistake mistakes misclassified misclassification wrong incorrect",
    "folder directory path location cwd",
    "spend time minutes budget schedule",
    "unusual weird strange odd",
    "chatgpt gpt ai llm copilot",
    "word words token tokens tokenise tokenize",
    "similar similarity cosine",
    "document doc",
    "tree decision",
    "neighbour neighbor knn",
    "rename relabel",
    "split separate",
    "strip trim whitespace spaces",
    "lowercase lower casing",
    "negative below",
    "range between",
    "highest idxmax argmax",
    "lowest idxmin argmin",
    "index label",
    "list array",
    "dictionary dict mapping map replace",
    "loop iterate for",
    "function def define",
    "install pip module package library",
    "legend key",
    "axis axes",
    "title heading",
    "label caption",
    "overfit overfitting memorise memorize",
    "baseline benchmark majority",
    "confusion matrix",
    "metric metrics evaluation evaluate",
    "random seed reproducible reproducibility",
    "csv tsv",
    "nested hierarchical",
    "int64 integer",
    "object str string",
    "heading headings header headers",
    "many count tally",
    "repeat repeatedly loop iterate times",
    "extract obtain pull grab retrieve",
    "letters characters chars",
    "impossible unrealistic absurd",
]

TEMPLATE = (ROOT / "src" / "template.html").read_text(encoding="utf-8") if (ROOT / "src" / "template.html").exists() else None


AKA_DIR = CONTENT / "aka"
STRICT_AKA = True


def load_aka(report, idset):
    """content/aka/*.txt : one line per entry, `id: phrase; phrase; ...` (plain-language ways to look it up)."""
    aka = {}
    if not AKA_DIR.exists():
        return aka
    for p in sorted(AKA_DIR.glob("*.txt")):
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" not in line:
                report.append(f"BROKEN AKA line {p.name}:{n} (no colon)")
                continue
            eid, _, rest = line.partition(":")
            eid = eid.strip()
            if eid not in idset:
                report.append(f"BROKEN AKA -> {eid} ({p.name}:{n})")
                continue
            phrases = [x.strip() for x in rest.split(";") if x.strip()]
            aka.setdefault(eid, []).extend(phrases)
    return aka


SIMPLE_TAG = re.compile(r"[A-Za-z0-9'%+-]+( [A-Za-z0-9'%+-]+)*")


def make_kw(b, aka_list, limit=8):
    seen, out = set(), []
    def add(x):
        k = x.lower().strip()
        if k and k not in seen and k != b["t"].lower():
            seen.add(k); out.append(x.strip())
    for a in aka_list:
        add(a)
    n_aka = len(out)
    for t in b["tags"]:
        if len(out) >= max(limit, n_aka):
            break
        if len(t) <= 38 and SIMPLE_TAG.fullmatch(t):
            add(t)
    return out, n_aka


def main():
    report = []
    entries = []
    for p in sorted(CONTENT.glob("[0-9]*.txt")):
        entries += parse_file(p)
    ids = [e["id"] for e in entries]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise SystemExit(f"duplicate ids: {sorted(dup)}")
    built = []
    for n, e in enumerate(entries):
        built.append(build_entry(e, report))
        if (n + 1) % 25 == 0:
            print(f"  ran {n+1}/{len(entries)}", flush=True)
    idset = set(ids)
    aka = load_aka(report, idset)
    for b in built:
        akas = aka.get(b["id"], [])
        have = {t.lower() for t in akas}
        b["ak"] = akas
        b["tags"] = [t for t in b["tags"] if t.lower() not in have]
        b["kw"], b["na"] = make_kw(b, akas)
        if not akas:
            report.append(f"NO AKA -> {b['id']}") if STRICT_AKA else None
    for l in sorted(LIKELY - idset):
        report.append(f"BROKEN LIKELY -> {l}")
    for t in LINKS_SEEN:
        if t not in idset:
            report.append(f"BROKEN LINK -> {t}")
    title_of = {b["id"]: b["t"] for b in built}
    for b in built:
        b["html"] = re.sub(r"@@([a-z0-9-]+)@@", lambda m: html.escape(title_of.get(m.group(1), m.group(1))), b["html"])
    # order: by topic order, then file order (already)
    order = {t: i for i, t in enumerate(TOPIC_IDS)}
    sub_rank = {}
    for b in built:   # sub-sections keep the order of SUB_ORDER, otherwise the order they first appear in
        lst = SUB_ORDER.get(b["tp"], [])
        seen = sub_rank.setdefault(b["tp"], {s: i for i, s in enumerate(lst)})
        if b["sub"] not in seen:
            seen[b["sub"]] = len(seen)
    built.sort(key=lambda b: (order[b["tp"]], sub_rank[b["tp"]][b["sub"]]))
    counts = {t[0]: sum(1 for b in built if b["tp"] == t[0]) for t in TOPICS}
    home = {}
    hp = CONTENT / "_home.json"
    if hp.exists():
        home = json.loads(hp.read_text())
        for w in home.get("jobs", []):
            if w[1] not in idset:
                report.append(f"BROKEN HOME LINK -> {w[1]}")
        for w in home.get("newbie", []):
            if w not in idset:
                report.append(f"BROKEN HOME LINK -> {w}")
    data = {
        "topics": [{"id": t[0], "name": t[1], "desc": t[2], "n": counts[t[0]]} for t in TOPICS],
        "entries": built, "syn": SYN, "home": home,
        "built": os.environ.get("BUILD_DATE", ""),
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    css = (HERE / "style.css").read_text(encoding="utf-8")
    css_code = HtmlFormatter(classprefix="t-").get_style_defs(".cb pre")
    js = (HERE / "app.js").read_text(encoding="utf-8")
    shell = (HERE / "shell.html").read_text(encoding="utf-8")
    n_total = len(built)
    shell = shell.replace("@@N@@", str(n_total))
    full = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Search-first notes for data science in Python: pandas, plotting, time series, modelling, text mining and error messages, with real examples and output.">
<title>Data Science Notes</title>
<style>
{css}
</style>
</head>
<body>
{shell}
<script id="data" type="application/json">{blob}</script>
<script>
{js}
</script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(full, encoding="utf-8")
    frag = f"""<title>Data Science Notes</title>
<style>
{css}
</style>
{shell}
<script id="data" type="application/json">{blob}</script>
<script>
{js}
</script>
"""
    (ROOT / "artifact.html").write_text(frag, encoding="utf-8")
    (ROOT / "build_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"built {n_total} entries, {len(full)//1024} KB; {sum(1 for r in report if r.startswith('FAIL'))} failures, {sum(1 for r in report if r.startswith('WARN'))} warnings, {sum(1 for r in report if r.startswith('BROKEN'))} broken links")
    for r in report[:40]:
        print("  ", r)


if __name__ == "__main__":
    main()
