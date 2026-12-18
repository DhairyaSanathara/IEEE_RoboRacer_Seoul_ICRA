const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for (const n of process.argv.slice(2)){await p.goto('file:///home/user/brief/'+n+'.html');await p.pdf({path:'/home/user/brief/'+n+'.pdf',format:'A4',preferCSSPageSize:true,printBackground:true});}
await b.close();})();
