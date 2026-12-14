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