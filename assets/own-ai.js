// "Design from your own AI" on the form pages: its button opens a pop-up that starts a chat in Claude or ChatGPT with the
// request and this page's link written in, and shows how to connect Claritia so the assistant can put the form live.
// Without this file the button is a link to /platform/mcp. Buttons come from own_ai() in tools/kit.py.
(function () {
  var links = document.querySelectorAll("[data-own-ai]");
  if (!links.length || !window.HTMLDialogElement) return;

  // This address works before sign-up: the assistant makes a live form, and the person claims it.
  var MCP = "https://app.tryclaritia.com/api/mcp";
  var SITE = "https://tryclaritia.com";
  // Claude's own link for adding a connector: it opens with these filled in, and the person confirms
  // (claude.com/docs/connectors/building/directory-vs-custom).
  var ADD = "https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Claritia&connectorUrl=" + encodeURIComponent(MCP);
  var CHAT = { claude: "https://claude.ai/new?q=", chatgpt: "https://chatgpt.com/?q=" };

  // What the chat opens with. It works whether or not Claritia is connected yet.
  var request = function (name) {
    var start = name
      ? "Help me design a form for my business, starting from Claritia's \u201c" + name + "\u201d template: " + SITE + location.pathname.replace(/\/$/, "") + "\n\nRead it first, then ask me what to change."
      : "Help me design a form for my business with Claritia: " + SITE + "/platform/mcp\n\nAsk me what the form is for and what it needs to ask.";
    return start + " When I'm happy with it, put it live with the Claritia connector. If Claritia isn't connected yet, show me how to add it with this address: " + MCP;
  };

  var logo = function (f, n) { return '<img src="/assets/logos/' + f + '.svg" alt="" width="' + n + '" height="' + n + '">'; };
  var chat = function (id, f, name) { return '<a class="btn btn--primary btn--lg" data-chat="' + id + '" target="_blank" rel="noopener"><span class="own__lg">' + logo(f, 16) + "</span>Open in " + name + "</a>"; };

  var box = document.createElement("dialog");
  box.className = "own";
  box.setAttribute("aria-labelledby", "own-h");
  box.innerHTML =
    '<div class="own__in">' +
    '<button type="button" class="own__x" data-close aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>' +
    '<div class="own__art" aria-hidden="true"><span>' + logo("claude", 26) + "</span><span>" + logo("openai", 26) + "</span><span>" + logo("cursor", 26) + '</span><i></i><span><img src="/assets/brand/claritia-mark.svg" alt="" width="30" height="30"></span></div>' +
    '<h2 class="own__h" id="own-h" tabindex="-1">Design from your own AI</h2>' +
    '<p class="own__p">You know what you want best. Connect to Claritia MCP from your own AI assistant, ask it to design the exact form you want, then let Claritia handle the backend.</p>' +
    '<div class="own__go">' + chat("claude", "claude", "Claude") + chat("chatgpt", "openai", "ChatGPT") + "</div>" +
    '<p class="own__say" data-hint></p>' +
    '<h3 class="own__sub">Connect Claritia once, so your AI can put the form live</h3>' +
    '<ul class="own__rows">' +
    "<li>" + logo("claude", 20) + '<span><b>Claude</b><small>The address is filled in. Check it and confirm.</small></span><a class="btn btn--outline" href="' + ADD + '" target="_blank" rel="noopener">Add to Claude</a></li>' +
    "<li>" + logo("openai", 20) + '<span><b>ChatGPT</b><small>In Settings, open Apps and add one with this address. It depends on your ChatGPT plan.</small></span><button type="button" class="btn btn--outline" data-put>Copy address</button></li>' +
    "</ul>" +
    '<p class="own__mcp"><span data-mcp>' + MCP + '</span><a href="/platform/mcp/">Cursor and others</a></p>' +
    '<p class="own__note">No Claritia account needed to start. Your form goes live right away, and you have 14 days to claim it for free.</p>' +
    '<p class="sr-only" role="status" data-said></p>' +
    "</div>";
  document.body.appendChild(box);

  var one = function (s) { return box.querySelector(s); };
  var HINT = "Opens a new chat with your request written in, ready to send.";
  var ask = "";

  // The page behind stays where it was while the pop-up is open.
  var shut = function () { box.close(); };
  box.addEventListener("close", function () { document.documentElement.classList.remove("own-open"); });
  box.addEventListener("click", function (e) {
    if (e.target === box || e.target.closest("[data-close]")) return shut();
    // The request is copied too, because a chat can open empty (on a phone's app, for example).
    if (e.target.closest("[data-chat]")) return copy(ask, function () { one("[data-hint]").textContent = "Your request is copied too. If the chat opens empty, paste it in."; });
    var b = e.target.closest("[data-put]");
    if (b) copy(MCP, function () {
      b.textContent = "Copied"; one("[data-said]").textContent = "Address copied";
      clearTimeout(b.t);
      b.t = setTimeout(function () { b.textContent = "Copy address"; one("[data-said]").textContent = ""; }, 1600);
    }, function () {
      // When the browser won't copy, the address is picked out, ready for the person to copy.
      window.getSelection().selectAllChildren(one("[data-mcp]"));
      one("[data-said]").textContent = "Address selected, ready to copy";
    });
  });

  function copy(words, done, no) {
    no = no || function () {};
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(words).then(done, no); else no();
  }

  links.forEach(function (a) {
    a.setAttribute("role", "button");
    a.setAttribute("aria-haspopup", "dialog");
    var open = function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      ask = request(a.getAttribute("data-own-ai"));
      box.querySelectorAll("[data-chat]").forEach(function (c) { c.href = CHAT[c.getAttribute("data-chat")] + encodeURIComponent(ask); });
      one("[data-hint]").textContent = HINT;
      document.documentElement.classList.add("own-open");
      box.showModal();
      one("#own-h").focus({ preventScroll: true });
    };
    a.addEventListener("click", open);
    a.addEventListener("keydown", function (e) { if (e.key === " ") open(e); });
  });
})();
