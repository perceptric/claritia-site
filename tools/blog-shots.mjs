// Pictures for the blog, saved as WebP:
//   node tools/blog-shots.mjs tools [names…]   rivals' home pages (tools/blog-tools.json) → assets/blog/tools/<name>.webp, 1440 x 900
//   node tools/blog-shots.mjs ui               Claritia's own product panels → assets/blog/ui/<name>.webp
// Each home page is opened once, the way a visitor sees it. A site that refuses automated visits is left out: use the
// tool's logo there. Cookie boxes and pop-ups are hidden, so nothing covers the words. Look at every picture before using it.
import { createRequire } from "node:module";
import { readFileSync, mkdirSync, rmSync } from "node:fs";
import { execFileSync, spawn } from "node:child_process";
import { tmpdir } from "node:os";
import path from "node:path";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const [mode, ...only] = process.argv.slice(2);
const TMP = path.join(tmpdir(), `blog-shots-${process.pid}`);
mkdirSync(TMP, { recursive: true });
/** Puts a picture's words right where the page it's taken from is behind the app. */
const retext = (loc, words) =>
  loc.evaluate((root, w) => {
    const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = walk.nextNode(); n; n = walk.nextNode()) if (w[n.data.trim()]) n.data = w[n.data.trim()];
  }, words);

const webp = (png, out, width) =>
  execFileSync("python3", ["-c", "import sys;from PIL import Image;im=Image.open(sys.argv[1]).convert('RGB');w=int(sys.argv[3]);im=im if im.width<=w else im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);im.save(sys.argv[2],'WEBP',quality=84,method=6)", png, out, String(width)]);

/** Hides cookie boxes, chat bubbles and other things that float over the page. */
const clean = (page) =>
  page.evaluate(() => {
    const words = /cookie|consent|privacy preferences|tracking technolog/i;
    for (const e of document.querySelectorAll("body *")) {
      const s = getComputedStyle(e);
      if (s.position !== "fixed" && s.position !== "sticky" && e.tagName !== "DIALOG") continue;
      const r = e.getBoundingClientRect();
      const top = r.top < 90 && r.height < 160; // the site's own header stays
      if (words.test(e.innerText || "") || (!top && s.position === "fixed" && r.height > 0) || e.tagName === "DIALOG") e.style.setProperty("display", "none", "important");
    }
    // Cookie boxes that live in a shadow root of their own (their host is an empty element at the end of the page).
    for (const e of document.querySelectorAll("body > *, body > * > *, html > *:not(head):not(body)")) if (e.shadowRoot && (words.test(e.shadowRoot.textContent) || getComputedStyle(e).position === "fixed" || e.getBoundingClientRect().height === 0)) e.remove();
    document.querySelectorAll("#onetrust-consent-sdk,#usercentrics-root,#CybotCookiebotDialog,.osano-cm-window,#transcend-consent-manager").forEach((e) => e.remove());
    document.documentElement.style.overflow = "auto";
  }).catch(() => {});

