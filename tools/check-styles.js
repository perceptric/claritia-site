// Run: node tools/check-styles.js            (needs playwright; reads the built pages from disk)
// Every form style on real template pages that together ask every kind of question and show every kind of form, on a
// phone and a wide page (SHARD=1/4 draws a quarter of the styles): words
// read on what's behind them, a focused field shows, everything stays inside the form, what's tapped is big enough
// and the form is on plain white. Every question, error, cover and end screen is shown at once. Exits 1 on a fault.
const { chromium } = require('playwright');
const { createServer } = require('http');
const { readFileSync, existsSync, statSync } = require('fs');
const ROOT = require('path').join(__dirname, '..');
const DATA = JSON.parse(readFileSync(`${ROOT}/tools/templates.json`, 'utf8'));
const TYPES = { html: 'text/html', css: 'text/css', js: 'text/javascript', svg: 'image/svg+xml', woff2: 'font/woff2', json: 'application/json' };

// The fewest templates that ask every kind of question and show every kind of form, plus one with a score and one with a
// booking on its end screen.
const kinds = (t) => new Set([`form:${t.kind}`, ...t.schema.pages.flatMap((p) => p.fields).flatMap((f) => [f.kind, ...(f.other ? ['other'] : []), ...(f.help ? ['help'] : [])])]);
const left = new Set(DATA.templates.flatMap((t) => [...kinds(t)]).filter((k) => k !== 'hidden'));
const pick = [];
while (left.size) {
  const best = DATA.templates.reduce((a, t) => { const n = [...kinds(t)].filter((k) => left.has(k)).length; return n > a.n ? { n, t } : a; }, { n: 0 });
  pick.push(best.t);
  kinds(best.t).forEach((k) => left.delete(k));
}
for (const has of [(t) => t.schema.end.booking, (t) => t.schema.cover]) if (!pick.some(has)) { const t = DATA.templates.find(has); if (t) pick.push(t); }

/** Show the whole form at once, one answer picked in each question. */
function showAll() {
  document.querySelector('.consent')?.remove();
  for (const f of document.querySelectorAll('form[data-cf]')) if (f.hidden) f.remove();
  const f = document.querySelector('form[data-cf]');
  f.querySelector('.cf__cover [data-start]')?.click();
  const asked = new Set();
  for (const x of f.querySelectorAll('.cf-choice input, .cf-rt input, .cf-gd input, .cf-xt [type=checkbox]')) if (!asked.has(x.name)) { asked.add(x.name); x.click(); }
  f.querySelectorAll('.cf-xf, .cf__amounts').forEach((x) => x.lastElementChild.click());
  f.querySelectorAll('[data-add]').forEach((x) => x.click());
  f.classList.remove('has-cover', 'is-done');
  f.querySelectorAll('[hidden]').forEach((e) => (e.hidden = false));
  f.querySelectorAll('.cf__cover').forEach((e) => (e.style.display = 'flex'));
  f.querySelectorAll('.cf__err').forEach((e) => (e.textContent = 'Fill this in.'));
  f.querySelectorAll('.cf__score').forEach((e) => (e.innerHTML = '<div class="cf-score"><b>12 / 20</b><span class="cf-text">Your score</span></div><div class="cf-band"><h3 class="cf-heading cf-h2">Good start</h3><p class="cf-text">Keep going.</p></div>'));
  f.querySelectorAll('.cf__dd').forEach((e) => e.classList.add('is-open'));
  document.activeElement?.blur();
}

