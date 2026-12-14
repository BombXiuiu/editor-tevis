// atualiza um _MOLDE (13/12, editor 2). Precisa de lib13.jsx e lib13b.jsx carregadas.
function readParams13(){var f=new File(D13+"shake_params.txt");f.encoding="UTF-8";f.open("r");var L=f.read().split("\n");f.close();
  var o={CS:[],UK:[],SC:[]};for(var i=0;i<L.length;i++){var a=L[i].split("|");if(a[0]=="CS"||a[0]=="UK")o[a[0]].push(a);else if(a[0]=="SC")o.SC.push([parseFloat(a[1]),parseFloat(a[2])]);else o[a[0]]=a;}return o;}
function marker13(M,t,name,txt){var m=M.markers.createMarker(t);m.name=name;m.comments=txt;return m;}
function molde13(P,M,opt){
  var log=[];P.openSequence(M.sequenceID);app.enableQE();var q=qe.project.getActiveSequence();
  var V1=M.videoTracks[0],V2=M.videoTracks[1],A1=M.audioTracks[0],A2=M.audioTracks[1],A3=M.audioTracks[2];
  function lockV(x){for(var t=0;t<M.videoTracks.numTracks;t++)M.videoTracks[t].setLocked(x);}
  function lockA(x){for(var t=0;t<M.audioTracks.numTracks;t++)M.audioTracks[t].setLocked(x);}
  var est=clipAt13(V2,77.8);var adjPI=est.projectItem,adjIn=est.inPoint.seconds;
  var img=clipAt13(V1,101.45);var imgPI=img.projectItem,imgIn=img.inPoint.seconds;
  var verm=clipAt13(M.videoTracks[3],58.8);var vermPI=verm.projectItem,vermIn=verm.inPoint.seconds;
  var slv=clipAt13(V1,83.95);var slPI=slv.projectItem;
  var awPI=clipAt13(A1,83.95).projectItem,mmPI=clipAt13(A2,83.95).projectItem;
  var nA0=M.audioTracks.numTracks;
  function adj(tr,ti,st,dur){lockA(1);var c=placeStill13(tr,adjPI,st,adjIn,dur);lockA(0);
    qeItem13(q.getVideoTrackAt(ti),st).addVideoEffect(qe.project.getVideoEffectByName("Transform"));return clipAt13(tr,st);}
  function image(st,dur,scale){lockA(1);var c=placeStill13(V1,imgPI,st,imgIn,dur);lockA(0);prop13(comp13(c,"AE.ADBE Motion"),"Scale").setValue(150,true);return c;}
  function snd(tr,pi,st,inP,dur,db){lockV(1);var c=place13(tr,pi,st,inP,dur);lockV(0);level13(c).setValue(val13(db),true);return c;}
  // 1) IMPACTO: troca a copia da imagem por camada de ajuste que cresce por igual (cima + lados)
  var old=clipAt13(V2,101.45);if(old&&old.name.indexOf("Adjustment")<0){old.remove(false,false);}
  if(!clipAt13(V2,101.45)){var c=adj(V2,1,101.45,1.15);var g=comp13(c,"AE.ADBE Geometry");
    prop13(g,"Uniform Scale").setValue(true,true);keys13(prop13(g,"Scale Height"),c.inPoint.seconds,[[0,100],[1.13,162.5]]);
    keys13(prop13(comp13(c,"AE.ADBE Opacity"),"Opacity"),c.inPoint.seconds,[[0,0],[1.13,100]]);log.push("impacto virou camada de ajuste");}
  // 2) ENTREI: Discord Entrando + shake rapido que some
  var dpi=findItem13(P.rootItem,"Discord Entrando.mp3");
  if(!clipAt13(A3,149.417)&&!clipAt13(A1,149.417))snd(A1,dpi,149.417,0,0.983,0);
  image(149.417,1.2);var s=adj(V2,1,149.417,0.7);var g=comp13(s,"AE.ADBE Geometry");var b=s.inPoint.seconds;prop13(g,"Uniform Scale").setValue(true,true);
  var OX=[0,0.022,-0.026,0.018,-0.02,0.014,-0.012,0.009,-0.007,0.005,-0.003,0.002,-0.001,0,0,0,0,0,0,0,0];
  var OY=[0,-0.016,0.02,-0.024,0.012,-0.015,0.01,-0.008,0.006,-0.004,0.003,-0.002,0.001,0,0,0,0,0,0,0,0];
  var RO=[0,2.5,-3,2.2,-1.8,1.4,-1.1,0.8,-0.6,0.4,-0.25,0.15,-0.05,0,0,0,0,0,0,0,0];
  var kp=[],kr=[];for(var i=0;i<=20;i++){kp.push([i/30,[0.5+OX[i],0.5+OY[i]]]);kr.push([i/30,RO[i]]);}
  keys13(prop13(g,"Position"),b,kp);keys13(prop13(g,"Rotation"),b,kr);keys13(prop13(g,"Scale Height"),b,[[0,108],[0.45,104],[0.7,100]]);log.push("entrei ok");
  // 3) BANIDO: piscada vermelha unica + Banido + Soco 1
  image(186,1.5);lockA(1);var v=placeStill13(V2,vermPI,186,vermIn,0.95);lockA(0);
  keys13(prop13(comp13(v,"AE.ADBE Opacity"),"Opacity"),v.inPoint.seconds,[[0,0],[0.233,80],[0.93,0]]);
  snd(A1,findItem13(P.rootItem,"Banido.mp3"),186,0,1.05,-5);var so=snd(A2,findItem13(P.rootItem,"Soco 1.mp3"),186,0,1.2,-4);
  keys13(level13(so),so.inPoint.seconds-so.start.seconds,[[186.7,val13(-4)],[187.18,val13(-50)]]);log.push("banido ok");
  // 4) EMOCAO MUITO FORTE: video com zoom lento + Camera Shake, speed line por cima, Anime Wow + MagicMoFlare
  var o=readParams13();var e=image(190,2.4);var ms=prop13(comp13(e,"AE.ADBE Motion"),"Scale");var base=ms.getValue();var kv=[];
  for(var i=0;i<o.SC.length;i++){if(o.SC[i][0]>=0)kv.push([o.SC[i][0],base*o.SC[i][1]/100]);}if(kv[0][0]>0)kv.unshift([0,base*1.0]);
  keys13(ms,e.inPoint.seconds,kv);
  qeItem13(q.getVideoTrackAt(0),190).addVideoEffect(qe.project.getVideoEffectByName("Camera Shake"));e=clipAt13(V1,190);
  var cs=comp13(e,"AE.Impact_Camera_Shake_FX");var nset=0;
  for(var i=0;i<o.CS.length;i++){var a=o.CS[i];var p=parseInt(a[1]);if(a[2]=="number"){try{cs.properties[p].setValue(parseFloat(a[3]),true);nset++;}catch(x){}}else if(a[2]=="boolean"){try{cs.properties[p].setValue(a[3]=="true",true);nset++;}catch(x){}}}
  lockA(1);var sl=place13(V2,slPI,190,parseFloat(o.SL[1]),2.4);lockA(0);
  qeItem13(q.getVideoTrackAt(1),190).addVideoEffect(qe.project.getVideoEffectByName("Ultra Key"));sl=clipAt13(V2,190);var uk=comp13(sl,"AE.ADBE Ultra Key");
  for(var i=0;i<o.UK.length;i++){var a=o.UK[i];var p=parseInt(a[1]);try{if(a[4]){var cc=a[4].split(",");uk.properties[p].setColorValue(parseInt(cc[0]),parseInt(cc[1]),parseInt(cc[2]),parseInt(cc[3]),true);}else if(a[2]=="number")uk.properties[p].setValue(parseFloat(a[3]),true);else if(a[2]=="boolean")uk.properties[p].setValue(a[3]=="true",true);}catch(x){}}
  snd(A1,awPI,190,parseFloat(o.AW[1]),3.6,parseFloat(o.AW[3]));snd(A2,mmPI,190,parseFloat(o.MM[1]),parseFloat(o.MM[2]),parseFloat(o.MM[3]));
  log.push("emocao forte ok (camera shake "+nset+" valores)");
  // faixas de audio novas criadas por video com audio: apagar
  while(M.audioTracks.numTracks>nA0){var tr=M.audioTracks[M.audioTracks.numTracks-1];while(tr.clips.numItems)tr.clips[0].remove(false,false);q.removeAudioTrack(M.audioTracks.numTracks-1);log.push("tirei faixa de audio extra");}
  // 5) fichas
  marker13(M,149.417,"ENTREI (Discord Entrando + shake)","MOMENTO: FALA (editor 2, 13/12)\nQUANDO: ele diz \"entrei\" (entrei no servidor, entrei na chamada) ou alguem entra na chamada dele. Olhe o contexto do video; nao precisa ser so chamada.\nCOMO: som Discord Entrando na palavra + shake rapido e forte que some em ~0,7 s (camada de ajuste com Transform tremendo e voltando ao normal).\nE sonoplastia: quanto mais ambientacao, melhor.");
  marker13(M,186,"BANIDO (vermelho 1 piscada + Soco 1 + Banido)","MOMENTO: JOGO (editor 2, 13/12)\nQUANDO: ele diz \"banido\", \"foi banido\", \"vou ser banido\", \"serem banidas\". O som Banido (voz dizendo banido) entra NA palavra.\nCOMO: piscada vermelha UNICA (0 > 80 > 0 em 0,95 s) + Soco 1, que da o impacto.\nNAO usar o ERRADO (vermelho piscando + Resposta Errada): esse e so para quando ele erra algo (quiz, perdeu).");
  marker13(M,190,"EMOCAO MUITO FORTE (shake + speed line)","MOMENTO: EMOCAO (editor 2, 13/12)\nQUANDO: emocao muito forte, ex.: \"elas vao receber os MELHORES pets do jogo\" (1:37 do 12-12 Tevis).\nCOMO: 2 camadas. V1 = o video (webcam em tela cheia no exemplo dele) com zoom lento 100 > 112 e Camera Shake (Master 30, Speed 140). V2 = speed line de anime por cima (Ultra Key).\nSONS: Anime Wow (+9,3 dB) + MagicMoFlare.\nTermina no fim da cena (proximo corte); os sons que passam do corte descem em fade.");
  var mk=M.markers.getFirstMarker();while(mk){var nm=mk.name;
    if(nm.indexOf("ESTICADA (percebe")==0&&String(mk.comments).indexOf("13/12")<0)mk.comments=mk.comments+"\n\nDURACAO (editor 2, 13/12): a esticada vai ate o FIM DA CENA (proximo corte) e continua esticando ate la. Se a cena for maior que o molde, estenda a camada e coloque o ultimo keyframe no corte (sem parar no meio).";
    if(nm.indexOf("IMPACTO")==0&&String(mk.comments).indexOf("13/12")<0)mk.comments=mk.comments+"\n\nCORRECAO (editor 2, 13/12): o zoom cresce para CIMA e para os LADOS ao mesmo tempo (Uniform Scale ligado, 100 > 162,5 em 1,13 s). Camada de ajuste: copie e cole por cima da cena. Termina no proximo corte; o som de impacto desce em fade (~2,3 s) para nao invadir a proxima cena.";
    if(nm.indexOf("CERTO (verde) | ERRADO")==0&&String(mk.comments).indexOf("13/12")<0)mk.comments=mk.comments+"\n\n(editor 2, 13/12) ERRADO e so quando ele erra algo (quiz, perdeu). Para \"banido\" use o BANIDO.";
    mk=M.markers.getNextMarker(mk);}
  return log;}
