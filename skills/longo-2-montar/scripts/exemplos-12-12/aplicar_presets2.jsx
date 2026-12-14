function PRESETS2() {
  var S = null, M = null;
  for (var i = 0; i < app.project.sequences.numSequences; i++) { var q0 = app.project.sequences[i]; if (q0.name == "TIME LINE (presets 2)") S = q0; if (q0.name == "_MOLDE (duplique este)") M = q0; }
  app.project.openSequence(S.sequenceID); app.enableQE(); var Q = qe.project.getActiveSequence();
  var LOG = [];
  var TOLD = [189.383, 374.583, 538.833, 702.467];
  function sh(t) { var n = 0; for (var i = 0; i < TOLD.length; i++) if (t >= TOLD[i] - 0.01) n++; return Math.round((t + 1.95 * n) * 60) / 60; }
  function fr(t) { return Math.round(t * 60) / 60; }
  function lin(db) { return Math.pow(10, (db - 15) / 20); }
  function findItem(name, root) { root = root || app.project.rootItem; for (var i = 0; i < root.children.numItems; i++) { var it = root.children[i]; if (it.type == 2) { var r = findItem(name, it); if (r) return r; } else if (it.name == name) return it; } return null; }
  function mclip(kind, ti, st) { var tr = kind == 'V' ? M.videoTracks[ti] : M.audioTracks[ti]; for (var c = 0; c < tr.clips.numItems; c++) if (Math.abs(tr.clips[c].start.seconds - st) < 0.02) return tr.clips[c]; LOG.push('sem molde ' + kind + ti + '@' + st); return null; }
  function clipAt(tr, t) { for (var c = 0; c < tr.clips.numItems; c++) if (Math.abs(tr.clips[c].start.seconds - t) < 0.01) return tr.clips[c]; return null; }
  function busy(tr, a, b) { for (var c = 0; c < tr.clips.numItems; c++) { var k = tr.clips[c]; if (k.start.seconds < b - 0.01 && k.end.seconds > a + 0.01) return k; } return null; }
  function comps(k, mn) { var r = []; for (var j = 0; j < k.components.numItems; j++) if (k.components[j].matchName == mn) r.push(k.components[j]); return r; }
  function qeAt(ti, ticks) { var qt = Q.getVideoTrackAt(ti); for (var i = 0; i < qt.numItems; i++) { var it = qt.getItemAt(i); try { if (it && it.start && it.start.ticks == ticks) return it; } catch (e) { } } return null; }
  function copyProps(sc, dc, src, dst) {
    for (var p = 0; p < sc.properties.numItems; p++) {
      var sp = sc.properties[p], dp = dc.properties[p]; if (!dp) continue;
      try {
        if (sp.isTimeVarying()) {
          dp.setTimeVarying(true); var ks = sp.getKeys();
          for (var k = 0; k < ks.length; k++) { var tm = new Time(); tm.seconds = dst.inPoint.seconds + (ks[k].seconds - src.inPoint.seconds); dp.addKey(tm); dp.setValueAtKey(tm, sp.getValueAtKey(ks[k]), true); }
        } else {
          var col = null; try { col = sp.getColorValue(); } catch (e1) { col = null; }
          if (col && col.length == 4 && sp.displayName.indexOf('Color') >= 0) dp.setColorValue(col[0], col[1], col[2], col[3], true);
          else { var v = sp.getValue(); if (v !== undefined && v !== null) dp.setValue(v, true); }
        }
      } catch (e) { }
    }
  }
  function addFx(ti, t, name) { var tr = S.videoTracks[ti]; var d = clipAt(tr, t); var qi = qeAt(ti, d.start.ticks); var ef = qe.project.getVideoEffectByName(name); if (qi && ef) qi.addVideoEffect(ef); return clipAt(tr, t); }
  // coloca projectItem pi (in ip, dur d) na faixa
  function place(kind, pi, ip, d, ti, t) {
    var tr = kind == 'V' ? S.videoTracks[ti] : S.audioTracks[ti]; t = fr(t); d = fr(d);
    var b = busy(tr, t, t + d); if (b) { LOG.push('ocupado ' + kind + (ti + 1) + '@' + t.toFixed(2)); return null; }
    pi.setInPoint(ip, 4); pi.setOutPoint(ip + d, 4); tr.overwriteClip(pi, t); pi.clearInPoint(); pi.clearOutPoint();
    var k = clipAt(tr, t); if (!k) { LOG.push('nao colocou ' + kind + (ti + 1) + '@' + t.toFixed(2)); return null; }
    if (Math.abs(k.end.seconds - (t + d)) > 0.02) { var e = new Time(); e.seconds = t + d; k.end = e; }
    return k;
  }
  // copia clipe do molde (video) com efeitos/keyframes
  function lockA(v) { for (var a = 1; a < S.audioTracks.numTracks; a++) S.audioTracks[a].setLocked(v); }
  function cpV(mt, mst, ti, t, dur) {
    var s = mclip('V', mt, mst); if (!s) return null; var d = dur || (s.end.seconds - s.start.seconds);
    lockA(1); var k = place('V', s.projectItem, s.inPoint.seconds, d, ti, t); lockA(0); if (!k) return null;
    var done = {};
    for (var i = 0; i < s.components.numItems; i++) {
      var sc = s.components[i]; var mn = sc.matchName; var dmn = (mn == 'AE.ADBE Geometry2') ? 'AE.ADBE Geometry' : mn;
      var occ = done[mn] || 0; done[mn] = occ + 1; var D = comps(k, dmn);
      if (D.length <= occ) { k = addFx(ti, fr(t), sc.displayName); D = comps(k, dmn); if (D.length <= occ) { LOG.push('sem efeito ' + sc.displayName); continue; } }
      copyProps(sc, D[occ], s, k);
    }
    return k;
  }
  function vol(k) { for (var i = 0; i < k.components.numItems; i++) if (k.components[i].displayName == 'Volume') return k.components[i].properties[1]; return null; }
  function cpA(mt, mst, ti, t, dur) {
    var s = mclip('A', mt, mst); if (!s) return null; var d = dur || (s.end.seconds - s.start.seconds);
    var k = place('A', s.projectItem, s.inPoint.seconds, d, ti, t); if (!k) return null;
    try { vol(k).setValue(vol(s).getValue(), true); } catch (e) { }
    return k;
  }
  var ADJ = findItem('Adjustment Layer');
  function adj(ti, t, d) { lockA(1); var k = place('V', ADJ, 0, d, ti, t); lockA(0); return k; }
  function prop(c, name) { for (var p = 0; p < c.properties.numItems; p++) if (c.properties[p].displayName == name) return c.properties[p]; return null; }
  function keys(p, k, arr) { p.setTimeVarying(true); for (var i = 0; i < arr.length; i++) { var tm = new Time(); tm.seconds = k.inPoint.seconds + arr[i][0]; p.addKey(tm); p.setValueAtKey(tm, arr[i][1], true); } }
  function transform(ti, k) { k = addFx(ti, k.start.seconds, 'Transform'); return [k, comps(k, 'AE.ADBE Geometry')[0]]; }

  var R = [];
  var VA = 4, VO = 5, VT = 6;
  var AF = [4, 5, 2, 3]; // A5, A6, A3, A4
  function freeA(t, d) { for (var i = 0; i < AF.length; i++) if (!busy(S.audioTracks[AF[i]], fr(t), fr(t) + fr(d))) return AF[i]; return -1; }
  function snd(mt, mst, t, dur, db) { var s = mclip('A', mt, mst); if (!s) return null; var d = dur || (s.end.seconds - s.start.seconds); var ti = freeA(t, d); if (ti < 0) { LOG.push('sem faixa A@' + t); return null; } var k = cpA(mt, mst, ti, t, d); if (k && db !== undefined) vol(k).setValue(lin(db), true); return k; }
  // arquivos novos
  var AR = $.getenv('USERPROFILE') + '\\Desktop\\Arquivos\\';
  var NEW = { 'Magic Coin.wav': 'JOGO\\01 Momento rico (achou algo valioso)\\EFEITOS SONOROS\\Magic Coin.wav', 'Moeda SMB.mp3': 'JOGO\\01 Momento rico (achou algo valioso)\\EFEITOS SONOROS\\Moeda SMB.mp3', 'Cartoon Slip.mp3': 'COMÉDIA\\01 Momento engraçado\\EFEITOS SONOROS\\Cartoon Slip.mp3', 'Suspense 1.mp3': 'PRESETS DE EFEITOS\\ARQUIVOS DOS PRESETS\\EFEITOS SONOROS\\Suspense 1.mp3', 'Suspense 3.mp3': 'PRESETS DE EFEITOS\\ARQUIVOS DOS PRESETS\\EFEITOS SONOROS\\Suspense 3.mp3', 'Suspense 6.mp3': 'PRESETS DE EFEITOS\\ARQUIVOS DOS PRESETS\\EFEITOS SONOROS\\Suspense 6.mp3' };
  var bin = null; for (var i = 0; i < app.project.rootItem.children.numItems; i++) if (app.project.rootItem.children[i].name == 'SFX montagem') bin = app.project.rootItem.children[i];
  if (!bin) bin = app.project.rootItem.createBin('SFX montagem');
  for (var n in NEW) { if (!findItem(n)) app.project.importFiles([AR + NEW[n]], true, bin, false); }
  function sndF(name, ip, d, t, db) { var pi = findItem(name); if (!pi) { LOG.push('sem arquivo ' + name); return null; } var ti = freeA(t, d); if (ti < 0) { LOG.push('sem faixa A@' + t); return null; } var k = place('A', pi, ip, d, ti, t); if (k && db !== undefined) vol(k).setValue(lin(db), true); return k; }
  function esticada(t, pb) { var k = adj(VA, t, 1.15); if (!k) return; var r = transform(VA, k); k = r[0]; var tf = r[1]; prop(tf, 'Uniform Scale').setValue(false, true); prop(tf, 'Scale Height').setValue(100, true); keys(prop(tf, 'Scale Width'), k, [[0, 100], [0.4, 129.02], [1.13, 133.88]]); if (pb) addFx(VA, k.start.seconds, 'Black & White'); snd(0, 77.8, t); R.push('ESTICADA ' + t.toFixed(3)); }
  function impactoV(t) { var k = adj(VA, t, 1.15); if (!k) return; var r = transform(VA, k); k = r[0]; var tf = r[1]; keys(prop(tf, 'Scale Height'), k, [[0, 100], [1.13, 162.5]]); keys(comps(k, 'AE.ADBE Opacity')[0].properties[0], k, [[0, 0], [1.13, 100]]); }
  function impacto(t, som) { impactoV(t); if (som == 'Impacto') snd(1, 101.45, t); else if (som == 'The Rock') snd(2, 101.45, t, undefined, -8); else if (som == 'surpresa') snd(0, 101.45, t); R.push('IMPACTO ' + (som || 'so visual') + ' ' + t.toFixed(3)); }
  function verde(t, som) { cpV(2, 94.167, VO, t); if (som == 'Magic Coin') sndF('Magic Coin.wav', 0, 1.8, t, 3); else if (som == 'Moeda') sndF('Moeda SMB.mp3', 0.12, 1.6, t, 0.5); else if (som == 'Dinheiro Caixa') snd(1, 94.167, t); else if (som == 'Correto 1') snd(0, 94.167, t); R.push('VERDE ' + som + ' ' + t.toFixed(3)); }
  function errado(t) { cpV(2, 105.717, VO, t); snd(0, 105.717, t); R.push('ERRADO ' + t.toFixed(3)); }
  function vinheta(t, fim, susp) { var k = cpV(2, 74.733, VO, t, fim - t); if (k) { var op = comps(k, 'AE.ADBE Opacity')[0].properties[0]; op.setTimeVarying(false); keys(op, k, [[0, 0], [0.6, 90], [Math.max(0.7, fim - t - 0.5), 90], [fim - t - 0.02, 0]]); }
    if (susp == 'S2') snd(0, 74.867, t); else if (susp == 'S1') sndF('Suspense 1.mp3', 0.2, 2.9, t); else if (susp == 'S6') sndF('Suspense 6.mp3', 0.37, 0.9, t); R.push('SUSPENSE+VINHETA ' + susp + ' ' + t.toFixed(3) + '-' + fim.toFixed(3)); }
  function riserFlash(cut) { snd(4, 142.933, cut - 1.2); var f0 = fr(cut - 0.117); cpV(0, 111.683, VT, f0); cpV(0, 111.8, VT, f0 + 0.117); snd(4, 111.717, f0 + 0.033); R.push('RISER+FLASH ' + cut.toFixed(3)); }
  var SHK = null; var a5 = S.videoTracks[VA]; for (var c = 0; c < a5.clips.numItems; c++) if (Math.abs(a5.clips[c].start.seconds - 288.15) < 0.02) SHK = a5.clips[c];
  function shakeFix(k) { var r = transform(VA, k); k = r[0]; prop(r[1], 'Scale Height').setValue(112, true); return k; }
  function shake(t, d) { var k = adj(VA, t, d); if (!k) return; k = addFx(VA, k.start.seconds, 'Camera Shake'); var sc = null, dc = null; for (var i = 0; i < SHK.components.numItems; i++) if (SHK.components[i].displayName == 'Camera Shake') sc = SHK.components[i]; for (var j = 0; j < k.components.numItems; j++) if (k.components[j].displayName == 'Camera Shake') dc = k.components[j]; if (sc && dc) copyProps(sc, dc, SHK, k); shakeFix(k); R.push('TREMOR ' + t.toFixed(3)); }

  // ===== correcoes 1:14 a 5:43
  esticada(75.017, false);
  snd(0, 176.133, 77.167);  R.push('DESGOSTO 77.167');
  impacto(86.667, 'Impacto');
  sndF('Cartoon Slip.mp3', 0.35, 1.5, 107.983); R.push('CARTOON SLIP 107.983');
  verde(121.983, 'Magic Coin');
  impacto(129.367, 'The Rock');
  var kb = adj(VA, 141.967, 145.367 - 141.967); if (kb) { kb = addFx(VA, kb.start.seconds, 'Black & White'); keys(comps(kb, 'AE.ADBE Opacity')[0].properties[0], kb, [[0, 0], [145.367 - 141.967 - 0.02, 75]]); R.push('TRISTE P&B 0->75 141.967'); }
  snd(0, 101.45, 147.1); R.push('PLATEIA 147.1');
  errado(150.85);
  verde(164.067, 'Moeda');
  verde(177.467, 'Dinheiro Caixa');
  // zoom 3:19 (rapido no inicio, lento no fim, centrado nas meninas)
  var z = clipAt(S.videoTracks[2], 199.267);
  if (z) { var mo = null; for (var i = 0; i < z.components.numItems; i++) if (z.components[i].displayName == 'Motion') mo = z.components[i];
    var ps = mo.properties[0], sc2 = mo.properties[1]; ps.setTimeVarying(false); sc2.setTimeVarying(false); var D = z.end.seconds - z.start.seconds; var arr = [], arrP = []; var T = [0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3]; for (var x = 0.6; x < D - 0.05; x += 0.4) T.push(x); T.push(D - 0.02);
    for (var i = 0; i < T.length; i++) { var t = T[i]; var s; if (t <= 0.3) { var u = t / 0.3; s = 150 + 36 * (1 - (1 - u) * (1 - u)); } else { var u = Math.min(1, (t - 0.3) / (D - 0.32)); s = 186 + 9 * (1 - (1 - u) * (1 - u)); } arr.push([t, s]); arrP.push([t, [0.5 - 0.04 * s / 100, 0.5 + 0.10 * s / 100]]); }
    keys(sc2, z, arr); keys(ps, z, arrP); R.push('ZOOM 3:19 150->186->195'); }
  sndF('Suspense 3.mp3', 0.15, 1.5, 206.0); R.push('SUSPENSE 206.0');
  impacto(213.75, null);
  vinheta(243.267, 246.483, 'S2');
  verde(278.2, 'Correto 1');
  impacto(280.733, 'surpresa');
  if (SHK) { shakeFix(SHK); R.push('CORRIDA sem borda'); }
  shake(316.55, 318.95 - 316.55);
  vinheta(337.133, 343.917, 'S1');
  riserFlash(343.917);
  // ===== resto do video
  impacto(370.85, 'Impacto');
  snd(0, 176.133, 407.69); R.push('DESGOSTO ladronas 407.69');
  snd(1, 151.683, 433.74); R.push('DRAMATICO namorava 433.74');
  riserFlash(488.433);
  verde(526.55, 'Magic Coin');
  cpV(3, 58.8, VO, 574.35); snd(0, 58.483, 574.35 - 0.317); R.push('VERMELHO te mato 574.35');
  verde(587.967, 'Moeda');
  vinheta(630.717, 637.083, 'S6');
  errado(686.283);
  snd(0, 176.133, 700.9); R.push('DESGOSTO interesseiras 700.9');
  snd(0, 81.95, 731.967); R.push('SWOOSH webcam 731.967');
  sndF('Suspense 3.mp3', 0.15, 1.5, 823.25); R.push('SUSPENSE adivinha 823.25');
  shake(842.8, 846.367 - 842.8);
  // impactos: um som so (tira os sinos, troca as variantes)
  var a4 = S.audioTracks[3], a3 = S.audioTracks[2];
  for (var c = a4.clips.numItems - 1; c >= 0; c--) { var k = a4.clips[c]; if (k.projectItem.name == 'Church Bell Ring 3.mp3' && (Math.abs(k.start.seconds - 504.55) < 0.02 || Math.abs(k.start.seconds - 759.4) < 0.02)) { k.remove(false, false); R.push('sino removido ' + k.start.seconds); } }
  for (var c = a3.clips.numItems - 1; c >= 0; c--) { var k = a3.clips[c]; var st = k.start.seconds; if ((Math.abs(st - 504.55) < 0.02 && k.projectItem.name == 'surpresapessoas.mp3') || (Math.abs(st - 759.4) < 0.02 && k.projectItem.name == 'The Rock.mp3')) k.remove(false, false); }
  snd(2, 101.45, 504.55, undefined, -8); snd(0, 101.45, 759.4); R.push('IMPACTO 8:24 The Rock, 12:39 plateia');
  var A0 = S.audioTracks[0]; for (var c = A0.clips.numItems - 1; c >= 0; c--) A0.clips[c].remove(false, false);
  var v = [], a = []; for (var t = 0; t < S.videoTracks.numTracks; t++) v.push(S.videoTracks[t].clips.numItems); for (var t = 0; t < S.audioTracks.numTracks; t++) a.push(S.audioTracks[t].clips.numItems);
  return { feito: R, log: LOG, v: v, a: a };
}
