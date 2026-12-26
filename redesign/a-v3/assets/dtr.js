/* Deck Text Randomizer scroll scenes. Only this case loads this file. Time is "vh scrolled".
   Opening: the screen is a slide; the camera backs away while the app changes every word three times, and the text boxes stay put.
   Closing: the camera backs out of the app icon while its arrows turn. */
(() => {
  const op = document.querySelector(".dk--open"), en = document.querySelector(".dk--end"); if (!op || !en) return;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), seg = (t, a, b) => clamp((t - a) / (b - a)), mix = (a, b, k) => a + (b - a) * k, ease = (k) => k * k * (3 - 2 * k), out = (k) => 1 - (1 - k) ** 3;
  const S = [{ el: op, T: 68, from: 0, cur: null }, { el: en, T: 52, from: -100, cur: null }];
  const size = (s) => { s.el.classList.add("is-live"); s.el.style.height = s.T + 100 + "svh"; }; S.forEach(size);
  const data = JSON.parse($("[data-dk]", op).textContent), raw = JSON.parse($("[data-dtr-banks]", document).textContent);
  const pin = $(".dk-pin", op), slide = $(".dk-slide", op), copy = $(".dk-copy", op), under = $(".dk-under", op), app = $(".dk-app", op), mark = $(".dk-mark", op), back = $("a", copy), h1 = $("h1", op), turn = $(".dk-turn", mark);
  const icon = $(".dk-icon", en), cam = $(".dk-cam", icon), spin = $(".dk-turn", icon), letters = $$(".l", icon), spot = $(".dk-spot", en), say = $(".dk-say", en);
  const HUB = icon.dataset.hub, WAVES = [[6, 15], [29, 38], [49, 58]];   // when each word bank passes over the slide; the point the arrows turn around

  /* words: screen readers keep the real text; what changes is a copy made only for the eyes */
  const banks = data.app.map((a) => raw[a.k].split(" ")), ctx = document.createElement("canvas").getContext("2d"), words = [];
  const wrapWords = (el) => {
    const box = document.createElement("span"); box.setAttribute("aria-hidden", "true"); if (el.parentNode === h1) box.className = "dk-line";
    el.textContent.split(" ").forEach((w, i) => { if (i) box.append(" "); const s = document.createElement("span"); s.className = "dk-w"; s.textContent = w; box.append(s); words.push({ e: s, set: [w], s: 0, big: el.parentNode === h1 }); });
    return box;
  };
  const real = document.createElement("span"); real.className = "sr-only"; real.textContent = h1.textContent;
  const lines = [...h1.children].map(wrapWords); h1.replaceChildren(real, ...lines);
  [$(".case-desc", under), ...$$("dt, dd", under)].forEach((el) => { const v = wrapWords(el), r = document.createElement("span"); r.className = "sr-only"; r.textContent = el.textContent; el.replaceChildren(r, v); });
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  // a word from the bank with the same capitals and punctuation, and the closest width
  const swap = (w, bank, room) => {
    if (/\d/.test(w)) return w.replace(/\d/g, () => Math.floor(rnd() * 10));
    const m = w.match(/^([^\p{L}]*)(.*?)([^\p{L}]*)$/u), core = m[2]; if (!core) return w;
    const shape = (x) => m[1] + (core.length > 1 && core === core.toUpperCase() ? x.toUpperCase() : core[0] !== core[0].toLowerCase() ? x[0].toUpperCase() + x.slice(1) : x) + m[3];
    const fit = bank.filter((x) => x !== core.toLowerCase()).map((x) => { const d = room - ctx.measureText(shape(x)).width; return [d < 0 ? -d * 4 : d, shape(x)]; }).sort((a, b) => a[0] - b[0]).slice(0, 4);
    return fit[Math.floor(rnd() * fit.length)][1];
  };
  const boxes = [h1, $(".case-desc", under), $(".facts", under)].map((of, i) => { const b = document.createElement("span"); b.className = "dk-box"; b.setAttribute("aria-hidden", "true"); b.innerHTML = "<i></i>".repeat(8); (i ? under : slide).append(b); return { b, of }; });

  /* the app: its chosen mode, its preview and its button follow the wave */
  const MODE = { lorem: 0, scramble: 1, bacon: 2, pirate: 3, painter: 4, corpo: 5 }, tabs = $$(".fl-modes span", app), pv = $(".fl-preview", app), run = $(".fl-run", app); let shown = -1;
  const setApp = (n) => { if (n === shown) return; const a = data.app[n]; tabs.forEach((x, i) => x.classList.toggle("on", i === MODE[a.k])); $("p", pv).textContent = a.preview; $("b", pv).textContent = a.title.toUpperCase(); $("em", pv).textContent = a.blurb; run.textContent = a.btn; if (shown >= 0) { run.classList.remove("is-hit"); void run.offsetWidth; run.classList.add("is-hit"); } shown = n; };

  let W, H, M, G, o, fin;
  const measure = () => {
    W = pin.clientWidth; H = pin.clientHeight; M = matchMedia("(max-width: 760px), (max-aspect-ratio: 9/10)").matches;
    G = parseFloat(getComputedStyle(copy).paddingLeft) || (W - $(".wrap", en).clientWidth) / 2 || 20; const wide = Math.min(W - 2 * G, 1320), gx = (W - wide) / 2;
    const head = 92, pad = clamp(H * .05, 22, 46);
    // the slide at the start: the whole screen, or on a phone a slide that runs off its right edge
    const sw = M ? W * 1.25 : Math.max(W, H * 16 / 9), sh = sw * 9 / 16, y0 = M ? head : 0;
    slide.style.width = sw + "px"; slide.style.height = sh + "px"; copy.style.cssText = "margin:0;padding:0;max-width:none;width:100%;height:100%";
    under.style.cssText = `padding:0;width:${wide}px`;
    $$("br", under).forEach((x) => x.remove()); under.classList.remove("is-set"); words.forEach((w) => { w.e.textContent = w.set[0]; });
    const uh = under.offsetHeight, floor = M ? sh - Math.max(26, gx * .7) : H - pad - uh - clamp(H * .038, 16, 36), hh = h1.offsetHeight;
    h1.style.left = gx + "px"; h1.style.top = floor - hh + "px"; back.style.left = gx + "px"; back.style.top = (M ? Math.max(16, gx * .7) : Math.max(head + 4, floor - hh - 48)) + "px";
    const ms = M ? Math.min(sw * .27, floor - hh - 26) : Math.min(W * .24, floor - hh - head - 34); mark.style.display = ms < 60 ? "none" : ""; mark.style.width = ms + "px"; mark.style.left = (M ? Math.min(W - gx, sw - gx) - ms : gx + wide - ms) + "px"; mark.style.top = (M ? 18 : head + 14) + "px";
    const ux = gx, uy = M ? y0 + sh + clamp(H * .026, 16, 26) : H - pad - uh;
    // where everything ends: the slide beside the app (above it on a phone)
    const as = M ? Math.min((W - 2 * gx) / 402, 1.1) : Math.min(H * .88 / 902, W * .27 / 402), aw = 402 * as, ah = 902 * as;
    const z = M ? (W - 2 * gx) / sw : Math.min((W - aw - clamp(W * .04, 24, 90) * 2 - W * .045) / sw, H * .78 / sh), ex = M ? gx + sw * z / 2 : (W - (sw * z + W * .045 + aw)) / 2 + sw * z / 2, ey = M ? Math.max(34, H * .05) + sh * z / 2 : H / 2;
    o = { sw, sh, y0, ux, uy, uh, z, ex, ey, as, aw, ah, ax: M ? W / 2 : (W + sw * z + W * .045 + aw) / 2 - aw / 2, ay: M ? ey + sh * z / 2 + H * .028 + ah / 2 : H / 2 };
    // the size of every word, and its three replacements
    const cs = new Map(); seed = 7; let big = 0, spare = 0, last = null;
    words.forEach((w) => { w.w = w.e.offsetWidth; w.top = w.e.offsetTop; });
    words.forEach((w) => {
      if (w.big) { w.set = [w.set[0], ...data.title.map((r) => r[big])]; big++; return; }
      const p = w.e.closest("p, dt, dd"); if (!cs.has(p)) { const c = getComputedStyle(p); cs.set(p, [`${c.fontWeight} ${c.fontSize} ${c.fontFamily}`, c.textTransform === "uppercase"]); }
      const [font, up] = cs.get(p), first = !last || last.p !== p || w.top > last.top + 4, src = up ? w.set[0].toUpperCase() : w.set[0]; ctx.font = font; if (first) spare = banks.map(() => 0);
      const own = ctx.measureText(src).width; if (first && last && last.p === p) w.br = true; else w.br = false;
      w.set = [w.set[0], ...banks.map((b, i) => { const n = swap(src, b, own + spare[i]); spare[i] += own - ctx.measureText(n).width; return n; })]; last = { p, top: w.top };
    });
    words.forEach((w) => { if (w.br) w.e.before(document.createElement("br")); }); under.classList.add("is-set");   // the lines break where they did
    boxes.forEach(({ b, of }) => { const m = H < 560 ? 4 : of === h1 && !M ? 12 : 9, r = of === h1 ? Math.max(...lines.map((l) => [...l.children].at(-1).offsetLeft + [...l.children].at(-1).offsetWidth)) : of.offsetWidth; b.style.cssText = `left:${of.offsetLeft - m}px;top:${of.offsetTop - m}px;width:${r + 2 * m}px;height:${of.offsetHeight + 2 * m}px;box-sizing:border-box`; });
    words.forEach((w) => { w.e.textContent = w.set[w.s]; }); ending();
  };
  // closing: icon on one side, words on the other. If they can't fit, the still version stays
  const ending = () => {
    size(S[1]); const last = $(".dk-last", en), need = M ? spot.offsetHeight + say.offsetHeight + 40 : say.offsetHeight;
    if (need > H - 40) { en.classList.remove("is-live"); en.style.height = ""; say.removeAttribute("style"); cam.removeAttribute("transform"); spin.removeAttribute("transform"); letters.forEach((l, i) => (l.style.opacity = i ? 0 : 1)); fin = null; return; }
    const b = spot.getBoundingClientRect(), p = $(".dk-pin", en).getBoundingClientRect(); icon.setAttribute("viewBox", `0 0 ${W} ${H}`);
    fin = { x: b.left - p.left + b.width / 2, y: b.top - p.top + b.height / 2, z: b.width / 824 };
  };

  const plane = (cx, cy, ry, rx, s, w, h) => `translate(${cx.toFixed(2)}px,${cy.toFixed(2)}px) perspective(1800px) rotateX(${rx.toFixed(3)}deg) rotateY(${ry.toFixed(3)}deg) scale(${s.toFixed(5)}) translate(${(-w / 2).toFixed(2)}px,${(-h / 2).toFixed(2)}px)`;
  const drawOpen = (t) => {
    const k = ease(seg(t, 12, 50)), s = mix(1, o.z, k), ry = (M ? 0 : 9) * k, rx = (M ? 0 : 2) * k, cx = mix(o.sw / 2, o.ex, k), cy = mix(o.y0 + o.sh / 2, o.ey, k);
    slide.style.transform = plane(cx, cy, ry, rx, s, o.sw, o.sh); slide.style.borderRadius = mix(M ? 14 : 0, 14 / o.z, k) + "px";
    if (M) { const m = seg(t, 17, 30); under.style.opacity = 1 - m; under.style.transform = `translate(${o.ux}px,${(o.uy - m * 40).toFixed(1)}px)`; }
    else { under.style.opacity = 1; under.style.transform = plane(cx, cy, ry, rx, s, o.sw - 2 * o.ux, o.sh - 2 * o.uy); }   // same plane as the slide
    const a = out(seg(t, 12, 52)); app.style.transform = plane(mix(M ? o.ax : W + o.aw * .75, o.ax, a), mix(M ? o.uy + o.uh + 36 + o.ah / 2 : o.ay + H * .16, o.ay, a), mix(M ? 0 : -52, M ? 0 : -15, a), mix(M ? 0 : 6, M ? 0 : 2, a), o.as, 402, 902);
    const f = ease(seg(t, 1, 7)); boxes.forEach(({ b }) => (b.style.opacity = f));
    turn.setAttribute("transform", `rotate(${(120 * WAVES.reduce((n, [a, b]) => n + ease(seg(t, a, b)), 0)).toFixed(2)} ${HUB})`);
    words.forEach((w, i) => {
      const at = i / words.length, n = WAVES.reduce((c, [a, b]) => c + (t > mix(a, b, at) ? 1 : 0), 0); if (n === w.s) return;
      const d = n > w.s ? 1 : -1; w.s = n; w.e.textContent = w.set[n]; w.e.animate([{ transform: `translateY(${d * .5}em)`, opacity: 0 }, { transform: "none", opacity: 1 }], { duration: w.big ? 420 : 300, easing: "cubic-bezier(.2,.8,.2,1)" });
    });
    setApp(t > WAVES[2][0] ? 2 : t > WAVES[1][0] ? 1 : 0);
  };
  let tone = "";
  const drawEnd = (t) => {
    if (!fin) return;
    const k = ease(seg(t, -70, 34)), z0 = Math.max(W, H) * 2.3 / 824, z = Math.exp(mix(Math.log(z0), Math.log(fin.z), k)), q = 1 - k, r = -360 * (1 - ease(seg(t, -70, 40)));
    // the camera starts close to the yellow arrow and ends on the whole icon
    const px = mix(330, 512, 1 - q * q), py = mix(330, 499, 1 - q * q);
    cam.setAttribute("transform", `translate(${mix(W / 2, fin.x, k).toFixed(2)} ${mix(H / 2, fin.y, k).toFixed(2)}) scale(${z.toFixed(5)}) translate(${(-px).toFixed(2)} ${(-py).toFixed(2)})`);
    spin.setAttribute("transform", `rotate(${r.toFixed(2)} ${HUB})`);
    const n = Math.min(3, Math.floor((r + 361) / 120)) % 3; letters.forEach((l, i) => (l.style.opacity = i === n ? 1 : 0));
    const w = ease(seg(t, 26, 46)); say.style.opacity = w; say.style.transform = `translateY(${((1 - w) * 28).toFixed(1)}px)`;
    const c = k < .62 ? "#1c1c1c" : "#e5b100"; if (c !== tone) { tone = c; en.style.backgroundColor = c; if (document.body.style.backgroundColor) document.body.style.backgroundColor = c; }
  };
  // reaching the button with the keyboard takes the scene to its end, where the button can be seen
  say.addEventListener("focusin", () => setTimeout(() => { const y = Math.round(en.getBoundingClientRect().top + scrollY + S[1].T / 100 * H); if (fin && say.contains(document.activeElement) && Math.abs(scrollY - y) > 4 && getComputedStyle(say).opacity < 1) scrollTo({ top: y, behavior: "instant" }); }, 60));

  const loop = () => {
    S.forEach((s, i) => {
      const r = s.el.getBoundingClientRect(); if (s.cur !== null && (r.bottom < -50 || r.top > H * 1.5)) return;
      const goal = Math.min(s.T, Math.max(s.from, -r.top / H * 100)), was = s.cur;
      s.cur = s.cur === null || Math.abs(goal - s.cur) > 150 ? goal : s.cur + (goal - s.cur) * .14; if (Math.abs(goal - s.cur) < .02) s.cur = goal;
      if (s.cur !== was || s.dirty) { s.dirty = false; (i ? drawEnd : drawOpen)(s.cur); }
    });
    requestAnimationFrame(loop);
  };
  const again = () => { measure(); S.forEach((s) => (s.dirty = true)); };
  again(); addEventListener("resize", again); if (document.fonts) document.fonts.ready.then(again); addEventListener("load", again);
  requestAnimationFrame(loop);
})();
