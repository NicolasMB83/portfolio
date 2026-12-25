/* Nicolas MB — portfolio, Option A v2. Progressive enhancement only:
   every page is complete and usable without this file. */
(() => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const html = document.documentElement;
  const here = document.currentScript ? document.currentScript.src : location.href; // assets/ folder, for self-hosted files
  const pageLang = (html.lang || "en").slice(0, 2);
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (_) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (_) {} },
  };

  /* Header hairline once the page has scrolled */
  const header = document.querySelector("[data-header]");
  if (header && "IntersectionObserver" in window) {
    const sentinel = document.createElement("div");
    sentinel.setAttribute("aria-hidden", "true");
    sentinel.style.cssText = "position:absolute;top:0;left:0;width:1px;height:1px;";
    document.body.prepend(sentinel);
    new IntersectionObserver(([entry]) => header.toggleAttribute("data-scrolled", !entry.isIntersecting)).observe(sentinel);
  }

  /* Case pages: the body leaves the opening's colour once the opening is gone (Safari shows it behind the clock; see site.css) */
  const opening = document.querySelector(".page-chapters main > :first-child");
  if (opening && "IntersectionObserver" in window) {
    new IntersectionObserver(([entry]) => document.body.classList.toggle("is-past-opening", !entry.isIntersecting), { rootMargin: "0px 0px -99% 0px" }).observe(opening);
    // the same while a closing scene is on screen
    const closing = document.querySelector('.page-chapters main > [class*="--end"]');
    if (closing) new IntersectionObserver(([entry]) => { document.body.style.backgroundColor = entry.isIntersecting ? getComputedStyle(closing).backgroundColor : ""; }, { rootMargin: "0px 0px 25% 0px" }).observe(closing);
  }

  /* Mobile menu: native popover; sync aria-expanded and close on navigation */
  const menu = document.getElementById("menu");

  /* The header pill gets out of the way while you read down and returns as soon as you scroll up a little.
     It never hides near the top, while the menu is open, or while something inside it has keyboard focus. */
  if (header) {
    let lastY = window.scrollY, hidden = false, ticking = false;
    const setHidden = (h) => {
      if (h === hidden) return;
      hidden = h;
      header.toggleAttribute("data-hidden", h);
      html.toggleAttribute("data-header-hidden", h);
    };
    const update = () => {
      ticking = false;
      const y = window.scrollY, dy = y - lastY;
      if (Math.abs(dy) < 6) return; // ignore tiny movements
      const menuOpen = menu && menu.matches && menu.matches(":popover-open");
      setHidden(dy > 0 && y > 160 && !menuOpen && !header.contains(document.activeElement));
      lastY = y;
    };
    window.addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    header.addEventListener("focusin", () => setHidden(false));
  }
  const menuToggle = document.querySelector('[popovertarget="menu"]');
  if (menu && menuToggle) {
    menu.addEventListener("toggle", (e) => menuToggle.setAttribute("aria-expanded", String(e.newState === "open")));
    menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => menu.hidePopover && menu.hidePopover()));
  }

  /* Click feedback: the dot of the logotype spreads from the exact point of the click */
  if (!reduceMotion.matches) {
    document.addEventListener("pointerdown", (e) => {
      const el = e.target.closest(".btn, .socials a, .sheet-close");
      if (!el || e.button !== 0) return;
      const r = el.getBoundingClientRect();
      const x = e.clientX - r.left, y = e.clientY - r.top;
      const size = 2 * Math.hypot(Math.max(x, r.width - x), Math.max(y, r.height - y));
      const dot = document.createElement("span");
      dot.className = "press-dot";
      dot.style.cssText = `left:${x}px;top:${y}px;width:${size}px;height:${size}px`;
      el.append(dot);
      dot.addEventListener("animationend", () => dot.remove(), { once: true });
    });
  }

  /* Contact sheet. Links marked [data-contact] open a native dialog (focus moves in, Esc closes,
     focus returns to the button). Without JS they stay plain links to #contact. */
  const sheet = document.getElementById("contact-sheet");
  if (sheet && typeof sheet.showModal === "function") {
    document.querySelectorAll("[data-contact]").forEach((link) => {
      link.addEventListener("click", (e) => {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;
        e.preventDefault();
        if (menu && menu.matches && menu.matches(":popover-open")) { try { menu.hidePopover(); } catch (_) {} }
        sheet.showModal();
      });
    });
    sheet.querySelectorAll("[data-close]").forEach((b) => b.addEventListener("click", () => sheet.close()));
    sheet.addEventListener("click", (e) => { if (e.target === sheet) sheet.close(); }); // backdrop
  }

  /* Copy email: the address is always visible; this only saves a step */
  document.querySelectorAll("[data-copy]").forEach((btn) => {
    const status = btn.parentElement.querySelector("[data-copy-status]");
    let timer;
    btn.addEventListener("click", async () => {
      let ok = false;
      try { await navigator.clipboard.writeText(btn.getAttribute("data-copy")); ok = true; } catch (_) {
        const target = btn.parentElement.querySelector(".email-address");
        if (target) { const r = document.createRange(); r.selectNodeContents(target); const s = getSelection(); s.removeAllRanges(); s.addRange(r); }
      }
      if (!ok) return;
      btn.setAttribute("data-copied", "");
      if (status) status.textContent = btn.querySelector(".when-done").textContent.trim();
      clearTimeout(timer);
      timer = setTimeout(() => { btn.removeAttribute("data-copied"); if (status) status.textContent = ""; }, 2200);
    });
  });

  /* Language. Never redirect (Google Search Central). Suggest once, remember the visitor's choice. */
  document.querySelectorAll("[data-lang-switch]").forEach((a) => a.addEventListener("click", () => store.set("nmb-lang", a.getAttribute("hreflang"))));
  const hint = document.querySelector("[data-lang-hint]");
  if (hint) {
    const other = hint.getAttribute("data-lang-hint");
    const chosen = store.get("nmb-lang");
    const prefs = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""]).map((l) => String(l).slice(0, 2).toLowerCase());
    const prefersOther = prefs.indexOf(other) !== -1 && (prefs.indexOf(pageLang) === -1 || prefs.indexOf(other) < prefs.indexOf(pageLang));
    if (!chosen && prefersOther) {
      setTimeout(() => { hint.hidden = false; }, 1200);
      hint.querySelector("[data-dismiss]").addEventListener("click", () => { hint.hidden = true; store.set("nmb-lang", pageLang); });
    }
  }

  /* Current section in the nav (and the current chapter in a case study's chapter bar) */
  const navLinks = Array.from(document.querySelectorAll('.nav-links a[href*="#"], .chapter-nav a'));
  if (navLinks.length && "IntersectionObserver" in window) {
    const map = new Map();
    navLinks.forEach((a) => { const id = a.hash.slice(1); const el = id && document.getElementById(id); if (el) map.set(el, a); });
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        const a = map.get(e.target);
        if (!a) return;
        if (e.isIntersecting) {
          a.setAttribute("aria-current", "true");
          const bar = a.closest(".chapter-nav ol"); // on narrow screens the chapter bar scrolls sideways: keep the current one in view
          if (bar && bar.scrollWidth > bar.clientWidth) bar.scrollTo({ left: a.offsetLeft - 16, behavior: reduceMotion.matches ? "auto" : "smooth" });
        } else a.removeAttribute("aria-current");
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    map.forEach((_, el) => io.observe(el));
  }

  /* 404: a new random GIF for the search word in data-giphy-tag ("cat") rises inside the sun on every visit.
     If the API fails or the hourly limit is reached, the sun simply stays as it is.
     GIPHY's terms require the "Powered by GIPHY" credit. */
  const gifSky = document.querySelector("[data-giphy-key]");
  if (gifSky && gifSky.getAttribute("data-giphy-key")) {
    const key = gifSky.getAttribute("data-giphy-key");
    const tag = gifSky.getAttribute("data-giphy-tag") || "";
    /* Search ranks by relevance (random-by-tag only returns something "related"), so: one random pick
       among the 200 most relevant results for the tag. One API call per visit. */
    const offset = Math.floor(Math.random() * 200);
    fetch(`https://api.giphy.com/v1/gifs/search?api_key=${encodeURIComponent(key)}&q=${encodeURIComponent(tag)}&limit=1&offset=${offset}&rating=g&lang=en`, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject(r.status)))
      .then(({ data }) => {
        const gif = Array.isArray(data) ? data[0] : data;
        const img = gif && gif.images;
        if (!img) return;
        const sun = gifSky.querySelector(".sun");
        let media;
        if (reduceMotion.matches || !img.downsized_small || !img.downsized_small.mp4) {
          media = new Image();
          media.src = (img.fixed_height_still || img.original_still || {}).url;
          media.alt = "";
        } else {
          media = document.createElement("video");
          Object.assign(media, { src: img.downsized_small.mp4, muted: true, loop: true, autoplay: true, playsInline: true });
          media.setAttribute("aria-hidden", "true");
        }
        media.className = "sun-media";
        const ready = () => { gifSky.classList.add("has-gif"); const credit = document.querySelector("[data-giphy-credit]"); if (credit) credit.hidden = false; };
        media.addEventListener(media.tagName === "VIDEO" ? "loadeddata" : "load", ready, { once: true });
        sun.append(media);
      })
      .catch(() => {});
  }

  /* Placeholders: the tessellation only holds an image's place while it loads (or if it fails).
     Once an image has loaded, its frame drops the texture and the tint. */
  document.querySelectorAll(".gallery > figure > img, .project-media > img, .chapter-figure > img, .cover-shot > img").forEach((img) => {
    const mark = () => img.parentElement.setAttribute("data-loaded", "");
    if (img.complete && img.naturalWidth) mark(); else img.addEventListener("load", mark, { once: true });
  });

  /* Interactive charts: ARIA tabs (arrows, Home, End), one view at a time; bars grow when the chart comes into view.
     Without JS every view is shown as a plain table. */
  document.querySelectorAll("[data-chart]").forEach((chart) => {
    const tabs = Array.from(chart.querySelectorAll('[role="tab"]'));
    const panels = tabs.map((tab) => chart.querySelector("#" + tab.getAttribute("aria-controls")));
    chart.querySelectorAll(".bars tbody tr").forEach((tr, i, all) => tr.style.setProperty("--r", Array.prototype.indexOf.call(tr.parentElement.children, tr)));
    const select = (i, focus) => {
      tabs.forEach((tab, j) => { const on = i === j; tab.setAttribute("aria-selected", String(on)); tab.tabIndex = on ? 0 : -1; panels[j].hidden = !on; });
      if (focus) tabs[i].focus();
      if (chart.classList.contains("is-in")) { chart.classList.remove("is-in"); void chart.offsetWidth; chart.classList.add("is-in"); } /* replay the growth */
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => select(i));
      tab.addEventListener("keydown", (e) => {
        const n = tabs.length, k = e.key;
        const to = k === "ArrowRight" ? (i + 1) % n : k === "ArrowLeft" ? (i - 1 + n) % n : k === "Home" ? 0 : k === "End" ? n - 1 : -1;
        if (to >= 0) { e.preventDefault(); select(to, true); }
      });
    });
    chart.classList.add("is-live");
    select(0);
    if (!reduceMotion.matches && "IntersectionObserver" in window) {
      chart.classList.add("is-armed");
      new IntersectionObserver(([e], obs) => { if (e.isIntersecting) { chart.classList.add("is-in"); obs.disconnect(); } }, { threshold: 0.35 }).observe(chart);
    }
  });

  /* Footer logotype: its letters rise from the bottom edge, one after another, when it comes into view */
  const endMark = document.querySelector(".end-mark[data-reveal]");
  if (endMark) {
    if (reduceMotion.matches || !("IntersectionObserver" in window)) endMark.classList.add("is-in");
    else {
      endMark.classList.add("is-armed");
      new IntersectionObserver(([e], obs) => { if (e.isIntersecting) { endMark.classList.add("is-in"); obs.disconnect(); } }, { threshold: 0.6 }).observe(endMark);
    }
  }

  /* Parallax openings: CSS scroll-driven animations do it where supported; elsewhere, the same drift here */
  const drifting = Array.from(document.querySelectorAll(".cover-shot.parallax > img, .cover-shot.parallax > video"));
  if (drifting.length && !reduceMotion.matches && !(window.CSS && CSS.supports("animation-timeline: view()"))) {
    let queued = false;
    const drift = () => {
      queued = false;
      const vh = window.innerHeight;
      drifting.forEach((el) => {
        const r = el.parentElement.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        const progress = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
        const amp = el.tagName === "VIDEO" ? 12 : 15;
        el.style.translate = `0 ${(-amp + 2 * amp * progress).toFixed(2)}%`;
      });
    };
    window.addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(drift); } }, { passive: true });
    drift();
  }

  /* Lottie covers: load the player only when a cover is about to be seen, pause off-screen */
  const covers = Array.from(document.querySelectorAll("[data-lottie]"));
  if (!covers.length || !("IntersectionObserver" in window)) return;
  const LOTTIE_SRC = new URL("vendor/lottie_light-5.12.2.min.js", here).href; // self-hosted (MIT), no CDN
  let player;
  const loadPlayer = () => player || (player = new Promise((resolve, reject) => {
    const s = document.createElement("script");
    s.src = LOTTIE_SRC; s.async = true;
    s.onload = () => (window.lottie ? resolve(window.lottie) : reject());
    s.onerror = reject;
    document.head.append(s);
  }));
  const start = (el) => {
    if (el._anim || el._loading) return;
    el._loading = true;
    loadPlayer().then((lottie) => {
      const stage = document.createElement("div");
      stage.className = "lottie-stage";
      stage.setAttribute("aria-hidden", "true");
      el.prepend(stage);
      const anim = lottie.loadAnimation({
        container: stage, renderer: "svg", loop: true, autoplay: false, path: el.dataset.lottie,
        rendererSettings: { preserveAspectRatio: "xMidYMid slice", progressiveLoad: true }
      });
      el._anim = anim;
      anim.addEventListener("DOMLoaded", () => {
        el.setAttribute("data-ready", "");
        if (reduceMotion.matches) anim.goToAndStop(Math.floor(anim.totalFrames / 2), true);
        else if (el._inView) anim.play();
      });
      anim.addEventListener("data_failed", () => { stage.remove(); el._anim = null; });
    }).catch(() => {});
  };
  const io = new IntersectionObserver((entries) => {
    entries.forEach(({ target: el, isIntersecting }) => {
      el._inView = isIntersecting;
      if (isIntersecting) {
        start(el);
        if (el._anim && el.hasAttribute("data-ready") && !reduceMotion.matches) el._anim.play();
      } else if (el._anim) {
        el._anim.pause();
      }
    });
  }, { rootMargin: "240px 0px" });
  covers.forEach((el) => io.observe(el));
})();

