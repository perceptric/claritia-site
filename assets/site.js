// Header menus, the phone menu, scroll reveals, the pricing switch and the nav and footer motion. No library
// beyond the Hairline engine in assets/hairline, which loads only when the footer comes near.
(function () {
  // Scroll reveals. These run first and mark the page with rv-on; without it, a timer in the head shows everything.
  var reveals = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) {
    reveals.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        io.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }
  document.documentElement.classList.add("rv-on");
})();

(function () {
  var header = document.querySelector(".site-header");
  if (!header) return;

  // The header gets its hairline once the page scrolls.
  var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 4); };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Product and Resources menus: hover on a mouse, click anywhere, Esc or a click outside to close.
  var groups = Array.prototype.slice.call(header.querySelectorAll(".nav__group"));
  var hoverable = window.matchMedia("(hover: hover) and (pointer: fine)");
  var timer;
  function setOpen(group, open) {
    group.classList.toggle("is-open", open);
    group.querySelector(".nav__trigger").setAttribute("aria-expanded", open ? "true" : "false");
  }
  function closeAll(except) { groups.forEach(function (g) { if (g !== except) setOpen(g, false); }); }

  groups.forEach(function (group) {
    var trigger = group.querySelector(".nav__trigger");
    trigger.addEventListener("click", function () {
      var open = !group.classList.contains("is-open");
      closeAll(group);
      setOpen(group, open);
    });
    group.addEventListener("mouseenter", function () {
      if (!hoverable.matches) return;
      clearTimeout(timer);
      timer = setTimeout(function () { closeAll(group); setOpen(group, true); }, 120);
    });
    group.addEventListener("mouseleave", function () {
      if (!hoverable.matches) return;
      clearTimeout(timer);
      timer = setTimeout(function () { setOpen(group, false); }, 160);
    });
    group.addEventListener("keydown", function (e) {
      var items = Array.prototype.slice.call(group.querySelectorAll(".nav__panel a"));
      var i = items.indexOf(document.activeElement);
      if (e.key === "ArrowDown") {
        e.preventDefault();
        setOpen(group, true);
        items[Math.min(i + 1, items.length - 1)].focus();
      } else if (e.key === "ArrowUp" && i > -1) {
        e.preventDefault();
        if (i === 0) trigger.focus(); else items[i - 1].focus();
      }
    });
    group.addEventListener("focusout", function (e) {
      if (!group.contains(e.relatedTarget)) setOpen(group, false);
    });
  });

  document.addEventListener("click", function (e) {
    if (!e.target.closest(".nav__group")) closeAll();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var open = groups.filter(function (g) { return g.classList.contains("is-open"); })[0];
    closeAll();
    if (open) open.querySelector(".nav__trigger").focus();
    if (header.classList.contains("is-open")) toggleSheet(false);
  });

  // Phone menu
  var menuBtn = header.querySelector(".menu-btn");
  function toggleSheet(open) {
    header.classList.toggle("is-open", open);
    document.body.classList.toggle("is-locked", open);
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  }
  if (menuBtn) {
    menuBtn.addEventListener("click", function () { toggleSheet(!header.classList.contains("is-open")); });
    document.querySelectorAll(".sheet a").forEach(function (a) {
      a.addEventListener("click", function () { toggleSheet(false); });
    });
    var wide = window.matchMedia("(min-width: 1024px)");
    var onWide = function (m) { if (m.matches) toggleSheet(false); };
    if (wide.addEventListener) wide.addEventListener("change", onWide); else if (wide.addListener) wide.addListener(onWide);
  }
})();

// Pricing: monthly or yearly.
(function () {
  var plans = document.querySelector("[data-bill]");
  if (!plans) return;
  var btns = Array.prototype.slice.call(plans.querySelectorAll("button"));
  btns.forEach(function (b) {
    b.addEventListener("click", function () {
      var yearly = b.getAttribute("data-bill-to") === "yearly";
      document.getElementById("pricing").classList.toggle("is-yearly", yearly);
      btns.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    });
  });
})();

