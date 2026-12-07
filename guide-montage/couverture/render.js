// Capture couverture.html en PNG carré (2160 × 2160) pour Beacons.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/couverture.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: __dirname + '/couverture-pack-beacons.png' });
  await b.close();
})();
