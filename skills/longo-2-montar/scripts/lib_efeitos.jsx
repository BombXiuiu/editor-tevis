// Biblioteca de edicao Tevis (ES3). Carregar com $.evalFile.
var L$ = {};
L$.seq = app.project.activeSequence;
app.enableQE();
L$.q = qe.project.getActiveSequence();
L$.log = [];
L$.lin = function (db) { return Math.pow(10, (db - 15) / 20); };
L$.tc = function (s) { var f = Math.round(s * 60); var ff = f % 60, S = Math.floor(f / 60); function p(n) { return (n < 10 ? '0' : '') + n; } return p(Math.floor(S / 3600)) + ':' + p(Math.floor(S / 60) % 60) + ':' + p(S % 60) + ':' + p(ff); };
L$.clipAt = function (tr, t) { for (var c = 0; c < tr.clips.numItems; c++) { if (Math.abs(tr.clips[c].start.seconds - t) < 0.03) return tr.clips[c]; } return null; };
L$.busy = function (tr, a, b) { for (var c = 0; c < tr.clips.numItems; c++) { var k = tr.clips[c]; if (k.start.seconds < b - 0.02 && k.end.seconds > a + 0.02) return k; } return null; };
L$.find = function (name, root) { root = root || app.project.rootItem; for (var i = 0; i < root.children.numItems; i++) { var it = root.children[i]; if (it.name == name && it.type != 2) return it; if (it.type == 2) { var r = L$.find(name, it); if (r) return r; } } return null; };
L$.qeAt = function (ti, ticks) { var qt = L$.q.getVideoTrackAt(ti); for (var i = 0; i < qt.numItems; i++) { var it = qt.getItemAt(i); try { if (it && it.start && it.start.ticks == ticks) return it; } catch (e) { } } return null; };
L$.comps = function (k, mn) { var r = []; for (var j = 0; j < k.components.numItems; j++) { if (k.components[j].matchName == mn) r.push(k.components[j]); } return r; };
L$.copyProps = function (sc, dc, src, dst) {
  for (var p = 0; p < sc.properties.numItems; p++) {
    var sp = sc.properties[p], dp = dc.properties[p]; if (!dp) continue;
    try {
      if (sp.isTimeVarying()) {
        dp.setTimeVarying(true); var ks = sp.getKeys();
        for (var k = 0; k < ks.length; k++) { var tm = new Time(); tm.seconds = dst.inPoint.seconds + (ks[k].seconds - src.inPoint.seconds); dp.addKey(tm); dp.setValueAtKey(tm, sp.getValueAtKey(ks[k]), true); }
      } else {
        var col = null; try { col = sp.getColorValue(); } catch (e1) { col = null; }
        if (col && col.length == 4 && sp.displayName.indexOf('Color') >= 0) { dp.setColorValue(col[0], col[1], col[2], col[3], true); }
        else { var v = sp.getValue(); if (v !== undefined && v !== null) dp.setValue(v, true); }
      }
    } catch (e) { }
  }
};
// copia componentes de src para dst (video); adiciona efeitos que faltam via QE; Geometry2 -> Geometry
L$.copyFx = function (src, ti, tStart) {
  var tr = L$.seq.videoTracks[ti]; var dst = L$.clipAt(tr, tStart);
  var done = {};
  for (var i = 0; i < src.components.numItems; i++) {
    var sc = src.components[i]; var mn = sc.matchName; var dmn = (mn == 'AE.ADBE Geometry2') ? 'AE.ADBE Geometry' : mn;
    var occ = done[mn] || 0; done[mn] = occ + 1;
    var D = L$.comps(dst, dmn);
    if (D.length <= occ) {
      var qi = L$.qeAt(ti, dst.start.ticks); var ef = qe.project.getVideoEffectByName(sc.displayName);
      if (qi && ef) qi.addVideoEffect(ef);
      dst = L$.clipAt(tr, tStart); D = L$.comps(dst, dmn);
      if (D.length <= occ) { L$.log.push('noadd ' + sc.displayName); continue; }
    }
    L$.copyProps(sc, D[occ], src, dst);
  }
  return dst;
};
L$.lockAudio = function (v) { for (var a = 0; a < L$.seq.audioTracks.numTracks; a++) L$.seq.audioTracks[a].setLocked(v); };
// clona clipe de video (trilha sti, inicio sStart) para trilha dti em nStart, duracao opcional
L$.mode = 'V';
L$.cloneV = function (sti, sStart, dti, nStart, dur) {
  if (L$.mode != 'V') return null;
  var tr = L$.seq.videoTracks; var s = L$.clipAt(tr[sti], sStart); if (!s) { L$.log.push('nosrcV' + (sti + 1) + '@' + sStart); return null; }
  var d = dur || (s.end.seconds - s.start.seconds);
  var b = L$.busy(tr[dti], nStart, nStart + d); if (b) { L$.log.push('busyV' + (dti + 1) + '@' + nStart.toFixed(2)); return null; }
  var pi = s.projectItem; var ip = s.inPoint.seconds;
  pi.setInPoint(ip, 4); pi.setOutPoint(ip + d, 4); tr[dti].overwriteClip(pi, nStart); pi.clearInPoint(); pi.clearOutPoint();
  if (!L$.clipAt(tr[dti], nStart)) { L$.log.push('noplaceV' + (dti + 1) + '@' + nStart); return null; }
  return L$.copyFx(s, dti, nStart);
};
L$.vol = function (k) { for (var i = 0; i < k.components.numItems; i++) { if (k.components[i].displayName == 'Volume') return k.components[i].properties[1]; } return null; };
L$.placeA = function (pi, ip, d, ti, t, db) {
  if (L$.mode != 'A') return null;
  var tr = L$.seq.audioTracks[ti]; var b = L$.busy(tr, t, t + d); if (b) { L$.log.push('busyA' + (ti + 1) + '@' + t.toFixed(2) + ' ' + b.projectItem.name.substr(0, 10)); return null; }
  pi.setInPoint(ip, 4); pi.setOutPoint(ip + d, 4); tr.overwriteClip(pi, t); pi.clearInPoint(); pi.clearOutPoint();
  var k = L$.clipAt(tr, t); if (k && db !== undefined && db !== null) L$.vol(k).setValue(L$.lin(db), true); return k;
};
L$.cloneA = function (sti, sStart, dti, nStart, db) {
  var s = L$.clipAt(L$.seq.audioTracks[sti], sStart); if (!s) { L$.log.push('nosrcA' + (sti + 1) + '@' + sStart); return null; }
  return L$.placeA(s.projectItem, s.inPoint.seconds, s.end.seconds - s.start.seconds, dti, nStart, db);
};
// ----- receitas (t = momento da palavra) -----
L$.R = {};
L$.R.zoomg = function (t, d) { L$.cloneV(2, 160.45, 2, t, d); L$.hide.push([t, t + d]); };
L$.R.wow = function (t) { L$.cloneV(2, 7.92, 2, t); L$.cloneA(5, 7.15, 5, t - 0.77, 0); L$.cloneA(4, 7.92, 4, t, -6); L$.cloneA(6, 7.72, 6, t - 0.2, -6); L$.hide.push([t, t + 2.5]); };
L$.R.wowf = function (t) { L$.cloneV(2, 24.57, 2, t); L$.cloneV(3, 24.57, 3, t); L$.cloneV(5, 24.57, 5, t); L$.cloneA(4, 24.57, 4, t, -6); L$.cloneA(6, 24.37, 6, t - 0.2, -6); L$.hide.push([t, t + 2.55]); };
L$.R.money = function (t) { L$.cloneV(2, 304.07, 2, t + 0.07); L$.cloneV(3, 304.07, 3, t + 0.07); L$.cloneV(4, 304.00, 4, t); L$.cloneV(5, 304.00, 5, t); L$.cloneA(5, 303.75, 5, t - 0.25, -4); L$.cloneA(7, 303.82, 7, t - 0.18, -6); L$.hide.push([t, t + 3.1]); };
L$.R.quest = function (t) { var o = t - 16.37; var V = [[4, 16.62], [5, 16.37], [6, 16.83], [7, 17.10], [8, 16.65], [9, 17.38]]; for (var i = 0; i < V.length; i++) L$.cloneV(V[i][0], V[i][1], V[i][0], V[i][1] + o); L$.nestAudio = true; };
L$.R.questA = function (t) { var o = t - 16.37; var A = [[4, 16.37], [4, 16.83], [4, 17.10], [5, 16.62], [5, 17.35]]; for (var i = 0; i < A.length; i++) L$.cloneA(A[i][0], A[i][1], A[i][0], A[i][1] + o, -4); };
L$.R.errado = function (t) { L$.cloneV(6, 50.22, 6, t); L$.cloneA(4, 50.22, 4, t, -3); };
L$.R.awk = function (t) { L$.cloneV(3, 52.35, 3, t - 1.1); L$.cloneV(2, 54.82, 2, t + 1.37); var am = L$.find('Awkward Moment.mp3'); if (am) L$.placeA(am, 0, 1.35, 4, t, -4); L$.hide.push([t - 1.1, t + 2.37]); };
L$.R.certo = function (t) { L$.cloneV(3, 1127.2333, 3, t); L$.cloneA(6, 1127.2333, 6, t, -4); };
L$.R.verm = function (t) { L$.cloneV(3, 647.1167, 3, t); L$.cloneA(6, 647.1167, 6, t, -4); };
L$.R.disco = function (t) { var d = L$.find('Disco_arranhado.mp3'); if (d) L$.placeA(d, 2.76, 0.94, 4, t, -8); };
L$.R.womp = function (t) { var d = L$.find('Boo_womp_meme.mp3'); if (d) L$.placeA(d, 0, 1.96, 4, t, -10); };
L$.R.impacto = function (t) { var d = L$.find('Impacto_massa.mp3'); if (d) L$.placeA(d, 0, 1.75, 7, t, -12); };
L$.hide = [];
L$.nestAudio = false;
// remove faixas de audio extras criadas por nests (indice >= 8)
L$.cleanAudio = function () { var n = 0; for (var a = L$.seq.audioTracks.numTracks - 1; a >= 8; a--) { var tr = L$.seq.audioTracks[a]; for (var c = tr.clips.numItems - 1; c >= 0; c--) { tr.clips[c].remove(false, false); n++; } L$.q.removeAudioTrack(a); } return n; };
// webcam V2: esconder faixas, zoom de webcam e deslize de volta
L$.razorV2 = function (t) { L$.q.getVideoTrackAt(1).razor(L$.tc(t)); };
L$.v2at = function (t) { var tr = L$.seq.videoTracks[1]; for (var c = 0; c < tr.clips.numItems; c++) { var k = tr.clips[c]; if (k.start.seconds <= t + 0.001 && k.end.seconds > t + 0.001) return k; } return null; };
L$.mot = function (k) { for (var i = 0; i < k.components.numItems; i++) { if (k.components[i].displayName == 'Motion') return k.components[i]; } return null; };
L$.slide = function (k) { var p = L$.mot(k).properties[0]; p.setTimeVarying(true); var y = 0.1787037037037; var a = new Time(); a.seconds = k.inPoint.seconds; var b = new Time(); b.seconds = k.inPoint.seconds + 1.1; p.addKey(a); p.setValueAtKey(a, [-0.25, y], true); p.addKey(b); p.setValueAtKey(b, [0.13177083333333, y], true); };
L$.zoomW = function (a, b) {
  var k = L$.v2at((a + b) / 2); if (!k || k.disabled) { L$.log.push('nozw ' + a); return; }
  var m = L$.mot(k); var p = m.properties[0];
  if (p.isTimeVarying()) { var t0 = new Time(); t0.seconds = k.inPoint.seconds; var t1 = new Time(); t1.seconds = k.inPoint.seconds + (k.end.seconds - k.start.seconds) - 0.01; p.addKey(t0); p.setValueAtKey(t0, [0.5, 0.5], true); p.addKey(t1); p.setValueAtKey(t1, [0.5, 0.5], true); } else p.setValue([0.5, 0.5], true);
  m.properties[1].setValue(102, true);
  var qi = L$.qeAt(1, k.start.ticks); qi.addVideoEffect(qe.project.getVideoEffectByName('Transform'));
  k = L$.v2at((a + b) / 2); var g = L$.comps(k, 'AE.ADBE Geometry'); g = g[g.length - 1];
  g.properties[2].setValue(true, true); var sh = g.properties[3]; sh.setTimeVarying(true);
  var x0 = new Time(); x0.seconds = k.inPoint.seconds; var x1 = new Time(); x1.seconds = k.inPoint.seconds + (k.end.seconds - k.start.seconds);
  sh.addKey(x0); sh.setValueAtKey(x0, 100, true); sh.addKey(x1); sh.setValueAtKey(x1, 130, true);
};

