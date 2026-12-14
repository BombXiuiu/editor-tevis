// node gritos.js <dir> <thrDb> <minDur> <pre> <post> <minShow>
const fs = require('fs'), path = require('path');
const [dir, thrS, minS, preS, postS, showS] = process.argv.slice(2);
const THR = +thrS, MIN = +minS, PRE = +preS, POST = +postS, SHOW = +showS;
const lines = fs.readFileSync(path.join(dir, 'rms_tete.txt'), 'utf8').split(/\r?\n/);
const pts = []; let t = null;
for (const l of lines) { let m; if ((m = l.match(/pts_time:([\d.]+)/))) t = +m[1]; else if ((m = l.match(/RMS_level=(-?[\d.]+|-inf)/))) pts.push([t, m[1] === '-inf' ? -200 : +m[1]]); }
const vals = pts.map(p => p[1]).filter(v => v > -60).sort((a, b) => a - b);
const pct = q => vals[Math.floor(q * (vals.length - 1))];
// loud runs in source time
let src = []; let cur = null;
for (const [tt, v] of pts) { if (v >= THR) { if (!cur) cur = [tt, tt + 0.05]; else cur[1] = tt + 0.05; } else if (cur) { if (tt - cur[1] > 0.15) { src.push(cur); cur = null; } } }
if (cur) src.push(cur);
src = src.filter(r => r[1] - r[0] >= MIN);
// map to timeline via TETE clips
const rows = fs.readFileSync(path.join(dir, 'clipmap.csv'), 'utf8').trim().split(/\r?\n/).map(l => l.split(',')).filter(r => r[1].includes('TETE'));
let tl = [];
for (const r of rows) { const st = +r[2], en = +r[3], inp = +r[4], b = inp + en - st; for (const [a, c] of src) { const x = Math.max(a, inp), y = Math.min(c, b); if (y > x) tl.push([x - inp + st, y - inp + st]); } }
tl.sort((a, b) => a[0] - b[0]);
// pad, enforce min show, merge
let iv = tl.map(([a, b]) => { a = Math.max(0, a - PRE); b = b + POST; if (b - a < SHOW) b = a + SHOW; return [a, b]; });
const m = []; for (const x of iv) { if (m.length && x[0] <= m[m.length - 1][1] + 0.5) m[m.length - 1][1] = Math.max(m[m.length - 1][1], x[1]); else m.push(x); }
// only inside SISI segments (where webcam_tete is hidden)
const seg = JSON.parse(fs.readFileSync(path.join(dir, 't32', 'segments.json'), 'utf8'));
let out = [];
for (const [a, b] of m) for (const s of seg) if (s.w === 'S') { const x = Math.max(a, s.a), y = Math.min(b, s.b); if (y - x >= 0.5) out.push([Math.round(x * 60), Math.round(y * 60)]); }
fs.writeFileSync(path.join(dir, 'gritos.json'), JSON.stringify(out));
console.log(JSON.stringify({ p50: pct(.5), p90: pct(.9), p97: pct(.97), p99: pct(.99), p995: pct(.995), max: vals[vals.length - 1], gritos_fonte: src.length, gritos_timeline: tl.length, mostrar_trechos: out.length, segundos: +(out.reduce((s, x) => s + (x[1] - x[0]) / 60, 0)).toFixed(1), amostra: out.slice(0, 6).map(x => [(x[0] / 60).toFixed(1), (x[1] / 60).toFixed(1)]) }));
