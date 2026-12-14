// funcoes de edicao (13/12)
function T13(s){var t=new Time();t.seconds=s;return t;}
function val13(d){return Math.pow(10,(d-15)/20);}
function db13(v){return 20*Math.log(v)/Math.LN10+15;}
function cuts13(N){var a=[];var tr=N.audioTracks[1];for(var c=0;c<tr.clips.numItems;c++)a.push(tr.clips[c].start.seconds);a.sort(function(x,y){return x-y;});return a;}
function next13(C,t){for(var i=0;i<C.length;i++)if(C[i]>t+0.05)return C[i];return 99999;}
function comp13(cl,mn){for(var j=0;j<cl.components.numItems;j++)if(cl.components[j].matchName==mn)return cl.components[j];return null;}
function prop13(co,name){for(var p=0;p<co.properties.numItems;p++)if(co.properties[p].displayName==name)return co.properties[p];return null;}
function keys13(pr,base,kv){ if(pr.isTimeVarying())pr.setTimeVarying(false); pr.setTimeVarying(true);
  for(var i=0;i<kv.length;i++){var t=T13(base+kv[i][0]);pr.addKey(t);pr.setValueAtKey(t,kv[i][1],true);} }
function level13(cl){var co=cl.components[0];return prop13(co,"Level");}
function clipAt13(tr,st){for(var c=0;c<tr.clips.numItems;c++)if(Math.abs(tr.clips[c].start.seconds-st)<0.02)return tr.clips[c];return null;}
// fade de audio: mantem o nivel ate t0 (tempo da timeline) e desce ate -50 dB no fim do clipe
function fade13(cl,t0){var pr=level13(cl);var L=db13(pr.getValue());var b=cl.inPoint.seconds-cl.start.seconds;
  var e=cl.end.seconds;if(t0<cl.start.seconds)t0=cl.start.seconds;
  keys13(pr,b,[[t0,val13(L)],[e-0.02,val13(-50)]]);return L;}
function findItem13(it,nm){for(var i=0;i<it.children.numItems;i++){var c=it.children[i];if(c.name==nm)return c;if(c.type==2){var r=findItem13(c,nm);if(r)return r;}}return null;}
// coloca um item do projeto numa faixa (audio ou video) a partir de inPt por dur segundos
function place13(tr,pi,st,inPt,dur){ pi.setInPoint(T13(inPt).ticks,4); pi.setOutPoint(T13(inPt+dur).ticks,4);
  tr.overwriteClip(pi,T13(st).ticks); pi.clearInPoint?pi.clearInPoint():0; pi.clearOutPoint?pi.clearOutPoint():0;
  var cl=clipAt13(tr,st); if(cl && Math.abs(cl.end.seconds-(st+dur))>0.02){cl.end=T13(st+dur);} return cl; }
// coloca imagem/camada de ajuste com duracao curta (in/out no item ANTES do overwrite) e confere que so entrou 1 clipe
function placeStill13(tr,pi,st,inPt,dur){ var n0=tr.clips.numItems;
  pi.setInPoint(T13(inPt).ticks,4); pi.setOutPoint(T13(inPt+dur).ticks,4);
  tr.overwriteClip(pi,T13(st).ticks); pi.clearInPoint?pi.clearInPoint():0; pi.clearOutPoint?pi.clearOutPoint():0;
  var cl=clipAt13(tr,st); if(cl && Math.abs(cl.end.seconds-(st+dur))>0.02){cl.end=T13(st+dur);}
  if(tr.clips.numItems!=n0+1) throw new Error("placeStill13: faixa tinha "+n0+" clipes e ficou com "+tr.clips.numItems);
  return cl; }
function qeItem13(qtr,st){var n=qtr.numItems;for(var k=0;k<n;k++){var it=qtr.getItemAt(k);try{if(it.type!="Empty"&&Math.abs(Number(it.start.secs)-st)<0.02)return it;}catch(e){}}return null;}
