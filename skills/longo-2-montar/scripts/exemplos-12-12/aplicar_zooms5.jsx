// Zooms v2 na "TIME LINE (zooms 2)" (12-12 Tevis), do 1:20:28 em diante. Precisa de plano_zooms2.js carregado.
var Z$ = {};
Z$.SEQ = "TIME LINE (zooms 5)";
Z$.F0 = PECAS[0].f0; // clipe 211 (11:42:28)
Z$.TPS = 4233600000;
Z$.WC = { s: 53, p: [0.18281249701976776, 0.38333332538604736], crop: [11, 4, 20, 5] }; // preset "webcam zoom parado"
Z$.tm = function (f) { var t = new Time(); t.ticks = String(f * Z$.TPS); return t; };
Z$.ts = function (sec) { var t = new Time(); t.seconds = sec; return t; };
Z$.seq = function () { for (var i = 0; i < app.project.sequences.numSequences; i++) if (app.project.sequences[i].name == Z$.SEQ) return app.project.sequences[i]; return null; };
Z$.fr = function (t) { return Math.round(Number(t.ticks) / Z$.TPS); };
Z$.tc = function (f) { var p = function (n) { return (n < 10 ? "0" : "") + n; }; return "00:" + p(Math.floor(f / 3600)) + ":" + p(Math.floor(f / 60) % 60) + ":" + p(f % 60); };
Z$.qseq = function () { var s = Z$.seq(); app.project.activeSequence = s; app.enableQE(); return qe.project.getActiveSequence(); };
Z$.comp = function (c, mn) { for (var i = 0; i < c.components.numItems; i++) if (c.components[i].matchName == mn) return c.components[i]; return null; };
Z$.contagem = function (s) { var v = [], a = []; for (var t = 0; t < s.videoTracks.numTracks; t++) v.push(s.videoTracks[t].clips.numItems); for (var t = 0; t < s.audioTracks.numTracks; t++) a.push(s.audioTracks[t].clips.numItems); return { v: v, a: a }; };
// webcam do canto parada (preset), sem keyframes
Z$.parado = function (c) {
  var m = Z$.comp(c, "AE.ADBE Motion"), P = m.properties[0], Sc = m.properties[1];
  if (P.isTimeVarying()) P.setTimeVarying(false); if (Sc.isTimeVarying()) Sc.setTimeVarying(false);
  P.setValue(Z$.WC.p, true); Sc.setValue(Z$.WC.s, true);
  var cr = Z$.comp(c, "AE.ADBE AECrop"); if (cr) for (var k = 0; k < 4; k++) cr.properties[k].setValue(Z$.WC.crop[k], true);
  var g = Z$.comp(c, "AE.ADBE Geometry"); if (g) for (var k = 0; k < g.properties.numItems; k++) { var pr = g.properties[k];
    if (pr.displayName == "Position" || pr.displayName == "Rotation") { if (pr.isTimeVarying()) pr.setTimeVarying(false); pr.setValue(pr.displayName == "Position" ? [0.5, 0.5] : 0, true); } }
};
// 1) limpa do 1:20:28 em diante: tira minhas copias V3/V4, webcam do canto ligada e com o preset parado
Z$.limpar = function () {
  var s = Z$.seq(), q = Z$.qseq(), tir = 0;
  for (var v = 2; v < 4; v++) { var tr = s.videoTracks[v]; for (var k = tr.clips.numItems - 1; k >= 0; k--) if (Z$.fr(tr.clips[k].start) >= Z$.F0) { tr.clips[k].remove(false, false); tir++; } }
  q.getVideoTrackAt(1).razor(Z$.tc(Z$.F0));
  var tr = s.videoTracks[1], n = 0;
  for (var k = 0; k < tr.clips.numItems; k++) { var c = tr.clips[k]; if (Z$.fr(c.start) >= Z$.F0) { c.disabled = false; Z$.parado(c); n++; } }
  return { tirados: tir, webcamResetadas: n, cont: Z$.contagem(s) };
};
Z$.clipAt = function (tr, f) { for (var k = 0; k < tr.clips.numItems; k++) if (Math.abs(Number(tr.clips[k].start.ticks) - f * Z$.TPS) < Z$.TPS / 2) return tr.clips[k]; return null; };
Z$.keys = function (c, keys, mn) {
  var m = Z$.comp(c, mn || "AE.ADBE Motion"), P = m.properties[0], Sc = m.properties[1];
  P.setTimeVarying(true); Sc.setTimeVarying(true);
  var ip = c.inPoint.seconds;
  for (var k = 0; k < keys.length; k++) { var kk = keys[k], tt = Z$.ts(ip + kk[0]); Sc.addKey(tt); Sc.setValueAtKey(tt, kk[1], true); P.addKey(tt); P.setValueAtKey(tt, [kk[2], kk[3]], true); }
};
// coloca uma copia do nest na faixa (in = start), trazendo o audio para uma faixa temporaria
Z$.poe = function (tr, pi, f0, f1, log, tag) {
  var c = null;
  for (var tent = 0; tent < 3 && !c; tent++) {
    pi.setInPoint(String((f0 + tent) * Z$.TPS), 4); pi.setOutPoint(String(f1 * Z$.TPS + Z$.TPS), 4);
    tr.overwriteClip(pi, Z$.tm(f0)); pi.clearInPoint(); pi.clearOutPoint();
    c = Z$.clipAt(tr, f0); if (!c) break;
    if (Math.abs(Number(c.end.ticks) - f1 * Z$.TPS) > Z$.TPS / 2) c.end = Z$.tm(f1);
    if (Math.abs(Number(c.inPoint.ticks) - f0 * Z$.TPS) > Z$.TPS / 2) { log.push(tag + ":in " + c.inPoint.seconds); c.remove(false, false); c = null; }
  }
  if (!c) log.push(tag + ":sem clipe");
  return c;
};
Z$.limpaAudio = function (s, q, nA) { var rem = 0; for (var t = s.audioTracks.numTracks - 1; t >= nA; t--) { var tr = s.audioTracks[t]; for (var k = tr.clips.numItems - 1; k >= 0; k--) { tr.clips[k].remove(false, false); rem++; } q.removeAudioTrack(t); } return rem; };
// 2) zooms do plano (V3 gameplay / V4 webcam cheia) + webcam do canto na V4 por cima dos destaques
Z$.run = function (i0, i1) {
  var s = Z$.seq(), q = Z$.qseq(), nA = s.audioTracks.numTracks;
  q.addTracks(0, 0, 1, 1, nA); if (s.audioTracks.numTracks != nA + 1) return { erro: "faixa temporaria" };
  for (var t = 0; t < nA; t++) s.audioTracks[t].setLocked(1);
  var piG = __findProjectItem(__findSequence("_nest gameplay").sequenceID), piW = __findProjectItem(__findSequence("_nest webcam").sequenceID);
  var log = [], feitos = 0, cams = 0;
  for (var i = i0; i < Math.min(i1, PLANO.length); i++) {
    var z = PLANO[i];
    var c = Z$.poe(s.videoTracks[z.faixa == 'g' ? 2 : 3], z.faixa == 'g' ? piG : piW, z.f0, z.f1, log, "z" + i);
    if (!c) continue;
    Z$.keys(c, z.keys); feitos++;
    if (z.canto) Z$.crop(q, c, z.f0, log, "s" + i);
    if (z.tipo == 'dest') { // webcam do canto por cima (o zoom da V3 cobre a V2)
      var w = Z$.poe(s.videoTracks[3], piW, z.f0, z.f1, log, "w" + i);
      if (w) {
        if (z.wkeys) Z$.keys(w, z.wkeys); else { var m = Z$.comp(w, "AE.ADBE Motion"); m.properties[0].setValue(Z$.WC.p, true); m.properties[1].setValue(Z$.WC.s, true); }
        var qi = null, qt = q.getVideoTrackAt(3);
        for (var k = 0; k < qt.numItems; k++) { var it = qt.getItemAt(k); if (it && it.start && Math.abs(Number(it.start.ticks) - z.f0 * Z$.TPS) < Z$.TPS / 2) qi = it; }
        if (qi) qi.addVideoEffect(qe.project.getVideoEffectByName("Crop (Legacy)"));
        var cr = Z$.comp(w, "AE.ADBE AECrop"); if (cr) { for (var k = 0; k < 4; k++) cr.properties[k].setValue(Z$.WC.crop[k], true); cams++; } else log.push("w" + i + ":sem crop");
      }
    }
  }
  var rem = Z$.limpaAudio(s, q, nA);
  for (var t = 0; t < s.audioTracks.numTracks; t++) s.audioTracks[t].setLocked(0);
  return { feitos: feitos, webcamDest: cams, audioTirado: rem, cont: Z$.contagem(s), log: log };
};
// 3) esconde a webcam do canto nos zooms com esconde=true
Z$.webcam = function () {
  var s = Z$.seq(), q = Z$.qseq(), qt = q.getVideoTrackAt(1), R = [];
  for (var i = 0; i < PLANO.length; i++) if (PLANO[i].esconde) { var z = PLANO[i]; if (R.length && z.f0 - R[R.length - 1][1] <= 1) R[R.length - 1][1] = z.f1; else R.push([z.f0, z.f1]); }
  for (var r = 0; r < R.length; r++) { qt.razor(Z$.tc(R[r][0])); qt.razor(Z$.tc(R[r][1])); }
  var tr = s.videoTracks[1], off = 0;
  for (var k = 0; k < tr.clips.numItems; k++) { var c = tr.clips[k], mid = (Number(c.start.ticks) + Number(c.end.ticks)) / 2 / Z$.TPS;
    if (mid < Z$.F0) continue;
    for (var r = 0; r < R.length; r++) if (mid > R[r][0] && mid < R[r][1]) { c.disabled = true; off++; break; } }
  return { trechos: R.length, pedacos: tr.clips.numItems, desligados: off };
};
// 4) webcam zoom rapido (+ shake) nos pedacos da V2
Z$.SHP = [[0.5, 0.5], [0.5052, 0.5056], [0.4935, 0.5028], [0.5063, 0.5028], [0.4964, 0.5074], [0.5036, 0.4963], [0.4948, 0.4917]];
Z$.SHR = [0, 1, -1, 1.5, -1, 1, -1.5];
Z$.rapido = function () {
  var s = Z$.seq(), q = Z$.qseq(), qt = q.getVideoTrackAt(1), log = [], n = 0, sh = 0;
  for (var i = 0; i < RAP.length; i++) { qt.razor(Z$.tc(RAP[i].f0)); qt.razor(Z$.tc(RAP[i].f1)); }
  var tr = s.videoTracks[1];
  for (var i = 0; i < RAP.length; i++) {
    var r = RAP[i], c = Z$.clipAt(tr, r.f0);
    if (!c) { log.push("r" + i + ":sem pedaco"); continue; }
    if (Math.abs(Z$.fr(c.end) - r.f1) > 0) log.push("r" + i + ":fim " + Z$.fr(c.end) + "!=" + r.f1);
    if (c.disabled) { log.push("r" + i + ":pedaco desligado"); continue; }
    Z$.keys(c, r.keys); n++;
    if (r.shake) {
      var qi = null; for (var k = 0; k < qt.numItems; k++) { var it = qt.getItemAt(k); if (it && it.start && Math.abs(Number(it.start.ticks) - r.f0 * Z$.TPS) < Z$.TPS / 2) qi = it; }
      if (!qi) { log.push("r" + i + ":sem item QE"); continue; }
      if (!Z$.comp(c, "AE.ADBE Geometry")) qi.addVideoEffect(qe.project.getVideoEffectByName("Transform"));
      var g = Z$.comp(c, "AE.ADBE Geometry"); if (!g) { log.push("r" + i + ":sem Transform"); continue; }
      var P = null, Ro = null;
      for (var k = 0; k < g.properties.numItems; k++) { if (g.properties[k].displayName == "Position") P = g.properties[k]; if (g.properties[k].displayName == "Rotation") Ro = g.properties[k]; }
      P.setTimeVarying(true); Ro.setTimeVarying(true);
      var ip = c.inPoint.seconds, nk = 16; // tremor durante o crescimento (~0,5 s)
      for (var f = 0; f <= nk; f++) { var tt = Z$.ts(ip + f / 30), j = (f == nk) ? 0 : f % 7;
        P.addKey(tt); P.setValueAtKey(tt, Z$.SHP[j], true); Ro.addKey(tt); Ro.setValueAtKey(tt, Z$.SHR[j], true); }
      sh++;
    }
  }
  return { rapidos: n, shakes: sh, pedacosV2: tr.clips.numItems, log: log };
};

