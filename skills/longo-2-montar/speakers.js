// node speakers.js <dir> <minSeg> <lead>
const fs = require('fs'); const path = require('path');
const dir = process.argv[2]; const MIN = parseFloat(process.argv[3] || '1.5'); const LEAD = parseFloat(process.argv[4] || '0.15');
const FPS = 60, STEP = 1 / FPS;
function speech(file) {
  const txt = fs.readFileSync(path.join(dir, file), 'utf8');
  const sil = []; let s = null; let dur = 0;
  for (const line of txt.split(/\r?\n/)) {
    let m;
    if ((m = line.match(/silence_start: ([\d.]+)/))) s = +m[1];
    if ((m = line.match(/silence_end: ([\d.]+)/))) { sil.push([s, +m[1]]); s = null; }
    if ((m = line.match(/Duration: (\d+):(\d+):([\d.]+)/))) dur = +m[1] * 3600 + +m[2] * 60 + +m[3];
  }
  if (s !== null) sil.push([s, dur || 1e9]);
  const sp = []; let t = 0;
  for (const [a, b] of sil) { if (a > t) sp.push([t, a]); t = b; }
  if (dur > t) sp.push([t, dur]);
  return sp;
}
const sp = { SISI: speech('sil_sisi.txt'), TETE: speech('sil_tete.txt') };
const rows = fs.readFileSync(path.join(dir, 'clipmap.csv'), 'utf8').trim().split(/\r?\n/).map(l => l.split(','));
let end = 0; for (const r of rows) end = Math.max(end, +r[3]);
const N = Math.ceil(end * FPS);
const act = { SISI: new Uint8Array(N), TETE: new Uint8Array(N) };
for (const r of rows) {
  const who = r[1].includes('SISI') ? 'SISI' : 'TETE';
  const st = +r[2], en = +r[3], inp = +r[4];
  const srcA = inp, srcB = inp + (en - st);
  for (const [a, b] of sp[who]) {
    const x = Math.max(a, srcA), y = Math.min(b, srcB);
    if (y <= x) continue;
    const f0 = Math.floor((x - inp + st) * FPS), f1 = Math.ceil((y - inp + st) * FPS);
    for (let f = Math.max(0, f0); f < Math.min(N, f1); f++) act[who][f] = 1;
  }
}
// lead: speech starts a bit earlier
const leadF = Math.round(LEAD * FPS);
for (const w of ['SISI', 'TETE']) { const a = act[w], c = Uint8Array.from(a); for (let f = 0; f < N; f++) if (a[f] && !a[f - 1]) for (let k = 1; k <= leadF && f - k >= 0; k++) c[f - k] = 1; act[w] = c; }
let both = 0, s1 = 0, t1 = 0;
const lab = new Array(N);
for (let f = 0; f < N; f++) { const S = act.SISI[f], T = act.TETE[f]; if (S && T) both++; if (S) s1++; if (T) t1++; lab[f] = S ? 'S' : T ? 'T' : null; }
let prev = lab.find(x => x) || 'S';
for (let f = 0; f < N; f++) { if (lab[f]) prev = lab[f]; else lab[f] = prev; }
let segs = []; for (let f = 0; f < N; f++) { if (!segs.length || segs[segs.length - 1].w !== lab[f]) segs.push({ w: lab[f], a: f, b: f + 1 }); else segs[segs.length - 1].b = f + 1; }
// merge short segments into previous (or next if first)
const minF = Math.round(MIN * FPS);
let changed = true;
while (changed) {
  changed = false;
  for (let i = 0; i < segs.length; i++) {
    if (segs[i].b - segs[i].a < minF && segs.length > 1) {
      const j = i > 0 ? i - 1 : i + 1;
      segs[j].a = Math.min(segs[j].a, segs[i].a); segs[j].b = Math.max(segs[j].b, segs[i].b);
      segs.splice(i, 1); changed = true; break;
    }
  }
  const m = []; for (const s of segs) { if (m.length && m[m.length - 1].w === s.w) m[m.length - 1].b = s.b; else m.push(s); } segs = m;
}
const out = segs.map(s => ({ w: s.w, a: +(s.a / FPS).toFixed(4), b: +(s.b / FPS).toFixed(4) }));
fs.writeFileSync(path.join(dir, 'segments.json'), JSON.stringify(out));
const sd = out.filter(s => s.w === 'S').reduce((x, s) => x + s.b - s.a, 0), td = out.filter(s => s.w === 'T').reduce((x, s) => x + s.b - s.a, 0);
console.log(JSON.stringify({ end, fala_SISI_pct: +(100 * s1 / N).toFixed(1), fala_TETE_pct: +(100 * t1 / N).toFixed(1), juntos_pct: +(100 * both / N).toFixed(1), trechos: out.length, trocas_por_min: +((out.length - 1) / (end / 60)).toFixed(1), tela_SISI_pct: +(100 * sd / end).toFixed(1), tela_TETE_pct: +(100 * td / end).toFixed(1), media_s: +(end / out.length).toFixed(1), primeiros: out.slice(0, 8) }));
