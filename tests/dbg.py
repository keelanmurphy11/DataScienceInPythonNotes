import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto("file://" + sys.argv[1]); pg.wait_for_timeout(400)
    for q in sys.argv[2:]:
        r = pg.evaluate("q => { const s = window.__search(q); return {terms: s.terms, fz: s.fuzzyNote, top: s.list.slice(0,8).map(r => [r.e.id, Math.round(r.s*10)/10, r.m])}; }", q)
        print(q, "->", r["terms"], r["fz"])
        for t in r["top"]: print("   ", t)
    b.close()
