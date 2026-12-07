const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const k of (process.argv[2] || 'creme,moka,soleil').split(',')) {
    await p.goto('file://' + __dirname + '/story-' + k + '.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: __dirname + '/story-' + k + '.png' });
  }
  await b.close();
})();