// Cookie consent. The site only needs one cookie of its own (this choice). Any analytics tag must be written as
// <script type="text/plain" data-consent="analytics" data-src="..."> (or with inline code): it runs only after a yes.
// Other code can read window.claritiaConsent.get() or listen for the "claritia:consent" event.
(function () {
  var NAME = "cl_consent", YEAR = 31536000;
  function read() {
    var m = document.cookie.match(/(?:^|;\s*)cl_consent=([^;]*)/);
    if (!m) return null;
    var v = decodeURIComponent(m[1]).split(".");
    return v[0] === "v1" ? { analytics: v[1] === "a1" } : null;
  }
  function write(c) {
    document.cookie = NAME + "=" + encodeURIComponent("v1." + (c.analytics ? "a1" : "a0")) + "; Max-Age=" + YEAR + "; Path=/; SameSite=Lax" + (location.protocol === "https:" ? "; Secure" : "");
  }
  function run(c) {
    document.querySelectorAll('script[type="text/plain"][data-consent]').forEach(function (s) {
      if (!c[s.getAttribute("data-consent")] || s.hasAttribute("data-ran")) return;
      s.setAttribute("data-ran", "");
      var n = document.createElement("script");
      if (s.getAttribute("data-src")) { n.src = s.getAttribute("data-src"); n.async = true; } else { n.text = s.text; }
      s.parentNode.insertBefore(n, s.nextSibling);
    });
    document.dispatchEvent(new CustomEvent("claritia:consent", { detail: c }));
  }

  var box = null;
  function close() { if (box) { box.remove(); box = null; } }
  function choose(c) { write(c); close(); run(c); }
  function open(showChoices) {
    close();
    var now = read() || { analytics: false };
    box = document.createElement("section");
    box.className = "consent";
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", "Cookie choices");
    box.innerHTML =
      '<p class="consent__title">Cookies on Claritia</p>' +
      '<p class="consent__text">We use the cookies the site needs to work. With your OK, we\'ll also use analytics cookies to see which pages help. You can change this any time with Cookie settings at the bottom of the page. <a href="/privacy#cookies">Privacy</a></p>' +
      '<div class="consent__choices"' + (showChoices ? "" : " hidden") + '>' +
        '<label class="consent__row"><span><b>Needed</b><small>Keeps the site working and remembers this choice. Always on.</small></span><input type="checkbox" checked disabled></label>' +
        '<label class="consent__row"><span><b>Analytics</b><small>Counts visits and clicks so we can improve the site. Nothing is sold.</small></span><input type="checkbox" id="consent-analytics"' + (now.analytics ? " checked" : "") + '></label>' +
      '</div>' +
      '<div class="consent__actions">' +
        '<button type="button" class="btn btn--outline" data-c="reject">Reject all</button>' +
        '<button type="button" class="btn btn--primary" data-c="accept">Accept all</button>' +
        '<button type="button" class="btn btn--plain consent__more" data-c="' + (showChoices ? "save" : "choose") + '">' + (showChoices ? "Save choices" : "Choose") + '</button>' +
      '</div>';
    document.body.appendChild(box);
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-c]");
      if (!b) return;
      var k = b.getAttribute("data-c");
      if (k === "accept") choose({ analytics: true });
      else if (k === "reject") choose({ analytics: false });
      else if (k === "save") choose({ analytics: box.querySelector("#consent-analytics").checked });
      else {
        box.querySelector(".consent__choices").hidden = false;
        b.setAttribute("data-c", "save");
        b.textContent = "Save choices";
        box.querySelector("#consent-analytics").focus();
      }
    });
  }

  window.claritiaConsent = { get: read, open: function () { open(true); } };

  // A Cookie settings link beside Privacy and Terms on every page.
  var legal = document.querySelector('.site-footer__base nav[aria-label="Legal"]');
  if (legal) {
    var link = document.createElement("button");
    link.type = "button";
    link.className = "consent__link";
    link.textContent = "Cookie settings";
    link.addEventListener("click", function () { open(true); var a = box && box.querySelector("#consent-analytics"); if (a) a.focus(); });
    legal.insertBefore(link, legal.children[2] || null);
  }

  var saved = read();
  if (saved) run(saved);
  else open(false);
})();

