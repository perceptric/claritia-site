/**
 * Slot: the Claritia mark built as a solid. A rounded tile holding six time
 * slots in two columns (days) and three rows (times), with one slot booked:
 * it stands taller and carries the bright stroke. The slot under the pointer
 * books itself: it rises, its neighbours rise a little after it, spreading out
 * from the pointer, and the old booking sinks back. The slider is the stagger.
 */
const { Cam, facing, fit, proj, unproj, prism, rrect, put, solid, mk, reflect, register, pointer, disposer, tween, tset, tval, tdone } = HL;

const T = 96, TR = 26, TB = 2, TH = 10;                 // the tile: 96 square, corner 26, 10 thick
const KW = 26, KD = 14, KR = 7, KB = 1.2;               // a slot: a 26 × 14 pill
const COLS = [18, 52], ROWS = [20, 41, 62];
const BOOKED = 3, REST = 2.6, HOLD = 8, LIFT = 13, NEAR = 7.5, FAR = 4.6;
const DAYS = ["mon", "tue"], TIMES = ["9:00", "11:00", "14:00"];

function mount({ stage, svg, read }, value) {
  const bag = disposer();
  let stag = value;

  const C = Cam(45, 0.5, 2.3);
  fit(C, [[0, 0, 0], [T, T, 0], [T, 0, 0], [0, T, 0], [0, 0, TH + LIFT + 4], [T, T, -10]], 200, 166);
  const P = proj(C), front = facing(C);

  const g = mk("g", {}, svg);
  const tileRing = rrect(0, 0, T, T, TR, 14), tileIn = rrect(TB, TB, T - TB, T - TB, TR - TB, 14);
  reflect(svg, g, P, front, tileRing, 0, 16);
  put(solid(g), prism(P, front, tileRing, tileIn, 0, TH));

  // six slots, back to front by x + y so nearer ones are painted last
  const keys = [];
  ROWS.forEach((y, r) => COLS.forEach((x, c) => {
    const ring = rrect(x, y, x + KW, y + KD, KR, 6), inner = rrect(x + KB, y + KB, x + KW - KB, y + KD - KB, KR - KB, 6);
    keys.push({ r, c, x, y, ring, inner, i: keys.length });
  }));
  keys.slice().sort((a, b) => (a.x + a.y) - (b.x + b.y)).forEach((k) => { k.s = solid(g); });
  keys.forEach((k) => { k.h = tween(k.i === BOOKED ? HOLD : REST); k.last = -1; });

  const rest = (k) => (k.i === BOOKED ? HOLD : REST);

  /** The slot under the point, tested against each slot's resting top, never the pose on screen. */
  function hit([sx, sy]) {
    let best = -1, bd = Infinity;
    for (const k of keys) {
      const [wx, wy] = unproj(C, sx, sy, TH + rest(k));
      const dx = (wx - (k.x + KW / 2)) / (KW / 2 + 4), dy = (wy - (k.y + KD / 2)) / (KD / 2 + 4);
      const d = Math.max(Math.abs(dx), Math.abs(dy));
      if (d < 1 && d < bd) { bd = d; best = k.i; }
    }
    return best;
  }

  const B = register(stage, (_dt, now) => {
    let moving = false;
    for (const k of keys) {
      const h = tval(k.h, now);
      if (h !== k.last) { put(k.s, prism(P, front, k.ring, k.inner, TH, TH + h)); k.last = h; }
      if (!tdone(k.h, now)) moving = true;
    }
    return moving;
  });
  bag.add(B.unregister);

  let act = -2;
  const dist = (a, b) => Math.abs(a.r - b.r) + Math.abs(a.c - b.c);
  function setActive(a) {
    if (a === act) return;
    act = a;
    const now = performance.now(), on = a < 0 ? BOOKED : a, from = keys[on];
    for (const k of keys) {
      const d = dist(k, from);
      const h = a < 0 ? rest(k) : d === 0 ? LIFT : d === 1 ? NEAR : FAR;
      tset(k.h, h, now, d * stag);
      k.s.sil.classList.toggle("hi", k.i === on);
    }
    read.textContent = a < 0 ? "rest" : DAYS[keys[a].c] + " " + TIMES[keys[a].r];
    B.wake();
  }
  setActive(-1);

  bag.add(pointer(stage, { move: (p) => setActive(hit(p)), leave: () => setActive(-1) }));
  bag.add(() => svg.replaceChildren());
  return { set: (v) => { stag = v; }, destroy: bag.dispose };
}

hairline({
  name: "slot",
  means: "The Claritia tile with six time slots: point at one to book it, and the slots around it rise in turn.",
  rules: [1, 2, 4, 5],
  range: [0, 45, 90],
  tour: [[150, 130], [250, 150], [200, 205], null],
  mount,
});
