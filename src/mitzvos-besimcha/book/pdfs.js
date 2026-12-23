const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/book_sens.html');await p.waitForTimeout(1500);
await p.pdf({path:'sens.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});await b.close();})();
