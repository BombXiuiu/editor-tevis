function EMPURRAR(){
// Empurra a timeline +1,95 s em cada ponto de transição (de trás para frente)
var S = null; for (var i = 0; i < app.project.sequences.numSequences; i++) if (app.project.sequences[i].name == "TIME LINE (presets)") S = app.project.sequences[i];
app.project.openSequence(S.sequenceID); app.enableQE(); var Q = qe.project.getActiveSequence();
var FT = 4233600000;
function tc(s) { var f = Math.round(s * 60); var ff = f % 60, X = Math.floor(f / 60); function p(n) { return (n < 10 ? '0' : '') + n; } return p(Math.floor(X / 3600)) + ':' + p(Math.floor(X / 60) % 60) + ':' + p(X % 60) + ':' + p(ff); }
var TS = [702.467, 538.833, 374.583, 189.383];
var LOG = [];
function tracks() { var r = []; for (var t = 0; t < S.videoTracks.numTracks; t++) r.push(['V', t, S.videoTracks[t]]); for (var t = 0; t < S.audioTracks.numTracks; t++) r.push(['A', t, S.audioTracks[t]]); return r; }
for (var k = 0; k < TS.length; k++) {
  var T = Math.round(TS[k] * 60) / 60; var Tt = Math.round(T * 60) * FT;
  var TR = tracks();
  for (var j = 0; j < TR.length; j++) {
    var tr = TR[j][2];
    for (var c = 0; c < tr.clips.numItems; c++) { var cl = tr.clips[c]; if (cl.start.ticks * 1 < Tt - FT / 2 && cl.end.ticks * 1 > Tt + FT / 2) { var qt = TR[j][0] == 'V' ? Q.getVideoTrackAt(TR[j][1]) : Q.getAudioTrackAt(TR[j][1]); qt.razor(tc(T)); LOG.push('razor ' + TR[j][0] + (TR[j][1] + 1) + '@' + tc(T)); break; } }
  }
  var nm = 0;
  TR = tracks();
  for (var j = 0; j < TR.length; j++) {
    var tr = TR[j][2];
    for (var c = tr.clips.numItems - 1; c >= 0; c--) { var cl = tr.clips[c]; if (cl.start.ticks * 1 >= Tt - FT / 2) { var o = new Time(); o.ticks = String(117 * FT); cl.move(o); nm++; } }
  }
  LOG.push('T ' + tc(T) + ' movidos ' + nm);
}
var v = [], a = []; for (var t = 0; t < S.videoTracks.numTracks; t++) v.push(S.videoTracks[t].clips.numItems); for (var t = 0; t < S.audioTracks.numTracks; t++) a.push(S.audioTracks[t].clips.numItems);
// ordem e sobreposição
var bad = 0; var TR = tracks(); for (var j = 0; j < TR.length; j++) { var tr = TR[j][2]; for (var c = 1; c < tr.clips.numItems; c++) { if (tr.clips[c].start.ticks * 1 < tr.clips[c - 1].end.ticks * 1 - FT / 2) bad++; } }
return ({ log: LOG, v: v, a: a, sobrepostos: bad, fim: S.end / 254016000000 });

}