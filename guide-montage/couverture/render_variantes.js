const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 2 });
  for (const k of ['moka', 'poudre', 'creme']) {
    await p.goto('file://' + __dirname + '/couverture-' + k + '.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: __dirname + '/couverture-pack-' + k + '.png' });
  }
  await b.close();
})();
