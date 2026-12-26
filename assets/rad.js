/* Radio a Domicilio: scroll scenes. Time is "vh scrolled". Opening: a camera over the brand board. Closing: the microphone's shape. */
(() => {
  const op = document.querySelector(".rd--open"), en = document.querySelector(".rd--end"); if (!op || !en) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)];
  const clamp = (v) => Math.min(1, Math.max(0, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k;
  const ease = (k) => k * k * (3 - 2 * k), geo = (a, b, k) => a * Math.pow(b / a, k);
  const S = [{ el: op, T: 60, from: 0, cur: null }, { el: en, T: 60, from: -100, cur: null }];
  const size = (s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; }; S.forEach(size);
  const stage = $(".rd-stage", op), live = $(".rd-live", op), logo = $(".rd-logo", op), copy = $(".rd-copy", op), shade = $(".rd-shade", op);
  const say = $(".rd-say", en), fill = $(".rd-fill", en), mic = $(".rd-mic", en), out = $$(".rd-out path", en), inn = $$(".rd-in path", en);
  // the banner on the board: corner, turn, size, and the singer's face as the point the camera holds
  const TURN = 12 * Math.PI / 180, O = { x: 742, y: 540 }, toBoard = (u, v) => ({ x: O.x + u * Math.cos(TURN) + v * Math.sin(TURN), y: O.y - u * Math.sin(TURN) + v * Math.cos(TURN) });
  const FACE = [790, 330], F = toBoard(...FACE), CW = 217.13, CH = 472.31;
  let W, H, M, A, B, fin;

  const baseline = (h) => {   // y of the last line's baseline
    const c = getComputedStyle(h), x = document.createElement("canvas").getContext("2d"); x.font = `${c.fontWeight} ${c.fontSize} ${c.fontFamily}`;
    const m = x.measureText("D"), lh = parseFloat(c.lineHeight); return h.offsetTop + h.offsetHeight - parseFloat(c.paddingBottom) - lh + (lh - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2 + m.fontBoundingBoxAscent;
  };
  const measure = () => {
    const pin = $(".rd-pin", op); W = pin.clientWidth; H = pin.clientHeight; M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    const gut = Math.max((W - 1320) / 2, Math.min(56, Math.max(16, W * .04)));
    if (M) {   // the singer above, the words below
      const top = $(".back-link", copy).offsetTop, z = Math.min(1.32 * W / 1053, (top + 24 - 86) / 737);
      A = { z, x: W / 2, y: top + 24 - (790 - FACE[1]) * z }; shade.style.setProperty("--a", top - 70 + "px"); shade.style.setProperty("--b", top + 12 + "px");
    } else {   // the banner fills the window; its dark band meets the title's baseline
      const z = H * .965 / 790, wide = $("h1", copy).nextElementSibling.offsetWidth, left = 350 - (gut + wide + (H < 560 ? 70 : 14)) / z;
      A = { z, x: (FACE[0] - left) * z, y: H - (790 - FACE[1]) * z }; shade.style.setProperty("--a", "100%"); shade.style.setProperty("--b", "100%");
      copy.style.paddingBottom = ""; if (H > 560) copy.style.paddingBottom = Math.max(14, parseFloat(getComputedStyle(copy).paddingBottom) + baseline($("h1", copy)) - (H - 195 * z)) + "px";
    }
    const z = M ? Math.max(W / 3146, H * .8 / 1835) : Math.max(W / 3146, H / 1835), half = W / 2 / z;
    const cx = Math.min(3146 - half, Math.max(half, 1512)), cy = 917.5; B = { z, x: W / 2 + (F.x - cx) * z, y: H / 2 + (F.y - cy) * z };
    ending(gut);
  };
  // closing: words on the left and the microphone on the right (above on phones). If the text can't fit, the still version stays
  const ending = (gut) => {
    size(S[1]); const p = say.firstElementChild; p.style.maxWidth = M ? "" : Math.min(660, W * .56 - gut) + "px";
    const h = say.offsetHeight, foot = M ? 36 : 40, room = M ? H - h - foot - 40 : H;
    if (room < 120 || h > H - 40) { en.classList.remove("is-live"); en.style.height = ""; [say, p].forEach((e) => e.removeAttribute("style")); fin = null; return; }
    const a = { x: W / 2, y: H / 2, s: Math.min(H * .44, W * 1.1) / CH }, b = M ? { x: W / 2, y: 28 + room / 2, s: room * .5 / CH } : { x: W * .8, y: H / 2, s: Math.min(H * .53, W * .5) / CH };
    fin = { a, b, all: Math.max(W / CW, H / CH) * 1.7 }; say.style.top = (M ? H - foot - h : (H - h) / 2) + "px";
  };
  const at = (el, x, y, s) => el.setAttribute("transform", `translate(${x - CW / 2 * s} ${y - CH / 2 * s}) scale(${s})`);

  const drawOpen = (t) => {
    // the camera pulls back and turns; the banner's colour closes in until it is only the banner, in its place on the board
    const k = ease(seg(t, 0, 46)), z = geo(A.z, B.z, k), r = (1 - k) * 12;
    stage.style.transform = `translate(${mix(A.x, B.x, k)}px,${mix(A.y, B.y, k)}px) rotate(${r}deg) scale(${z}) translate(${-F.x}px,${-F.y}px)`;
    live.style.clipPath = `inset(${Math.max(0, 2600 - Math.max(W, H) / z * 1.25 * (1 - ease(seg(t, 7, 40))))}px)`;
    logo.style.opacity = seg(t, 18, 34);
    copy.style.transform = `translateY(${-t * H / 100}px)`; copy.style.opacity = 1 - seg(t, 3, 17); shade.style.opacity = 1 - seg(t, 4, 22);
  };
  const drawEnd = (t) => {
    if (!fin) return;
    // the microphone rises with its signal, opens into yellow, and settles beside the results
    const { a, b, all } = fin, open = ease(seg(t, -2, 28)), go = ease(seg(t, 8, 36)), x = mix(a.x, b.x, go), y = mix(a.y, b.y, go), s = mix(a.s, b.s, go), k = ease(seg(t, 28, 46));
    at(fill, a.x, a.y, mix(a.s, all, open * open)); at(mic, x, y, s);
    out.forEach((p, i) => { const q = 1.32 + i * .36 + seg(t, -70, 20) * (i + 1) * .3; p.setAttribute("transform", `translate(${a.x - CW / 2 * a.s * q} ${a.y - CH / 2 * a.s * (1 + (q - 1) * .55)}) scale(${a.s * q} ${a.s * (1 + (q - 1) * .55)})`); p.style.strokeWidth = a.s * 30; p.style.opacity = [.5, .32, .16][i] * seg(t, -70 + i * 10, -30 + i * 10) * (1 - seg(t, 0, 9)); });
    inn.forEach((p, i) => { const g = ease(seg(t, 12 + i * 7, 30 + i * 7)), q = mix(.86, 1, g) * (1 + i * .5), v = mix(.86, 1, g) * (1 + i * .25); p.setAttribute("transform", `translate(${x - CW / 2 * s * q} ${y - CH / 2 * s * v}) scale(${s * q} ${s * v})`); p.style.strokeWidth = s * (i ? 30 : 16); p.style.opacity = g * [1, .42, .26, .14][i]; });
    en.style.backgroundColor = mix(a.s, all, open * open) >= all / 1.7 ? "var(--ye)" : "";   // Safari on the iPhone paints the strips behind the clock and the toolbar with the section's own colour
    say.style.opacity = k; say.style.transform = `translateY(${(1 - k) * 28}px)`;
  };
  const loop = () => {
    S.forEach((s, i) => {
      const r = s.el.getBoundingClientRect(); s.el.classList.toggle("is-away", r.bottom < 0); if (s.cur !== null && (r.bottom < -50 || r.top > H * 1.5)) return;
      const goal = Math.min(s.T, Math.max(s.from, -r.top / H * 100));
      s.cur = s.cur === null || Math.abs(goal - s.cur) > 150 ? goal : s.cur + (goal - s.cur) * .14; if (Math.abs(goal - s.cur) < .02) s.cur = goal;
      i ? drawEnd(s.cur) : drawOpen(s.cur);
    });
    requestAnimationFrame(loop);
  };
  $(".rd-board", op).decode().catch(() => {});   // ready before the camera reveals it
  measure(); addEventListener("resize", measure); if (document.fonts) document.fonts.ready.then(measure);
  requestAnimationFrame(loop);
})();
