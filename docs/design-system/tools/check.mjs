// Render component previews in light and dark with every token injected, report page errors,
// and write one contact sheet per mode. Usage: node tools/check.mjs OUT_DIR Comp1 Comp2 ...
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(here, '..');
const t = JSON.parse(fs.readFileSync(path.join(root, 'tokens.json'), 'utf8'));
const [out, ...names] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const css = (mode) => {
  const v = t.color.tokens.map((c) => `--${c.name}:${c.value[mode]}`);
  for (const fam of ['spacing', 'radius', 'blur']) for (const x of t[fam].tokens) v.push(`--${x.name}:${x.value}`);
  for (const x of t.shadow.tokens) v.push(`--${x.name}:${typeof x.value === 'string' ? x.value : x.value[mode]}`);
  v.push(`--font-sans:${t.type.families.sans}`);
  return `:root{${v.join(';')}}`;
};
const b = await chromium.launch();
for (const mode of ['light', 'dark']) {
  const shots = [];
  for (const n of names) {
    const pg = await b.newPage({ viewport: { width: 760, height: 400 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
    const errs = [];
    pg.on('pageerror', (e) => errs.push(String(e)));
    pg.on('console', (m) => m.type() === 'error' && !/fonts\.g/.test(m.text()) && errs.push(m.text()));
    const h = fs.readFileSync(path.join(root, 'components', n, 'preview.html'), 'utf8').replace('<head>', `<head><style>${css(mode)}</style>`);
    const tmp = path.join(root, 'components', n, '_check.html');
    fs.writeFileSync(tmp, h);
    await pg.goto('file://' + tmp, { waitUntil: 'load', timeout: 8000 }).catch(() => {});
    fs.unlinkSync(tmp);
    await pg.waitForTimeout(250);
    const f = path.join(out, `${n}-${mode}.png`);
    await pg.screenshot({ path: f, fullPage: true });
    if (errs.length) console.log('ERR', n, mode, errs);
    shots.push([n, f]);
    await pg.close();
  }
  const sheet = await b.newPage({ viewport: { width: 1600, height: 900 } });
  await sheet.setContent(`<body style="margin:0;background:#888;font:12px sans-serif;display:grid;grid-template-columns:repeat(2,1fr);gap:6px;padding:6px">${shots
    .map(([n, f]) => `<div style="background:#fff"><div>${n}</div><img style="width:100%" src="data:image/png;base64,${fs.readFileSync(f).toString('base64')}"></div>`)
    .join('')}</body>`);
  await sheet.screenshot({ path: path.join(out, `_sheet-${mode}.png`), fullPage: true });
  await sheet.close();
}
await b.close();
console.log('done', names.length);
