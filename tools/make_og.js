// Regenerates the social share card src/brand/og-image.jpg (1200x630) used for og:image / twitter:image.
// Needs Node + Playwright: npm i -D playwright && npx playwright install chromium && node tools/make_og.js
// When the picture changes, also rename the og-image path in build.py: /img is cached for a year.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const D = path.join(__dirname, '..', 'src');
  const face = 'data:image/webp;base64,' + fs.readFileSync(path.join(D, 'photos', 'abhishek-bw-hd.webp')).toString('base64');
  const mark = fs.readFileSync(path.join(D, 'brand', 'mark.svg'), 'utf8').replace('<svg ', '<svg width="60" height="60" ');
  const font = f => 'data:font/woff2;base64,' + fs.readFileSync(path.join(D, 'fonts', f)).toString('base64');
  const html = `<!doctype html><html><head><style>
@font-face{font-family:D;src:url(${font('archivo-display-latin.woff2')});font-weight:100 900}
@font-face{font-family:A;src:url(${font('archivo-latin.woff2')});font-weight:100 900}
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#f7f7f4;color:#14150f;font-family:A,sans-serif;position:relative;overflow:hidden}
.txt{position:absolute;left:64px;top:56px;bottom:56px;width:690px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:16px;font-weight:620;font-size:27px}
h1{font:680 104px/.94 D,sans-serif;letter-spacing:-.035em;margin:auto 0}
.p{font-size:27px;line-height:1.35;color:#3a3c33;font-weight:500}
.ph{position:absolute;right:0;bottom:0;top:0;width:420px;background:#dfff4f;overflow:hidden}
.ph img{position:absolute;left:50%;bottom:0;transform:translateX(-50%);height:88%;width:auto;filter:grayscale(1) contrast(1.04)}
</style></head><body>
<div class="txt"><div class="brand">${mark}Abhishek Prakash</div>
<h1>I build attention.<br>I turn it into growth.</h1>
<p class="p">Digital marketing specialist in Dubai<br>abhishekreally.com</p></div>
<div class="ph"><img src="${face}" alt=""></div></body></html>`;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.setContent(html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(D, 'brand', 'og-image.jpg'), type: 'jpeg', quality: 86 });
  await b.close();
})();
