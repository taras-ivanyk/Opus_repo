// Renders demo.html to demo.mp4: node render.cjs <frames folder> [preview]
const { chromium } = require('playwright'); const { execFileSync } = require('child_process'); const fs = require('fs');
const [,, dir, preview] = process.argv; const FPS = 25, SECS = 60, N = 6;
(async () => {
    fs.mkdirSync(dir, { recursive: true });
    const b = await chromium.launch(); const times = preview ? [5, 14, 28.5, 38, 48, 57].map((t) => t * FPS) : Array.from({ length: FPS * SECS }, (_, i) => i);
    await Promise.all(Array.from({ length: N }, async (_, w) => {
        const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5 });
        p.on('pageerror', (e) => console.log('ERR', e.message)); await p.goto(`file://${__dirname}/demo.html`);
        for (let i = w; i < times.length; i += N) { await p.evaluate((t) => window.seek(t), times[i] / FPS); await p.screenshot({ path: `${dir}/${String(preview ? i : times[i]).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 }); }
    }));
    await b.close();
    if (!preview) execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', `${dir}/%05d.jpg`, '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', `${__dirname}/demo.mp4`]);
})();
