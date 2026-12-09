// Render an HTML file to a US Letter PDF and optional PNG previews.
// usage: node render.js in.html out.pdf [previewDir]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [inp, outPdf, prevDir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 816, height: 1056 } });
  await page.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: outPdf, width: '8.5in', height: '11in', printBackground: true, preferCSSPageSize: true });
  if (prevDir) {
    const n = await page.$$eval('section.page', s => s.length);
    for (let i = 0; i < n; i++) {
      const el = (await page.$$('section.page'))[i];
      await el.screenshot({ path: path.join(prevDir, `p${i + 1}.png`) });
    }
  }
  await browser.close();
})();
