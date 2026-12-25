/* Invest in Bogotá: scroll scenes. Time is "vh scrolled". Everything hangs from one circle D = {x, y, r}: each piece is placed so the circle in its own design sits exactly on D. */
(() => {
  const op = document.querySelector(".ib--open"), en = document.querySelector(".ib--end"); if (!op || !en) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)];
  const clamp = (v) => Math.min(1, Math.max(0, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k;
  const ease = (k) => k * k * (3 - 2 * k);
  const blend = (a, b, k) => ({ x: mix(a.x, b.x, k), y: mix(a.y, b.y, k), r: a.r > 0 && b.r > 0 ? a.r * Math.pow(b.r / a.r, k) : mix(a.r, b.r, k) });
  const S = [{ el: op, T: 60, from: 0, cur: null }, { el: en, T: 60, from: -100, cur: null }];
  const size = (s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; }; S.forEach(size);
  const red = $(".ib-red", op), copy = $(".ib-copy", op);
  const L = $$(".ib-l", op).map((el) => { const [cx, cy, r, w, h] = el.dataset.c.split(",").map(Number); return { el, img: $("img", el), tint: $(".ib-tint", el), cx, cy, r, w, h }; });
  const sky = $(".ib-sky", en), shade = $(".ib-shade", en), dot = $(".ib-dot", en), say = $(".ib-say", en), shot = $("img", sky);
  let W, H, M, home, slot, fin;
  const circle = (el, x, y, r) => { el.style.clipPath = `circle(${r}px at ${x}px ${y}px)`; };
  const put = (img, o, d) => { const s = d.r / o.r; img.style.transform = `translate(${d.x - o.cx * s}px,${d.y - o.cy * s}px) scale(${s})`; return s; };

  const measure = () => {
    const pin = $(".ib-pin", op); W = pin.clientWidth; H = pin.clientHeight; M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    const gut = Math.max((W - 1320) / 2, Math.min(56, Math.max(16, W * .04))), top = 74;
    if (M) { const room = $(".back-link", copy).offsetTop - top, r = Math.min(W * .4, room / 2 - 14); home = { x: W / 2, y: top + room / 2 - 2, r }; }
    else home = { x: W * .74, y: H * (H < 560 ? .57 : .48), r: Math.min(H * .34, W * .2) };
    // the four pieces at rest: one justified row, or two on phones
    const g = M ? 10 : 16, X0 = M ? 16 : gut, wide = W - 2 * X0, ar = L.map((l) => l.w / l.h), rows = M ? [[0, 1], [2, 3]] : [[0, 1, 2, 3]];
    const hs = rows.map((q) => Math.min((wide - g * (q.length - 1)) / q.reduce((a, i) => a + ar[i], 0), H * (M ? .4 : .62)));
    let y = (H - hs.reduce((a, b) => a + b, 0) - g * (rows.length - 1)) / 2; slot = [];
    rows.forEach((q, j) => { let x = (W - q.reduce((a, i) => a + ar[i] * hs[j], 0) - g * (q.length - 1)) / 2; q.forEach((i) => { slot[i] = { x, y, s: hs[j] / L[i].h }; x += ar[i] * hs[j] + g; }); y += hs[j] + g; });
    slot.forEach((q, i) => { const l = L[i]; q.c = { x: q.x + l.cx * q.s, y: q.y + l.cy * q.s, r: l.r * q.s }; q.open = Math.hypot(Math.max(l.cx, l.w - l.cx), Math.max(l.cy, l.h - l.cy)) / l.r * 1.01; });
    ending();
  };
  // closing: the text sits along the bottom and the city fills the rest. If the text can't fit, the still version stays
  const ending = () => {
    size(S[1]); const h = say.offsetHeight, foot = M ? 36 : Math.min(56, H * .07), y = H - foot - h, soft = Math.min(190, H * .24);
    if (y < H * .28) { en.classList.remove("is-live"); en.style.height = ""; [say, sky, shade, dot, shot].forEach((e) => e.removeAttribute("style")); fin = null; return; }
    const box = M ? y + 16 : H;   // on tall screens the photo stops where the text starts, so the towers stay in view
    sky.style.height = box + "px"; say.style.top = y + "px"; shade.style.setProperty("--a", y - soft + "px"); shade.style.setProperty("--b", y - 8 + "px");
    fin = { x: W / 2, y: M ? box * .5 : H / 2, r: Math.min(box * .38, W * .4) }; fin.all = Math.hypot(W / 2, Math.max(fin.y, box - fin.y)) + 2;
    dot.style.setProperty("--x", fin.x + "px"); dot.style.setProperty("--y", fin.y + "px"); dot.style.setProperty("--r", fin.r + 1 + "px");
  };

  const drawOpen = (t) => {
    // the dot splits into four: each piece leaves from it on its own circle, travels to its place and opens on the way. The title just scrolls off
    copy.style.transform = `translateY(${-t * H / 100}px)`; copy.style.opacity = 1 - seg(t, 3, 18);
    L.forEach((l, i) => {
      const q = slot[i], D = blend({ ...home, r: home.r * (i ? .97 : 1) }, q.c, ease(seg(t, i * 1.5, 40 + i * 1.5)));
      l.el.style.visibility = t > 0 ? "visible" : "hidden"; put(l.img, l, D);
      circle(l.el, D.x, D.y, D.r * mix(1, q.open, ease(seg(t, 21 + i * 1.5, 44 + i * 1.5)))); l.tint.style.opacity = 1 - seg(t, 9 + i * 1.5, 21 + i * 1.5);
      if (i) return;
      red.style.setProperty("--x", D.x + "px"); red.style.setProperty("--y", D.y + "px"); red.style.setProperty("--r", D.r + "px");
      red.style.opacity = 1 - seg(t, 6, 24); red.style.visibility = t < 24 ? "visible" : "hidden";
    });
  };
  const drawEnd = (t) => {
    if (!fin) return;
    // 3 · the dot comes back, Bogotá opens from it, and the information settles along the bottom
    const o = ease(seg(t, -4, 28)), k = ease(seg(t, 26, 46));
    sky.style.visibility = t > -24 ? "visible" : "hidden"; circle(sky, fin.x, fin.y, mix(fin.r, fin.all, o)); shot.style.transform = `scale(${mix(1.08, 1, o)})`;
    dot.style.opacity = 1 - seg(t, -22, -4); dot.style.visibility = t < -4 ? "visible" : "hidden";
    shade.style.opacity = M ? 1 : ease(seg(t, 18, 40)); say.style.opacity = k; say.style.transform = `translateY(${(1 - k) * 28}px)`;
  };
  const loop = () => {
    S.forEach((s, i) => {
      const r = s.el.getBoundingClientRect(); if (s.cur !== null && (r.bottom < -50 || r.top > H * 1.5)) return;
      const goal = Math.min(s.T, Math.max(s.from, -r.top / H * 100));
      s.cur = s.cur === null || Math.abs(goal - s.cur) > 150 ? goal : s.cur + (goal - s.cur) * .14; if (Math.abs(goal - s.cur) < .02) s.cur = goal;
      i ? drawEnd(s.cur) : drawOpen(s.cur);
    });
    requestAnimationFrame(loop);
  };
  measure(); addEventListener("resize", measure); if (document.fonts) document.fonts.ready.then(measure);
  requestAnimationFrame(loop);
})();
