// Sample landing page (/sample): the demo under the hero (five scenes in one pinned window that the scroll moves
// through, or taking turns on small screens), the monthly or yearly prices, and the questions that open one at a time. The page reads without this file.
(function () {
  "use strict";
  var COUNT_MS = 1200;
  var TYPE_MS = 1000;
  // While the scroll picks the scenes, each opens with the message to Tia already sent and runs a little faster, so the
  // work shows right away
  var LEAD = 1700;
  var PACE = .7;
  var HOLD_MS = 2600; // how long a finished scene stays before the next tab starts
  var SEEN = 0.35; // the demo plays while at least this much of it is on screen
  var CALM = window.matchMedia("(prefers-reduced-motion: reduce)");
  var all = function (root, sel) { return Array.prototype.slice.call(root.querySelectorAll(sel)); };

  // With room for it, the demo is pinned (the same sizes are in assets/recook/recook.css)
  var PIN = window.matchMedia("(min-width: 1101px) and (min-height: 700px)");
  var pace = function () { return PIN.matches ? PACE : 1; };
  var moment = function (ms) { return PIN.matches ? Math.max(0, ms - LEAD) * PACE : ms; }; // a scene's own time, as it plays

  // ---------- A stage plays its timeline ----------
  var fmt = function (el, n) { return (el.dataset.pre || "") + Math.round(n).toLocaleString("en-US") + (el.dataset.suf || ""); };
  var timersOf = new WeakMap();
  var later = function (stage, fn, ms) { timersOf.get(stage).push(window.setTimeout(fn, moment(ms))); };
  var stopStage = function (stage) {
    (timersOf.get(stage) || []).forEach(function (t) { window.clearTimeout(t); window.clearInterval(t); });
    timersOf.set(stage, []);
  };
  var typeOut = function (stage, el) {
    var chars = Array.from(el.dataset.type);
    var dur = (Number(el.dataset.dur) || TYPE_MS) * pace();
    var start = performance.now();
    // By the clock, not by counting ticks: on a slow computer the ticks come late, and the scene has to stay in step
    var id = window.setInterval(function () {
      var shown = Math.min(chars.length, Math.ceil((performance.now() - start) / dur * chars.length));
      el.textContent = chars.slice(0, shown).join("");
      if (shown >= chars.length) window.clearInterval(id);
    }, dur / chars.length);
    el.typing = id;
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
      if (el.hasAttribute("data-live")) { el.classList.remove("on", "off"); return; } // only while it plays
      if (el.hasAttribute("data-at")) el.classList.add("on");
      if (el.hasAttribute("data-off")) el.classList.add("off");
      if (el.dataset.type !== undefined) el.textContent = el.hasAttribute("data-clear") ? "" : el.dataset.type;
      if (el.dataset.count !== undefined) el.textContent = fmt(el, Number(el.dataset.count));
    });
  };
  var lengthOf = function (stage) {
    // The last thing to start, plus the time it takes to type out
    var ms = moment(parts(stage).reduce(function (most, el) { return Math.max(most, (Number(el.dataset.at) || 0) + (Number(el.dataset.dur) || 0)); }, 0));
    return PIN.matches ? ms : ms + HOLD_MS; // pinned, nothing comes after it by itself
  };
  // Back to the first moment, at once: without k-still the finished scene would fade out behind Tia.
  var reset = function (stage) {
    stopStage(stage);
    stage.classList.add("k-still");
    parts(stage).forEach(function (el) {
      el.classList.remove("on", "off");
      if (el.dataset.type !== undefined) el.textContent = "";
      if (el.dataset.count !== undefined) el.textContent = fmt(el, 0);
    });
    void stage.offsetWidth;
    stage.classList.remove("k-still");
  };
  var play = function (stage) {
    reset(stage);
    parts(stage).forEach(function (el) {
      if (el.hasAttribute("data-at")) {
        later(stage, function () {
          el.classList.add("on");
          if (el.dataset.type !== undefined) typeOut(stage, el);
          if (el.dataset.count !== undefined) countUp(el);
        }, Number(el.dataset.at));
      }
      if (el.hasAttribute("data-off")) later(stage, function () { el.classList.add("off"); }, Number(el.dataset.off));
      if (el.hasAttribute("data-clear")) later(stage, function () { window.clearInterval(el.typing); el.textContent = ""; }, Number(el.dataset.clear));
    });
  };

  // ---------- The demo ----------
  // With room (PIN, above) the panel stays pinned while the page scrolls through its track, and each fifth of the way shows the
  // next scene, which plays once. On smaller screens the scenes take turns by themselves.
  var track = document.querySelector(".sp-dtrack");
  var demo = document.querySelector(".sp-demo");
  var tabs = all(document, ".sp-dtab");
  var panes = all(document, ".sp-dstage");
  var stages = panes.map(function (p) { return p.querySelector(".k"); });
  stages.forEach(function (s) { timersOf.set(s, []); finish(s); });
  var current = 0;
  var next = 0;
  var inView = false;
  var still = function () { return CALM.matches; };
  var mark = function (n) {
    current = n;
    tabs.forEach(function (t, i) {
      t.classList.toggle("is-on", i === n);
      t.classList.remove("is-run");
      t.setAttribute("aria-pressed", i === n ? "true" : "false");
    });
    panes.forEach(function (p, i) { p.classList.toggle("is-on", i === n); });
  };
  // Plays scene n with its tab's bar running, and says how long it takes
  var run = function (n) {
    var ms = lengthOf(stages[n]);
    void tabs[n].offsetWidth; // restart the bar
    tabs[n].style.setProperty("--sp-run", ms + "ms");
    tabs[n].classList.add("is-run");
    play(stages[n]);
    return ms;
  };
  var show = function (n) {
    window.clearTimeout(next);
    mark(n);
    stages.forEach(function (s, i) { if (i !== n) finish(s); });
    if (still() || !inView) { finish(stages[n]); return; }
    next = window.setTimeout(function () { show((n + 1) % tabs.length); }, run(n));
  };

  // ---------- Pinned: the scroll picks the scene ----------
  var played = []; // scenes already shown on this visit: they stay finished when you scroll back
  var goal = -1; // the tab that was clicked, while the page is on its way there
  var bounds = function () {
    var top = track.getBoundingClientRect().top;
    return { gone: (parseFloat(window.getComputedStyle(demo).top) || 0) - top, room: track.offsetHeight - demo.offsetHeight };
  };
  var turnTo = function (n) {
    if (n !== current) finish(stages[current]);
    mark(n);
    if (still() || played[n]) { finish(stages[n]); return; }
    played[n] = true;
    run(n);
  };
  var follow = function () {
    if (!PIN.matches || !inView) return;
    var b = bounds();
    var n = Math.max(0, Math.min(panes.length - 1, Math.floor(b.gone / b.room * panes.length)));
    if (goal >= 0) {
      if (n !== goal) return;
      goal = -1;
    }
    if (n !== current || !played[n]) turnTo(n);
  };
  var goTo = function (n) {
    var b = bounds();
    // A little way into the scene's stretch, so a small scroll back does not leave it
    var to = window.scrollY - b.gone + b.room * (n + (n ? .25 : 0)) / panes.length;
    goal = n;
    turnTo(n);
    window.scrollTo({ top: to, behavior: still() ? "auto" : "smooth" });
  };
  // Out of sight, or changing layout: the pinned scene waits at its start, the others show how they end
  var rest = function () {
    window.clearTimeout(next);
    played = [];
    goal = -1;
    tabs.forEach(function (t) { t.classList.remove("is-run"); });
    stages.forEach(function (s, n) { if (PIN.matches && !still() && n === current) reset(s); else finish(s); });
  };
  if (demo && track && tabs.length) {
    rest();
    new IntersectionObserver(function (list) {
      var was = inView;
      inView = list[list.length - 1].isIntersecting;
      if (inView === was) return;
      if (!inView) rest(); else if (PIN.matches) follow(); else show(current);
    }, { threshold: SEEN }).observe(demo);
    var due = 0;
    window.addEventListener("scroll", function () {
      if (due) return;
      due = window.requestAnimationFrame(function () { due = 0; follow(); });
    }, { passive: true });
    // Scrolling by hand takes over from a clicked tab
    ["wheel", "touchmove", "keydown"].forEach(function (name) {
      window.addEventListener(name, function () { goal = -1; }, { passive: true });
    });
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { if (PIN.matches) goTo(i); else show(i); });
    });
    PIN.addEventListener("change", function () {
      rest();
      if (inView) { if (PIN.matches) follow(); else show(current); }
    });
  }

  // ---------- Tia looks at the pointer, as she does in the app ----------
  var LOOK = 2.6; // how far her eyes move, in her own drawing's units
  var looking = 0;
  if (demo && !CALM.matches && window.matchMedia("(hover: hover)").matches) {
    demo.addEventListener("pointermove", function (e) {
      if (looking) return;
      looking = window.requestAnimationFrame(function () {
        looking = 0;
        all(panes[current], ".tia-b").forEach(function (t) {
          var r = t.getBoundingClientRect();
          if (!r.width) return;
          var dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
          var far = Math.max(1, Math.hypot(dx, dy));
          t.style.setProperty("--ex", (dx / far * LOOK).toFixed(2) + "px");
          t.style.setProperty("--ey", (dy / far * LOOK).toFixed(2) + "px");
        });
      });
    });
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

/* The tour under "Run it in Claritia": the step changes as the page scrolls; a click on a step scrolls to it.
   Each word is split into letters so they light up one by one, the rail's marker slides to the open step and fills
   with green as you scroll through it, and each window plays its parts in order (the CSS uses --i). */
(function () {
  var tour = document.querySelector('.sp-tour');
  if (!tour) return;
  var stick = tour.querySelector('.sp-tour__stick');
  var list = tour.querySelector('.sp-tour__list');
  var rail = tour.querySelector('.sp-tour__rail');
  var steps = [].slice.call(tour.querySelectorAll('.sp-step'));
  var n = steps.length, cur = -1, mq = window.matchMedia('(min-width: 1101px)');
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');

  steps.forEach(function (s) {
    var w = s.querySelector('.sp-step__w');
    var text = w.textContent;
    w.setAttribute('aria-label', text);
    w.innerHTML = Array.from(text).map(function (ch, c) { return '<span class="ch" aria-hidden="true" style="--c:' + c + '">' + ch + '</span>'; }).join('');
    // the parts of the window, in the order they should arrive
    var parts = [].slice.call(s.querySelectorAll('.sp-ask, .sp-used, .sp-says, .sp-card, .sp-sw, .sp-who, .sp-q, .sp-voice, .sp-tbl tr, .sp-cal > div, .sp-pc, .sp-flow > *, .sp-fb > div > *, .sp-lead2, .sp-formx > *, .sp-kpis p, .sp-act'));
    parts.forEach(function (el, i) {
      el.style.setProperty('--i', i);
      if (!el.classList.contains('sp-fl') && !el.classList.contains('sp-fb')) el.classList.add('sp-k');
    });
    // big numbers count up each time their window opens
    [].slice.call(s.querySelectorAll('.sp-kpis b')).forEach(function (b) { b.dataset.to = b.textContent; });
  });

  function count(step) {
    if (calm.matches) return;
    [].slice.call(step.querySelectorAll('.sp-kpis b')).forEach(function (b, k) {
      var to = b.dataset.to, end = parseFloat(to.replace(/[^0-9.]/g, '')), pre = to.match(/^\D*/)[0];
      var t0 = performance.now() + 450 + k * 120;
      (function tick(now) {
        var p = Math.max(0, Math.min(1, (now - t0) / 1100));
        b.textContent = pre + Math.round(end * (1 - Math.pow(1 - p, 4))).toLocaleString('en-US');
        if (p < 1) requestAnimationFrame(tick); else b.textContent = to;
      })(performance.now());
    });
  }

  // the rail: its marker follows the open step while the list resizes, for a short while after each change
  var follow = 0;
  function place() {
    if (!rail || !mq.matches || cur < 0) return;
    var top = list.offsetTop, on = steps[cur];
    rail.style.setProperty('--rt', (top + steps[0].offsetTop) + 'px');
    var last = steps[n - 1];
    rail.style.setProperty('--rh', (last.offsetTop + last.offsetHeight - steps[0].offsetTop) + 'px');
    rail.style.setProperty('--iy', (on.offsetTop - steps[0].offsetTop) + 'px');
    rail.style.setProperty('--ih', on.offsetHeight + 'px');
  }
  function track() {
    var until = performance.now() + 750;
    cancelAnimationFrame(follow);
    (function loop(now) { place(); if (now < until) follow = requestAnimationFrame(loop); })(performance.now());
  }

  function show(k, part) {
    if (k !== cur) {
      tour.style.setProperty('--dir', k > cur ? 1 : -1);
      steps.forEach(function (s, j) {
        s.classList.toggle('was-on', j === cur);
        s.classList.toggle('is-on', j === k);
      });
      cur = k;
      count(steps[k]);
      track();
    }
    if (rail) rail.style.setProperty('--p', part.toFixed(3));
  }
  function span() {
    var start = tour.getBoundingClientRect().top + window.scrollY - parseFloat(getComputedStyle(stick).top || 0);
    return { start: start, len: Math.max(1, tour.offsetHeight - stick.offsetHeight) };
  }
  function update() {
    if (!mq.matches) return;
    var g = span(), p = Math.min(.9999, Math.max(0, (window.scrollY - g.start) / g.len)) * n;
    show(Math.floor(p), p - Math.floor(p));
  }
  function go(k) {
    var g = span();
    window.scrollTo({ top: g.start + (k + .05) / n * g.len, behavior: calm.matches ? 'auto' : 'smooth' });
  }
  steps.forEach(function (s, k) { s.querySelector('.sp-step__h').addEventListener('click', function () { if (mq.matches) go(k); }); });

  // on phones every step is open; each window plays once it scrolls into view
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (mq.matches || !e.isIntersecting) return;
        e.target.classList.add('is-on');
        count(e.target);
        io.unobserve(e.target);
      });
    }, { threshold: .3 });
    steps.forEach(function (s) { io.observe(s); });
  }
  mq.addEventListener('change', function () { cur = -1; steps.forEach(function (s, j) { s.classList.toggle('is-on', j === 0 || !mq.matches); }); update(); });

  // the open window leans a little toward the pointer
  if (!calm.matches) {
    stick.addEventListener('pointermove', function (e) {
      var r = stick.getBoundingClientRect();
      stick.style.setProperty('--mx', ((e.clientX - r.left) / r.width - .5).toFixed(3));
      stick.style.setProperty('--my', ((e.clientY - r.top) / r.height - .5).toFixed(3));
    });
    stick.addEventListener('pointerleave', function () { stick.style.setProperty('--mx', 0); stick.style.setProperty('--my', 0); });
  }

  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', function () { update(); place(); });
  if (document.fonts) document.fonts.ready.then(place);
  var hit = location.hash && steps.filter(function (s) { return '#' + s.id === location.hash; })[0];
  if (hit && mq.matches) setTimeout(function () { go(steps.indexOf(hit)); }, 50);
  if (mq.matches) { steps[0].classList.remove('is-on'); update(); }
})();

