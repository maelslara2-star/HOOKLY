// Rend kit-copier-coller.html en PDF, avec pied de page et numéros.
const { chromium } = require('playwright');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + __dirname + '/kit-copier-coller.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const foot = `<div style="width:100%;margin:0 17mm;display:flex;justify-content:space-between;font-family:Inter,sans-serif;font-size:6.5pt;letter-spacing:.12em;text-transform:uppercase;color:#9a9195;border-top:1px solid #E6DFD3;padding-top:2mm">
    <span>Le kit copier-coller · Breyn Digital · Licence personnelle</span><span class="pageNumber"></span></div>`;
  await p.pdf({
    path: __dirname + '/kit-copier-coller.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: foot,
  });
  await b.close();
})();
