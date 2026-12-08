// Usage: node render.js videos/01-free-audit [--preview]
// Renders scene.html frame by frame with Playwright, then encodes an
// H.264 MP4 (1080x1920, 30fps) with the audio bed via ffmpeg.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

(async () => {
  const dir = path.resolve(process.argv[2]);
  const preview = process.argv.includes('--preview');
  const name = path.basename(dir);
  const frames = path.join(__dirname, 'out', `${name}-frames`);
  fs.rmSync(frames, { recursive: true, force: true });
  fs.mkdirSync(frames, { recursive: true });

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(dir, 'scene.html'));
  await page.evaluate(() => document.fonts.ready);
  const { duration, fps } = await page.evaluate(() => ({ duration: SCENE.duration, fps: SCENE.fps }));

  const total = Math.round(duration * fps);
  const step = preview ? fps : 1; // preview: 1 frame per second
  for (let f = 0; f < total; f += step) {
    await page.evaluate(t => __seek(t), f / fps);
    await page.screenshot({ path: path.join(frames, `f${String(f).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 95 });
    if (f % (fps * 5) === 0) process.stdout.write(`  ${(f / fps).toFixed(0)}s/${duration}s\n`);
  }
  await browser.close();
  if (preview) { console.log('preview frames in', frames); return; }

  const audio = fs.existsSync(path.join(dir, 'audio.m4a'))
    ? path.join(dir, 'audio.m4a')
    : path.join(__dirname, 'audio', 'bed.m4a');
  const out = path.join(__dirname, 'out', `${name}.mp4`);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error',
    '-framerate', String(fps), '-i', path.join(frames, 'f%05d.jpg'),
    '-i', audio, '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    '-c:a', 'aac', '-b:a', '160k', '-af', `afade=t=out:st=${duration - 1.5}:d=1.5`,
    '-t', String(duration), out], { stdio: 'inherit' });
  console.log('wrote', out);
})();
