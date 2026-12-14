const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2]); 
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: false, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-family:Liberation Serif,serif;font-size:8.5pt;width:100%;text-align:center;color:#000">Page <span class="pageNumber"></span> of <span class="totalPages"></span></div>',
    margin: { top: '16mm', bottom: '16mm', left: '18mm', right: '18mm' } });
  await b.close();
})();
