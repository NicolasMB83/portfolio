/* Colombia 4.0 only: scroll scenes (opening and closing frame). Time is measured in "vh scrolled"; every step has a start, an end and a pause after it. */
(() => {
  const cx = document.querySelector(".cx--open"), end = document.querySelector(".cx--end"); if (!cx || !end) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r = cx) => r.querySelector(s), $$ = (s, r = cx) => [...r.querySelectorAll(s)];
  const scenes = [{ el: cx, T: 188, from: 0, cur: null }, { el: end, T: 200, from: -100, cur: null }];
  scenes.forEach((s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; });
  const field = $(".cx-field"), copy = $(".cx-copy"), poster = $(".cx-poster"), num = $(".cx-n", end), numL = $(".cx-n-l", end), box = $(".cx-box", end), black = $(".cx-black", end), front = $(".cx-front", end), res = $(".cx-res", end);
  const layers = $$(".cx-l").map((el, i) => ({ el, z: +el.dataset.z, i })), posts = $$(".cx-post"), guides = $$(".cx-g").map((el) => ({ el, i: +el.dataset.l }));
  const clamp = (v) => Math.min(1, Math.max(0, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k;
  const io = (k) => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2, out = (k) => 1 - Math.pow(1 - k, 4);
  const back = (k) => { const c = 1.25; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
  // the edges of the page: orange → the campaign's magenta, darkened → night, so the middle doesn't go brown
  const DUSK = [[255, 102, 0], [132, 38, 78], [18, 17, 45]], dusk = (k) => { const i = k < .5 ? 0 : 1, q = k * 2 - i; return `rgb(${DUSK[i].map((v, n) => Math.round(mix(v, DUSK[i + 1][n], q))).join()})`; };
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
    // 1 · the post, pulled apart → together, with the other two sliding out from under it as it lands
    const k = 1 - cam, rowK = io(seg(t, 114, 164)), s = row.s / P;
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
    copy.style.transform = `translate3d(0,${-t * H / 100 * 1.05}px,0)`; copy.style.opacity = 1 - (M ? seg(t, 6, 24) : seg(t, 14, 34));
    guides.forEach((g) => { const L = layers[g.i]; g.el.style.transform = `rotateX(90deg) scaleY(${Math.max(0, L.now)})`; g.el.style.opacity = 1 - seg(t, 60, 90); });
    // 2 · the orange draws in to the post, like light going down, and leaves the night; then the three open into a row
    const f = seg(t, 24, 92), g = f * (1.25 - .25 * f), far = 2 * Math.hypot(W / 2 + Math.abs(X), H / 2 + Math.abs(Y)) / .36, z = Math.exp(mix(Math.log(far), Math.log(P * .8), g)) / field.offsetWidth;
    cx.style.backgroundColor = f < 1 ? dusk(seg(t, 33, 56)) : "";   // Safari on the iPhone paints the strips behind the clock and the toolbar with the section's own colour
    field.style.transform = `translate3d(${W / 2 + X}px,${H / 2 + Y}px,0) translate(-50%,-50%) scale(${z})`; field.style.visibility = f > 0 && f < 1 ? "visible" : "hidden";
    const peek = back(seg(t, 54, 98)), sprd = io(seg(t, 120, 170));
    posts.forEach((p, i) => {
      const o = P * .028 * (i + 1) * peek, at = row.at[i ? 2 : 0];
      p.style.transform = `translate3d(${X + at[0] * sprd}px,${Y + at[1] * sprd}px,0) rotateX(${rx}deg) rotateZ(${rz}deg) translate(${o * (1 - sprd)}px,${o * (1 - sprd)}px) scale(${sc})`;   // on the same plane as the post
      p.style.visibility = t > 54 ? "visible" : "hidden";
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
