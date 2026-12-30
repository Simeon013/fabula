// node son.js cle : rejoue les vrais sons du jeu aux mêmes instants -> cle.wav
const {chromium}=require('playwright');const fs=require('fs');const k=process.argv[2];
(async()=>{const J=JSON.parse(fs.readFileSync(k+'.json'));const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(d=>{const O=window.OfflineAudioContext;window.AudioContext=window.webkitAudioContext=function(){return window.OFF=new O(2,Math.ceil(44100*d),44100)}},J.dur);
await p.goto('http://localhost:8765/sfx.js');await p.setContent('<p>');await p.addScriptTag({url:'http://localhost:8765/sfx.js'});
const r=await p.evaluate(async L=>{SFX.on=true;SFX.setVol(1);const by={};for(const[t,f,a]of L){const q=Math.max(1,Math.round(t/1000*44100/128))*128/44100;(by[q]=by[q]||[]).push([f,a])}
SFX.setVol(1);window.SFX_DEBUG=true;const c=(()=>{const n=SFX.pas;SFX.pas();return OFF})();const res=c.resume.bind(c);c.resume=()=>Promise.resolve();
for(const q in by)c.suspend(+q).then(()=>{for(const[f,a]of by[q])try{SFX[f](...a)}catch(e){}res()});
const B=await c.startRendering();let mx=0;const L0=B.getChannelData(0),R=B.getChannelData(1),o=new Int16Array(L0.length*2);for(let i=0;i<L0.length;i++){mx=Math.max(mx,Math.abs(L0[i]));o[2*i]=Math.max(-1,Math.min(1,L0[i]))*32767;o[2*i+1]=Math.max(-1,Math.min(1,R[i]))*32767}
const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return[mx,btoa(s)]},J.log);
fs.writeFileSync(k+'.pcm',Buffer.from(r[1],'base64'));console.log(k,'sons',J.log.length,J.log.map(l=>(l[0]/1000).toFixed(1)+l[1]).join(' '),'max',r[0].toFixed(2));await b.close()})()
