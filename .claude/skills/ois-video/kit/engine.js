// O.I.S tour engine: views + devices, scenes timed to the narration, camera, cursor, captions, chapter tags,
// intro/outro cards, and CSS/Web animations driven by the virtual time t (so every frame is reproducible).
(function () {
  const W = 1440, H = 810;
  const get = u => { const x = new XMLHttpRequest(); x.open('GET', u, false); x.send(); return x.responseText; };
  const SEG = JSON.parse(get('segments.json'));
  const ease = u => u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
  const back = u => { const c = 1.70158, c3 = c + 1; return 1 + c3 * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, u) => a + (b - a) * u;
  const $ = (h) => { const d = document.createElement('div'); d.innerHTML = h.trim(); return d.firstChild; };
  const norm = s => String(s).replace(/[ً-ْـ]/g, '').replace(/[أإآ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/[^\p{L}\p{N}]/gu, '').toLowerCase();

  const views = {}, devs = {}, scenes = [], cues = [];
  let T = 0;
  const cue = (t, k, v) => cues.push({ t: +t.toFixed(3), k, v: v == null ? 1 : v });
  window.__cues = cues;

  window.view = function (id, o) {
    const el = $(`<div class="view"><div class="vcam"></div></div>`);
    document.getElementById('views').appendChild(el);
    if (o.title) el.appendChild($(`<div class="vtitle" style="${o.titleStyle || ''}"><div class="k"><i></i>${o.kicker || ''}</div><h2>${o.title}</h2><p>${o.sub || ''}</p></div>`));
    views[id] = Object.assign({ id, el, vcam: el.firstChild, cam: { tx: 0, ty: 0, z: 1 }, region: { x: 0, y: 0, w: W, h: 690 }, touch: false }, o);
  };
  window.dev = function (id, o) {
    const v = views[o.view];
    const el = $(`<div class="dev ${o.shadow ? 'shadow' : ''}" style="left:${o.x}px;top:${o.y}px;transform:scale(${o.s})"><iframe src="${o.src}" width="${o.w}" height="${o.h}" scrolling="no"></iframe></div>`);
    v.vcam.appendChild(el);
    devs[id] = Object.assign({ id, el, ifr: el.firstChild }, o);
  };
  window.D = id => devs[id].ifr.contentWindow;           // board window (APP, document)
  window.Q = (id, sel) => devs[id].ifr.contentDocument.querySelector(sel);
  // find a clickable element in a board by its visible text or aria-label (exact first, then contains)
  window.T = (id, txt, sel) => {
    const d = devs[id].ifr.contentDocument, n = norm(txt);
    const els = [...d.querySelectorAll(sel || 'button,a,[role=button],[role=tab],label')].filter(e => e.getClientRects().length);
    const name = e => norm(e.getAttribute('aria-label') || e.textContent);
    return els.find(e => name(e) === n) || els.find(e => name(e).includes(n)) || null;
  };

  // element → stage rect (camera at identity)
  function rectOf(el) {
    while (typeof el === "function") el = el();
    if (!el) return null;
    if (el.x != null && el.w != null) return el;
    const d = Object.values(devs).find(d => d.ifr.contentDocument === el.ownerDocument);
    const r = el.getBoundingClientRect();
    return { x: d.x + r.left * d.s, y: d.y + r.top * d.s, w: r.width * d.s, h: r.height * d.s, view: d.view };
  }
  const many = (...gs) => () => { const rs = gs.map(g => rectOf(g())).filter(Boolean); const x = Math.min(...rs.map(r => r.x)), y = Math.min(...rs.map(r => r.y)); return { x, y, w: Math.max(...rs.map(r => r.x + r.w)) - x, h: Math.max(...rs.map(r => r.y + r.h)) - y }; };
  window.many = many;

  let cur = null;                       // current view id
  const cursor = { x: W * .62, y: H * .55, vis: 0, touch: false };
  const toScreen = (p, v) => { const c = (v || views[cur]).cam; return { x: c.tx + c.z * p.x, y: c.ty + c.z * p.y }; };
  const center = r => ({ x: r.x + r.w / 2, y: r.y + r.h / 2 });

  // ---- actions: {start(t), update(t) -> done?}
  const A = window.A = {
    cam(target, o = {}) {
      let from, to, t0;
      const dur = o.dur ?? .9;
      return {
        start(t) {
          const v = views[cur]; from = Object.assign({}, v.cam); t0 = t;
          if (target === 'full') { to = { tx: 0, ty: 0, z: 1 }; return; }
          const r = rectOf(typeof target === 'function' ? target() : target), F = o.region || v.region, pad = o.pad ?? 28;
          if (!r) { to = from; return; }
          let z = clamp(Math.min(F.w / (r.w + 2 * pad), F.h / (r.h + 2 * pad)), 1, o.max ?? 1.75);
          let tx = F.x + F.w / 2 - z * (r.x + r.w / 2), ty = F.y + F.h / 2 - z * (r.y + r.h / 2);
          tx = clamp(tx, W - W * z, 0); ty = clamp(ty, H - H * z, 0);
          to = { tx, ty, z };
        },
        update(t) {
          const u = clamp((t - t0) / dur, 0, 1), e = ease(u), c = views[cur].cam;
          c.tx = lerp(from.tx, to.tx, e); c.ty = lerp(from.ty, to.ty, e); c.z = lerp(from.z, to.z, e);
          return u >= 1;
        }
      };
    },
    move(g, dur = .45) {
      let from, t0;
      return {
        start(t) { from = { x: cursor.x, y: cursor.y }; t0 = t; cursor.vis = 1; cursor.hideAt = null; },
        update(t) {
          const u = clamp((t - t0) / dur, 0, 1), e = ease(u), r = rectOf(g());
          if (r) { const p = toScreen(center(r), views[r.view] || null); cursor.x = lerp(from.x, p.x, e); cursor.y = lerp(from.y, p.y, e); }
          return u >= 1;
        }
      };
    },
    click(g, o = {}) {
      const mv = A.move(g, o.move ?? .45); let t0, done = false;
      return {
        start(t) { t0 = t; mv.start(t); if (o.whoosh) cue(t, 'whoosh', .6); },
        update(t) {
          const arrived = mv.update(t);
          if (arrived && !done) {
            done = true; ripple(t); cue(t, 'click'); cursor.hideAt = t + .45;
            if (o.pop) cue(t + .05, 'pop', .7);
            const el = g();
            if (el) { if (o.value != null) { el.value = o.value; el.dispatchEvent(new Event('change', { bubbles: true })); } else el.click(); }
          }
          return done;
        }
      };
    },
    type(g, text, o = {}) {
      const cps = o.cps ?? 14, mv = A.move(g, o.move ?? .35); let t0, n = -1, arrived = false, ta;
      return {
        start(t) { t0 = t; mv.start(t); },
        update(t) {
          if (!arrived) { arrived = mv.update(t); if (arrived) { ta = t; ripple(t); cue(t, 'click', .6); } return false; }
          const k = Math.min(text.length, Math.floor((t - ta) * cps) + 1);
          if (k !== n) {
            n = k; const el = g(); cue(t, 'tick', .35);
            if (el) { const set = Object.getOwnPropertyDescriptor(el.constructor.prototype, 'value').set; set.call(el, text.slice(0, k)); el.dispatchEvent(new Event('input', { bubbles: true })); }
          }
          return k >= text.length;
        }
      };
    },
    scroll(g, to, o = {}) {           // g: () => scroller element; to: px or () => element (scrolled to top + off)
      const dur = o.dur ?? .9; let s0, s1, t0;
      return {
        start(t) {
          const el = g(); t0 = t; s0 = el.scrollTop;
          if (typeof to === 'function') { const e = to(); s1 = e ? s0 + e.getBoundingClientRect().top - el.getBoundingClientRect().top - (o.off ?? 20) : s0; if (!e) console.warn('scroll target missing'); }
          else s1 = to;
          s1 = clamp(s1, 0, el.scrollHeight - el.clientHeight);
          if (Math.abs(s1 - s0) > 40) cue(t, 'whoosh', .25);
        },
        update(t) { const u = clamp((t - t0) / dur, 0, 1); g().scrollTop = lerp(s0, s1, ease(u)); return u >= 1; }
      };
    },
    hide() { return { start() { cursor.vis = 0; }, update() { return true; } }; },
    fn(f, k) { return { start(t) { f(); if (k) cue(t, k); }, update() { return true; } }; },
  };
  const rips = [];
  function ripple(t) { const p = { x: cursor.x, y: cursor.y, t }; rips.push(p); }

  // ---- scenes
  window.scene = function (id, o, fn) {
    const seg = SEG[id];
    const lead = o.lead ?? .5, tail = o.tail ?? .7;
    const sc = { id, o, start: T, lead, seg, acts: [], dur: o.dur ?? (lead + (seg ? seg.dur : 0) + tail) };
    const S = {
      dur: sc.dur,
      at(t, a) { sc.acts.push({ at: sc.start + t, a }); },
      w(word, n = 0) {
        const k = norm(word), ws = seg.words;
        let c = 0;
        for (const x of ws) if (norm(x.w) === k || norm(x.w).includes(k)) { if (c++ === n) return lead + x.s; }
        throw new Error(`word "${word}" #${n} not in ${id}`);
      },
    };
    if (fn) fn(S);
    scenes.push(sc); T += sc.dur;
  };

  // ---- captions: script tokens aligned to the TTS word boundaries
  function lines(sc) {
    if (!sc.seg) return [];
    const toks = sc.seg.text.split(/\s+/).filter(Boolean), ws = sc.seg.words; let wi = 0;
    const out = toks.map(tok => {
      const n = norm(tok); let acc = '', s = null, e = null;
      while (wi < ws.length && acc.length < n.length) { const w = ws[wi++]; acc += norm(w.w); if (s == null) s = w.s; e = w.e; }
      if (s == null) { const last = ws[ws.length - 1]; s = e = last ? last.e : 0; }
      return { tok, s: sc.start + sc.lead + s, e: sc.start + sc.lead + e };
    });
    const L = []; let cur = [];
    out.forEach((w, i) => {
      cur.push(w);
      const brk = /[،.:؛,!؟?]$/.test(w.tok);
      if (cur.length >= 8 || (brk && cur.length >= 3) || i === out.length - 1) { L.push(cur); cur = []; }
    });
    return L;
  }

  // ---- build + per-frame
  let allLines = [], acts = [], intro, outro, tagEl, capEl, curEl, touchEl, blackEl, ripBox;
  window.__build = function () {
    allLines = scenes.flatMap(lines);
    acts = scenes.flatMap(s => s.acts).sort((a, b) => a.at - b.at).map(x => Object.assign(x, { st: 0 }));
    tagEl = document.getElementById('tag'); capEl = document.getElementById('cap'); curEl = document.getElementById('cur');
    touchEl = document.getElementById('touch'); blackEl = document.getElementById('black'); ripBox = document.getElementById('rips');
    window.__dur = T;
    window.__plan = { dur: T, scenes: scenes.map(s => ({ id: s.id, start: s.start, voice: s.seg ? s.start + s.lead : null, vdur: s.seg ? s.seg.dur : 0 })), cues };
  };
  const sceneAt = t => scenes.find(s => t >= s.start && t < s.start + s.dur) || scenes[scenes.length - 1];

  function cards(t, sc) {
    for (const el of document.querySelectorAll('.card')) {
      const kind = el.dataset.kind, s = scenes.find(x => x.o.overlay === kind);
      if (!s || t < s.start - .01 || t > s.start + s.dur + .01) { el.style.opacity = 0; continue; }
      const u = t - s.start, end = s.dur;
      const inA = kind === 'intro' ? 1 : clamp(u / .7, 0, 1);
      const outA = kind === 'intro' ? clamp((end - u) / .7, 0, 1) : 1;
      el.style.opacity = Math.min(inA, outA);
      const cr = el.querySelector('.crest'), pu = clamp((u - .2) / .7, 0, 1);
      cr.style.opacity = clamp(pu * 2, 0, 1);
      cr.style.transform = `scale(${lerp(.55, 1, back(pu))}) rotate(${lerp(-10, 0, ease(pu))}deg)`;
      const h = el.querySelector('h1'), nm = el.querySelector('.nm'), sb = el.querySelector('.sb');
      const hu = ease(clamp((u - .8) / .6, 0, 1)); h.style.opacity = hu; h.style.transform = `translateY(${(1 - hu) * 24}px)`;
      const nu = ease(clamp((u - 1) / .6, 0, 1)); nm.style.opacity = nu; nm.style.transform = `translateY(${(1 - nu) * 18}px)`;
      el.querySelector('.ln').style.width = 260 * ease(clamp((u - 1.1) / .9, 0, 1)) + 'px';
      sb.style.opacity = ease(clamp((u - 1.7) / .6, 0, 1));
      el.querySelectorAll('.chip').forEach(c => {
        const cu = clamp((t - (+c.dataset.t)) / .45, 0, 1);
        c.style.opacity = cu; c.style.transform = `translateY(${(1 - back(cu)) * 16}px) scale(${lerp(.85, 1, back(cu))})`;
      });
      const f = el.querySelector('.fade'); if (f) f.style.opacity = kind === 'outro' ? clamp((u - (end - .8)) / .7, 0, 1) : 0;
    }
  }

  let lastView = null, vStart = 0, prevView = null;
  window.__frame = function (t) {
    window.scrollTo(0, 0); document.scrollingElement.scrollLeft = 0; document.getElementById('views').scrollLeft = 0;
    const sc = sceneAt(t);
    // views: crossfade on change
    const vid = sc.o.view;
    if (vid !== lastView) { prevView = lastView; lastView = vid; vStart = t; if (vid) { views[vid].cam = Object.assign({}, sc.o.cam0 || { tx: 0, ty: 0, z: 1 }); } if (prevView) cue(t, 'whoosh', .8); cursor.vis = 0; }
    cur = vid;
    const vu = ease(clamp((t - vStart) / .7, 0, 1));
    for (const v of Object.values(views)) {
      let a = 0, sc2 = 1;
      if (v.id === cur) { a = vu; sc2 = lerp(1.035, 1, vu); }
      else if (v.id === prevView && vu < 1) { a = 1 - vu; sc2 = lerp(1, .97, vu); }
      v.el.style.opacity = a; v.el.style.visibility = a > 0 ? 'visible' : 'hidden';
      v.el.style.transform = `scale(${sc2})`; v.el.style.transformOrigin = '50% 50%';
    }
    // actions
    for (const x of acts) {
      if (x.st === 2 || t < x.at) continue;
      if (x.st === 0) { x.st = 1; x.a.start(x.at); }
      if (x.a.update(t)) x.st = 2;
    }
    for (const v of Object.values(views)) v.vcam.style.transform = `translate(${v.cam.tx}px,${v.cam.ty}px) scale(${v.cam.z})`;
    // cursor
    const touch = cur && views[cur].touch;
    if (touch && cursor.hideAt != null && t >= cursor.hideAt) cursor.vis = 0;
    const ca = cursor.vis && sc.o.overlay !== 'intro' && sc.o.overlay !== 'outro' ? 1 : 0;
    curEl.style.opacity = touch ? 0 : ca; touchEl.style.opacity = touch ? ca * .9 : 0;
    curEl.style.transform = `translate(${cursor.x - 4}px,${cursor.y - 2}px)`;
    touchEl.style.left = cursor.x + 'px'; touchEl.style.top = cursor.y + 'px';
    ripBox.innerHTML = '';
    for (const r of rips) { const u = (t - r.t) / .55; if (u < 0 || u > 1) continue; const d = document.createElement('div'); d.className = 'rip'; d.style.left = r.x + 'px'; d.style.top = r.y + 'px'; d.style.opacity = 1 - u; d.style.transform = `scale(${1 + u * 2.6})`; ripBox.appendChild(d); }
    // chapter tag
    const tu = t - sc.start - .35;
    if (sc.o.tag && tu > 0 && tu < 3.6) {
      const a = Math.min(ease(clamp(tu / .45, 0, 1)), ease(clamp((3.6 - tu) / .45, 0, 1)));
      tagEl.style.opacity = a; tagEl.style.transform = `translateX(${(1 - a) * 40}px)`;
      tagEl.querySelector('b').textContent = sc.o.n; tagEl.querySelector('span').firstChild.nodeValue = sc.o.tag;
      tagEl.querySelector('small').textContent = sc.o.tagEn || '';
    } else tagEl.style.opacity = 0;
    // captions
    const L = allLines.find((l, i) => {
      const nx = allLines[i + 1], end = Math.min(l[l.length - 1].e + .9, nx ? nx[0].s - .15 : Infinity);
      return t >= l[0].s - .15 && t < end;
    });
    const side = cur && views[cur].sideCaps;
    capEl.className = side ? 'side' : '';
    if (L && !sc.o.overlay) {
      capEl.style.opacity = 1;
      capEl.innerHTML = L.map(w => `<span class="${t >= w.e ? 'on' : t >= w.s ? 'now' : ''}">${w.tok}</span>`).join(' ');
    } else capEl.style.opacity = 0;
    cards(t, sc);
    // animations inside the stage and every board follow t
    const docs = [document, ...Object.values(devs).map(d => d.ifr.contentDocument).filter(Boolean)];
    for (const d of docs) for (const a of d.getAnimations()) {
      if (a.__t0 == null) { a.__t0 = t * 1000 - (a.currentTime || 0); a.pause(); }
      a.currentTime = t * 1000 - a.__t0;
    }
  };
  // intro cue schedule (sounds) — called after build
  window.__introCues = function () {
    for (const s of scenes) if (s.o.overlay) { cue(s.start + .15, 'whoosh', .7); cue(s.start + .75, 'impact'); cue(s.start + 1.5, 'shimmer', .6); }
    document.querySelectorAll('.chip').forEach(c => cue(+c.dataset.t, 'pop', .6));
  };
  window.__ready = false;
})();
// element holding a text (smallest), optionally climbed to the closest(sel) ancestor
window.X = function (id, txt, sel) {
  const d = D(id).document, w = d.createTreeWalker(d.getElementById('root') || d.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) if (n.data.includes(txt) && n.parentElement.getClientRects().length) { const e = n.parentElement; return sel ? (e.closest(sel) || e) : e; }
  return null;
};