/* Story player (Vende Digital): the three stories play like on Instagram. Tap the left third to go back and the rest
   to go forward, hold (or hover with a mouse) to pause, swipe, arrows and space; the circles jump to a story.
   Plays only while in view; reduced motion starts paused. Without JavaScript the first story stays, with no controls. */
(() => {
  const root = document.querySelector("[data-story]");
  if (!root) return;
  const ig = root.querySelector(".ig"), media = root.querySelector(".ig-media");
  const imgs = [...media.querySelectorAll(":scope > img")], bars = [...root.querySelectorAll(".ig-bars b")];
  const circles = [...root.querySelectorAll(".story-circle")], pauseBtn = root.querySelector(".ig-pause"), live = root.querySelector("[data-live]");
  const DUR = 5000, N = imgs.length, d = root.dataset;
  let i = 0, t = 0, last = 0, user = window.matchMedia("(prefers-reduced-motion: reduce)").matches, hover = false, hold = false, inView = false;
  let x0 = 0, tDown = 0, suppress = false;
  root.querySelectorAll("[hidden]:not(.ig-media > img)").forEach((el) => el.removeAttribute("hidden"));
  imgs.forEach((im) => { im.loading = "eager"; });   // the next story is ready when its turn comes
  const playing = () => !user && !hover && !hold && inView && !document.hidden;
  const render = () => {
    const p = t / DUR;
    imgs.forEach((im, k) => { im.hidden = k !== i; });
    bars.forEach((b, k) => b.style.setProperty("--p", k < i ? 1 : k === i ? p : 0));
    circles.forEach((c, k) => {
      c.classList.toggle("is-active", k === i);
      c.classList.toggle("is-seen", k < i);
      if (k === i) c.style.setProperty("--p", p); else c.style.removeProperty("--p");
      c.setAttribute("aria-current", k === i ? "true" : "false");
    });
  };
  const go = (k, announce) => { i = (k + N) % N; t = 0; render(); if (announce) live.textContent = d.lLive.replace("{n}", i + 1); };
  const setUser = (v) => { user = v; ig.classList.toggle("is-paused", v); pauseBtn.setAttribute("aria-pressed", String(v)); pauseBtn.setAttribute("aria-label", v ? d.lPlay : d.lPause); };
  const tick = (now) => {
    const dt = Math.min(now - last, 100); last = now;
    if (playing()) { t += dt; if (t >= DUR) go(i + 1); else render(); }
    requestAnimationFrame(tick);
  };
  root.querySelectorAll(".ig-tap").forEach((b) => b.addEventListener("click", () => { if (suppress) { suppress = false; return; } go(i + Number(b.dataset.step), true); }));
  circles.forEach((c) => c.addEventListener("click", () => go(Number(c.dataset.go), true)));
  pauseBtn.addEventListener("click", () => setUser(!user));
  media.addEventListener("pointerdown", (e) => { if (e.target.closest(".ig-btn")) return; x0 = e.clientX; tDown = performance.now(); hold = true; });
  window.addEventListener("pointerup", (e) => {
    if (!hold) return;
    hold = false;
    const dx = e.clientX - x0;
    if (Math.abs(dx) > 40) { suppress = true; go(i + (dx < 0 ? 1 : -1), true); }
    else if (performance.now() - tDown > 280) suppress = true;   // a long press only pauses
  });
  window.addEventListener("pointercancel", () => { hold = false; });
  if (window.matchMedia("(hover: hover)").matches) {
    media.addEventListener("pointerenter", () => { hover = true; });
    media.addEventListener("pointerleave", () => { hover = false; hold = false; });
  }
  root.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") { go(i + 1, true); e.preventDefault(); }
    else if (e.key === "ArrowLeft") { go(i - 1, true); e.preventDefault(); }
    else if (e.key === " " && !e.target.closest("button")) { setUser(!user); e.preventDefault(); }
  });
  if ("IntersectionObserver" in window) new IntersectionObserver(([en]) => { if (en.isIntersecting && !inView) last = performance.now(); inView = en.isIntersecting; }, { threshold: 0.45 }).observe(media);
  else inView = true;
  document.addEventListener("visibilitychange", () => { last = performance.now(); });
  setUser(user); render(); last = performance.now(); requestAnimationFrame(tick);
})();

