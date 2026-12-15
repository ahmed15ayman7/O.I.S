// usage: node driver.js <project> stills <t1,t2,...|all>   |   node driver.js <project> video [fps]
// Steps the stage on a virtual clock (Playwright clock + engine-driven animations), so frames are exact.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const [proj, mode, arg] = process.argv.slice(2);
const DIR = __dirname + '/' + proj;
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 810 }, deviceScaleFactor: 4 / 3 });
  await ctx.clock.install({ time: new Date('2026-12-03T06:45:00') });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await p.goto(`http://127.0.0.1:8765/${proj}/stage.html`);
  for (let i = 0; ; i++) {
    if (await p.evaluate(() => window.__isReady && window.__isReady())) break;
    if (i > 300) throw new Error('stage not ready: ' + errs.join(' | '));
    await p.clock.runFor(50); await new Promise(r => setTimeout(r, 50));
  }
  const dur = await p.evaluate(() => __dur);
  const fps = mode === 'video' ? +(arg || 30) : 30;
  const N = Math.ceil(dur * fps);
  let want = null;
  if (mode === 'stills') {
    fs.mkdirSync(DIR + '/shots', { recursive: true });
    if (arg === 'all') {
      const sc = await p.evaluate(() => __plan.scenes);
      want = new Map();
      sc.forEach((s, i) => { const e = i + 1 < sc.length ? sc[i + 1].start : dur; [.2, .45, .7, .95].forEach((q, j) => want.set(Math.round((s.start + (e - s.start) * q) * fps), `${String(i).padStart(2, '0')}_${s.id}_${j}`)); });
    } else { want = new Map(arg.split(',').map(x => [Math.round(+x * fps), 't' + x])); }
  }
  // PART=k/n renders only frames [k*N/n, (k+1)*N/n) — earlier frames are stepped without screenshots so app state matches
  const [pk, pn] = (process.env.PART || '0/1').split('/').map(Number);
  const F0 = Math.floor(pk * (N + 1) / pn), F1 = Math.floor((pk + 1) * (N + 1) / pn);
  const vout = pn > 1 ? `${DIR}/out/video_noaudio_${pk}.mp4` : DIR + '/out/video_noaudio.mp4';
  let ff;
  if (mode === 'video') {
    fs.mkdirSync(DIR + '/out', { recursive: true });
    ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-r', String(fps), vout], { stdio: ['pipe', 'inherit', 'inherit'] });
  }
  let ms = 0; const t0 = Date.now();
  for (let f = 0; f < F1; f++) {
    const t = f / fps, target = Math.round(t * 1000);
    if (target > ms) { await p.clock.runFor(target - ms); ms = target; }
    await p.evaluate(async t => { __frame(t); await new Promise(r => queueMicrotask(r)); __frame(t); }, t);
    if (mode === 'video' && f < F0) continue;
    if (mode === 'video') {
      const buf = await p.screenshot({ type: 'jpeg', quality: 90 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % (fps * 10) === 0) console.log(`${t.toFixed(0)}s / ${dur.toFixed(0)}s  (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    } else if (want.has(f)) {
      await p.screenshot({ path: `${DIR}/shots/${want.get(f)}.png`, type: 'png', scale: 'css' });
    }
  }
  const plan = await p.evaluate(() => __plan);
  fs.writeFileSync(DIR + '/out_plan.json', JSON.stringify(plan, null, 1));
  if (ff) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
  if (errs.length) console.log('PAGE ERRORS:', [...new Set(errs)].slice(0, 8).join('\n'));
  console.log('done', dur.toFixed(1) + 's', N, 'frames');
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
