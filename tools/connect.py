"""The step-by-step guide on /platform/mcp/: pick whether you have an account, pick your AI, follow the steps, then copy
something to ask. Styles and script are assets/connect.css and assets/connect.js. Used by tools/pages.py.

Where the steps come from (check these when an app changes its menus):
  Claude       support.claude.com/en/articles/11175166, claude.com/docs/connectors/building/directory-vs-custom
  ChatGPT      help.openai.com/en/articles/12584461, developers.openai.com/api/docs/guides/developer-mode
  Claude Code  code.claude.com/docs/en/mcp
  Cursor       cursor.com/docs/mcp
  Claritia     docs/mcp.md in the app repo

Without JavaScript every step for every app shows, one under the other. A part marked data-acct="new" or "have" is only
for someone without or with an account, so its words must also make sense when both show."""
import html
import json

import kit

CN_V = 1
HEAD = f'<link rel="stylesheet" href="/assets/connect.css?v={CN_V}">\n<script src="/assets/connect.js?v={CN_V}" defer></script>\n'
esc = lambda s: html.escape(str(s), quote=True)
OPEN = "https://app.tryclaritia.com/api/mcp"
MINE = OPEN + "/workspace"
logo = lambda f, n: f'<img src="/assets/logos/{f}.svg" alt="" width="{n}" height="{n}">'


def code(text: str, label: str) -> str:
    """Something to copy: an address, a command or a file. `label` is what the button copies, for a screen reader."""
    many = " cn-code--many" if "\n" in text else ""
    return f'<div class="cn-code{many}"><pre tabindex="0"><code>{esc(text)}</code></pre><button type="button" class="cn-copy" data-copy aria-label="Copy the {esc(label)}">Copy</button></div>'


def both(new: str, have: str) -> str:
    return f'<div data-acct="new">{new}</div><div data-acct="have">{have}</div>'


def add(url: str) -> str:
    return f'<a class="btn btn--primary" href="{esc(kit.add_to_claude(url))}" target="_blank" rel="noopener"><span class="own__lg">{logo("claude", 16)}</span>Add to Claude</a>'


def config(url: str, key: bool) -> str:
    server = {"url": url, **({"headers": {"Authorization": "Bearer clr_..."}} if key else {})}
    return json.dumps({"mcpServers": {"claritia": server}}, indent=2)


p = lambda s: f"<p>{s}</p>"
address = both(code(OPEN, "address"), code(MINE, "address"))
CLI = "claude mcp add --transport http claritia "

