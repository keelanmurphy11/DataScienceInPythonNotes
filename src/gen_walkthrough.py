#!/usr/bin/env python3
"""Turn the practice-pack solution notebooks into walkthrough entries (content/97_walk.txt).

Each exercise becomes one entry. Entries of the same notebook share a 'chain' so they run in order in one
namespace (the same way the notebook does), which means every output on the site is real.
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SOL = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "practice" / "solutions"
OUT = ROOT / "content" / "97_walk.txt"

SETS = {
    "01_data_prep": (1, "Data preparation", "prep"),
    "02_explore_features": (2, "Feature exploration", "group"),
    "03_plotting": (3, "Plotting", "plot"),
    "04_time_series": (4, "Time series analysis", "time"),
    "05_mock_A": (5, "Worked project A: car sales", ""),
    "06_regression_classification": (6, "Regression and classification", "model"),
    "07_text_mining": (7, "Text mining", "text"),
    "08_mock_B": (8, "Worked project B: food delivery orders", ""),
    "09_tier4_skim": (9, "Data formats and concepts", "load"),
}


def cells(name):
    nb = json.loads((SOL / f"{name}.ipynb").read_text())
    return [(c["cell_type"], "".join(c["source"])) for c in nb["cells"]]


def clean_md(text):
    """Markdown cell -> (flat paragraph text for a DSL field, [fenced code blocks])"""
    blocks = []

    def grab(m):
        blocks.append(m.group(2).strip("\n"))
        return ""

    text = re.sub(r"```(\w*)\n(.*?)```", grab, text, flags=re.S)
    out = []
    for ln in text.split("\n"):
        ln = ln.rstrip()
        if not ln.strip():
            continue
        ln = re.sub(r"^#+\s*", "", ln)
        if re.match(r"^\s*([-*]|\d+\.)\s+", ln):
            out.append("- " + re.sub(r"^\s*([-*]|\d+\.)\s+", "", ln))
        else:
            if out and not out[-1].startswith("- "):
                out[-1] += " " + ln.strip()
            else:
                out.append(ln.strip())
    return "\n".join(out), blocks


def plain_text(s):
    s = re.sub(r"[`*]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def summary(question, n=100):
    sents = re.split(r"(?<=[.?!])\s", plain_text(question))
    out = sents[0]
    k = 1
    while len(out) < 40 and k < len(sents) and k < 2:   # a short first sentence is only a label ("Stretch.", "JSON.")
        out += " " + sents[k]
        k += 1
    out = out.rstrip(".")
    return out if len(out) <= n else out[: n - 1].rsplit(" ", 1)[0] + "..."


def esc_entry_field(text):
    # a DSL field cannot start a line with a lowercase "word:" that is also a key; guard by a leading space-free tweak
    return re.sub(r"(?m)^(topic|sub|data|tags|exam|ask|err|plain|note|mistake|md|see|trouble|level|step|kind|chain):", lambda m: m.group(1) + " :", text)


def fence(code, lang="python", opts=""):
    return f"```{lang}{(' ' + opts) if opts else ''}\n{code.rstrip()}\n```"


entries = []


def add(eid, title, set_no, set_title, chain, tags, plain="", code_items=(), md="", see="", exam=""):
    lines = [f"=== {eid} | {title}", "topic: worked", f"sub: Practice Set {set_no}: {set_title}" if set_no else "sub: Worked projects",
             "data: none", f"chain: {chain}", "kind: walkthrough", f"tags: {tags}"]
    if exam:
        lines.append(f"ask: {exam}")
    if plain:
        lines.append("plain: " + esc_entry_field(plain))
    for it in code_items:
        if it[0] == "step":
            lines.append("step: " + it[1].replace("\n", " "))
        else:
            lines.append(fence(it[1], it[2] if len(it) > 2 else "python", it[3] if len(it) > 3 else ""))
    if see:
        lines.append("see: " + see)
    entries.append("\n".join(lines) + "\n")


def exercise_notebook(name):
    set_no, title, topic = SETS[name]
    chain = f"set{set_no}"
    cs = cells(name)
    setup = None
    ex = None  # current exercise dict
    exercises = []
    for kind, src in cs:
        s = src.strip()
        if kind == "markdown":
            m = re.match(r"###\s*Exercise\s+(\d+)\s*\n+(.*)", s, flags=re.S)
            if m:
                ex = {"n": int(m.group(1)), "q": m.group(2).strip(), "code": [], "model": ""}
                exercises.append(ex)
            elif s.startswith("**Model answer**") and ex is not None:
                ex["model"] = s[len("**Model answer**"):].strip()
            continue
        if s.startswith("# CHECK"):
            continue
        if ex is None:
            setup = (setup + "\n" if setup else "") + s
        else:
            ex["code"].append(s)
    see_topic = {"prep": "clean-pipeline", "group": "group-mean-by", "plot": "plot-choose", "time": "time-resample",
                 "model": "model-overview", "text": "text-overview", "load": "load-formats-compare"}.get(topic, "start-quick-lookup")
    base_tags = f"practice set {set_no}, set {set_no}, session {set_no}, {title.lower()}, walkthrough, model answer, solution, practice exercise"
    add(f"walk-s{set_no}-setup", f"Set {set_no} set-up cell: imports and the data folder ({title})", set_no, title, chain,
        base_tags + ", imports, set up, first cell",
        plain=f"Run this first. Every exercise of **Practice Set {set_no}** ({title}) builds on the variables made in the exercises before it, exactly as in the notebook.",
        code_items=[("code", setup or "import pandas as pd", "python")], see=see_topic)
    for e in exercises:
        if re.search(r"Markdown conclusion|exam-style conclusion", e["q"]):
            continue      # answer-writing exercises are not syntax
        q, blocks = clean_md(e["q"])
        items = []
        for b in blocks:
            items.append(("code", b, "text"))
        for c in e["code"]:
            items.append(("code", c, "python"))
        md_text = ""
        if e["model"]:
            mt, _ = clean_md(e["model"])
            md_text = mt.replace("\n", " ")
        add(f"walk-s{set_no}-e{e['n']}", f"Set {set_no}, Exercise {e['n']}: {summary(q)}", set_no, title, chain,
            base_tags + f", exercise {e['n']}",
            plain=f"**Question (Practice Set {set_no}, Exercise {e['n']}).** {q}\n- This uses the variables from the earlier exercises of Set {set_no}, so run those cells first.",
            code_items=items, md=md_text, see=see_topic)


def mock_notebook(name):
    set_no, title, _ = SETS[name]
    chain = f"set{set_no}"
    cs = cells(name)
    letter = "A" if set_no == 5 else "B"
    setup = None
    tasks = []
    cur = None
    pending_step = ""
    for kind, src in cs:
        s = src.strip()
        if kind == "markdown":
            m = re.match(r"##\s*Task\s+(\d+):\s*(.*?)\n+(.*)", s, flags=re.S)
            if m:
                cur = {"n": int(m.group(1)), "title": m.group(2).strip(), "q": m.group(3).strip(), "steps": [], "md": ""}
                tasks.append(cur)
                pending_step = ""
                continue
            if s.startswith("### Reference solution") and cur is not None:
                pending_step = s.split("\n", 1)[1].strip() if "\n" in s else ""
                continue
            if s.startswith("**Task") and "explanation" in s.split("\n")[0][:40] and cur is not None:
                cur["md"] = re.sub(r"^\*\*Task \d+ explanation \(model answer\)\.\*\*\s*", "", s)
                continue
            continue
        if cur is None:
            setup = (setup + "\n" if setup else "") + s
        else:
            cur["steps"].append((plain_text(pending_step) or "Solution code", s))
            pending_step = ""
    add(f"walk-proj-{letter.lower()}-setup", f"Project {letter} set-up cell: imports", set_no, title, chain,
        f"project {letter}, worked project {letter}, practice set {set_no}, walkthrough, imports, set up, first cell",
        plain=f"Run this first: the imports used by every task of **Worked project {letter}**.", code_items=[("code", setup or "import pandas as pd", "python")],
        see="start-quick-lookup")
    for t in tasks:
        q, _ = clean_md(t["q"])
        items = []
        for label, code in t["steps"]:
            items.append(("step", label))
            items.append(("code", code, "python"))
        md_text = re.sub(r"\s+", " ", t["md"]).strip()
        add(f"walk-proj-{letter.lower()}-task{t['n']}", f"Project {letter}, Task {t['n']}: {t['title']} (full solution)", set_no, title, chain,
            f"project {letter}, worked project {letter}, task {t['n']}, practice set {set_no}, walkthrough, full solution, model answer, "
            + ("car sales project, cars.tsv" if letter == "A" else "food delivery orders, orders dataset"),
            plain=f"**Task {t['n']}: {t['title']}.** The question, then a complete worked solution you can adapt.\n{q}",
            code_items=items, md=md_text, see="start-quick-lookup")


if __name__ == "__main__":
    for name in SETS:
        if name.startswith(("05_", "08_")):
            mock_notebook(name)
        else:
            exercise_notebook(name)
    txt = "\n".join(entries)
    for a, b in [("(the synthetic stand-in; for the real exam use the URL)", "(the local copy; use the URL to load from the web)"),
                 (" (This is background only: it is not examined.)", " (Background only.)")]:
        txt = txt.replace(a, b)
    OUT.write_text(txt, encoding="utf-8")
    print("wrote", len(entries), "entries to", OUT)
