/* site.js: theme switch, the power line, the menu, and the optional R console.
   The page works without this file; it only adds conveniences. */
(function () {
  "use strict";

  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var root = document.documentElement;
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- theme ---------- */
  function setTheme(t) {
    root.setAttribute("data-theme", t);
    try { localStorage.setItem("theme", t); } catch (e) { /* storage unavailable */ }
    $$("[data-theme-toggle]").forEach(function (b) { b.textContent = t === "dark" ? "Light theme" : "Dark theme"; });
  }
  function flipTheme() { setTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark"); }
  setTheme(root.getAttribute("data-theme") === "dark" ? "dark" : "light");
  $$("[data-theme-toggle]").forEach(function (b) { b.addEventListener("click", flipTheme); });

  /* ---------- the power line under the masthead ----------
     A row of lattice towers across the full width. Each conductor is a
     catenary, y = a * cosh((x - x0) / a) + c, and a short pulse of current
     travels along one wire. Redrawn on resize. */
  var MONTHS = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."];
  var line = $("#powerline");
  function r1(n) { return Math.round(n * 10) / 10; }
  function halfWidth(t) {   // tower body half-width at relative height t
    if (t <= 0.55) return 0.13 + (0.04 - 0.13) * (t / 0.55);
    if (t <= 0.97) return 0.04 + (0.022 - 0.04) * ((t - 0.55) / 0.42);
    return 0.022 * (1 - (t - 0.97) / 0.03);
  }
  function tower(x, y, h) {
    var d = "", att = [];
    var P = function (dx, t) { return r1(x + dx * h) + " " + r1(y - t * h); };
    var seg = function (p, q) { d += "M" + p + "L" + q; };
    d += "M" + P(-0.13, 0) + "L" + P(-0.04, 0.55) + "L" + P(-0.022, 0.97) + "L" + P(0, 1) +
         "L" + P(0.022, 0.97) + "L" + P(0.04, 0.55) + "L" + P(0.13, 0);
    var lv = [0, 0.15, 0.28, 0.39, 0.48, 0.55, 0.64, 0.72, 0.8, 0.88, 0.97];
    for (var i = 0; i < lv.length - 1; i++) {
      var p = lv[i], q = lv[i + 1];
      if (i > 0) seg(P(-halfWidth(p), p), P(halfWidth(p), p));
      seg(P(-halfWidth(p), p), P(halfWidth(q), q));
      seg(P(halfWidth(p), p), P(-halfWidth(q), q));
    }
    [[0.62, 0.27], [0.76, 0.215], [0.9, 0.16]].forEach(function (arm) {
      [-1, 1].forEach(function (s) {
        d += "M" + P(s * halfWidth(arm[0]), arm[0]) + "L" + P(s * arm[1], arm[0]) + "L" + P(s * halfWidth(arm[0] + 0.06), arm[0] + 0.06);
        seg(P(s * arm[1], arm[0]), P(s * arm[1], arm[0] - 0.045));
        att.push([x + s * arm[1] * h, y - (arm[0] - 0.045) * h]);
      });
    });
    att.push([x, y - h]);   // earth wire at the peak
    return { d: d, att: att };
  }
  function catenary(p, q, slack) {
    var x1 = p[0], x2 = q[0], y1 = -p[1], y2 = -q[1], span = x2 - x1, a = span * slack;
    var x0 = (x1 + x2) / 2 - a * Math.asinh((y2 - y1) / (2 * a * Math.sinh(span / (2 * a))));
    var c = y1 - a * Math.cosh((x1 - x0) / a), n = Math.max(16, Math.round(span / 8)), d = "";
    for (var i = 0; i <= n; i++) {
      var x = x1 + span * i / n;
      d += (i ? "L" : "M") + r1(x) + " " + r1(-(a * Math.cosh((x - x0) / a) + c));
    }
    return d;
  }
  function drawLine() {
    if (!line) return;
    var W = Math.max(320, document.documentElement.clientWidth), small = W < 700;
    var H = small ? 92 : 132, h = small ? 78 : 116, gap = small ? 170 : 250;
    var n = Math.ceil(W / gap) + 2, x0 = -gap * 0.42;
    var ts = [];
    for (var i = 0; i < n; i++) ts.push(tower(x0 + i * gap, H, h));
    var wires = "", live = ["", "", "", "", "", ""];
    for (i = 0; i < ts.length - 1; i++) {
      for (var j = 0; j < 7; j++) {
        var d = catenary(ts[i].att[j], ts[i + 1].att[j], j === 6 ? 2.4 : 1.35);
        wires += d;
        if (j < 6) live[j] += i ? d.replace(/^M/, "L") : d;   // one continuous path per conductor
      }
    }
    line.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" width="' + W + '" height="' + H + '" focusable="false">' +
      '<path class="pl-wire" d="' + wires + '"/>' +
      '<path class="pl-tower" d="' + ts.map(function (t) { return t.d; }).join("") + '"/>' +
      live.map(function (d, k) { return '<path class="pl-live pl-' + k + '" pathLength="1000" d="' + d + '"/>'; }).join("") + "</svg>";
  }
  drawLine();
  // hovering or focusing a menu item sends its colour down every line
  $$(".navbar a[data-c]").forEach(function (a) {
    var on = function () { line.style.setProperty("--pulse", getComputedStyle(a).color); line.classList.add("hot"); };
    var off = function () { line.classList.remove("hot"); line.style.removeProperty("--pulse"); };
    a.addEventListener("pointerenter", on); a.addEventListener("pointerleave", off);
    a.addEventListener("focus", on); a.addEventListener("blur", off);
  });
  var lineTimer = null;
  window.addEventListener("resize", function () { clearTimeout(lineTimer); lineTimer = setTimeout(drawLine, 120); });

  /* ---------- pages ----------
     Each menu item is its own page. The menu marks the current page in the
     HTML (aria-current="page"); here we only keep the current item in view
     when the menu scrolls sideways on a phone. */
  var links = $$(".navbar ul a");
  var here = $(".navbar a[aria-current]");
  if (here) { var list = here.closest("ul"); if (list.scrollWidth > list.clientWidth) list.scrollLeft = here.offsetLeft - list.clientWidth / 2 + here.offsetWidth / 2; }
  var PAGES = {};   // console name -> page address
  links.forEach(function (a) { PAGES[a.textContent.trim()] = a.getAttribute("href"); });
  PAGES.methods = "research.html#methods";
  var ids = Object.keys(PAGES);
  // the date the page was last published
  var upd = $("#updated"), lm = new Date(document.lastModified);
  if (upd && !isNaN(lm)) upd.textContent = " \u00b7 Updated " + MONTHS[lm.getMonth()] + " " + lm.getFullYear();

  /* ---------- R console ---------- */
  var box = $("#console"), out = $("#console-out"), input = $("#console-input"), scroller = $("#console-scroll");
  var opener = null, past = [], at = 0, greeted = false;

  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function say(html, cls) {
    var d = document.createElement("div");
    if (cls) d.className = cls;
    d.innerHTML = html;
    out.appendChild(d);
    scroller.scrollTop = scroller.scrollHeight;
  }
  function run(cmd) { return '<button type="button" data-run="' + esc(cmd) + '">' + esc(cmd) + "</button>"; }

  function show(id) {
    say('<span class="dim">Opening ' + esc(PAGES[id]) + "</span>");
    setTimeout(function () { window.location.href = PAGES[id]; }, calm ? 0 : 250);
  }
  function missing(name) {
    var guess = ids.filter(function (n) { return n.indexOf(name.toLowerCase().slice(0, 3)) === 0; })[0];
    say("Error: object '" + esc(name) + "' not found" +
      (guess ? '\n<span class="dim">Did you mean </span>' + run(guess + "()") + '<span class="dim">?</span>' : ""), "err");
  }

  function evaluate(raw) {
    var cmd = raw.trim().replace(/;+$/, "");
    if (!cmd || cmd.charAt(0) === "#") return;
    if (/^\?/.test(cmd)) cmd = "help()";
    var m = cmd.match(/^([\w.]+)\s*\(\s*["']?([\w.]*)["']?\s*\)$/);
    if (!m) {
      if (/^[\w.]+$/.test(cmd)) return ids.indexOf(cmd) >= 0 ? show(cmd) : missing(cmd);
      return say('Error: unexpected input in "' + esc(cmd.slice(0, 40)) + '"', "err");
    }
    var fn = m[1], arg = m[2];
    if (ids.indexOf(fn) >= 0) return show(fn);
    switch (fn) {
      case "View": case "print": case "head": case "str": case "summary":
        if (!arg) return say('Error: argument "x" is missing, with no default', "err");
        return ids.indexOf(arg) >= 0 ? show(arg) : missing(arg);
      case "ls": case "objects":
        return say("[1] " + ids.map(function (i) { return '"' + i + '"'; }).join(" "));
      case "help":
        return say("Each page is an object. Call one to open it:\n  " +
          ids.map(function (i) { return run(i + "()"); }).join("  ") +
          '\n<span class="dim">Also: ls(), theme(), clear(), q()</span>');
      case "theme": flipTheme(); return;
      case "clear": out.innerHTML = ""; return;
      case "cv": return say('<a href="files/cv.pdf" style="color:#8fb4d6">files/cv.pdf</a>');
      case "q": case "quit": return closeConsole();
      default:
        say("Error in " + esc(fn) + '(): could not find function "' + esc(fn) + '"', "err");
    }
  }
  function submit(cmd) {
    say(esc(cmd), "in");
    past.push(cmd); at = past.length;
    evaluate(cmd);
  }

  function openConsole(from) {
    opener = from || null;
    box.hidden = false;
    document.body.classList.add("console-on");
    $$("[data-console-open]").forEach(function (b) { b.setAttribute("aria-expanded", "true"); });
    if (!greeted) {
      greeted = true;
      say('<span class="dim">Type a page name such as </span>' + run("research()") +
        '<span class="dim">, or </span>' + run("help()") + '<span class="dim">.</span>');
    }
    input.focus();
  }
  function closeConsole() {
    box.hidden = true;
    document.body.classList.remove("console-on");
    $$("[data-console-open]").forEach(function (b) { b.setAttribute("aria-expanded", "false"); });
    if (opener) opener.focus();
  }

  $$("[data-console-open]").forEach(function (b) {
    b.addEventListener("click", function () { if (box.hidden) openConsole(b); else closeConsole(); });
  });
  $("#console-close").addEventListener("click", closeConsole);
  $("#console-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var v = input.value;
    input.value = "";
    if (v.trim()) submit(v);
  });
  out.addEventListener("click", function (e) {
    var b = e.target.closest("[data-run]");
    if (b) { submit(b.getAttribute("data-run")); input.focus(); }
  });
  input.addEventListener("keydown", function (e) {
    if (e.key === "ArrowUp") { if (at > 0) input.value = past[--at]; e.preventDefault(); }
    else if (e.key === "ArrowDown") {
      if (at < past.length - 1) input.value = past[++at]; else { at = past.length; input.value = ""; }
      e.preventDefault();
    }
    else if (e.key === "Escape") closeConsole();
  });
})();
