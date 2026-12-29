// Retakes the still pictures of the animated heroes: node tools/hero-posters.mjs email social … (default: the four of the
// Platform pages) → assets/heroes/<name>.webp, frozen at the moment named by data-poster in the page.
// With --at=1000,5000 it saves those moments to /tmp/hero-<name>-<ms>.png instead, to look at the whole animation.
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import http from "node:http";
import { readFile } from "node:fs/promises";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const args = process.argv.slice(2), at = args.find((a) => a.startsWith("--at="))?.slice(5).split(",");
const names = args.filter((a) => !a.startsWith("--"));
const TYPES = { ".html": "text/html", ".webp": "image/webp", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
const srv = http.createServer(async (q, r) => {
  try { const p = path.join(ROOT, path.normalize(new URL(q.url, "http://x").pathname)); r.setHeader("content-type", TYPES[path.extname(p)] || "text/plain"); r.end(await readFile(p)); }
  catch { r.statusCode = 404; r.end(); }
}).listen(0);
const b = await chromium.launch();
await Promise.all((names.length ? names : ["email", "social", "forms", "campaigns"]).map(async (n) => {
  const html = await readFile(path.join(ROOT, "assets/heroes", n + ".html"), "utf8");
  for (const t of at || [html.match(/data-poster="(\d+)"/)[1]]) {
    const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
    p.on("pageerror", (e) => console.log(n, String(e)));
    p.on("response", (r) => r.status() > 399 && !r.url().includes("favicon") && console.log(n, r.status(), r.url()));
    await p.goto(`http://localhost:${srv.address().port}/assets/heroes/${n}.html?t=${t}`, { waitUntil: "networkidle" });
    await p.evaluate(() => document.fonts.ready);
    const png = `/tmp/hero-${n}-${t}.png`;
    await p.screenshot({ path: png });
    if (!at) execFileSync("python3", ["-c", "import sys,os;from PIL import Image;Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],'WEBP',quality=86,method=6);os.remove(sys.argv[1])", png, path.join(ROOT, "assets/heroes", n + ".webp")]);
    await p.close();
  }
}));
await b.close(); srv.close();
