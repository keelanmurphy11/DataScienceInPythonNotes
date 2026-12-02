(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var doc = $("#doc"), toc = $("#toc"), q = $("#q"), panel = $("#results"), toastEl = $("#toast");
  var root = document.documentElement;
  var headOffset = function () { return 56 + 16; };

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function reEsc(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  if (window.innerWidth < 560) q.setAttribute("placeholder", "Search notes");

  /* ---------- theme ---------- */
  try { var saved = localStorage.getItem("c30760-theme"); if (saved === "dark" || saved === "light") root.setAttribute("data-theme", saved); } catch (e) {}
  $("#themeBtn").addEventListener("click", function () {
    var cur = root.getAttribute("data-theme") || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    var next = cur === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("c30760-theme", next); } catch (e) {}
  });

  /* ---------- toast + copy ---------- */
  var toastT;
  function toast(msg) {
    toastEl.textContent = msg; toastEl.classList.add("on");
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove("on"); }, 1300);
  }
  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    var ok = false; try { ok = document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta); return ok;
  }
  function copyText(text, label) {
    var done = function (ok) { toast(ok ? (label || "Copied") : "Select the text and copy it"); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(fallbackCopy(text)); });
    } else { done(fallbackCopy(text)); }
  }
  Array.prototype.forEach.call(doc.querySelectorAll(".hl"), function (box) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "copy"; b.textContent = "Copy";
    b.setAttribute("aria-label", "Copy this code");
    b.addEventListener("click", function () {
      var pre = box.querySelector("pre");
      copyText(pre.textContent.replace(/\n$/, ""), "Code copied");
    });
    box.appendChild(b);
  });
  Array.prototype.forEach.call(doc.querySelectorAll("td code"), function (c) {
    c.title = "Click to copy";
    c.addEventListener("click", function () { copyText(c.textContent, "Copied"); });
  });

  /* ---------- contents rail ---------- */
  var heads = Array.prototype.slice.call(doc.querySelectorAll("h2[id],h3[id]"));
  function tocLabel(h) {
    var t = h.textContent.trim();
    if (h.tagName === "H2") return t.replace(/:.*$/, "");
    t = t.replace(/^Question wording to recipe:\s*/i, "");
    return t.charAt(0).toUpperCase() + t.slice(1);
  }
  var html = "", open = false;
  heads.forEach(function (h) {
    if (h.tagName === "H2") {
      if (open) html += "</ul></li>";
      html += '<li class="t2" data-id="' + h.id + '"><a href="#' + h.id + '" title="' + esc(h.textContent.trim()) + '">' + esc(tocLabel(h)) + "</a><ul>";
      open = true;
    } else {
      html += '<li class="t3"><a href="#' + h.id + '" title="' + esc(h.textContent.trim()) + '">' + esc(tocLabel(h)) + "</a></li>";
    }
  });
  if (open) html += "</ul></li>";
  toc.innerHTML = "<ul>" + html + "</ul>";

  var tocLinks = {};
  Array.prototype.forEach.call(toc.querySelectorAll("a"), function (a) { tocLinks[a.getAttribute("href").slice(1)] = a; });
  var activeId = null, ticking = false;
  function updateActive() {
    ticking = false;
    var cur = heads[0];
    for (var i = 0; i < heads.length; i++) {
      if (heads[i].getBoundingClientRect().top <= headOffset() + 30) cur = heads[i]; else break;
    }
    if (!cur || cur.id === activeId) return;
    activeId = cur.id;
    Array.prototype.forEach.call(toc.querySelectorAll("a.active"), function (a) { a.classList.remove("active"); });
    Array.prototype.forEach.call(toc.querySelectorAll("li.open"), function (l) { l.classList.remove("open"); });
    var a = tocLinks[cur.id];
    if (a) {
      a.classList.add("active");
      var li = a.closest("li.t2") || a.parentNode.closest("li.t2");
      if (li) li.classList.add("open");
      if (toc.scrollHeight > toc.clientHeight) {
        var r = a.getBoundingClientRect(), tr = toc.getBoundingClientRect();
        if (r.top < tr.top + 20 || r.bottom > tr.bottom - 20) toc.scrollTop += r.top - tr.top - tr.height / 3;
      }
    }
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(updateActive); } }, { passive: true });
  window.addEventListener("resize", updateActive);

  /* mobile drawer */
  function closeDrawer() { document.body.classList.remove("drawer-open"); }
  $("#menuBtn").addEventListener("click", function () { document.body.classList.toggle("drawer-open"); });
  $("#scrim").addEventListener("click", closeDrawer);

  /* ---------- navigation ---------- */
  function flash(el) { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); setTimeout(function () { el.classList.remove("flash"); }, 1900); }
  function setHash(id) { try { history.replaceState(null, "", "#" + id); } catch (e) {} }
  function goId(id) {
    var el = document.getElementById(id);
    if (!el) return false;
    setHash(id); el.scrollIntoView({ block: "start" }); closeDrawer(); return true;
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a || a.classList.contains("res")) return;
    var id = a.getAttribute("href").slice(1);
    if (id && document.getElementById(id)) { e.preventDefault(); clearMarks(); goId(id); }
  });
  window.addEventListener("hashchange", function () { var id = location.hash.slice(1); if (id) goId(id); });
  if (location.hash.length > 1) { setTimeout(function () { var id = location.hash.slice(1); var el = document.getElementById(id); if (el) el.scrollIntoView({ block: "start" }); }, 60); }
  updateActive();

  /* ---------- search index ---------- */
  var units = [];
  (function buildIndex() {
    var h2 = "", h3 = "", id = "", cur = null;
    Array.prototype.forEach.call(doc.children, function (el) {
      var tag = el.tagName;
      if (tag === "H2" || tag === "H3") {
        if (tag === "H2") { h2 = el.textContent.trim(); h3 = ""; } else { h3 = el.textContent.trim(); }
        id = el.id;
        cur = { kind: "section", el: el, id: id, title: el.textContent.trim(), crumb: tag === "H3" ? h2 : "", text: "" };
        units.push(cur);
      } else if (el.classList.contains("tablewrap")) {
        Array.prototype.forEach.call(el.querySelectorAll("tbody tr"), function (tr) {
          var cells = Array.prototype.map.call(tr.children, function (c) { return c.textContent.trim().replace(/\s+/g, " "); });
          units.push({ kind: "row", el: tr, id: id, title: cells[0] || "", crumb: (h2 + (h3 ? " › " + h3 : "")), text: cells.slice(1).join("  —  "), cells: cells });
        });
      } else if (cur) {
        cur.text += " " + el.textContent.replace(/\s+/g, " ");
      }
    });
    units.forEach(function (u) { u.tl = u.title.toLowerCase(); u.xl = (u.text || "").toLowerCase(); u.cl = (u.crumb || "").toLowerCase(); });
  })();

  var shortCache = {};
  function shortRe(t) { return shortCache[t] || (shortCache[t] = new RegExp("(^|[^a-z0-9])(" + reEsc(t) + ")(?=[^a-z0-9]|$)", "g")); }
  function find(hay, t, from) {
    if (t.length > 2) return hay.indexOf(t, from || 0);
    var re = shortRe(t); re.lastIndex = from || 0;
    var m = re.exec(hay);
    return m ? m.index + m[1].length : -1;
  }
  function tokPat(t) { return t.length > 2 ? reEsc(t) : "\\b" + reEsc(t) + "\\b"; }

  function scoreUnit(u, tokens, requireAll) {
    var score = 0, hit = 0;
    for (var i = 0; i < tokens.length; i++) {
      var t = tokens[i], s = 0;
      var it = find(u.tl, t), top = u.kind === "section" && !u.crumb;
      if (it > -1) {
        if (top) { s += 3; } else { s += 8; if (it === 0 || /[^a-z0-9_]/.test(u.tl.charAt(it - 1))) s += 3; }
        if (u.kind === "section" && /^\d/.test(t) && (u.tl.indexOf(t + " ") === 0 || u.tl.indexOf(t + ".") === 0)) s += 40;
      }
      var ix = find(u.xl, t);
      if (ix > -1) { s += 2; var n = 0, p = ix; while (p > -1 && n < 5) { n++; p = find(u.xl, t, p + t.length); } s += n; }
      if (u.kind === "row" && find(u.cl, t) > -1) s += 2;
      if (s === 0) { if (requireAll) return -1; } else { hit++; score += s; }
    }
    if (hit === 0) return -1;
    if (u.kind === "row") score += 1;
    return score + (hit === tokens.length ? 0 : -5);
  }
  function search(query) {
    var tokens = query.toLowerCase().split(/\s+/).filter(Boolean);
    if (!tokens.length) return { tokens: tokens, list: [], partial: false };
    var run = function (all) {
      var out = [];
      units.forEach(function (u, i) { var s = scoreUnit(u, tokens, all); if (s >= 0) out.push({ u: u, s: s, i: i }); });
      out.sort(function (a, b) { return b.s - a.s || a.i - b.i; });
      return out;
    };
    var list = run(true), partial = false;
    if (!list.length && tokens.length > 1) { list = run(false); partial = true; }
    return { tokens: tokens, list: list.slice(0, 40), partial: partial, total: list.length };
  }
  function snippet(u, tokens) {
    var text = (u.kind === "row" ? u.cells.join("  —  ") : (u.text || "")).trim();
    if (!text) return "";
    var lc = text.toLowerCase(), pos = -1;
    for (var i = 0; i < tokens.length; i++) { var p = find(lc, tokens[i]); if (p > -1 && (pos === -1 || p < pos)) pos = p; }
    var start = pos > 70 ? pos - 60 : 0, end = Math.min(text.length, (pos > -1 ? pos : 0) + 150);
    var s = (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
    return highlight(esc(s), tokens);
  }
  function highlight(htmlStr, tokens) {
    if (!tokens.length) return htmlStr;
    var re = new RegExp("(" + tokens.map(function (t) { return t.length > 2 ? reEsc(esc(t)) : "\\b" + reEsc(esc(t)) + "\\b"; }).join("|") + ")", "gi");
    return htmlStr.replace(re, "<mark>$1</mark>");
  }

  /* ---------- results panel ---------- */
  var shown = [], sel = -1, lastTokens = [];
  function render(res, query) {
    shown = res.list; sel = shown.length ? 0 : -1; lastTokens = res.tokens;
    var h = "";
    if (!shown.length) {
      h = '<div class="empty">No match for <b>' + esc(query) + '</b>. Try one keyword, such as <i>resample</i>, <i>merge</i> or <i>KeyError</i>.</div>';
    } else {
      h = '<div class="count" aria-live="polite">' + (res.partial ? "No section has every word. Showing partial matches (" : "") + res.total + " result" + (res.total === 1 ? "" : "s") + (res.partial ? ")" : "") + "</div><ul role=\"listbox\">";
      shown.forEach(function (r, i) {
        var u = r.u, crumb = u.kind === "row" ? u.crumb : u.crumb;
        h += '<li role="presentation"><a class="res" role="option" href="#' + u.id + '" data-i="' + i + '" aria-selected="' + (i === 0) + '">' +
          '<span class="crumb">' + (u.kind === "row" ? '<span class="kind">Table row</span>' : (!u.crumb ? '<span class="kind">Section</span>' : "")) + highlight(esc(crumb), res.tokens) + "</span>" +
          '<span class="rtitle">' + highlight(esc(u.title), res.tokens) + "</span>" +
          '<span class="snip">' + snippet(u, res.tokens) + "</span></a></li>";
      });
      h += '</ul><div class="hint">Up and down arrows to move, Enter to open, Esc to close</div>';
    }
    panel.innerHTML = h; panel.hidden = false; panel.scrollTop = 0;
  }
  function closeResults() { panel.hidden = true; }
  function setSel(i) {
    var items = panel.querySelectorAll(".res");
    if (!items.length) return;
    sel = (i + items.length) % items.length;
    Array.prototype.forEach.call(items, function (a, k) { a.setAttribute("aria-selected", k === sel ? "true" : "false"); });
    var a = items[sel], pr = panel.getBoundingClientRect(), ar = a.getBoundingClientRect();
    if (ar.top < pr.top + 30) panel.scrollTop -= pr.top + 30 - ar.top; else if (ar.bottom > pr.bottom) panel.scrollTop += ar.bottom - pr.bottom;
  }

  /* ---------- marking hits in the page ---------- */
  function clearMarks() {
    Array.prototype.forEach.call(doc.querySelectorAll("mark.hit"), function (m) {
      var p = m.parentNode; p.replaceChild(document.createTextNode(m.textContent), m); p.normalize();
    });
  }
  function markIn(el, tokens) {
    if (!tokens.length) return;
    var re = new RegExp("(" + tokens.map(tokPat).join("|") + ")", "gi");
    var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), nodes = [], n;
    while ((n = walker.nextNode())) { if (re.test(n.nodeValue)) nodes.push(n); re.lastIndex = 0; }
    nodes.forEach(function (node) {
      var frag = document.createDocumentFragment(), txt = node.nodeValue, last = 0, m;
      re.lastIndex = 0;
      while ((m = re.exec(txt))) {
        if (m.index > last) frag.appendChild(document.createTextNode(txt.slice(last, m.index)));
        var mk = document.createElement("mark"); mk.className = "hit"; mk.textContent = m[0]; frag.appendChild(mk);
        last = m.index + m[0].length; if (m[0].length === 0) re.lastIndex++;
      }
      frag.appendChild(document.createTextNode(txt.slice(last)));
      node.parentNode.replaceChild(frag, node);
    });
  }
  function openResult(r) {
    var u = r.u;
    clearMarks(); closeResults(); closeDrawer();
    if (u.kind === "row") { markIn(u.el, lastTokens); }
    else { var el = u.el; do { markIn(el, lastTokens); el = el.nextElementSibling; } while (el && !/^H[23]$/.test(el.tagName)); }
    setHash(u.id);
    u.el.scrollIntoView({ block: u.kind === "row" ? "center" : "start" });
    if (u.kind === "row") { var off = u.el.getBoundingClientRect().top; if (off < headOffset()) window.scrollBy(0, off - headOffset() - 40); }
    flash(u.el);
  }

  var timer;
  q.addEventListener("input", function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      var v = q.value.trim();
      if (!v) { closeResults(); clearMarks(); return; }
      render(search(v), v);
    }, 70);
  });
  q.addEventListener("focus", function () { if (q.value.trim() && panel.innerHTML) panel.hidden = false; });
  q.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); if (panel.hidden && q.value.trim()) panel.hidden = false; else setSel(sel + 1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); setSel(sel - 1); }
    else if (e.key === "Enter") { if (shown[sel]) { e.preventDefault(); openResult(shown[sel]); q.blur(); } }
    else if (e.key === "Escape") { if (!panel.hidden) closeResults(); else { q.value = ""; clearMarks(); q.blur(); } }
  });
  panel.addEventListener("mousedown", function (e) { e.preventDefault(); });
  panel.addEventListener("click", function (e) {
    var a = e.target.closest(".res"); if (!a) return;
    e.preventDefault(); openResult(shown[+a.getAttribute("data-i")]);
  });
  document.addEventListener("mousedown", function (e) {
    if (!panel.hidden && !panel.contains(e.target) && e.target !== q) closeResults();
  });
  document.addEventListener("keydown", function (e) {
    var tag = (document.activeElement && document.activeElement.tagName) || "";
    if ((e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(tag)) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k")) {
      e.preventDefault(); q.focus(); q.select();
    }
  });
})();
