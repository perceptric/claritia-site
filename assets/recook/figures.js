/* Claritia's own line drawings on the Hairline engine (assets/hairline/kernel.js, MIT). Each one shows a job Claritia
   does, plays by itself (tour) and answers to the pointer. recook.js loads this file when a drawing comes near. */
(function () {
  "use strict";
  const { Cam, clamp, lerp, rad, facing, fit, prism, proj, rings, rrect, circ, unproj, r2, spring, stepS, mk, place, pointer, put, register, disposer, solid, hull, poly, open, seg, ringAt } = window.HL;
  const FIGS = (window.RCFIGS = {});
  const box = (P, f, x0, y0, x1, y1, z0, z1, r = 2, b = 1) => { const [o, i] = rings(x0, y0, x1, y1, r, b); return prism(P, f, o, i, z0, z1); };
  const at = (ring, x, y) => ring.map((q) => ({ u: q.u + x, v: q.v + y, nu: q.nu, nv: q.nv }));
  const disc = (P, f, x, y, R, z0, z1, b = 1) => prism(P, f, at(circ(R, 40), x, y), at(circ(R - b, 40), x, y), z0, z1);
  const slab = (front, back) => ({ sil: poly(hull(front.concat(back))), crease: poly(front) });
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

  /* Mailbox: the flag goes up and a letter slides out. */
  FIGS.mailbox = { tour: [[90, 80], [190, 130], [330, 270], null], mount({ stage, svg }) {
    const C = Cam(45, 0.5, 1.62);
    fit(C, [[-22, -8, -5], [58, 78, -5], [60, 0, 0], [-22, 84, 0], [0, 0, 108], [34, 0, 112]], 200, 162);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg), W = 38, D = 60, Z = 44, S = 18, R = W / 2;
    put(solid(g), box(P, f, -14, 2, 52, 60, -5, 0, 14, 2));
    put(solid(g), box(P, f, 13, 24, 25, 36, 0, Z, 3, 1));
    const arch = [[0, Z], [0, Z + S]].concat(Array.from({ length: 17 }, (_, k) => { const a = Math.PI - (k / 16) * Math.PI; return [R + R * Math.cos(a), Z + S + R * Math.sin(a)]; }), [[W, Z]]);
    put(solid(g), slab(arch.map(([x, z]) => P(x, D, z)), arch.map(([x, z]) => P(x, 0, z))));
    mk("path", { class: "nf lo", d: poly(arch.map(([x, z]) => P(R + (x - R) * 0.84, D, Z + 3 + (z - Z) * 0.86))) }, g);
    mk("path", { class: "nf lo", d: open(arch.slice(9).map(([x, z]) => P(x, 12, z))) }, g);
    const door = Array.from({ length: 17 }, (_, k) => { const a = (k / 16) * Math.PI; return [R + R * 0.92 * Math.cos(a), D + 14 + 15 * Math.sin(a)]; });
    door.unshift([W - 2, D]); door.push([2, D]);
    put(solid(g), slab(door.map(([x, y]) => P(x, y, Z + 2)), door.map(([x, y]) => P(x, y, Z))));
    const letter = solid(g), flap = mk("path", { class: "nf cr2" }, letter.g), flag = solid(g), pin = mk("circle", { r: 2.4, class: "dot" }, g);
    place(pin, P(W, 30, Z + 16));
    const s = spring(0.3, { eps: 0.002, k: 70, c: 12 }); let was = NaN;
    letter.sil.classList.add("hi"); flag.sil.classList.add("hi");
    return live(stage, svg, (dt) => {
      const m = stepS(s, dt);
      if (s.x === was) return m;
      was = s.x;
      const y1 = D + lerp(4, 34, s.x), y0 = D, z = Z + 11;
      put(letter, box(P, f, 6, y0, W - 6, y1, z, z + 3, 1.6, 0.8));
      const k = Math.min(1, (y1 - y0) / 30);
      flap.setAttribute("d", open([P(7, y0, z + 3), P(R, y0 + 15 * k, z + 3), P(W - 7, y0, z + 3)]));
      const a = rad(lerp(6, 90, clamp(s.x, 0, 1.08))), c = Math.cos(a), n = Math.sin(a);
      const pt = (u, v, x) => P(x, 30 - u * c + v * n, Z + 16 + u * n + v * c), shape = [[0, -1.6], [30, -1.6], [30, 12], [17, 12], [17, 1.6], [0, 1.6]];
      flag.sil.setAttribute("d", poly(shape.map(([u, v]) => pt(u, v, W + 2.5))));
      flag.cr.setAttribute("d", "");
      return m;
    }, (p) => { s.t = near(p, 190, 130, 150); }, () => { s.t = 0.3; });
  } };

  /* Planner: a month of slots. Each planned piece stands up, and the one you point at rises. */
  FIGS.planner = { tour: [[120, 160], [200, 130], [285, 165], [210, 210], null], mount({ stage, svg }) {
    const NX = 5, NY = 4, PX = 27, PY = 24, L = NX * PX + 7, D = NY * PY + 7, C = Cam(45, 0.5, 1.72);
    fit(C, [[-4, -4, -7], [L + 4, D + 4, -7], [L + 4, -4, 0], [-4, D + 4, 0], [0, 0, 34]], 200, 162);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg), REST = [2, 1];
    put(solid(g), box(P, f, -3, -3, L + 3, D + 3, -7, 0, 11, 2.2));
    const planned = { "0,0": 7, "3,0": 10, "1,1": 8, "4,1": 6, "2,2": 9, "0,3": 6, "3,3": 8 }, cells = [];
    for (let i = 0; i < NX; i++) for (let j = 0; j < NY; j++) cells.push({ i, j, x: 6 + i * PX, y: 6 + j * PY, h: planned[i + "," + j] || 2, sp: spring(2, { eps: 0.03 }), was: NaN });
    cells.sort((a, b) => a.x + a.y - b.x - b.y).forEach((c) => { c.el = solid(g); });
    let on = REST;
    const aim = () => cells.forEach((c) => { const d = Math.hypot(c.i - on[0], c.j - on[1]); c.sp.t = d === 0 ? 24 : c.h + (d < 1.5 ? 4 : 0); c.el.sil.classList.toggle("hi", d === 0); });
    aim();
    return live(stage, svg, (dt) => {
      let m = false;
      cells.forEach((c) => { if (stepS(c.sp, dt)) m = true; if (c.sp.x === c.was) return; c.was = c.sp.x; put(c.el, box(P, f, c.x, c.y, c.x + PX - 5, c.y + PY - 5, 0, Math.max(1, c.sp.x), 5, 1.4)); });
      return m;
    }, (p) => { const [x, y] = unproj(C, p[0], p[1], 4); on = [clamp(Math.floor((x - 3) / PX), 0, NX - 1), clamp(Math.floor((y - 3) / PY), 0, NY - 1)]; aim(); }, () => { on = REST; aim(); });
  } };

  /* Launch: one idea in the middle, and the pieces it becomes moving out along their lines. */
  FIGS.launch = { tour: [[60, 60], [200, 150], [340, 260], null], mount({ stage, svg }) {
    const C = Cam(45, 0.5, 1.72), N = 6;
    fit(C, [[-84, 84, 0], [84, -84, 0], [66, 66, -5], [-66, -66, 6], [0, 0, 54]], 200, 162);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    put(solid(g), disc(P, f, 0, 0, 82, -5, 0, 2.2));
    const ways = mk("path", { class: "nf dash" }, g);
    const bits = Array.from({ length: N }, (_, k) => { const a = rad(15 + k * 60); return { c: Math.cos(a), s: Math.sin(a), k, sp: spring(0.6, { eps: 0.002, k: 70 + k * 9, c: 13 }) }; });
    const back = bits.filter((b) => b.c + b.s < 0).sort((a, b) => a.c + a.s - b.c - b.s), fore = bits.filter((b) => b.c + b.s >= 0).sort((a, b) => a.c + a.s - b.c - b.s);
    back.forEach((b) => { b.el = solid(g); });
    const core = [0, 1, 2].map(() => solid(g));
    core[2].sil.classList.add("hi");
    const lines = mk("path", { class: "nf cr2" }, core[2].g);
    fore.forEach((b) => { b.el = solid(g); });
    let was = NaN;
    return live(stage, svg, (dt) => {
      let m = false, d = "";
      bits.forEach((b) => {
        if (stepS(b.sp, dt)) m = true;
        const r = lerp(34, 64, b.sp.x), x = b.c * r, y = b.s * r, z = 3 + 13 * Math.sin(clamp(b.sp.x, 0, 1) * Math.PI);
        put(b.el, box(P, f, x - 10.5, y - 10.5, x + 10.5, y + 10.5, z, z + 5, 4, 1.4));
        d += seg(P(b.c * 27, b.s * 27, 0), P(b.c * 74, b.s * 74, 0));
      });
      ways.setAttribute("d", d);
      const u = bits[0].sp.x;
      if (u !== was) {
        was = u;
        core.forEach((e, k) => { const z = k * lerp(6, 11, u); put(e, box(P, f, -17, -21, 17, 21, z, z + 5, 4, 1.4)); });
        const z = 2 * lerp(6, 11, u) + 5;
        lines.setAttribute("d", [[-13, 8], [-6, 11], [1, 4]].map(([y, x]) => seg(P(-11, y, z), P(x, y, z))).join(""));
      }
      return m;
    }, (p) => { const t = near(p, 200, 150, 150); bits.forEach((b) => { b.sp.t = t; }); }, () => { bits.forEach((b) => { b.sp.t = 0.6; }); });
  } };

  /* Clipboard: a form. The question you point at rises, and the button goes down when you reach it. */
  FIGS.clipboard = { tour: [[250, 110], [215, 140], [175, 170], [135, 205], null], mount({ stage, svg }) {
    const W = 98, D = 134, C = Cam(45, 0.5, 1.66);
    fit(C, [[0, 0, -6], [W, D, -6], [W, 0, 0], [0, D, 0], [0, 0, 22]], 200, 162);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    put(solid(g), box(P, f, 0, 0, W, D, -6, 0, 10, 2));
    put(solid(g), box(P, f, 7, 12, W - 7, D - 7, 0, 2, 4, 1.2));
    put(solid(g), box(P, f, W / 2 - 22, 2, W / 2 + 22, 18, 2, 9, 5, 1.4));
    put(solid(g), box(P, f, W / 2 - 9, 5, W / 2 + 9, 14, 9, 15, 4, 1.2));
    mk("path", { class: "nf lo", d: seg(P(16, 28, 2), P(62, 28, 2)) }, g);
    const rows = [38, 60, 82].map((y) => ({ y, x1: W - 16, h: 4, up: 17, el: solid(g), tick: mk("path", { class: "nf cr2" }, g), sp: spring(4, { eps: 0.03 }) }));
    const go = { y: 105, x1: 58, h: 11, up: 3, el: solid(g), sp: spring(11, { eps: 0.03 }) }, all = rows.concat(go);
    let on = 1;
    const aim = () => all.forEach((r, i) => { r.sp.t = i === on ? r.up : r.h; r.el.sil.classList.toggle("hi", i === on || r === go); });
    aim();
    return live(stage, svg, (dt) => {
      let m = false;
      all.forEach((r) => {
        if (stepS(r.sp, dt)) m = true;
        const z = 2 + Math.max(1, r.sp.x);
        put(r.el, box(P, f, 16, r.y, r.x1, r.y + 15, 2, z, 6, 1.3));
        if (r.tick) r.tick.setAttribute("d", seg(P(24, r.y + 7.5, z), P(24 + 34, r.y + 7.5, z)));
      });
      return m;
    }, (p) => { const y = unproj(C, p[0], p[1], 5)[1]; on = all.reduce((a, r, i) => (Math.abs(r.y + 7 - y) < Math.abs(all[a].y + 7 - y) ? i : a), 0); aim(); }, () => { on = 1; aim(); });
  } };

  /* Bars: results by piece. The bar you point at grows, and the line above follows it. */
  FIGS.bars = { tour: [[110, 160], [165, 170], [230, 180], [300, 200], null], mount({ stage, svg }) {
    const H = [12, 22, 18, 34, 46, 62], PT = 25, L = H.length * PT + 6, D = 40, C = Cam(45, 0.5, 1.68);
    fit(C, [[-2, -4, -6], [L + 2, D + 4, -6], [L + 2, -4, 0], [-2, D + 4, 0], [L - 20, 10, 84]], 200, 162);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    put(solid(g), box(P, f, -2, -4, L + 2, D + 4, -6, 0, 10, 2.2));
    const bars = H.map((h, i) => ({ h, x: 7 + i * PT, el: solid(g), sp: spring(h * 0.4, { eps: 0.03, k: 90, c: 12 }) }));
    const line = mk("path", { class: "nf dash" }, g), dots = H.map(() => mk("circle", { r: 2.6, class: "dot" }, g));
    let on = 5;
    const aim = () => bars.forEach((b, i) => { b.sp.t = b.h + (i === on ? 14 : 0); b.el.sil.classList.toggle("hi", i === on); });
    aim();
    return live(stage, svg, (dt) => {
      let m = false; const tops = [];
      bars.forEach((b, i) => { if (stepS(b.sp, dt)) m = true; put(b.el, box(P, f, b.x, 9, b.x + 17, 31, 0, b.sp.x, 4, 1.4)); const q = P(b.x + 8.5, 20, b.sp.x + 13); tops.push(q); place(dots[i], q); });
      line.setAttribute("d", open(tops));
      return m;
    }, (p) => { const xs = bars.map((b) => P(b.x + 8, 20, b.h / 2)[0]); on = xs.reduce((a, x, i) => (Math.abs(x - p[0]) < Math.abs(xs[a] - p[0]) ? i : a), 0); aim(); }, () => { on = 5; aim(); });
  } };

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

  /* Fan: a book of color swatches. It opens toward the pointer, and one swatch steps up. */
  FIGS.fan = { tour: [[90, 120], [160, 90], [240, 90], [320, 130], null], mount({ stage, svg }) {
    const N = 5, C = Cam(45, 0.5, 1.72);
    const turn = (ring, a) => { const c = Math.cos(a), s = Math.sin(a), T = (u, v) => [u * c - v * s, u * s + v * c]; return ring.map((q) => { const [u, v] = T(q.u, q.v), [nu, nv] = T(q.nu, q.nv); return { u, v, nu, nv }; }); };
    fit(C, [[18, 18, 0], [-104, 8, 0], [8, -104, 0], [-78, -78, 0], [-60, -60, 34]], 200, 165);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg), o = rrect(-15, -17, 104, 17, 7, 5), i = rrect(-13.4, -15.4, 102.4, 15.4, 5.6, 5);
    const chips = Array.from({ length: N }, (_, k) => ({ el: solid(g), cut: null, a: spring(rad(225), { eps: 0.0006, k: 80, c: 13 }), z: spring(k * 5, { eps: 0.02 }) }));
    chips.forEach((c) => { c.cut = mk("path", { class: "nf cr2" }, c.el.g); });
    const cap = solid(g); let on = 3, open_ = 17;
    const aim = () => chips.forEach((c, k) => { c.a.t = rad(225 + (k - 2) * open_ + (k > on ? 4 : k < on ? -4 : 0)); c.z.t = k * 5 + (k >= on ? 6 : 0); c.el.sil.classList.toggle("hi", k === on); });
    aim();
    return live(stage, svg, (dt) => {
      let m = false;
      chips.forEach((c) => {
        const a = stepS(c.a, dt), b = stepS(c.z, dt); if (a || b) m = true;
        put(c.el, prism(P, f, turn(o, c.a.x), turn(i, c.a.x), c.z.x, c.z.x + 4));
        const l = turn([{ u: 66, v: -15, nu: 0, nv: 0 }, { u: 66, v: 15, nu: 0, nv: 0 }], c.a.x).map((q) => P(q.u, q.v, c.z.x + 4));
        c.cut.setAttribute("d", seg(l[0], l[1]));
      });
      const z = chips[N - 1].z.x + 4; put(cap, disc(P, f, 0, 0, 6.5, z, z + 4, 1.4));
      return m;
    }, (p) => { const [x, y] = unproj(C, p[0], p[1], 14); const d = ((Math.atan2(y, x) * 180) / Math.PI + 360) % 360; on = clamp(Math.round((d - 225) / 19) + 2, 0, N - 1); open_ = 20; aim(); }, () => { on = 3; open_ = 17; aim(); });
  } };

  /* Megaphone: the nearer the pointer, the further its sound travels. */
  FIGS.megaphone = { tour: [[80, 250], [240, 140], [330, 90], null], mount({ stage, svg }) {
    const C = Cam(45, 0.5, 1.6), e = rad(20), th = rad(-22);
    const ax = [Math.cos(th) * Math.cos(e), Math.sin(th) * Math.cos(e), Math.sin(e)], e1 = [-Math.sin(th), Math.cos(th), 0];
    const e2 = [ax[1] * e1[2] - ax[2] * e1[1], ax[2] * e1[0] - ax[0] * e1[2], ax[0] * e1[1] - ax[1] * e1[0]];
    const O = [0, 0, 44], on = (t, r, a) => [0, 1, 2].map((k) => O[k] + ax[k] * t + r * (Math.cos(a) * e1[k] + Math.sin(a) * e2[k]));
    fit(C, [on(-34, 14, 0), on(-34, 14, 3), on(112, 50, 1.57), on(112, 50, -1.57), on(100, 50, 3.1), on(100, 50, 0), [0, 0, 0]], 200, 160);
    const P = proj(C), f = facing(C), g = mk("g", {}, svg);
    const ring = (t, r) => Array.from({ length: 44 }, (_, k) => P(...on(t, r, (k / 44) * 2 * Math.PI)));
    const tube = (t0, r0, t1, r1, cls) => { const s = solid(g); put(s, { sil: poly(hull(ring(t0, r0).concat(ring(t1, r1)))), crease: "" }); if (cls) s.sil.classList.add(cls); return s; };
    put(solid(g), box(P, f, -13, -4, -4, 6, 4, 40, 3, 1));
    tube(-32, 12, -26, 12); tube(-26, 10, 4, 11); const horn = tube(2, 11, 68, 37, "hi");
    mk("path", { class: "nf cr2", d: seg(P(...on(12, 14.6, -0.5)), P(...on(60, 33.6, -0.5))) }, horn.g);
    mk("path", { class: "sil", d: poly(ring(68, 39)) }, g); mk("path", { class: "nf", d: poly(ring(67, 32)) }, g); mk("path", { class: "nf lo", d: poly(ring(60, 17)) }, g);
    const waves = [0, 1, 2].map((k) => mk("path", { class: k === 2 ? "nf lo" : "nf" }, g)), s = spring(0.5, { eps: 0.002, k: 60, c: 9 }); let was = NaN;
    return live(stage, svg, (dt) => {
      const m = stepS(s, dt);
      if (s.x === was) return m;
      was = s.x;
      waves.forEach((w, k) => { const t = 72 + (k + 1) * lerp(6, 15, s.x), r = 36 + k * lerp(2, 7, s.x), half = lerp(0.4, 0.95, s.x); w.setAttribute("d", open(Array.from({ length: 21 }, (_, i) => P(...on(t, r, Math.PI + lerp(-half, half, i / 20)))))); });
      return m;
    }, (p) => { s.t = near(p, 250, 130, 160); }, () => { s.t = 0.5; });
  } };
})();
