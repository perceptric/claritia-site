// A workflow template's page (tools/workflows.py): its form and emails behind tabs, each email live in place of its picture
// once it's opened, and the schedule beside them, whose rows open the same tabs. Without this file every part shows, one
// under the other.
(function () {
  var box = document.querySelector("[data-wflow]");
  if (!box) return;
  var all = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var tabs = all("[data-tab]", box), panes = all("[data-pane]", box), rows = all("[data-open]");

  // The email itself, as tall as it is, so the page scrolls and the email doesn't. No scripts run in it.
  function live(pane) {
    var stage = pane.querySelector("[data-mail]");
    if (!stage) return;
    var url = stage.getAttribute("data-mail");
    stage.removeAttribute("data-mail");
    fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (html) {
      var frame = document.createElement("iframe");
      frame.title = "The email";
      frame.setAttribute("sandbox", "allow-same-origin");
      frame.setAttribute("scrolling", "no");
      frame.tabIndex = -1;
      frame.style.height = stage.offsetHeight + "px";
      function fit() {
        var d = frame.contentDocument, el = d && d.body && d.body.firstElementChild;
        if (el && el.getBoundingClientRect().height) frame.style.height = Math.ceil(el.getBoundingClientRect().height) + "px";
      }
      frame.addEventListener("load", function () {
        var d = frame.contentDocument;
        if (!d || !d.body || !d.body.firstElementChild) return;
        stage.classList.add("is-live");
        fit();
        if (window.ResizeObserver) new frame.contentWindow.ResizeObserver(fit).observe(d.body.firstElementChild);
      });
      // The site is light, so the email is too, and its links open nothing here.
      frame.srcdoc = html.replace(/@media \(prefers-color-scheme:dark\)/g, "@media not all").replace(/ and \(prefers-color-scheme:dark\)/g, " and (max-width:0)")
        .replace("</head>", "<style>html{color-scheme:light}a{pointer-events:none}</style></head>");
      stage.appendChild(frame);
    }).catch(function () { /* the picture stays */ });
  }

  function open(k, first) {
    tabs.forEach(function (t) {
      var on = t.getAttribute("data-tab") === k;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      // On a phone the tabs scroll sideways; the picked one stays in view.
      if (on && !first) t.parentElement.parentElement.scrollTo({ left: t.offsetLeft - 40, behavior: "smooth" });
    });
    panes.forEach(function (p) {
      var on = p.getAttribute("data-pane") === k;
      p.hidden = !on;
      p.classList.toggle("is-new", on && !first);
      if (on) live(p);
    });
    rows.forEach(function (r) { r.parentElement.classList.toggle("is-on", r.getAttribute("data-open") === k); });
  }
  panes.forEach(function (p) { p.setAttribute("role", "tabpanel"); p.setAttribute("aria-labelledby", "tab-" + p.getAttribute("data-pane")); });
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { open(t.getAttribute("data-tab")); });
    t.addEventListener("keydown", function (e) {
      var to = e.key === "ArrowRight" ? tabs[(i + 1) % tabs.length] : e.key === "ArrowLeft" ? tabs[(i - 1 + tabs.length) % tabs.length] : e.key === "Home" ? tabs[0] : e.key === "End" ? tabs[tabs.length - 1] : null;
      if (!to) return;
      e.preventDefault();
      to.focus();
      open(to.getAttribute("data-tab"));
    });
  });
  rows.forEach(function (r) {
    r.addEventListener("click", function () {
      open(r.getAttribute("data-open"));
      var top = box.getBoundingClientRect().top;
      // Beside the pictures the page stays put; under them, or once their top has scrolled away, it goes back up.
      if (top < 0 || top > innerHeight * 0.7) box.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    });
  });
  var hash = location.hash.slice(1);
  open(tabs.some(function (t) { return t.getAttribute("data-tab") === hash; }) ? hash : tabs[0].getAttribute("data-tab"), true);

  var plan = document.querySelector("[data-wplan]");
  if (!("IntersectionObserver" in window)) plan.classList.add("is-go");
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.disconnect(); plan.classList.add("is-go"); } }); }, { threshold: 0.05 });
    io.observe(plan);
  }
  // The choices arrive as they come into view. The styles play through once, about a second each, and end on the workflow's
  // own; touching a picker stops that, and so does asking for less motion.
  var cards = all("[data-wset] > li");
  if (!("IntersectionObserver" in window)) cards.forEach(function (c) { c.classList.add("is-go"); });
  else {
    var seen = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        seen.unobserve(e.target);
        e.target.classList.add("is-go");
        if (e.target.hasAttribute("data-wstyle")) play(e.target);
      });
    }, { threshold: 0.35 });
    cards.forEach(function (c) { seen.observe(c); });
  }
  function play(card) {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var radios = all("input", card), at = 0, stopped = false, stop = function () { stopped = true; };
    ["pointerdown", "keydown", "focusin"].forEach(function (k) { card.addEventListener(k, stop, { once: true }); });
    (function next() {
      setTimeout(function () {
        if (stopped) return;
        at = (at + 1) % radios.length;
        radios[at].checked = true;
        if (at) next();
      }, at ? 950 : 1100);
    })();
  }

  // A panel taller than the screen sticks by its foot, so its button is never out of reach.
  var side = document.querySelector(".tpl__side");
  if (side && "ResizeObserver" in window) new ResizeObserver(function () { side.style.setProperty("--side-h", side.offsetHeight + "px"); }).observe(side);
})();