/* Deck Text Randomizer: the app's algorithm, ported from core_logic.py, on a sample slide.
   Each word becomes a word of about the same length from the chosen bank; case and punctuation
   come back from the original; numbers are shuffled or replaced. Without JavaScript the slide
   shows its original text and the controls stay hidden. */
(() => {
  const root = document.querySelector("[data-dtr]");
  if (!root) return;
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  const raw = JSON.parse(root.querySelector("[data-dtr-banks]").textContent);
  const bank = {};
  for (const k of ["lorem", "bacon", "pirate", "painter", "corpo"]) bank[k] = raw[k].split(" ");
  const cliches = new Set(raw.cliches.split(" "));
  const paras = [...root.querySelectorAll("[data-p]")];
  // chart bars follow their (possibly randomized) figures: the tallest one fills the chart
  const bars = [...root.querySelectorAll(".dtr-bars li")];
  const fitBars = () => {
    const v = bars.map((li) => parseFloat(li.querySelector("[data-num]").textContent.replace(",", ".")) || 0);
    const top = Math.max(...v) || 1;
    bars.forEach((li, i) => li.style.setProperty("--v", (v[i] / top).toFixed(3)));
  };
  if (bars.length) new MutationObserver(fitBars).observe(root.querySelector(".dtr-bars"), { subtree: true, childList: true, characterData: true });
  const original = paras.map((p) => p.textContent);
  const controls = root.querySelector("[data-dtr-controls]");
  const modes = [...root.querySelectorAll(".dtr-mode")];
  const opts = Object.fromEntries([...root.querySelectorAll("[data-opt]")].map((b) => [b.dataset.opt, b]));
  const goBtn = root.querySelector("[data-dtr-go]"), resetBtn = root.querySelector("[data-dtr-reset]");
  const titleEl = root.querySelector("[data-dtr-title]"), blurbEl = root.querySelector("[data-dtr-blurb]");
  const live = root.querySelector("[data-dtr-live]"), state = root.querySelector("[data-dtr-state]"), hint = root.querySelector("[data-dtr-hint]");
  const fig = root.querySelector(".dtr-slide"), L = { orig: fig.dataset.lOrig, rand: fig.dataset.lRand };
  const alnum = /[\p{L}\p{N}]/u, digit = /\d/;
  const on = (k) => opts[k] && opts[k].getAttribute("aria-pressed") === "true";
  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  let mode = modes[0].dataset.mode;

  const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const scramble = (w) => { const c = [...w]; if (c.length > 1) { shuffle(c); if (c.join("") === w) shuffle(c); } return c.join(""); };
  const themeWord = (len) => {
    let words = bank[mode];
    if (mode === "lorem" && on("cliche")) words = words.filter((w) => !cliches.has(w));
    const safe = len > 5 ? len - 1 : len;
    let c = words.filter((w) => w.length === safe);
    if (!c.length) c = words.filter((w) => Math.abs(w.length - safe) <= 1);
    if (c.length) return pick(c);
    let w = pick(words);
    while (w.length < safe) w += pick("aeiou");
    return w;
  };
  const isUpper = (w) => w === w.toUpperCase() && w !== w.toLowerCase();
  const isTitle = (w) => /^\P{L}*\p{Lu}/u.test(w) && w.slice(1) === w.slice(1).toLowerCase();
  const toTitle = (w) => w.toLowerCase().replace(/(^|[^\p{L}])(\p{L})/gu, (m, a, b) => a + b.toUpperCase());

  const token = (tk) => {
    if (digit.test(tk)) {
      const n = [...tk].filter((c) => digit.test(c)).length;
      if (on("single") && n === 1) return tk;
      const c = [...tk];
      if (on("nums")) {
        return c.map((ch, i) => {
          if (!digit.test(ch)) return ch;
          if (ch === "0" && c[i + 1] === "." && (i === 0 || !digit.test(c[i - 1]))) return ch;   // keep the 0 in 0.5
          return String(Math.floor(Math.random() * 10));
        }).join("");
      }
      const d = c.filter((ch) => digit.test(ch)), s = shuffle([...d]);
      if (s.length > 1 && s.join("") === d.join("")) shuffle(s);
      let k = 0;
      return c.map((ch) => (digit.test(ch) ? s[k++] : ch)).join("");
    }
    if (!alnum.test(tk)) return tk;
    const m = tk.match(/^([^\p{L}\p{N}]*)(.*?)([^\p{L}\p{N}]*)$/u);
    const word = m[2];
    let out = mode === "scramble" ? scramble(word) : themeWord([...word].length);
    if (isTitle(word) && word.length > 1 || (word.length === 1 && isUpper(word))) out = toTitle(out);
    else if (isUpper(word)) out = out.toUpperCase();
    else out = out.toLowerCase();
    return m[1] + out + m[3];
  };

  const paint = (p, text) => {
    const words = text.split(" ");
    p.textContent = "";
    words.forEach((w, i) => {
      const s = document.createElement("span");
      s.className = "dtr-w";
      s.style.setProperty("--i", Math.min(i, 24));
      s.textContent = w;
      p.append(s, i < words.length - 1 ? " " : "");
    });
    if (!reduce.matches) { p.classList.remove("is-swapping"); void p.offsetWidth; p.classList.add("is-swapping"); }
  };

  const run = () => {
    paras.forEach((p, i) => {
      const words = original[i].split(" ").map((w, j) => {
        let out = w ? token(w) : w;
        if (on("caps") && j === 0 && out && /\p{L}/u.test(out[0])) out = out[0].toUpperCase() + out.slice(1);
        return out;
      });
      paint(p, words.join(" "));
    });
    root.classList.add("is-random");
    resetBtn.setAttribute("aria-pressed", "false");
    state.textContent = L.rand + " · ";
    const strong = document.createElement("b"); strong.textContent = titleEl.textContent; state.append(strong);
    hint.hidden = true;
    live.textContent = state.textContent;
  };
  const reset = () => {
    paras.forEach((p, i) => paint(p, original[i]));
    root.classList.remove("is-random");
    resetBtn.setAttribute("aria-pressed", "true");
    state.textContent = L.orig;
    live.textContent = L.orig;
  };
  const select = (b, focus) => {
    modes.forEach((m) => { const sel = m === b; m.setAttribute("aria-checked", sel); m.tabIndex = sel ? 0 : -1; });
    mode = b.dataset.mode;
    titleEl.textContent = b.dataset.title;
    blurbEl.textContent = b.dataset.blurb;
    goBtn.textContent = b.dataset.btn;
    root.querySelectorAll("[data-lorem-only]").forEach((o) => { o.disabled = mode !== "lorem"; });
    if (focus) b.focus();
    run();
  };

  modes.forEach((b, i) => {
    b.addEventListener("click", () => select(b));
    b.addEventListener("keydown", (e) => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (d) { e.preventDefault(); select(modes[(i + d + modes.length) % modes.length], true); }
      else if (e.key === "Home" || e.key === "End") { e.preventDefault(); select(modes[e.key === "Home" ? 0 : modes.length - 1], true); }
    });
  });
  Object.values(opts).forEach((b) => b.addEventListener("click", () => {
    b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true");
    if (root.classList.contains("is-random")) run();
  }));
  goBtn.addEventListener("click", run);
  resetBtn.addEventListener("click", reset);
  resetBtn.setAttribute("aria-pressed", "true");
  root.querySelectorAll("[data-lorem-only]").forEach((o) => { o.disabled = mode !== "lorem"; });
  hint.hidden = false;
  controls.hidden = false;
})();

