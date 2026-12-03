const { chromium } = require('playwright');
const { mkdir } = require('node:fs/promises');
const { resolve, join } = require('node:path');
const { pathToFileURL } = require('node:url');

async function render() {
  const [html, frames, seconds = '14'] = process.argv.slice(2);
  if (!html || !frames || !Number.isFinite(Number(seconds)) || Number(seconds) <= 0) {
    throw new Error('Usage: node frames.js page.html frame-directory [seconds]');
  }

  await mkdir(frames, { recursive: true });
  const url = pathToFileURL(resolve(html));
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
    for (let frame = 0; frame <= Math.floor(Number(seconds) * 10); frame++) {
      url.searchParams.set('frame', String(frame));
      url.hash = `t=${(frame / 10).toFixed(1)}`;
      await page.goto(url.href);
      await page.screenshot({ path: join(frames, `${String(frame).padStart(3, '0')}.png`) });
    }
  } finally {
    await browser.close();
  }
}

render().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
