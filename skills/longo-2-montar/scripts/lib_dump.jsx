// lib do dia 13/12 (revisao do editor 2)
// pasta de trabalho: defina D13_PASTA (com \\ no fim) ANTES do $.evalFile; sem isso usa a Temp do Windows
var D13 = (typeof D13_PASTA != "undefined") ? D13_PASTA : (Folder.temp.fsName + "\\");
function proj13(name){ for (var i=0;i<app.projects.numProjects;i++){ if (String(app.projects[i].path).indexOf(name)>=0) return app.projects[i]; } return null; }
function seq13(P,n){ for (var i=0;i<P.sequences.numSequences;i++) if (P.sequences[i].name==n) return P.sequences[i]; return null; }
function ser13(v){ if(v===null||v===undefined)return "null"; if(typeof v=="number")return (Math.round(v*10000)/10000).toString(); if(typeof v=="boolean"||typeof v=="string")return String(v); if(v.length!==undefined){var a=[];for(var i=0;i<v.length;i++)a.push(ser13(v[i]));return "["+a.join(";")+"]";} return String(v); }
function dump13(S,file,t0,t1){ var L=[];
 for(var g=0;g<2;g++){var TT=g?S.audioTracks:S.videoTracks;var tag=g?"A":"V";
  for(var t=0;t<TT.numTracks;t++){var tr=TT[t];
   for(var c=0;c<tr.clips.numItems;c++){var cl=tr.clips[c];var st=cl.start.seconds,en=cl.end.seconds;if(en<t0||st>t1)continue;
    L.push("CLIP|"+tag+(t+1)+"|"+st.toFixed(3)+"|"+en.toFixed(3)+"|"+cl.inPoint.seconds.toFixed(3)+"|"+cl.name+"|dis="+(cl.disabled?1:0));
    for(var j=0;j<cl.components.numItems;j++){var co=cl.components[j];
     for(var p=0;p<co.properties.numItems;p++){var pr=co.properties[p];var s="";
      try{if(pr.isTimeVarying()){var ks=pr.getKeys();var a=[];if(ks){for(var q=0;q<ks.length;q++){a.push((ks[q].seconds-cl.inPoint.seconds).toFixed(3)+"="+ser13(pr.getValueAtKey(ks[q])));}}s="K:"+a.join(" ");}else{s=ser13(pr.getValue());}}catch(e){s="?";}
      L.push("  "+co.displayName+"/"+co.matchName+"/"+p+"/"+pr.displayName+"="+s);}}}}}
 var f=new File(file);f.encoding="UTF-8";f.open("w");f.write(L.join("\n"));f.close();return L.length; }
