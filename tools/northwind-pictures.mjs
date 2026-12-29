// Draws the product pictures of Northwind, the made-up project planning app that the site's sample company sells:
//   node tools/northwind-pictures.mjs → assets/recook/photos/w-nw-*.webp (640 x 420) and assets/art/nw-*.webp (700 x 350)
// Look at every picture before using it.
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const TMP = mkdtempSync(path.join(tmpdir(), "nw-"));
const C = { ink: "#241b52", v: "#6a4df4", l: "#d9d1ff", p: "#ff8f6b", y: "#ffc857", g: "#3cc9a3", b: "#58a6ff" };
const face = (n) => `<img src="file://${ROOT}/assets/demo/${n}.jpg">`;
const bar = (x, w, c, t, f = "") => `<div class="tr"><span class="b" style="left:${x}%;width:${w}%;background:${c}">${f}${t}</span></div>`;
const top = (t, on) => `<div class="top"><i></i><b>${t}</b><span class="tabs">${["Timeline", "Board", "Workload"].map((x) => `<em class="${x === on ? "on" : ""}">${x}</em>`).join("")}</span></div>`;
const win = (s, h) => `<div class="win" style="${s}">${h}</div>`;
const card = (c, t, f) => `<div class="k"><u style="background:${c}"></u><b>${t}</b>${face(f)}</div>`;
const timeline = top("Q1 launch plan", "Timeline") + `<div class="wk">${["Jan 5", "Jan 12", "Jan 19", "Jan 26", "Feb 2"].map((x) => `<span>${x}</span>`).join("")}</div><div class="gr">
${bar(2, 34, C.v, "Design", face("women-44"))}${bar(20, 44, C.p, "Build", face("men-32"))}${bar(48, 26, C.g, "Beta", face("women-26"))}${bar(58, 34, C.b, "Launch emails", face("men-46"))}${bar(80, 18, C.y, "Launch")}<i class="now"></i></div>`;
const board = top("Website refresh", "Board") + `<div class="cols">${[["To do", [[C.b, "New pricing page", "men-46"], [C.y, "Update the docs", "women-65"]]], ["Doing", [[C.v, "Home page copy", "women-44"], [C.p, "Sign-up flow", "men-32"]]], ["Done", [[C.g, "Interviews", "women-68"], [C.v, "Site map", "men-75"]]]].map(([n, ks]) => `<div><p>${n}<small>${ks.length}</small></p>${ks.map((k) => card(...k)).join("")}</div>`).join("")}</div>`;
const load = top("Who has room?", "Workload") + `<div class="ld">${[["women-44", "Maya", 82, C.v], ["men-32", "Leo", 100, C.p], ["women-26", "Sara", 56, C.g], ["men-46", "Dev", 70, C.b]].map(([f, n, w, c]) => `<p>${face(f)}<b>${n}</b><span><i style="width:${w}%;background:${c}"></i></span><em>${w}%</em></p>`).join("")}</div>`;
const phone = `<div class="ph"><div class="scr"><small>THURSDAY</small><h3>3 things due</h3>${[[C.v, "Approve the home page", "10:00"], [C.p, "Test the sign-up flow", "2:00"], [C.g, "Send the beta invite", "4:30"]].map(([c, t, h]) => `<p><u style="background:${c}"></u><b>${t}</b><em>${h}</em></p>`).join("")}</div></div>`;
const BG = { a: "linear-gradient(135deg,#e9e3ff,#c9bcff 60%,#a793ff)", b: "linear-gradient(135deg,#6a4df4,#3b2a9e)", c: "linear-gradient(135deg,#ffe3d6,#ffc3ac)", d: "linear-gradient(135deg,#d6f5ec,#a5e6d4)" };
const JOBS = [
  ["recook/photos/w-nw-timeline", 640, 420, BG.a, win("left:34px;top:34px;width:572px", timeline)],
  ["recook/photos/w-nw-board", 640, 420, BG.b, win("left:34px;top:54px;width:572px", board)],
  ["recook/photos/w-nw-workload", 640, 420, BG.d, win("left:40px;top:54px;width:560px", load)],
  ["recook/photos/w-nw-phone", 640, 420, BG.c, phone],
  ["art/nw-timeline", 700, 350, BG.a, win("left:60px;top:22px;width:580px;zoom:.88;", timeline)],
  ["art/nw-board", 700, 350, BG.b, win("left:60px;top:26px;width:580px", board)],
];
const CSS = `*{box-sizing:border-box;margin:0}body{font-family:Inter,"Hanken Grotesk","Helvetica Neue",Arial,sans-serif;color:${C.ink};overflow:hidden;position:relative}
@font-face{font-family:"Hanken Grotesk";src:url("file://${ROOT}/assets/fonts/hanken-grotesk-latin.woff2");font-weight:100 900}
img{border-radius:50%;object-fit:cover;width:26px;height:26px;flex:none}
.win{position:absolute;background:#fff;border-radius:16px;box-shadow:0 30px 60px -20px rgba(36,27,82,.45),0 0 0 1px rgba(36,27,82,.06);overflow:hidden}
.top{display:flex;align-items:center;gap:10px;padding:16px 20px;border-bottom:1px solid #eeebfa;font-size:19px}.top>i{width:20px;height:20px;border-radius:6px;background:${C.v}}
.tabs{margin-left:auto;display:flex;gap:4px;background:#f3f1fc;border-radius:9px;padding:3px}.tabs em{font-style:normal;font-size:13px;padding:5px 11px;border-radius:7px;color:#756f92}.tabs .on{background:#fff;color:${C.ink};font-weight:600}
.wk{display:flex;padding:12px 0 8px;font-size:13px;color:#8c86a6}.wk span{flex:1;padding-left:18px}
.gr{position:relative;padding:4px 0 14px;background:repeating-linear-gradient(90deg,#f1eefb 0 1px,transparent 1px 20%)}.tr{height:50px;position:relative}
.b{z-index:1;position:absolute;top:6px;height:38px;border-radius:10px;color:#fff;font-weight:600;font-size:15px;display:flex;align-items:center;gap:8px;padding:0 12px 0 7px;white-space:nowrap}.b img{box-shadow:0 0 0 2px #fff}
.b:not(:has(img)){padding-left:13px;color:${C.ink}}
.now{position:absolute;left:44%;top:0;bottom:0;width:2px;background:${C.ink}}
.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:16px 18px 30px;background:#faf9fe}.cols p{font-size:14px;font-weight:600;display:flex;gap:8px;margin-bottom:10px}.cols small{color:#8c86a6;font-size:13px}
.k{background:#fff;border-radius:11px;box-shadow:0 0 0 1px #ebe7fa,0 4px 10px -6px rgba(36,27,82,.25);padding:11px 12px;margin-bottom:10px;position:relative;font-size:14px;min-height:84px}.k u{display:block;width:34px;height:6px;border-radius:4px;margin-bottom:8px}.k b{font-weight:600;display:block;white-space:nowrap}.k img{position:absolute;right:9px;bottom:9px;width:24px;height:24px}
.ld{padding:14px 22px 20px}.ld p{display:flex;align-items:center;gap:14px;padding:11px 0;font-size:16px}.ld img{width:34px;height:34px}.ld b{width:52px;font-weight:600}.ld span{flex:1;height:14px;border-radius:9px;background:#f1eefb;overflow:hidden}.ld i{display:block;height:100%;border-radius:9px}.ld em{font-style:normal;width:46px;text-align:right;color:#5c5678;font-size:15px}
.ph{position:absolute;left:155px;top:44px;width:330px;height:460px;border-radius:40px;background:${C.ink};padding:10px;box-shadow:0 34px 60px -20px rgba(36,27,82,.5)}.scr{background:#fff;border-radius:31px;height:100%;padding:34px 20px}.scr small{font-size:12px;letter-spacing:.1em;color:#8c86a6}.scr h3{font-size:25px;margin:4px 0 16px;letter-spacing:-.02em}
.scr p{display:flex;align-items:center;gap:10px;padding:14px 12px;border-radius:13px;box-shadow:0 0 0 1px #ebe7fa;margin-bottom:10px;font-size:14.5px}.scr u{width:9px;height:9px;border-radius:50%;flex:none}.scr b{font-weight:600;white-space:nowrap}.scr em{margin-left:auto;font-style:normal;font-size:12.5px;color:#8c86a6}`;
const b = await chromium.launch();
await Promise.all(JOBS.map(async ([out, w, h, bg, html], n) => {
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
  const file = path.join(TMP, `${n}.html`), png = path.join(TMP, `${n}.png`);
  (await import("node:fs")).writeFileSync(file, `<style>${CSS}</style><body style="width:${w}px;height:${h}px;background:${bg}">${html}`);
  await p.goto(`file://${file}`, { waitUntil: "load" });
  await p.screenshot({ path: png });
  execFileSync("python3", ["-c", "import sys;from PIL import Image;Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],'WEBP',quality=88,method=6)", png, path.join(ROOT, "assets", out + ".webp")]);
}));
await b.close();
rmSync(TMP, { recursive: true, force: true });
