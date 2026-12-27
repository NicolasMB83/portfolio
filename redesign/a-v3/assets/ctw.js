/* Colombia Tech Week scroll scenes and carousels. Only this case loads this file. Time is "vh scrolled".
   Opening: the pieces of both events on a tilted surface, some of them raised; it turns straight and they come down. Closing: the brand's woven strip turns into a figure, one square per cell. */
(() => {
  // carousels: buttons for whoever has no trackpad
  document.querySelectorAll("[data-strip]").forEach((s) => {
    const list = s.querySelector(".tw-slides"), box = s.querySelector(".tw-arrows"), btn = [...box.children];
    const sync = () => { const max = list.scrollWidth - list.clientWidth; box.hidden = max < 4; btn[0].setAttribute("aria-disabled", list.scrollLeft < 4); btn[1].setAttribute("aria-disabled", list.scrollLeft > max - 4); };
    btn.forEach((b) => b.addEventListener("click", () => list.scrollBy({ left: b.dataset.go * list.firstElementChild.offsetWidth, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" })));
    list.addEventListener("scroll", sync, { passive: true }); addEventListener("resize", sync); sync();
  });
  // a list that fits needs no stop for the keyboard
  const lists = [...document.querySelectorAll(".tw-slides, .tw-wrapped")], stops = () => lists.forEach((l) => (l.scrollWidth > l.clientWidth + 4 ? l.setAttribute("tabindex", 0) : l.removeAttribute("tabindex")));
  stops(); addEventListener("resize", stops); addEventListener("load", stops);

  const op = document.querySelector(".tw--open"), en = document.querySelector(".tw--end"); if (!op || !en || !window.Path2D) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r) => r.querySelector(s), clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k, ease = (k) => k * k * (3 - 2 * k), mod = (a, n) => ((a % n) + n) % n;
  const S = [{ el: op, T: 58, from: 0, cur: null }, { el: en, T: 52, from: -100, cur: null }];
  const live = (s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; }, still = (s) => { s.el.classList.remove("is-live"); s.el.style.height = ""; };
  const LIME = "#96e631";
  const cv = $(".tw-canvas", en), cx = cv.getContext("2d"), flat = $(".tw-plane", op), veil = $(".tw-veil", op), copy = $(".tw-copy", op), num = $(".tw-number", en), say = $(".tw-say", en);
  // the strip: 9 squares across, repeating every 24. Strips stand 11 apart and every other one starts half a repeat later
  const band = en.dataset.band.split("/"), LONG = 24, STEP = 11, lit1 = (across, along, k) => across >= 0 && across < 9 && band[across][mod(along + (k % 2 ? 12 : 0), LONG)] === "#";
  // six columns; each one repeats once, and the second digit of data-up is for the repeat
  const pcs = [...flat.querySelectorAll(".tw-col")].map((c) => { const own = [...c.children], all = own.concat(own.map((e) => c.appendChild(e.cloneNode(true)))); return all.map((e, i) => { const m = $("img", e); return { e, sh: $("i", e), up: +e.dataset.up[i < own.length ? 0 : 1], ar: m.getAttribute("width") / m.getAttribute("height") }; }); });
  const cells = en.dataset.cells.split(" ").map((c) => c.split(",").map(Number)), cols = +en.dataset.cols, lit = new Set(cells.map((c) => c.join()));
  let W, H, D, M, A, G, born = 0;

  const measure = () => {
    live(S[0]); live(S[1]); say.style.opacity = "";
    const pin = $(".tw-pin", op); W = pin.clientWidth; H = pin.clientHeight; D = Math.min(devicePixelRatio || 1, 2);
    cv.width = Math.round(W * D); cv.height = Math.round(H * D);
    M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    A = { g: Math.max(8, W * .009) }; A.w = ((M ? H * .98 : W) - 5 * A.g) / 6; A.tw = 6 * (A.w + A.g) - A.g;
    pcs.forEach((c) => { let y = 0; c.forEach((p) => { p.y = y; y += A.w / p.ar + A.g; p.e.style.width = A.w + "px"; }); c.L = y; });
    const words = $(".tw-in", copy); veil.style.setProperty("--to", Math.max(60, words.getBoundingClientRect().top - pin.getBoundingClientRect().top) + "px");   // on a phone the pieces fade out right above the words
    if (words.offsetHeight > H - (M ? 60 : 72)) { still(S[0]); A = null; [flat, copy, veil, ...pcs.flat().flatMap((p) => [p.e, p.sh])].forEach((e) => e.removeAttribute("style")); }
    if (num.getBoundingClientRect().height + say.offsetHeight + 40 > H - 48) { still(S[1]); G = null; return; }
    if (!(num.getBoundingClientRect().width > cols)) { still(S[1]); G = null; return; }   // nothing to measure yet
    // the figure sets the grid: its cells and the pattern's are the same squares
    const p = $(".tw-pin", en).getBoundingClientRect(), n = num.getBoundingClientRect(), w = say.getBoundingClientRect(), s = Math.floor(n.width / cols * D) / D, x0 = Math.round((n.left - p.left) * D) / D, y0 = Math.round((n.top - p.top) * D) / D;   // whole pixels: every square is identical
    const i0 = -Math.ceil(x0 / s), i1 = Math.ceil((W - x0) / s), j0 = -Math.ceil(y0 / s), j1 = Math.ceil((H - y0) / s), rows = j1 - j0, list = [];
    for (let j = j0; j < j1; j++) for (let i = i0; i < i1; i++) {
      const on = lit1(mod(j, STEP), i, mod(Math.floor(j / STEP), 2)), fig = lit.has(i + "," + j); if (!on && !fig) continue;
      const x = x0 + i * s, y = y0 + j * s, side = (j - j0) % 2 ? (i1 - i) / (i1 - i0) : (i - i0) / (i1 - i0);
      const words = x + s > w.left - p.left - s && x < w.right - p.left + s && y + s > w.top - p.top - s && y < w.bottom - p.top + s;
      list.push({ x, y, on, fig, words, at: ((j - j0) + side) / rows });
    }
    G = { s, list };
  };

  const drawOpen = (t) => {
    if (!A) return false;
    const k = ease(seg(t, 2, 54)), f = 1 - k, late = born ? 1 - (1 - clamp((performance.now() - born) / 2600)) ** 3 : 0, lift = f * late, { w, g } = A;
    flat.style.transform = `translate(${mix(M ? W * .62 : W * .97, W / 2, k).toFixed(2)}px,${mix(M ? H * .2 : H * .5, H / 2, k).toFixed(2)}px) perspective(${(H * 1.7).toFixed(0)}px) rotateX(${(32 * f).toFixed(3)}deg) rotateY(${(-14 * f).toFixed(3)}deg) rotateZ(${(-24 * f).toFixed(3)}deg) scale(${mix(M ? .5 : .84, 1, k).toFixed(5)}) translate(${(-A.tw / 2).toFixed(2)}px,0)`;
    pcs.forEach((c, i) => c.forEach((p) => {
      p.e.style.transform = `translate3d(${(i * (w + g)).toFixed(2)}px,${(p.y - c.L / 2 + (i % 2 ? 1 : -1) * f * w * .55 + (i % 2 ? .3 : -.2) * w).toFixed(2)}px,${(p.up * w * .3 * lift).toFixed(2)}px)`;
      if (p.up) { const h = clamp(lift * 1.15 - .08); p.sh.style.opacity = (h * (p.up == 2 ? 1 : .7)).toFixed(3); p.sh.style.transform = `translateY(${(-(1 - h) * w * .09).toFixed(2)}px)`; }   // lower piece, closer and lighter shadow, gone before it lands
    }));
    const m = seg(t, 1, 14); copy.style.opacity = 1 - m; copy.style.transform = `translate3d(0,${(m * -46).toFixed(1)}px,0)`; copy.style.pointerEvents = m < 1 ? "" : "none"; copy.style.visibility = m < 1 ? "" : "hidden"; veil.style.opacity = 1 - ease(seg(t, 4, 20));
    return late < 1;
  };
  const drawEnd = (t) => {
    if (!G) return;
    const c = cx, { s, list } = G, k = seg(t, -26, 30), soft = .12, w = ease(seg(t, 32, 48));
    c.setTransform(D, 0, 0, D, 0, 0); c.fillStyle = "#000"; c.fillRect(0, 0, W, H);
    const square = (e, z) => { const a = Math.round((e.x + s * (1 - z) / 2) * D) / D, b = Math.round((e.y + s * (1 - z) / 2) * D) / D; c.fillRect(a, b, Math.round((e.x + s * (1 + z) / 2) * D) / D - a, Math.round((e.y + s * (1 + z) / 2) * D) / D - b); };
    const p = (e) => ease(clamp((k * (1 + soft) - e.at) / soft));
    c.fillStyle = LIME;   // neon green and black, nothing else (owner)
    for (const e of list) { const q = p(e), z = e.fig ? (e.on ? 1 : q) : mix(1, e.words ? 0 : .1, q); if (z > .001) square(e, z); }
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
  requestAnimationFrame(loop);
})();
