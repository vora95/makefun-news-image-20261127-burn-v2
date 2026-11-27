// Render a variant page.html (1024x1024) to PNG via Playwright Chromium (headless).
// Usage: node render-variant.mjs <page.html> <out.png>
// Exit 1 on console errors or vertical overflow of .page.
import { chromium } from 'playwright-core';
import { writeFileSync } from 'node:fs';

const html = process.argv[2];
const out = process.argv[3];
if (!html || !out) { console.error('usage: render-variant.mjs <page.html> <out.png>'); process.exit(2); }
const exe = process.env.HOME + '/.cache/ms-playwright/chromium-1148/chrome-linux/chrome';
const browser = await chromium.launch({ executablePath: exe, args: ['--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1024, height: 1024 }, deviceScaleFactor: 1 });
const errors = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e)));
await page.goto('file://' + html, { waitUntil: 'load' });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(300);
const metrics = await page.evaluate(() => {
  const el = document.querySelector('.page');
  return { scrollH: el.scrollHeight, scrollW: el.scrollWidth, clientH: el.clientHeight };
});
console.log('metrics:', JSON.stringify(metrics));
const buf = await page.screenshot({ type: 'png' });
writeFileSync(out, buf);
console.log(out + ': ' + buf.length + ' bytes, console errors: ' + errors.length + (errors.length ? ' -> ' + errors.join(' | ') : ''));
await browser.close();
process.exit(errors.length || metrics.scrollH > 1024 ? 1 : 0);
