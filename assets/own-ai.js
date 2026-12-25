// Claritia from the visitor's own AI, on every page (tools/kit.py): "Open in Claude" and "Open in ChatGPT" start a chat with
// the first message written in, fitted to the page, and "Design from your own AI" opens a pop-up with both of those and how
// to connect Claritia. Without this file the buttons are links: the chats open with a general message, and the pop-up's
// button goes to the guide on /platform/mcp.
(function () {
  var SITE = "https://tryclaritia.com";
  var canon = document.querySelector("link[rel=canonical]");
  var path = (canon ? canon.href.replace(SITE, "") : location.pathname).replace(/\/$/, "");
  // What this page is about: a form, an email, an article, or Claritia itself.
  var kind = /^\/(templates|products\/forms|platform\/(forms|mcp))(\/|$)/.test(path) ? "form" : /^\/(email-templates|platform\/email)(\/|$)/.test(path) ? "email" : /^\/blog\/./.test(path) ? "article" : "page";
  var here = SITE + (/^\/(404|privacy|terms)$/.test(path) ? "" : path);
  var links = document.querySelectorAll("[data-own-ai]");
  var named = document.querySelector('[data-own-ai]:not([data-own-ai=""])');
  var name = named ? named.getAttribute("data-own-ai") : "";

  // The first address works before sign-up: the assistant makes a live form, and the person claims it. Emails need a
  // workspace, so they give out the address that asks for sign-in first.
  var OPEN = "https://app.tryclaritia.com/api/mcp";
  var MCP = kind === "email" ? OPEN + "/workspace" : OPEN;
  // Claude's own link for adding a connector: it opens with these filled in, and the person confirms
  // (claude.com/docs/connectors/building/directory-vs-custom).
  var ADD = "https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Claritia&connectorUrl=" + encodeURIComponent(MCP);
  var CHAT = { claude: "https://claude.ai/new?q=", chatgpt: "https://chatgpt.com/?q=" };

  // What the chat opens with. It works whether or not Claritia is connected yet.
  var SHOW = " If Claritia isn't connected yet, show me how to add it with this address: " + MCP + "\nThe guide: " + SITE + "/platform/mcp";
  var ask = {
    form: (name ? "Help me design a form for my business, starting from Claritia's \u201c" + name + "\u201d template: " + here + "\n\nRead it first, then ask me what to change."
      : "Help me design a form for my business with Claritia: " + SITE + "/platform/mcp\n\nAsk me what the form is for and what it needs to ask.") + " When I'm happy with it, put it live with the Claritia connector." + SHOW,
    email: (name ? "Help me write an email for my business, starting from Claritia's \u201c" + name + "\u201d template: " + here + "\n\nRead it first, then ask me what to change."
      : "Help me write an email for my business with Claritia: " + here + "\n\nAsk me what the email is about and who gets it.") + " When I'm happy with it, save it as a draft with the Claritia connector." + SHOW,
    article: "Read this article from Claritia and help me use it in my business: " + here + "\n\nAsk me what my business does first. If a form would help, make me a live one with the Claritia connector." + SHOW,
    page: "Read this page and tell me how Claritia could help my business: " + here + "\n\nAsk me what my business does first. If I'd like to try it, make me a live form with the Claritia connector." + SHOW
  }[kind];
  var to = function (id) { return CHAT[id] + encodeURIComponent(ask); };
  document.querySelectorAll("[data-own-chat]").forEach(function (a) { a.href = to(a.getAttribute("data-own-chat")); });
  document.querySelectorAll("[data-own-add]").forEach(function (a) { a.href = ADD; });

  if (!links.length || !window.HTMLDialogElement) return;
  var WORDS = {
    form: ["Design from your own AI", "You know what you want best. Connect to Claritia MCP from your own AI assistant, ask it to design the exact form you want, then let Claritia handle the backend.", "Connect Claritia once, so your AI can put the form live"],
    email: ["Design from your own AI", "You know what you want best. Tell your own AI assistant what the email is about. Once it\u2019s connected, Claritia writes it in your brand and keeps it as a draft for you.", "Connect Claritia once, so your AI can save the email"],
    page: ["Use Claritia from your own AI", "Ask Claude or ChatGPT how Claritia fits your business. Once it\u2019s connected, your AI can build forms, write emails and check your results for you.", "Connect Claritia once, so your AI can do the work"]
  };
  var words = WORDS[kind] || WORDS.page;
  var NOTE = kind === "email" ? "Emails go out from your own address, so you\u2019ll sign in to Claritia when you connect. The first 30 days are free, with no card."
    : 'No Claritia account needed to start. Your form goes live right away, and you have 14 days to claim it for free. Already have a workspace? <a href="/platform/mcp/#steps">The guide has your own address</a>.';

  var esc = function (u) { return u.replace(/&/g, "&amp;").replace(/"/g, "&quot;"); };
  var logo = function (f, n) { return '<img src="/assets/logos/' + f + '.svg" alt="" width="' + n + '" height="' + n + '">'; };
  var chat = function (id, f, name) { return '<a class="btn btn--primary btn--lg" data-chat="' + id + '" href="' + esc(to(id)) + '" target="_blank" rel="noopener"><span class="own__lg">' + logo(f, 16) + "</span>Open in " + name + "</a>"; };

  var box = document.createElement("dialog");
  box.className = "own";
  box.setAttribute("aria-labelledby", "own-h");
  box.innerHTML =
    '<div class="own__in">' +
    '<button type="button" class="own__x" data-close aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>' +
    '<div class="own__art" aria-hidden="true"><span>' + logo("claude", 26) + "</span><span>" + logo("openai", 26) + "</span><span>" + logo("cursor", 26) + '</span><i></i><span><img src="/assets/brand/claritia-mark.svg" alt="" width="30" height="30"></span></div>' +
    '<h2 class="own__h" id="own-h" tabindex="-1">' + words[0] + "</h2>" +
    '<p class="own__p">' + words[1] + "</p>" +
    '<div class="own__go">' + chat("claude", "claude", "Claude") + chat("chatgpt", "openai", "ChatGPT") + "</div>" +
    '<p class="own__say" data-hint></p>' +
    '<p class="own__safe"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5l7 2.6v5.2c0 4.3-2.9 7.6-7 9.2-4.1-1.6-7-4.9-7-9.2V6.1z"/><path d="M8.8 12.1l2.2 2.2 4.2-4.4"/></svg><span><b>Google has verified Claritia\u2019s app</b>Claude shows a caution on every message a link fills in, whoever it comes from. Read it, then send it. You can also connect Claritia directly, below.</span></p>' +
    '<h3 class="own__sub">' + words[2] + "</h3>" +
    '<ul class="own__rows">' +
    "<li>" + logo("claude", 20) + '<span><b>Claude</b><small>The address is filled in. Check it and confirm.</small></span><a class="btn btn--outline" href="' + esc(ADD) + '" target="_blank" rel="noopener">Add to Claude</a></li>' +
    "<li>" + logo("openai", 20) + '<span><b>ChatGPT</b><small>Add this address in Plugins, on plans that have it. <a href="/platform/mcp/#chatgpt">See the steps</a></small></span><button type="button" class="btn btn--outline" data-put>Copy address</button></li>' +
    "</ul>" +
    '<p class="own__mcp"><span data-mcp>' + MCP + '</span><a href="/platform/mcp/#steps">Step-by-step guide</a></p>' +
    '<p class="own__note">' + NOTE + "</p>" +
    '<p class="sr-only" role="status" data-said></p>' +
    "</div>";
  document.body.appendChild(box);

  var one = function (s) { return box.querySelector(s); };
  var HINT = "Opens a new chat with your request written in.";

  // The page behind stays where it was while the pop-up is open.
  var shut = function () { box.close(); };
  box.addEventListener("close", function () { document.documentElement.classList.remove("own-open"); });
  box.addEventListener("click", function (e) {
    if (e.target === box || e.target.closest('[data-close], a[href^="/platform/mcp/"]')) return shut();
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
      one("[data-hint]").textContent = HINT;
      document.documentElement.classList.add("own-open");
      box.showModal();
      one("#own-h").focus({ preventScroll: true });
    };
    a.addEventListener("click", open);
    a.addEventListener("keydown", function (e) { if (e.key === " ") open(e); });
  });
})();
