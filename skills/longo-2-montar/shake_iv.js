// node shake_iv.js <dir> -> shake_iv.json {SISI:[[f0,f1]...], TETE:[...]} in timeline frames (60fps)
const fs = require('fs'), path = require('path'); const dir = process.argv[2];
const MIN = 0.4, PRE = 0.1, POST = 0.4, SHOW = 0.8;
const rows = fs.readFileSync(path.join(dir, 'clipmap.csv'), 'utf8').trim().split(/\r?\n/).map(l => l.split(','));
const res = {}, info = {};
for (const who of ['SISI', 'TETE']) {
  const pts = []; let t = null;
  for (const l of fs.readFileSync(path.join(dir, 'rms_' + who.toLowerCase() + '.txt'), 'utf8').split(/\r?\n/)) { let m; if ((m = l.match(/pts_time:([\d.]+)/))) t = +m[1]; else if ((m = l.match(/RMS_level=(-?[\d.]+|-inf)/))) pts.push([t, m[1] === '-inf' ? -200 : +m[1]]); }
  const vals = pts.map(p => p[1]).filter(v => v > -60).sort((a, b) => a - b);
  const THR = vals[Math.floor(0.97 * (vals.length - 1))];
  let src = [], cur = null;
  for (const [tt, v] of pts) { if (v >= THR) { if (!cur) cur = [tt, tt + 0.05]; else cur[1] = tt + 0.05; } else if (cur && tt - cur[1] > 0.15) { src.push(cur); cur = null; } }
  if (cur) src.push(cur); src = src.filter(r => r[1] - r[0] >= MIN);
  let tl = [];
  for (const r of rows.filter(r => r[1].includes(who))) { const st = +r[2], en = +r[3], inp = +r[4], b = inp + en - st; for (const [a, c] of src) { const x = Math.max(a, inp), y = Math.min(c, b); if (y > x) tl.push([x - inp + st, y - inp + st]); } }
  tl.sort((a, b) => a[0] - b[0]);
  const m = [];
  for (let [a, b] of tl) { a = Math.max(0, a - PRE); b += POST; if (b - a < SHOW) b = a + SHOW; if (m.length && a <= m[m.length - 1][1] + 0.2) m[m.length - 1][1] = Math.max(m[m.length - 1][1], b); else m.push([a, b]); }
  res[who] = m.map(([a, b]) => [Math.round(a * 60), Math.round(b * 60)]);
  info[who] = { thr: THR, gritos: res[who].length, seg: +(res[who].reduce((s, x) => s + (x[1] - x[0]) / 60, 0)).toFixed(1) };
}
fs.writeFileSync(path.join(dir, 'shake_iv.json'), JSON.stringify(res));
console.log(JSON.stringify(info)); console.log(JSON.stringify(res));
