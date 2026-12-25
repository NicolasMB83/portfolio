/* Pro Surge JA: scroll scenes. Time is "vh scrolled". The S of the logo is a bolt: it splits the opening and lights the closing. */
(() => {
  const op = document.querySelector(".sg--open"), en = document.querySelector(".sg--end"); if (!op || !en) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r) => r.querySelector(s);
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k;
  const ease = (k) => k * k * (3 - 2 * k), out = (k) => 1 - Math.pow(1 - k, 3);
  const S = [{ el: op, T: 60, from: 0, cur: null }, { el: en, T: 60, from: -100, cur: null }];
  const size = (s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; }; S.forEach(size);
  const art = $(".sg-art", op), red = $(".sg-red", op), navy = $(".sg-navy", op), bolt = $(".sg-bolt", op), board = $(".sg-board", op), copy = $(".sg-copy", op), boxR = $(".sg-box--red", op), boxB = $(".sg-box--blue", op), shelf = $(".sg-shelf", op);
  const photo = $(".sg-storm img", en), dark = $(".sg-dark", en), shade = $(".sg-shade", en), hit = $(".sg-hit", en), say = $(".sg-say", en);
  const TIP = 21.772, END = 98.477, TALL = 29.138, MID = 65;   // the S in the logo's own units: tips, height, middle of its body
  const LAMP = { x: .169, y: .646 }, FLASH = .42;              // the display and the lightning, in the photo
  const BOX = 1153 / 2233;                                     // width of a box for its height
  const tint = (a, b, k) => `rgb(${a.map((v, i) => Math.round(mix(v, b[i], k))).join()})`;
  let W, H, M, u, sx, sy, B, fin;

  const measure = () => {
    const pin = $(".sg-pin", op); W = pin.clientWidth; H = pin.clientHeight; M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    art.setAttribute("viewBox", `0 0 ${W} ${H}`);
    // the tail of the S is a shelf that crosses the page; the two boxes stand on it and the words go below
    const tiny = H < 560, ph = W < 560, gut = Math.max((W - 1320) / 2, Math.min(56, Math.max(16, W * .04))), base = $(".back-link", copy).offsetTop - (tiny ? 10 : 26), room = base - (tiny ? 62 : 92);
    let h = Math.min(room * .96, W * (ph ? .325 : M ? .27 : .2) / BOX), w = h * BOX; u = Math.min(room * (tiny ? .9 : .86) / TALL, W * (ph ? .27 : M ? .3 : .22) / 18.4);
    const left = M ? Math.max(gut, W * .035) : gut, foot = base - u * .5, far = W - 9.2 * u - (ph ? W * .02 : M ? W * .045 : gut + (W - 2 * gut) * .07);   // the S as far right as it goes…
    const c = ph ? far : Math.min(far, left + 2 * w + 2 * w * clamp((W / H - 1.5) * 1.9, .6, 1.4) + 9.2 * u); sx = c - MID * u; sy = base - TALL * u; const edge = sx + 55.8 * u;   // …but never far from the boxes
    place(boxB, left + w / 2, foot, h); place(boxR, ph ? edge - w / 2 + 4 : (left + w + edge) / 2, foot, h);
    // the shelf ends like the tail of the logo: same curve, same point, just past the left edge of the page
    const x0 = -sx / u - 1; shelf.setAttribute("d", `M56 23.918H${x0}C${x0 - .755} 23.918 ${x0 - 1.51} 23.997 ${x0 - 2.265} 24.143L${x0 - 32.327} 29.138H56Z`);
    [red, navy, bolt].forEach((g) => (g.firstElementChild || g).setAttribute("transform", `translate(${sx} ${sy}) scale(${u})`));
    const z = M ? Math.max(W / 3183, H * .8 / 1864) : Math.max(W / 3183, H / 1864); B = { z, x: clamp(W / 2 - 3183 * .47 * z, W - 3183 * z, 0), y: (H - 1864 * z) / 2 };
    ending();
  };
  const place = (el, x, bottom, h) => { el.style.height = h + "px"; el.style.width = h * BOX + "px"; el.style.left = x - h * BOX / 2 + "px"; el.style.top = bottom - h + "px"; };
  // closing: the camera goes from the lightning down to the lit display; the words sit along the bottom
  const ending = () => {
    size(S[1]); const h = say.offsetHeight, y = H - (M ? 36 : Math.min(52, H * .07)) - h, soft = Math.min(190, H * .24);
    if (y < H * .26) { en.classList.remove("is-live"); en.style.height = ""; [say, photo, dark, shade, hit].forEach((e) => e.removeAttribute("style")); fin = null; return; }
    say.style.top = y + "px"; shade.style.setProperty("--a", y - soft + "px"); shade.style.setProperty("--b", y - 6 + "px");
    const a = M ? H * 1.12 : Math.max(W, H * 1.3), b = M ? H * 1.34 : a, r = 6213 / 6232;
    const y1 = Math.max((M ? (y + 74) / 2 : y * .5) - LAMP.y * b * r, y + 60 - b * r);
    fin = { a: { z: a, x: M ? clamp(W / 2 - FLASH * a, W - a, 0) : (W - a) / 2, y: 0 }, b: { z: b, x: M ? clamp(W * .4 - LAMP.x * b, W - b, 0) : (W - b) / 2, y: Math.min(0, y1) } };
    const s = Math.min(W * .62, H * .9) / (END - TIP); hit.firstElementChild.setAttribute("transform", `translate(${W / 2 - (TIP + END) / 2 * s} ${H / 2 - TALL / 2 * s}) scale(${s})`); hit.setAttribute("viewBox", `0 0 ${W} ${H}`);
  };

  const drawOpen = (t) => {
    // the bolt strikes and the two halves of the page part along it
    const k = ease(seg(t, 4, 44)), f = Math.pow(seg(t, 2, 26), 1.7), up = `translate3d(${-W * .3 * k}px,${-(sy + TALL * u + 20) * k}px,0)`, down = `translate3d(${W * .3 * k}px,${(H - sy + H * .2) * k}px,0)`;
    red.style.transform = boxB.style.transform = up; navy.style.transform = boxR.style.transform = down;
    bolt.style.transform = `translate3d(${(W + 34 * u) * f}px,${-H * .12 * f}px,0)`; bolt.style.visibility = f < 1 ? "visible" : "hidden";
    const z = B.z * mix(1.16, 1, k); board.style.transform = `translate(${W / 2 - (W / 2 - B.x) * z / B.z}px,${H / 2 - (H / 2 - B.y) * z / B.z}px) scale(${z})`;
    copy.style.transform = `translateY(${-t * H / 100}px)`; copy.style.opacity = 1 - seg(t, 2, 10);
    op.style.backgroundColor = tint([1, 16, 97], [21, 25, 58], seg(t, 22, 42));   // Safari on the iPhone paints the strips behind the clock and the toolbar with the section's own colour
  };
  const drawEnd = (t) => {
    if (!fin) return;
    // the street is dark; the bolt hits; the lights come on and the camera comes down to the display
    const k = ease(seg(t, 12, 46)), z = mix(fin.a.z, fin.b.z, k), on = out(seg(t, 2, 16)), w = ease(seg(t, 34, 52));
    photo.style.transform = `translate(${mix(fin.a.x, fin.b.x, k)}px,${mix(fin.a.y, fin.b.y, k)}px) scale(${z / 2000})`;
    dark.style.opacity = 1 - on; hit.style.clipPath = `inset(0 0 ${(1 - ease(seg(t, -46, -8))) * 100}% 0)`; hit.style.opacity = 1 - seg(t, 3, 14); hit.style.visibility = t < 14 ? "visible" : "hidden";
    shade.style.opacity = ease(seg(t, 24, 44)); say.style.opacity = w; say.style.transform = `translateY(${(1 - w) * 28}px)`;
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
  board.decode().catch(() => {});   // ready before the halves reveal it
  measure(); addEventListener("resize", measure); if (document.fonts) document.fonts.ready.then(measure);
  requestAnimationFrame(loop);
})();
