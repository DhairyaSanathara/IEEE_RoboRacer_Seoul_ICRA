const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2]); await p.pdf({ path: process.argv[3], format: 'A4', landscape: true, printBackground: true, margin: {top:'8mm',bottom:'8mm',left:'8mm',right:'8mm'} });
  await b.close(); })();