const browser = await chromium.launch();
if (mode === "tools") {
  const list = JSON.parse(readFileSync(path.join(ROOT, "tools/blog-tools.json"), "utf8"));
  const jobs = Object.entries(list).filter(([k, v]) => v.shot !== false && (!only.length || only.includes(k)));
  const worker = async () => {
    for (let job = jobs.shift(); job; job = jobs.shift()) {
      const [name, t] = job;
      const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, locale: "en-US" });
      const page = await ctx.newPage();
      try {
        const res = await page.goto(t.home, { waitUntil: "domcontentloaded", timeout: 35000 });
        if (!res || res.status() >= 400) { console.log(name, "refused", res && res.status()); continue; }
        await page.waitForTimeout(t.wait || 5500);
        await clean(page);
        await page.waitForTimeout(400);
        await page.screenshot({ path: path.join(TMP, name + ".png") });
        webp(path.join(TMP, name + ".png"), path.join(ROOT, "assets/blog/tools", name + ".webp"), 1440);
        console.log(name, "ok");
      } catch (e) { console.log(name, "failed", e.message.split("\n")[0]); } finally { await ctx.close(); }
    }
  };
  await Promise.all(Array.from({ length: 5 }, worker));
} else if (mode === "ui") {
  const PANELS = {
    campaigns: ["campaigns-calendar", "campaigns-team", "campaigns-results"],
    email: ["email-write", "email-ab-test", "email-workflow", "email-segment", "email-transactional", "email-crm-sync"],
    social: ["social-posts", "social-calendar", "social-inbox", "social-analytics"],
    forms: ["forms-build", "forms-landing-page", "forms-follow-up", "forms-integrations"],
    ai: ["ai-notes", null, null, null],
    mcp: ["mcp-claude", "mcp-chatgpt", "mcp-results"],
  };
  const port = 8794;
  const server = spawn("python3", ["-m", "http.server", String(port)], { cwd: ROOT, stdio: "ignore" });
  await new Promise((r) => setTimeout(r, 900));
  try {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 2, reducedMotion: "reduce" });
    await Promise.all(Object.entries(PANELS).map(async ([pg, names]) => {
      const page = await ctx.newPage();
      await page.goto(`http://localhost:${port}/platform/${pg}/index.html`, { waitUntil: "load" });
      await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } });
      await clean(page);
      const pics = page.locator(".pr-secs .pr-pic");
      for (let i = 0; i < names.length; i++) {
        if (!names[i] || (only.length && !only.includes(names[i]))) continue;
        const png = path.join(TMP, names[i] + ".png");
        await pics.nth(i).scrollIntoViewIfNeeded();
        await page.waitForTimeout(350);
        await clean(page);
        // Claritia doesn't track opens or clicks on transactional emails, so their log never shows them.
        if (names[i] === "email-transactional") await pics.nth(i).evaluate((e) => e.querySelectorAll(".rw-tag").forEach((s) => { if (/^(Opened|Clicked)$/.test(s.textContent)) { s.textContent = "Delivered"; s.className = s.className.replace("rw-tag--b", "rw-tag--g"); } }));
        if (names[i] === "social-inbox") await retext(pics.nth(i), { "To answer": "Needs reply" });
        // Top posts go by engagements; sign-ups for each post are in a campaign's results.
        if (names[i] === "social-analytics") await pics.nth(i).evaluate((e) => {
          const walk = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
          const now = { "Sign-ups": "Engagements", 84: "612", 61: "445", 35: "255" };
          let top = false;
          for (let n = walk.nextNode(); n; n = walk.nextNode()) { const w = n.data.trim(); if (w === "Top posts") top = true; else if (top && now[w]) n.data = now[w]; }
        });
        // There's no "Add to list" step in workflows.
        if (names[i] === "forms-follow-up") await retext(pics.nth(i), { "Add to list": "Send email", "Large teams": "Book a call with our team" }), await pics.nth(i).evaluate((e) => e.querySelectorAll('use[href="#sp-users"]').forEach((u) => u.setAttribute("href", "#sp-mail")));
        await pics.nth(i).screenshot({ path: png, timeout: 8000 });
        webp(png, path.join(ROOT, "assets/blog/ui", `ui-${names[i]}.webp`), 1326);
        console.log(names[i]);
      }
      await page.close();
    }));
    // Cards from /products/forms, by their title
    const CARDS = { "Share": "forms-share", "Read from acme.com": "forms-read-from-acme-com", "Team plan quote": "forms-plan-quote" };
    const forms = await ctx.newPage();
    await forms.goto(`http://localhost:${port}/products/forms/index.html`, { waitUntil: "load" });
    await clean(forms);
    for (const [title, name] of Object.entries(CARDS)) {
      const png = path.join(TMP, name + ".png");
      const card = forms.locator(".pd-card", { has: forms.locator(".pd-card__h", { hasText: title }) }).first();
      await card.evaluate((e) => { document.body.replaceChildren(e); Object.assign(document.body.style, { display: "block", minHeight: "0", width: "659px", padding: "28px", background: "var(--bg)" }); });
      await retext(forms.locator("body"), { "Slide in": "Slider", "Corner button": "Floating button" });
      await forms.waitForTimeout(300);
      await forms.locator("body").screenshot({ path: png, timeout: 8000 });
      webp(png, path.join(ROOT, "assets/blog/ui", `ui-${name}.webp`), 1374);
      console.log(name);
      await forms.reload({ waitUntil: "load" });
    }
    const page = await ctx.newPage();
    await page.goto(`http://localhost:${port}/index.html`, { waitUntil: "load" });
    const scenes = ["campaign", "email", "social", "forms", "results"];
    for (let i = 0; i < scenes.length; i++) {
      await page.evaluate((n) => {
        document.querySelectorAll(".sp-dstage").forEach((s, j) => { s.classList.toggle("is-on", j === n); Object.assign(s.style, { display: j === n ? "block" : "none", opacity: 1, visibility: "visible", position: "relative" }); });
        document.querySelectorAll(".k-pop, header").forEach((e) => e.remove());
      }, i);
      await clean(page);
      // A branch can't ask who opened an email, and the chat can't build a workflow: show the canvas on its own.
      if (scenes[i] === "email") {
        const k = page.locator(".sp-dstage .k").nth(i);
        await retext(k, { "If/else branch": "Wait for event", "If they opened the first email": "A click in the first email, up to 3 days" });
        await k.evaluate((e) => { e.querySelector(".au-panel").style.gridTemplateColumns = "minmax(0, 1fr)"; e.querySelector(".au-tia").remove(); });
      }
      // A campaign holds emails, posts and forms, not blog posts yet.
      if (scenes[i] === "campaign") await retext(page.locator(".sp-dstage .k").nth(i), { "The State of Email 2027": "Get the report", "Blog post": "Form" }), await page.locator(".sp-dstage .k").nth(i).evaluate((e) => e.querySelector('.k-draft use[href="#au-book"]')?.setAttribute("href", "#au-form"));
      await page.waitForTimeout(400);
      const png = path.join(TMP, scenes[i] + "-app.png");
      const box = await page.locator(".sp-dstage .k").nth(i).evaluate((e) => { const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, width: r.width, height: r.height }; });
      await page.screenshot({ path: png, clip: box, fullPage: true, timeout: 9000 });
      webp(png, path.join(ROOT, "assets/blog/ui", `ui-app-${scenes[i]}.webp`), 1800);
      console.log("app", scenes[i]);
    }
  } finally { server.kill(); }
}
await browser.close();
rmSync(TMP, { recursive: true, force: true });
