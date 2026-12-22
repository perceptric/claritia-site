/* The recook demo: draws the figures when they come near, types the prompts in the green band, sizes the green box to
   the words in the headline, and lets one button stop everything that moves. */
(function () {
  "use strict";
  var root = document.documentElement;
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)");
  var all = function (sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); };
  var paused = calm.matches;
  window.rcPaused = paused;

  // ---------- Drawings ----------
  var live = [];
  // A story plays while it is on screen. It starts over each time it comes into view or its step opens; the footer's envelope
  // plays up to the open letter, and again when you point at it.
  var tell = function (el, made, me) {
    var step = el.closest(".sp-step"), once = el.classList.contains("rc-env--once"), going = false, halt = 0;
    me.story = made;
    me.sync = function (fresh) {
      var go = me.seen && !paused && (!step || step.classList.contains("is-on"));
      if (go === going && !fresh) return;
      going = go;
      window.clearTimeout(halt);
      if (!go) { if (calm.matches || step) made.still(); else made.stop(); return; }
      made.play(true);
      if (once) halt = window.setTimeout(function () { made.stop(); }, 4600);
    };
    live.push(me);
    if (step) new MutationObserver(function () { me.sync(); }).observe(step, { attributes: true, attributeFilter: ["class"] });
    if (once) el.addEventListener("pointerenter", function () { if (going) me.sync(true); });
    new IntersectionObserver(function (es) { me.seen = es[es.length - 1].isIntersecting; me.sync(); }, { threshold: 0.15 }).observe(el);
  };
  var draw = function (el) {
    var F = window.RCFIGS[el.dataset.fig], HL = window.HL;
    if (!F) return;
    HL.inject(document);
    el.setAttribute("data-hairline", el.dataset.fig);
    var made = F.mount({ stage: el, svg: HL.mk("svg", { viewBox: F.view && el.closest(".rc-ico") ? F.view : "0 0 400 320", focusable: "false" }, el) });
    var me = { el: el, tour: null, seen: false };
    if (F.story) { tell(el, made, me); return; }
    me.sync = function () {
      var go = me.seen && !paused;
      if (go && !me.tour) me.tour = HL.tour(el, F.tour);
      if (!go && me.tour) { me.tour.stop(); me.tour = null; }
    };
    live.push(me);
    new IntersectionObserver(function (es) { me.seen = es[es.length - 1].isIntersecting; me.sync(); }).observe(el);
  };
  var ready = null;
  var load = function () {
    if (ready) return ready;
    var add = function (src) { return new Promise(function (ok, no) { var s = document.createElement("script"); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); }); };
    ready = add("/assets/hairline/kernel.js").then(function () { return add("/assets/recook/figures.js?v=3"); });
    return ready;
  };
  var near = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      near.unobserve(e.target);
      load().then(function () { draw(e.target); });
    });
  }, { rootMargin: "500px 0px" });
  all("[data-fig]").forEach(function (el) { near.observe(el); });

  // ---------- The green box behind the changing words follows their width ----------
  var rot = document.querySelector(".sp-rot");
  if (rot) {
    var size = function () {
      var from = rot.offsetWidth;
      rot.style.width = "auto";
      var to = rot.offsetWidth;
      rot.style.width = from + "px";
      void rot.offsetWidth;
      rot.style.width = to + "px";
    };
    new MutationObserver(size).observe(rot, { childList: true, subtree: true, characterData: true });
    window.addEventListener("resize", function () { rot.style.width = ""; });
  }

  // ---------- The prompt in the green band ----------
  var ask = document.querySelector(".rc-ask__t");
  if (ask) {
    var asks = ask.dataset.asks.split("|"), n = 0, at = asks[0].length, dir = -1, showing = false;
    new IntersectionObserver(function (es) { showing = es[es.length - 1].isIntersecting; }).observe(ask);
    var type = function () {
      if (paused || !showing) { window.setTimeout(type, 400); return; }
      at += dir;
      ask.textContent = asks[n].slice(0, at) || "\u200b";
      var wait = dir > 0 ? 42 : 16;
      if (dir > 0 && at >= asks[n].length) { dir = -1; wait = 2200; }
      else if (dir < 0 && at <= 0) { dir = 1; n = (n + 1) % asks.length; wait = 300; }
      window.setTimeout(type, wait);
    };
    window.setTimeout(type, 2200);
  }

  // ---------- One pause button ----------
  var btn = document.querySelector(".rc-pause");
  var set = function (on) {
    paused = on;
    window.rcPaused = on;
    root.classList.toggle("rc-paused", on);
    live.forEach(function (m) { m.sync(); });
    if (!btn) return;
    btn.setAttribute("aria-pressed", String(on));
    btn.setAttribute("aria-label", on ? "Play motion" : "Pause motion");
    btn.title = on ? "Play motion" : "Pause motion";
  };
  set(paused);
  if (btn) btn.addEventListener("click", function () {
    set(!paused);
    var tab = document.querySelector(".sp-dtab.is-on");
    if (tab) tab.click(); // the open tab finishes its scene, or plays it again
  });
})();
