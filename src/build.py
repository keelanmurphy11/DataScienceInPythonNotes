import re, html, sys, pathlib
import markdown

HERE = pathlib.Path(__file__).parent
md = (HERE.parent / "notes.md").read_text(encoding="utf-8")

# drop the H1 title and the date/mention byline (the page has its own header)
lines = md.split("\n")
assert lines[0].startswith("# ")
lines = lines[1:]
while lines and (not lines[0].strip() or "@" in lines[0] and "Dec" in lines[0]):
    lines.pop(0)
md = "\n".join(lines)

body = markdown.markdown(
    md,
    extensions=["tables", "fenced_code", "codehilite"],
    extension_configs={"codehilite": {"css_class": "hl", "guess_lang": False}},
)

body = body.replace("\n</code></pre>", "</code></pre>")

# ---- heading ids ----
used = set()
def slug(t):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    return s[:28].strip("-") or "x"
def mk_id(level, text):
    m = re.match(r"(\d+)\.(\d+)\s", text) if level == 3 else re.match(r"(\d+)\.\s", text)
    if m:
        base = "sec-" + "-".join(m.groups())
    else:
        base = ("start-" + slug(text)) if level == 3 else "start"
    i, cand = 2, base
    while cand in used:
        cand = f"{base}-{i}"; i += 1
    used.add(cand)
    return cand

def head_sub(m):
    level = int(m.group(1)); inner = m.group(2)
    text = html.unescape(re.sub(r"<[^>]+>", "", inner))
    return f'<h{level} id="{mk_id(level, text)}">{inner}</h{level}>'
body = re.sub(r"<h([23])>(.*?)</h\1>", head_sub, body, flags=re.S)
ids = set(used)

# ---- wrap tables ----
body = body.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")

# ---- auto-link section references ----
def id_for(num):
    return "sec-" + num.replace(".", "-")
def link_num(m):
    num = m.group(0)
    i = id_for(num)
    return f'<a href="#{i}">{num}</a>' if i in ids else num
NUM = r"\d{1,2}(?:\.\d{1,2})?"
def link_sections(text):
    def sub(m):
        return m.group(1) + re.sub(NUM, link_num, m.group(2))
    return re.sub(r"(Sections?\s+)(" + NUM + r"(?:(?:,\s*|\s+and\s+|\s+to\s+|\s*[–-]\s*)" + NUM + r")*)", sub, text)

PROTECT = re.compile(r"(<pre.*?</pre>|<div class=\"hl\">.*?</div>|<code.*?</code>|<h[1-6].*?</h[1-6]>|<a .*?</a>|<[^>]+>)", re.S)
def process_text(htmlfrag, cell_mode=False):
    parts = PROTECT.split(htmlfrag)
    out = []
    for p in parts:
        if PROTECT.fullmatch(p) or not p:
            out.append(p); continue
        p = link_sections(p)
        if cell_mode:
            p = re.sub(r"(?<![\w.#-])" + NUM + r"(?![\w.-])", lambda m: link_num(m) if "<a" not in m.group(0) else m.group(0), p)
        out.append(p)
    return "".join(out)

# tables whose header contains "Look up": link bare numbers in their 2nd column
def table_sub(m):
    t = m.group(0)
    if "Look up" not in t.split("</thead>")[0]:
        return process_text(t)
    def row_sub(r):
        cells = re.findall(r"<td>.*?</td>|<td [^>]*>.*?</td>", r.group(0), flags=re.S)
        row = r.group(0)
        if len(cells) >= 2:
            row = row.replace(cells[1], re.sub(r"(<td[^>]*>)(.*?)(</td>)", lambda c: c.group(1) + process_text(c.group(2), True) + c.group(3), cells[1], flags=re.S), 1)
        return row
    head, _, rest = t.partition("</thead>")
    rest = re.sub(r"<tr>.*?</tr>", row_sub, rest, flags=re.S)
    return head + "</thead>" + rest
# link the first column of the "Sections at a glance" table to the sections
def glance(m):
    t = m.group(0)
    if "Open it when you need to" not in t: return t
    return re.sub(r"<td>(\d{1,2})\. (.*?)</td>", lambda c: f'<td><a href="#sec-{c.group(1)}">{c.group(1)}. {c.group(2)}</a></td>', t)
body = re.sub(r"<table>.*?</table>", glance, body, flags=re.S)
# apply table-aware linking first (so protected <a> are skipped later), then the rest of the document
body = re.sub(r"<table>.*?</table>", table_sub, body, flags=re.S)
body = process_text(body)

n_sections = len(re.findall(r'<h2 id="sec-', body))
n_code = body.count('<div class="hl">')

intro = f'''<div class="intro">
<h1>COMP30760 exam notes</h1>
<p>Data Science in Python, open-book practical exam. Search for a keyword or an error message, or start with the jump table to go from a question's wording to the recipe.</p>
<p class="meta">Updated 1 December 2026 &middot; {n_sections} sections &middot; {n_code} code recipes &middot; click any code in a table to copy it</p>
</div>'''
footer = '''<p class="foot">Unofficial student notes written from the lecture slides and lab notebooks. Spelling-fix dictionaries in the sample-exam section are examples: build yours from the real data. If a note disagrees with the lecture material or the exam instructions, the course material wins.</p>'''

ICON_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>'
ICON_THEME = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 4v16" /><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/></svg>'

page_body = f'''<header class="top">
<button id="menuBtn" class="iconbtn" type="button" aria-label="Open contents">{ICON_MENU}<span class="lbl">Contents</span></button>
<a class="brand" href="#start">COMP30760<span> <b>notes</b></span></a>
<div class="search" role="search">{ICON_SEARCH}<input id="q" type="search" placeholder="Search: rolling, crosstab, KeyError, 7.6" autocomplete="off" spellcheck="false" aria-label="Search the notes"><kbd>/</kbd></div>
<button id="themeBtn" class="iconbtn" type="button" aria-label="Switch light or dark theme">{ICON_THEME}</button>
</header>
<div id="results" class="results" hidden></div>
<div class="shell">
<nav id="toc" class="toc" aria-label="Contents"></nav>
<div id="scrim" class="scrim"></div>
<main class="main">
{intro}
<article id="doc" class="doc">
{body}
</article>
{footer}
</main>
</div>
<div id="toast" class="toast" role="status" aria-live="polite"></div>'''

css = (HERE / "style.css").read_text(encoding="utf-8")
js = (HERE / "app.js").read_text(encoding="utf-8")
FONTS = "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@500;600&display=swap"
TITLE = "COMP30760 Exam Notes"

# 2) standalone page for GitHub Pages or any static host
full = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Open-book exam notes for COMP30760 Data Science in Python: searchable recipes for pandas, plotting, modelling and text mining.">
<title>{TITLE}</title>
<link rel="stylesheet" href="{FONTS}">
<style>
{css}
</style>
</head>
<body>
{page_body}
<script>
{js}
</script>
</body>
</html>
'''
(HERE.parent / "index.html").write_text(full, encoding="utf-8")
print("built index.html:", n_sections, "sections,", n_code, "code blocks,", len(full), "bytes")