// ----- trilha -----
// Lista antiga do criador (codigo de 2 letras -> musica). Essas musicas nao estao no PC do editor 2:
// no plano, use o caminho completo do arquivo no lugar do codigo (Preset de musicas ou Arquivos por momento).
L$.TR = {MG:'Kevin MacLeod - Marty Gots a Plan.mp3',FB:'Myuu - Final Boss.mp3',BH:'Doug Maxwell_Media Right Productions - Cartoon Bank Heist.mp3',BF:'Kevin MacLeod - Brightly Fancy.mp3',SE:'Ethan Meixsell - Start Your Engines.mp3',DR:'TrackTribe - Drag Race.mp3',SM:'Sacred Silence Streams - Sweet melody.mp3',AZ:'The Soundlings - Azrial.mp3',CV:'Aakash Gandhi - Cavalry.mp3',MD:"Silent Partner - Marvin's Dance.mp3",NO:'Aaron Kenny - The New Order.mp3',AP:'Biz Baz Studio - Apprehensive at Best.mp3',TE:'Jeremy Korpas - Twin Engines.mp3',ST:'Silent Partner - Sugar Zone.mp3',BS:'Jeremy Korpas - Blood, Sweat, No Tears.mp3',FA:'Kevin MacLeod - Five Armies.mp3',CI:'Silent Partner - Cut It.mp3',RE:'Wayne Jones - Retro.mp3',DP:'Silent Partner - Dog and Pony Show.mp3',BT:'Patrick Patrikios - The Battle of 1066.mp3',JP:'Media Right Productions - Jazz In Paris.mp3',TW:'Silent Partner - Tidal Wave.mp3',AB:'Silent Partner - Above and Beyond.mp3',SW:'Aaron Kenny - Saving the World.mp3'};
L$.TDIR = $.getenv('USERPROFILE') + '\\Desktop\\Arquivos\\'; // pasta base dos codigos de L$.TR (com \\ no fim)
L$.music = function (B) {
  var prev = 3;
  for (var b = 0; b < B.length; b++) {
    var x = B[b]; var ref = String(x[2]); var full = /[\\\/]/.test(ref);
    var name = full ? ref.replace(/^.*[\\\/]/, '') : L$.TR[ref]; var pi = L$.find(name);
    if (!pi) { app.project.importFiles([full ? ref : L$.TDIR + name], true, app.project.rootItem, false); pi = L$.find(name); }
    if (!pi) { L$.log.push('nf ' + name); continue; }
    var d = x[1] - x[0]; var ti = (prev == 3) ? 2 : 3;
    if (L$.busy(L$.seq.audioTracks[ti], x[0], x[1])) ti = (ti == 2) ? 3 : 2;
    var k = L$.placeA(pi, x[3], d, ti, x[0], null); if (!k) continue; prev = ti;
    var lv = L$.vol(k); var ip = k.inPoint.seconds; var dur = k.end.seconds - k.start.seconds; lv.setTimeVarying(true);
    var key = function (o, db) { var tm = new Time(); tm.seconds = ip + o; lv.addKey(tm); lv.setValueAtKey(tm, L$.lin(db), true); };
    if (x[4]) { key(0, -17.5); key(0.7, -17.5); key(1.0, -21); } else { key(0, -40); key(0.5, -21); }
    if (x[5] == 1) key(dur - 0.05, -21); else if (x[5] == 2) { key(dur - 1.5, -21); key(dur, -45); } else { key(dur - 0.5, -21); key(dur, -40); }
  }
};