// No lone word on the last line. CSS keeps most text from ending on one word (text-wrap: pretty and balance in
// site.css); this catches what the browser leaves, like two-line paragraphs and browsers without text-wrap: the last
// two words of each paragraph, item, cell or link list entry share a no-break space, even when the last word sits in
// a link or ends in a period of its own. Short words only, so nothing gets too wide to wrap.
(function () {
  var SEL = "p, li, td, th, dd, figcaption, blockquote, summary, h1, h2, h3, h4, h5, h6, .tcard__blurb";
  var SKIP = "header, button, pre, code, [contenteditable], .nw";
  document.querySelectorAll(SEL).forEach(function (el) {
    if (el.closest(SKIP) || el.textContent.trim().split(/\s+/).length < 3) return;
    var nodes = [], walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n;
    while ((n = walk.nextNode())) nodes.push(n);
    // From the end: skip trailing spaces, then the last word (it may run across nodes), then glue the space before it.
    var tail = "", seenWord = false;
    for (var k = nodes.length - 1; k >= 0; k--) {
      var t = nodes[k].nodeValue;
      // A blank node between two elements is layout, not a word gap: gluing it would add a grid or flex item.
      if (!t.trim()) { if (seenWord) return; continue; }
      for (var j = t.length - 1; j >= 0; j--) {
        var c = t.charAt(j);
        if (c === "\u00a0" && seenWord) return; // done already
        if (/\s/.test(c) && c !== "\u00a0") {
          if (!seenWord) continue;
          var before = (t.slice(0, j) + "").split(/\s+/).pop();
          if (tail.length > 14 || before.length + tail.length > 24) return;
          nodes[k].nodeValue = t.slice(0, j) + "\u00a0" + t.slice(j + 1);
          return;
        }
        seenWord = true;
        tail = c + tail;
      }
    }
  });
})();

// Nav glide: one soft pill follows the pointer between items, and rests on an open menu's trigger.
(function () {
  var list = document.querySelector(".site-header .nav");
  if (!list || !window.matchMedia("(hover: hover)").matches) return;
  var glide = document.createElement("span");
  glide.className = "nav__glide";
  glide.setAttribute("aria-hidden", "true");
  list.appendChild(glide);
  list.classList.add("has-glide");
  var items = Array.prototype.slice.call(list.querySelectorAll(".nav__link, .nav__trigger"));
  var to = function (el) {
    var snap = !glide.classList.contains("is-on");
    if (snap) glide.style.transition = "none";
    var base = (glide.offsetParent || document.body).getBoundingClientRect(), r = el.getBoundingClientRect();
    glide.style.width = r.width + "px";
    glide.style.transform = "translate(" + (r.left - base.left) + "px, " + (r.top - base.top) + "px)";
    if (snap) { void glide.offsetWidth; glide.style.transition = ""; }
    glide.classList.add("is-on");
  };
  var rest = function () {
    var open = list.querySelector(".nav__group.is-open .nav__trigger");
    if (open) to(open); else glide.classList.remove("is-on");
  };
  items.forEach(function (el) {
    el.addEventListener("mouseenter", function () { to(el); });
    el.addEventListener("focus", function () { if (el.matches(":focus-visible")) to(el); });
  });
  list.addEventListener("mouseleave", function () { setTimeout(rest, 0); });
  list.addEventListener("focusout", function () { setTimeout(function () { if (!list.contains(document.activeElement)) rest(); }, 0); });
  document.addEventListener("click", function () { setTimeout(rest, 0); });
  // Menu rows ease in one after another: each row learns its place.
  list.querySelectorAll(".nav__panel").forEach(function (panel) {
    panel.querySelectorAll("a").forEach(function (a, n) { a.style.setProperty("--i", Math.min(n, 10)); });
  });
})();