// recorte da webcam do canto numa copia da V4
Z$.crop = function (q, w, f0, log, tag) {
  var qi = null, qt = q.getVideoTrackAt(3);
  for (var k = 0; k < qt.numItems; k++) { var it = qt.getItemAt(k); if (it && it.start && Math.abs(Number(it.start.ticks) - f0 * Z$.TPS) < Z$.TPS / 2) qi = it; }
  if (qi) qi.addVideoEffect(qe.project.getVideoEffectByName("Crop (Legacy)"));
  var cr = Z$.comp(w, "AE.ADBE AECrop"); if (cr) { for (var k = 0; k < 4; k++) cr.properties[k].setValue(Z$.WC.crop[k], true); } else log.push(tag + ":sem crop");
};
// 5) cenas da webcam na V2: P parada, R rapido, I/F inteira (Position 0,5/0,5, sem crop), shake
Z$.cenas = function () {
  var s = Z$.seq(), q = Z$.qseq(), qt = q.getVideoTrackAt(1), log = [], n = { P: 0, Q: 0, R: 0, I: 0, F: 0 }, sh = 0;
  for (var i = 0; i < PECAS.length; i++) { qt.razor(Z$.tc(PECAS[i].f0)); qt.razor(Z$.tc(PECAS[i].f1)); }
  var tr = s.videoTracks[1];
  for (var i = 0; i < PECAS.length; i++) {
    var r = PECAS[i], c = Z$.clipAt(tr, r.f0);
    if (!c) { log.push("c" + i + ":sem pedaco"); continue; }
    if (Z$.fr(c.end) != r.f1) log.push("c" + i + ":fim " + Z$.fr(c.end) + "!=" + r.f1);
    if (c.disabled) { log.push("c" + i + ":desligado"); continue; }
    n[r.modo]++;
    if (r.modo == 'P') continue;
    if (r.modo == 'I' || r.modo == 'F') { var cr = Z$.comp(c, "AE.ADBE AECrop"); if (cr) for (var k = 0; k < 4; k++) cr.properties[k].setValue(0, true); }
    Z$.keys(c, r.keys);
    if (r.shake) {
      var qi = null; for (var k = 0; k < qt.numItems; k++) { var it = qt.getItemAt(k); if (it && it.start && Math.abs(Number(it.start.ticks) - r.f0 * Z$.TPS) < Z$.TPS / 2) qi = it; }
      if (!qi) { log.push("c" + i + ":sem item QE"); continue; }
      if (!Z$.comp(c, "AE.ADBE Geometry")) qi.addVideoEffect(qe.project.getVideoEffectByName("Transform"));
      var g = Z$.comp(c, "AE.ADBE Geometry"); if (!g) { log.push("c" + i + ":sem Transform"); continue; }
      var P = null, Ro = null;
      for (var k = 0; k < g.properties.numItems; k++) { if (g.properties[k].displayName == "Position") P = g.properties[k]; if (g.properties[k].displayName == "Rotation") Ro = g.properties[k]; }
      P.setTimeVarying(true); Ro.setTimeVarying(true);
      var ip = c.inPoint.seconds, nk = 16;
      for (var f = 0; f <= nk; f++) { var tt = Z$.ts(ip + f / 30), j = (f == nk) ? 0 : f % 7;
        P.addKey(tt); P.setValueAtKey(tt, Z$.SHP[j], true); Ro.addKey(tt); Ro.setValueAtKey(tt, Z$.SHR[j], true); }
      sh++;
    }
  }
  return { n: n, shakes: sh, pedacosV2: tr.clips.numItems, log: log };
};
