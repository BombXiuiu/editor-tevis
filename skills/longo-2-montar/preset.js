// Le os parametros de um preset salvo do Premiere (no historico: o Shakezinho do criador).
// Uso: node preset.js <saida.json> [arquivo .prfpset]
// Sem o 2o argumento, usa o 'Effect Presets and Custom Items.prfpset' do perfil deste usuario (versao mais nova).
// As linhas (22192-22800) e os ObjectID (1414-1425) abaixo sao de onde o Shakezinho estava no arquivo do criador:
// em outro arquivo, procure <Name>Shakezinho</Name> (ou o preset que quiser) e troque.
const fs = require('fs'), path = require('path'), os = require('os');
function acharPrfpset() {
  const base = path.join(os.homedir(), 'Documents', 'Adobe', 'Premiere Pro');
  if (!fs.existsSync(base)) return null;
  const versoes = fs.readdirSync(base).filter(v => /^\d/.test(v) && fs.statSync(path.join(base, v)).isDirectory())
    .sort((a, b) => parseFloat(b) - parseFloat(a));
  for (const v of versoes) {
    for (const p of fs.readdirSync(path.join(base, v)).filter(n => n.startsWith('Profile-'))) {
      const f = path.join(base, v, p, 'Effect Presets and Custom Items.prfpset');
      if (fs.existsSync(f)) return f;
    }
  }
  return null;
}
const f = process.argv[3] || acharPrfpset();
if (!f) { console.error('arquivo de presets do Premiere nao encontrado: passe o caminho como 2o argumento'); process.exit(2); }
const lines = fs.readFileSync(f, 'utf8').split(/\r?\n/).slice(22192, 22800).join('\n');
const out = [];
for (let id = 1414; id <= 1425; id++) {
  const re = new RegExp('<(\\w+) ObjectID="' + id + '"[\\s\\S]*?</\\1>');
  const m = lines.match(re); if (!m) { out.push({ id, missing: true }); continue; }
  const x = m[0];
  const g = t => { const r = x.match(new RegExp('<' + t + '>([\\s\\S]*?)</' + t + '>')); return r ? r[1] : null; };
  const kf = (g('Keyframes') || '').trim();
  const keys = kf ? kf.split(';').filter(Boolean).map(k => k.split(',')) : [];
  out.push({ id, name: g('Name'), tv: g('IsTimeVarying'), cur: g('CurrentValue'), start: g('StartKeyframe'), nkeys: keys.length, keys: keys.map(k => [(+k[0] - 799947187200000) / 254016000000, k[1], k[2]]) });
}
fs.writeFileSync(process.argv[2], JSON.stringify(out));
for (const o of out) console.log(o.id, o.name, 'tv=' + o.tv, 'cur=' + o.cur, 'n=' + o.nkeys, o.keys ? JSON.stringify(o.keys.slice(0, 3)) : '', 'start=' + (o.start || '').slice(0, 60));
