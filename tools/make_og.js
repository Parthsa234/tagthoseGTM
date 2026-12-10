// Renders 1200x630 OG images + assets/img/logo.png from tools/og-manifest.json (written by build.py).
// Usage: node tools/make_og.js   (needs Playwright + Chromium)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), out = path.join(root, 'site-v2');
const man = JSON.parse(fs.readFileSync(path.join(__dirname, 'og-manifest.json'), 'utf8'));
const font = (f) => 'data:font/woff2;base64,' + fs.readFileSync(path.join(out, 'assets/fonts', f)).toString('base64');
const MARK = '<svg viewBox="0 0 32 32" width="64" height="64"><rect width="32" height="32" rx="9" fill="#c8f53c"/><circle cx="10.5" cy="10.5" r="3.2" fill="#0a0d12"/><circle cx="21.5" cy="10.5" r="1.8" fill="#0a0d12"/><path d="M10.5 21.5h5a6 6 0 0 0 6-6v-2.5" stroke="#0a0d12" stroke-width="3" fill="none" stroke-linecap="round"/></svg>';
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const css = `@font-face{font-family:H;font-weight:800;src:url(${font('hanken-grotesk-latin-800-normal.woff2')})}
@font-face{font-family:I;font-weight:500;src:url(${font('inter-latin-500-normal.woff2')})}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#1c1c1c;color:#fff;font-family:I;padding:72px 80px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 1px,transparent 1.4px);background-size:24px 24px;-webkit-mask-image:radial-gradient(ellipse at 80% 10%,#000 10%,transparent 65%)}
.brand{display:flex;align-items:center;gap:16px;font:800 34px H;letter-spacing:-.02em;position:relative}.brand small{font:500 15px I;letter-spacing:.08em;background:#333;color:#ccc;padding:6px 10px;border-radius:99px}
h1{font:800 68px/1.04 H;letter-spacing:-.03em;max-width:980px;position:relative}
.foot{display:flex;justify-content:space-between;align-items:center;font-size:24px;color:#bdbdbd;position:relative}.pill{background:#c8f53c;color:#0a0d12;padding:12px 22px;border-radius:99px;font:800 22px H}`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  fs.mkdirSync(path.join(out, 'og'), { recursive: true });
  for (const [slug, title] of Object.entries(man)) {
    await p.setContent(`<style>${css}</style><div class="brand">${MARK}tagthose<small>GTM</small></div><h1>${esc(title)}</h1><div class="foot"><span>Brand-insulated LinkedIn &amp; email SQL pipeline</span><span class="pill">Book a 20-min audit</span></div>`);
    await p.screenshot({ path: path.join(out, 'og', slug + '.png') });
  }
  const l = await b.newPage({ viewport: { width: 512, height: 512 } });
  await l.setContent(`<style>*{margin:0}body{width:512px;height:512px}</style>${MARK.replace('width="64" height="64"', 'width="512" height="512"')}`);
  fs.mkdirSync(path.join(out, 'assets/img'), { recursive: true });
  await l.screenshot({ path: path.join(out, 'assets/img/logo.png'), omitBackground: true });
  await b.close();
  console.log('OG images:', Object.keys(man).length);
})();
