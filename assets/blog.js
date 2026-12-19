// Blog posts (tools/blog.py): a reading progress bar, a contents list that follows the section you're reading,
// smooth jumps from the contents list, and blocks that rise in as they scroll into view. No library.
// Without JavaScript the post reads the same, minus the motion.
(function () {
  var body = document.querySelector(".bl-body");
  if (!body) return;
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var root = document.documentElement;

  // Reading progress: a thin green bar across the top that fills as you read the post.
  var bar = document.createElement("div");
  bar.className = "bl-progress";
  bar.setAttribute("aria-hidden", "true");
  bar.innerHTML = "<i></i>";
  document.body.appendChild(bar);
  var fill = bar.firstChild;

  // Contents list: one marker that slides to the section in view.
  var toc = document.querySelector(".bl-toc__list");
  var links = toc ? Array.prototype.slice.call(toc.querySelectorAll("a")) : [];
  var heads = links.map(function (a) { return document.getElementById(decodeURIComponent(a.hash.slice(1))); });
  var mark = null;
  if (toc && links.length) {
    mark = document.createElement("span");
    mark.className = "bl-toc__mark";
    mark.setAttribute("aria-hidden", "true");
    toc.appendChild(mark);
  }
  var current = -1;
  function setActive(i) {
    if (i === current) return;
    current = i;
    links.forEach(function (a, k) {
      if (k === i) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
    });
    if (!mark) return;
    if (i < 0) { mark.style.opacity = "0"; return; }
    var a = links[i];
    mark.style.opacity = "1";
    mark.style.transform = "translateY(" + a.offsetTop + "px)";
    mark.style.height = a.offsetHeight + "px";
    // Keep the active link in view when the list is taller than the screen.
    var top = a.offsetTop, bottom = top + a.offsetHeight;
    if (top < toc.scrollTop + 24 || bottom > toc.scrollTop + toc.clientHeight - 24) {
      toc.scrollTo({ top: top - toc.clientHeight / 2, behavior: still ? "auto" : "smooth" });
    }
  }

  var ticking = false;
  function update() {
    ticking = false;
    var r = body.getBoundingClientRect();
    var span = r.height - window.innerHeight * 0.6;
    var p = span > 0 ? Math.min(1, Math.max(0, (-r.top + window.innerHeight * 0.25) / span)) : 0;
    fill.style.transform = "scaleX(" + p.toFixed(4) + ")";
    bar.classList.toggle("is-on", r.top < window.innerHeight * 0.5);
    if (!heads.length) return;
    var line = 160, i = -1;
    for (var k = 0; k < heads.length; k++) {
      if (heads[k] && heads[k].getBoundingClientRect().top - line <= 0) i = k;
    }
    // At the very bottom, the last section counts as read even if its heading never reaches the line.
    if (window.innerHeight + window.scrollY >= root.scrollHeight - 4) i = heads.length - 1;
    setActive(i);
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", function () { var c = current; current = -2; setActive(c); onScroll(); });
  update();

  // Smooth jumps from the contents list, and the address keeps the section's link.
  links.forEach(function (a, k) {
    a.addEventListener("click", function (e) {
      var h = heads[k];
      if (!h) return;
      e.preventDefault();
      h.scrollIntoView({ behavior: still ? "auto" : "smooth", block: "start" });
      if (history.replaceState) history.replaceState(null, "", a.hash);
      h.classList.remove("is-target");
      void h.offsetWidth;
      h.classList.add("is-target");
      h.setAttribute("tabindex", "-1");
      h.focus({ preventScroll: true });
    });
  });

  // Rise in: blocks below the first screen fade up as they arrive. Anything already on screen stays put.
  if (still || !("IntersectionObserver" in window)) return;
  var blocks = Array.prototype.slice.call(body.children);
  var fold = window.innerHeight;
  var queue = [];
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      io.unobserve(en.target);
      queue.push(en.target);
    });
    // Blocks that arrive together come in one after another.
    queue.forEach(function (el, n) { el.style.transitionDelay = Math.min(n, 4) * 60 + "ms"; el.classList.add("is-in"); });
    queue = [];
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.01 });
  blocks.forEach(function (el) {
    if (el.getBoundingClientRect().top < fold) return;
    el.classList.add("rv");
    io.observe(el);
  });
  // Clear the delay once a block is in, so hover and other changes stay quick.
  body.addEventListener("transitionend", function (e) {
    if (e.target.classList && e.target.classList.contains("rv")) e.target.style.transitionDelay = "";
  });
})();
