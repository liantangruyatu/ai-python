// Verify the replaced whale-girl assets decode exactly the way dsh-tui's
// maidPortrait loader does: sharp -> sRGB + alpha -> raw RGBA -> trim.
import { createRequire } from 'node:module';
import { readFileSync, existsSync } from 'node:fs';

const pkg = 'C:/Users/wanmuchun/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui';
const assetDir = `${pkg}/assets/whale-girl`;

const require = createRequire(`${pkg}/lib/types/dsh-adapter/sharp.js`);
const candidates = [];
try {
  const anchor = require.resolve('@deepseek-ai/dsh-session/package.json');
  candidates.push(createRequire(anchor).resolve('sharp'));
} catch (e) {
  console.log('host sharp anchor failed:', e.code ?? e.message);
}
try { candidates.push(require.resolve('sharp')); } catch (e) { console.log('local sharp failed:', e.code ?? e.message); }

let sharp;
for (const c of candidates) {
  try { const m = await import(`file:///${c.replace(/\\/g, '/')}`); sharp = m.default ?? m; console.log('sharp loaded from', c); break; }
  catch (e) { console.log('import failed for', c, e.message); }
}
if (!sharp) { console.log('NO SHARP -> maid renders as character art fallback'); process.exit(0); }

function trim(rgba, pad = 4) {
  const { data, width, height } = rgba;
  let minX = width, minY = height, maxX = -1, maxY = -1;
  for (let y = 0; y < height; y++) for (let x = 0; x < width; x++) {
    if (data[(y * width + x) * 4 + 3] === 0) continue;
    if (x < minX) minX = x; if (x > maxX) maxX = x;
    if (y < minY) minY = y; if (y > maxY) maxY = y;
  }
  if (maxX < minX || maxY < minY) return { w: width, h: height, empty: true };
  const left = Math.max(0, minX - pad), top = Math.max(0, minY - pad);
  const right = Math.min(width - 1, maxX + pad), bottom = Math.min(height - 1, maxY + pad);
  return { w: right - left + 1, h: bottom - top + 1, empty: false };
}

for (const file of ['whale-girl.png', 'whale-girl-happy.png']) {
  const p = `${assetDir}/${file}`;
  if (!existsSync(p)) { console.log(`${file}: MISSING`); continue; }
  const decoded = await sharp(readFileSync(p), { failOn: 'error' })
    .toColourspace('srgb').ensureAlpha().raw()
    .toBuffer({ resolveWithObject: true });
  const { info } = decoded;
  const ok = info.channels === 4 && decoded.data.byteLength === info.width * info.height * 4;
  const t = trim({ data: new Uint8Array(decoded.data.buffer, decoded.data.byteOffset, decoded.data.byteLength), width: info.width, height: info.height });
  console.log(`${file}: ${info.width}x${info.height} ch=${info.channels} bytes=${decoded.data.byteLength} loader_compatible=${ok} trimmed=${t.w}x${t.h}`);
}
