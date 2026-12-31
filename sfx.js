// Fabula · effets sonores synthétisés (Web Audio), aucun fichier audio.
// Bibliothèque partagée par type d'arme + un son de pouvoir unique par Légende + cris au touché.
(function(){
let ac=null,master=null,on=true,noiseBuf=null;
try{on=localStorage.getItem("fabula-son")!=="off"}catch(e){}
let vol=1;try{const v=JSON.parse(localStorage.getItem("fabula-reglages")||"{}").vol;if(v!=null)vol=v/100}catch(e){}
function ctx(){if(!ac){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;ac=new C();master=ac.createGain();master.gain.value=.55*vol;
  const comp=ac.createDynamicsCompressor();master.connect(comp);comp.connect(ac.destination);
  // réverbération légère (réponse impulsionnelle synthétique) pour donner de la profondeur
  const L=Math.floor(ac.sampleRate*1.1),ir=ac.createBuffer(2,L,ac.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);for(let i=0;i<L;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/L,3)}
  const cv=ac.createConvolver(),wet=ac.createGain();cv.buffer=ir;wet.gain.value=.16;master.connect(cv);cv.connect(wet);wet.connect(comp);
  noiseBuf=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate);const d=noiseBuf.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
 if(ac.state==="suspended")ac.resume();return ac}
// briques de base
function env(g,t,a,peak,dec){g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(peak,t+a);g.gain.exponentialRampToValueAtTime(0.0001,t+a+dec)}
function tone(t,{type="sine",f=440,f2=null,a=.005,dec=.2,vol=.3,dest=master}={}){const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+a+dec);env(g,t,a,vol,dec);o.connect(g);g.connect(dest);o.start(t);o.stop(t+a+dec+.05)}
function noise(t,{a=.005,dec=.2,vol=.3,ft="bandpass",f=1200,f2=null,q=1,dest=master}={}){const s=ac.createBufferSource(),fl=ac.createBiquadFilter(),g=ac.createGain();s.buffer=noiseBuf;fl.type=ft;fl.frequency.setValueAtTime(f,t);if(f2)fl.frequency.exponentialRampToValueAtTime(f2,t+a+dec);fl.Q.value=q;env(g,t,a,vol,dec);s.connect(fl);fl.connect(g);g.connect(dest);s.start(t,Math.random());s.stop(t+a+dec+.05)}
// voix rétro : dent de scie filtrée par deux formants, hauteur qui chute
function voice(t,{f=150,drop=.6,dec=.28,vol=.22,vowel="a"}={}){const F={a:[800,1200],o:[500,900],e:[450,1900],u:[350,800]}[vowel];const o=ac.createOscillator(),g=ac.createGain();o.type="sawtooth";o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*drop,t+dec);
 const vib=ac.createOscillator(),vg=ac.createGain();vib.frequency.value=28;vg.gain.value=f*.04;vib.connect(vg);vg.connect(o.frequency);
 env(g,t,.02,vol,dec);for(const ff of F){const b=ac.createBiquadFilter();b.type="bandpass";b.frequency.value=ff;b.Q.value=6;o.connect(b);b.connect(g)}g.connect(master);o.start(t);vib.start(t);o.stop(t+dec+.1);vib.stop(t+dec+.1)}
