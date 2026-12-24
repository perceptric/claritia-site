/* The form pages' own line drawings, on the Hairline engine. recook.js loads this file after figures.js, only on pages that
   have one of them ([data-figs="forms"]). They tell what a form can do: each one plays through once, ends on its finished
   picture (`rest`) and plays again when you point at it. */
(function () {
  "use strict";
  const { Cam, lerp, rad, facing, fit, proj, rings, circ, mk, put, solid, hull, poly, open, seg, ringAt } = window.HL;
  const FIGS = window.RCFIGS;
  const { box, at, disc, story, part, ease, soft, back, see, NONE, sorter, letter, putLetter } = window.RCKIT;
  const rr = (x0, y0, x1, y1, r) => rings(x0, y0, x1, y1, r, 0.5)[0];
  const flat = (P, ring, z) => poly(ringAt(P, ring, z));
  const dot = (P, x, y, r, z) => flat(P, at(circ(r, 24), x, y), z);
  const line = (P, x0, x1, y, z) => seg(P(x0, y, z), P(x1, y, z));
  const tickAt = (P, x, y, z, s = 1) => open([P(x - 7 * s, y + 2 * s, z), P(x + s, y + 5 * s, z), P(x + 6 * s, y - 7 * s, z)]);
  const star = (P, x, y, r, z) => poly(Array.from({ length: 10 }, (_, k) => { const a = rad(k * 36 - 90), q = k % 2 ? r * 0.45 : r; return P(x + q * Math.cos(a), y + q * Math.sin(a), z); }));
  const round = (x, y, r) => poly(Array.from({ length: 48 }, (_, k) => { const a = (k / 24) * Math.PI; return [x + r * Math.cos(a), y + r * Math.sin(a)]; }));
  const hop = (u, h) => Math.sin(u * Math.PI) * h;
  /** A drawing in a 400 by 320 frame, fitted around `pts`. Its `view` is the part shown: all it ever touches, in a 400:284 frame. */
  const scene = (svg, pts, S, az = 45, k = 0.5) => { const C = Cam(az, k, S); fit(C, pts, 200, 160); return { C, P: proj(C), f: facing(C), g: mk("g", {}, svg) }; };
  /** A solid with three layers on top: a filled one, thin lines and strong ones. */
  const piece = (parent, cls = "") => {
    const e = solid(parent);
    if (cls) e.sil.classList.add(...cls.split(" "));
    e.fill = mk("path", { class: "sil g2" }, e.g); e.thin = mk("path", { class: "nf cr2" }, e.g); e.ink = mk("path", { class: "nf ink" }, e.g); e.top = mk("path", { class: "sil face" }, e.g);
    e.wipe = () => { put(e, NONE); [e.fill, e.thin, e.ink, e.top].forEach((p) => p.setAttribute("d", "")); };
    return e;
  };
  const set = (p, d) => p.setAttribute("d", d);

  /* Build: questions come off the tray and into the form, two of them trade places, and the rest make room. */
  FIGS.build = { story: true, view: "8 62 384 210", mount({ stage, svg }) {
    const W = 96, D = 184, H = 7, slot = (i) => 34 + i * 24;
    const { P, f, g } = scene(svg, [[0, D, -6], [206, 30, -6], [0, 0, 24], [206, 112, -6], [W, D, -6]], 1.44);
    put(solid(g), box(P, f, 0, 0, W, D, -6, 0, 11, 2.2));
    mk("path", { class: "nf tick2", d: line(P, 12, 62, 13, 0) }, g); mk("path", { class: "nf lo", d: line(P, 12, 44, 22, 0) }, g);
    put(solid(g), box(P, f, 120, 28, 206, 112, -6, 0, 12, 2.2));
    [36, 60, 84].forEach((y) => mk("path", { class: "nf lo", d: flat(P, rr(125, y, 201, y + 18, 5), 0) }, g));
    const row = mk("g", {}, g), sort = sorter(row);
    const mv = (t, a, b) => soft(part(t, a, b));
    const items = [
      { id: "stars", at: () => [10, slot(0), 0] },
      { id: "text", at: (t) => [10, slot(1 + mv(t, 0.3, 0.8) + mv(t, 2, 2.6)), 0] },
      { id: "pick", at: (t) => [10, slot(2 + mv(t, 0.3, 0.8) - mv(t, 1.9, 2.7)), hop(part(t, 1.9, 2.7), 26)] },
      { id: "go", at: (t) => [10, slot(3 + mv(t, 0.3, 0.8) + mv(t, 2.9, 3.4)), 0] },
      { id: "date", at: () => [125, 84, 0] },
      { id: "slide", at: (t) => { const u = mv(t, 0.45, 1.35); return [lerp(125, 10, u), lerp(36, slot(1), u), hop(part(t, 0.45, 1.35), 44)]; } },
      { id: "yes", at: (t) => { const u = mv(t, 3, 3.9); return [lerp(125, 10, u), lerp(60, slot(4), u), hop(part(t, 3, 3.9), 44)]; } },
    ].map((it) => { const e = piece(row, it.id === "go" ? "hi" : ""); return { ...it, e, g: e.g, d: 0 }; });
    return story(stage, 5.4, 4.8, (t) => {
      items.forEach((it) => {
        const [x, y, z] = it.at(t), T = z + H, e = it.e, my = y + 9;
        put(e, box(P, f, x, y, x + (it.id === "go" ? 44 : 76), y + 18, z, T, 5, 1.2));
        it.d = z > 0.5 ? 999 : x + y;
        if (it.id === "stars") { const n = 1 + Math.floor(part(t, 1.2, 1.8) * 3.99); set(e.fill, [0, 1, 2, 3, 4].filter((k) => k < n).map((k) => star(P, x + 12 + k * 13, my, 5.6, T)).join("")); set(e.top, [0, 1, 2, 3, 4].filter((k) => k >= n).map((k) => star(P, x + 12 + k * 13, my, 5.6, T)).join("")); }
        if (it.id === "text") { set(e.thin, line(P, x + 9, x + 34, my, T)); set(e.ink, line(P, x + 9, x + 9 + 48 * mv(t, 2.6, 3.2) + 0.1, my, T)); }
        if (it.id === "pick") { const on = t > 2.9; set(e.top, dot(P, x + 13, my, 5, T) + dot(P, x + 47, my, 5, T)); set(e.thin, line(P, x + 23, x + 35, my, T) + line(P, x + 57, x + 68, my, T)); set(e.fill, ""); set(e.ink, on ? dot(P, x + 47, my, 1.6, T) : ""); }
        if (it.id === "slide") { const k = x + 12 + 36 * mv(t, 1.4, 1.95) + 4; set(e.thin, line(P, x + 9, x + 67, my, T)); set(e.ink, line(P, x + 9, k, my, T)); set(e.top, dot(P, k, my, 5.4, T)); }
        if (it.id === "yes") { const u = back(part(t, 4, 4.4)); set(e.fill, flat(P, rr(x + 9, my - 5.5, x + 33, my + 5.5, 5.5), T)); set(e.top, dot(P, x + 15 + 12 * u, my, 4, T)); set(e.thin, line(P, x + 43, x + 66, my, T)); e.fill.classList.toggle("on", u > 0.5); }
        if (it.id === "date") { set(e.thin, [0, 1, 2, 3].map((k) => flat(P, rr(x + 9 + k * 15, my - 5, x + 20 + k * 15, my + 5, 2), T)).join("")); }
      });
      sort(items);
    });
  } };

  /* Logic: the second answer is picked, and the question that goes with it comes up between the others. */
  FIGS.logic = { story: true, view: "27 52 346 246", mount({ stage, svg }) {
    const { P, f, g } = scene(svg, [[0, 136, -6], [100, 0, -6], [0, 0, 16], [100, 136, -6]], 2.1);
    put(solid(g), box(P, f, 0, 0, 100, 136, -6, 0, 11, 2));
    mk("path", { class: "nf tick2", d: line(P, 12, 66, 14, 0) }, g);
    const a = piece(g), b = piece(g), hid = piece(g, "g3"), rest = [0, 1].map(() => piece(g));
    return story(stage, 4.6, 3.8, (t) => {
      const press = hop(part(t, 0.7, 1.05), 1), on = t > 0.86, up = back(part(t, 1.3, 1.9)), room = soft(part(t, 1.1, 1.6));
      put(a, box(P, f, 12, 26, 47, 46, 0, 9, 6, 1.3)); put(b, box(P, f, 53, 26, 88, 46, 0, 9 - 6 * press, 6, 1.3));
      a.sil.classList.toggle("hi", !on); b.sil.classList.toggle("hi", on);
      set(a.thin, line(P, 21, 38, 36, 9)); set(b.thin, line(P, 62, 79, 36, 9 - 6 * press));
      if (up < 0.03) hid.wipe(); else {
        put(hid, box(P, f, 12, 54, 88, 74, 0, 12 * up, 6, 1.3));
        set(hid.ink, line(P, 21, 21 + 50 * soft(part(t, 2.1, 2.9)) + 0.1, 64, 12 * up));
      }
      rest.forEach((e, i) => { const y = 54 + i * 27 + 27 * room; put(e, box(P, f, 12, y, 88, y + 20, 0, 6, 6, 1.3)); set(e.thin, line(P, 21, [58, 46][i], y + 10, 6)); });
    });
  } };

  /* Pages: one page after another turns over to the finished pile, and the bar in front fills up. */
  FIGS.pages = { story: true, view: "8 30 383 272", mount({ stage, svg }) {
    const { P, f, g } = scene(svg, [[0, 122, -6], [188, 0, 0], [0, 0, 44], [188, 122, -6]], 1.74);
    [[0, 82], [106, 188]].forEach(([a, b]) => mk("path", { class: "nf dash", d: flat(P, rr(a, 0, b, 92, 9), -1) }, g));
    const low = mk("g", {}, g), sort = sorter(low);
    const pgs = [0, 1, 2].map((n) => { const e = piece(low); return { n, id: n, e, g: e.g, d: 0 }; });
    put(solid(g), box(P, f, 0, 106, 188, 122, -6, 2, 8, 1.6));
    const bar = solid(g); bar.sil.classList.add("hi");
    return story(stage, 4.8, 4, (t) => {
      let done = 0;
      pgs.forEach((p) => {
        const u = part(t, 0.5 + p.n * 0.95, 1.2 + p.n * 0.95), m = soft(u), x = lerp(0, 106, m), z = lerp((2 - p.n) * 8, p.n * 8, m) + hop(u, 34), T = z + 6, e = p.e;
        done += m; p.d = u > 0 && u < 1 ? 99 : u >= 1 ? 20 + p.n : 10 - p.n;
        put(e, box(P, f, x, 0, x + 82, 92, z, T, 9, 1.6));
        const last = p.n === 2 && u >= 1; e.sil.classList.toggle("g3", last);
        set(e.thin, line(P, x + 12, x + 50, 16, T) + (last ? "" : flat(P, rr(x + 12, 28, x + 70, 44, 4), T) + flat(P, rr(x + 12, 52, x + 70, 68, 4), T)));
        const w = last ? back(part(t, 3.2, 3.6)) : 0; set(e.ink, w > 0.05 ? tickAt(P, x + 41, 52, T, 2.1 * w) : "");
      });
      const w = lerp(16, 182, done / 3); put(bar, box(P, f, 3, 108.5, 3 + w, 119.5, 2, 9, 5.5, 1.2));
      sort(pgs);
    });
  } };

  /* Score: each answer that lands moves the needle, and the result lights up. */
  FIGS.score = { story: true, view: "24 33 352 250", mount({ stage, svg }) {
    const X = 66, R = 56, YB = 8, YF = 20, ZC = 10;
    const { P, f, g } = scene(svg, [[-4, 76, -6], [136, 0, -6], [X, YB, ZC + R], [136, 76, -6], [-4, 0, 0]], 2.24, 24, 0.36);
    put(solid(g), box(P, f, -4, 0, 136, 76, -6, 0, 12, 2.2));
    const arc = (r, a0, a1, y, n = 28) => Array.from({ length: n + 1 }, (_, k) => { const a = rad(lerp(a0, a1, k / n)); return P(X + r * Math.cos(a), y, ZC + r * Math.sin(a)); });
    const shell = (y) => [P(X - R, y, 0), ...arc(R, 180, 0, y), P(X + R, y, 0)];
    mk("path", { class: "sil", d: poly(hull(shell(YB).concat(shell(YF)))) }, g);
    mk("path", { class: "sil", d: poly(shell(YF)) }, g);
    const bands = [[176, 124], [118, 62], [56, 4]].map(([a, b]) => mk("path", { class: "sil", d: poly(arc(46, a, b, YF).concat(arc(30, b, a, YF))) }, g));
    const hand = mk("path", { class: "sil hi" }, mk("g", {}, g)), hub = mk("path", { class: "sil face" }, g);
    set(hub, poly(arc(6, 0, 360, YF + 1)));
    const tiles = [0, 1, 2].map(() => piece(g));
    return story(stage, 4.4, 3.7, (t) => {
      let u = 0; [0, 1, 2].forEach((k) => { u += back(part(t, 0.85 + k * 0.8, 1.4 + k * 0.8)); });
      const a = rad(lerp(172, 26, u / 3)), n = a + Math.PI / 2, tip = [X + 42 * Math.cos(a), ZC + 42 * Math.sin(a)], q = (s) => [X + 3.4 * s * Math.cos(n), ZC + 3.4 * s * Math.sin(n)];
      set(hand, poly([P(q(1)[0], YF + 1, q(1)[1]), P(tip[0], YF + 1, tip[1]), P(q(-1)[0], YF + 1, q(-1)[1])]));
      bands.forEach((b, k) => { const on = u > k + 0.5; b.classList.toggle("g3", on && k === 0); b.classList.toggle("g2", on && k === 1); b.classList.toggle("hi", on && k === 2); });
      tiles.forEach((e, k) => {
        const s = part(t, 0.4 + k * 0.8, 0.95 + k * 0.8), x = 4 + k * 43; if (s <= 0) { e.wipe(); return; }
        const z = 46 * (1 - soft(s)), T = z + 7; see(e.g, s * 4);
        put(e, box(P, f, x, 40, x + 37, 66, z, T, 6, 1.3)); e.sil.classList.toggle("g3", s >= 1);
        set(e.ink, tickAt(P, x + 18, 53, T, 0.95));
      });
    });
  } };

  /* Sign: a file lands on the form, then a pen signs it. */
  FIGS.sign = { story: true, view: "3 11 394 280", mount({ stage, svg }) {
    const { P, f, g } = scene(svg, [[0, 136, -6], [104, 0, -6], [0, 0, 44], [104, 136, -6]], 2.02);
    put(solid(g), box(P, f, 0, 0, 104, 136, -6, 0, 11, 2));
    mk("path", { class: "nf lo", d: line(P, 58, 92, 20, 0) + line(P, 58, 84, 31, 0) + line(P, 58, 90, 42, 0) }, g);
    mk("path", { class: "nf dash", d: flat(P, rr(11, 11, 49, 59, 6), 0) }, g);
    mk("path", { class: "nf", d: line(P, 14, 90, 122, 0) }, g);
    const file = piece(g, "g3"), name = mk("path", { class: "nf ink" }, g), pen = mk("g", {}, g), nib = mk("path", { class: "sil face" }, pen), body = mk("path", { class: "sil hi" }, pen), cap = mk("path", { class: "nf shine" }, pen);
    const at2 = (u) => [18 + 62 * u + 8 * Math.sin(u * 21), 102 + 13 * Math.cos(u * 21) * (1 - u * 0.55) + 4 * u];
    const ring = (x, y, z, r) => ringAt(P, at(circ(r, 18), x, y), z);
    return story(stage, 4.7, 3.9, (t) => {
      const s = part(t, 0.2, 0.9);
      if (s <= 0) file.wipe(); else {
        const z = 52 * (1 - ease(s)), T = z + 6; see(file.g, s * 4);
        put(file, box(P, f, 13, 13, 47, 57, z, T, 5, 1.2));
        set(file.thin, line(P, 20, 40, 42, T) + line(P, 20, 34, 49, T)); set(file.fill, flat(P, rr(19, 19, 41, 36, 3), T)); set(file.top, dot(P, 30, 27.5, 4.5, T));
      }
      const u = soft(part(t, 1.25, 3.1)), n = Math.round(90 * u);
      set(name, n > 0 ? open(Array.from({ length: n + 1 }, (_, k) => { const q = at2((k / 90)); return P(q[0], q[1], 0); })) : "");
      const inn = ease(part(t, 0.85, 1.25)), out = soft(part(t, 3.15, 3.7)), q = at2(u), lift = (1 - inn) * 40 + out * 9, x = q[0] + out * 14, y = q[1] + out * 4;
      see(pen, inn);
      set(nib, poly(hull([P(x, y, lift)].concat(ring(x + 5, y - 5, lift + 13, 3.6)))));
      set(body, poly(hull(ring(x + 5, y - 5, lift + 13, 3.9).concat(ring(x + 24, y - 24, lift + 64, 3.9)))));
      set(cap, seg(P(x + 19, y - 17, lift + 50), P(x + 11, y - 9, lift + 28)));
    });
  } };

  /* Book: a wave runs over the days, and one of them is taken. */
  FIGS.book = { story: true, view: "26 48 348 247", mount({ stage, svg }) {
    const NX = 5, NY = 4, CW = 24, CD = 23, W = NX * CW + 12, D = NY * CD + 36;
    const { P, f, g } = scene(svg, [[0, D, -7], [W, 0, -7], [0, 0, 20], [W, D, -7]], 1.92);
    put(solid(g), box(P, f, 0, 0, W, D, -7, 0, 12, 2.2));
    const head = piece(g, "hi"); put(head, box(P, f, 6, 6, W - 6, 24, 0, 6, 6, 1.4)); set(head.thin, line(P, 48, W - 48, 15, 6));
    [26, W - 26].forEach((x) => { const e = solid(g); put(e, disc(P, f, x, 15, 4.2, 6, 17, 1)); });
    const days = []; for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) days.push({ i, j, e: piece(g) });
    const taken = new Set(["0,0", "3,0", "1,2", "4,2", "0,3"]);
    return story(stage, 4.2, 3.4, (t) => {
      days.forEach(({ i, j, e }) => {
        const me = i === 2 && j === 1, w = hop(part(t, 0.2 + (i + j) * 0.13, 0.75 + (i + j) * 0.13), 9), up = me ? back(part(t, 1.7, 2.2)) : 0;
        const x = 6 + i * CW + 2, y = 30 + j * CD + 2, T = 2.5 + w + 14 * up;
        put(e, box(P, f, x, y, x + CW - 4, y + CD - 4, 0, T, 5, 1.2));
        e.sil.classList.toggle("g3", taken.has(`${i},${j}`)); e.sil.classList.toggle("hi", me && up > 0.4);
        if (me) { const k = back(part(t, 2.2, 2.6)); set(e.top, ""); e.ink.setAttribute("class", "nf tick"); set(e.ink, k > 0.05 ? tickAt(P, x + 10, y + 10, T, 0.95 * k) : ""); }
      });
    });
  } };

  /* Consent: the globe turns to the visitor's region, and where the law asks for it, the box gets its tick. */
  FIGS.consent = { story: true, view: "3 -6 424 301", mount({ stage, svg }) {
    const R = 44, G = [44, 44, 50], { C, P, f, g } = scene(svg, [[0, 92, -6], [178, 20, -6], [44, 44, 101], [178, 92, -6], [0, 0, 0]], 1.7);
    put(solid(g), disc(P, f, 44, 44, 34, -6, 2, 2));
    put(solid(g), box(P, f, 104, 18, 178, 92, -6, 0, 13, 2.2));
    const zf = Math.sqrt(1 - C.k * C.k), c0 = P(...G);
    const on = (lat, lon) => { const a = rad(lat), b = rad(lon), x = Math.cos(a) * Math.cos(b), y = Math.cos(a) * Math.sin(b), z = Math.sin(a), Y = (x + y) * Math.SQRT1_2; return { q: P(G[0] + R * x, G[1] + R * y, G[2] + R * z), v: Y * zf + z * C.k }; };
    mk("path", { class: "sil", d: round(...c0, R * C.S) }, g);
    const land = [[34, 40, 25], [8, 150, 28], [-22, 60, 20], [44, 250, 24], [-8, 300, 26]].map(([lat, lon, r], i) => ({ lat, lon, r, el: mk("path", { class: i ? "sil g3" : "sil g2" }, g) }));
    const grid = mk("path", { class: "nf lo" }, g), pin = mk("path", { class: "sil hi" }, g), eye = mk("path", { class: "sil face" }, g);
    const curve = (pts) => { let d = "", run = []; pts.concat({ v: -1 }).forEach((p) => { if (p.v > 0) run.push(p.q); else { d += open(run); run = []; } }); return d; };
    const tick = piece(g);
    return story(stage, 4.4, 3.6, (t) => {
      const spin = lerp(-250, 0, ease(part(t, 0, 1.9)));
      set(grid, [0, 45, 90, 135, 180, 225, 270, 315].map((l) => curve(Array.from({ length: 37 }, (_, k) => on(-90 + k * 5, l + spin)))).join("") + [-40, 0, 40].map((a) => curve(Array.from({ length: 73 }, (_, k) => on(a, k * 5)))).join(""));
      land.forEach((l) => { const pts = Array.from({ length: 26 }, (_, k) => { const a = (k / 26) * 2 * Math.PI, w = l.r * (1 + 0.16 * Math.sin(a * 3 + l.lon)); return on(l.lat + w * 0.72 * Math.sin(a), l.lon + spin + (w * Math.cos(a)) / Math.cos(rad(l.lat))); }).filter((p) => p.v > 0.02).map((p) => p.q); set(l.el, pts.length > 6 ? poly(pts) : ""); see(l.el, (pts.length - 6) / 8); });
      const u = part(t, 1.7, 2.15), q = on(34, 40).q, py = q[1] - 60 * (1 - soft(u)), cy = py - 25;
      see(pin, u * 4); see(eye, u * 4);
      set(pin, poly(hull([[q[0], py]].concat(Array.from({ length: 28 }, (_, k) => { const a = (k / 28) * 2 * Math.PI; return [q[0] + 11.5 * Math.cos(a), cy + 11.5 * Math.sin(a)]; })))));
      set(eye, round(q[0], cy, 4.6));
      const T = 13 - 8 * hop(part(t, 2.3, 2.7), 1), k = back(part(t, 2.5, 3)), yes = t > 2.5;
      put(tick, box(P, f, 119, 33, 163, 77, 0, T, 9, 2)); tick.sil.classList.toggle("hi", yes); tick.ink.setAttribute("class", "nf tick"); set(tick.ink, k > 0.05 ? tickAt(P, 141, 55, T, 1.75 * k) : "");
    });
  } };

  /* Contact: what is known about someone comes in from three sides and fills in their card. */
  FIGS.contact = { story: true, view: "17 21 363 258", mount({ stage, svg }) {
    const { C, P, f, g } = scene(svg, [[0, 106, -8], [152, 0, -8], [33, 33, 52], [152, 106, -8]], 1.98);
    put(solid(g), box(P, f, 0, 0, 152, 106, -8, 0, 13, 2.4));
    mk("path", { class: "nf lo", d: line(P, 12, 140, 66, 0) }, g);
    const pad = solid(g), body = mk("path", { class: "sil hi" }, mk("g", {}, g)), face = mk("path", { class: "sil face" }, g); pad.sil.classList.add("g3"); put(pad, box(P, f, 11, 11, 55, 55, 0, 3, 10, 1.6));
    const name = mk("path", { class: "nf ink" }, g), sub = mk("path", { class: "nf lo" }, g);
    const bits = [[24, 86, 6, 88], [80, 86, 96, 96], [80, 42, 140, 24]].map(([x, y, x0, y0], i) => ({ x, y, x0, y0, i, e: piece(g, ["g2", "g3", "hi"][i]) }));
    return story(stage, 4.2, 3.5, (t) => {
      const up = back(part(t, 0.1, 0.65)), foot = at(circ(14, 30), 33, 33), neck = at(circ(5, 20), 33, 33);
      set(body, up < 0.05 ? "" : poly(hull(ringAt(P, foot, 3).concat(ringAt(P, foot, 3 + 5 * up), ringAt(P, neck, 3 + 26 * up)))));
      set(face, up < 0.05 ? "" : round(...P(33, 33, 3 + 35 * up), 9 * C.S * Math.min(1, up)));
      const w = soft(part(t, 0.6, 1.1)); set(name, w > 0.02 ? line(P, 64, 64 + 58 * w, 20, 0) : "");
      const lines = [];
      bits.forEach((b) => {
        const u = part(t, 0.9 + b.i * 0.55, 1.6 + b.i * 0.55), m = soft(u); if (u <= 0) { b.e.wipe(); return; }
        const x = lerp(b.x0, b.x, m), y = lerp(b.y0, b.y, m), z = lerp(58, 0, m), Z = z + 6; see(b.e.g, u * 3);
        put(b.e, box(P, f, x - 11, y - 11, x + 11, y + 11, z, Z, 6, 1.3));
        if (b.i === 0) set(b.e.thin, open([P(x - 6, y - 4, Z), P(x, y + 2, Z), P(x + 6, y - 4, Z)]) + flat(P, rr(x - 6, y - 4, x + 6, y + 5, 1), Z));
        if (b.i === 1) set(b.e.thin, line(P, x - 6, x + 6, y - 4, Z) + line(P, x - 6, x + 6, y, Z) + line(P, x - 6, x + 2, y + 4, Z));
        if (b.i === 2) { set(b.e.thin, ""); b.e.ink.setAttribute("class", "nf tick"); set(b.e.ink, tickAt(P, x, y, Z, 0.85)); }
        const k = soft(part(t, 1.6 + b.i * 0.55, 2 + b.i * 0.55)), end = [62, 134, 134][b.i];
        if (k > 0.02) lines.push(line(P, b.x + 17, lerp(b.x + 17, end, k), b.y - 4, 0), line(P, b.x + 17, lerp(b.x + 17, end - 14, k), b.y + 5, 0));
      });
      set(sub, lines.join(""));
    });
  } };

  /* Guard: letters pass through the gate. Two are real and land in the tray, one is spam and is thrown off the belt. */
  FIGS.guard = { story: true, view: "8 52 390 277", mount({ stage, svg }) {
    const { P, f, g } = scene(svg, [[0, 48, -6], [212, -2, -6], [60, -8, 62], [120, 96, -14], [0, 0, 0]], 1.84);
    put(solid(g), box(P, f, 0, 0, 140, 44, -6, 0, 12, 2)); put(solid(g), box(P, f, 156, -2, 212, 46, -6, 0, 10, 2));
    mk("path", { class: "nf dash", d: line(P, 14, 128, 22, 0) }, g);
    const lane = mk("g", {}, g), sort = sorter(lane), far = solid(lane), gate = mk("g", {}, lane), near = solid(gate), bar = piece(gate);
    put(far, box(P, f, 58, -10, 68, -2, -6, 42, 2.4, 0.8)); put(near, box(P, f, 58, 46, 68, 54, -6, 42, 2.4, 0.8));
    const mail = [0, 1, 2].map((n) => { const e = letter(lane, n === 1 ? "face" : n ? "hi" : "g2"); e.x = mk("path", { class: "nf tick2" }, e.g); return { n, id: n, e, g: e.g, d: 0 }; });
    return story(stage, 5, 4.2, (t) => {
      let light = "";
      mail.forEach((m) => {
        const s = t - 0.15 - m.n * 0.95, e = m.e, bad = m.n === 1; m.d = 10;
        if (s <= 0) { put(e, NONE); set(e.fold, ""); set(e.x, ""); return; }
        let x = lerp(20, 63, soft(part(s, 0, 0.6))), y = 22, z = 1;
        if (s > 0.55 && s < 1.15) light = bad ? "g3" : "hi";
        if (!bad) { const u = part(s, 0.85, 1.6); x += soft(u) * 121; z = 1 + hop(u, 22) + (m.n ? 5 * soft(u) : 0); if (u > 0.3) m.d = 30 + m.n; }
        else { const u = part(s, 0.95, 1.75); x += 42 * u; y += 62 * u; z = 1 + 58 * u - 65 * u * u; if (u > 0.15) m.d = 40; }
        see(e.g, s * 5); putLetter(P, f, e, x, y, z, 34, 24, 4.5);
        set(e.x, bad && s > 0.6 ? open([P(x - 6, y - 6, z + 4.5), P(x + 6, y + 6, z + 4.5)]) + open([P(x + 6, y - 6, z + 4.5), P(x - 6, y + 6, z + 4.5)]) : "");
      });
      put(bar, box(P, f, 56, -12, 70, 56, 42, 52, 4, 1.2)); bar.sil.classList.toggle("hi", light === "hi"); bar.sil.classList.toggle("g3", light === "g3");
      sort(mail.concat([{ id: "far", d: 1, g: far.g }, { id: "gate", d: 20, g: gate }]));
    });
  } };

  /* Go live: the switch is flipped and the form comes up. */
  FIGS.golive = { story: true, view: "17 39 365 259", mount({ stage, svg }) {
    const { P, f, g } = scene(svg, [[-10, 134, -6], [184, 24, -6], [0, 0, 16], [184, 76, -6], [96, 134, -6]], 1.7);
    const waves = [0, 1].map(() => mk("path", { class: "nf dash" }, g));
    put(solid(g), box(P, f, 0, 0, 92, 124, -6, 0, 11, 2.2));
    const title = mk("path", { class: "nf tick2", d: line(P, 12, 62, 15, 0) }, g);
    const rows = [28, 52, 76].map((y, i) => ({ y, i, e: piece(g) })), go = piece(g);
    put(solid(g), box(P, f, 108, 22, 184, 72, -6, 0, 14, 2.2));
    const track = solid(g), knob = solid(g); void title;
    return story(stage, 4, 3.2, (t) => {
      const u = soft(part(t, 0.5, 0.95)), on = u > 0.5;
      put(track, box(P, f, 116, 31, 176, 63, 0, 6, 15, 1.6)); track.sil.classList.toggle("hi", on);
      put(knob, disc(P, f, lerp(132, 160, u), 47, 12.5, 6, 15, 2)); knob.sil.classList.add("face");
      rows.forEach((r) => { const up = back(part(t, 0.9 + r.i * 0.16, 1.45 + r.i * 0.16)), z = 1.5 + 8 * up; put(r.e, box(P, f, 11, r.y, 81, r.y + 17, 0, z, 5, 1.2)); set(r.e.thin, line(P, 19, [58, 48, 64][r.i], r.y + 8.5, z)); });
      const up = back(part(t, 1.4, 1.95)); put(go, box(P, f, 11, 101, 53, 116, 0, 1.5 + 9 * up, 5, 1.2)); go.sil.classList.toggle("hi", up > 0.3);
      waves.forEach((w, k) => { const s = ease(part(t, 1 + k * 0.35, 2.2 + k * 0.35)), d = 6 + 9 * k; set(w, s > 0.02 ? flat(P, rr(-d * s, -d * s, 92 + d * s, 124 + d * s, 12 + d), -6) : ""); see(w, s * (1 - k * 0.3)); });
    });
  } };

  /* Connect: your tools click into Claritia one by one, and a light comes on for each. */
  FIGS.connect = { story: true, view: "26 24 348 247", mount({ stage, svg }) {
    const B = 86, { P, f, g } = scene(svg, [[0, 142, 0], [142, 0, 0], [0, 0, 34], [142, 142, 0]], 1.8);
    put(solid(g), box(P, f, 0, 0, B, B, 0, 26, 14, 2.6));
    const spots = [[24, 24], [62, 24], [24, 62], [62, 62]], lights = spots.map(() => solid(g));
    const tools = [[0, 22], [1, 22], [0, 64], [1, 64]].map(([side, v], i) => ({ side, v, i, pin: solid(g), e: piece(g, ["g2", "hi", "g3", "g2"][i]) }));
    return story(stage, 4.2, 3.5, (t) => {
      tools.forEach((o) => {
        const s = part(t, 0.3 + o.i * 0.55, 0.95 + o.i * 0.55), gap = lerp(28, 3, back(s) > 1 ? 1 : back(s)), a = B + gap, b = a + 28, xy = (u0, u1, v0, v1) => (o.side ? [u0, v0, u1, v1] : [v0, u0, v1, u1]);
        const q = xy(a - 9 > B ? a - 9 : B, a + 1, o.v - 5, o.v + 5), r = xy(a, b, o.v - 15, o.v + 15);
        see(o.e.g, s * 4 + 0.15); see(o.pin.g, s * 4 + 0.15);
        put(o.pin, gap < 3.2 ? NONE : box(P, f, ...q, 9, 15, 1, 0.5)); put(o.e, box(P, f, ...r, 0, 24, 7, 1.8));
        const cx = (r[0] + r[2]) / 2, cy = (r[1] + r[3]) / 2; set(o.e.top, dot(P, cx, cy, 6, 24));
        const on = back(part(t, 0.85 + o.i * 0.55, 1.2 + o.i * 0.55)); put(lights[o.i], disc(P, f, ...spots[o.i], 10, 26, 28 + 7 * on, 1.4)); lights[o.i].sil.classList.toggle("hi", on > 0.4);
      });
    });
  } };

  /* Share: copies of the form travel to a page, a phone and a code people can scan. */
  FIGS.share = { story: true, view: "15 21 377 268", mount({ stage, svg }) {
    const { P, f, g } = scene(svg, [[-30, 142, -5], [142, -30, -5], [-30, -36, 12], [128, 128, -5]], 1.64);
    const ends = [{ x: 112, y: 4, w: 30, d: 25 }, { x: 4, y: 112, w: 19, d: 31 }, { x: 104, y: 104, w: 23, d: 23 }];
    ends.forEach((e) => mk("path", { class: "nf dash", d: seg(P(0, 0, -5), P(e.x, e.y, -5)) }, g));
    const src = piece(g); put(src, box(P, f, -30, -36, 30, 36, -5, 5, 9, 2));
    set(src.thin, flat(P, rr(-21, -14, 21, -3, 3), 5) + flat(P, rr(-21, 3, 21, 14, 3), 5)); set(src.ink, line(P, -20, 8, -25, 5)); set(src.fill, flat(P, rr(-21, 20, 3, 29, 3), 5)); src.fill.classList.add("on");
    const pads = ends.map((e) => ({ ...e, el: piece(g) })), fly = ends.map(() => piece(g, "g2"));
    return story(stage, 4.2, 3.5, (t) => {
      pads.forEach((p, i) => {
        const hit = back(part(t, 1.1 + i * 0.6, 1.5 + i * 0.6)), T = 3 + 9 * hit, { x, y, w, d, el } = p;
        put(el, box(P, f, x - w, y - d, x + w, y + d, -5, T, i === 1 ? 8 : 6, 1.8)); el.sil.classList.toggle("g3", hit > 0.4);
        if (i === 0) { set(el.thin, line(P, x - w + 3, x + w - 3, y - d + 11, T)); set(el.top, [0, 1, 2].map((k) => dot(P, x - w + 7 + k * 6, y - d + 6, 1.8, T)).join("")); set(el.fill, hit > 0.4 ? flat(P, rr(x - 16, y - 7, x + 16, y + 17, 4), T) : ""); }
        if (i === 1) { set(el.thin, line(P, x - 5, x + 5, y - d + 6, T)); set(el.fill, hit > 0.4 ? flat(P, rr(x - 12, y - 16, x + 12, y + 20, 4), T) : ""); }
        if (i === 2) { const c = [[-10, -10], [10, -10], [-10, 10]]; set(el.top, c.map(([a, b]) => flat(P, rr(x + a - 7, y + b - 7, x + a + 7, y + b + 7, 2), T)).join("")); set(el.ink, c.map(([a, b]) => flat(P, rr(x + a - 1.6, y + b - 1.6, x + a + 1.6, y + b + 1.6, 1), T)).join("") + line(P, x + 6, x + 14, y + 6, T) + line(P, x + 10, x + 16, y + 14, T)); }
      });
      fly.forEach((e, i) => {
        const u = part(t, 0.35 + i * 0.6, 1.15 + i * 0.6); if (u <= 0 || u >= 1) { e.wipe(); return; }
        const m = soft(u), x = ends[i].x * m, y = ends[i].y * m, z = lerp(6, 4, m) + hop(u, 40); see(e.g, Math.min(1, u * 5));
        put(e, box(P, f, x - 13, y - 16, x + 13, y + 16, z, z + 5, 4, 1.1)); set(e.thin, line(P, x - 7, x + 6, y - 7, z + 5) + line(P, x - 7, x + 7, y, z + 5) + line(P, x - 7, x + 1, y + 7, z + 5));
      });
    });
  } };
})();
