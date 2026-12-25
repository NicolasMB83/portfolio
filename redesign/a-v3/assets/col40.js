/* Colombia 4.0 only: scroll scenes (opening and closing frame). Time is measured in "vh scrolled"; every step has a start, an end and a pause after it. */
(() => {
  const cx = document.querySelector(".cx--open"), end = document.querySelector(".cx--end"); if (!cx || !end) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r = cx) => r.querySelector(s), $$ = (s, r = cx) => [...r.querySelectorAll(s)];
  const scenes = [{ el: cx, T: 224, from: 0, cur: null }, { el: end, T: 200, from: -100, cur: null }];
  scenes.forEach((s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; });
  const field = $(".cx-field"), copy = $(".cx-copy"), poster = $(".cx-poster"), num = $(".cx-n", end), numL = $(".cx-n-l", end), box = $(".cx-box", end), black = $(".cx-black", end), front = $(".cx-front", end), res = $(".cx-res", end);
  const layers = $$(".cx-l").map((el, i) => ({ el, z: +el.dataset.z, i })), posts = $$(".cx-post"), guides = $$(".cx-g").map((el) => ({ el, i: +el.dataset.l }));
  const clamp = (v) => Math.min(1, Math.max(0, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k;
  const io = (k) => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2, out = (k) => 1 - Math.pow(1 - k, 4);
  const back = (k) => { const c = 1.25; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
  let W, H, P, M, row, fit, last;
  const measure = () => {
    W = cx.clientWidth; H = $(".cx-pin").clientHeight; P = poster.offsetWidth; M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    const gut = Math.max((W - 1320) / 2, Math.min(56, Math.max(16, W * .04)));
    if (M) { const hb = 28, s = Math.min(W * .62, (H - hb - 28) / 2.32); row = { s, y: 0, at: [[-(W / 2 - 16 - s / 2), -s * .66], [0, 0], [W / 2 - 16 - s / 2, s * .66]] }; }
    else { const gap = 16, s = Math.min((W - 2 * gut - 2 * gap) / 3, H * .66); row = { s, y: 0, at: [[-(s + gap), 0], [0, 0], [s + gap, 0]] }; }
    fit = open(); last = closing();
  };
  // phones and portrait tablets: the open post fits between the menu and the title, whatever the screen
  const open = () => { const top = 74, room = $(".back-link").offsetTop - top - 4, s = Math.min(.92, room / (1.18 * P)); return { s, y: top + room / 2 + .115 * P * s - H / 2 }; };
  // closing frame: figure, label and paragraph as one block, centred. If the text can't fit (very short window, enlarged type), it goes below the photo instead
  const closing = () => {
    end.classList.add("is-live"); end.style.height = scenes[1].T + 100 + "svh";
    const F = parseFloat(getComputedStyle(num).fontSize), top = 28, room = H - top - (M ? 36 : 48), gap = Math.max(20, Math.min(44, H * .045));
    const x0 = (W - box.offsetWidth) / 2 + (M ? H * .04 : 0) + num.offsetLeft, y0 = (H - box.offsetHeight) / 2 + num.offsetTop;
    const left = x0 + .0296 * F; res.style.width = Math.min(H < 560 ? 1100 : 880, W - left - Math.max(16, Math.min(left, 40))) + "px";
    const h = res.offsetHeight, s = Math.min(1, (room - gap - h) / (1.36 * F));
    if (s < .4) { end.classList.remove("is-live"); end.style.height = ""; [box, num, numL, res, black, front].forEach((e) => e.removeAttribute("style")); return null; }
    const all = 1.14 * F * s + gap + h, y = top + (room - all) / 2 - .22 * F * s, x = x0;
    res.style.left = x + .0296 * F * s + "px";
    return { s, dx: x - x0, dy: y - y0, under: numL.offsetTop - num.offsetTop, y: y + 1.36 * F * s + gap };
  };
  const born = performance.now(); let px = 0, py = 0, mx = 0, my = 0;
  addEventListener("pointermove", (e) => { if (e.pointerType === "mouse") { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; } }, { passive: true });

  const draw = (t, now) => {
    const age = (now - born) / 1000, cam = io(seg(t, 4, 100));
    // 1 · the post, pulled apart → together
    const k = 1 - cam, rowK = io(seg(t, 150, 200)), s = row.s / P;
    const rx = (M ? 48 : 46) * k - py * 9 * k, rz = (M ? -30 : -27) * k + px * 10 * k;
    const sc = mix(mix(M ? fit.s : .98, 1, cam), s, rowK);
    const X = mix(M ? W * .05 : W * .272, 0, cam), Y = mix(M ? fit.y : H * .1, 0, cam) + mix(0, row.y, rowK);
    poster.style.transform = `translate3d(${X}px,${Y}px,0) rotateX(${rx}deg) rotateZ(${rz}deg) scale3d(${sc},${sc},${sc})`;
    for (const l of layers) {
      const lift = back(clamp((age - .25 - l.i * .045) / 1.15)), down = io(seg(t, 14 + l.i * 2.2, 70 + l.i * 2.4));
      const float = Math.sin(now / 900 + l.i * .8) * .008 * (1 - down);
      l.now = l.z * lift * (M ? .8 : 1) * (1 - down) + float * lift;
      l.el.style.transform = `translateZ(${l.now * P + .01 * l.i}px)`;
    }
    copy.style.transform = `translate3d(0,${-t * H / 100 * 1.05}px,0)`; copy.style.opacity = 1 - (M ? seg(t, 6, 24) : seg(t, 22, 48));
    guides.forEach((g) => { const L = layers[g.i]; g.el.style.transform = `rotateX(90deg) scaleY(${Math.max(0, L.now)})`; g.el.style.opacity = 1 - seg(t, 60, 90); });
    // 2 · the field shrinks to the post; the other two slide out from behind it, like the sheets in the design
    const f = io(seg(t, 138, 184)), pw = P * sc, cxp = W / 2 + X, cyp = H / 2 + Y;
    const l = mix(0, cxp - pw / 2, f), r = mix(0, W - cxp - pw / 2, f), tp = mix(0, cyp - pw / 2, f), b = mix(0, H - cyp - pw / 2, f);
    cx.style.backgroundColor = f ? "" : "var(--or)";   // Safari on the iPhone paints the strips behind the clock and the toolbar with the section's own colour
    field.style.clipPath = `inset(${tp}px ${r}px ${b}px ${l}px)`;
    const peek = back(seg(t, 104, 124)), sprd = io(seg(t, 156, 206));
    posts.forEach((p, i) => {
      const o = P * .028 * (i + 1) * peek, at = row.at[i ? 2 : 0];
      p.style.transform = `translate3d(${mix(o, at[0], sprd)}px,${mix(o, row.y + at[1], sprd)}px,0) scale(${sc})`;
      p.style.visibility = t > 103 ? "visible" : "hidden";
    });
  };
  const drawEnd = (t) => {
    if (!last) return;
    // 3 · the night photo settles while the figure comes up behind the arch
    box.style.setProperty("--s", mix(1.18, 1, out(seg(t, -100, 60))));
    const n = out(seg(t, -8, 46)), lab = out(seg(t, 34, 60)), dark = io(seg(t, 84, 136)), go = io(seg(t, 92, 146)), txt = out(seg(t, 128, 164));
    // 4 · fade to black; the figure stays, and the results join it in the same frame
    black.style.opacity = dark; front.style.opacity = 1 - dark;
    const s = mix(1, last.s, go), x = last.dx * go, y = last.dy * go;
    num.style.visibility = t > -8 ? "visible" : "hidden";
    num.style.transform = `translate(${x}px,${y + (1 - n) * box.offsetHeight * (M ? .58 : .36)}px) scale(${s})`;
    numL.style.opacity = lab; numL.style.transform = `translate(${x}px,${y + last.under * (s - 1) + (1 - lab) * 28}px) scale(${s})`;
    res.style.opacity = txt; res.style.transform = `translateY(${last.y + (1 - txt) * 40}px)`;
  };
  const loop = (now) => {
    px += (mx - px) * .06; py += (my - py) * .06;
    scenes.forEach((s, i) => {
      const r = s.el.getBoundingClientRect(); if (s.cur !== null && (r.bottom < -50 || r.top > H * 1.5)) return;
      const goal = Math.min(s.T, Math.max(s.from, -r.top / H * 100));
      s.cur = s.cur === null || Math.abs(goal - s.cur) > 150 ? goal : s.cur + (goal - s.cur) * .14; if (Math.abs(goal - s.cur) < .02) s.cur = goal;
      i ? drawEnd(s.cur) : draw(s.cur, now);
    });
    requestAnimationFrame(loop);
  };
  measure(); addEventListener("resize", measure); if (document.fonts) document.fonts.ready.then(measure);
  requestAnimationFrame(loop);
})();
