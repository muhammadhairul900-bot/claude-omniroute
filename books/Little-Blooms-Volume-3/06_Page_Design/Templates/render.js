// Render an A4 book HTML to PDF and optional page PNGs.
// usage: node tools/render.js in.html out.pdf [pngDir] [scale]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [inp, outPdf, pngDir, scale] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: Number(scale || 1) });
  await page.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: outPdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
  if (pngDir) {
    fs.mkdirSync(pngDir, { recursive: true });
    const els = await page.$$('section.page');
    for (const el of els) {
      const n = await el.getAttribute('data-page');
      await el.screenshot({ path: path.join(pngDir, `p${String(n).padStart(2, '0')}.png`) });
    }
  }
  await browser.close();
})();
