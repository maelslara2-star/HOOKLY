// Rend guide.html en PDF, ajoute les numéros de page cliquables au sommaire
// et exporte toutes les phrases à copier (source du kit copier-coller).
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + __dirname + '/guide.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);

  // Sommaire : numéros de page + liens internes
  await p.evaluate(() => {
    const st = document.createElement('style');
    st.textContent = 'a.tl{color:inherit;text-decoration:none;display:block}';
    document.head.appendChild(st);
    const pages = [...document.querySelectorAll('.page')];
    pages.forEach((s, i) => { s.id = 'page-' + (i + 1); });
    document.querySelectorAll('.toc-row').forEach(row => {
      let n = row.querySelector('.n').textContent.trim();
      if (n === '★') n = 'Bonus';
      if (n === 'Ex') n = 'Exemple';
      const idx = pages.findIndex(s => {
        const k = s.querySelector('.kicker .num');
        return k && k.textContent.trim() === n;
      });
      if (idx < 0) return;
      const d = row.querySelector('.d');
      d.textContent = d.textContent.trim() + ' · p. ' + (idx + 1);
      const a = document.createElement('a');
      a.className = 'tl';
      a.href = '#page-' + (idx + 1);
      row.parentNode.insertBefore(a, row);
      a.appendChild(row);
    });
  });

  await p.pdf({ path: __dirname + '/guide-montage-claude.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });

  // Fichier compagnon
  const prompts = await p.evaluate(() => {
    const out = [];
    const pages = [...document.querySelectorAll('.page')];
    pages.forEach((s, i) => {
      s.querySelectorAll('.prompt, .tcard .tp').forEach(el => {
        let title = '';
        if (el.classList.contains('tp')) {
          const h = el.closest('.tcard').querySelector('h3');
          title = h.textContent.replace(/^\d+/, '').trim();
        } else {
          let n = el.previousElementSibling;
          while (n && !/^H[123]$/.test(n.tagName)) n = n.previousElementSibling;
          title = n ? n.textContent.trim() : (s.querySelector('h1') || {}).textContent || '';
        }
        let text = el.innerText.replace(/^À COPIER-COLLER\s*/, '').trim()
          .replace(/\n {2,}/g, ' ')
          .replace(/\n(?=[a-zàâçéèêëîïôûùœ(«\[])/g, ' ');
        out.push({ page: i + 1, title, text });
      });
      s.querySelectorAll('table').forEach(t => {
        const th = t.querySelectorAll('th');
        if (th.length < 2 || !/envoies/.test(th[1].textContent)) return;
        t.querySelectorAll('tr').forEach(tr => {
          const td = tr.querySelectorAll('td');
          if (td.length === 2) out.push({ page: i + 1, title: 'Diagnostic : ' + td[0].textContent.trim(), text: td[1].textContent.trim() });
        });
      });
    });
    return out;
  });
  const head = 'MONTAGE EXPRESS AVEC CLAUDE · Breyn Digital\nToutes les phrases à copier, dans l\'ordre du guide.\n'
    + 'Remplace ce qui est entre crochets [ ] par ton propre cas.\nLicence personnelle, non transférable.\n';
  const body = prompts.map(x => `\n\n==== ${x.title} (page ${x.page}) ====\n\n${x.text}`).join('');
  fs.writeFileSync(__dirname + '/montage-express-phrases-a-copier.txt', head + body + '\n');

  // Contrôle de débordement
  const o = await p.evaluate(() => [...document.querySelectorAll('.page')].map((s, i) => {
    const f = s.querySelector('.foot'); const r = s.getBoundingClientRect(); let max = 0;
    [...s.children].forEach(c => { if (c !== f && !c.classList.contains('top')) max = Math.max(max, c.getBoundingClientRect().bottom - r.top); });
    return [i + 1, Math.round(max)];
  }));
  const over = o.filter(x => x[1] > 1062);
  console.log(`pages: ${o.length}, phrases: ${prompts.length}, débordements: ${JSON.stringify(over)}`);
  await b.close();
})();
