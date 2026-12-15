// Tour template for a desktop board (from the HR video). Replace BOARD with the board built by kit/mk.js.
view('desk', {});
dev('desk', { view: 'desk', src: '../BOARD.html', w: 1440, h: 810, x: 0, y: 0, s: 1 });
const _scene = scene; scene = (id, o, fn) => _scene(id, Object.assign({ lead: .3, tail: .4 }, o), fn);
const set = (id, st) => A.fn(() => D(id).APP.setState(st));
const W = (S, w, f, n) => { try { return S.w(w, n || 0); } catch (e) { console.warn('anchor', w, e.message); return S.dur * f; } };
const tap = (id, txt, sel, o) => A.click(() => T(id, txt, sel), Object.assign({ move: .4 }, o || {}));
const mv = (id, txt, sel) => A.move(() => T(id, txt, sel));
const sv = (g, dur = .45) => {
  let sc, s0, s1, t0;
  return {
    start(t) {
      t0 = t; s1 = null; const el = g(); if (!el) return;
      const w = el.ownerDocument.defaultView; sc = el.parentElement;
      while (sc && !(sc.scrollHeight > sc.clientHeight + 4 && /auto|scroll/.test(w.getComputedStyle(sc).overflowY))) sc = sc.parentElement;
      sc = sc || el.ownerDocument.scrollingElement;
      const r = el.getBoundingClientRect(), top = sc === el.ownerDocument.scrollingElement ? 0 : sc.getBoundingClientRect().top;
      s0 = sc.scrollTop; s1 = Math.max(0, Math.min(sc.scrollHeight - sc.clientHeight, s0 + r.top - top - (sc.clientHeight - r.height) / 2));
    },
    update(t) { if (s1 == null) return true; const u = Math.min(1, (t - t0) / dur), e = u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; sc.scrollTop = s0 + (s1 - s0) * e; return u >= 1; }
  };
};
const fade = (id, to, dur = .6) => { let t0, a0; return { start(t) { t0 = t; a0 = +(D(id).frameElement.parentElement.style.opacity || 1); }, update(t) { const u = Math.min(1, (t - t0) / dur); D(id).frameElement.parentElement.style.opacity = a0 + (to - a0) * u; return u >= 1; } }; };
const toTop = () => A.scroll(() => D('desk').document.scrollingElement, 0, { dur: .4 });
const dAll = sel => [...D('desk').document.querySelectorAll(sel)].filter(e => e.getClientRects().length);
const nth = (sel, txt, i) => () => dAll(sel).filter(b => b.textContent.trim().replace(/\s+/g, ' ') === txt)[i];
// sets a form control the way a person would, so the board's onChange sees it
const val = (sel, v) => A.fn(() => { const el = Q('desk', sel); if (!el) return; const P = Object.getPrototypeOf(el), d = Object.getOwnPropertyDescriptor(P, 'value'); d.set.call(el, v); el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); });
const snv = () => Q('desk', 'nav.snv');
const dnav = (S, t, txt) => {
  S.at(Math.max(0, t - .6), A.fn(() => D('desk').APP.setState({ nt: false, dr: null, toast: '', cvS: {} })));
  S.at(t - .5, A.scroll(snv, () => T('desk', txt, 'nav.snv button'), { off: 300, dur: .5 }));
  S.at(t, tap('desk', txt, 'nav.snv button', { move: .4 }));
  S.at(t + .1, toTop());
};
const dtap = (S, t, txt, sel, o) => { S.at(t - .5, sv(() => T('desk', txt, sel))); S.at(t, tap('desk', txt, sel, o)); };
const dmv = (S, t, txt, sel) => { S.at(t - .5, sv(() => T('desk', txt, sel))); S.at(t, mv('desk', txt, sel)); };
const typ = (S, t, sel, txt, cps) => S.at(t, A.type(() => Q('desk', sel), txt, { cps: cps || 20, move: .3 }));
const pick = (sel, i) => A.fn(() => { const el = Q('desk', sel); if (!el) return; el.selectedIndex = Math.min(i, el.options.length - 1); el.dispatchEvent(new Event('change', { bubbles: true })); });
const dr = 'aside.drw';
const optPick = () => A.fn(() => { const o = Q('desk', '[role=option]'); if (o) o.dispatchEvent(new MouseEvent('mousedown', { bubbles: true, cancelable: true })); });
const shut = () => A.fn(() => D('desk').APP.setState({ dr: null, toast: '' }));
const day = (txt, sc) => () => [...D('desk').document.querySelectorAll((sc || 'main') + ' .cvd')].find(b => (b.getAttribute('aria-label') || '').startsWith(txt));
const tab = (txt, o) => tap('desk', txt, 'main [role=tab]', Object.assign({ move: .3 }, o || {}));
const listV = () => A.click(() => [...D('desk').document.querySelectorAll('main .cvs button')].find(b => b.textContent.trim() === 'قائمة' && b.getClientRects().length), { move: .3 });
const selV = (sel, v) => A.fn(() => { const el = Q('desk', sel); if (!el) return; el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); });

// ---------- scenes: one per script.txt line, same id. Anchor every action to a spoken word with W(S, word, fallbackFraction).
scene('intro', { overlay: 'intro', view: 'desk', lead: .8, tail: .6 }, S => {
  document.querySelectorAll('.card[data-kind=intro] .chip').forEach(c => { c.dataset.t = W(S, c.dataset.w, .5) - .1; });
});
scene('home', { view: 'desk', tag: 'الرئيسية', tagEn: 'Home', n: 1 }, S => {
  dnav(S, .4, 'الرئيسية');
  S.at(W(S, 'مؤشرات', .3) - .5, A.cam(() => Q('desk', 'main'), { max: 1.3 }));
  S.at(S.dur - .8, A.cam('full'));
});
scene('outro', { overlay: 'outro', view: 'desk', lead: .9, tail: 1.4 });

window.__isReady = function () {
  for (const id of ['desk']) { const w = D(id); if (!w || !w.APP || !w.document.fonts || w.document.fonts.status !== 'loaded') return false; }
  if (!window.__inited) { window.__inited = true; __build(); __introCues(); }
  return document.fonts.status === 'loaded';
};
