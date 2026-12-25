// The picture on top of each sign-in email (tools/auth_emails.py): assets/email/auth/<name>.png, 502 by 216 px saved at 2x.
// Run after a change here: node tools/auth-pictures.js
// New pictures get new names or this folder, never the old files in assets/email: emails already in inboxes show those.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..");
const out = path.join(root, "assets/email/auth");
const data = (f, type) => `data:${type};base64,${fs.readFileSync(path.join(root, f)).toString("base64")}`;
const mark = data("assets/brand/claritia-mark.svg", "image/svg+xml");
const li = (d, c = "#262626", s = 20) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const KEY = '<circle cx="8" cy="15.5" r="4"/><path d="M11 12.5L19.5 4M16 7.5l2.5 2.5"/>';
const LOCK = '<rect x="5" y="10.5" width="14" height="9.5" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>';
const CHECK = '<path d="M5 12.5l4.5 4.5L19 7.5"/>';
const MAIL = '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M4.5 7.5l7.5 5.5 7.5-5.5"/>';

const css = `*{box-sizing:border-box;margin:0}body{width:502px;height:216px;font-family:Inter,sans-serif;color:#171717;-webkit-font-smoothing:antialiased}
.p{position:relative;width:502px;height:216px;overflow:hidden}
.mint{background:#e6f4ec}.sky{background:#e8f1fb}.butter{background:#fdf1dc}.paper{background:#f4f4ef}
.c{position:absolute;background:#fff;border-radius:14px;box-shadow:0 0 0 1px rgba(0,0,0,.05),0 10px 24px -12px rgba(23,40,30,.22)}
.t{font-size:14px;line-height:19px;font-weight:600;letter-spacing:-.01em}.s{font-size:12px;line-height:17px;color:#737373}
.f{height:24px;border-radius:7px;background:#f6f6f3;box-shadow:inset 0 0 0 1px #e8e8e2}.b{display:inline-block;padding:6px 12px;border-radius:99px;background:#333;color:#fff;font-size:12px;line-height:16px;font-weight:500}
.tag{display:inline-block;padding:3px 8px;border-radius:6px;background:#d8f0e4;color:#086444;font-size:11.5px;line-height:15px;font-weight:600}
.i{display:grid;place-items:center;width:38px;height:38px;border-radius:10px;background:#f4f4ef}
svg.l{position:absolute;inset:0;width:502px;height:216px;fill:none;stroke:#0c8c5e;stroke-width:1.6;stroke-dasharray:4 5;stroke-linecap:round}`;

