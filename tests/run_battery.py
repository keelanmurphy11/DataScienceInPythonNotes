"""Run one battery: python tests/run_battery.py battery10 [-v]   (needs playwright; opens index.html)"""
import sys, importlib, os
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
name = sys.argv[1]
Q = importlib.import_module(name).Q
root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto("file://" + root + "/index.html"); pg.wait_for_timeout(500)
    h1 = h3 = 0
    for q, ok in Q:
        res = pg.evaluate("q => window.__search(q).list.slice(0,10).map(r => r.e.id)", q)
        r = next((i for i, x in enumerate(res) if x in ok), None)
        h1 += r == 0; h3 += (r is not None and r < 3)
        if "-v" in sys.argv and (r is None or r >= 3): print("  MISS", repr(q), res[:4])
    print(f"{name}: n={len(Q)} top1={h1} ({h1/len(Q):.0%}) top3={h3} ({h3/len(Q):.0%})")
    b.close()
