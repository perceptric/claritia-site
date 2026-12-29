// The pricing page: folds the long feature list, and runs the calculator. The plans and prices come from tools/pricing.py,
// in the JSON inside [data-calc]; bill() there does the same sum for the numbers the page opens with.
(function () {
  var more = document.querySelector("[data-more]"), btn = document.querySelector("[data-more-btn]");
  if (more && btn) {
    more.hidden = true;
    btn.addEventListener("click", function () { more.hidden = false; btn.setAttribute("aria-expanded", "true"); btn.parentNode.hidden = true; });
  }

  var calc = document.querySelector("[data-calc]");
  if (!calc) return;
  var data = JSON.parse(calc.querySelector("[data-calc-data]").textContent);
  var inputs = Array.prototype.slice.call(calc.querySelectorAll("[data-in]"));
  function num(n) { return n.toLocaleString("en-US"); }
  function put(k, v) { var el = calc.querySelector('[data-b="' + k + '"]'); if (el.textContent !== v) el.textContent = v; }
  function show(k, on) { calc.querySelector('[data-row="' + k + '"]').hidden = !on; }

  function best(want) {
    var win = null;
    data.plans.forEach(function (p) {
      if (["forms", "social", "users"].some(function (k) { return p[k] !== null && want[k] > p[k]; })) return;
      var packs = Math.max(0, Math.ceil((want.emails - p.emails) / 10000));
      var cr = Math.max(0, Math.ceil((want.credits - p.credits) / 1000));
      if (!p.pack && (packs || cr)) return;
      if (packs && p.pack[1] !== null && packs > p.pack[1]) return;
      var packsCost = packs ? packs * p.pack[0] : 0, crCost = cr ? cr * p.credit : 0, total = p.m + packsCost + crCost;
      if (!win || total < win.total) win = { p: p, packs: packs, cr: cr, packsCost: packsCost, crCost: crCost, total: total };
    });
    return win;
  }

  function draw() {
    var want = {};
    inputs.forEach(function (el) {
      var k = el.getAttribute("data-in"), v = data.stops[k][+el.value];
      want[k] = v;
      calc.querySelector('[data-out="' + k + '"]').textContent = num(v);
      el.setAttribute("aria-valuetext", num(v));
      el.style.setProperty("--p", el.value / el.max);
    });
    var w = best(want);
    put("name", w.p.name); put("plan", w.p.name + " plan"); put("base", "$" + w.p.m);
    put("packs", num(w.packs * 10000) + " more emails"); put("packsd", "$" + num(w.packsCost)); show("packs", w.packs);
    put("cr", num(w.cr * 1000) + " more AI credits"); put("crd", "$" + num(w.crCost)); show("cr", w.cr);
    put("users", want.users === 1 ? "1 teammate" : want.users + " teammates");
    put("total", "$" + num(w.total)); put("go", "Start with " + w.p.name);
  }
  inputs.forEach(function (el) { el.addEventListener("input", draw); });
  draw();
})();
