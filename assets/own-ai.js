// "Design from your own AI" on the form pages: its button opens a pop-up with Claritia's MCP address, where it goes in
// Claude or ChatGPT, and what to ask. Without this file the button is a link to /platform/mcp. The words match the
// app's own pop-up (src/components/app/forms/OwnAi.tsx there). Buttons come from own_ai() in tools/kit.py.
(function () {
  var links = document.querySelectorAll("[data-own-ai]");
  if (!links.length || !window.HTMLDialogElement) return;

  // This address works before sign-up: the assistant makes a live form, and the person claims it.
  var MCP = "https://app.tryclaritia.com/api/mcp";
  var ANY = "Use Claritia to design a form for my business. Ask me what it needs first.";
  var WHERE = {
    claude: "In Claude, open Settings, then Connectors. Click Add custom connector and paste the address.",
    chatgpt: "In ChatGPT, open Settings, then Apps and Connectors. Create a connector and paste the address.",
  };
  var logo = function (f, n) { return '<img src="/assets/logos/' + f + '.svg" alt="" width="' + n + '" height="' + n + '">'; };
  var copyRow = function (key, name) { return '<div class="own__copy"><span data-text="' + key + '"></span><button type="button" class="btn btn--outline" data-put="' + key + '" aria-label="Copy the ' + name + '">Copy</button></div>'; };

  var box = document.createElement("dialog");
  box.className = "own";
  box.setAttribute("aria-labelledby", "own-h");
  box.innerHTML =
    '<div class="own__in">' +
    '<button type="button" class="own__x" data-close aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>' +
    '<div class="own__art" aria-hidden="true"><span>' + logo("claude", 26) + "</span><span>" + logo("openai", 26) + "</span><span>" + logo("cursor", 26) + '</span><i></i><span><img src="/assets/brand/claritia-mark.svg" alt="" width="30" height="30"></span></div>' +
    '<h2 class="own__h" id="own-h" tabindex="-1">Design from your own AI</h2>' +
    '<p class="own__p">You know what you want best. Connect to Claritia MCP from your own AI assistant, ask it to design the exact form you want, then let Claritia handle the backend.</p>' +
    '<ol class="own__steps">' +
    "<li><b>Copy the MCP address</b>" + copyRow("mcp", "address") + "</li>" +
    '<li><b>Add it to your assistant</b><div class="own__tabs" role="group" aria-label="Your assistant">' +
    '<button type="button" data-where="claude" aria-pressed="true">' + logo("claude", 16) + "Claude</button>" +
    '<button type="button" data-where="chatgpt" aria-pressed="false">' + logo("openai", 16) + "ChatGPT</button>" +
    '<a href="/platform/mcp/">Cursor and others</a></div><p data-text="where" aria-live="polite"></p></li>' +
    "<li><b>Ask for your form</b>" + copyRow("ask", "request") + "</li>" +
    "</ol>" +
    '<p class="own__note">No account needed to start. Your form goes live right away, and you have 14 days to claim it for free.</p>' +
    '<p class="sr-only" role="status" data-said></p>' +
    "</div>";
  document.body.appendChild(box);

  var text = { mcp: MCP, ask: ANY, where: WHERE.claude };
  var one = function (s) { return box.querySelector(s); };
  var show = function (k) { one('[data-text="' + k + '"]').textContent = text[k]; };
  show("mcp"); show("where");

  // The page behind stays where it was while the pop-up is open.
  var shut = function () { box.close(); };
  box.addEventListener("close", function () { document.documentElement.classList.remove("own-open"); });
  box.addEventListener("click", function (e) {
    if (e.target === box || e.target.closest("[data-close]")) return shut();
    var tab = e.target.closest("[data-where]");
    if (tab) {
      box.querySelectorAll("[data-where]").forEach(function (b) { b.setAttribute("aria-pressed", String(b === tab)); });
      text.where = WHERE[tab.getAttribute("data-where")];
      return show("where");
    }
    var b = e.target.closest("[data-put]");
    if (b) put(b);
  });

  function put(b) {
    var key = b.getAttribute("data-put");
    var said = one("[data-said]");
    var done = function () {
      b.textContent = "Copied"; said.textContent = "Copied";
      clearTimeout(b.t);
      b.t = setTimeout(function () { b.textContent = "Copy"; said.textContent = ""; }, 1600);
    };
    // When the browser won't copy, the words are picked out, ready for the person to copy.
    var pick = function () {
      var r = document.createRange();
      r.selectNodeContents(one('[data-text="' + key + '"]'));
      var s = window.getSelection();
      s.removeAllRanges(); s.addRange(r);
      if (document.execCommand("copy")) done(); else said.textContent = "Selected, ready to copy";
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text[key]).then(done, pick); else pick();
  }

  links.forEach(function (a) {
    a.setAttribute("role", "button");
    a.setAttribute("aria-haspopup", "dialog");
    var open = function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      text.ask = a.getAttribute("data-own-ai") || ANY;
      show("ask");
      document.documentElement.classList.add("own-open");
      box.showModal();
      one("#own-h").focus({ preventScroll: true });
    };
    a.addEventListener("click", open);
    a.addEventListener("keydown", function (e) { if (e.key === " ") open(e); });
  });
})();
