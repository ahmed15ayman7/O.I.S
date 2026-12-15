---
name: ois-video
description: Make an O.I.S. narrated tour video of a role's boards (desktop, phone, tablet) from the canvas prototype boards: Egyptian Arabic script, voice (Edge TTS or an ElevenLabs take), scenes timed to the spoken words, camera, cursor, captions, intro/outro, music, mp4. Use when asked for a role video, tour video, walkthrough video, or to re-voice or fix one in video/.
---

# O.I.S. tour videos

Output: `video/OIS-NN-<role>.mp4` (1920×1080, 30 fps, −16 LUFS) + `video/OIS-NN-<role>.md` (duration + script)
+ `video/OIS-NN-<role>-script.md` (the paste-ready ElevenLabs text). Existing videos 01–10 are the reference.

How it works: each board (`project/X.dc.html` from the canvas artifact) is turned into a local page, loaded in
iframes on a 1440×810 stage. `tour.js` lists scenes, one per narration line; every action (camera, click, type,
scroll) is anchored to a spoken word using the voice's word timings. Playwright steps a virtual clock frame by
frame, so every frame is exact; ffmpeg encodes; numpy mixes voice + UI sounds + a ducked music bed.

## Files

- `kit/`: copy to a work dir once. `engine.js` (stage, scenes, actions, captions, cards), `driver.js` (renderer),
  `mk.js` (board → local page), `stage.css`, `tokens.css`, `tajawal.css`, `fonts/`, `crest.png`, `_blob/` (the logo boards load).
- `template/`: `stage.html` (intro/outro cards, chapter tag, captions, cursor), `tour.js` (desktop helpers + sample scenes).
- `tools/` (run from the work dir): `tts.py`, `tr.py`, `split.py`, `asr.py`, `mkstage.py`, `render.sh`,
  `audio.py` (called by render.sh), `sheet.py`, `mkmd.py`.

Needs: node + Playwright (preinstalled), ffmpeg, python `edge-tts numpy pillow faster-whisper`.

## Steps

```bash
S=/home/user/O.I.S/.claude/skills/ois-video; WK=<scratchpad>/vid; mkdir -p $WK && cp -r --update=none $S/kit/. $WK/ && cd $WK
```

1. **Boards.** Read each board from the canvas artifact (`read_file` path `project/X.dc.html`, slug in
   `project/canvas.json` notes or ask), save it, then `node mk.js X.dc.html X.html`. This is a local preview,
   not the real viewer. Read the board's sections, buttons and drawers: the script can only show what exists.
2. **Script** `<p>/script.txt`: one line per scene, `id|text`. Ids: `intro`, then one per page or action
   (`d_login`, `home`, `att_fix`…), `outro`. Rules:
   - Egyptian colloquial («بيدوس»، «النهارده»), short clauses, one idea per clause, commas for breath.
   - Say only what the scene shows, in the order the cursor does it. Every page of the board gets a scene.
   - Match the persona's gender in verbs; otherwise use neutral wording.
   - A few diacritics only where the voice mispronounces (`التابْلِت`، `بِيِكْتِب`); captions drop them.
   - English UI words in Arabic letters as people say them, or the English word if the UI shows it.
3. **Voice**, one of:
   - Edge TTS (default, free): `VOICE=ar-EG-ShakirNeural RATE=+6% python3 $S/tools/tts.py <p>` writes
     `<p>/audio/<id>.mp3` + `segments.json` (word timings). Unchanged lines are kept.
   - ElevenLabs (the user generates it; never ask for their key): write `video/OIS-NN-<role>-script.md`
     like `OIS-10-hr-script.md` (settings in `video/ElevenLabs-prompts.md`, voice «Sattar», one take, blank
     line between scenes, scene list in order). When the mp3 arrives: put it at `el/<take>.mp3`,
     `python3 $S/tools/tr.py <take>`, then `python3 $S/tools/split.py <p> <take>:intro` (several takes:
     `a:intro b:t_intro`, each with the first scene id it holds).