/* Deck Text Randomizer: the app filmed part by part, in a frame. The camera eases between six shots; the part
   in focus stays sharp and the rest blurs by its distance from it. It plays the five close-ups once when the
   frame comes into view (only while in view), then rests on the whole app; the step list moves it by hand.
   Reduced motion: no tour and no tween, the steps cut straight to each shot. */
(() => {
  const film = document.querySelector("[data-film]");
  if (!film) return;
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const frame = film.querySelector(".film-frame"), cam = film.querySelector(".film-cam");
  const layers = Object.fromEntries([...film.querySelectorAll(".fl")].map((l) => [l.dataset.l, l]));
  // each step becomes a button that moves the camera (without JS it stays a plain list)
  const chips = [...film.querySelectorAll("[data-film-steps] li")].map((li) => {
    const b = document.createElement("button");
    b.type = "button"; b.className = "film-step"; b.setAttribute("aria-pressed", "false");
    b.append(...li.childNodes); li.append(b);
    return b;
  });
  const SHOTS = [
    { y: 451, z: 1, ry: -22, rx: 6 }, { y: 128, z: 2.5, ry: -30, rx: 9 }, { y: 239, z: 3.1, ry: -18, rx: 4 },
    { y: 440, z: 2.1, ry: -24, rx: 7 }, { y: 680, z: 2.7, ry: -20, rx: -4 }, { y: 841, z: 3.2, ry: -30, rx: -7 },
  ];
  const CENTER = { bar: 14, drop: 128, modes: 239, preview: 440, tiles: 670, chart: 747, run: 841 };
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const io = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  let pose = { ...SHOTS[0] }, from = pose, to = pose, t0 = 0, dur = 1100, raf = 0, shot = 0, timer = 0, toured = false, inView = false;

  const render = (p) => {
    const fit = frame.clientHeight * 0.88 / 902;
    const z = p.z, fy = p.y;
    cam.style.transform = `translate(-50%, -50%) scale(${fit}) translateZ(${(z - 1) * 430}px) rotateY(${p.ry}deg) rotateX(${p.rx}deg) translateY(${(451 - fy) * Math.min(1, (z - 1) * 1.2)}px)`;
    const depth = clamp((z - 1) / 2);
    for (const [key, el] of Object.entries(layers)) {
      const blur = key === "body" ? depth * 1.2 : (Math.abs(CENTER[key] - fy) / 902) * 28 * depth;
      el.style.filter = blur > 0.05 ? `blur(${blur.toFixed(2)}px)` : "";
    }
  };
  const step = (now) => {
    const k = io(clamp((now - t0) / dur));
    pose = Object.fromEntries(Object.keys(to).map((key) => [key, from[key] + (to[key] - from[key]) * k]));
    render(pose);
    raf = k < 1 ? requestAnimationFrame(step) : 0;
  };
  const go = (n) => {
    shot = n;
    chips.forEach((c, j) => c.setAttribute("aria-pressed", j + 1 === n));
    from = { ...pose }; to = SHOTS[n]; t0 = performance.now();
    cancelAnimationFrame(raf);
    if (reduce) { pose = { ...to }; render(pose); } else raf = requestAnimationFrame(step);
  };
  const stopTour = () => { clearTimeout(timer); timer = 0; };
  const tour = (n) => {
    if (!inView) return;
    go(n);
    timer = setTimeout(() => (n < SHOTS.length - 1 ? tour(n + 1) : (go(0), (toured = true), (timer = 0))), n ? 2300 : 900);
  };
  chips.forEach((c, j) => c.addEventListener("click", () => { stopTour(); toured = true; go(shot === j + 1 ? 0 : j + 1); }));
  if ("IntersectionObserver" in window) new IntersectionObserver(([en]) => {
    inView = en.isIntersecting;
    if (!inView) stopTour();
    else if (!toured && !reduce && !timer) timer = setTimeout(() => tour(1), 500);
  }, { threshold: 0.6 }).observe(frame);
  addEventListener("resize", () => render(pose));
  render(pose);
})();