const pictures = {
  // A form goes out, a person comes in, and the thank-you is already on its way.
  welcome: `<div class="p mint"><svg class="l" viewBox="0 0 502 216"><path d="M214 96C246 96 238 63 268 63"/><path d="M366 92V126"/></svg>
    <div class="c" style="left:36px;top:26px;width:178px;height:164px;padding:15px 16px"><div class="t" style="font-size:15px">Request a demo</div><div class="s" style="margin:7px 0 4px;font-size:11px">Work email</div><div class="f"></div><div class="f" style="margin-top:8px"></div><span class="b" style="margin-top:10px">Send</span></div>
    <div class="c" style="left:268px;top:32px;width:198px;padding:12px 14px;display:flex;gap:11px;align-items:center"><img src="${data("assets/demo/women-44.jpg", "image/jpeg")}" style="width:38px;height:38px;border-radius:99px;object-fit:cover"><div><div class="t">Maya Chen</div><div class="s">Just sent your form</div></div></div>
    <div class="c" style="left:268px;top:126px;width:198px;padding:12px 14px;display:flex;gap:11px;align-items:center"><div class="i" style="background:#d8f0e4">${li(CHECK, "#086444")}</div><div><div class="t">Thank-you sent</div><div class="s">One minute later</div></div></div></div>`,
  // The app as they left it, with the light on.
  signin: `<div class="p sky"><div class="c" style="left:76px;top:34px;width:350px;height:210px;border-radius:14px;display:flex;overflow:hidden"><div style="width:92px;background:#f7f7f4;padding:14px 12px;border-right:1px solid #eeeee8"><img src="${mark}" width="24" height="24" style="display:block;margin-bottom:14px">${[52, 60, 44, 56].map((w, i) => `<div style="height:8px;width:${w}px;border-radius:9px;background:${i ? "#e2e2dc" : "#333"};margin-bottom:13px"></div>`).join("")}</div>
    <div style="flex:1;padding:18px 20px"><div style="font-size:17px;line-height:22px;font-weight:600;letter-spacing:-.02em">Your forms</div>${[["Demo request", "Live"], ["Webinar sign-up", "Live"], ["Partner application", "Draft"]].map(([n, s]) => `<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-bottom:1px solid #eeeee8;font-size:13px;line-height:18px;font-weight:500">${n}<span class="tag" ${s === "Draft" ? 'style="background:#ededed;color:#333"' : ""}>${s}</span></div>`).join("")}</div></div>
    <div class="c" style="left:356px;top:18px;padding:9px 14px 9px 10px;border-radius:99px;display:flex;gap:8px;align-items:center;font-size:13px;font-weight:600;white-space:nowrap">${li(KEY, "#0c8c5e", 18)}No password</div></div>`,
  reset: `<div class="p butter"><div class="c" style="left:96px;top:38px;width:310px;padding:18px 20px 20px"><div style="display:flex;gap:12px;align-items:center"><div class="i">${li(LOCK)}</div><div><div class="t">New password</div><div class="s">Yours alone, and easy to change</div></div></div>
    <div style="margin-top:14px;height:42px;border-radius:10px;box-shadow:inset 0 0 0 1.5px #171717;padding:0 14px;display:flex;align-items:center;gap:8px">${Array.from({ length: 11 }, () => '<i style="width:7px;height:7px;border-radius:9px;background:#171717"></i>').join("")}<i style="width:1.5px;height:20px;background:#0c8c5e"></i></div></div></div>`,
  // Real people at the table, and one more place at it.
  invite: `<div class="p sky"><div class="c" style="left:36px;top:28px;width:430px;height:160px;overflow:hidden"><img src="${data("../claritia-b2b/public/email/team.jpg", "image/jpeg")}" style="width:430px;height:194px;object-fit:cover;object-position:50% 30%;display:block"></div>
    <div class="c" style="left:142px;top:146px;padding:11px 18px 11px 12px;display:flex;gap:11px;align-items:center"><img src="${mark}" width="32" height="32"><div><div class="t">A seat with your name on it</div><div class="s">Free on every plan</div></div></div></div>`,
  change: `<div class="p mint"><svg class="l" viewBox="0 0 502 216"><path d="M206 92C250 92 246 124 292 124"/></svg>
    <div class="c" style="left:40px;top:62px;width:168px;padding:13px 14px;display:flex;gap:11px;align-items:center;opacity:.72"><div class="i">${li(MAIL, "#8a8a8a")}</div><div><div class="t" style="color:#737373">Old address</div><div class="s">Until now</div></div></div>
    <div class="c" style="left:292px;top:92px;width:172px;padding:13px 14px;display:flex;gap:11px;align-items:center;box-shadow:0 0 0 1.5px #0c8c5e,0 12px 26px -12px rgba(12,140,94,.4)"><div class="i" style="background:#d8f0e4">${li(MAIL, "#086444")}</div><div><div class="t">New address</div><div class="s">From here on</div></div></div></div>`,
  // Six slots, like the mark, waiting for the six digits below.
  code: `<div class="p paper"><div class="c" style="left:93px;top:44px;width:316px;padding:20px 22px 22px"><div style="display:flex;gap:12px;align-items:center"><div class="i" style="background:#d8f0e4">${li('<path d="M12 3.5l7 2.6v5.2c0 4.3-2.9 7.6-7 9.2-4.1-1.6-7-4.9-7-9.2V6.1z"/><path d="M8.8 12.1l2.2 2.2 4.2-4.4"/>', "#086444", 21)}</div><div><div class="t">Six digits, just for you</div><div class="s">Your change waits until you type them</div></div></div>
    <div style="display:flex;gap:8px;margin-top:16px">${Array.from({ length: 6 }, (_, i) => `<div style="flex:1;height:44px;border-radius:10px;background:${i ? "#f7f7f4" : "#fff"};box-shadow:inset 0 0 0 ${i ? "1px #e6e6e0" : "1.5px #171717"};display:grid;place-items:center">${i ? "" : '<i style="width:1.5px;height:20px;background:#0c8c5e"></i>'}</div>`).join("")}</div></div></div>`,
};

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 502, height: 216 }, deviceScaleFactor: 2 });
  for (const [name, html] of Object.entries(pictures)) {
    await page.setContent(`<!doctype html><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet"><style>${css}</style>${html}`, { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts.ready);
    // The one with a photo is a JPEG, a fifth of the size.
    const photo = name === "invite";
    await page.screenshot(photo ? { path: path.join(out, `${name}.jpg`), type: "jpeg", quality: 84 } : { path: path.join(out, `${name}.png`) });
  }
  await browser.close();
  console.log(`wrote ${Object.keys(pictures).length} pictures`);
})();