# (id, logo, name, steps, good to know). A step is (heading, body) or (heading, body, "have") when it needs an account.
APPS = [
    ("claude", "claude", "Claude", [
        ("Open the connector form",
         p("This button opens Claude with Claritia’s name and address already filled in. Claude will mention that the details came from a link. That’s normal, and it’s your chance to check that the address matches this one.")
         + address + '<div class="cn-btns">' + both(add(OPEN), add(MINE)) + "</div>"
         + p("Would you rather do it by hand? In Claude, open <b>Customize</b>, then <b>Connectors</b>. Press <b>Add</b>, choose <b>Add custom connector</b> and paste the address.")),
        ("Check it and add it",
         both(p("Press <b>Continue</b>. If Claude asks how you sign in, choose <b class=cn-nb>No sign-in</b>, because this address works without an account. Then press <b>Add</b>."),
              p("Press <b>Continue</b>. If Claude asks how you sign in, choose <b>OAuth</b>, so you can approve it on Claritia’s own page. Then press <b>Add</b>."))),
        ("Connect your workspace", p("Press <b>Connect</b>. A Claritia page opens and shows which app is asking. Approve it and you’re back in Claude, with no key to copy."), "have"),
        ("Turn it on in a chat", p("Start a new chat, press the <b>+</b> button, point to <b>Connectors</b> and switch Claritia on.")),
        ("Ask for what you need", p("Claude checks with you before it uses a connector. Read what it’s about to do, then allow it.") + f'<div class="cn-btns">{kit.own_chat("claude", "btn--outline")}</div>'),
    ], [
        ("On the Free plan", "You can add one custom connector, and Claritia can be the one."),
        ("On Team and Enterprise", "An owner adds Claritia first, under Organization settings, then Connectors. After that, each person presses Connect."),
        ("On your phone", "Add Claritia on the web or in the desktop app first. Then it’s there in the phone app too."),
    ]),
    ("chatgpt", "openai", "ChatGPT", [
        ("Open Plugins on the web",
         p("Use ChatGPT in your browser. Open <b>Plugins</b>, press the <b>+</b> button and choose <b>Add custom MCP server</b>.") + f'<div class="cn-btns"><a class="btn btn--primary" href="https://chatgpt.com/plugins" target="_blank" rel="noopener"><span class="own__lg">{logo("openai", 16)}</span>Open Plugins</a></div>'),
        ("Fill in the details", p("Name it <b>Claritia</b>, then paste this address under <b>Connection</b>.") + address),
        ("Choose how to sign in",
         both(p("Choose <b>No authentication</b>, because this address works without an account."),
              p("Choose <b>OAuth</b>, so you can approve it on Claritia’s own page. You don’t need a client ID or a key."))),
        ("Create it and install it",
         p("ChatGPT shows a notice about custom servers. Read it, and if you’re happy to go on, press <b>Create</b>. Then find Claritia in your plugins and install it.")
         + f'<div data-acct="have">{p("When the Claritia page opens, approve it to connect your workspace.")}</div>'),
        ("Ask for what you need", p("Start a new chat and tell it what you’d like. ChatGPT may ask you to confirm before it makes or changes something.") + f'<div class="cn-btns">{kit.own_chat("chatgpt", "btn--outline")}</div>'),
    ], [
        ("Which plans have it", "OpenAI lists custom servers for Business, Enterprise and Edu. On a Business plan, an admin or owner adds it. Other plans may not show the option yet."),
        ("If you can’t find it", "Some accounts have a switch called Developer mode, in Settings under Security and login. Turn it on and look in Plugins again."),
        ("If your plan doesn’t have it", "ChatGPT can still help you plan the questions. Claude’s Free plan can put the form live, or you can build it with Tia in Claritia."),
    ]),
    ("claude-code", "claudecode", "Claude Code", [
        ("Run this in your terminal", p("It adds Claritia to the project you’re in. If you’d like it in every project, add <code>--scope user</code> to the command.") + both(code(CLI + OPEN, "command"), code(CLI + MINE, "command"))),
        ("Sign in", p("Open Claude Code and type <code>/mcp</code>. Choose <b>claritia</b>, then follow the steps in your browser to approve it."), "have"),
        ("Check that it’s connected", p("You should see a check mark and “Connected” beside claritia.") + code("claude mcp list", "command")),
        ("Ask for what you need", p("Type it as you’d say it, for example “Make a sign-up form for our beta and give me the link”.")),
    ], [
        ("If you’d rather use a key", 'Create one in Claritia, in Settings under API keys. Then add this to the end of the command: <code>--header "Authorization: Bearer clr_..."</code>'),
        ("If you test your app with Claritia", "Your workspace’s end-to-end tests are here too, so you can ask Claude Code to check a change before you ship it."),
    ]),
    ("cursor", "cursor", "Cursor", [
        ("Create a key", p("In Claritia, open <b>Settings</b>, then <b>API keys</b>, and press <b>New key</b>. Copy it right away, because it’s only shown once."), "have"),
        ("Add Claritia to Cursor’s file",
         p("Open <code>~/.cursor/mcp.json</code> to use Claritia in every project, or <code>.cursor/mcp.json</code> inside one project. If the file already lists other servers, add only the <code>claritia</code> part.")
         + both(code(config(OPEN, False), "settings"), code(config(OPEN, True), "settings") + '<p class="cn-after">Put your own key in place of <code>clr_...</code></p>')),
        ("Check that it’s on", p("In Cursor’s settings, open the MCP list and make sure claritia is switched on.")),
        ("Ask for what you need", p("Open the agent and tell it what you’d like. Cursor usually asks before it runs a tool, so you can check first.")),
    ], [
        ("Keep your key private", "Anyone with the key can use your workspace. Leave it out of files you share, and write <code>${env:CLARITIA_API_KEY}</code> in its place."),
        ("If a key gets out", "Revoke it in Settings under API keys, and it stops working right away."),
        ("In other apps", "Any app that takes a remote MCP server can use the same address and key."),
    ]),
]

