// Sample landing page (/sample): the use picker, the pinned verbs, the open-one-at-a-time points and the quote
// that turns every 7 seconds. Everything on the page reads without this file.
(function () {
  "use strict";
  var STEP_SHARE = 0.72; // each verb holds the screen for 72% of its height, as in sample.css
  var QUOTE_MS = 7000;
  var WIDE = window.matchMedia("(min-width: 1000px)");
  var CALM = window.matchMedia("(prefers-reduced-motion: reduce)");

  // How will your team use Claritia? Each tile toggles; Get started carries the picks.
  var go = document.querySelector("[data-uses-go]");
  var tiles = Array.prototype.slice.call(document.querySelectorAll(".sp-use"));
  var picks = function () {
    return tiles.filter(function (t) { return t.getAttribute("aria-pressed") === "true"; }).map(function (t) { return t.dataset.use; });
  };
  tiles.forEach(function (t) {
    t.addEventListener("click", function () {
      t.setAttribute("aria-pressed", t.getAttribute("aria-pressed") === "true" ? "false" : "true");
      var chosen = picks();
      if (go) go.href = go.dataset.base + (chosen.length ? "?use=" + chosen.join(",") : "");
    });
  });

  // The verbs: the list and the picture stay put while the page scrolls; scroll picks the step.
  var track = document.querySelector(".sp-verbs__track");
  var verbs = Array.prototype.slice.call(document.querySelectorAll(".sp-verb"));
  var steps = Array.prototype.slice.call(document.querySelectorAll(".sp-step"));
  var show = function (n) {
    verbs.forEach(function (v, i) { v.classList.toggle("is-on", i === n); v.setAttribute("aria-current", i === n ? "step" : "false"); });
    steps.forEach(function (s, i) { s.classList.toggle("is-on", i === n); });
  };
  var stepAt = function () {
    if (!track || !WIDE.matches) return;
    var box = track.getBoundingClientRect();
    var stepH = window.innerHeight * STEP_SHARE;
    var n = Math.floor(-box.top / stepH);
    show(Math.max(0, Math.min(steps.length - 1, n)));
  };
  verbs.forEach(function (v, i) {
    v.addEventListener("click", function () {
      if (!track || !WIDE.matches) return;
      var top = track.getBoundingClientRect().top + window.scrollY + i * window.innerHeight * STEP_SHARE + 2;
      window.scrollTo({ top: top, behavior: CALM.matches ? "auto" : "smooth" });
    });
  });
  if (steps.length) {
    show(0);
    window.addEventListener("scroll", stepAt, { passive: true });
    window.addEventListener("resize", stepAt);
    stepAt();
  }

  // Points: one open at a time.
  document.querySelectorAll(".sp-acc").forEach(function (acc) {
    var items = Array.prototype.slice.call(acc.querySelectorAll(".sp-acc__i"));
    items.forEach(function (item) {
      var q = item.querySelector(".sp-acc__q");
      q.addEventListener("click", function () {
        items.forEach(function (other) {
          var open = other === item;
          other.classList.toggle("is-open", open);
          other.querySelector(".sp-acc__q").setAttribute("aria-expanded", open ? "true" : "false");
        });
      });
    });
  });

  // The big quote: three quotes, a bar for each, turning every 7 seconds.
  var quotes = Array.prototype.slice.call(document.querySelectorAll(".sp-big__i"));
  var bars = Array.prototype.slice.call(document.querySelectorAll(".sp-bars3 button"));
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
