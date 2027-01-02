/* The price slider on a Compare page. The same numbers are in the table under it, which works without this. */
(() => {
  const box = document.querySelector("[data-calc]");
  if (!box) return;
  const rows = JSON.parse(box.dataset.calc), input = box.querySelector("input"), label = box.querySelector("[data-l]");
  const vals = [...box.querySelectorAll("[data-v]")], bars = [...box.querySelectorAll("[data-w]")];
  const trs = [...document.querySelectorAll(".cv-price:not(.cv-hub) tbody tr")];
  const show = () => {
    const r = rows[+input.value];
    label.textContent = r.l;
    input.setAttribute("aria-valuetext", r.l);
    input.style.setProperty("--at", (input.value / input.max) * 100 + "%");
    vals.forEach((v, n) => (v.textContent = r.v[n] || "Not offered"));
    bars.forEach((b, n) => b.style.setProperty("--w", r.w[n] + "%"));
    trs.forEach((t, n) => t.classList.toggle("is-on", n === +input.value));
  };
  input.addEventListener("input", show);
  trs.forEach((t, n) => t.addEventListener("click", () => { input.value = n; show(); }));
  show();
})();