// ---------- bibliothèque partagée ----------
const ARME={
 lame:t=>{noise(t,{f:2500,f2:6000,q:2,dec:.16,vol:.35});tone(t+.12,{type:"triangle",f:1800,f2:1500,dec:.25,vol:.08});tone(t+.12,{f:2900,dec:.18,vol:.05})},
 lourd:t=>{noise(t,{f:600,f2:250,q:1,dec:.22,vol:.35});tone(t+.16,{f:110,f2:45,dec:.25,vol:.5});noise(t+.16,{ft:"lowpass",f:900,dec:.12,vol:.3})},
 hache:t=>{noise(t,{a:.05,f:450,f2:1700,q:1.1,dec:.14,vol:.32});tone(t+.17,{f:130,f2:42,dec:.24,vol:.48});noise(t+.17,{ft:"lowpass",f:1300,f2:300,dec:.1,vol:.32});for(const f of[940,1530,2380])tone(t+.17,{type:"triangle",f,dec:.3,vol:.045})},
 baton:t=>{noise(t,{f:1200,f2:2400,q:1.5,dec:.14,vol:.3});tone(t+.12,{type:"square",f:620,f2:420,dec:.06,vol:.12});tone(t+.13,{type:"triangle",f:300,f2:180,dec:.08,vol:.15})},
 tir:t=>{tone(t,{type:"sawtooth",f:180,f2:120,a:.002,dec:.12,vol:.18});tone(t,{type:"triangle",f:360,f2:240,dec:.1,vol:.1});noise(t+.02,{f:3500,f2:1500,q:3,dec:.3,vol:.18})},
 souffle:t=>{noise(t,{a:.06,f:500,f2:2200,q:.8,dec:.35,vol:.3});tone(t+.08,{f:1320,dec:.3,vol:.04});tone(t+.14,{f:1760,dec:.3,vol:.03})},
 vague:t=>{noise(t,{ft:"lowpass",a:.12,f:400,f2:1600,dec:.4,vol:.4});noise(t+.12,{a:.08,f:2800,f2:900,q:.6,dec:.42,vol:.16});for(let i=0;i<4;i++)tone(t+.14+i*.06,{f:360+i*70,f2:760+i*60,dec:.05,vol:.045})},
 reflet:t=>{for(const f of[1760,2637,3520])tone(t,{f,a:.003,dec:.45,vol:.05});noise(t+.02,{a:.05,f:1500,f2:5200,q:1.6,dec:.24,vol:.2});tone(t+.1,{type:"triangle",f:880,f2:1320,dec:.25,vol:.07})},
 griffe:t=>{for(let i=0;i<3;i++)noise(t+i*.05,{f:3000+i*500,f2:1200,q:4,dec:.07,vol:.22});tone(t+.1,{type:"sawtooth",f:90,f2:60,dec:.2,vol:.12})}
};
const impact=(t,heavy)=>{tone(t,{f:heavy?140:180,f2:45,dec:heavy?.25:.15,vol:.45});tone(t,{f:65,f2:35,dec:heavy?.35:.22,vol:heavy?.4:.25});noise(t,{ft:"lowpass",f:2000,f2:300,dec:.1,vol:.3});noise(t,{ft:"highpass",f:3000,dec:.03,vol:.15})};
const elan=t=>noise(Math.max(t,ac.currentTime),{a:.06,f:400,f2:1800,q:1.2,dec:.1,vol:.12});
const flecheVol=(t,d)=>noise(t,{f:4000,f2:2000,q:5,a:.02,dec:d,vol:.12});
// ---------- par Légende : arme, voix, pouvoir ----------
const L={
 shango:{arme:"hache",voix:{f:110,vowel:"o"}},ogun:{arme:"lame",voix:{f:105,vowel:"u"}},oshun:{arme:"reflet",voix:{f:300,vowel:"e",drop:.7}},
 oya:{arme:"lame",voix:{f:250,vowel:"a"}},yemoja:{arme:"vague",voix:{f:200,vowel:"o",drop:.75}},esu:{arme:"baton",voix:{f:190,vowel:"e"}},
 ochosi:{arme:"tir",voix:{f:140,vowel:"u"}},mami:{arme:"souffle",voix:{f:260,vowel:"o"}},anansi:{arme:"baton",voix:{f:220,vowel:"e"}},
 anubis:{arme:"baton",voix:{f:95,vowel:"o"}},horus:{arme:"lame",voix:{f:175,vowel:"a"}},isis:{arme:"souffle",voix:{f:270,vowel:"e"}},osiris:{arme:"baton",voix:{f:120,vowel:"o",drop:.8}},seth:{arme:"lame",voix:{f:85,vowel:"e",drop:.6}},sobek:{arme:"griffe",voix:{f:70,vowel:"o",drop:.5}},
 tano:{arme:"lourd",voix:{f:115,vowel:"o"}},yaa:{arme:"lame",voix:{f:235,vowel:"a"}},sasabonsam:{arme:"griffe",voix:{f:75,vowel:"u",drop:.5}},asase:{arme:"souffle",voix:{f:190,vowel:"o",drop:.8}},soldat:{arme:"lame",voix:{f:170,vowel:"a"}},sekhmet:{arme:"griffe",voix:{f:150,vowel:"a"}},
 heviosso:{arme:"lourd",voix:{f:80,vowel:"o",drop:.6}},sakpata:{arme:"baton",voix:{f:125,vowel:"a"}},legba:{arme:"baton",voix:{f:160,vowel:"e",drop:.8}},mamiwata:{arme:"souffle",voix:{f:280,vowel:"o"}},
 gu:{arme:"lame",voix:{f:100,vowel:"u"}},dan:{arme:"griffe",voix:{f:65,vowel:"e",drop:.5}},mawulisa:{arme:"souffle",voix:{f:240,vowel:"a",drop:.8}}};