4. **Check the voice:** `python3 $S/tools/asr.py <p>` (Whisper). MEAN should be ≥ 0.9; read each DIFF and
   fix the line (diacritics, wording) or ask for a re-take of that scene only (`<take>__<id>.mp3`).
5. **Stage:** `python3 $S/tools/mkstage.py <p> "جولة ... · Full ... tour" "<role AR> · <role EN>" "chip:word|..."`
   (chips pop in when the intro says `word`, written as the voice text normalised: no hamza/ta marbuta).
6. **Tour:** copy `template/tour.js` to `<p>/`, set the board(s), write one `scene()` per script line.
7. **Look before rendering:** `python3 -m http.server 8765 --bind 127.0.0.1 &` then
   `node driver.js <p> stills all` and `python3 $S/tools/sheet.py <p>`; open `<p>/shots/sheet_*.png` and check
   every scene: right page, cursor on the thing being said, nothing cut off, no empty states by mistake.
   Fix, repeat. `node driver.js <p> stills 12.5,40` shoots exact seconds.
8. **Render:** `bash $S/tools/render.sh <p> OIS-NN-<role> 4` (4 parallel parts) → `video/OIS-NN-<role>.mp4`.
   Then `python3 $S/tools/mkmd.py <p> OIS-NN-<role> "<title>" "<note>"`. Grab 3–4 frames with ffmpeg and look.
   Commit only when the user asks (videos are large).

## tour.js API (engine.js)

- `view(id, {touch, sideCaps, region, title, kicker, sub})`: a camera space. `touch: true` = finger dot
  instead of a cursor (phone/tablet). `sideCaps` puts captions beside a phone.
- `dev(id, {view, src: '../X.html', w, h, x, y, s, shadow})`: a board iframe. Desktop `w 1440 h 810 s 1`;
  phone `w 457 h 916 x 150 y 22 s .84` in a view with `region {x:0,y:0,w:760,h:810}`; tablet `w 1260 h 900 x 241 y 16 s .76`.
- `scene(id, {view, tag, tagEn, n, overlay:'intro'|'outro', lead, tail, cam0}, S => …)`: duration = lead + voice + tail.
  `tag/tagEn/n` show the chapter label; use them on the first scene of each page.
- `S.at(t, action)`, `S.w(word, nth)` = time of a spoken word in the scene (template `W(S, word, fallback)`
  warns instead of failing: grep render logs for `anchor`). `S.dur`.
- Actions `A.cam(el|rect|'full', {max, pad, dur})`, `A.move(g)`, `A.click(g, {pop, value, move})`,
  `A.type(g, text, {cps})`, `A.scroll(g, px|() => el, {off, dur})`, `A.fn(f)`, `A.hide()`. `g` is a function
  returning the element, evaluated at play time.
- Finders: `T(dev, text, sel)` clickable by text/aria-label, `Q(dev, sel)`, `X(dev, text, closestSel)` element
  holding a text, `D(dev)` the board window (`D(dev).APP.setState({...})` to set state), `many(g1, g2)` a box around several.
- Template helpers (desktop Coord-shell boards): `dnav(S, t, navLabel)` reset + open a sidebar page, `dtap`,
  `dmv`, `typ`, `pick`, `val`, `tab`, `listV` (calendar → list), `day`, `optPick` (autocomplete), `shut`, `sv`
  (scroll an element into view in its own scroller), `fade(dev, to)`.

## Rules that bit before

- Reset drawers/toasts before each page change (`dnav` does) or old state leaks into the next scene.
- Board state mutates synchronously in `setState`; compute new values before calling it.
- Animations must follow the virtual clock: never use `setTimeout`-driven motion in a scene; CSS/Web animations are synced by the engine.
- `__isReady` must wait for every board's `APP` and fonts; hide login demo hints with a `.demo{display:none}` style.
- One sound per action at most; whoosh comes free on scroll > 40px and view changes.
- Captions come from the voice text; if a word is misheard in `split.py`, its timing is spread, so check
  captions in the stills around fast lists.
- Dark mode and English are shown in a final `desk_en` scene (`.i18n-pill`, `setState({dark:true})`).
- Don't check in the real viewer unless asked; stills are the check, and say so.