function faults(id) {
  const stage = document.querySelector('[data-stage]');
  stage.dataset.s = id;
  const page = stage.querySelector('.cf-page');
  const rgb = (c) => { const m = (c.match(/[\d.]+/g) ?? [0, 0, 0, 0]).map(Number), s = c.startsWith('color(') ? 255 : 1; return [m[0] * s, m[1] * s, m[2] * s, m[3] ?? 1]; };
  const lum = (c) => [0.2126, 0.7152, 0.0722].reduce((n, w, i) => n + w * ((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4))(c[i] / 255), 0);
  const behind = (el) => { for (let e = el; e; e = e.parentElement) { const b = rgb(getComputedStyle(e).backgroundColor); if (b[3] > 0.99) return b; } return [255, 255, 255, 1]; };
  const shows = (e) => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && getComputedStyle(e).visibility !== 'hidden'; };
  const name = (e) => `${e.tagName.toLowerCase()}.${String(e.className).split(' ').join('.')}`;
  const read = [];
  const words = document.createTreeWalker(page, NodeFilter.SHOW_TEXT);
  for (let n = words.nextNode(); n; n = words.nextNode()) {
    const el = n.parentElement;
    if (!n.textContent.trim() || /^(STYLE|SCRIPT|OPTION)$/.test(el.tagName) || !shows(el) || el.closest('.cf-rs, .cf-rq, [aria-hidden=true]')) continue;
    const cs = getComputedStyle(el), bg = behind(el), fade = Number(cs.opacity), c = rgb(cs.color).map((v, i) => (i < 3 ? v * fade + bg[i] * (1 - fade) : v));
    const a = lum(c), b = lum(bg), ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05), size = parseFloat(cs.fontSize);
    if (ratio < (size >= 24 || (size >= 18.66 && Number(cs.fontWeight) >= 700) ? 3 : 4.5)) read.push(`"${n.textContent.trim().slice(0, 24)}" ${ratio.toFixed(2)}`);
  }
  const edge = page.getBoundingClientRect();
  const all = [...page.querySelectorAll('*')].filter(shows);
  const out = all.filter((e) => !e.closest('.cf-gw, .cf-xs, .sr-only, .cf__dd-list, [aria-hidden=true]') && (e.getBoundingClientRect().right > edge.right + 1 || e.getBoundingClientRect().left < edge.left - 1)).map(name);
  // A field whose question is its frame (Midnight): a tap anywhere in the frame reaches it.
  const framed = (e) => { const q = e.closest('.cf-q'); return getComputedStyle(e).borderTopWidth === '0px' && getComputedStyle(q).borderTopWidth !== '0px' ? q : e; };
  const small = all.filter((e) => e.matches('.cf-choice, .cf-btn, .cf-btn-secondary, .cf-field:not(output), .cf__later, .cf-rn span, .cf__book button, .cf-pl, .cf-xf button, .cf-bt, .cf-mv, .cf-xt [type=checkbox]')).filter((e) => Math.round((e.matches('.cf-field') ? framed(e) : e).getBoundingClientRect().height) < 44).map((e) => `${name(e)} ${Math.round(e.getBoundingClientRect().height)}`);
  // Two questions drawn over each other, or words cut off inside a box.
  const cut = all.filter((e) => e.matches('.cf-btn, .cf-btn-secondary, .cf-choice, .cf-label, .cf-heading, .cf__dd-btn, .cf-rn span, .cf-pl, .cf-bt, .cf-val, .cf-price output, .cf-terms li') && e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline').map((e) => `${name(e)} "${e.textContent.trim().slice(0, 20)}"`);
  const line = () => [...page.querySelectorAll('input.cf-field')].slice(0, 1).flatMap((e) => [e, e.closest('.cf-q')]).map((e) => ((c) => [c.borderColor, c.borderStyle, c.borderWidth, c.boxShadow, c.outline, c.backgroundColor, c.borderImageSource, c.filter].join())(getComputedStyle(e))).join('|');
  const before = line();
  page.querySelector('input.cf-field')?.focus({ preventScroll: true });
  const focus = line() !== before;
  document.activeElement?.blur();
  const uniq = (a) => [...new Set(a)].slice(0, 6);
  return { read: uniq(read), out: uniq(out), small: uniq(small), cut: uniq(cut), focus, white: getComputedStyle(page).backgroundColor === 'rgb(255, 255, 255)' };
}

(async () => {
  const srv = createServer((q, r) => {
    let f = ROOT + decodeURIComponent(q.url.split('?')[0]);
    if (existsSync(f) && statSync(f).isDirectory()) f += '/index.html';
    if (!existsSync(f)) return r.writeHead(404).end();
    r.writeHead(200, { 'content-type': TYPES[f.split('.').pop()] ?? 'application/octet-stream' }).end(readFileSync(f));
  });
  await new Promise((r) => srv.listen(0, r));
  const b = await chromium.launch();
  let bad = 0, n = 0;
  const [part, parts] = (process.env.SHARD || '1/1').split('/').map(Number);
  const styles = DATA.themes.filter((_, i) => i % parts === part - 1);
  await Promise.all([1360, 360].map(async (width) => {
    const p = await b.newPage({ viewport: { width, height: 900 }, reducedMotion: 'reduce' });
    await p.route((u) => !/^(localhost|fonts\.(googleapis|gstatic)\.com)$/.test(u.hostname), (r) => r.abort());
    p.on('pageerror', (e) => { bad++; console.log(`FAIL error at ${width}px: ${e.message}`); });
    for (const t of pick) {
      await p.goto(`http://localhost:${srv.address().port}/templates/${t.slug}?pages=one`, { waitUntil: 'load' });
      await p.evaluate(() => { document.querySelectorAll('[data-fonts-all]').forEach((l) => (l.media = 'all')); });
      await p.evaluate(showAll);
      await p.waitForTimeout(500);
      for (const th of styles) {
        const f = await p.evaluate(faults, th.id);
        n++;
        if (f.read.length || f.out.length || f.small.length || f.cut.length || !f.focus || !f.white) { bad++; console.log(`FAIL ${th.name}, ${t.slug} at ${width}px ${JSON.stringify(f)}`); }
      }
    }
    await p.close();
  }));
  await b.close();
  srv.close();
  console.log(`${pick.map((t) => t.slug).join(', ')}\n${bad ? `${bad} faults` : `${n} drawings, all good`}`);
  process.exit(bad ? 1 : 0);
})();
