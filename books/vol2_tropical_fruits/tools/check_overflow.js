// Usage: node tools/check_overflow.js build/book.html  -> lists pages whose cards, boxes or body overflow.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + require('path').resolve(process.argv[2])); await p.waitForTimeout(800);
  const r = await p.evaluate(() => [...document.querySelectorAll('section.page')].flatMap((s, i) =>
    [s, ...s.querySelectorAll('.card,.box,.body,.notes ul,.info,.names')]
      .filter(e => e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1)
      .map(e => `p${i + 1} ${e.className || 'page'} +${e.scrollHeight - e.clientHeight}px`)));
  console.log(r.length ? r.join('\n') : 'no overflow'); await b.close();
})();
