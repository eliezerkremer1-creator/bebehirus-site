const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/book.html');await p.waitForTimeout(1500);
// overflow check
const o=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((s,i)=>{const r=s.getBoundingClientRect();let m=0;s.querySelectorAll('*').forEach(e=>{if(e.className==='foot')return;m=Math.max(m,e.getBoundingClientRect().bottom-r.top)});return [i,Math.round(m)]}));
console.log(JSON.stringify(o.filter(x=>x[1]>1060)));
await p.pdf({path:'sefer.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await p.setViewportSize({width:794,height:1123});
for(const i of [0,1,2,10,13,20]){const el=(await p.$$('.page'))[i];await el.screenshot({path:`p${i}.png`});}
await b.close();})();