# (what to ask, what happens)
ASKS = {
    "new": ("Without an account", "Ready to try right now", [
        ("Make a feedback form for my coffee shop. Keep it to four questions.", "You get a live link to share."),
        ("Make an RSVP form for our open house on Saturday, and ask about food allergies.", "It starts from one of 1,444 templates."),
        ("Make the form warmer and add a question about how they found us.", "The link stays the same."),
    ]),
    "have": ("With your workspace", "After you sign in", [
        ("What did people say in the feedback form this week?", "It reads the latest answers and sums them up."),
        ("Write an email about our spring menu and send me a test.", "Tia writes it in your brand, and it waits as a draft."),
        ("How did Tuesday’s email do?", "You see how many people opened it, clicked and filled in a form."),
    ]),
}


def panel(id: str, img: str, name: str, steps, notes) -> str:
    li = "".join(f'<li{" data-acct=" + chr(34) + s[2] + chr(34) if len(s) > 2 else ""}><h4>{s[0]}</h4>{s[1]}</li>' for s in steps)
    know = "".join(f"<div><dt>{h}</dt><dd>{t}</dd></div>" for h, t in notes)
    return f"""<div class="cn-panel" id="{id}" data-app="{id}">
<div class="cn-panel__m"><h3 class="cn-panel__h">{logo(img, 26)}Connect {name}</h3><ol class="cn-steps">{li}</ol></div>
<aside class="cn-know" aria-label="Good to know about {name}"><p class="cn-know__h">Good to know</p><dl>{know}</dl></aside>
</div>"""


def guide() -> str:
    tabs = "".join(f'<button type="button" role="tab" id="tab-{id}" aria-controls="{id}" aria-selected="{"true" if n == 0 else "false"}"{"" if n == 0 else " tabindex=" + chr(34) + "-1" + chr(34)}>{logo(img, 20)}{name}</button>' for n, (id, img, name, _, _) in enumerate(APPS))
    return f"""<section class="sp-sec cn-sec" id="steps" aria-labelledby="steps-h">
<div class="sp-frame cn" data-now="new">
<div class="sp-head"><h2 class="sp-h2" id="steps-h">Connect it <span class="sp-tone">step by step</span></h2><p class="sp-lead">It takes a few minutes, and you only do it once. Start with these two choices and we’ll show the steps that fit you.</p></div>
<div class="cn-pick">
<fieldset class="cn-acct"><legend>Do you have a Claritia account?</legend>
<label><input type="radio" name="acct" value="new" checked><span><b>Not yet</b><small>Make live forms right away, then claim them for free within 14 days.</small></span></label>
<label><input type="radio" name="acct" value="have"><span><b>Yes, I have one</b><small>Sign in once, then build forms, read answers and write emails in your workspace.</small></span></label>
</fieldset>
<div class="cn-tabs" role="tablist" aria-label="Your AI assistant">{tabs}</div>
</div>
{"".join(panel(*a) for a in APPS)}
</div>
</section>"""


def asks() -> str:
    def group(key):
        h, sub, items = ASKS[key]
        li = "".join(f'<li><p class="cn-ask__q">{esc(q)}</p><p class="cn-ask__a">{esc(a)}</p><button type="button" class="cn-copy" data-copy-text="{esc(q)}" aria-label="Copy: {esc(q)}">Copy</button></li>' for q, a in items)
        return f'<div class="cn-group"><h3>{h}</h3><p>{sub}</p><ul class="cn-asks">{li}</ul></div>'
    return f"""<section class="sp-sec" aria-labelledby="asks-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="asks-h">What to ask <span class="sp-tone">once it’s connected</span></h2><p class="sp-lead">Use your own words. These are here to give you a start.</p></div>
<div class="cn-groups">{group("new")}{group("have")}</div>
</div>
</section>"""


def first() -> str:
    return kit.scenes("From a chat", "to a live form", [
        ("learn", "Say what it’s for", "One sentence is enough. Your AI can start from a Claritia template or design the page from scratch."),
        ("plan", "Shape it together", "Ask for fewer questions, a warmer tone or another style until it feels right to you."),
        ("collect", "Share the live link", "Your AI gives you a link anyone can open, and a second link that’s only for you."),
        ("measure", "Claim it and read the answers", "Open your own link within 14 days to keep the form and see who filled it in. It’s free."),
    ], "Here’s how it goes the first time, with no account.")
