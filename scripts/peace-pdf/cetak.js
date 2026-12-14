// Prints the HTML pages written by bina.py to A4 PDFs in peace/pdf/.
// Usage: node scripts/peace-pdf/cetak.js /tmp/peace-html
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2] || '/tmp/peace-html';
  const { out, docs } = JSON.parse(fs.readFileSync(path.join(dir, 'senarai.json'), 'utf8'));
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const d of docs) {
    await page.goto('file://' + d.html, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(out, d.pdf), format: 'A4', landscape: !!d.landscape, printBackground: true, preferCSSPageSize: true,
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: '<div style="width:100%;font:7px Arial,sans-serif;color:#7A747F;padding:0 12mm;display:flex;justify-content:space-between"><span>P.E.A.C.E. · nazieraaziz.com/peace · Percuma, jangan dijual / Free, not for sale</span><span>Program cadangan, bukan perkhidmatan klinikal / A proposed programme, not a clinical service · <span class=pageNumber></span>/<span class=totalPages></span></span></div>' });
    console.log(d.pdf);
  }
  await browser.close();
})();
