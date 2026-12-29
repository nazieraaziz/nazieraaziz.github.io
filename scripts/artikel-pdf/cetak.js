// Dipanggil oleh bina.py: cetak setiap HTML dalam senarai.json kepada PDF A4 (4 serentak).
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const kerja = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  await Promise.all([0, 1, 2, 3].map(async () => {
    const page = await browser.newPage();
    for (let d; (d = kerja.shift());) {
      await page.goto('file://' + d.html);
      await page.evaluate(() => document.fonts.ready);
      await page.pdf({ path: d.pdf, format: 'A4', printBackground: true, preferCSSPageSize: true, tagged: true, outline: true,
        displayHeaderFooter: true, headerTemplate: '<span></span>',
        footerTemplate: `<div style="width:100%;font:7px Arial,sans-serif;color:#625C66;padding:0 18mm;display:flex;justify-content:space-between"><span>${d.kaki}</span><span><span class=pageNumber></span>/<span class=totalPages></span></span></div>` });
    }
  }));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
