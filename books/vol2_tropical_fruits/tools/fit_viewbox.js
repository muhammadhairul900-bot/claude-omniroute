// Crop every SVG in art/svg to its drawn content (plus margin) so it fills the page box.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch(); const p = await b.newPage();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const fp = path.join(dir, f); const src = fs.readFileSync(fp, 'utf8');
    await p.setContent(src);
    const bb = await p.evaluate(() => { const s = document.querySelector('svg'); s.setAttribute('viewBox', '0 0 1000 1000'); const r = s.getBBox(); return [r.x, r.y, r.width, r.height]; });
    const m = 12, vb = [bb[0] - m, bb[1] - m, bb[2] + 2 * m, bb[3] + 2 * m].map(v => v.toFixed(1)).join(' ');
    fs.writeFileSync(fp, src.replace(/viewBox="[^"]*"/, `viewBox="${vb}"`));
  }
  await b.close();
})();