L$.R.wowN = function (t) { L$.R.wow(t); L$.hide.pop(); };
L$.R.zoomW = function () { };

// ----- conferencia barata: grava rec.tsv (o que o plano aplica), act.tsv (clipes atuais) e map_new.csv (V1) -----
// Uso: L$.dump(pasta, planoObj, t0). Depois: python diff_ajustes.py <pasta> <t0>. Retorna so contagens.
L$.dump = function (dir, P, t0) {
  t0 = t0 || 0;
  function W(name, lines) { var g = new File(dir + '/' + name); g.encoding = 'UTF-8'; g.open('w'); g.write(lines.join('\n')); g.close(); }
  function db(v) { return Math.round((20 * Math.log(v) / Math.LN10 + 15) * 10) / 10; }
  var REC = [], oV = L$.cloneV, oA = L$.placeA, oF = L$.find, oM = L$.mode;
  L$.cloneV = function (sti, sStart, dti, nStart, dur) { var s = L$.clipAt(L$.seq.videoTracks[sti], sStart); if (!s) return null; var d = dur || (s.end.seconds - s.start.seconds); REC.push(['V', dti, nStart, d, s.projectItem.name, ''].join('\t')); return null; };
  L$.placeA = function (pi, ip, d, ti, t, dbv) { REC.push(['A', ti, t, d, pi.name, (dbv === null || dbv === undefined) ? '' : dbv].join('\t')); return null; };
  L$.find = function (nm) { return { name: nm }; };
  if (P) { if (P.music) L$.music(P.music); for (var i = 0; P.fx && i < P.fx.length; i++) { var r = L$.R[P.fx[i][0]]; if (r) r(P.fx[i][1], P.fx[i][2]); } }
  L$.cloneV = oV; L$.placeA = oA; L$.find = oF; L$.mode = oM;
  var S = L$.seq, a = [];
  for (var t = 1; t < S.videoTracks.numTracks; t++) { var tr = S.videoTracks[t]; for (var c = 0; c < tr.clips.numItems; c++) { var k = tr.clips[c]; if (k.end.seconds < t0) continue; var sc = ''; try { var m = L$.mot(k); sc = m.properties[1].isTimeVarying() ? 'kf' : Math.round(m.properties[1].getValue()); } catch (e) { } a.push(['V', t, k.start.seconds, k.end.seconds, k.projectItem ? k.projectItem.name : 'txt', k.disabled ? 'OFF' : '', sc].join('\t')); } }
  for (var t = 2; t < S.audioTracks.numTracks; t++) { var tr = S.audioTracks[t]; for (var c = 0; c < tr.clips.numItems; c++) { var k = tr.clips[c]; if (k.end.seconds < t0) continue; var lv = L$.vol(k); a.push(['A', t, k.start.seconds, k.end.seconds, k.projectItem.name, k.disabled ? 'OFF' : '', lv ? (lv.isTimeVarying() ? 'kf' : db(lv.getValue())) : ''].join('\t')); } }
  var mp = []; var V1 = S.videoTracks[0]; for (var c = 0; c < V1.clips.numItems; c++) { var k = V1.clips[c]; mp.push(k.start.seconds + ',' + k.end.seconds + ',' + k.inPoint.seconds); }
  if (P) W('rec.tsv', REC); W('act.tsv', a); W('map_new.csv', mp);
  return { rec: REC.length, act: a.length, v1: mp.length };
};
// grava o mapa da V1 (antes de editar) -> map_old.csv
L$.saveMap = function (dir) { var g = new File(dir + '/map_old.csv'); g.encoding = 'UTF-8'; g.open('w'); var V1 = L$.seq.videoTracks[0]; for (var c = 0; c < V1.clips.numItems; c++) { var k = V1.clips[c]; g.writeln(k.start.seconds + ',' + k.end.seconds + ',' + k.inPoint.seconds); } g.close(); return V1.clips.numItems; };