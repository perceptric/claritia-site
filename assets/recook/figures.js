/* Claritia's own line drawings on the Hairline engine (assets/hairline/kernel.js, MIT). recook.js loads this file when a
   drawing comes near. A drawing with a `tour` answers to the pointer; a drawing with `story` plays a short loop, and
   everything in it is worked out from one number, the time, so it can stop, restart and stand still anywhere. */
(function () {
  "use strict";
  const { Cam, clamp, lerp, rad, facing, fit, fillet, prism, proj, rings, circ, spring, stepS, mk, pointer, put, register, disposer, solid, hull, poly, open, seg, ringAt } = window.HL;
  const FIGS = (window.RCFIGS = {});
  const box = (P, f, x0, y0, x1, y1, z0, z1, r = 2, b = 1) => { const [o, i] = rings(x0, y0, x1, y1, r, b); return prism(P, f, o, i, z0, z1); };
  const at = (ring, x, y) => ring.map((q) => ({ u: q.u + x, v: q.v + y, nu: q.nu, nv: q.nv }));
  const disc = (P, f, x, y, R, z0, z1, b = 1) => prism(P, f, at(circ(R, 40), x, y), at(circ(R - b, 40), x, y), z0, z1);
  /* Every figure is one number that springs between rest and busy, or a set of them. draw() runs only while they move. */
  const live = (stage, svg, tick, move, leave) => {
    const bag = disposer(), B = register(stage, tick);
    bag.add(B.unregister);
    bag.add(pointer(stage, { move: (p) => { move(p); B.wake(); }, leave: () => { leave(); B.wake(); } }));
    bag.add(() => svg.replaceChildren());
    B.wake();
    return { destroy: bag.dispose };
  };
  const near = (p, x, y, R) => clamp(1.25 - Math.hypot(p[0] - x, p[1] - y) / R, 0, 1);

  /* Plug: your agent and Claritia. It slides in and the light comes on. */
  FIGS.plug = { tour: [[330, 90], [210, 160], [180, 150], [370, 300], null], mount({ stage, svg }) {
    const C = Cam(45, 0.5, 1.6);
    fit(C, [[-8, -8, -6], [148, 66, -6], [148, -8, 0], [-8, 66, 0], [0, 0, 66]], 200, 162);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    put(solid(g), box(P, f, -8, -8, 148, 66, -6, 0, 12, 2.2));
    put(solid(g), box(P, f, 0, 0, 28, 58, 0, 54, 7, 2));
    [21, 37].forEach((y) => mk("path", { class: "nf", d: poly(circ(4.4, 20).map((q) => P(28, y + q.u, 27 + q.v))) }, g));
    const lamp = solid(g); put(lamp, disc(P, f, 14, 29, 8, 54, 60, 1.6));
    const halo = mk("path", { class: "nf lo" }, g);
    const pins = [solid(g), solid(g)], cable = [mk("path", { class: "nf" }, g), mk("path", { class: "nf" }, g)], body = solid(g), grip = mk("path", { class: "nf cr2" }, body.g);
    body.sil.classList.add("hi");
    const s = spring(26, { eps: 0.02, k: 80, c: 13 }); let was = NaN;
    return live(stage, svg, (dt) => {
      const m = stepS(s, dt);
      if (s.x === was) return m;
      was = s.x;
      const x = 28 + Math.max(0, s.x), on = s.x < 4;
      pins.forEach((e, k) => { const y = 21 + k * 16; if (x - 28 < 0.6) { put(e, { sil: "", crease: "" }); return; } put(e, box(P, f, Math.max(28, x - 17), y - 2, x + 1, y + 2, 25, 29, 0.8, 0.4)); });
      put(body, box(P, f, x, 11, x + 42, 47, 12, 42, 9, 2));
      grip.setAttribute("d", [14, 21, 28].map((d) => seg(P(x + d, 19, 42), P(x + d, 39, 42))).join(""));
      const e = x + 42; [26.5, 31.5].forEach((y, k) => cable[k].setAttribute("d", open(Array.from({ length: 15 }, (_, i) => { const t = i / 14; return P(lerp(e - 4, 146, t), y + 9 * Math.sin(t * Math.PI * 1.6), lerp(22, 2, Math.min(1, t * 1.8))); }))));
      lamp.sil.classList.toggle("hi", on);
      halo.setAttribute("d", on ? poly(ringAt(P, at(circ(15, 40), 14, 29), 57)) + poly(ringAt(P, at(circ(21, 40), 14, 29), 57)) : "");
      return m;
    }, (p) => { s.t = lerp(34, 0, near(p, 200, 150, 120)); }, () => { s.t = 26; });
  } };

  // ---------- Stories ----------
  /* draw(t) paints the whole scene at t seconds. `rest` is the moment shown when nothing may move. */
  const story = (stage, len, rest, draw) => {
    let t = rest, on = false;
    const B = register(stage, (dt) => { if (!on) return false; t = (t + dt) % len; draw(t); return true; });
    draw(rest);
    return {
      play(fresh) { if (fresh) t = 0; on = true; B.wake(); },
      stop() { on = false; },
      still() { on = false; t = rest; draw(rest); },
      seek(s) { on = false; t = s; draw(s); },
      rest,
    };
  };
  const part = (t, a, b) => clamp((t - a) / (b - a), 0, 1);
  const ease = (x) => 1 - Math.pow(1 - x, 3);
  const soft = (x) => x * x * (3 - 2 * x);
  const back = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * Math.pow(x - 1, 3) + 1.7 * Math.pow(x - 1, 2));
  /** Up between a and b, down again between c and d. */
  const wave = (t, a, b, c, d, up = back) => (t < c ? up(part(t, a, b)) : 1 - soft(part(t, c, d)));
  const see = (g, o) => { g.style.opacity = o >= 1 ? "" : String(Math.max(0, o)); };
  const NONE = { sil: "", crease: "" };
  /** Paint order by nearness; the nodes move only when that order changes. */
  const sorter = (parent) => { let was = ""; return (items) => { const s = items.slice().sort((a, b) => a.d - b.d), key = s.map((i) => i.id).join(); if (key !== was) { was = key; s.forEach((i) => parent.appendChild(i.g)); } }; };
  /** A letter lying flat: the box and the fold of its flap. */
  const letter = (parent, cls = "hi") => { const e = solid(parent); e.sil.classList.add(cls); e.fold = mk("path", { class: "nf cr2" }, e.g); return e; };
  const putLetter = (P, f, e, x, y, z, w = 34, d = 24, h = 4) => {
    put(e, box(P, f, x - w / 2, y - d / 2, x + w / 2, y + d / 2, z, z + h, 3, 1));
    e.fold.setAttribute("d", open([P(x - w / 2 + 2, y - d / 2 + 2, z + h), P(x, y + d * 0.12, z + h), P(x + w / 2 - 2, y - d / 2 + 2, z + h)]));
  };

  window.RCKIT = { box, at, disc, story, part, ease, soft, back, see, NONE, sorter, letter, putLetter }; // for forms.js

  /* Learn: a scanner passes over your web page. Each part it reads stands up, and your colors come out beside it. */
  FIGS.learn = { story: true, view: "30 26 340 272", mount({ stage, svg }) {
    const W = 104, D = 138, C = Cam(45, 0.5, 1.62);
    fit(C, [[-14, 0, -6], [170, 118, -6], [170, 20, 0], [-4, D + 4, -6], [-14, 0, 50]], 200, 160);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    put(solid(g), box(P, f, -4, -4, W + 4, D + 4, -6, 0, 10, 2));
    const row = mk("g", {}, g);
    const bits = [[8, 8, 40, 17, 7], [74, 8, 96, 17, 7], [8, 26, 96, 62, 13], [8, 71, 82, 79, 5], [8, 86, 96, 94, 5], [8, 101, 60, 109, 5], [8, 117, 46, 130, 10]]
      .map(([x0, y0, x1, y1, h], i) => ({ x0, y0, x1, y1, h, i, el: solid(row) }));
    const gate = mk("g", {}, row), beam = mk("path", { class: "nf ray" }, gate), far = solid(gate), bar = solid(gate), near_ = solid(gate);
    bar.sil.classList.add("hi");
    put(solid(g), box(P, f, 124, 14, 170, 118, -6, 0, 10, 2));
    const inks = ["hi", "g2", "g3"].map((c, i) => { const el = solid(g); el.sil.classList.add(c); return { el, y: 34 + i * 32, at: 1.1 + i * 0.85 }; });
    let gap = -1;
    return story(stage, 7.6, 4.6, (t) => {
      const s = t < 4.9 ? lerp(-2, D + 1, soft(part(t, 0.2, 3.6))) : lerp(D + 1, -2, soft(part(t, 5.4, 7.2)));
      bits.forEach((b) => {
        const up = back(clamp((s - b.y0) / 24, 0, 1)), z = 1 + b.h * up;
        put(b.el, box(P, f, b.x0, b.y0, b.x1, b.y1, 0, z, 3, 1));
        b.el.sil.classList.toggle("g3", b.i === 2 && up > 0.4);
        b.el.sil.classList.toggle("hi", b.i === 6 && up > 0.4);
      });
      const n = bits.findIndex((b) => b.y0 > s), k = n < 0 ? bits.length : n;
      if (k !== gap) { gap = k; row.insertBefore(gate, k < bits.length ? bits[k].el.g : null); }
      put(far, box(P, f, -12, s - 4, -5, s + 4, 0, 40, 2.4, 0.8));
      put(near_, box(P, f, W + 5, s - 4, W + 12, s + 4, 0, 40, 2.4, 0.8));
      put(bar, box(P, f, -13, s - 5, W + 13, s + 5, 38, 46, 4, 1.2));
      beam.setAttribute("d", poly([P(-4, s, 38), P(W + 4, s, 38), P(W + 4, s, 0), P(-4, s, 0)]));
      inks.forEach((c) => { const u = wave(t, c.at, c.at + 0.6, 5.6 + c.at / 4, 6.2 + c.at / 4); put(c.el, u < 0.03 ? NONE : disc(P, f, 147, c.y, 12.5 * Math.min(1, 0.55 + u * 0.45), 0, 15 * u, 1.6)); });
    });
  } };

  /* Plan: the pieces of one launch are dealt from the pile onto the days, then approved one after another. */
  FIGS.plan = { story: true, view: "46 24 320 256", mount({ stage, svg }) {
    const CW = 46, CD = 34, W = 3 * CW + 12, D = 3 * CD + 12, C = Cam(45, 0.5, 1.6);
    fit(C, [[-58, -34, 0], [W, D, -7], [W, 0, 0], [0, D, 0], [-40, -40, 62]], 200, 162);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    const pile = [0, 1, 2, 3, 4].map(() => solid(g));
    put(solid(g), box(P, f, 0, 0, W, D, -7, 0, 11, 2.2));
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) mk("path", { class: "nf lo", d: poly(ringAt(P, rings(8 + i * CW, 8 + j * CD, 6 + (i + 1) * CW, 6 + (j + 1) * CD, 6, 1)[0], 0)) }, g);
    // [day, row, kind] from the far corner to the near one, so a flying piece only passes over what is behind it
    const cards = [[0, 0, "page"], [1, 0, "post"], [0, 1, "mail"], [1, 1, "post"], [2, 1, "mail"]].map(([i, j, kind], n) => {
      const el = solid(g), ink = mk("path", { class: "nf cr2" }, el.g), tick = mk("path", { class: "nf tick" }, el.g);
      return { x: 7 + (i + 0.5) * CW, y: 7 + (j + 0.5) * CD, kind, n, el, ink, tick, at: 0.5 + n * 0.55 };
    });
    const HW = 17, HD = 11.5, H = 5;
    return story(stage, 7.6, 5.4, (t) => {
      const left = cards.filter((c) => t < c.at).length, again = back(part(t, 6.9, 7.5));
      pile.forEach((e, k) => { const up = k < left ? 1 : again; put(e, up < 0.03 || (k >= left && t < 6.9) ? NONE : box(P, f, -46, -34, -12, -11, k * 6 * up, k * 6 * up + 5, 3, 1)); });
      cards.forEach((c) => {
        const u = part(t, c.at, c.at + 0.75), m = soft(u), out = soft(part(t, 6.2 + c.n * 0.06, 6.8 + c.n * 0.06));
        see(c.el.g, 1 - out);
        if (u <= 0) { put(c.el, NONE); c.ink.setAttribute("d", ""); c.tick.setAttribute("d", ""); return; }
        const yes = part(t, 3.9 + c.n * 0.16, 4.35 + c.n * 0.16), hop = Math.sin(yes * Math.PI) * 13;
        const x = lerp(-29, c.x, m), y = lerp(-22.5, c.y, m), z = lerp((4 - c.n) * 6, 0, m) + Math.sin(u * Math.PI) * 34 + hop - out * 8, T = z + H;
        put(c.el, box(P, f, x - HW, y - HD, x + HW, y + HD, z, T, 3, 1));
        const done = yes > 0.45;
        c.el.sil.classList.toggle("hi", done);
        c.ink.setAttribute("d", done ? "" : c.kind === "mail" ? open([P(x - HW + 2, y - HD + 2, T), P(x, y + 2, T), P(x + HW - 2, y - HD + 2, T)]) : [-5, 0, 5].slice(c.kind === "post" ? 1 : 0).map((d, i) => seg(P(x - HW + 5, y + d, T), P(x + (i === 1 ? 2 : HW - 5), y + d, T))).join(""));
        c.tick.setAttribute("d", done ? open([P(x - 7, y + 2, T), P(x + 1, y + 5, T), P(x + 6, y - 7, T)]) : "");
      });
    });
  } };

  /* Attract: a magnet pulls people in. */
  FIGS.attract = { story: true, view: "36 40 320 256", mount({ stage, svg }) {
    const C = Cam(45, 0.5, 1.75), X = 0, R = 44, r = 20, L = 46, H = 18;
    fit(C, [[-44, -44, 20], [44, -44, 0], [-84, 100, 0], [90, 92, 0], [34, 130, 0]], 200, 160);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    const pull = [0, 1, 2, 3].map(() => mk("path", { class: "nf dash" }, g));
    const arc = (rad_, a0, a1, n = 26) => Array.from({ length: n + 1 }, (_, k) => { const a = rad(lerp(a0, a1, k / n)); return [X + rad_ * Math.cos(a), rad_ * Math.sin(a)]; });
    // The horseshoe is not convex, so it is painted as a floor, its walls and a top.
    const U = arc(R, 180, 360).concat([[R, L]], [[r, L]], arc(r, 360, 180), [[-r, L]], [[-R, L]]);
    const mag = mk("g", {}, g), low = mk("path", { class: "sil" }, mag), walls = mk("path", { class: "wall" }, mag), edge = mk("path", { class: "sil line" }, mag), top = mk("path", { class: "sil" }, mag);
    const tips = [[-R, -r], [r, R]].map(([a, b]) => ({ a, b, el: solid(g) }));
    tips.forEach((p) => p.el.sil.classList.add("hi"));
    const crowd = mk("g", {}, g), sort = sorter(crowd);
    const folk = [[-36, 86, -70, 132], [-8, 96, -28, 158], [34, 88, 44, 160], [8, 70, 66, 142], [-64, 66, -112, 88], [60, 70, 116, 92]].map(([x, y, x0, y0], i) => {
      const e = mk("g", {}, crowd);
      return { x, y, x0, y0, i, g: e, id: i, d: 0, body: mk("path", { class: "sil" }, e), head: mk("circle", { class: "sil face", r: 5.4 * C.S }, e), at: 0.5 + [0, 0.5, 0.25, 0.95, 0.75, 1.25][i] };
    });
    [1, 2].forEach((i) => { folk[i].body.classList.add("hi"); }); folk[3].body.classList.add("g3"); folk[4].body.classList.add("g3");
    return story(stage, 7, 4, (t) => {
      const buzz = t > 0.3 && t < 3.6 ? Math.sin(t * 9) * 0.8 * (1 - part(t, 2.8, 3.6)) : 0, z = 3 + buzz;
      low.setAttribute("d", poly(U.map(([x, y]) => P(x, y, z))));
      walls.setAttribute("d", U.map((p, i) => { const q = U[(i + 1) % U.length]; return poly([P(p[0], p[1], z), P(q[0], q[1], z), P(q[0], q[1], z + H), P(p[0], p[1], z + H)]); }).join(""));
      top.setAttribute("d", poly(U.map(([x, y]) => P(x, y, z + H))));
      const q0 = arc(R, 315, 315, 1)[0]; edge.setAttribute("d", seg(P(...q0, z), P(...q0, z + H)));
      tips.forEach((p) => put(p.el, box(P, f, p.a, L - 1, p.b, L + 17, z, z + H, 1.4, 1)));
      pull.forEach((w, k) => { const u = (t * 0.45 + k / 4) % 1, R1 = lerp(120, 30, u); w.setAttribute("d", open(arc(R1, 18, 162).map(([x, y]) => P(x, y + 48, 0)))); see(w, Math.sin(u * Math.PI) * (t < 5.6 ? 1 : 1 - part(t, 5.6, 6.2))); });
      folk.forEach((p) => {
        const u = part(t, p.at, p.at + 1.5), m = u * u * (1.6 - 0.6 * u), away = soft(part(t, 5.7 + p.i * 0.07, 6.5 + p.i * 0.07));
        const cheer = Math.max(0, Math.sin(part(t, 3.7 + p.i * 0.12, 4.15 + p.i * 0.12) * Math.PI)) * 12;
        const x = lerp(p.x0, p.x, m), y = lerp(p.y0, p.y, m), h = Math.abs(Math.sin(u * Math.PI * 3)) * 5 * (1 - u) + cheer;
        see(p.g, Math.min(part(t, p.at, p.at + 0.4), 1 - away));
        p.d = x + y;
        const base = at(circ(8.4, 30), x, y), neck = at(circ(3.4, 20), x, y);
        p.body.setAttribute("d", poly(hull(ringAt(P, base, h).concat(ringAt(P, base, h + 3), ringAt(P, neck, h + 18)))));
        const q = P(x, y, h + 23); p.head.setAttribute("cx", q[0]); p.head.setAttribute("cy", q[1]);
      });
      sort(folk);
    });
  } };

  /* Collect: someone fills in the form, presses the button, and a new lead lands on the pile. Four times. */
  FIGS.collect = { story: true, view: "20 30 360 288", mount({ stage, svg }) {
    const C = Cam(45, 0.5, 1.9), N = 4, EACH = 1.3;
    fit(C, [[0, 0, -6], [84, 124, -6], [172, 92, -6], [172, 24, 0], [0, 124, 0], [0, 0, 30]], 200, 160);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    put(solid(g), box(P, f, 0, 0, 84, 124, -6, 0, 10, 2));
    mk("path", { class: "nf", d: seg(P(11, 16, 0), P(58, 16, 0)) }, g); mk("path", { class: "nf lo", d: seg(P(11, 25, 0), P(42, 25, 0)) }, g);
    const rows = [38, 60, 82].map((y, i) => ({ y, i, el: solid(g), ink: mk("path", { class: "nf ink" }, g) }));
    const go = solid(g); go.sil.classList.add("hi");
    put(solid(g), box(P, f, 104, 24, 172, 92, -6, 0, 12, 2));
    mk("path", { class: "nf dash", d: seg(P(86, 58, 0), P(102, 58, 0)) }, g);
    const leads = Array.from({ length: N }, (_, n) => { const el = solid(g); return { n, el, face: mk("path", { class: "sil g3" }, el.g), ink: mk("path", { class: "nf ink" }, el.g) }; });
    return story(stage, N * EACH + 2.4, N * EACH + 0.8, (t) => {
      const n = Math.min(N, Math.floor(t / EACH)), k = n < N ? t - n * EACH : 9, busy = n < N;
      rows.forEach((r) => {
        const u = busy ? soft(part(k, r.i * 0.2, r.i * 0.2 + 0.26)) * (1 - part(k, 1.05, 1.25)) : 0, z = 5 + 5 * Math.sin(u * Math.PI);
        put(r.el, box(P, f, 11, r.y, 73, r.y + 15, 0, z, 5, 1.2));
        r.ink.setAttribute("d", u > 0.02 ? seg(P(19, r.y + 7.5, z), P(lerp(19, [52, 62, 44][r.i], u), r.y + 7.5, z)) : "");
      });
      const down = busy ? Math.sin(part(k, 0.68, 0.92) * Math.PI) : 0;
      put(go, box(P, f, 11, 103, 50, 116, 0, 10 - 7 * down, 5, 1.2));
      const off = soft(part(t, N * EACH + 1.5, N * EACH + 2.2));
      leads.forEach((l) => {
        const u = part(t, l.n * EACH + 0.8, l.n * EACH + 1.42);
        if (u <= 0) { put(l.el, NONE); l.face.setAttribute("d", ""); l.ink.setAttribute("d", ""); return; }
        const m = soft(u), x = lerp(42, 138, m) + off * 46, y = lerp(72, 58, m), z = lerp(6, l.n * 9, m) + Math.sin(u * Math.PI) * 40, T = z + 6;
        see(l.el.g, Math.min(1, u * 5) * (1 - off));
        put(l.el, box(P, f, x - 25, y - 17, x + 25, y + 17, z, T, 5, 1.2));
        l.el.sil.classList.toggle("hi", l.n === N - 1 && t > N * EACH + 0.2);
        l.face.setAttribute("d", poly(ringAt(P, at(circ(7, 26), x - 12, y), T)));
        l.ink.setAttribute("d", seg(P(x, y - 4, T), P(x + 17, y - 4, T)) + seg(P(x, y + 4, T), P(x + 11, y + 4, T)));
      });
    });
  } };

  /* Nurture: an email leaves, waits, reaches the split and takes the side that fits. The next one takes the other. */
  FIGS.nurture = { story: true, view: "30 22 340 272", mount({ stage, svg }) {
    const C = Cam(45, 0.5, 2.1), A = [0, 0], B = [36, 36], F = [72, 72], ENDS = [[140, 62], [62, 140]], PASS = 3.1;
    fit(C, [[-18, -18, -4], [162, 62, -4], [62, 162, -4], [80, 80, 0], [0, 0, 34], [150, 150, -4]], 200, 160);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    const road = (a, b) => { mk("path", { class: "nf road", d: seg(P(...a, 0), P(...b, 0)) }, g); };
    road(A, F); ENDS.forEach((e) => road(F, e));
    const live_ = mk("path", { class: "nf run" }, g);
    const pads = {}; const pad = (id, p, R) => { pads[id] = { p, R, el: solid(g) }; };
    pad("a", A, 15); pad("b", B, 15);
    const hands = mk("path", { class: "nf tick2" }, g), split = solid(g), ask = mk("path", { class: "nf tick2" }, g);
    pad("r", ENDS[0], 23); pad("l", ENDS[1], 23);
    put(pads.a.el, disc(P, f, ...A, 15, -4, 5, 1.6)); put(pads.b.el, disc(P, f, ...B, 15, -4, 5, 1.6));
    put(split, box(P, f, F[0] - 14, F[1] - 14, F[0] + 14, F[1] + 14, -4, 5, 4, 1.4));
    ask.setAttribute("d", seg(P(F[0] - 7, F[1] - 7, 5), P(F[0], F[1], 5)) + open([P(F[0] + 8, F[1], 5), P(...F, 5), P(F[0], F[1] + 8, 5)]));
    const mails = [0, 1].map((k) => letter(g, k ? "g3" : "hi"));
    const go = (u, a, b) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];
    return story(stage, PASS * 2 + 2.2, PASS * 2 + 0.7, (t) => {
      const out = soft(part(t, PASS * 2 + 1.4, PASS * 2 + 2));
      const w = part(t % PASS, 0.95, 1.7), spin = t < PASS * 2 ? soft(w) * 360 : 0;
      const hand = (deg, len) => { const a = rad(deg - 135); return seg(P(...B, 5), P(B[0] + len * Math.cos(a), B[1] + len * Math.sin(a), 5)); };
      hands.setAttribute("d", hand(spin, 10) + hand(90 + spin / 12, 6.5));
      let trail = "";
      [["r", 0], ["l", 1]].forEach(([id, k]) => {
        const s = t - k * PASS, E = ENDS[k], hit = part(s, 2.75, 3.15), up = back(hit) * (1 - out), z0 = 5 + 9 * up;
        put(pads[id].el, disc(P, f, ...E, 23, -4, z0, 2));
        pads[id].el.sil.classList.toggle("g3", k === 0 && up > 0.3); pads[id].el.sil.classList.toggle("g2", k === 1 && up > 0.3);
        const e = mails[k];
        if (s <= 0) { put(e, NONE); e.fold.setAttribute("d", ""); return; }
        let q = A, z = 5;
        if (s < 0.45) z = 5 + 13 * back(part(s, 0, 0.45));
        else if (s < 0.95) { q = go(soft(part(s, 0.45, 0.95)), A, B); z = 18; }
        else if (s < 1.7) { q = B; z = 18 + Math.sin(w * Math.PI) * 9; }
        else if (s < 2.1) { q = go(soft(part(s, 1.7, 2.1)), B, F); z = 18; }
        else { q = go(soft(part(s, 2.1, 2.75)), F, E); z = lerp(18, z0, soft(part(s, 2.5, 2.8))); if (s > 2.75) z = z0; }
        see(e.g, Math.min(1, s * 6) * (1 - out));
        putLetter(P, f, e, q[0], q[1], z);
        if (s < PASS) { const past = s > 2.1; trail = seg(P(...A, 0), P(...(past ? F : q), 0)) + (past ? seg(P(...F, 0), P(...q, 0)) : ""); }
      });
      live_.setAttribute("d", trail);
    });
  } };

  /* Measure: the pieces grow by what they brought in, a glass goes over them and stops at the best one. */
  FIGS.measure = { story: true, view: "48 24 316 253", mount({ stage, svg }) {
    const H = [22, 40, 30, 56, 82], PT = 34, L = H.length * PT + 6, D = 52, C = Cam(45, 0.5, 1.78), RG = 25;
    fit(C, [[-2, -4, -7], [L + 2, D + 4, -7], [L + 2, -4, 0], [-2, D + 4, 0], [L - 20, 10, 118], [0, 10, 60]], 200, 160);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    put(solid(g), box(P, f, -2, -4, L + 2, D + 4, -7, 0, 12, 2.2));
    const bars = H.map((h, i) => ({ h, i, x: 8 + i * PT, el: solid(g) }));
    const flag = solid(g), cloth = mk("path", { class: "sil g2" }, flag.g);
    const lens = mk("g", {}, g), grip = mk("path", { class: "sil hi" }, lens), rim2 = mk("path", { class: "sil hi" }, lens), rim = mk("path", { class: "sil hi" }, lens), glass = mk("path", { class: "glass" }, lens), shine = mk("path", { class: "nf shine" }, lens);
    const loop = (x, y, z, R) => Array.from({ length: 48 }, (_, k) => { const a = (k / 48) * 2 * Math.PI; return P(x + R * Math.cos(a), y, z + R * Math.sin(a)); });
    const step = (t) => { let u = 0; for (let i = 1; i < 5; i++) u += soft(part(t, 1.6 + i * 0.5, 1.95 + i * 0.5)); return u; };
    return story(stage, 7.8, 5.6, (t) => {
      const fall = (i) => 1 - soft(part(t, 6.9 + i * 0.05, 7.5 + i * 0.05)), u = step(t), inn = soft(part(t, 1.2, 1.8)), out = soft(part(t, 5, 5.5));
      const tall = (i) => bars[i].h * back(part(t, 0.15 + i * 0.16, 0.85 + i * 0.16)) * fall(i), won = back(part(t, 4.2, 4.8)) * fall(4);
      bars.forEach((b) => {
        const near2 = Math.max(0, 1 - Math.abs(u - b.i)) * inn * (1 - out);
        put(b.el, box(P, f, b.x, 12, b.x + 24, 40, 0, Math.max(0.6, tall(b.i) + 7 * near2 + (b.i === 4 ? 8 * won : 0)), 5, 1.6));
        b.el.sil.classList.toggle("hi", b.i === 4 && won > 0.3);
        b.el.sil.classList.toggle("g3", near2 > 0.5 && !(b.i === 4 && won > 0.3));
      });
      const zt = tall(4) + 8 * won, fu = back(part(t, 5.2, 5.8)) * fall(4), fx = bars[4].x + 12;
      if (fu > 0.03) { put(flag, disc(P, f, fx, 26, 1.6, zt, zt + 30 * fu, 0.5)); const a = zt + 30 * fu; cloth.setAttribute("d", poly([P(fx, 26, a), P(fx + 20 * fu, 26, a - 6 * fu), P(fx, 26, a - 13 * fu)])); } else { put(flag, NONE); cloth.setAttribute("d", ""); }
      const i0 = Math.min(3, Math.floor(u)), zc = lerp(H[i0], H[i0 + 1], u - i0) + 4, x = lerp(bars[0].x, bars[4].x, u / 4) + 12 - (1 - inn) * 40, y = 56, z = zc - 4 + (1 - inn) * 26 + out * 30;
      see(lens, Math.min(inn, 1 - out));
      const ring = loop(x, y, z, RG), hole = loop(x, y, z, RG - 4.5);
      rim2.setAttribute("d", poly(loop(x, y - 4, z, RG))); rim.setAttribute("d", poly(ring) + poly(hole)); rim.setAttribute("fill-rule", "evenodd"); rim2.setAttribute("fill-rule", "evenodd"); rim2.setAttribute("d", poly(loop(x, y - 4, z, RG)) + poly(loop(x, y - 4, z, RG - 4.5)));
      glass.setAttribute("d", poly(hole));
      shine.setAttribute("d", open(loop(x, y, z, RG - 9).slice(14, 21)));
      const h0 = [x + RG * 0.72, z - RG * 0.72], h1 = [x + RG * 1.55, z - RG * 1.55], n = 3.4;
      grip.setAttribute("d", poly(hull([h0, h1].flatMap(([a, c]) => Array.from({ length: 14 }, (_, k) => { const w = (k / 14) * 2 * Math.PI; return P(a + n * Math.cos(w), y - 2, c + n * Math.sin(w)); })))));
    });
  } };

  /* Envelope: it opens, the letter comes up and writes itself, goes back in, gets its seal and is sent. */
  FIGS.envelope = { story: true, mount({ stage, svg }) {
    const W = 132, H = 86, D = 12, FL = 58, C = Cam(24, 0.36, 1.55);
    fit(C, [[0, 0, 0], [W, D, 0], [0, D, H], [W, 0, H + 74], [W, 40, -8]], 200, 158);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    const floor = [0, 1].map(() => mk("path", { class: "nf dash" }, g)), all = mk("g", {}, g);
    const gust = mk("path", { class: "nf gust" }, all);
    const flapB = mk("path", { class: "sil env-in" }, all), rear = solid(all), paper = solid(all), ink = mk("g", {}, all), front = solid(all), folds = mk("path", { class: "nf env-l" }, all), flapF = mk("path", { class: "sil env-f" }, all), seal = mk("path", { class: "sil seal" }, all), tick = mk("path", { class: "nf seal-t" }, all);
    rear.sil.classList.add("env-in"); front.sil.classList.add("env"); paper.sil.classList.add("paper");
    const pic = mk("path", { class: "sil paper-g" }, ink), lines = mk("path", { class: "nf paper-l" }, ink), cta = mk("path", { class: "sil paper-b" }, ink);
    const face = (x0, z0, x1, z1, y, r) => fillet([P(x0, y, z0), P(x1, y, z0), P(x1, y, z1), P(x0, y, z1)], [r, r, r, r], 4);
    put(rear, box(P, f, 0, 0, W, 3, 0, H, 1.5, 0.6)); put(front, box(P, f, 0, 8, W, D, 0, H, 1.8, 0.8));
    folds.setAttribute("d", open([P(2, D, 2), P(W * 0.42, D, H * 0.46)]) + open([P(W - 2, D, 2), P(W * 0.58, D, H * 0.46)]) + open([P(2, D, H - 2), P(W * 0.42, D, H * 0.46), P(W * 0.5, D, H * 0.4), P(W * 0.58, D, H * 0.46), P(W - 2, D, H - 2)]));
    const sealZ = H - FL + 7;
    return story(stage, 8.4, 4.6, (t) => {
      const enter = ease(part(t, 0, 0.7)), leave = Math.pow(part(t, 7.4, 8.3), 2.2), dip = Math.sin(part(t, 6.95, 7.4) * Math.PI);
      const bob = Math.sin((t / 8.4) * Math.PI * 6) * 2.4;
      all.setAttribute("transform", `translate(${(leave * 190 - dip * 7).toFixed(2)} ${((1 - enter) * 46 - leave * 150 + dip * 8 + bob).toFixed(2)}) rotate(${(-leave * 9 + dip * 2.5).toFixed(2)} 200 170)`);
      see(all, Math.min(enter, 1 - part(t, 7.95, 8.3)));
      const flat = enter * (1 - part(t, 7.4, 7.9));
      floor.forEach((r, k) => { r.setAttribute("d", poly(ringAt(P, at(circ(1, 60).map((q) => ({ u: q.u * (72 + k * 26), v: q.v * (38 + k * 24), nu: 0, nv: 0 })), W / 2, 8), -20))); see(r, flat * (k ? 0.45 : 0.9)); });
      const th = rad(lerp(0, 172, soft(part(t, 0.9, 1.6)) - soft(part(t, 5.9, 6.5)))), tip = [W / 2, D / 2 + FL * Math.sin(th), H - FL * Math.cos(th)];
      const yh = lerp(D + 0.4, 1.5, part(th, 1.7, 2.2)), flap = poly(fillet([P(1, yh, H), P(W - 1, yh, H), P(tip[0], th < 0.02 ? D + 0.6 : tip[1], tip[2])], [3, 3, 16], 5));
      flapF.setAttribute("d", th < 1.9 ? flap : ""); flapB.setAttribute("d", th < 1.9 ? "" : flap);
      const up = ease(part(t, 1.45, 2.5)) * (t < 5.2 ? 1 : 1 - soft(part(t, 5.2, 5.95))), z = 4 + 70 * up, x0 = 10, x1 = W - 10, Z = z + 78;
      put(paper, up < 0.01 ? NONE : box(P, f, x0, 4.4, x1, 6.4, z, Z, 1, 0.4));
      if (up < 0.05) { [pic, lines, cta].forEach((e) => e.setAttribute("d", "")); } else {
        const y = 6.5, w = (k) => soft(part(t, 2 + k * 0.28, 2.5 + k * 0.28)), row = (k, a, b, dz) => (w(k) > 0.02 ? seg(P(a, y, Z - dz), P(lerp(a, b, w(k)), y, Z - dz)) : "");
        const pw = w(0); pic.setAttribute("d", pw > 0.05 ? poly(face(x0 + 9, Z - 28, lerp(x0 + 12, x0 + 39, pw), Z - 8, y, 4)) : "");
        lines.setAttribute("d", row(1, x0 + 48, x1 - 12, 11) + row(2, x0 + 48, x1 - 22, 18.5) + row(3, x0 + 48, x1 - 34, 26) + row(4, x0 + 9, x1 - 12, 37) + row(5, x0 + 9, x1 - 28, 44.5));
        const cw = w(6); cta.setAttribute("d", cw > 0.05 ? poly(face(x0 + 9, Z - 62, lerp(x0 + 12, x0 + 44, cw), Z - 51.5, y, 6)) : "");
      }
      const s = back(part(t, 6.5, 6.9)), sr = 10.5 * s, sp = (a, r) => P(W / 2 + r * Math.cos(a), D + 1.2, sealZ + r * Math.sin(a));
      seal.setAttribute("d", s > 0.03 ? poly(Array.from({ length: 40 }, (_, k) => sp((k / 40) * 2 * Math.PI, sr))) : "");
      tick.setAttribute("d", s > 0.6 ? open([P(W / 2 - 4.6, D + 1.3, sealZ), P(W / 2 - 1.2, D + 1.3, sealZ - 3.8), P(W / 2 + 5, D + 1.3, sealZ + 4)]) : "");
      gust.setAttribute("d", leave > 0.02 ? [[-14, 58, 1], [-18, 36, 1.5], [-12, 14, 0.9]].map(([x, z2, k]) => seg(P(x, 6, z2), P(x - 52 * k * Math.min(1, leave * 3), 6, z2))).join("") : "");
    });
  } };
})();