/* Motion across the home page. Nothing here hides content unless this script runs with motion allowed, so the page
   reads the same without it: headings rise word by word, text and cards rise in turn, the difference draws itself
   and sends signals down its wires, cards catch the pointer, prices roll and the integration rows lean into scrolling. */
(function () {
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (calm.matches || !('IntersectionObserver' in window)) return;
  var root = document.querySelector('.sp');
  if (!root) return;
  var all = function (el, sel) { return [].slice.call(el.querySelectorAll(sel)); };
  document.documentElement.classList.add('sp-fxon');

  // Split a heading's words into spans that can rise; logos with a word stay together, the rotating hero words stay whole.
  function split(h) {
    var w = 0;
    function walk(node) {
      [].slice.call(node.childNodes).forEach(function (c) {
        if (c.nodeType === 3) {
          var frag = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            var o = document.createElement('span'), i = document.createElement('span');
            o.className = 'sp-wd'; o.style.setProperty('--w', w++); i.textContent = part; o.appendChild(i); frag.appendChild(o);
          });
          c.parentNode.replaceChild(frag, c);
        } else if (c.nodeType === 1) {
          if (c.matches('.sp-word, .sp-rot, br')) {
            if (c.matches('br')) return;
            var o = document.createElement('span'), i = document.createElement('span');
            o.className = 'sp-wd'; o.style.setProperty('--w', w++); c.parentNode.replaceChild(o, c); i.appendChild(c); o.appendChild(i);
            if (c.matches('.sp-rot')) { o.style.display = 'block'; i.style.display = 'block'; }
          } else walk(c);
        }
      });
    }
    walk(h);
    h.classList.add('sp-words');
  }
  var heads = all(root, '.sp-h1, .sp-h2, .sp-hx');
  heads.forEach(split);

  // Text, buttons and cards, numbered within their group so they arrive one after another.
  var groups = [
    ['.sp-pill, .sp-hero .sp-lead, .sp-hero .sp-cta', false],
    ['.sp-split__t .sp-lead, .sp-agents > .sp-frame > .sp-lead, .sp-agents > .sp-frame > .sp-cta, .sp-head .sp-lead, .sp-head .sp-cta, .sp-head .sp-switch, .sp-faq .sp-lead, .sp-faq .sp-cta, .sp-end__t .sp-lead, .sp-end__t .sp-cta, .sp-stack .sp-cta, .sp-more', false],
    ['.sp-diffbox, .sp-box, .sp-plan, .sp-planx p, .sp-post, .sp-faq__i, .su-c', true]
  ];
  var watched = [];
  groups.forEach(function (g) {
    all(root, g[0]).forEach(function (el) {
      if (el.closest('.sp-tour')) return;
      var sibs = [].slice.call(el.parentNode.children).filter(function (x) { return x.matches(g[0]); });
      el.style.setProperty('--d', sibs.indexOf(el));
      el.classList.add('sp-rv');
      if (g[1]) el.classList.add('sp-rv--card');
      watched.push(el);
    });
  });
  // The difference: number the targets, and lay a moving signal over every wire.
  var diff = root.querySelector('.sp-diff');
  if (diff) {
    all(diff, '.sp-diffbox').forEach(function (box) { all(box, '.sp-to').forEach(function (t, k) { t.style.setProperty('--d', k); }); });
    all(diff, '.sp-wires').forEach(function (svg) {
      all(svg, 'path').forEach(function (p, k) {
        var q = p.cloneNode();
        q.setAttribute('class', ('sp-pulse ' + (p.getAttribute('class') || '')).trim());
        q.setAttribute('pathLength', '100');
        q.style.setProperty('--d', k);
        svg.appendChild(q);
      });
    });
    watched.push(diff);
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('is-in');
      io.unobserve(e.target);
    });
  }, { threshold: .12, rootMargin: '0px 0px -6% 0px' });
  heads.concat(watched).forEach(function (el) { io.observe(el); });

  // Cards catch the pointer: a soft light under it, and the workspace cards tip toward it.
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)');
  if (fine.matches) {
    all(root, '.sp-box, .sp-plan, .sp-post').forEach(function (card) {
      var tilt = card.classList.contains('sp-box');
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.style.setProperty('--hx', (x * 100).toFixed(1) + '%');
        card.style.setProperty('--hy', (y * 100).toFixed(1) + '%');
        if (tilt) { card.style.setProperty('--rx', ((.5 - y) * 4).toFixed(2) + 'deg'); card.style.setProperty('--ry', ((x - .5) * 5).toFixed(2) + 'deg'); }
      });
      card.addEventListener('pointerleave', function () { card.style.setProperty('--rx', '0deg'); card.style.setProperty('--ry', '0deg'); });
    });
  }

  // Prices roll from the old number to the new one when you switch between monthly and yearly.
  all(root, '.sp-switch button').forEach(function (b) {
    b.addEventListener('click', function () {
      var key = b.dataset.bill, other = key === 'm' ? 'y' : 'm';
      all(root, '.sp-plan__price b').forEach(function (p, k) {
        var from = parseFloat(p.dataset[other].replace(/[^0-9.]/g, '')), to = parseFloat(p.dataset[key].replace(/[^0-9.]/g, ''));
        if (from === to) return;
        p.classList.remove('is-roll'); void p.offsetWidth; p.classList.add('is-roll');
        var t0 = performance.now() + k * 60;
        (function tick(now) {
          var q = Math.max(0, Math.min(1, (now - t0) / 600));
          p.textContent = '$' + Math.round(from + (to - from) * (1 - Math.pow(1 - q, 3)));
          if (q < 1) requestAnimationFrame(tick); else p.textContent = p.dataset[key];
        })(performance.now());
      });
    });
  });

  // The integration rows speed up with your scrolling, then ease back to their own pace.
  var rows = all(root, '.sp-marq__t').map(function (t) { return t.getAnimations ? t.getAnimations()[0] : null; }).filter(Boolean);
  if (rows.length) {
    var lastY = window.scrollY, boost = 0, running = false;
    var spin = function () {
      boost *= .92;
      rows.forEach(function (a) { a.playbackRate = 1 + boost; });
      if (boost > .02) requestAnimationFrame(spin); else { running = false; rows.forEach(function (a) { a.playbackRate = 1; }); }
    };
    window.addEventListener('scroll', function () {
      var y = window.scrollY;
      boost = Math.min(6, boost + Math.abs(y - lastY) / 60);
      lastY = y;
      if (!running) { running = true; requestAnimationFrame(spin); }
    }, { passive: true });
  }
})();
