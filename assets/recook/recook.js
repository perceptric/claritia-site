/* Every page: draws the figures when they come near (the envelope in the footer too), plays the app windows when they come
   on screen, types the prompts in the green band, and lets one button stop everything that moves. The home page also has
   the changing green box in its headline and the "One workspace" tabs. */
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
  // plays up to the open letter, and again when you point at it. A drawing with [data-once] plays through one time, stops on
  // its finished picture, and plays again when you point at its card ([data-replay]).
  var tell = function (el, made, me) {
    var step = el.closest(".sp-step"), whole = el.hasAttribute("data-once"), once = whole || el.classList.contains("rc-env--once"), going = false, halt = 0, busy = false;
    me.story = made;
    me.sync = function (fresh) {
      var go = me.seen && !paused && (!step || step.classList.contains("is-on"));
      if (whole && paused && !going) made.still();
      if (go === going && !fresh) return;
      going = go;
      window.clearTimeout(halt);
      busy = go;
      if (!go) { if (calm.matches || step || whole) made.still(); else made.stop(); return; }
      made.play(true);
      if (once) halt = window.setTimeout(function () { busy = false; if (whole) made.still(); else made.stop(); }, whole ? made.rest * 1000 : 4600);
    };
    live.push(me);
    if (step) new MutationObserver(function () { me.sync(); }).observe(step, { attributes: true, attributeFilter: ["class"] });
    if (once) (el.closest("[data-replay]") || el).addEventListener("pointerenter", function () { if (going && !(whole && busy)) me.sync(true); });
    if (whole && !paused) made.seek(0);
    new IntersectionObserver(function (es) { me.seen = es[es.length - 1].isIntersecting; me.sync(); }, { threshold: whole ? 0.45 : 0.15 }).observe(el);
  };
  var draw = function (el) {
    var F = window.RCFIGS[el.dataset.fig], HL = window.HL;
    if (!F) return;
    HL.inject(document);
    el.setAttribute("data-hairline", el.dataset.fig);
    var made = F.mount({ stage: el, svg: HL.mk("svg", { viewBox: F.view && (el.closest(".rc-ico") || el.hasAttribute("data-once")) ? F.view : "0 0 400 320", focusable: "false" }, el) });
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
    ready = add("/assets/hairline/kernel.js").then(function () { return add("/assets/recook/figures.js?v=7"); })
      .then(function () { return document.querySelector('[data-figs="forms"]') && add("/assets/recook/forms.js?v=1"); });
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

  // ---------- One workspace: tabs, three cards each, and the line that moves on to the next one ----------
  var ws = document.querySelector(".rc-ws");
  if (ws) {
    var tabs = all(".rc-wt [role=tab]"), panels = all(".rc-wp");
    var wide = window.matchMedia("(min-width: 1001px)");
    var openCard = function (panel, k) {
      Array.prototype.forEach.call(panel.querySelectorAll(".rc-wi"), function (li, i) {
        li.classList.toggle("is-on", i === k);
        li.querySelector(".rc-wi__h").setAttribute("aria-expanded", String(i === k));
      });
    };
    var openTab = function (n, focus) {
      tabs.forEach(function (t, i) {
        t.setAttribute("aria-selected", String(i === n));
        t.tabIndex = i === n ? 0 : -1;
        panels[i].classList.toggle("is-on", i === n);
      });
      openCard(panels[n], 0);
      if (focus) tabs[n].focus();
    };
    // Picking something yourself stops it from moving on
    var hold = function () { ws.classList.add("is-held"); };
    tabs.forEach(function (t, n) {
      t.addEventListener("click", function () { hold(); openTab(n); });
      t.addEventListener("keydown", function (e) {
        var to = { ArrowRight: n + 1, ArrowLeft: n - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (to === undefined) return;
        e.preventDefault();
        hold();
        openTab((to + tabs.length) % tabs.length, true);
      });
    });
    panels.forEach(function (panel, n) {
      Array.prototype.forEach.call(panel.querySelectorAll(".rc-wi"), function (li, k, list) {
        li.querySelector(".rc-wi__h").addEventListener("click", function () {
          hold();
          var before = this.getBoundingClientRect().top;
          openCard(panel, k);
          if (!wide.matches) window.scrollBy({ top: this.getBoundingClientRect().top - before, behavior: "instant" });
        });
        li.querySelector(".rc-wi__bar").addEventListener("animationend", function () {
          if (k + 1 < list.length) openCard(panel, k + 1); else openTab((n + 1) % panels.length);
        });
      });
    });
    new IntersectionObserver(function (es) { ws.classList.toggle("is-seen", es[es.length - 1].isIntersecting); }, { rootMargin: "-25% 0px -25% 0px" }).observe(ws.querySelector(".rc-wbox"));
  }

  // ---------- App windows on their own: each plays when it comes on screen ----------
  var plays = new IntersectionObserver(function (es) {
    es.forEach(function (e) { e.target.classList.toggle("is-seen", e.isIntersecting); });
  }, { rootMargin: "0px 0px -20% 0px" });
  all(".rc-live").forEach(function (el) { plays.observe(el); });

  // ---------- The pause buttons: one press stops everything ----------
  var btns = all(".rc-pause");
  var set = function (on) {
    paused = on;
    window.rcPaused = on;
    root.classList.toggle("rc-paused", on);
    live.forEach(function (m) { m.sync(); });
    btns.forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(on));
      btn.setAttribute("aria-label", on ? "Play motion" : "Pause motion");
      btn.title = on ? "Play motion" : "Pause motion";
    });
  };
  set(paused);
  btns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      set(!paused);
      var tab = document.querySelector(".sp-dtab.is-on");
      if (tab) tab.click(); // the open tab finishes its scene, or plays it again
    });
  });
})();