const POUVOIR={
 // calé sur vodun.js : ciel qui gronde, éclair dans la hache (0,6 s), hache géante (1 s), vol tournoyant, puis un coup de tonnerre par case (1,61 s + 0,16 s)
 shango:t=>{noise(t,{ft:"lowpass",a:.5,f:90,f2:260,dec:.9,vol:.4});for(const[d,f]of[[0,98],[.2,98],[.32,130],[.5,98],[.7,98],[.82,130],[1,147],[1.12,147],[1.24,165]])tone(t+.1+d,{type:"triangle",f:f*1.35,f2:f,dec:.13,vol:.17});
  noise(t+.6,{ft:"highpass",f:2200,dec:.1,vol:.4});for(let i=0;i<10;i++)noise(t+.62+i*.085,{f:3200+Math.random()*2200,q:7,dec:.03,vol:.13});tone(t+.6,{type:"sawtooth",f:70,f2:150,a:.75,dec:.12,vol:.09});
  for(const f of[587,880,1480,2210])tone(t+1.05,{type:"triangle",f,a:.03,dec:.7,vol:.045});for(let i=0;i<4;i++)noise(t+1.45+i*.12,{a:.04,f:500,f2:1500,q:1.4,dec:.07,vol:.2});
  for(let i=0;i<4;i++){const s=t+1.61+i*.16,v=i===3?1.25:1;noise(s,{ft:"highpass",a:.002,f:1500,dec:.07,vol:.42*v});tone(s,{f:120-8*i,f2:36,a:.003,dec:.24,vol:.42*v});noise(s+.02,{ft:"lowpass",f:900,f2:90,dec:.3,vol:.34*v})}
  noise(t+2.2,{ft:"lowpass",a:.05,f:420,f2:60,dec:1.5,vol:.5})},
 // calé sur vodun.js : le métal gronde et monte, trois coups de marteau (0,95 s, 1,22 s, 1,48 s), puis les lames filent et se posent
 ogun:t=>{noise(t,{ft:"lowpass",a:.7,f:120,f2:420,dec:.3,vol:.38});tone(t+.1,{type:"sawtooth",f:55,f2:110,a:.7,dec:.15,vol:.1});for(let i=0;i<9;i++)noise(t+.15+i*.085,{f:1800+i*220,q:5,dec:.04,vol:.09});
  [.955,1.22,1.48].forEach((d,i)=>{const s=t+d,v=i===2?1.25:1;impact(s,i===2);for(const f of[523,1310,1970,2650,3620])tone(s,{type:"triangle",f:f*(1+i*.06),a:.002,dec:.55+i*.25,vol:.065*v});for(let j=0;j<4;j++)noise(s+.05+j*.05,{f:4200,q:7,dec:.03,vol:.09})});
  noise(t+1.69,{a:.08,f:700,f2:3200,q:1,dec:.35,vol:.26});for(let i=0;i<3;i++){const s=t+2.06+i*.066;tone(s,{type:"triangle",f:1480+i*240,dec:.6,vol:.07});noise(s,{ft:"highpass",f:2500,dec:.06,vol:.16})}noise(t+2.05,{ft:"lowpass",a:.05,f:500,f2:90,dec:.8,vol:.26})},
 // calé sur vodun.js : l'eau s'éveille, le miroir monte, le soleil le frappe (1,14 s), le rayon touche l'allié (1,5 s) et la source chante
 oshun:t=>{noise(t,{ft:"lowpass",a:.4,f:380,f2:950,dec:1.1,vol:.2});for(let i=0;i<9;i++)tone(t+.12+i*.09,{f:480+i*62+Math.random()*90,f2:1100+i*60,dec:.05,vol:.04});[523,659,784,988].forEach((f,i)=>tone(t+.2+i*.18,{type:"triangle",f,a:.03,dec:.7,vol:.05}));
  for(const f of[1568,2093,3136,4186])tone(t+1.12,{f,a:.004,dec:1,vol:.055});noise(t+1.12,{ft:"highpass",f:5000,dec:.12,vol:.12});noise(t+1.26,{a:.12,f:1200,f2:4200,q:1.4,dec:.3,vol:.16});
  [784,988,1175,1568].forEach((f,i)=>tone(t+1.5+i*.06,{type:"triangle",f,a:.02,dec:1.1,vol:.06}));noise(t+1.5,{ft:"lowpass",a:.1,f:700,f2:300,dec:1,vol:.18});for(let i=0;i<10;i++)tone(t+1.55+i*.085,{f:1200+Math.random()*1300,f2:2400,dec:.05,vol:.035})},
 // calé sur vodun.js : le vent monte en sifflant, neuf notes pour neuf pans, puis tout éclate (1,47 s)
 oya:t=>{const s=ac.createBufferSource(),fl=ac.createBiquadFilter(),g=ac.createGain(),lfo=ac.createOscillator(),lg=ac.createGain();s.buffer=noiseBuf;s.loop=true;fl.type="bandpass";fl.Q.value=3.4;fl.frequency.setValueAtTime(380,t);fl.frequency.exponentialRampToValueAtTime(1500,t+1.45);
  lfo.frequency.setValueAtTime(2.5,t);lfo.frequency.linearRampToValueAtTime(8,t+1.45);lg.gain.value=260;lfo.connect(lg);lg.connect(fl.frequency);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.6,t+1.4);g.gain.exponentialRampToValueAtTime(.0001,t+2);s.connect(fl);fl.connect(g);g.connect(master);s.start(t);lfo.start(t);s.stop(t+2.1);lfo.stop(t+2.1);
  [220,262,294,330,392,440,523,587,659].forEach((f,i)=>tone(t+.15+i*.13,{type:"triangle",f,dec:.16,vol:.05}));for(const d of[.7,1.1])noise(t+d,{ft:"highpass",f:2400,dec:.12,vol:.2});impact(t+1.47,true);noise(t+1.47,{a:.01,f:2600,f2:240,q:.6,dec:.75,vol:.5});noise(t+1.55,{ft:"lowpass",f:260,dec:1,vol:.3})},
 // calé sur vodun.js : la vague se lève (0,1 à 0,9 s), les bras d'eau sortent (0,94 s) et se referment en coquille (1,69 s)
 yemoja:t=>{noise(t,{ft:"lowpass",a:.8,f:180,f2:1100,dec:.7,vol:.46});noise(t+.75,{f:2600,f2:900,a:.12,q:.6,dec:.7,vol:.17});[196,247,294].forEach((f,i)=>tone(t+.1+i*.05,{f,a:.5,dec:1.6,vol:.06}));tone(t+.6,{f:392,f2:494,a:.3,dec:.7,vol:.05});
  noise(t+.94,{a:.3,f:420,f2:1700,q:1,dec:.35,vol:.3});for(let i=0;i<8;i++)tone(t+.95+i*.08,{f:320+i*55,f2:820+i*70,dec:.06,vol:.045});tone(t+1.69,{f:150,f2:60,dec:.35,vol:.35});noise(t+1.69,{ft:"lowpass",f:1200,f2:260,dec:.4,vol:.28});[784,988,1175,1568].forEach((f,i)=>tone(t+1.72+i*.05,{f,a:.01,dec:1,vol:.055}))},
 // calé sur vodun.js : son bâton frappe le carrefour, tout tourne, il disparaît (1,36 s) et rit en ressortant (1,73 s)
 esu:t=>{for(const d of[.08,.3,.44])tone(t+d,{type:"triangle",f:310,f2:190,dec:.07,vol:.24});for(let i=0;i<13;i++)noise(t+.35+i*(.088-i*.0016),{f:3600+(i%2)*900,q:8,dec:.025,vol:.13});tone(t+.45,{type:"sawtooth",f:90,f2:420,a:.85,dec:.06,vol:.07});tone(t+.45,{type:"triangle",f:180,f2:840,a:.85,dec:.06,vol:.07});
  noise(t+1.36,{f:3000,f2:400,q:1,dec:.28,vol:.32});tone(t+1.36,{f:700,f2:120,dec:.25,vol:.16});noise(t+1.42,{a:.2,f:500,f2:2600,q:1.6,dec:.1,vol:.2});impact(t+1.73,true);[392,494,587,784].forEach((f,i)=>tone(t+1.75+i*.05,{type:"triangle",f,dec:.35,vol:.08}));for(let i=0;i<4;i++)voice(t+2+i*.12,{f:215-i*9,drop:.86,dec:.08,vol:.12,vowel:"e"})},
 // calé sur vodun.js : la forêt bruisse, l'arc géant se bande (0,72 à 1,27 s), la flèche part (1,37 s) et touche (1,57 s)
 ochosi:t=>{noise(t,{a:.4,f:4200,f2:2600,q:.7,dec:.8,vol:.09});for(const[d,f]of[[.15,2300],[.24,2700],[.52,2500],[.6,3000]])tone(t+d,{f,f2:f*1.2,dec:.05,vol:.035});tone(t+.7,{type:"sawtooth",f:75,f2:165,a:.55,dec:.05,vol:.09});for(let i=0;i<7;i++)noise(t+.74+i*.075,{f:700+i*90,q:9,dec:.03,vol:.17});tone(t+.85,{f:880,f2:1320,a:.4,dec:.15,vol:.05});
  tone(t+1.37,{type:"sawtooth",f:210,f2:85,a:.002,dec:.28,vol:.26});tone(t+1.37,{type:"triangle",f:420,f2:180,a:.002,dec:.2,vol:.18});noise(t+1.37,{a:.01,f:5000,f2:1600,q:2,dec:.2,vol:.32});impact(t+1.57,true);noise(t+1.57,{f:3200,f2:900,q:1.4,dec:.45,vol:.24});for(const f of[659,988,1318])tone(t+1.59,{type:"triangle",f,dec:.7,vol:.05})},
 mami:t=>{noise(t,{ft:"lowpass",a:.3,f:500,dec:.8,vol:.25});for(let i=0;i<8;i++)tone(t+.2+i*.08,{f:400+i*60,f2:900+i*60,dec:.05,vol:.05})},
 // calé sur vodun.js : la lance frappe la terre (0,32 s), l'eau monte en grondant, la vague part (1,2 s), renverse tout et retombe (2,1 s)
 tano:t=>{tone(t+.32,{type:"triangle",f:170,f2:60,dec:.22,vol:.42});noise(t+.32,{f:1400,f2:500,q:1.2,dec:.14,vol:.28});tone(t+.33,{type:"triangle",f:940,dec:.3,vol:.05});noise(t+.36,{ft:"lowpass",a:.8,f:140,f2:1000,dec:.5,vol:.5});tone(t+.4,{f:55,f2:92,a:.75,dec:.5,vol:.26});for(let i=0;i<9;i++)tone(t+.42+i*.08,{f:300+i*45,f2:720+i*60,dec:.06,vol:.045});
  noise(t+1.15,{a:.16,f:700,f2:2600,q:.7,dec:.75,vol:.42});noise(t+1.2,{ft:"lowpass",a:.1,f:1300,f2:260,dec:1.1,vol:.46});tone(t+1.25,{f:96,f2:44,dec:.7,vol:.4});for(let i=0;i<5;i++)noise(t+1.4+i*.13,{ft:"highpass",f:2600+i*200,dec:.14,vol:.12});
  noise(t+2.05,{f:3200,f2:900,a:.1,q:.5,dec:.9,vol:.15});[294,392,440,587].forEach((f,i)=>tone(t+2.05+i*.07,{f,a:.03,dec:.9,vol:.06}))},
 // calé sur vodun.js : tambours de guerre et grondement, le Tabouret d'or descend et ses clochettes tintent (1,45 s), puis l'armée s'élance
 yaa:t=>{noise(t+.1,{ft:"lowpass",a:.5,f:120,f2:320,dec:.9,vol:.4});for(const[d,f,v]of[[.15,92,.34],[.42,92,.36],[.56,138,.24],[.84,92,.4],[1.02,138,.26],[1.14,138,.28],[1.26,92,.42]]){tone(t+d,{f,f2:f*.55,a:.003,dec:.2,vol:v});noise(t+d,{ft:"lowpass",f:900,dec:.05,vol:.14})}
  tone(t+.5,{f:220,f2:440,a:.8,dec:.4,vol:.06});tone(t+.5,{type:"triangle",f:330,f2:660,a:.8,dec:.4,vol:.05});impact(t+1.45,true);[523,659,784,1047].forEach((f,i)=>tone(t+1.45+i*.02,{type:"triangle",f,a:.01,dec:1.3,vol:.07}));for(let i=0;i<9;i++)tone(t+1.5+i*.075,{f:2100+(i*677)%1300,a:.002,dec:.24,vol:.03});
  voice(t+1.62,{f:290,drop:1.12,dec:.5,vol:.16,vowel:"a"});for(let i=0;i<4;i++)voice(t+1.85+i*.05,{f:150+i*34,drop:.92,dec:.55,vol:.07,vowel:"o"});for(let i=0;i<10;i++){tone(t+1.85+i*.1,{f:i%2?105:88,f2:55,a:.002,dec:.09,vol:.24*(1-i*.06)});noise(t+1.85+i*.1,{ft:"lowpass",f:1100,dec:.04,vol:.1})}},
 // calé sur vodun.js : il s'envole, silence et yeux dans la nuit (0,62 s), la plongée siffle, les serres (1,42 s), battements, la chute (2,28 s)
 sasabonsam:t=>{const aile=(d,v)=>{noise(t+d,{ft:"lowpass",f:260,f2:900,a:.07,dec:.16,vol:v});tone(t+d,{f:95,f2:50,a:.05,dec:.14,vol:v*.6})};aile(.2,.4);aile(.45,.32);tone(t+.6,{type:"sawtooth",f:52,f2:47,a:.25,dec:.5,vol:.1});for(let i=0;i<5;i++)noise(t+.65+i*.08,{f:3800+i*300,q:9,dec:.03,vol:.05});
  noise(t+1.02,{f:700,f2:5200,q:1.6,a:.3,dec:.1,vol:.3});voice(t+1.08,{f:420,drop:.55,dec:.5,vol:.2,vowel:"a"});tone(t+1.08,{type:"sawtooth",f:620,f2:210,a:.03,dec:.4,vol:.07});for(let i=0;i<4;i++)noise(t+1.4+i*.03,{ft:"highpass",f:3000,dec:.05,vol:.2});tone(t+1.42,{f:130,f2:45,a:.002,dec:.25,vol:.4});
  aile(1.62,.3);aile(1.92,.3);impact(t+2.28,true);noise(t+2.28,{ft:"lowpass",f:500,dec:.3,vol:.3});aile(2.5,.28);aile(2.8,.2)},
 // calé sur vodun.js : la terre bat, les racines craquent, le fromager se dresse (1,35 s), les jeunes arbres percent (1,75 s), les racines se serrent (2,2 s)
 asase:t=>{noise(t+.05,{ft:"lowpass",a:.7,f:90,f2:260,dec:1.1,vol:.45});for(const d of[.25,.6,.95])tone(t+d,{f:74,f2:42,a:.004,dec:.34,vol:.42});for(let i=0;i<16;i++)noise(t+.55+i*.055,{f:500+(i*377)%900,q:4,dec:.05,vol:.1});
  tone(t+1.3,{type:"triangle",f:70,f2:150,a:.45,dec:.5,vol:.2});impact(t+1.6,true);[196,247,294,392].forEach((f,i)=>{tone(t+1.35+i*.07,{type:"triangle",f,a:.25,dec:1.5,vol:.07});tone(t+1.35+i*.07,{f:f*2,a:.3,dec:1.2,vol:.03})});voice(t+1.35,{f:196,drop:1.1,dec:1,vol:.12,vowel:"o"});
  for(let i=0;i<8;i++){noise(t+1.75+i*.06,{ft:"lowpass",f:700,f2:200,dec:.12,vol:.2});noise(t+1.8+i*.09,{f:3200+(i*811)%1800,q:1.5,a:.05,dec:.28,vol:.06})}for(let i=0;i<5;i++)noise(t+2.05+i*.07,{f:420+i*60,q:6,dec:.09,vol:.16})},
 // calé sur vodun.js : la toile se tisse en notes pincées, le fil part (0,55 s), la soie s'enroule, les places se croisent (1,55 s), la toile claque (2,12 s), rire d'Anansi
 anansi:t=>{[392,466,523,622,698,784,932,1047].forEach((f,i)=>tone(t+.12+i*.075,{type:"triangle",f,a:.002,dec:.26,vol:.09}));noise(t+.55,{f:900,f2:4200,q:2,a:.12,dec:.28,vol:.2});tone(t+.93,{f:240,f2:120,a:.002,dec:.12,vol:.26});
  for(let i=0;i<9;i++)noise(t+1+i*.055,{f:2200+(i%3)*700,q:3,a:.02,dec:.07,vol:.1});tone(t+1.55,{type:"triangle",f:260,f2:880,a:.3,dec:.3,vol:.14});tone(t+1.55,{type:"triangle",f:880,f2:260,a:.3,dec:.3,vol:.12});noise(t+1.55,{f:500,f2:2400,q:1.2,a:.3,dec:.3,vol:.22});
  impact(t+2.12,true);noise(t+2.12,{ft:"highpass",f:2600,dec:.24,vol:.2});[523,659,784].forEach((f,i)=>tone(t+2.14+i*.03,{type:"triangle",f,dec:.7,vol:.09}));for(let i=0;i<4;i++)voice(t+2.5+i*.14,{f:235-i*14,drop:.86,dec:.11,vol:.15,vowel:"e"})},
 horus:t=>{const cri=(d,v)=>[1,1.5].forEach((m,i)=>{tone(t+d,{type:"sawtooth",f:1250*m,f2:1720*m,dec:.12,vol:v/(i+1)});tone(t+d+.11,{type:"sawtooth",f:1720*m,f2:900*m,dec:.42,vol:v/(i+1)})}); // le cri du faucon
  [147,220,294,440].forEach((f,i)=>tone(t+.12+i*.1,{type:"triangle",f,a:.2,dec:1.5,vol:.07}));for(let i=0;i<3;i++)noise(t+.55+i*.24,{a:.06,ft:"lowpass",f:900,f2:220,dec:.2,vol:.3}); // les ailes battent
  cri(1.05,.045);noise(t+1.25,{a:.3,f:500,f2:2400,q:1,dec:.4,vol:.18});cri(1.95,.05);noise(t+2.02,{a:.38,f:600,f2:3600,q:1,dec:.12,vol:.34});impact(t+2.45,true);[294,440,587].forEach(f=>tone(t+2.48,{type:"triangle",f,dec:.9,vol:.07}))},
 isis:t=>{[294,370,440,587,740,880].forEach((f,i)=>{tone(t+.1+i*.13,{type:"triangle",f,a:.03,dec:1.3,vol:.06});tone(t+.1+i*.13,{f:f*2,a:.03,dec:.8,vol:.022})}); // les cordes montent, les ailes s'ouvrent
  noise(t+.4,{a:.35,f:500,f2:2200,q:.6,dec:.6,vol:.16});[1.12,1.18,1.24].forEach((d,i)=>tone(t+d,{f:1175+i*220,f2:1760+i*220,dec:.35,vol:.03}));noise(t+1.95,{a:.3,f:1800,f2:500,q:.7,dec:.2,vol:.16});
  [294,440,587,880].forEach(f=>tone(t+2.55,{type:"triangle",f,a:.01,dec:1.4,vol:.055}));tone(t+2.55,{f:2349,dec:.9,vol:.03})},
 osiris:t=>{[98,147,196,294].forEach((f,i)=>tone(t+.1+i*.1,{type:"triangle",f,a:.35,dec:1.9,vol:.075}));noise(t+.15,{ft:"lowpass",a:.3,f:150,f2:420,dec:.6,vol:.34}); // le pilier se dresse
  noise(t+.95,{a:.25,f:500,f2:1300,q:.8,dec:.6,vol:.2});for(let i=0;i<9;i++)tone(t+1.45+i*.055,{type:"triangle",f:[392,494,587,659,784][i%5]*(i>4?2:1),a:.01,dec:.35,vol:.04}); // la crue, le blé qui pousse
  tone(t+1.8,{f:196,f2:392,a:.3,dec:.8,vol:.08});impact(t+2.85,false);[392,494,587,784,988].forEach(f=>tone(t+2.88,{type:"triangle",f,a:.02,dec:1.6,vol:.05}));tone(t+2.9,{f:1568,a:.02,dec:1.2,vol:.025})},
 seth:t=>{tone(t+.05,{type:"sawtooth",f:55,f2:88,a:.4,dec:.7,vol:.1});noise(t+.72,{ft:"highpass",a:.005,f:2600,f2:700,dec:.28,vol:.42});tone(t+.72,{type:"square",f:210,f2:38,dec:.45,vol:.13}); // la foudre rouge sur l'épée
  tone(t+.8,{type:"sawtooth",f:118,f2:62,a:.08,dec:.75,vol:.12});tone(t+.8,{type:"sawtooth",f:167,f2:84,a:.08,dec:.6,vol:.06}); // il rugit
  noise(t+1.1,{a:.7,f:260,f2:1500,q:1.4,dec:1.5,vol:.42});noise(t+1.3,{ft:"highpass",a:.6,f:3800,dec:1.3,vol:.1});for(let i=0;i<5;i++)noise(t+1.5+i*.26,{a:.12,f:500+i%2*380,f2:1300-i%2*500,q:2.4,dec:.2,vol:.2}); // la trombe tourne
  tone(t+1.2,{f:46,f2:34,a:.4,dec:1.6,vol:.2});impact(t+2.98,true);noise(t+3.05,{ft:"lowpass",a:.02,f:900,f2:180,dec:.7,vol:.3})},
 anubis:t=>{[98,147,220].forEach((f,i)=>tone(t+i*.12,{type:"triangle",f,a:.25,dec:2.2,vol:.09})); // la salle du jugement
  for(let i=0;i<5;i++){tone(t+.8+i*.34,{f:62,f2:40,dec:.13,vol:.34});tone(t+.93+i*.34,{f:54,f2:36,dec:.15,vol:.24})} // le cœur bat
  for(let i=0;i<4;i++)tone(t+1.42+i*.2,{type:"triangle",f:1180-i*70,dec:.16,vol:.05}); // les plateaux tintent
  noise(t+2.14,{ft:"bandpass",f:900,f2:240,dec:.3,vol:.12});[660,990].forEach(f=>tone(t+2.38,{type:"triangle",f,dec:.5,vol:.07}));
  tone(t+2.59,{f:110,f2:34,dec:1.1,vol:.5});noise(t+2.59,{ft:"lowpass",f:700,f2:90,dec:.6,vol:.3});[196,294].forEach(f=>tone(t+2.6,{type:"triangle",f,f2:f/2,a:.02,dec:1.1,vol:.09}))},
 sekhmet:t=>{noise(t+.35,{a:.85,ft:"lowpass",f:300,f2:1500,dec:.12,vol:.24});tone(t+.1,{type:"sine",f:55,f2:82,a:.9,dec:.3,vol:.2}); // elle inspire
  [[150,74,.2],[101,52,.17],[212,96,.07]].forEach(([f,g,v])=>tone(t+1.42,{type:"sawtooth",f,f2:g,a:.07,dec:1.05,vol:v}));for(let i=0;i<11;i++)noise(t+1.42+i*.075,{a:.02,ft:"lowpass",f:950-i*40,f2:320,dec:.09,vol:.42-i*.02}); // le rugissement gronde
  noise(t+1.5,{a:.12,f:1300,f2:420,q:.5,dec:1.1,vol:.34});for(let i=0;i<12;i++)noise(t+1.8+i*.11,{f:2300+(i%3)*500,q:6,dec:.03,vol:.09});impact(t+1.6,true)},
 sobek:t=>{noise(t+.1,{ft:"lowpass",a:.5,f:180,f2:620,dec:.9,vol:.36}); // la crue monte
  noise(t+1.05,{ft:"bandpass",a:.12,f:500,f2:1500,q:.7,dec:.5,vol:.34});tone(t+1.15,{type:"sawtooth",f:46,f2:74,a:.25,dec:.75,vol:.17});tone(t+1.15,{type:"square",f:31,f2:52,a:.25,dec:.75,vol:.07}); // la gueule sort, il gronde
  impact(t+2.06,true);noise(t+2.06,{f:2100,q:2.4,dec:.07,vol:.4});noise(t+2.1,{ft:"highpass",f:1400,f2:500,dec:.7,vol:.28});tone(t+2.06,{f:96,f2:34,dec:.5,vol:.26}); // le claquement
  [0,.16,.32].forEach((d,k)=>tone(t+2.5+d,{f:520-90*k,f2:300-60*k,dec:.16,vol:.05}))},
 heviosso:t=>{noise(t,{ft:"lowpass",a:.7,f:90,f2:220,dec:.6,vol:.4});tone(t+.5,{type:"sawtooth",f:75,f2:48,a:.1,dec:.6,vol:.16});tone(t+1.1,{f:1400,f2:700,dec:.25,vol:.07});noise(t+1.2,{ft:"highpass",f:2500,dec:.08,vol:.3})},
 orage:t=>{for(const d of[0,.16,.34]){noise(t+.6+d,{ft:"highpass",f:1500,dec:.08,vol:.5});noise(t+.62+d,{ft:"lowpass",f:900,f2:80,dec:1.1,vol:.4})}},
 sakpata:t=>{noise(t,{a:.5,f:300,f2:1400,q:.8,dec:.9,vol:.32});for(let i=0;i<14;i++)noise(t+.4+i*.07,{f:2600+Math.random()*1500,q:7,dec:.03,vol:.09});tone(t+1.6,{type:"triangle",f:150,f2:80,dec:.5,vol:.18})},
 legba:t=>{noise(t+.4,{ft:"lowpass",a:.3,f:180,f2:320,dec:.4,vol:.3});impact(t+1.3,true);noise(t+1.3,{ft:"lowpass",f:420,f2:90,dec:.9,vol:.45});for(let i=0;i<3;i++){noise(t+2.1+i*.1,{ft:"lowpass",f:500,f2:150,dec:.2,vol:.3});tone(t+2.1+i*.1,{type:"triangle",f:140,f2:90,dec:.12,vol:.2})}},
 gu:t=>{for(let i=0;i<4;i++)for(const f of[760,1240,1900])tone(t+.4+i*.12,{type:"triangle",f:f+i*60,dec:.35,vol:.05});noise(t+.9,{a:.4,f:900,f2:3200,q:1.2,dec:.3,vol:.22});impact(t+1.75,true);for(const f of[620,1010,1630,2440])tone(t+1.75,{type:"triangle",f,dec:.8,vol:.07});noise(t+1.75,{ft:"lowpass",f:700,f2:120,dec:.7,vol:.35})},
 dan:t=>{tone(t+.1,{type:"sawtooth",f:60,f2:95,a:.2,dec:.5,vol:.14});noise(t+.4,{a:.4,f:500,f2:1600,q:.7,dec:.5,vol:.25});[523,587,659,784,880,1046].forEach((f,i)=>tone(t+1.2+i*.08,{f,a:.02,dec:.8,vol:.06}))},
 mamiwata:t=>{noise(t,{ft:"lowpass",a:.4,f:350,f2:900,dec:.8,vol:.26});[659,831,988,1318].forEach((f,i)=>tone(t+.4+i*.1,{f,a:.05,dec:.8,vol:.06}));tone(t+1.4,{f:2093,f2:2637,dec:.5,vol:.06});for(let i=0;i<6;i++)tone(t+.8+i*.07,{f:500+i*70,f2:1100+i*60,dec:.05,vol:.04})},
 mawulisa:t=>{[196,294,392].forEach(f=>tone(t,{f,a:.6,dec:1.2,vol:.07}));[784,988,1175].forEach((f,i)=>tone(t+.7+i*.14,{f,a:.03,dec:.7,vol:.05}));noise(t+1.5,{a:.12,f:900,f2:3000,q:.6,dec:.7,vol:.22});[523,659,784,1046].forEach(f=>tone(t+1.65,{type:"triangle",f,dec:1,vol:.05}))}
};
const UI={
 select:t=>{tone(t,{type:"square",f:660,dec:.04,vol:.05});tone(t+.04,{type:"square",f:990,dec:.05,vol:.05})},
 pas:t=>{noise(t,{ft:"lowpass",f:500,dec:.05,vol:.08})},
 tour:t=>{[392,523].forEach((f,i)=>tone(t+i*.12,{type:"triangle",f,dec:.25,vol:.1}))},
 gagne:t=>{[523,659,784,1046].forEach((f,i)=>tone(t+i*.15,{type:"square",f,dec:.4,vol:.07}))},
 perdu:t=>{[392,330,262,196].forEach((f,i)=>tone(t+i*.2,{type:"triangle",f,dec:.5,vol:.1}))},
 achat:t=>{tone(t,{type:"square",f:880,dec:.05,vol:.05});tone(t+.06,{type:"square",f:1320,dec:.08,vol:.05})},
 autel:t=>{[392,494,587,784].forEach((f,i)=>tone(t+i*.08,{type:"triangle",f,dec:.35,vol:.09}));tone(t+.32,{f:1568,dec:.6,vol:.04});noise(t,{ft:"lowpass",f:200,dec:.3,vol:.18})},
 autelPerdu:t=>{[330,277,220].forEach((f,i)=>tone(t+i*.12,{type:"sawtooth",f,dec:.25,vol:.05}));noise(t,{ft:"lowpass",f:150,dec:.4,vol:.2})},
 ordre:t=>{for(let i=0;i<3;i++)noise(t+i*.09,{ft:"lowpass",f:260,dec:.07,vol:.22});tone(t+.27,{type:"square",f:523,dec:.05,vol:.04});tone(t+.33,{type:"square",f:784,dec:.07,vol:.04})},
 mission:t=>{[523,659,784,1046,784,1046,1318].forEach((f,i)=>tone(t+i*.11,{type:i<4?"square":"triangle",f,dec:i===6?.9:.25,vol:.06}));noise(t,{ft:"lowpass",f:180,dec:.25,vol:.25});noise(t+.44,{ft:"lowpass",f:180,dec:.25,vol:.25})},
 chute:t=>{noise(t,{ft:"lowpass",f:140,dec:1.1,vol:.45});for(let i=0;i<5;i++)noise(t+.15+i*.13,{ft:"lowpass",f:320-i*30,dec:.14,vol:.25});tone(t,{type:"sawtooth",f:110,f2:40,dec:1,vol:.08});noise(t+.5,{f:2400,q:.7,dec:.9,vol:.05})},
 invoque:t=>{noise(t,{a:.4,f:300,f2:2400,q:.8,dec:.5,vol:.18});for(let i=0;i<6;i++)tone(t+.05+i*.06,{type:"triangle",f:160+i*12,f2:120,dec:.08,vol:.12});[392,494,587,784,988].forEach((f,i)=>tone(t+.45+i*.07,{f,dec:.9,vol:.06}));tone(t+.45,{type:"sawtooth",f:98,a:.05,dec:.9,vol:.06});noise(t+.45,{ft:"lowpass",f:220,dec:.5,vol:.3})},
 recrute:t=>{tone(t,{f:120,f2:60,dec:.15,vol:.35});tone(t+.14,{f:120,f2:60,dec:.15,vol:.3});noise(t+.28,{f:1500,q:2,dec:.05,vol:.15});[392,523].forEach((f,i)=>tone(t+.28+i*.1,{type:"square",f,dec:.12,vol:.05}))},
 retour:t=>{[440,523,659,880].forEach((f,i)=>{tone(t+i*.09,{f,dec:.6,vol:.07});tone(t+i*.09,{f:f*5.4,dec:.06,vol:.015})});noise(t,{a:.2,f:2000,q:.6,dec:.5,vol:.05})},
 defriche:t=>{for(let i=0;i<3;i++){noise(t+i*.16,{f:900,q:3,dec:.05,vol:.3});tone(t+i*.16,{type:"triangle",f:240,f2:160,dec:.07,vol:.18})}noise(t+.5,{a:.05,f:3000,q:.5,dec:.5,vol:.1});noise(t+.55,{ft:"lowpass",f:200,dec:.3,vol:.25})},
 cauris:t=>{for(let i=0;i<10;i++)noise(t+i*.08+Math.random()*.03,{f:3500+Math.random()*2000,q:6,dec:.025,vol:.14})},
 alerte:t=>{for(const d of[0,.22]){tone(t+d,{f:230,f2:140,dec:.25,vol:.3});noise(t+d,{f:900,q:1,dec:.03,vol:.1})}tone(t+.5,{type:"square",f:330,dec:.15,vol:.05});tone(t+.65,{type:"square",f:262,dec:.25,vol:.05})},
 cutin:t=>{noise(t,{a:.05,f:600,f2:3000,q:1,dec:.25,vol:.15});tone(t+.05,{type:"square",f:330,dec:.1,vol:.05});tone(t+.12,{type:"square",f:494,dec:.15,vol:.05})}
};
function at(d){return ac.currentTime+(d||0)/1000}
const run=(fn,d)=>{if(!on||!ctx()||!fn)return;try{fn(at(d))}catch(e){if(window.SFX_DEBUG)console.error("SFX",e)}};
window.SFX={
 get on(){return on},set on(v){on=!!v;try{localStorage.setItem("fabula-son",on?"on":"off")}catch(e){}},
 setVol(v){vol=v;if(master)master.gain.value=.55*vol},
 toggle(){on=!on;try{localStorage.setItem("fabula-son",on?"on":"off")}catch(e){}if(on)run(UI.select);return on},
 attaque(k,ranged){const a=ARME[(L[k]||{}).arme||"lourd"];if(ranged){run(a,380);run(t=>flecheVol(t,.4),400)}else{run(elan,170);run(a,300)}},
 touche(k,d){const v=(L[k]||{}).voix||{f:140,vowel:"a"};run(t=>impact(t,true),d||0);run(t=>voice(t,v),(d||0)+40)},
 pouvoir(k){run(t=>{tone(t,{type:"sine",f:55,f2:110,a:.25,dec:.3,vol:.18});noise(t,{a:.25,f:200,f2:1200,q:.7,dec:.2,vol:.08})});run(POUVOIR[k]||(t=>{[523,659,784].forEach((f,i)=>tone(t+i*.1,{f,dec:.4,vol:.08}))}))},
 cutin(){run(UI.cutin)},tour(){run(UI.tour)},fin(w){run(w?UI.gagne:UI.perdu)},achat(){run(UI.achat)},select(){run(UI.select)},pas(){run(UI.pas)},autel(mine){run(mine?UI.autel:UI.autelPerdu)},ordre(){run(UI.ordre)},mission(){run(UI.mission)},chute(){run(UI.chute)},invoque(){run(UI.invoque)},recrute(){run(UI.recrute)},retour(){run(UI.retour)},defriche(){run(UI.defriche)},cauris(){run(UI.cauris)},alerte(){run(UI.alerte)}
};
})();
