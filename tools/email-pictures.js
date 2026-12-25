// The picture of each gallery email on its card: assets/email-templates/<slug>.webp, 600 by 720 px, from the HTML the app
// exports (scripts/export-emails.ts there). Run after a new export: node tools/email-pictures.js [slug ...]
// The emails of the complete workflows (scripts/export-workflows.ts, assets/workflow-templates): node tools/email-pictures.js --workflows [key ...]
// With them go the first emails in other styles, for the style picker on each workflow's page: the app writes them to
// tools/.styles (not kept here), and their pictures go to assets/workflow-templates/styles.
// Needs Playwright and ImageMagick's convert. Fonts come from Google; photos from assets/email-photos.
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs");
const path = require("path");
const os = require("os");

const root = path.join(__dirname, "..");
const flows = process.argv.includes("--workflows");
const dir = path.join(root, flows ? "assets/workflow-templates" : "assets/email-templates");
const read = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), "utf8"));
const templates = flows ? read("workflows.json").workflows.flatMap((w) => w.emails.map((_, i) => ({ slug: `${w.key}-${i + 1}`, key: w.key, brand: {} }))) : read("emails.json").templates;
const looks = path.join(__dirname, ".styles");
if (flows && fs.existsSync(looks))
  for (const w of read("workflows.json").workflows) for (const o of w.others) templates.push({ slug: `${w.key}-${o.id}`, key: w.key, brand: {}, from: looks, to: path.join(dir, "styles") });
const only = process.argv.slice(2).filter((a) => a !== "--workflows");
const list = only.length ? templates.filter((t) => only.includes(t.key || t.slug)) : templates;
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
  // The app serves the pictures inside its workflows' emails; its own checkout beside this one has them too.
  await ctx.route("https://app.tryclaritia.com/email/**", (r) => {
    const file = path.join(root, "../claritia-b2b/public", new URL(r.request().url()).pathname);
    return fs.existsSync(file) ? r.fulfill({ path: file }) : r.continue();
  });
  if (flows) fs.mkdirSync(path.join(dir, "styles"), { recursive: true });
  const queue = [...list];
  await Promise.all(
    Array.from({ length: 6 }, async () => {
      const p = await ctx.newPage();
      for (let t; (t = queue.shift()); ) {
        await p.setContent(fill(fs.readFileSync(path.join(t.from || dir, `${t.slug}.html`), "utf8"), t), { waitUntil: "networkidle" });
        await p.evaluate(() => document.fonts.ready);
        const png = path.join(tmp, `${t.slug}.png`);
        await p.screenshot({ path: png });
        execFileSync("convert", [png, "-quality", "82", "-define", "webp:method=6", path.join(t.to || dir, `${t.slug}.webp`)]);
      }
    }),
  );
  await browser.close();
  fs.rmSync(tmp, { recursive: true });
  console.log(`wrote ${list.length} pictures`);
})();
