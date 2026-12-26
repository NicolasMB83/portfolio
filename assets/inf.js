/* Infinited scroll scenes. Only this case loads this file. Time is "vh scrolled". The rows repeat for ever on one plane; the camera is a tilt, a turn, a size and the point it looks at. */
(() => {
  const op = document.querySelector(".wl--open"), en = document.querySelector(".wl--end"); if (!op || !en) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k, ease = (k) => k * k * (3 - 2 * k), out = (k) => 1 - (1 - k) ** 3;
  const S = [{ el: op, T: 60, from: 0, cur: null }, { el: en, T: 60, from: -100, cur: null }];
  const size = (s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; }; S.forEach(size);
  const fog = $(".wl-fog", op), copy = $(".wl-copy", op), say = $(".wl-say", en), box = $(".wl-spot", en), spot = $("img", box), dark = $(".wl-wall", en), shade = $(".wl-shade", en);
  // where each of the three rows starts, in heights of a piece, when the wall is straight
  const START = [-2.95, -.957, -2.62], SPAN = 9;   // the second one leaves "Yo escalo" in the very middle
  const base = (r) => $$(".wl-row", r).map((e) => [...e.children]);
  const kits = [op, en].map((r) => { const b = base(r), w = $(".wl-wall", r); w.textContent = ""; return { w, b, rows: [] }; });
  let W, H, M, h, g, n, ext, tilt, fin, born = 0;

  const lay = (kit) => {
    kit.w.style.setProperty("--h", h + "px"); kit.w.style.setProperty("--g", g + "px");
    while (kit.rows.length < n) { const e = document.createElement("div"); e.className = "wl-row"; kit.w.append(e); kit.rows.push({ e, copies: 0 }); }
    while (kit.rows.length > n) kit.rows.pop().e.remove();
    kit.rows.forEach((r, i) => {
      const j = i - (n - 1) / 2, id = ((Math.round(j) + 1) % 3 + 3) % 3, far = Math.floor((Math.round(j) + 1) / 3), set = kit.b[id];
      const L = set.reduce((s, p) => s + p.width / p.height * h + g, 0), copies = Math.ceil(2 * ext / L) + 1;
      if (r.id !== id || r.copies !== copies) { r.e.textContent = ""; for (let c = 0; c < copies; c++) set.forEach((p) => r.e.append(p.cloneNode())); r.id = id; r.copies = copies; }
      r.L = L; r.y = j * (h + g) - h / 2; r.x = START[id] * h + far * L * .45; r.dir = Math.round(j) % 2 ? 1 : -1;
    });
  };
  const measure = () => {
    const pin = $(".wl-pin", op); W = pin.clientWidth; H = pin.clientHeight; M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    const per = M ? 4 : 3; g = clamp(W * .011, 10, 18); h = Math.max((H - (per + 1) * g) / per, W / 5.6); n = M ? 10 : SPAN; ext = Math.max(W, H) * (M ? 1.15 : 1.3);
    tilt = M ? { x: 44, z: -24, s: .92, cy: .3 } : { x: 50, z: -26, s: .98, cy: .36 };
    kits.forEach(lay); ending();
  };
  // closing: the piece on one side, the words on the other. If the words can't fit, the still version stays
  const ending = () => {
    size(S[1]); say.classList.remove("is-small"); spot.style.transform = "none"; const tall = () => (M ? box.offsetHeight + say.offsetHeight + 40 : say.offsetHeight);
    if (tall() > H - 72) say.classList.add("is-small");
    if (tall() > H - 48) { en.classList.remove("is-live"); en.style.height = ""; spot.removeAttribute("style"); say.removeAttribute("style"); fin = null; return; }
    const b = box.getBoundingClientRect(), p = $(".wl-pin", en).getBoundingClientRect(), row = kits[1].rows.find((r) => r.id === 1 && Math.abs(r.y + h / 2) < h * .6), w = 1600 / 836 * h;
    const real = $("img", row.e); fin = { row, w: real.offsetWidth || w, bw: b.width, bh: b.height, cx: b.left - p.left + b.width / 2, cy: b.top - p.top + b.height / 2 }; shade.style.setProperty("--a", ((b.bottom - p.top - 30) / H * 100).toFixed(1) + "%");
  };

  const plane = (c, x, y) => `translate(${c.cx.toFixed(2)}px,${c.cy.toFixed(2)}px) perspective(${(H * 1.7).toFixed(0)}px) rotateX(${c.x.toFixed(3)}deg) rotateZ(${c.z.toFixed(3)}deg) scale(${c.s.toFixed(5)}) translate3d(${(x - c.ox).toFixed(2)}px,${(y - c.oy).toFixed(2)}px,0)`;
  const place = (kit, c, glide) => kit.rows.forEach((r) => { const x = r.x + r.dir * glide, m = ((x + ext) % r.L + r.L) % r.L; r.e.style.transform = plane(c, m - r.L - ext, r.y); });

  const drawOpen = (t) => {
    const k = ease(seg(t, 0, 52)), late = born ? out(clamp((performance.now() - born) / 3200)) : 0, f = 1 - k;
    place(kits[0], { cx: W / 2, cy: mix(H * tilt.cy, H / 2, k), x: tilt.x * f, z: tilt.z * f, s: mix(tilt.s, 1, k), ox: 0, oy: 0 }, (f * 1.1 + (1 - late) * .8) * h);
    const m = seg(t, 1, 14); copy.style.opacity = 1 - m; copy.style.transform = `translate3d(0,${(m * -46).toFixed(1)}px,0)`; copy.style.pointerEvents = m < 1 ? "" : "none"; fog.style.opacity = 1 - ease(seg(t, 6, 40));
    return late < 1;
  };
  const drawEnd = (t) => {
    if (!fin) return;
    const k = ease(seg(t, -92, 42)), f = 1 - k, z = fin.bw / fin.w, glide = f * 1.3 * h, d = ease(seg(t, -6, 30)), w = ease(seg(t, 32, 52)), r = fin.row, x = r.x + r.dir * glide;
    const c = { cx: mix(W / 2, fin.cx, k), cy: mix(H * .5, fin.cy, k), x: tilt.x * f, z: tilt.z * f, s: mix(tilt.s, z, k), ox: mix(0, r.x + fin.w / 2, k), oy: mix(0, r.y + h / 2, k) };
    place(kits[1], c, glide); dark.style.opacity = mix(1, .15, d); shade.style.opacity = d;
    // the lit one is a sharp copy, laid exactly over its place on the wall
    const b = spot.parentNode, u = fin.w / fin.bw; spot.style.transform = `translate(${(-(fin.cx - fin.bw / 2)).toFixed(2)}px,${(-(fin.cy - fin.bh / 2)).toFixed(2)}px) ${plane(c, x, r.y)} scale(${u.toFixed(5)})`;
    say.style.opacity = w; say.style.transform = `translateY(${((1 - w) * 28).toFixed(1)}px)`;
  };
  const loop = () => {
    S.forEach((s, i) => {
      const r = s.el.getBoundingClientRect(); if (s.cur !== null && (r.bottom < -50 || r.top > H * 1.5)) return;
      const goal = Math.min(s.T, Math.max(s.from, -r.top / H * 100)), was = s.cur;
      s.cur = s.cur === null || Math.abs(goal - s.cur) > 150 ? goal : s.cur + (goal - s.cur) * .14; if (Math.abs(goal - s.cur) < .02) s.cur = goal;
      if (s.cur !== was || s.dirty) s.dirty = !!(i ? drawEnd(s.cur) : drawOpen(s.cur));
    });
    requestAnimationFrame(loop);
  };
  const again = () => { measure(); S.forEach((s) => (s.dirty = true)); };
  again(); addEventListener("resize", again); if (document.fonts) document.fonts.ready.then(again); addEventListener("load", () => { again(); born = performance.now(); });
  if (window.ResizeObserver) { const o = new ResizeObserver(again); o.observe(box); o.observe(say); }   // the picture and the words settle after the first measure
  requestAnimationFrame(loop);
})();
