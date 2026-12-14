// molde: impacto fecha em opacidade 0 + preset TRANSICAO DE RISER (editor 2, 13/12)
function molde14(P,M){
  var log=[];P.openSequence(M.sequenceID);app.enableQE();var q=qe.project.getActiveSequence();
  var V1=M.videoTracks[0],V2=M.videoTracks[1],A1=M.audioTracks[0],A2=M.audioTracks[1];
  function lockA(x){for(var t=0;t<M.audioTracks.numTracks;t++)M.audioTracks[t].setLocked(x);}
  function lockV(x){for(var t=0;t<M.videoTracks.numTracks;t++)M.videoTracks[t].setLocked(x);}
  function opKeys(c,a){var pr=prop13(comp13(c,"AE.ADBE Opacity"),"Opacity");var d=c.end.seconds-c.start.seconds;keys13(pr,c.inPoint.seconds,[[0,a],[d-1/60,0]]);}
  // impacto
  var im=clipAt13(V2,101.45);if(im&&im.name.indexOf("Adjustment")==0){opKeys(im,80);log.push("impacto 80 -> 0");}
  // transicao de riser em 197 (corte)
  var T=197;
  if(!clipAt13(V2,T-0.033)){
    var a=clipAt13(V1,51.88),b=clipAt13(V1,54.53),cm=clipAt13(V1,111.683);
    lockA(1);placeStill13(V1,a.projectItem,195,a.inPoint.seconds,2);placeStill13(V1,b.projectItem,T,b.inPoint.seconds,1.5);
    prop13(comp13(clipAt13(V1,195),"AE.ADBE Motion"),"Scale").setValue(prop13(comp13(a,"AE.ADBE Motion"),"Scale").getValue(),true);
    prop13(comp13(clipAt13(V1,T),"AE.ADBE Motion"),"Scale").setValue(prop13(comp13(b,"AE.ADBE Motion"),"Scale").getValue(),true);
    var f=placeStill13(V2,cm.projectItem,T-0.033,cm.inPoint.seconds,0.317);lockA(0);opKeys(clipAt13(V2,T-0.033),100);
    lockV(1);var r=place13(A1,findItem13(P.rootItem,"suspenseshorts.mp3"),T+0.083-1.2,0,1.2);level13(r).setValue(val13(-3.8),true);
    var fl=place13(A2,findItem13(P.rootItem,"CâmeraFlash.mp3"),T,0.117,0.55);level13(fl).setValue(val13(-2.7),true);lockV(0);
    var m=M.markers.createMarker(195);m.name="TRANSIÇÃO DE RISER (riser + flash branco)";
    m.comments="MOMENTO: ESTRUTURA (editor 2, 13/12, 12-12 Tevis 5:43 e 8:08)\nQUANDO: as cenas são muito diferentes: ele FECHA um assunto numa cena e COMEÇA outro na próxima. Ele chama de \"transição de riser\".\nCUIDADO: é enjoativa. Poucas por vídeo, só nas viradas grandes.\nCOMO: riser (suspenseshorts) terminando no corte + UMA cor sólida branca começando 2 frames antes do corte, ~0,32 s, com FADE OUT (100 > 0; ele usa Cross Dissolve), nunca flash seco + som CâmeraFlash no corte.";
    log.push("transicao de riser criada");}
  var mk=M.markers.getFirstMarker();while(mk){if(mk.name.indexOf("IMPACTO")==0&&String(mk.comments).indexOf("opacidade")<0)mk.comments=mk.comments+"\n\nOPACIDADE (editor 2, 13/12): a camada de ajuste começa visível (~80-100) e o ÚLTIMO keyframe de opacidade é 0, no fim da camada. Sem isso o efeito acaba seco.";mk=M.markers.getNextMarker(mk);}
  return log;}
