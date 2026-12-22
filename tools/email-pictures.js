// The picture of each gallery email on its card: assets/email-templates/<slug>.webp, 600 by 720 px, from the HTML the app
// exports (scripts/export-emails.ts there). Run after a new export: node tools/email-pictures.js [slug ...]
// Needs Playwright and ImageMagick's convert. Fonts come from Google; photos from assets/email-photos.
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs");
const path = require("path");
const os = require("os");

const root = path.join(__dirname, "..");
const dir = path.join(root, "assets/email-templates");
const { templates } = JSON.parse(fs.readFileSync(path.join(__dirname, "emails.json"), "utf8"));
const only = process.argv.slice(2);
const list = only.length ? templates.filter((t) => only.includes(t.slug)) : templates;
const fill = (html, t) =>
  html.replace(/\{\{\s*([a-z_]+)\s*(?:\|([^}]*))?\}\}/g, (_, k, f) => (k === "company_name" ? t.brand.name : k === "company_address" ? t.brand.address : k === "unsubscribe_url" ? "#" : f || ""));

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "email-pictures-"));
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 600, height: 720 }, colorScheme: "light" });
  await ctx.route("https://tryclaritia.com/assets/**", (r) => {
    const file = path.join(root, new URL(r.request().url()).pathname);
    return fs.existsSync(file) ? r.fulfill({ path: file }) : r.abort();
  });
  const queue = [...list];
  await Promise.all(
    Array.from({ length: 6 }, async () => {
      const p = await ctx.newPage();
      for (let t; (t = queue.shift()); ) {
        await p.setContent(fill(fs.readFileSync(path.join(dir, `${t.slug}.html`), "utf8"), t), { waitUntil: "networkidle" });
        await p.evaluate(() => document.fonts.ready);
        const png = path.join(tmp, `${t.slug}.png`);
        await p.screenshot({ path: png });
        execFileSync("convert", [png, "-quality", "82", "-define", "webp:method=6", path.join(dir, `${t.slug}.webp`)]);
      }
    }),
  );
  await browser.close();
  fs.rmSync(tmp, { recursive: true });
  console.log(`wrote ${list.length} pictures`);
})();
