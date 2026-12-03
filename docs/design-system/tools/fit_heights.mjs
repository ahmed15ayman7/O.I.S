// Measure each preview's content height at the 760px card width and write it into the @dsCard marker.
// Usage: node tools/fit_heights.mjs Comp1 Comp2 ...
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const t = JSON.parse(fs.readFileSync(path.join(root, 'tokens.json'), 'utf8'));
const v = t.color.tokens.map((c) => `--${c.name}:${c.value.light}`);
for (const fam of ['spacing', 'radius', 'blur']) for (const x of t[fam].tokens) v.push(`--${x.name}:${x.value}`);
for (const x of t.shadow.tokens) v.push(`--${x.name}:${typeof x.value === 'string' ? x.value : x.value.light}`);
v.push(`--font-sans:${t.type.families.sans}`);
const b = await chromium.launch();
for (const n of process.argv.slice(2)) {
  const f = path.join(root, 'components', n, 'preview.html');
  const src = fs.readFileSync(f, 'utf8');
  const tmp = path.join(root, 'components', n, '_fit.html');
  fs.writeFileSync(tmp, src.replace('<head>', `<head><style>:root{${v.join(';')}}</style>`));
  const pg = await b.newPage({ viewport: { width: 760, height: 100 } });
  await pg.goto('file://' + tmp, { waitUntil: 'load', timeout: 8000 }).catch(() => {});
  fs.unlinkSync(tmp);
  await pg.waitForTimeout(150);
  const h = Math.ceil(await pg.evaluate(() => document.body.scrollHeight)) + 4;
  fs.writeFileSync(f, src.replace(/height=\d+/, `height=${h}`));
  console.log(n, h);
  await pg.close();
}
await b.close();
