(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("data").textContent);
  var E = D.entries, T = D.topics, H = D.home || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var view = $("#view"), q = $("#q"), clearBtn = $("#clearBtn"), toastEl = $("#toast");
  var root = document.documentElement;
  var byId = {}, topicBy = {};
  E.forEach(function (e, i) { e.i = i; byId[e.id] = e; });
  T.forEach(function (t) { topicBy[t.id] = t; });

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function reEsc(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  /* ------------------------------------------------------------ theme + toast + copy */
  try { var sv = localStorage.getItem("dsp-theme"); if (sv === "dark" || sv === "light") root.setAttribute("data-theme", sv); } catch (e) {}
  $("#themeBtn").addEventListener("click", function () {
    var cur = root.getAttribute("data-theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    var nx = cur === "dark" ? "light" : "dark"; root.setAttribute("data-theme", nx);
    try { localStorage.setItem("dsp-theme", nx); } catch (e) {}
  });
  var toastT;
  function toast(m) { toastEl.textContent = m; toastEl.classList.add("on"); clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove("on"); }, 1300); }
  function fallbackCopy(t) {
    var ta = document.createElement("textarea"); ta.value = t; ta.setAttribute("readonly", ""); ta.style.cssText = "position:fixed;opacity:0";
    document.body.appendChild(ta); ta.select(); var ok = false; try { ok = document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta); return ok;
  }
  function copyText(t, label) {
    var done = function (ok) { toast(ok ? (label || "Copied") : "Select the text and copy it"); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { done(true); }, function () { done(fallbackCopy(t)); });
    else done(fallbackCopy(t));
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("button.copy");
    if (b) {
      ev.preventDefault();
      var cb = b.closest(".cb");
      if (cb) { copyText(cb.querySelector("pre").textContent.replace(/\n$/, ""), "Code copied"); return; }
      return;
    }
    var ca = ev.target.closest && ev.target.closest("[data-copyall]");
    if (ca) {
      var area = view.querySelector(".code-area");
      var all = Array.prototype.map.call(area.querySelectorAll(".cb pre"), function (p) { return p.textContent.replace(/\n$/, ""); }).join("\n\n");
      copyText(all, "All code copied"); return;
    }
    var sc = ev.target.closest && ev.target.closest("[data-q]");
    if (sc) { ev.preventDefault(); runQuery(sc.getAttribute("data-q"), true); }
  });

  /* ------------------------------------------------------------ text analysis */
  var STOP = {};
  ("a an the and or of to in on for with from by is are was were be it its this that these those how do does did i me my we you your can could should would what which when where why who whom into onto as at if then than so not no about also just get got make use using want need one ones some any each per vs via df pd np plt please help there their them they am been being have has had will shall may might must every versus something anything everything thing things stuff whats").split(" ").forEach(function (w) { STOP[w] = 1; });
  var AGG = { "start-quick-lookup": 1, "start-topic-index": 1, "time-recipes-index": 1, "recipe-group-plot": 1, "recipe-time-series": 1 };
  var ACTION = {};   /* the verbs that name an operation: matching one of these in a title or tag is worth more than matching a dataset noun */
  ("sort filter group plot merge join average mean median count sum total drop remove delete fill replace rename select convert split load read save write predict classify train scale normalise encode resample roll smooth correlate regress tokenise vectorise similar loop parse clean rank pivot stack concat transpose cumulative shift difference slice index reshape bin cut compare tabulate format round").split(" ").forEach(function (w) { ACTION[stem(w)] = 1; });
  var WEAK = {};
  "show find want need use using give tell create calculate compute check see display kind kinds".split(" ").forEach(function (w) { WEAK[stem(w)] = 1; });
  function stem(w) {
    if (w.length <= 3) return w;
    w = w.replace(/iz(e|ed|es|ing|ation|ations)$/, "is$1").replace(/isations?$/, "is");   /* tokenisation, normalization -> tokenis, normalis */
    if (/ies$/.test(w) && w.length > 4) w = w.slice(0, -3) + "y";
    else if (/sses$/.test(w)) w = w.slice(0, -2);
    else if (/(ss|us|is)$/.test(w)) { /* keep */ }
    else if (/ing$/.test(w) && w.length > 5) { w = w.slice(0, -3); if (/([^aeioulsz])\1$/.test(w)) w = w.slice(0, -1); }
    else if (/ed$/.test(w) && w.length > 4) { w = w.slice(0, -2); if (/([^aeioulsz])\1$/.test(w)) w = w.slice(0, -1); }
    else if (/(x|ch|sh|z)es$/.test(w)) w = w.slice(0, -2);
    else if (/s$/.test(w)) w = w.slice(0, -1);
    if (w.length > 3 && /e$/.test(w)) w = w.slice(0, -1);
    return w;
  }
  function toks(s) {
    s = String(s).toLowerCase().replace(/[’‘]/g, "'");
    var m = s.match(/[a-z0-9_]+/g) || [], out = [];
    m.forEach(function (w) {
      var parts = [w];
      if (w.indexOf("_") > 0) parts = parts.concat(w.split("_"));
      parts.forEach(function (p) { if (p && !STOP[p]) out.push(stem(p)); });
    });
    return out;
  }

  /* ------------------------------------------------------------ index */
  var inv = {}, synMap = {};
  var W = { title: 10, tag: 8, aka: 7.5, err: 8, ask: 6, fn: 6, topic: 3, body: 2 };
  function addField(i, toklist, w) {
    toklist.forEach(function (t) {
      var arr = inv[t] || (inv[t] = []);
      for (var k = 0; k < arr.length; k++) if (arr[k][0] === i) { if (arr[k][1] < w) arr[k][1] = w; return; }
      arr.push([i, w]);
    });
  }
  E.forEach(function (e, i) {
    e.tl = e.t.toLowerCase();
    e.ak = e.ak || [];
    e.pt = [e.t].concat(e.ak, e.tags, e.ex).map(function (x) { return " " + toks(x).join(" ") + " "; });
    e.phr = [e.tl].concat(e.ak.map(function (x) { return x.toLowerCase(); }), e.tags.map(function (x) { return x.toLowerCase(); }), e.ex.map(function (x) { return x.toLowerCase(); }));
    addField(i, toks(e.t), W.title);
    addField(i, toks(e.tags.join(" ")), W.tag);
    addField(i, toks(e.ak.join(" ")), W.aka);
    addField(i, toks(e.er.join(" ")), W.err);
    addField(i, toks(e.ex.join(" ")), W.ask);
    addField(i, toks(e.fn.join(" ")), W.fn);
    addField(i, toks(topicBy[e.tp].name + " " + (e.sub || "")), W.topic);
    var bt = toks(e.pl + " " + e.xt);
    addField(i, bt, W.body / (1 + 0.35 * Math.log(1 + bt.length / 200)));   /* long pages mention more words by chance: damp the body weight */
  });
  var N = E.length, vocab = Object.keys(inv), bodyOnly = {};
  vocab.forEach(function (t) { var mx = 0, a = inv[t]; for (var k = 0; k < a.length; k++) if (a[k][1] > mx) mx = a[k][1]; if (mx <= W.body) bodyOnly[t] = 1; });   /* words that only ever appear in running text, never in a title, tag or question: dataset nouns such as "genre" or "director" */
  D.syn.forEach(function (line) {
    var ws = line.split(" ").map(function (w) { return stem(w); });
    ws.forEach(function (w) { (synMap[w] = synMap[w] || []); ws.forEach(function (v) { if (v !== w && synMap[w].indexOf(v) < 0) synMap[w].push(v); }); });
  });
  function idf(t) { var df = inv[t] ? inv[t].length : 0; return Math.log(1 + N / (df || 1)); }
  function lev(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var prev = [], prev2 = [], cur = [], i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i]; var rowMin = i;
      for (j = 1; j <= b.length; j++) {
        cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) cur[j] = Math.min(cur[j], prev2[j - 2] + 1); /* swapped neighbours count as one typo */
        if (cur[j] < rowMin) rowMin = cur[j];
      }
      if (rowMin > max) return max + 1;
      prev2 = prev; prev = cur;
    }
    return prev[b.length];
  }
  function prefixes(t) {
    if (t.length < 3) return [];
    var out = [];
    for (var k = 0; k < vocab.length; k++) if (vocab[k].length > t.length && vocab[k].indexOf(t) === 0) out.push(vocab[k]);
    out.sort(function (a, b) { return inv[b].length - inv[a].length; });
    return out.slice(0, 8);
  }
  function fuzzy(t) {
    var max = t.length >= 9 ? 2 : 1, best = [], bd = max + 1;
    for (var k = 0; k < vocab.length; k++) {
      var v = vocab[k]; if (Math.abs(v.length - t.length) > max) continue;
      var d = lev(t, v, max);
      if (d <= max) { if (d < bd) { bd = d; best = [v]; } else if (d === bd) best.push(v); }
    }
    best.sort(function (a, b) { return inv[b].length - inv[a].length; });
    return best.slice(0, 4);
  }

  var PYDATE_CUE = /\b(python|datetime|datetimes|isoformat|fromisoformat|zoneinfo|isocalendar|isoweekday|monthrange|astimezone|fromtimestamp|perf_counter|to_pydatetime|tzinfo)\b/i;
  function searchCore(query, fsMode) {
    var raw = query.trim();
    if (!raw) return { list: [], terms: [], fuzzyNote: [] };
    var seen = {}, terms = [];
    toks(raw).forEach(function (t) { if (!seen[t]) { seen[t] = 1; terms.push(t); } });
    var fuzzyNote = [];
    var joined = {};
    (function () {
      var ws = raw.toLowerCase().replace(/[’‘]/g, "'").match(/[a-z0-9]+/g) || [];
      for (var k = 0; k + 1 < ws.length; k++) {
        var first = STOP[ws[k]] ? (STOP[ws[k + 1]] ? null : ws[k + 1]) : ws[k];
        if (!first) continue;
        [ws[k] + ws[k + 1], ws[k] + "_" + ws[k + 1]].forEach(function (j) {
          var sj = stem(j); if (!inv[sj]) return;
          var key = stem(first); (joined[key] = joined[key] || []).push(sj);
        });
      }
    })();
    var tw = terms.map(function (t) { return WEAK[t] ? 0.4 : (/^\d+$/.test(t) ? 0.3 : (bodyOnly[t] || !inv[t] ? 0.5 : 1)); });   /* filler verbs ("show", "find") and words that never appear in a title or tag count for less */
    var exact = terms.filter(function (t) { return inv[t]; }).length;   /* other words that match exactly make a fuzzy guess less likely to be needed */
    var cands = terms.map(function (t) {
      var c = [{ t: t, w: 1 }];
      if (!inv[t]) {
        /* a half-typed or clipped word: "missin" -> "missing" -> stem "miss" */
        var sfx = ["g", "ing", "s", "ed", "e", "es", "ion"].map(function (x) { return stem(t + x); }).filter(function (x, k, a) { return inv[x] && a.indexOf(x) === k; });
        sfx.forEach(function (v) { c.push({ t: v, w: 0.85 }); });
        var p = sfx.length ? [] : prefixes(t); p.forEach(function (v) { c.push({ t: v, w: 0.72 }); });
        if (!p.length && !sfx.length && t.length >= 4) { var f = fuzzy(t); f.forEach(function (v) { c.push({ t: v, w: exact >= 2 ? 0.3 : 0.62 }); }); if (f.length) fuzzyNote.push([t, f[0]]); }
        if (sfx.length) fuzzyNote.push([t, sfx[0]]);
      }
      (synMap[t] || []).forEach(function (v) { if (inv[v]) c.push({ t: v, w: 0.5 }); });
      (joined[t] || []).forEach(function (v) { c.push({ t: v, w: 1 }); });   /* "key error" -> keyerror, "data frame" -> dataframe, "group by" -> groupby */
      return c;
    });
    var scores = {}, matched = {};
    cands.forEach(function (cs, ti) {
      var best = {};
      cs.forEach(function (c) {
        var arr = inv[c.t]; if (!arr) return;
        var id = idf(c.t);
        for (var k = 0; k < arr.length; k++) {
          var s = c.w * arr[k][1] * id * tw[ti] * (ACTION[c.t] && arr[k][1] >= W.fn ? 1.35 : 1), i = arr[k][0];
          if (!(i in best) || s > best[i]) best[i] = s;
        }
      });
      for (var i in best) { scores[i] = (scores[i] || 0) + best[i]; matched[i] = (matched[i] || 0) + tw[ti]; }
    });
    var qn = Math.max(tw.reduce(function (a, b) { return a + b; }, 0), 1), qt = " " + toks(raw).join(" ") + " ", wantSet = fsMode || /\b(set|sets|exercise|project|practice|walkthrough|walk|task|session|mock|exam|solution|solutions|lab|labs)\b/i.test(raw), lq = raw.toLowerCase().replace(/[^a-z0-9_ ]+/g, " ").replace(/\s+/g, " ").trim();
    var errCls = (raw.match(/[A-Za-z]+(?:Error|Warning|Exception)/g) || []).map(function (x) { return x.toLowerCase(); });
    var errIntent = errCls.length > 0 || /error|warn|exception|traceback|fail|wrong|not work|\bnot\b|n't|not found|not defined|not exist|doesn|does not|do not|did not|isn't|isnt|won't|wont|can't|cant|cannot|unexpected|invalid|why|fix|mismatch|no attribute|has no|bug|broken|crash|stuck|problem|issue|mistake|missing 1|argument|unhashable|disappear/i.test(raw);
    var list = [];
    for (var i in scores) {
      var e = E[i], s = scores[i], cov = matched[i] / qn;
      s *= 0.3 + 0.7 * cov * cov;
      if (lq.length >= 4) {
        if (e.tl === lq) s += 40;
        else if (e.tl.indexOf(lq) >= 0) s += 14;
        for (var k = 1; k < e.phr.length; k++) { var ph = e.phr[k]; if (ph === lq) { s += 30; break; } if (ph.indexOf(lq) >= 0) { s += 10; break; } }
      }
      if (errCls.length) {
        var el = e.er.join(" ").toLowerCase() + " " + e.tl;
        errCls.forEach(function (c) { if (el.indexOf(c) >= 0) s += 18; });
      }
      if (qt.length > 6) {
        /* same words in the same order, ignoring filler words: "group by and mean" == tag "group by mean" */
        for (var k2 = 0; k2 < e.pt.length; k2++) {
          var pt = e.pt[k2];
          if (!pt || pt.length < 4) continue;
          if (pt === qt) { s += 30; break; }
          if (pt.indexOf(" ", 1) < pt.length - 1 && qt.indexOf(pt) >= 0) { s += 12; break; }   /* long query that contains a whole tag */
        }
      }
      if (AGG[e.id] && qn >= 2 && !/sample|whole|everything|all the|map|coverage|overview|recipe|paper|template/i.test(raw)) s *= 0.72;   /* overview pages should not beat the one specific recipe */
      if (e.id.indexOf("which-") === 0 && qn >= 2) s *= 0.86;   /* the "which one do I need?" guides are broad: specific recipes win near-ties */
      if ((e.kind === "walkthrough" || e.kind === "fullsol") && !wantSet) s *= (e.id.indexOf("fs-lab-") === 0 ? 0.5 : 0.35);   /* lab tasks are phrased exactly like their solutions: damp them much less */
      //   /* worked practice solutions rank below the recipes unless asked for */
      if (e.id.indexOf("dtm-") === 0 && !PYDATE_CUE.test(raw)) s *= 0.6;   /* plain-Python date entries: the pandas answer leads unless the question is about Python or the datetime module */
      if (e.pr) s *= 1.15;                                    /* the most commonly needed recipes win near-ties */
      if (e.tp === "err" && !errIntent) s *= 0.8;             /* error pages only lead when the query sounds like a problem */
      if (e.id === lq.replace(/ /g, "-")) s += 60;
      list.push({ e: e, s: s, m: matched[i], cov: cov });
    }
    list.sort(function (a, b) { return b.s - a.s || a.e.i - b.e.i; });
    return { list: list, terms: terms, fuzzyNote: fuzzyNote, raw: raw };
  }
  /* "full solution" lists every model answer; "full solution: count" keeps the ones about counting */
  var FS_RE = /\b(?:full|complete|worked)\s+solutions?\b|\bmodel\s+answers?\b/i;
  function isFS(e) { return e.kind === "fullsol" || /^full solution/i.test(e.t); }
  var FS_CHIPS = ["car sales", "count", "missing values", "group", "clean", "plot", "time series", "regression", "classification", "text", "json", "function"];
  function search(query) {
    var raw = query.trim(), m = raw.match(FS_RE);
    if (!m) return searchCore(query);
    var rest = (raw.slice(0, m.index) + " " + raw.slice(m.index + m[0].length)).replace(/[:;,|\/\u2013\u2014-]+/g, " ").replace(/\s+/g, " ").trim();
    var all = E.filter(isFS), res, fl = [];
    function everything(miss) {
      return { list: all.map(function (e, k) { return { e: e, s: 1000 - k, m: 1, cov: 1 }; }), terms: [], fuzzyNote: [], raw: raw, fs: { all: true, n: all.length, miss: miss || "" } };
    }
    if (!rest || !toks(rest).length) return everything();
    res = searchCore(rest, true);
    fl = res.list.filter(function (r) { return isFS(r.e); });
    if (!fl.length) return everything(rest);
    var rt = toks(rest);
    fl.forEach(function (r) { var st = toks(r.e.sub || ""); if (rt.length && rt.every(function (t) { return st.indexOf(t) >= 0; })) r.s *= 2.2; });   /* "text" -> the Text mining group first */
    fl.sort(function (x, y) { return y.s - x.s || x.e.i - y.e.i; });
    var top = fl[0].s;
    res.list = fl.filter(function (r) { return r.s >= top * 0.45; });
    res.raw = raw; res.fs = { all: false, n: all.length, rest: rest };
    return res;
  }
  function whyMatched(e, terms, raw) {
    var best = null, bs = 0;
    var pool = e.tags.concat(e.er, e.ex);
    pool.forEach(function (p) {
      var ts = toks(p), n = 0;
      terms.forEach(function (t) { if (ts.indexOf(t) >= 0) n++; });
      if (n > bs) { bs = n; best = p; }
    });
    return best && bs ? best : "";
  }

  /* ------------------------------------------------------------ rendering helpers */
  function summary(e, n) {
    var s = (e.pl || e.tags.slice(0, 5).join(", ")).replace(/(^|\s)[-*] (?=\S)/g, "$1").replace(/\s+/g, " ").trim();
    n = n || 230;
    if (s.length > n) { s = s.slice(0, n); s = s.replace(/\s+\S*$/, "") + "..."; }
    return s;
  }
  function hl(text, words) {
    var h = esc(text);
    var ws = words.filter(function (w) { return w.length > 1; }).map(reEsc);
    if (!ws.length) return h;
    try { return h.replace(new RegExp("(" + ws.join("|") + ")", "gi"), "<mark>$1</mark>"); } catch (x) { return h; }
  }
  function subLabel(e) { return topicBy[e.tp].name + (e.sub ? " › " + e.sub : ""); }
  function kwLine(e, n, words) {
    var k = (e.kw || []).slice(0, n || 8);
    if (!k.length) return "";
    var txt = k.join(" \u00b7 ");
    return '<div class="kw"><span class="kl">Also searchable as</span> ' + (words ? hl(txt, words) : esc(txt)) + "</div>";
  }
  function badges(e) { return (e.tr ? '<span class="badge trouble">Trouble spot</span>' : "") + (e.lv ? '<span class="badge">' + esc(e.lv) + "</span>" : ""); }

  /* ------------------------------------------------------------ views */
  var lastQuery = "", selIdx = 0, shownResults = [], showAll = false;
  function setView(h) { view.innerHTML = h; }

  function viewHome() {
    document.title = "Data Science Notes";
    var tryit = (H.tryit || []).map(function (s) { return '<a class="chip" href="#/s/' + encodeURIComponent(s) + '" data-q="' + esc(s) + '">' + esc(s) + "</a>"; }).join("");
    var jobs = (H.jobs || []).filter(function (w) { return byId[w[1]]; }).map(function (w) {
      return '<li><a href="#/e/' + w[1] + '">' + esc(w[0]) + "<small>" + esc(byId[w[1]].t) + "</small></a></li>";
    }).join("");
    var which = (H.which || []).filter(function (w) { return byId[w[1]]; }).map(function (w) {
      return '<a class="chip" href="#/e/' + w[1] + '">' + esc(w[0]) + "</a>";
    }).join("");
    var newbie = (H.newbie || []).filter(function (id) { return byId[id]; }).map(function (id, k) {
      return '<li><a href="#/e/' + id + '">' + (k + 1) + ". " + esc(byId[id].t) + "<small>" + esc(summary(byId[id], 110)) + "</small></a></li>";
    }).join("");
    var errs = (H.errors || []).map(function (s) { return '<a class="chip small" href="#/s/' + encodeURIComponent(s) + '" data-q="' + esc(s) + '">' + esc(s) + "</a>"; }).join("");
    var trouble = E.filter(function (e) { return e.tr; });
    var tcards = T.map(function (t) {
      return '<a class="tcard" href="#/t/' + t.id + '"><span class="n">' + t.n + "</span><h3>" + esc(t.name) + "</h3><p>" + esc(t.desc) + "</p></a>";
    }).join("");
    setView(
      '<section class="hero"><h1>Search the notes</h1><p class="lead">Type what you want to do (&ldquo;remove duplicates&rdquo;), a function name (<code>resample</code>) or paste an error message. Every answer has a plain-English explanation, code you can copy and the real output.</p>' +
      '<div class="chips"><span class="lab" style="margin:6px 4px 0 0">Try</span>' + tryit + "</div></section>" +
      '<section class="two"><div class="panel"><span class="lab">Common jobs &rarr; where to look</span><ul class="linklist">' + jobs + "</ul></div>" +
      '<div class="panel"><span class="lab">New to this? Read these first</span><ul class="linklist">' + newbie + "</ul></div></section>" +
      (which ? '<h2>Not sure what it is called?</h2><div class="panel"><p style="margin:0 0 8px">Pick the job and the guide compares the options with real examples:</p><div class="chips" style="margin:0">' + which + "</div></div>" : "") +
      '<h2>Full solutions</h2><div class="panel"><p style="margin:0 0 8px">Complete worked answers (question, plan, code, real output and the sentence to write). Click one to filter, or search <b>full solution</b>:</p><div class="chips" style="margin:0"><a class="chip" href="#/s/' + encodeURIComponent("full solution") + '" data-q="full solution">full solution (all)</a>' + FS_CHIPS.map(function (c) { return '<a class="chip" href="#/s/' + encodeURIComponent("full solution: " + c) + '" data-q="full solution: ' + esc(c) + '">' + esc(c) + "</a>"; }).join("") + "</div></div>" +
      '<h2>Got an error message?</h2><div class="panel"><p style="margin:0 0 8px">Paste the last line of the error into the search box, or click one:</p><div class="chips" style="margin:0">' + errs + "</div></div>" +
      '<h2>Browse by topic</h2><div class="grid">' + tcards + "</div>" +
      (trouble.length ? '<h2>Your trouble spots</h2><p class="lead" style="margin-top:-.4em">Mistakes that came up while practising. Worth reading once more.</p><ul class="rowlist">' +
        trouble.map(function (e) { return '<li><a href="#/e/' + e.id + '"><b>' + esc(e.t) + "</b><span>" + esc(summary(e, 150)) + "</span>" + kwLine(e, 5) + "</a></li>"; }).join("") + "</ul>" : "") +
      '<p style="color:var(--muted);font-size:.85rem;margin-top:26px">' + E.length + " entries. Unofficial student notes. If a note disagrees with the lecture material, the course material wins.</p>"
    );
    window.scrollTo(0, 0);
  }

  function card(r, idx, terms, raw, noBest) {
    var e = r.e, why = idx < 30 ? whyMatched(e, terms, raw) : "";
    var words = (raw || "").split(/\s+/).filter(function (w) { return w.length > 2 && !STOP[w.toLowerCase()]; });
    return '<article class="card' + (idx === 0 ? " sel" : "") + '" data-i="' + idx + '" data-id="' + e.id + '">' +
      '<div class="meta">' + (idx === 0 && !noBest ? '<span class="badge best">Best match</span>' : "") + "<span>" + esc(subLabel(e)) + "</span>" + badges(e) + "</div>" +
      '<h3><a href="#/e/' + e.id + '">' + hl(e.t, words) + "</a></h3>" +
      '<p class="sum">' + hl(summary(e), words) + "</p>" + kwLine(e, 7, words) +
      (e.snip || "") +
      '<a class="open" href="#/e/' + e.id + '">Open the full explanation &rarr;</a>' +
      (why ? '<div class="why">Matched on: ' + hl(why, words) + "</div>" : "") + "</article>";
  }

  function relatedSearches(list, query) {
    var q0 = query.toLowerCase().trim(), seen = {}, out = [];
    seen[q0] = 1;
    function add(x) { var k = x.toLowerCase(); if (!seen[k] && out.length < 8) { seen[k] = 1; out.push(x); } }
    list.slice(0, 6).forEach(function (r, i) { var kw = r.e.kw || []; if (kw[0]) add(kw[0]); if (i < 3 && kw[1]) add(kw[1]); });
    return out;
  }

  function viewSearch(query) {
    var res = search(query);
    lastQuery = query;
    document.title = query + " | Data Science Notes";
    var list = res.list, cut = res.fs ? list.length : (showAll ? 40 : 10);
    shownResults = list.slice(0, cut);
    selIdx = 0;
    var head = '<div class="rhead"><h1 style="font-size:1.25rem;margin:0">' + (list.length ? (res.fs && res.fs.all ? "Full solutions" : "Results for &ldquo;" + esc(query) + "&rdquo;") : "No results for &ldquo;" + esc(query) + "&rdquo;") + '</h1><span class="count">' + list.length + " found</span></div>";
    var dym = res.fuzzyNote.length ? '<p class="dym">Including close spellings: ' + res.fuzzyNote.map(function (p) { return "<b>" + esc(p[0]) + "</b> &rarr; " + esc(p[1]); }).join(", ") + "</p>" : "";
    if (!list.length) {
      setView(head + '<div class="empty"><p>Nothing matched. Try fewer or simpler words, a function name (<code>groupby</code>), or the error type (<code>KeyError</code>).</p><div class="chips" style="justify-content:center">' +
        (H.tryit || []).slice(0, 6).map(function (s) { return '<a class="chip" href="#/s/' + encodeURIComponent(s) + '" data-q="' + esc(s) + '">' + esc(s) + "</a>"; }).join("") + "</div></div>");
      return;
    }
    var rel = res.fs ? FS_CHIPS.map(function (c) { return "full solution: " + c; }) : relatedSearches(list, query);
    var relHtml = rel.length ? '<div class="related"><span class="lab">Related searches</span>' + rel.map(function (x) { return '<a class="chip small" href="#/s/' + encodeURIComponent(x) + '" data-q="' + esc(x) + '">' + esc(x) + "</a>"; }).join("") + "</div>" : "";
    var more = list.length > cut ? '<p style="text-align:center"><button class="btn" id="moreBtn" type="button">Show more results (' + Math.min(list.length, 40) + " of " + list.length + ")</button></p>" : "";
    var fsNote = "";
    if (res.fs) {
      fsNote = '<p class="dym">' + (res.fs.all
        ? (res.fs.miss ? "No full solution mentions <b>" + esc(res.fs.miss) + "</b>, so all " + res.fs.n + " full solutions are listed." : "All " + res.fs.n + " full solutions, with the question, a plan, the code and its real output, and the sentence to write in the Markdown cell. Add a word to narrow them, for example <b>full solution: count</b>.")
        : "Full solutions about <b>" + esc(res.fs.rest) + "</b> (" + list.length + " of " + res.fs.n + "). Type <b>full solution</b> on its own to list them all.") + "</p>";
    }
    var cardsHtml = "", lastSub = null;
    shownResults.forEach(function (r, i) {
      if (res.fs && res.fs.all && r.e.sub !== lastSub) { lastSub = r.e.sub; cardsHtml += '<div class="sublabel">' + esc(r.e.sub || topicBy[r.e.tp].name) + "</div>"; }
      cardsHtml += card(r, i, res.terms, query, res.fs && res.fs.all);
    });
    setView(head + fsNote + dym + relHtml + cardsHtml + more);
    var mb = $("#moreBtn"); if (mb) mb.addEventListener("click", function () { showAll = true; viewSearch(query); });
  }

  function viewEntry(id) {
    var e = byId[id];
    if (!e) { setView('<div class="empty"><h1>Not found</h1><p>There is no entry called <code>' + esc(id) + '</code>. <a href="#/">Go home</a>.</p></div>'); return; }
    document.title = e.t + " | Data Science Notes";
    var t = topicBy[e.tp];
    var back = lastQuery ? '<a href="#/s/' + encodeURIComponent(lastQuery) + '">&larr; Back to results for &ldquo;' + esc(lastQuery) + "&rdquo;</a>" : '<a href="#/">&larr; Home</a>';
    var tags = e.tags.slice(0, 10).map(function (s) { return '<a class="chip small" href="#/s/' + encodeURIComponent(s) + '" data-q="' + esc(s) + '">' + esc(s) + "</a>"; }).join("");
    var see = e.see.filter(function (s) { return byId[s]; }).map(function (s) { return '<a class="chip" href="#/e/' + s + '">' + esc(byId[s].t) + "</a>"; }).join("");
    var sib = E.filter(function (x) { return x.tp === e.tp; }), pos = sib.indexOf(e);
    var pn = '<div class="pn"><span>' + (pos > 0 ? '<a href="#/e/' + sib[pos - 1].id + '">&larr; ' + esc(sib[pos - 1].t) + "</a>" : "") + "</span><span style=\"text-align:right\">" + (pos < sib.length - 1 ? '<a href="#/e/' + sib[pos + 1].id + '">' + esc(sib[pos + 1].t) + " &rarr;</a>" : "") + "</span></div>";
    setView('<article class="entry"><div class="crumbs">' + back + '<span>|</span><a href="#/t/' + t.id + '">' + esc(t.name) + "</a>" + (e.sub ? "<span>&rsaquo;</span><span>" + esc(e.sub) + "</span>" : "") + "</div>" +
      "<h1>" + esc(e.t) + '</h1>' + kwLine(e, 20) + '<div class="tagrow">' + badges(e) + (tags ? '<span class="lab">More search words</span>' + tags : "") + "</div>" +
      e.html +
      (e.nc > 1 ? '<p><button class="btn copyall" type="button" data-copyall>Copy all code on this page</button></p>' : "") +
      (see ? '<div class="seealso"><span class="lab">See also</span><div class="chips">' + see + "</div></div>" : "") + pn + "</article>");
    window.scrollTo(0, 0);
  }

  function viewTopic(id) {
    var t = topicBy[id];
    if (!t) { viewHome(); return; }
    document.title = t.name + " | Data Science Notes";
    var list = E.filter(function (e) { return e.tp === id; }), groups = [], cur = null;
    list.forEach(function (e) { var s = e.sub || ""; if (!cur || cur.s !== s) { cur = { s: s, items: [] }; groups.push(cur); } cur.items.push(e); });
    setView('<div class="crumbs"><a href="#/">&larr; Home</a></div><h1>' + esc(t.name) + '</h1><p class="lead">' + esc(t.desc) + " " + list.length + " entries.</p>" +
      groups.map(function (g) {
        return (g.s ? '<div class="sublabel">' + esc(g.s) + "</div>" : "") + '<ul class="rowlist">' + g.items.map(function (e) {
          return '<li><a href="#/e/' + e.id + '"><b>' + esc(e.t) + "</b> " + badges(e) + "<span>" + esc(summary(e, 160)) + "</span>" + kwLine(e, 6) + "</a></li>";
        }).join("") + "</ul>";
      }).join(""));
    window.scrollTo(0, 0);
  }

  function viewAll() {
    document.title = "A to Z | Data Science Notes";
    var sorted = E.slice().sort(function (a, b) { return a.t.toLowerCase() < b.t.toLowerCase() ? -1 : 1; }), cur = "", h = "";
    sorted.forEach(function (e) {
      var l = e.t.charAt(0).toUpperCase(); if (!/[A-Z]/.test(l)) l = "#";
      if (l !== cur) { cur = l; h += "<h3>" + l + "</h3>"; }
      h += '<a href="#/e/' + e.id + '">' + esc(e.t) + "</a>";
    });
    setView('<div class="crumbs"><a href="#/">&larr; Home</a></div><h1>Every entry, A to Z</h1><p class="lead">' + E.length + ' entries. Use the search box for anything you cannot spot here.</p><div class="alpha">' + h + "</div>");
    window.scrollTo(0, 0);
  }

  /* ------------------------------------------------------------ routing + input */
  var inSearch = false, timer;
  function route() {
    var h = location.hash.replace(/^#\/?/, ""), parts = h.split("/"), kind = parts[0], arg = decodeURIComponent(parts.slice(1).join("/"));
    if (kind === "s") { inSearch = true; if (q.value !== arg) q.value = arg; clearBtn.hidden = !arg; showAll = false; viewSearch(arg); return; }
    inSearch = false;
    if (kind !== "e") { q.value = ""; clearBtn.hidden = true; }
    if (kind === "e") viewEntry(arg);
    else if (kind === "t") viewTopic(arg);
    else if (kind === "all") viewAll();
    else viewHome();
  }
  function runQuery(s, push) {
    q.value = s; clearBtn.hidden = !s;
    if (!s.trim()) { if (inSearch) { history.replaceState(null, "", "#/"); route(); } return; }
    var url = "#/s/" + encodeURIComponent(s);
    if (!inSearch && push) history.pushState(null, "", url); else history.replaceState(null, "", url);
    inSearch = true; showAll = false; viewSearch(s); window.scrollTo(0, 0);
  }
  window.addEventListener("hashchange", route);
  q.addEventListener("input", function () {
    clearBtn.hidden = !q.value; clearTimeout(timer);
    var v = q.value;
    timer = setTimeout(function () {
      if (!v.trim()) { if (inSearch) { history.replaceState(null, "", "#/"); inSearch = false; viewHome(); } return; }
      var url = "#/s/" + encodeURIComponent(v);
      if (!inSearch) { history.pushState(null, "", url); inSearch = true; } else history.replaceState(null, "", url);
      showAll = false; viewSearch(v);
    }, 60);
  });
  clearBtn.addEventListener("click", function () { q.value = ""; clearBtn.hidden = true; q.focus(); if (inSearch) { history.replaceState(null, "", "#/"); inSearch = false; viewHome(); } });
  $("#sform").addEventListener("submit", function (ev) { ev.preventDefault(); var c = view.querySelector(".card.sel"); if (c) { location.hash = "#/e/" + c.getAttribute("data-id"); q.blur(); } });
  function moveSel(d) {
    var cs = view.querySelectorAll(".card"); if (!cs.length) return;
    selIdx = (selIdx + d + cs.length) % cs.length;
    Array.prototype.forEach.call(cs, function (c, i) { c.classList.toggle("sel", i === selIdx); });
    var r = cs[selIdx].getBoundingClientRect();
    if (r.top < 80 || r.bottom > innerHeight - 20) cs[selIdx].scrollIntoView({ block: "center" });
  }
  q.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowDown") { ev.preventDefault(); moveSel(1); }
    else if (ev.key === "ArrowUp") { ev.preventDefault(); moveSel(-1); }
    else if (ev.key === "Escape") { if (q.value) { q.value = ""; clearBtn.hidden = true; if (inSearch) { history.replaceState(null, "", "#/"); inSearch = false; viewHome(); } } else q.blur(); }
  });
  document.addEventListener("keydown", function (ev) {
    var tag = (document.activeElement && document.activeElement.tagName) || "";
    if ((ev.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(tag)) || ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === "k")) { ev.preventDefault(); q.focus(); q.select(); }
  });
  q.addEventListener("focus", function () { $("#slashHint").style.visibility = "hidden"; });
  q.addEventListener("blur", function () { $("#slashHint").style.visibility = ""; });
  if (matchMedia("(max-width:760px)").matches) q.setAttribute("placeholder", "Search a task, function or error");

  window.__search = search; window.__E = E; // for tests
  route();
})();