// Footer and the Try-for-free band: things rise in once when they first show, and the Slot figure
// loads when either comes near. Everything here waits for IntersectionObserver; without it, nothing hides.
(function () {
  if (!("IntersectionObserver" in window)) return;
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var once = function (el, margin, fn) {
    var done = false, ticking = false;
    var go = function () {
      if (done) return;
      done = true;
      io.disconnect();
      window.removeEventListener("scroll", onScroll);
      fn();
    };
    var io = new IntersectionObserver(function (es) {
      if (es.some(function (e) { return e.isIntersecting; })) go();
    }, { rootMargin: margin });
    // A jump past it (a link to the footer, the End key) never crosses into view, so the page checks on scroll too.
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () { ticking = false; if (el.getBoundingClientRect().top < window.innerHeight) go(); });
    };
    io.observe(el);
    window.addEventListener("scroll", onScroll, { passive: true });
  };

  // The footer: columns, then the big wordmark letter by letter.
  var foot = document.querySelector(".site-footer");
  if (foot) {
    foot.classList.add("fx");
    once(foot, "0px 0px -10% 0px", function () { foot.classList.add("is-in"); });
    var word = foot.querySelector(".site-footer__word");
    if (word) once(word, "0px 0px -5% 0px", function () {
      foot.classList.add("is-word");
      setTimeout(function () { foot.classList.add("is-settled"); }, 1400);
    });
  }

  // The band: text and cards ease in, and the numbers count up to what they say.
  var band = document.querySelector(".sp-end");
  if (band) {
    band.classList.add("fx");
    once(band, "0px 0px -12% 0px", function () {
      band.classList.add("is-in");
      setTimeout(function () { band.classList.add("is-settled"); }, 1200);
      if (still) return;
      band.querySelectorAll("[data-countup]").forEach(function (el) {
        var m = /^([\d,]+)(.*)$/.exec(el.textContent), t0 = null;
        if (!m) return;
        var to = Number(m[1].replace(/,/g, "")), rest = m[2];
        var step = function (now) {
          if (t0 === null) t0 = now;
          var k = Math.min(1, (now - t0) / 1100), e = 1 - Math.pow(1 - k, 3);
          el.textContent = Math.round(to * e).toLocaleString("en-US") + rest;
          if (k < 1) requestAnimationFrame(step);
        };
        el.textContent = "0" + rest;
        setTimeout(function () { requestAnimationFrame(step); }, 300);
      });
    });
  }

  // The band's stage leans toward the pointer on a soft spring: the orbits tilt, the figure drifts a few pixels.
  var stage = band && band.querySelector(".sp-end__stage");
  if (stage && !still && window.matchMedia("(hover: hover)").matches) {
    var orbits = stage.querySelector(".sp-end__orbits"), fig = stage.querySelector(".sp-end__figure");
    var tx = 0, ty = 0, x = 0, y = 0, raf = 0;
    var step = function () {
      x += (tx - x) * 0.08; y += (ty - y) * 0.08;
      orbits.style.setProperty("--ry", (x * 7).toFixed(2) + "deg");
      orbits.style.setProperty("--tilt", (64 - y * 6).toFixed(2) + "deg");
      fig.style.setProperty("--fx", (x * 8).toFixed(1) + "px");
      fig.style.setProperty("--fy", (y * 6).toFixed(1) + "px");
      raf = Math.abs(tx - x) + Math.abs(ty - y) > 0.001 ? requestAnimationFrame(step) : 0;
    };
    var kick = function () { if (!raf) raf = requestAnimationFrame(step); };
    band.addEventListener("pointermove", function (e) {
      var r = stage.getBoundingClientRect();
      tx = Math.max(-1, Math.min(1, (e.clientX - r.left) / r.width * 2 - 1));
      ty = Math.max(-1, Math.min(1, (e.clientY - r.top) / r.height * 2 - 1));
      kick();
    });
    band.addEventListener("pointerleave", function () { tx = 0; ty = 0; kick(); });
  }

  // The Slot figure, drawn with Hairline into every [data-slot-figure] that is showing.
  var hosts = Array.prototype.slice.call(document.querySelectorAll("[data-slot-figure]")).filter(function (h) {
    return h.getClientRects().length > 0 && !document.body.classList.contains("rc"); // laid out, and not the home page, which draws an envelope
  });
  if (!hosts.length) return;
  var figure = null, waiting = [], loading = false;
  var say = function (cap, v) {
    if (!cap) return;
    var p = String(v).split(" ");
    var day = function (d) { return d.charAt(0).toUpperCase() + d.slice(1); };
    cap.textContent = v === "rest" ? "Booked for Tue at 11:00" : "Book " + day(p[0]) + " at " + p[1];
  };
  var draw = function (host) {
    var HL = window.HL;
    HL.inject(document);
    host.setAttribute("data-hairline", figure.name);
    var svg = HL.mk("svg", { viewBox: "0 0 400 320", "aria-hidden": "true" }, host);
    var cap = host.parentNode.querySelector("[data-slot-caption]"), text = "";
    var read = { get textContent() { return text; }, set textContent(v) { text = String(v); say(cap, text); } };
    figure.mount({ stage: host, svg: svg, read: read }, figure.range[1]);
    // One lap the first time it shows, so the figure says what it does; a real pointer takes over at once.
    if (figure.tour) {
      var lap = HL.tour(host, figure.tour, function (n) { if (n === figure.tour.length - 1 && lap) lap.stop(); });
    }
  };
  // The figure's module runs once, however many hosts there are, so it hands its figure here and every host draws it.
  window.hairline = function (f) { figure = f; waiting.forEach(draw); waiting = []; };
  var load = function () {
    if (loading) return;
    loading = true;
    var k = document.createElement("script");
    k.src = "/assets/hairline/kernel.js?v=1";
    k.onload = function () {
      var f = document.createElement("script");
      f.type = "module";
      f.src = "/assets/hairline/slot.js?v=1";
      document.head.appendChild(f);
    };
    document.head.appendChild(k);
  };
  hosts.forEach(function (host) {
    once(host, "400px 0px", function () {
      if (figure) draw(host); else { waiting.push(host); load(); }
    });
  });
})();
