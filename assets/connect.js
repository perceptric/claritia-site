// The guide on /platform/mcp/ (tools/connect.py): shows the steps for one AI at a time, with or without an account, and
// copies what needs copying. Without this file every step shows. An address ending in #chatgpt opens that tab.
(function () {
  var root = document.querySelector(".cn");
  if (!root) return;
  var tabs = [].slice.call(root.querySelectorAll("[role=tab]")), panels = [].slice.call(root.querySelectorAll(".cn-panel"));

  function show(id, focus) {
    tabs.forEach(function (t) {
      var on = t.getAttribute("aria-controls") === id;
      t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    panels.forEach(function (p) { p.hidden = p.id !== id; });
  }
  panels.forEach(function (p) { p.setAttribute("role", "tabpanel"); p.setAttribute("aria-labelledby", "tab-" + p.id); });
  tabs.forEach(function (t, n) {
    t.addEventListener("click", function () { show(t.getAttribute("aria-controls")); history.replaceState(null, "", "#" + t.getAttribute("aria-controls")); });
    t.addEventListener("keydown", function (e) {
      var to = { ArrowRight: n + 1, ArrowLeft: n - 1, Home: 0, End: tabs.length - 1 }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      show(tabs[(to + tabs.length) % tabs.length].getAttribute("aria-controls"), true);
    });
  });
  function fromHash() {
    var id = location.hash.slice(1);
    if (!panels.some(function (p) { return p.id === id; })) return false;
    show(id);
    root.closest("section").scrollIntoView();
    return true;
  }
  if (!fromHash()) show(panels[0].id);
  window.addEventListener("hashchange", fromHash);

  var pick = function () { var r = root.querySelector("[name=acct]:checked"); if (r) root.setAttribute("data-now", r.value); };
  root.addEventListener("change", pick);
  pick(); // the browser can bring back an earlier choice

  var said = document.createElement("p");
  said.className = "sr-only"; said.setAttribute("role", "status");
  document.body.appendChild(said);
  document.addEventListener("click", function (e) {
    var b = e.target.closest(".cn-copy");
    if (!b) return;
    var box = b.parentNode.querySelector("code, .cn-ask__q"), words = b.getAttribute("data-copy-text") || box.textContent;
    var tell = function (short, long) {
      b.textContent = short; said.textContent = long;
      clearTimeout(b.t);
      b.t = setTimeout(function () { b.textContent = "Copy"; said.textContent = ""; }, 1800);
    };
    // When the browser won't copy, the words are picked out, ready for the person to copy.
    var no = function () { window.getSelection().selectAllChildren(box); tell("Selected", "Selected, ready to copy"); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(words).then(function () { tell("Copied", "Copied"); }, no); else no();
  });
})();
