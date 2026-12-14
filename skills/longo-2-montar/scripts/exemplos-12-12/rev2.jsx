// revisao 2 (13/12): impactos fecham com opacidade 0, shakes sem esticar/borda, flash com fade, 2 impactos novos
function rev2(P,N){
  var log=[];app.enableQE();P.openSequence(N.sequenceID);var q=qe.project.getActiveSequence();
  var C=cuts13(N);
  function opKeys(c,a){var pr=prop13(comp13(c,"AE.ADBE Opacity"),"Opacity");var d=c.end.seconds-c.start.seconds;keys13(pr,c.inPoint.seconds,[[0,a],[d-1/60,0]]);}
  // 1) impactos: abrem em 80 e fecham em 0 no ultimo keyframe
  for(var t=4;t<N.videoTracks.numTracks;t++){var tr=N.videoTracks[t];for(var k=0;k<tr.clips.numItems;k++){var c=tr.clips[k];if(c.name!="Adjustment Layer")continue;
    var g=comp13(c,"AE.ADBE Geometry");if(!g)continue;var sh=g.properties[3];if(!sh.isTimeVarying())continue;var ks=sh.getKeys();if(!ks||ks.length<2)continue;
    if(Math.abs(sh.getValueAtKey(ks[ks.length-1])-162.5)>0.5)continue;
    var op=prop13(comp13(c,"AE.ADBE Opacity"),"Opacity");var ok=op.isTimeVarying()?op.getKeys():null;
    if(ok&&ok.length&&op.getValueAtKey(ok[0])>0&&op.getValueAtKey(ok[ok.length-1])<1){log.push("impacto "+c.start.seconds.toFixed(2)+" ja certo (seu)");continue;}
    opKeys(c,80);log.push("impacto "+c.start.seconds.toFixed(2)+" agora 80 -> 0");}}
  // 2) shakes com Camera Shake: sem esticar e sem borda preta
  var o=readParams13();
  for(var t=4;t<N.videoTracks.numTracks;t++){var tr=N.videoTracks[t];for(var k=0;k<tr.clips.numItems;k++){var c=tr.clips[k];var cs=comp13(c,"AE.Impact_Camera_Shake_FX");if(!cs||c.name!="Adjustment Layer")continue;
    var g=comp13(c,"AE.ADBE Geometry");if(g){g.properties[2].setValue(true,true);if(g.properties[3].isTimeVarying())g.properties[3].setTimeVarying(false);g.properties[3].setValue(100,true);}
    for(var i=0;i<o.CS.length;i++){var a=o.CS[i];var p=parseInt(a[1]);if(p<3||p>38)continue;try{if(a[2]=="number")cs.properties[p].setValue(parseFloat(a[3]),true);else if(a[2]=="boolean")cs.properties[p].setValue(a[3]=="true",true);}catch(x){}}
    prop13(comp13(c,"AE.ADBE Motion"),"Scale").setValue(112,true);log.push("shake "+c.start.seconds.toFixed(2)+" corrigido");}}
  // 3) flash da transicao: uma cor solida so, com fade out
  var v7=N.videoTracks[6];var mats=[];for(var k=0;k<v7.clips.numItems;k++)if(v7.clips[k].name=="Color Matte")mats.push(v7.clips[k]);
  for(var i=0;i<mats.length;i++){var a=mats[i];if(!a)continue;var nx=(i+1<mats.length)?mats[i+1]:null;
    if(nx&&Math.abs(nx.start.seconds-a.end.seconds)<0.02){var e=nx.end.seconds;nx.remove(false,false);mats[i+1]=null;var tt=new Time();tt.seconds=e;a.end=tt;log.push("flash "+a.start.seconds.toFixed(2)+": 2 cores viraram 1");}
    var tq=q.getVideoTrackAt(6);var hasDis=false;for(var j=0;j<tq.numTransitions;j++){var x=tq.getTransitionAt(j);if(x.name&&Math.abs(x.start.secs-a.start.seconds)<0.05)hasDis=true;}
    if(!hasDis){opKeys(a,100);log.push("flash "+a.start.seconds.toFixed(2)+" com fade out");}}
  // 4) impactos novos
  var adjPI=findItem13(P.rootItem,"Adjustment Layer"),imp=findItem13(P.rootItem,"Impacto.mp3");
  var novos=[769.767,825.85];
  for(var n=0;n<novos.length;n++){var t0=novos[n];var best=t0;for(var i=0;i<C.length;i++)if(Math.abs(C[i]-t0)<0.35)best=C[i];
    var t1=next13(C,best);var dur=Math.min(t1-best,2.5);if(dur<0.5)dur=Math.min(1.15,dur+1);
    var tv=-1;for(var t=4;t<N.videoTracks.numTracks&&tv<0;t++){var tr=N.videoTracks[t],free=true;for(var k=0;k<tr.clips.numItems;k++){var c=tr.clips[k];if(c.start.seconds<best+dur-0.01&&c.end.seconds>best+0.01)free=false;}if(free)tv=t;}
    if(tv<0){log.push("sem faixa livre "+best);continue;}
    for(var t=0;t<N.audioTracks.numTracks;t++)N.audioTracks[t].setLocked(1);
    var c=placeStill13(N.videoTracks[tv],adjPI,best,3600,dur);for(var t=0;t<N.audioTracks.numTracks;t++)N.audioTracks[t].setLocked(0);
    qeItem13(q.getVideoTrackAt(tv),best).addVideoEffect(qe.project.getVideoEffectByName("Transform"));c=clipAt13(N.videoTracks[tv],best);
    var g=comp13(c,"AE.ADBE Geometry");g.properties[2].setValue(true,true);keys13(g.properties[3],c.inPoint.seconds,[[0,100],[1.13,162.5]]);opKeys(c,80);
    var ta=-1;for(var t=3;t<N.audioTracks.numTracks&&ta<0;t++){var tr=N.audioTracks[t],free=true;for(var k=0;k<tr.clips.numItems;k++){var x=tr.clips[k];if(x.start.seconds<best+2.35&&x.end.seconds>best)free=false;}if(free)ta=t;}
    if(ta<0){log.push("sem faixa de audio "+best);continue;}
    for(var t=0;t<N.videoTracks.numTracks;t++)N.videoTracks[t].setLocked(1);
    var s=place13(N.audioTracks[ta],imp,best,0.067,2.35);for(var t=0;t<N.videoTracks.numTracks;t++)N.videoTracks[t].setLocked(0);
    var lv=level13(s);keys13(lv,s.inPoint.seconds-s.start.seconds,[[best,val13(-2)],[best+2.33,val13(-50)]]);
    log.push("impacto novo "+best.toFixed(3)+" ate "+(best+dur).toFixed(3)+" V"+(tv+1)+" A"+(ta+1));}
  return log;}
