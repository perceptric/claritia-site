// Sample landing page (/sample): the demo under the hero (five tabs, each plays its scene and then hands over to the
// next), the monthly or yearly prices, and the questions that open one at a time. The page reads without this file.
(function () {
  "use strict";
  var COUNT_MS = 1200;
  var TYPE_MS = 1000;
  var HOLD_MS = 2600; // how long a finished scene stays before the next tab starts
  var POP_MS = 2400; // how long a window from another app (Gmail, LinkedIn, Analytics) stays on top
  var POPS = ".k-win, .k-slack, .k-toast";
  var SEEN = 0.35; // the demo plays while at least this much of it is on screen
  var CALM = window.matchMedia("(prefers-reduced-motion: reduce)");
  var all = function (root, sel) { return Array.prototype.slice.call(root.querySelectorAll(sel)); };

  // ---------- A stage plays its timeline ----------
  var fmt = function (el, n) { return (el.dataset.pre || "") + Math.round(n).toLocaleString("en-US") + (el.dataset.suf || ""); };
  var timersOf = new WeakMap();
  var later = function (stage, fn, ms) { timersOf.get(stage).push(window.setTimeout(fn, ms)); };
  var stopStage = function (stage) {
    (timersOf.get(stage) || []).forEach(function (t) { window.clearTimeout(t); window.clearInterval(t); });
    timersOf.set(stage, []);
  };
  var typeOut = function (stage, el) {
    var chars = Array.from(el.dataset.type);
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
    all(stage, POPS).forEach(function (el) { el.classList.add("k-pop", "k-pop--gone"); });
  };
  var lengthOf = function (stage) {
    var last = parts(stage).reduce(function (most, el) { return Math.max(most, Number(el.dataset.at) || 0); }, 0);
    var popsEnd = all(stage, POPS).reduce(function (most, el) { return Math.max(most, (Number(el.dataset.at) || 0) + POP_MS); }, 0);
    return Math.max(last, popsEnd) + HOLD_MS;
  };
  var play = function (stage) {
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
    all(stage, POPS).forEach(function (el) {
      el.classList.add("k-pop");
      el.classList.remove("k-pop--gone");
      later(stage, function () { el.classList.add("k-pop--gone"); }, (Number(el.dataset.at) || 0) + POP_MS);
    });
  };

  // ---------- The demo: tabs above one stage at a time ----------
  var demo = document.querySelector(".sp-demo");
  var tabs = all(document, ".sp-dtab");
  var panes = all(document, ".sp-dstage");
  var stages = panes.map(function (p) { return p.querySelector(".k"); });
  stages.forEach(function (s) { timersOf.set(s, []); finish(s); });
  var current = 0;
  var next = 0;
  var inView = false;
  var show = function (n) {
    current = n;
    window.clearTimeout(next);
    tabs.forEach(function (t, i) {
      t.classList.toggle("is-on", i === n);
      t.classList.remove("is-run");
      t.setAttribute("aria-pressed", i === n ? "true" : "false");
    });
    panes.forEach(function (p, i) { p.classList.toggle("is-on", i === n); });
    stages.forEach(function (s, i) { if (i !== n) finish(s); });
    if (CALM.matches || !inView) { finish(stages[n]); return; }
    var ms = lengthOf(stages[n]);
    void tabs[n].offsetWidth; // restart the bar
    tabs[n].style.setProperty("--sp-run", ms + "ms");
    tabs[n].classList.add("is-run");
    play(stages[n]);
    next = window.setTimeout(function () { show((n + 1) % tabs.length); }, ms);
  };
  tabs.forEach(function (t, i) { t.addEventListener("click", function () { show(i); }); });
  if (demo && tabs.length) {
    new IntersectionObserver(function (list) {
      list.forEach(function (e) {
        var was = inView;
        inView = e.isIntersecting;
        if (inView && !was) show(current);
        if (!inView && was) { window.clearTimeout(next); tabs[current].classList.remove("is-run"); finish(stages[current]); }
      });
    }, { threshold: SEEN }).observe(demo);
  }

  // ---------- Hero: the words after "for" take turns ----------
  var WORD_MS = 2200; // how long each pair of words stays
  var SWAP_MS = 250; // matches the fade in sample.css
  var slots = all(document, ".sp-rot__w");
  if (slots.length && !CALM.matches) {
    var turn = 0;
    window.setInterval(function () {
      turn += 1;
      slots.forEach(function (w) {
        var words = w.dataset.words.split("|");
        w.classList.add("is-out");
        window.setTimeout(function () { w.textContent = words[turn % words.length]; w.classList.remove("is-out"); }, SWAP_MS);
      });
    }, WORD_MS);
  }

  // ---------- Prices: monthly or yearly ----------
  var bills = all(document, ".sp-switch button");
  bills.forEach(function (b) {
    b.addEventListener("click", function () {
      var key = b.dataset.bill;
      bills.forEach(function (x) { x.classList.toggle("is-on", x === b); x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      all(document, ".sp-plan__price b").forEach(function (p) { p.textContent = p.dataset[key]; });
    });
  });

  // ---------- Questions: one open at a time ----------
  var faqs = all(document, ".sp-faq__i");
  faqs.forEach(function (item) {
    item.querySelector(".sp-faq__q").addEventListener("click", function () {
      var opening = !item.classList.contains("is-open");
      faqs.forEach(function (other) {
        var open = other === item && opening;
        other.classList.toggle("is-open", open);
        other.querySelector(".sp-faq__q").setAttribute("aria-expanded", open ? "true" : "false");
      });
    });
  });
})();

/* The tour under "Run it in Claritia": the step changes as the page scrolls; a click on a step scrolls to it. */
(function () {
  var tour = document.querySelector('.sp-tour');
  if (!tour) return;
  var stick = tour.querySelector('.sp-tour__stick');
  var steps = [].slice.call(tour.querySelectorAll('.sp-step'));
  var n = steps.length, cur = -1, mq = window.matchMedia('(min-width: 1101px)');
  function span() {
    var start = tour.getBoundingClientRect().top + window.scrollY - parseFloat(getComputedStyle(stick).top || 0);
    return { start: start, len: Math.max(1, tour.offsetHeight - stick.offsetHeight) };
  }
  function show(k, part) {
    if (k !== cur) { steps.forEach(function (s, j) { s.classList.toggle('is-on', j === k); }); cur = k; }
    steps[k].style.setProperty('--p', Math.round(part * 100) + '%');
  }
  function update() {
    if (!mq.matches) return;
    var g = span(), p = Math.min(.9999, Math.max(0, (window.scrollY - g.start) / g.len)) * n;
    show(Math.floor(p), p - Math.floor(p));
  }
  function go(k) {
    var g = span();
    window.scrollTo({ top: g.start + (k + .05) / n * g.len, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }
  steps.forEach(function (s, k) { s.querySelector('.sp-step__h').addEventListener('click', function () { if (mq.matches) go(k); }); });
  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  var hit = location.hash && steps.filter(function (s) { return '#' + s.id === location.hash; })[0];
  if (hit && mq.matches) setTimeout(function () { go(steps.indexOf(hit)); }, 50);
  update();
})();
