/* Vende Digital scroll scenes. Only this case loads this file. Time is "vh scrolled". Opening: the camera goes into the phone and comes out among the stories. Closing: it pulls back from the logo to the street. */
(() => {
  const op = document.querySelector(".vp--open"), en = document.querySelector(".vp--end"); if (!op || !en) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k, ease = (k) => k * k * (3 - 2 * k);
  const S = [{ el: op, T: 60, from: 0, cur: null }, { el: en, T: 60, from: -100, cur: null }];
  const size = (s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; }; S.forEach(size);
  const photo = $(".vp-photo", op), dim = $(".vp-dim", op), screen = $(".vp-screen", op), chrome = $$(".ig-status, .ig-top, .ig-foot, .ig-home", op), glass = $(".ig", op), sides = $$(".vp-side", op), copy = $(".vp-copy", op);
  const street = $(".vp-photo", en), pink = $(".vp-pink", en), logo = $(".vp-logo", en), shade = $(".vp-shade", en), say = $(".vp-say", en);

  // measured in the photos (px): the four corners of the phone's screen, and of the logo on the billboard
  const PHONE = [[436.03, 302.38], [647.98, 220.47], [822.98, 671.59], [615.65, 765.52]], SIGN = [[711.6, 266.5], [964.95, 292.95], [966.9, 423.75], [709.35, 412.15]];
  const SW = 750, SH = 1617, STORY = { y: 88, h: 1333.3 }, LW = 489, LH = 231;
  const INK = { "--bl": [[41, 54, 217], [66, 76, 208]], "--fu": [[255, 0, 189], [234, 31, 184]], "--ol": [[255, 255, 255], [243, 237, 244]], "--pink": [[253, 238, 255], [236, 223, 238]] };   // the campaign's own colours, and how the street lights them
  const rect = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
  // corners to corners
  const unit = ([[x0, y0], [x1, y1], [x2, y2], [x3, y3]]) => {
    const a = x1 - x2, b = x3 - x2, c = y1 - y2, d = y3 - y2, sx = x0 - x1 + x2 - x3, sy = y0 - y1 + y2 - y3, D = a * d - b * c, g = (sx * d - b * sy) / D, h = (a * sy - sx * c) / D;
    return [x1 - x0 + g * x1, x3 - x0 + h * x3, x0, y1 - y0 + g * y1, y3 - y0 + h * y3, y0, g, h, 1];
  };
  const inv = ([a, b, c, d, e, f, g, h, i]) => [e * i - f * h, c * h - b * i, b * f - c * e, f * g - d * i, a * i - c * g, c * d - a * f, d * h - e * g, b * g - a * h, a * e - b * d];
  const mul = (m, n) => { const o = []; for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) o.push(m[r * 3] * n[c] + m[r * 3 + 1] * n[c + 3] + m[r * 3 + 2] * n[c + 6]); return o; };
  const lay = (el, from, to) => { const m = mul(unit(to), from).map((v, _, a) => v / a[8]); el.style.transform = `matrix3d(${[m[0], m[3], 0, m[6], m[1], m[4], 0, m[7], 0, 0, 1, 0, m[2], m[5], 0, 1].map((v) => v.toFixed(9)).join()})`; };
  const F = { phone: inv(unit(PHONE)), screen: inv(unit(rect(0, 0, SW, SH))), sign: inv(unit(SIGN)), logo: inv(unit(rect(0, 0, LW, LH))) };
  // a set of corners as centre, size, turn and shape, so the camera can travel between two of them
  const pose = (q) => {
    const c = [0, 1].map((i) => q.reduce((s, p) => s + p[i], 0) / 4), dx = q[1][0] - q[0][0] + q[2][0] - q[3][0], dy = q[1][1] - q[0][1] + q[2][1] - q[3][1], s = Math.hypot(dx, dy) / 2, r = Math.atan2(dy, dx), C = Math.cos(-r) / s, Z = Math.sin(-r) / s;
    return { c, s, r, n: q.map(([x, y]) => [(x - c[0]) * C - (y - c[1]) * Z, (x - c[0]) * Z + (y - c[1]) * C]) };
  };
  const between = (a, b, k, s, kc = k) => { const r = mix(a.r, b.r, k), C = Math.cos(r) * s, Z = Math.sin(r) * s, x = mix(a.c[0], b.c[0], kc), y = mix(a.c[1], b.c[1], kc); return a.n.map((p, i) => { const u = mix(p[0], b.n[i][0], k), v = mix(p[1], b.n[i][1], k); return [x + u * C - v * Z, y + u * Z + v * C]; }); };
  const shot = (q, z, x, y) => q.map((p) => [p[0] * z + x, p[1] * z + y]);
  let W, H, M, A, fin;

  const measure = () => {
    const pin = $(".vp-pin", op); W = pin.clientWidth; H = pin.clientHeight; M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    const tiny = H < 560, top = tiny ? 66 : 98, base = $(".back-link", copy).offsetTop - 20;
    // the phone stands in the photo from y 215 to 768: under the menu, and running off the bottom (or into the dark, on tall windows)
    const z = M ? Math.max((base - top) * 1.1 / 553, W / 1200) : Math.max(H * .93 / 553, W * .5 / 630), x = M ? clamp(W / 2 - 630 * z, W - 1200 * z, 0) : W * .69 - 630 * z, y = Math.min(0, top - 212 * z);
    const edge = Math.max(0, x);
    dim.style.background = M ? `linear-gradient(rgb(13 18 22 / .45), rgb(13 18 22 / 0) ${top + 40}px, rgb(13 18 22 / 0) ${base - H * .17}px, #0d1216 ${base + 4}px)` : `linear-gradient(90deg, #0d1216 ${edge}px, rgb(13 18 22 / .72) ${edge + W * .16}px, rgb(13 18 22 / 0) ${W * .54}px), linear-gradient(rgb(13 18 22 / .45), rgb(13 18 22 / 0) 22%)`;
    // …and the end: the story upright in the middle, with the other two at its sides
    const h = M ? Math.min(H * .72, W * .74 / .5625) : Math.min(H * .82, W * .9 / (3 * .5625 + .072)), w = h * .5625, k = w / SW, sy = (H - h) / 2 + (tiny ? 22 : M ? 14 : 30);
    A = { a: pose(shot(PHONE, z, x, y)), b: pose(rect((W - w) / 2, sy - STORY.y * k, w, SH * k)) };
    ending();
  };
  // closing: the words sit along the bottom, in the dark. If they can't fit, the still version stays
  const ending = () => {
    size(S[1]); const h = say.offsetHeight, y = H - (M ? 36 : Math.min(52, H * .07)) - h, top = 14;   // the menu is away while the page goes down
    if (y < H * .36) { en.classList.remove("is-live"); en.style.height = ""; [say, street, logo, pink, shade].forEach((e) => e.removeAttribute("style")); fin = null; return; }
    const soft = Math.min(115, H * .125); say.style.top = y + "px"; shade.style.setProperty("--a", y - soft + "px"); shade.style.setProperty("--b", y - 4 + "px");
    // the billboard goes from 232 to 990 and from 150 to 665 in the photo
    const room = y - top - 14, fit = Math.min(room / 515, W * .97 / 758), z = Math.max(Math.min(W / 1200, fit * 1.16), y / 808, fit), wide = 1200 * z >= W - 1, px = wide ? clamp(W / 2 - (M ? 640 : 612) * z, W - 1200 * z, 0) : W / 2 - 612 * z, py = clamp(top + room / 2 - 407 * z, y - 808 * z, 0);
    street.classList.toggle("is-narrow", !wide);   // short, wide windows: the photo ends before the page does, so its sides melt too
    const lw = Math.min(W * (M ? .84 : .62), H * .62 * LW / LH);
    fin = { a: pose(rect((W - lw) / 2, (H - lw * LH / LW) / 2 + 10, lw, lw * LH / LW)), b: pose(shot(SIGN, z, px, py)) };
  };

  const drawOpen = (t) => {
    const k = ease(seg(t, 1, 48)), s = Math.exp(mix(Math.log(A.a.s), Math.log(A.b.s), k)) * (1 + (M ? .16 : .26) * Math.sin(Math.PI * k)), q = between(A.a, A.b, k, s);
    lay(photo, F.phone, q); lay(screen, F.screen, q);
    const gone = seg(k, .32, .62); photo.style.opacity = 1 - gone; photo.style.visibility = gone < 1 ? "visible" : "hidden"; dim.style.opacity = 1 - gone;
    const c = 1 - seg(k, .42, .7); chrome.forEach((e) => (e.style.opacity = c)); glass.style.backgroundColor = `rgb(0 0 0 / ${c})`;
    const n = ease(seg(k, .6, .96)); sides.forEach((e, i) => { e.style.opacity = n; e.style.transform = `translate3d(${(i ? 1 : -1) * (1 - n) * 260}px,0,0)`; });
    copy.style.opacity = 1 - seg(t, 1, 8); copy.style.transform = `translateY(${-t * H / 100 * .2}px)`;
  };
  const drawEnd = (t) => {
    if (!fin) return;
    const k = ease(seg(t, 0, 44)), s = Math.exp(mix(Math.log(fin.a.s), Math.log(fin.b.s), k)), q = between(fin.a, fin.b, k, s, (s - fin.a.s) / (fin.b.s - fin.a.s)), w = ease(seg(t, 34, 52));
    lay(street, F.sign, q); lay(logo, F.logo, q); pink.style.opacity = 1 - seg(k, .02, .24);
    const l = ease(seg(k, .02, .5)); Object.entries(INK).forEach(([n, [a, b]]) => en.style.setProperty(n, `rgb(${a.map((v, i) => Math.round(mix(v, b[i], l))).join()})`));
    en.style.backgroundColor = `rgb(${[[236, 13], [223, 18], [238, 22]].map(([a, b]) => Math.round(mix(a, b, seg(k, .02, .24)))).join()})`;   // Safari on the iPhone paints the strips behind the clock and the toolbar with the section's own colour
    shade.style.opacity = ease(seg(t, 22, 42)); say.style.opacity = w; say.style.transform = `translateY(${(1 - w) * 28}px)`;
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
