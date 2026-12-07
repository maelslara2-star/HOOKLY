const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport:{width:794,height:1123}});
  await p.goto('file://'+__dirname+'/guide.html', {waitUntil:'networkidle'});
  await p.evaluate(()=>document.fonts.ready);
  await p.pdf({ path:__dirname+'/guide-montage-claude.pdf', format:'A4', printBackground:true, preferCSSPageSize:true });
  // overflow check
  const o = await p.evaluate(()=>[...document.querySelectorAll('.page')].map((s,i)=>{const f=s.querySelector('.foot');const r=s.getBoundingClientRect();let max=0;[...s.children].forEach(c=>{if(c!==f&&!c.classList.contains('top')){max=Math.max(max,c.getBoundingClientRect().bottom-r.top)}});return [i+1,Math.round(max),Math.round(r.height)]}));
  console.log(JSON.stringify(o));
  await b.close();
})();
