// Regenerates the social share card src/brand/og-image.jpg (1200x630) used for og:image / twitter:image.
// Needs Node + Playwright: npm i -D playwright && npx playwright install chromium && node tools/make_og.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const D = path.join(__dirname, '..', 'src');
  const face = 'data:image/webp;base64,' + fs.readFileSync(path.join(D, 'photos', 'abhishek-headshot.webp')).toString('base64');
  const mark = fs.readFileSync(path.join(D, 'brand', 'mark.svg'), 'utf8').replace('<svg ', '<svg width="64" height="64" ');
  const font = f => 'data:font/woff2;base64,' + fs.readFileSync(path.join(D, 'fonts', f)).toString('base64');
  const html = `<!doctype html><html><head><style>
@font-face{font-family:J;src:url(${font('plus-jakarta-sans-latin.woff2')});font-weight:400 800}
@font-face{font-family:N;src:url(${font('newsreader-latin.woff2')})}
@font-face{font-family:N;font-style:italic;src:url(${font('newsreader-italic-latin.woff2')})}
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#f6f3ed;color:#1c1b19;font-family:J,sans-serif;position:relative;overflow:hidden}
.txt{position:absolute;left:72px;top:64px;width:700px}
.brand{display:flex;align-items:center;gap:16px;font-weight:600;font-size:24px}
h1{font:400 78px/1 N,serif;letter-spacing:-.025em;margin-top:58px}
.sub{display:inline-block;font:italic 400 38px/1.15 N,serif;margin-top:22px;background:linear-gradient(transparent 72%,#dfff4f 72%)}
.p{font-size:25px;line-height:1.4;color:#5f5b54;margin-top:34px;font-weight:500}
.ph{position:absolute;right:0;bottom:0;top:0;width:400px;background:#e3ddd1;overflow:hidden}
.ph img{position:absolute;left:50%;bottom:0;transform:translateX(-50%);width:108%;height:auto}
</style></head><body>
<div class="txt"><div class="brand">${mark}Abhishek Prakash</div>
<h1>Digital Marketing Specialist in Dubai</h1>
<div><span class="sub">Performance Marketing, SEO &amp; Growth</span></div>
<p class="p">Open to full-time opportunities and freelance projects<br>abhishekreally.com</p></div>
<div class="ph"><img src="${face}" alt=""></div></body></html>`;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.setContent(html, { waitUntil: 'networkidle' });
  await p.screenshot({ path: path.join(D, 'brand', 'og-image.jpg'), type: 'jpeg', quality: 86 });
  await b.close();
})();
