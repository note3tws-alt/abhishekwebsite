// Regenerates the social share cards in src/brand/og/ (1200x630, og:image and twitter:image): one for the site, the career profile,
// the services page and every case study. Needs Node + Playwright: npm i -D playwright && npx playwright install chromium && node tools/make_og.js
// Then change OG_V in build.py: /img is cached for a year.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const D = path.join(__dirname, '..', 'src');
const b64 = (f, t) => `data:${t};base64,` + fs.readFileSync(path.join(D, f)).toString('base64');
const img = n => b64(`photos/${n}.webp`, 'image/webp');
const me = `<div class="me"><img src="${img('abhishek-bw')}"></div>`;
const posters = n => `<div class="row r${n.length}">${n.map(x => `<img src="${img(x)}">`).join('')}</div>`;
const site = n => `<div class="site"><img src="${img(n)}"></div>`;
const num = (n, t, dark) => `<div class="num ${dark ? 'dark' : ''}"><b>${n}</b><span>${t}</span></div>`;
// file name: [headline, line under it, picture]
const CARDS = {
  'og-home': ['I grew an audience of 3.2 million. Now I grow businesses.', 'Digital marketing specialist in Dubai', me],
  'og-hire': ['Digital marketing executive in Dubai, open to a full-time role.', 'Career profile and CV', me],
  'og-services': ['Digital marketing services in Dubai, judged by what they bring in.', 'Ads, content, search and strategy', me],
  'cs-unicorn-bakes': ['Four years making one town hungry for cake.', 'Case study: Unicorn Bakes', posters(['unicorn-2023-08-dream-onam', 'unicorn-2024-04-30-on-30', 'unicorn-2023-11-lunch-box', 'unicorn-2023-08-zomato'])],
  'cs-theworldstories': ['From nobody to 3.2 million, without spending on ads.', 'Case study: @TheWorldStories', num('3.21M', 'followers, archived July 2017', 1)],
  'cs-consultancy': ['Ads for a decision people take months to make.', 'Case study: a business consultancy in Dubai', num('13X', 'return on ad spend on the Meta Ads campaigns')],
  'cs-zee-real-estate': ['Selling property to people who scroll past property.', 'Case study: Zee Real Estate and Modus D3', posters(['reel-zee-sharjah-villa', 'reel-zee-golden-visa'])],
  'cs-dr-sara': ['A dentist people meet before the appointment.', 'Case study: Dr. Sara Hashemi', posters(['reel-sara-teeth-model', 'site-dr-sara-mobile'])],
  'cs-content-planning': ['Making a desk and a screen protector worth watching.', 'Case study: The District and WrapShap', posters(['reel-district-kitchen', 'reel-wrapshap-exact-model'])],
  'cs-theglodoc': ['A website for a doctor who creates content.', 'Case study: THEGLODOC', site('site-theglodoc-3')],
  'cs-brandvo-website': ['A website for a digital agency in Payyanur.', 'Case study: Brandvo Digital', site('site-brandvo-digital-3')],
  'cs-thudakkam-website': ['A Kerala matrimony site where safety comes first.', 'Case study: Thudakkam Matrimony', site('site-thudakkam-3')],
};
const mark = fs.readFileSync(path.join(D, 'brand', 'mark.svg'), 'utf8').replace('<svg ', '<svg width="52" height="52" ');
const page = ([h, sub, pic]) => `<!doctype html><style>
@font-face{font-family:D;src:url(${b64('fonts/newsreader-display-latin.woff2', 'font/woff2')})}
@font-face{font-family:A;src:url(${b64('fonts/archivo-latin.woff2', 'font/woff2')});font-weight:400 700}
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#fbfbf9;color:#14150f;font-family:A;overflow:hidden;display:grid;grid-template-columns:720px 480px}
.txt{padding:54px 40px 54px 60px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:14px;font-weight:640;font-size:25px}
h1{font:430 68px/1.03 D;letter-spacing:-.028em;margin:auto 0;text-wrap:balance}
p{font-size:24px;color:#34362d;font-weight:500}
.pic{height:630px;overflow:hidden;position:relative;background:#f0f1ec}
.me{position:absolute;inset:0;background:#dfff4f}.me img{position:absolute;bottom:0;left:50%;height:92%;transform:translateX(-50%);filter:grayscale(1) contrast(1.04)}
.row{display:grid;gap:8px;height:100%}.row img{width:100%;height:100%;object-fit:cover;object-position:50% 0;min-height:0}
.r2{grid-template-columns:1fr 1fr}.r4{grid-template-columns:1fr 1fr;grid-template-rows:311px 311px}
.site{position:absolute;inset:0;display:flex;align-items:center;padding-left:32px;background:#14150f}.site img{height:430px}
.num{position:absolute;inset:0;background:#dfff4f;display:flex;flex-direction:column;justify-content:flex-end;padding:44px}.num b{font:430 170px/.9 D;letter-spacing:-.04em}.num span{font-size:25px;margin-top:20px}
.num.dark{background:#14150f;color:#fff}.num.dark b{color:#dfff4f;font-size:136px}
</style><div class="txt"><div class="brand">${mark}Abhishek Prakash</div><h1>${h}</h1><p>${sub}</p></div><div class="pic">${pic}</div>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [name, card] of Object.entries(CARDS)) {
    await p.setContent(page(card), { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(D, 'brand', 'og', name + '.jpg'), type: 'jpeg', quality: 84 });
  }
  await b.close();
})();
