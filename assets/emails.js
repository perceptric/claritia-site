// An email template's page (tools/emails.py): the live email in place of its picture, with Desktop or Phone and Light or
// Dark, and its HTML and subject lines to copy. Without this file the page shows the email's picture.
(function () {
  var box = document.querySelector("[data-email]");
  if (!box) return;
  var stage = box.querySelector(".email__in");
  var html = null;
  var view = { Screen: "desktop", Colors: "light" };
  var TAG = /\{\{\s*([a-z_]+)\s*(?:\|([^}]*))?\}\}/g;
  var esc = function (s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;"); };
  var name = box.getAttribute("data-name"), address = box.getAttribute("data-address");

  var got = fetch(box.getAttribute("data-email")).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (t) { html = t; return t; });

  // As a reader sees it: the made-up brand's own name and address, and links that open nothing. Dark is what the email
  // itself asks for in dark mode, turned on or off here whatever this computer is set to.
  function shown() {
    var t = html.replace(TAG, function (_, k, f) { return k === "company_name" ? esc(name) : k === "company_address" ? esc(address) : k === "unsubscribe_url" ? "#" : f || ""; });
    var dark = view.Colors === "dark";
    t = t.replace(/@media \(prefers-color-scheme:dark\)/g, dark ? "@media all" : "@media not all").replace(/ and \(prefers-color-scheme:dark\)/g, dark ? "" : " and (max-width:0)");
    return t.replace("</head>", "<style>html{color-scheme:" + (dark ? "dark" : "light") + "}a{pointer-events:none}</style></head>");
  }

  var frame = document.createElement("iframe");
  frame.title = "The email";
  frame.setAttribute("sandbox", "allow-same-origin");
  frame.setAttribute("scrolling", "no");
  frame.tabIndex = -1;
  // As tall as the email, so the page scrolls and the email doesn't.
  function fit() {
    var d = frame.contentDocument;
    if (!d || !d.body || !d.body.firstElementChild) return;
    frame.style.height = Math.ceil(d.body.firstElementChild.getBoundingClientRect().height) + "px";
  }
  frame.addEventListener("load", function () {
    var d = frame.contentDocument;
    if (!d || !d.body || !d.body.firstElementChild) return;
    stage.classList.add("is-live");
    fit();
    if (window.ResizeObserver) new frame.contentWindow.ResizeObserver(fit).observe(d.body.firstElementChild);
  });
  function draw() {
    stage.classList.toggle("is-phone", view.Screen === "phone");
    frame.srcdoc = shown();
  }
  got.then(function () { frame.style.height = stage.offsetHeight + "px"; draw(); stage.appendChild(frame); }).catch(function () { /* the picture stays */ });

  document.querySelectorAll("[data-view]").forEach(function (sw) {
    var opts = Array.prototype.slice.call(sw.querySelectorAll("[role=radio]"));
    var key = sw.getAttribute("aria-label");
    function pick(o) {
      view[key] = o.getAttribute("data-v");
      opts.forEach(function (x) { x.setAttribute("aria-checked", x === o ? "true" : "false"); x.tabIndex = x === o ? 0 : -1; });
      if (html) draw();
    }
    opts.forEach(function (o, i) {
      o.addEventListener("click", function () { pick(o); });
      o.addEventListener("keydown", function (e) {
        var step = e.key === "ArrowRight" || e.key === "ArrowDown" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowUp" ? -1 : 0;
        if (!step) return;
        e.preventDefault();
        var to = opts[(i + step + opts.length) % opts.length];
        to.focus();
        pick(to);
      });
    });
  });

  // Copying ----------------------------------------------------------------------------------------------------------
  function put(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (ok, no) {
      var a = document.createElement("textarea");
      a.value = text;
      a.style.cssText = "position:fixed;opacity:0";
      document.body.appendChild(a);
      a.select();
      var did = document.execCommand("copy");
      a.remove();
      if (did) ok(); else no();
    });
  }
  var BLANK = { company_name: "[Your company]", company_address: "[Your address]", first_name: "[First name]", unsubscribe_url: "[Unsubscribe link]" };
  var blanks = function (t) { return t.replace(TAG, function (_, k) { return BLANK[k] || "[" + k.replace(/_/g, " ") + "]"; }).replace(/href="https:\/\/"/g, 'href="[Your link]"'); };
  var said = document.createElement("p");
  said.className = "sr-only";
  said.setAttribute("role", "status");
  document.body.appendChild(said);

  document.querySelectorAll("[data-copy-html]").forEach(function (b) {
    var word = b.querySelector("span");
    b.addEventListener("click", function () {
      got.then(function (t) { return put(blanks(t)); }).then(function () { word.textContent = "Copied"; said.textContent = "HTML copied"; }, function () { word.textContent = "Couldn't copy"; })
        .then(function () { setTimeout(function () { word.textContent = "Copy HTML"; }, 2000); });
    });
  });
  document.querySelectorAll("[data-copy]").forEach(function (b) {
    var was = b.innerHTML;
    b.addEventListener("click", function () {
      put(b.getAttribute("data-copy")).then(function () {
        b.classList.add("is-done");
        b.innerHTML = '<svg class="i" aria-hidden="true"><use href="#i-check"/></svg>';
        said.textContent = "Subject line copied";
        setTimeout(function () { b.classList.remove("is-done"); b.innerHTML = was; }, 1600);
      }, function () { /* nothing to undo */ });
    });
  });
})();

// Beside the email: a subject line and its sender show in the email when it's picked, and each drawing plays when it comes into view and
// again when pointed at.
(function () {
  var line = document.querySelector(".email__top b"), who = document.querySelector(".email__who");
  var picks = Array.prototype.slice.call(document.querySelectorAll("[data-subject]"));
  picks.forEach(function (b) {
    b.addEventListener("click", function () {
      picks.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); x.parentElement.classList.toggle("is-on", x === b); });
      line.textContent = b.getAttribute("data-subject");
      who.src = b.querySelector("img").src;
      [line, who].forEach(function (x) { x.classList.remove("is-new"); void x.offsetWidth; x.classList.add("is-new"); });
    });
  });

  var boxes = Array.prototype.slice.call(document.querySelectorAll("[data-go]"));
  if (!("IntersectionObserver" in window)) { boxes.forEach(function (x) { x.classList.add("is-go"); }); return; }
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); e.target.classList.add("is-go"); e.target.busy = Date.now() + 2600; } }); }, { threshold: 0.3 });
  boxes.forEach(function (x) {
    io.observe(x);
    // Subject lines are for pressing, so they stay put.
    if (!x.querySelector(".esub")) x.addEventListener("mouseenter", function () {
      if (!x.classList.contains("is-go") || Date.now() < x.busy) return;
      x.busy = Date.now() + 2600;
      x.classList.remove("is-go");
      void x.offsetWidth;
      x.classList.add("is-go");
    });
  });

  // A panel taller than the screen sticks by its foot, so its button is never out of reach.
  var side = document.querySelector(".tpl__side");
  if (side && "ResizeObserver" in window) new ResizeObserver(function () { side.style.setProperty("--side-h", side.offsetHeight + "px"); }).observe(side);
})();
