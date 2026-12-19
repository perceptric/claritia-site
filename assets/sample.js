// Sample landing page (/sample): the use picker, the five animated tabs, the open-one-at-a-time points and the quote
// that turns every 7 seconds. Everything on the page reads without this file.
(function () {
  "use strict";
  var STEP_SHARE = 1; // each tab holds the screen for one screen height of scrolling, as in sample-demo.css
  var QUOTE_MS = 7000;
  var COUNT_MS = 1200;
  var TYPE_MS = 1000;
  var SEEN = 0.45; // on a narrow screen, a stage plays once this much of it is on screen
  var WIDE = window.matchMedia("(min-width: 1000px)");
  var CALM = window.matchMedia("(prefers-reduced-motion: reduce)");
  var all = function (root, sel) { return Array.prototype.slice.call(root.querySelectorAll(sel)); };

  // How will your team use Claritia? Each tile toggles; Get started carries the picks.
  var go = document.querySelector("[data-uses-go]");
  var tiles = all(document, ".sp-use");
  tiles.forEach(function (t) {
    t.addEventListener("click", function () {
      t.setAttribute("aria-pressed", t.getAttribute("aria-pressed") === "true" ? "false" : "true");
      var chosen = tiles.filter(function (x) { return x.getAttribute("aria-pressed") === "true"; }).map(function (x) { return x.dataset.use; });
      if (go) go.href = go.dataset.base + (chosen.length ? "?use=" + chosen.join(",") : "");
    });
  });

  // ---------- A stage plays its timeline ----------
  var fmt = function (el, n) { return (el.dataset.pre || "") + Math.round(n).toLocaleString("en-US") + (el.dataset.suf || ""); };
  var timersOf = new WeakMap();
  var later = function (stage, fn, ms) { timersOf.get(stage).push(window.setTimeout(fn, ms)); };
  var stopStage = function (stage) {
    (timersOf.get(stage) || []).forEach(function (t) { window.clearTimeout(t); window.clearInterval(t); });
    timersOf.set(stage, []);
  };
  var typeOut = function (stage, el) {
    var text = el.dataset.type;
    var chars = Array.from(text);
    var each = (Number(el.dataset.dur) || TYPE_MS) / chars.length;
    var shown = 0;
    var id = window.setInterval(function () {
      shown += 1;
      el.textContent = chars.slice(0, shown).join("");
      if (shown >= chars.length) window.clearInterval(id);
    }, each);
    timersOf.get(stage).push(id);
  };
  var countUp = function (el) {
    var end = Number(el.dataset.count);
    var start = performance.now();
    var tick = function (now) {
      var p = Math.min(1, (now - start) / COUNT_MS);
      el.textContent = fmt(el, end * (1 - Math.pow(1 - p, 3)));
      if (p < 1) window.requestAnimationFrame(tick);
    };
    window.requestAnimationFrame(tick);
  };
  var parts = function (stage) { return all(stage, "[data-at],[data-off],[data-type],[data-count]"); };
  var finish = function (stage) {
    stopStage(stage);
    parts(stage).forEach(function (el) {
      if (el.hasAttribute("data-at")) el.classList.add("on");
      if (el.hasAttribute("data-off")) el.classList.add("off");
      if (el.dataset.type !== undefined) el.textContent = el.hasAttribute("data-clear") ? "" : el.dataset.type;
      if (el.dataset.count !== undefined) el.textContent = fmt(el, Number(el.dataset.count));
    });
  };
  var play = function (stage) {
    if (CALM.matches) { finish(stage); return; }
    stopStage(stage);
    parts(stage).forEach(function (el) {
      el.classList.remove("on", "off");
      if (el.dataset.type !== undefined) el.textContent = "";
      if (el.dataset.count !== undefined) el.textContent = fmt(el, 0);
    });
    parts(stage).forEach(function (el) {
      if (el.hasAttribute("data-at")) {
        later(stage, function () {
          el.classList.add("on");
          if (el.dataset.type !== undefined) typeOut(stage, el);
          if (el.dataset.count !== undefined) countUp(el);
        }, Number(el.dataset.at));
      }
      if (el.hasAttribute("data-off")) later(stage, function () { el.classList.add("off"); }, Number(el.dataset.off));
      if (el.hasAttribute("data-clear")) later(stage, function () { el.textContent = ""; }, Number(el.dataset.clear));
    });
  };
  var stages = all(document, ".k");
  stages.forEach(function (s) { timersOf.set(s, []); finish(s); });

  // ---------- The tabs: the list and the stage stay put while the page scrolls; scroll picks the tab ----------
  var track = document.querySelector(".sp-verbs__track");
  var verbs = all(document, ".sp-verb");
  var steps = all(document, ".sp-step");
  var current = -1;
  var show = function (n) {
    if (n === current) return;
    current = n;
    verbs.forEach(function (v, i) { v.classList.toggle("is-on", i === n); v.setAttribute("aria-current", i === n ? "step" : "false"); });
    steps.forEach(function (s, i) { s.classList.toggle("is-on", i === n); });
    stages.forEach(function (s, i) { if (i !== n) stopStage(s); });
    if (stages[n]) play(stages[n]);
  };
  var tabAt = function () {
    if (!track || !WIDE.matches) return;
    var box = track.getBoundingClientRect();
    if (box.bottom < 0 || box.top > window.innerHeight) return;
    var n = Math.floor(-box.top / (window.innerHeight * STEP_SHARE));
    show(Math.max(0, Math.min(steps.length - 1, n)));
  };
  verbs.forEach(function (v, i) {
    v.addEventListener("click", function () {
      if (!track || !WIDE.matches) return;
      current = -1;
      var top = track.getBoundingClientRect().top + window.scrollY + i * window.innerHeight * STEP_SHARE + 2;
      window.scrollTo({ top: top, behavior: CALM.matches ? "auto" : "smooth" });
      window.setTimeout(tabAt, CALM.matches ? 0 : 700);
    });
  });
  if (steps.length) {
    window.addEventListener("scroll", tabAt, { passive: true });
    window.addEventListener("resize", tabAt);
    // The first tab plays when the section first comes into view.
    var first = new IntersectionObserver(function (list) {
      list.forEach(function (e) {
        if (!e.isIntersecting) return;
        first.disconnect();
        if (WIDE.matches) { current = -1; show(Math.max(0, current)); tabAt(); }
      });
    }, { threshold: 0.3 });
    first.observe(track);
    // Narrow screens: every stage plays once, when it is on screen.
    var narrow = new IntersectionObserver(function (list) {
      list.forEach(function (e) {
        if (!e.isIntersecting || WIDE.matches || e.target.dataset.played) return;
        e.target.dataset.played = "1";
        play(e.target);
      });
    }, { threshold: SEEN });
    stages.forEach(function (s) { narrow.observe(s); });
  }

  // Points: one open at a time.
  all(document, ".sp-acc").forEach(function (acc) {
    var items = all(acc, ".sp-acc__i");
    items.forEach(function (item) {
      item.querySelector(".sp-acc__q").addEventListener("click", function () {
        items.forEach(function (other) {
          var open = other === item;
          other.classList.toggle("is-open", open);
          other.querySelector(".sp-acc__q").setAttribute("aria-expanded", open ? "true" : "false");
        });
      });
    });
  });

  // The big quote: three quotes, a bar for each, turning every 7 seconds.
  var quotes = all(document, ".sp-big__i");
  var bars = all(document, ".sp-bars3 button");
  var at = 0;
  var timer = 0;
  var turn = function (n) {
    at = n;
    quotes.forEach(function (q, i) { q.classList.toggle("is-on", i === n); });
    bars.forEach(function (b, i) {
      b.classList.remove("is-on");
      b.classList.toggle("is-done", i < n);
      b.setAttribute("aria-pressed", i === n ? "true" : "false");
    });
    void (bars[n] && bars[n].offsetWidth); // restart the fill
    if (bars[n]) bars[n].classList.add("is-on");
    window.clearTimeout(timer);
    if (!CALM.matches) timer = window.setTimeout(function () { turn((at + 1) % quotes.length); }, QUOTE_MS);
  };
  bars.forEach(function (b, i) { b.addEventListener("click", function () { turn(i); }); });
  if (quotes.length) turn(0);
})();
