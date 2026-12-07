// Couvertures Beacons retenues (style Crème) : pack et guide seul.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 2 });
  for (const [src, out] of [['couverture-creme.html', 'beacons-pack.png'], ['couverture-guide-creme.html', 'beacons-guide.png']]) {
    await p.goto('file://' + __dirname + '/' + src, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: __dirname + '/' + out });
  }
  await b.close();
})();
