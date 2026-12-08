// Fabula · musique composée en code (Web Audio), aucun fichier audio.
// Gamme pentatonique de la mineur, rythme ternaire 12/8 (12 pas par mesure) :
// balafon, kalimba, basse, djembé, cloche, shaker, tambour parlant.
// Deux morceaux : « titre » (thème) et « partie » (boucle calme + couche de tension 0..1).
(function(){
let ac=null,out=null,comp=null,noiseBuf=null,cur=null,want=null,timer=null,nextT=0,step=0,bar=0,tens=0,tensCible=0,vol=.7;
try{const v=JSON.parse(localStorage.getItem("fabula-reglages")||"{}").musique;if(v!=null)vol=v/100}catch(e){}
const muet=()=>window.SFX&&!SFX.on;
const hz=m=>440*Math.pow(2,(m-69)/12);
function ctx(){if(!ac){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;ac=new C();out=ac.createGain();out.gain.value=0;
  comp=ac.createDynamicsCompressor();comp.threshold.value=-18;comp.ratio.value=3;out.connect(comp);comp.connect(ac.destination);
  noiseBuf=ac.createBuffer(1,ac.sampleRate,ac.sampleRate);const d=noiseBuf.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
 return ac}
// ---------- instruments ----------
function env(g,t,a,p,dec){g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(Math.max(.0002,p),t+a);g.gain.exponentialRampToValueAtTime(.0001,t+a+dec)}
function osc(t,{type="sine",f=440,f2=null,a=.004,dec=.3,v=.2,lp=null}={}){const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+a+dec);
 env(g,t,a,v,dec);if(lp){const fl=ac.createBiquadFilter();fl.type="lowpass";fl.frequency.value=lp;o.connect(fl);fl.connect(g)}else o.connect(g);g.connect(out);o.start(t);o.stop(t+a+dec+.05)}
function bruit(t,{ft="bandpass",f=1000,q=1,a=.002,dec=.05,v=.1}={}){const s=ac.createBufferSource(),fl=ac.createBiquadFilter(),g=ac.createGain();s.buffer=noiseBuf;fl.type=ft;fl.frequency.value=f;fl.Q.value=q;env(g,t,a,v,dec);
 s.connect(fl);fl.connect(g);g.connect(out);s.start(t,Math.random()*.8);s.stop(t+a+dec+.05)}
const I={
 balafon:(t,m,v=1)=>{const f=hz(m);osc(t,{f,dec:.32,v:.16*v});osc(t,{f:f*3.98,dec:.06,v:.035*v});osc(t,{type:"triangle",f:f*1.003,dec:.18,v:.05*v});bruit(t,{f:f*4,q:2,dec:.015,v:.05*v})},
 kalimba:(t,m,v=1)=>{const f=hz(m);osc(t,{f,a:.002,dec:.7,v:.09*v});osc(t,{f:f*5.4,dec:.07,v:.02*v})},
 basse:(t,m,v=1,d=.45)=>{osc(t,{type:"triangle",f:hz(m),a:.01,dec:d,v:.22*v,lp:600})},
 lead:(t,m,v=1,d=.4)=>{const f=hz(m);osc(t,{type:"square",f,a:.02,dec:d,v:.035*v,lp:2200});osc(t,{type:"triangle",f:f*2,a:.02,dec:d*.7,v:.02*v})},
 djB:(t,v=1)=>{osc(t,{f:95,f2:55,dec:.22,v:.32*v});bruit(t,{ft:"lowpass",f:400,dec:.06,v:.12*v})},
 djT:(t,v=1)=>{osc(t,{f:240,f2:200,dec:.1,v:.13*v});bruit(t,{f:1400,q:1.5,dec:.04,v:.1*v})},
 djS:(t,v=1)=>{bruit(t,{f:3200,q:1,dec:.06,v:.18*v});osc(t,{f:420,dec:.03,v:.05*v})},
 cloche:(t,v=1,haut=true)=>{const f=haut?1320:990;osc(t,{type:"triangle",f,dec:.09,v:.05*v});osc(t,{f:f*1.51,dec:.05,v:.025*v})},
 shaker:(t,v=1)=>bruit(t,{ft:"highpass",f:6500,a:.006,dec:.035,v:.05*v}),
 parlant:(t,f0,f1,v=1)=>{osc(t,{f:f0,f2:f1,a:.005,dec:.28,v:.2*v});bruit(t,{f:900,q:1,dec:.03,v:.05*v})},
 nappe:(t,m,d,v=1)=>{for(const k of[1,1.006]){const o=ac.createOscillator(),g=ac.createGain(),fl=ac.createBiquadFilter();o.type="sawtooth";o.frequency.value=hz(m)*k;fl.type="lowpass";fl.frequency.value=380;
  g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(.025*v,t+d*.4);g.gain.linearRampToValueAtTime(.0001,t+d);o.connect(fl);fl.connect(g);g.connect(out);o.start(t);o.stop(t+d+.05)}}
};
// gamme : la mineur pentatonique (A C D E G), degrés -> midi autour de la4
const PENTA=[0,3,5,7,10];const deg=(base,d)=>base+PENTA[((d%5)+5)%5]+12*Math.floor(d/5);
const CLOCHE=[0,2,4,5,7,9,11];// motif de cloche classique en 12/8
// ---------- morceau « partie » : boucle de 8 mesures ----------
const RP=[45,45,43,43,41,41,40,40];// la la sol sol fa fa mi mi
const OST=[[0,0],[2,2],[3,4],[5,2],[6,0],[8,2],[9,4],[11,3]];// [pas, degré relatif]
const PHR=[[[0,7],[3,9],[5,8],[6,7],[9,5]],[[0,6],[3,5],[6,4]],[[0,5],[2,6],[3,7],[6,5],[9,4]],[[0,3],[6,2]]];
const partie={pas:.205,mesures:8,jouer(t,b,s,T,seul){const r=RP[b];if(!seul){
  // kalimba en ostinato sur l'accord
  for(const[p,d]of OST)if(p===s){const base=r+24;I.kalimba(t,base+[0,3,7,10,12][d],.85)}
  // basse
  if(s===0)I.basse(t,r,1,.6);if(s===6)I.basse(t,r+7,.7,.35);if(s===9&&b%2)I.basse(t,r+12,.5,.25);
  // percussions douces toujours là
  if(s===0)I.djB(t,.5);if(s===6&&b%2)I.djT(t,.4);if(s%3===0)I.shaker(t,.5);
  // mélodie de balafon une fois sur deux tours de boucle
  if(this.tour%2===1&&b<4)for(const[p,d]of PHR[b])if(p===s)I.balafon(t,deg(57,d),.8);
  }
  // couche de tension
  if(T>.05){if(CLOCHE.includes(s))I.cloche(t,T*.9,s!==7);
   if(s===0||s===6)I.djB(t,T);if(s===3||s===4||s===9||s===10)I.djT(t,T*.9);if(s===2||s===8)I.djS(t,T*.8);
   I.shaker(t,T*.6);if(b%2===1&&s===9)I.parlant(t,200,130,T);if(b%2===1&&s===11)I.parlant(t,230,150,T*.8);
   if(s===0&&b%2===0)I.nappe(t,r+12,partie.pas*24,T)}}};
// ---------- morceau « titre » : thème de 8 mesures ----------
const RT=[45,43,40,45,41,43,41,45];
const MEL=[[[0,69,2],[3,72,2],[5,74,1],[6,76,3],[9,74,2],[11,72,1]],[[0,69,3],[3,67,3],[6,69,6]],
 [[0,76,3],[3,79,2],[5,76,1],[6,74,3],[9,72,2],[11,74,1]],[[0,76,3],[3,74,2],[5,72,1],[6,69,6]],
 [[0,72,2],[2,74,1],[3,72,2],[5,69,1],[6,67,3],[9,69,3]],[[0,72,3],[3,69,2],[5,67,1],[6,64,6]],
 [[0,69,2],[2,72,1],[3,74,2],[5,76,1],[6,79,2],[8,76,1],[9,74,2],[11,72,1]],[[0,69,9]]];
const titre={pas:.18,mesures:8,jouer(t,b,s){const r=RT[b],sec=this.tour%2===1;
  for(const[p,m,l]of MEL[b])if(p===s){I.balafon(t,m,1);if(sec)I.lead(t,m+12,.8,l*this.pas*1.1)}
  for(const[p,d]of OST)if(p===s)I.kalimba(t,r+24+[0,3,7,10,12][d],.55);
  if(s===0)I.basse(t,r,1,.5);if(s===6)I.basse(t,r+7,.7,.3);if(s===9)I.basse(t,r+12,.5,.2);
  if(CLOCHE.includes(s))I.cloche(t,.7,s!==7);if(s===0||s===6)I.djB(t,.7);if(s===3||s===9)I.djT(t,.6);if(s===10&&b%2)I.djS(t,.6);if(s%3===0)I.shaker(t,.6);
  if(b===7&&s===9)I.parlant(t,220,140,.8)}};
const MORCEAUX={titre,partie};
// ---------- choix des musiques ----------
// Par défaut (choisi dans la Bible) : Krakatoa sur l'écran titre, Tribal pendant la partie.
// Le mode dev peut changer ce choix pour ce navigateur (clé fabula-dev-musique).
const FICHIERS={krakatoa:{src:"sons/krakatoa.mp3",g:.32,nom:"Krakatoa (CC0)"},tribal:{src:"sons/tribal.mp3",g:.27,nom:"Tribal · Of Far Different Nature (CC0)"},
 tropical:{src:"sons/tropical.mp3",g:.26,nom:"Tropical Loop (CC0)"},karibu:{src:"sons/karibu.mp3",g:.32,nom:"Karibu Watu Wangu · Varon Kein (CC-BY 4.0)"}};
const CHOIX0={titre:"krakatoa",partie:"tribal",tension:false},CHOIX=Object.assign({},CHOIX0);
try{Object.assign(CHOIX,JSON.parse(localStorage.getItem("fabula-dev-musique"))||{})}catch(e){}
const EL={};let src=null;
function elem(id){if(EL[id])return EL[id];const f=FICHIERS[id],a=new Audio(f.src);a.loop=true;a.preload="auto";const g=ac.createGain();g.gain.value=f.g;
 try{ac.createMediaElementSource(a).connect(g);g.connect(out)}catch(e){}return EL[id]={a,g}}
// ---------- lecteur ----------
function gainCible(){return muet()?0:.85*vol}
function tick(){if(!cur||!ac)return;const fichier=!!FICHIERS[src];if(fichier&&!(cur==="partie"&&CHOIX.tension))return;const m=MORCEAUX[fichier?"partie":cur];
 while(nextT<ac.currentTime+.15){if(step===0){tens+=(tensCible-tens)*.5;if(Math.abs(tensCible-tens)<.05)tens=tensCible}
  try{m.jouer(nextT,bar,step,tens,fichier)}catch(e){}
  nextT+=m.pas;if(++step>=12){step=0;if(++bar>=m.mesures){bar=0;m.tour++}}}}
function couper(){for(const k in EL)EL[k].a.pause()}
function demarrer(nom){if(!ctx())return;if(ac.state==="suspended")ac.resume();const s2=CHOIX[nom]||"code";
 const t=ac.currentTime;if(cur===nom&&src===s2){out.gain.cancelScheduledValues(t);out.gain.setValueAtTime(out.gain.value,t);out.gain.linearRampToValueAtTime(gainCible(),t+.8);if(!timer)timer=setInterval(tick,25);if(FICHIERS[src])elem(src).a.play().catch(()=>{});return}out.gain.cancelScheduledValues(t);
 if(cur){out.gain.setValueAtTime(out.gain.value,t);out.gain.linearRampToValueAtTime(.0001,t+.6)}
 const go=()=>{couper();cur=nom;src=s2;step=0;bar=0;MORCEAUX[nom].tour=0;MORCEAUX.partie.tour=0;nextT=ac.currentTime+.08;const t2=ac.currentTime;out.gain.cancelScheduledValues(t2);out.gain.setValueAtTime(.0001,t2);out.gain.linearRampToValueAtTime(gainCible(),t2+1.5);
  if(FICHIERS[src]){const e=elem(src);e.a.currentTime=0;e.a.play().catch(()=>{})}
  if(!timer)timer=setInterval(tick,25)};
 if(cur){cur=null;setTimeout(go,650)}else go()}
function arreter(){want=null;if(!ac||!cur)return;const t=ac.currentTime;out.gain.cancelScheduledValues(t);out.gain.setValueAtTime(out.gain.value,t);out.gain.linearRampToValueAtTime(.0001,t+1.2);
 setTimeout(()=>{if(!want&&cur){cur=null;couper();if(timer){clearInterval(timer);timer=null}}},1300)}
// le navigateur n'autorise le son qu'après un geste : on attend le premier toucher
let geste=false;const surGeste=()=>{if(geste)return;geste=true;if(want)demarrer(want)};
for(const ev of["pointerdown","keydown","touchstart"])addEventListener(ev,surGeste,{capture:true,passive:true});
document.addEventListener("visibilitychange",()=>{if(!ac)return;if(document.hidden){ac.suspend();couper()}else if(cur){ac.resume();if(FICHIERS[src])elem(src).a.play().catch(()=>{})}});
window.MUSIC={
 play(nom){want=nom;if(geste)demarrer(nom)},stop:arreter,
 tension(x){tensCible=Math.max(0,Math.min(1,x))},
 setVol(v){vol=v;this.maj()},maj(){if(ac&&cur){const t=ac.currentTime;out.gain.cancelScheduledValues(t);out.gain.setValueAtTime(out.gain.value,t);out.gain.linearRampToValueAtTime(gainCible(),t+.3)}},
 get cur(){return cur},get tens(){return tens},get src(){return src},
 FICHIERS,CHOIX0,get choix(){return Object.assign({},CHOIX)},
 choisir(p){Object.assign(CHOIX,p);try{const d={};for(const k in CHOIX)if(CHOIX[k]!==CHOIX0[k])d[k]=CHOIX[k];Object.keys(d).length?localStorage.setItem("fabula-dev-musique",JSON.stringify(d)):localStorage.removeItem("fabula-dev-musique")}catch(e){}
  if(cur){const n=cur;cur=null;couper();want=n;demarrer(n)}},
 credits(){return[...new Set([CHOIX.titre,CHOIX.partie])].filter(k=>FICHIERS[k]).map(k=>FICHIERS[k].nom)},
 // rendu hors ligne (tests, écoute) : renvoie un AudioBuffer
 async rendu(nom,sec,T=0){const sv=[ac,out,comp,noiseBuf],sr=44100,o=new OfflineAudioContext(2,sr*sec,sr);ac=o;out=o.createGain();out.gain.value=.85*vol;comp=o.createDynamicsCompressor();comp.threshold.value=-18;comp.ratio.value=3;out.connect(comp);comp.connect(o.destination);
  noiseBuf=o.createBuffer(1,sr,sr);const d=noiseBuf.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
  const m=MORCEAUX[nom];m.tour=0;let t=.05,b=0,st=0;while(t<sec-.5){m.jouer(t,b,st,T);t+=m.pas;if(++st>=12){st=0;if(++b>=m.mesures){b=0;m.tour++}}}
  const buf=await o.startRendering();[ac,out,comp,noiseBuf]=sv;return buf}
};
})();
