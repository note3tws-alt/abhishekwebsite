// Regenerates src/cv/Abhishek-Prakash-CV.pdf from src/cv/cv.html (needs Node + Playwright):  node tools/make_cv.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const D = path.join(__dirname, '..', 'src', 'cv');
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(D, 'cv.html')); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(D, 'Abhishek-Prakash-CV.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });
  await b.close();
})();
