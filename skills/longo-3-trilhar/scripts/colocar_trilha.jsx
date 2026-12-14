// colocar_trilha.jsx (12-12 Tevis, 13/12): coloca a trilha de <D13>trilha.txt (linhas ini|fim|in|level_dB|arquivo)
// em 2 faixas novas no fim, alternando, com entrada 'cheguei' (+10 dB 0,7 s -> corpo em 1,5 s), troca de 0,5 s e saida.
// Precisa de lib_dump.jsx + lib_colocar.jsx carregados antes. Uso: var log=trilha14(app.project, <sequencia nova>);
// coloca a trilha (plano em trilha.txt) em 2 faixas novas no fim, alternando, com entrada "cheguei" e saidas
function trilha14(P,N){
  var log=[];app.enableQE();P.openSequence(N.sequenceID);var q=qe.project.getActiveSequence();
  var f=new File(D13+"trilha.txt");f.encoding="UTF-8";f.open("r");var L=f.read().split("\n");f.close();
  var R=[];for(var i=0;i<L.length;i++){if(!L[i])continue;var a=L[i].split("|");R.push({ini:parseFloat(a[0]),fim:parseFloat(a[1]),inp:parseFloat(a[2]),lv:parseFloat(a[3]),arq:a[4]});}
  // faixas novas no fim
  var nA=N.audioTracks.numTracks;var before=[];for(var t=0;t<nA;t++)before.push(N.audioTracks[t].clips.numItems);
  q.addTracks(0,0,2,1,nA);
  if(N.audioTracks.numTracks!=nA+2)throw "faixas nao criadas: "+N.audioTracks.numTracks;
  for(var t=0;t<nA;t++)if(N.audioTracks[t].clips.numItems!=before[t])throw "faixa A"+(t+1)+" mudou ao criar faixas";
  // importar
  var bin=null;for(var i=0;i<P.rootItem.children.numItems;i++)if(P.rootItem.children[i].name=="TRILHA")bin=P.rootItem.children[i];
  if(!bin)bin=P.rootItem.createBin("TRILHA");
  function byPath(it,p){for(var i=0;i<it.children.numItems;i++){var c=it.children[i];if(c.type==2){var r=byPath(c,p);if(r)return r;}else{try{if(c.getMediaPath()==p)return c;}catch(e){}}}return null;}
  var need=[];var seen={};for(var i=0;i<R.length;i++){if(seen[R[i].arq])continue;seen[R[i].arq]=1;if(!byPath(P.rootItem,R[i].arq))need.push(R[i].arq);}
  if(need.length)P.importFiles(need,true,bin,false);
  for(var t=0;t<N.videoTracks.numTracks;t++)N.videoTracks[t].setLocked(1);
  for(var t=0;t<nA;t++)N.audioTracks[t].setLocked(1);
  for(var i=0;i<R.length;i++){var r=R[i];var pi=byPath(P.rootItem,r.arq);if(!pi){log.push("sem item "+r.arq);continue;}
    var nx=(i+1<R.length)?R[i+1]:null;var cont=nx&&Math.abs(nx.ini-r.fim)<0.02;
    var dur=r.fim-r.ini+(cont?0.5:0);var tr=N.audioTracks[nA+(i%2)];
    var c=place13(tr,pi,r.ini,r.inp,dur);var lv=level13(c);var b=c.inPoint.seconds;var d=c.end.seconds-c.start.seconds;
    var prev=(i>0)?R[i-1]:null;var after=prev&&Math.abs(prev.fim-r.ini)<0.02;var kv=[];
    if(i==0){kv.push([0,val13(-40)]);kv.push([0.5,val13(r.lv)]);}
    else{kv.push([0,val13(r.lv+10)]);kv.push([0.7,val13(r.lv+10)]);kv.push([2.2,val13(r.lv)]);}
    if(!nx){kv.push([d-2,val13(r.lv)]);kv.push([d-0.02,val13(-40)]);}
    else if(cont){kv.push([d-0.5,val13(r.lv)]);kv.push([d-0.02,val13(-40)]);}
    else{kv.push([d-0.3,val13(r.lv)]);kv.push([d-0.02,val13(-40)]);}
    var kk=[];for(var k=0;k<kv.length;k++)if(kv[k][0]>=0&&kv[k][0]<=d&&(kk.length==0||kv[k][0]>kk[kk.length-1][0]+0.01))kk.push(kv[k]);
    keys13(lv,b,kk);}
  for(var t=0;t<N.videoTracks.numTracks;t++)N.videoTracks[t].setLocked(0);
  for(var t=0;t<N.audioTracks.numTracks;t++)N.audioTracks[t].setLocked(0);
  for(var t=0;t<nA;t++)if(N.audioTracks[t].clips.numItems!=before[t])log.push("ATENCAO A"+(t+1)+" mudou: "+before[t]+" -> "+N.audioTracks[t].clips.numItems);
  log.push("A"+(nA+1)+": "+N.audioTracks[nA].clips.numItems+"  A"+(nA+2)+": "+N.audioTracks[nA+1].clips.numItems+"  importados "+need.length);
  return log;}
