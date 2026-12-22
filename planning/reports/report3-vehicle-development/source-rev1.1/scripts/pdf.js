const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file:///tmp/r4/R3/build/Report3.html', {waitUntil:'networkidle'});
  await p.pdf({ path: '/tmp/r4/R3/build/RoboRacer_ICRA2027_Report3_Vehicle_Development_Dossier_Rev1.1.pdf', format: 'Letter', printBackground: true,
    margin: {top:'0.85in', bottom:'0.8in', left:'0.75in', right:'0.75in'}, displayHeaderFooter: true,
    headerTemplate: '<div style="width:100%;font-family:Noto Serif;font-size:7pt;color:#888;font-style:italic;text-align:right;padding-right:0.75in;letter-spacing:0.5pt">ROBORACER ICRA 2027 &nbsp;/&nbsp; REPORT 3 &nbsp;/&nbsp; VEHICLE DEVELOPMENT DOSSIER REV 1.1</div>',
    footerTemplate: '<div style="width:100%;font-family:Noto Serif;font-size:7.5pt;color:#666;text-align:center">Research cut-off: 13 December 2026 &nbsp;•&nbsp; <span class="pageNumber"></span></div>' });
  await b.close();
})();
