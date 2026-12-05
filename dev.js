// Fabula — mode développeur. Chargé seulement si ?dev est dans l'adresse (ou 7 touches sur le logo).
(()=>{"use strict";
const F=window.__fabula;if(!F)return;
const $=s=>document.querySelector(s),el=(tag,attrs={},...kids)=>{const e=document.createElement(tag);for(const k in attrs){if(k==="on")for(const ev in attrs.on)e.addEventListener(ev,attrs.on[ev]);else if(k==="cls")e.className=attrs[k];else e.setAttribute(k,attrs[k])}for(const c of kids)if(c!=null)e.append(c);return e};
const css=`
#dv-tab{position:fixed;right:0;top:46%;z-index:9000;writing-mode:vertical-rl;background:#f08a3c;color:#0d0907;font:700 12px monospace;padding:8px 4px;border:2px solid #0d0907;border-right:0;cursor:pointer;letter-spacing:.1em}
#dv{position:fixed;top:0;right:0;bottom:0;width:min(380px,94vw);z-index:9001;background:#1a1412f2;color:#f6ebdc;font:12px/1.4 monospace;border-left:3px solid #f08a3c;display:flex;flex-direction:column;box-shadow:-6px 0 18px #0008}
#dv[hidden]{display:none}
#dv header{display:flex;align-items:center;gap:6px;padding:8px;border-bottom:1px solid #4a3a30}
#dv header b{color:#f08a3c;flex:1}
#dv nav{display:flex;flex-wrap:wrap;gap:3px;padding:6px 8px;border-bottom:1px solid #4a3a30}
#dv nav button.on{background:#f08a3c;color:#0d0907}
#dv .bd{overflow:auto;padding:8px;flex:1}
#dv button,#dv select,#dv input{font:12px monospace;background:#2a201b;color:#f6ebdc;border:1px solid #6b5444;padding:4px 7px;cursor:pointer;border-radius:2px}
#dv button:hover{border-color:#f2d27a}#dv button:disabled{opacity:.4;cursor:default}
#dv h4{margin:12px 0 5px;color:#f2d27a;font-size:12px;text-transform:uppercase;letter-spacing:.06em}
#dv .row{display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin-bottom:4px}
#dv .mut{color:#b8a48e}
#dv table{border-collapse:collapse;width:100%}#dv td,#dv th{border-bottom:1px solid #3a2e27;padding:2px 4px;text-align:left}
#dv .log div{border-bottom:1px solid #2e2520;padding:2px 0}#dv .log .ak{color:#ff9b80}
#dv canvas{width:100%;background:#0d0907;border:1px solid #4a3a30}
#dv .ok{color:#8fe08a}#dv .ko{color:#ff9b80}
`;
document.head.append(el("style",{},css));
const tab=el("div",{id:"dv-tab",title:"Mode développeur"},"DEV");document.body.append(tab);
const box=el("div",{id:"dv",hidden:""});document.body.append(box);
const TABS=["Partie","IA","Stats","Journal","Sagas","Tests"];let cur=localStorage.getItem("fabula-dev-tab")||"Partie",overlay=false;
tab.onclick=()=>{box.hidden=!box.hidden;if(!box.hidden)render()};
const need=()=>{if(!F.G){return el("p",{cls:"mut"},"Lance une partie pour utiliser cet onglet.")}return null};
const upd=()=>{try{F.computeVis();F.updatePanel()}catch(e){}render()};
const btn=(t,fn,dis)=>{const b=el("button",{on:{click:()=>{fn();}}},t);if(dis)b.disabled=true;return b};
const row=(...k)=>el("div",{cls:"row"},...k);
const nm=u=>u.k?F.HEROES[u.k].name:"Soldat";

function render(){
 box.innerHTML="";
 box.append(el("header",{},el("b",{},"Mode développeur"),btn("Couper le mode dev",()=>{try{localStorage.setItem("fabula-dev","0")}catch(e){}location.href=location.pathname}),btn("✕",()=>{box.hidden=true})));
 const nav=el("nav");for(const t of TABS){const b=btn(t,()=>{cur=t;try{localStorage.setItem("fabula-dev-tab",t)}catch(e){}render()});if(t===cur)b.className="on";nav.append(b)}box.append(nav);
 const bd=el("div",{cls:"bd"});box.append(bd);
 ({Partie:tPartie,IA:tIA,Stats:tStats,Journal:tJournal,Sagas:tSagas,Tests:tTests})[cur](bd)}

// ---------- Partie ----------
function tPartie(bd){const n=need();if(n)return bd.append(n);const G=F.G,A=G.teams.af,K=G.teams.ak;
 bd.append(el("p",{cls:"mut"},`Tour ${G.turn} · joue : ${G.cur==="af"?"toi":"adversaire"} · difficulté : ${G.diff} · ${G.opts.mission?"mission « "+G.opts.mission.titre+" »":"partie rapide"}`));
 bd.append(el("h4",{},"Affichage"),row(btn(F.fog?"Brouillard : activé":"Brouillard : coupé",()=>{F.setFog(!F.fog);upd()}),btn(F.AUTO?"IA joue pour moi : oui":"IA joue pour moi : non",()=>{const on=!F.AUTO;F.setAuto(on);if(on&&F.G.cur==="af"&&!F.busy&&!F.G.over)F.aiTurn("af");render()}),btn("Accéléré",()=>{F.setFast(true)}),btn("Normal",()=>{F.setFast(false)})));
 bd.append(el("h4",{},"Ressources"),
  row(el("span",{},`Toi : ${A.off} Off · ${A.fer} Fer`),btn("+10 Off",()=>{A.off+=10;upd()}),btn("+5 Fer",()=>{F.addFer("af",5);upd()})),
  row(el("span",{},`Adv. : ${K.off} Off · ${K.fer} Fer`),btn("+10 Off",()=>{K.off+=10;upd()}),btn("+5 Fer",()=>{F.addFer("ak",5);upd()})),
  row(el("span",{},"Tour"),btn("−1",()=>{G.turn=Math.max(1,G.turn-1);upd()}),btn("+1",()=>{G.turn++;upd()})));
 bd.append(el("h4",{},"Unités"),
  row(btn("Recharger mes pouvoirs",()=>{for(const u of F.live())if(u.team==="af")u.cd=0;upd()}),btn("Soigner mes unités",()=>{for(const u of F.live())if(u.team==="af")u.pv=u.max;upd()}),btn("Réactiver mes unités",()=>{for(const u of F.live())if(u.team==="af"){u.moved=u.acted=false}upd()})));
 const s=F.sel;
 if(s)bd.append(row(el("span",{},`Sélection : ${nm(s)} (${s.team==="af"?"à toi":"adverse"}) ${s.pv}/${s.max} PV`),btn("Vaincre",()=>{s.pv=0;F.fall(s,s.team==="af"?"ak":"af");upd()}),btn("PV au max",()=>{s.pv=s.max;upd()}),btn("+1 PV max",()=>{s.max++;s.pv++;upd()})));
 else bd.append(el("p",{cls:"mut"},"Touche une unité sur la carte pour agir dessus."));
 const sk=el("select");sk.append(el("option",{value:""},"Soldat"));for(const k in F.HEROES)sk.append(el("option",{value:k},F.HEROES[k].name));
 const st=el("select");st.append(el("option",{value:"af"},"à moi"),el("option",{value:"ak"},"adverse"));
 bd.append(row(el("span",{},"Ajouter"),sk,st,btn("au Foyer",()=>{const t=st.value,f=G.teams[t].foyer,src=F.sel&&F.sel.team===t?F.sel:f,p=F.freeNear(src.x,src.y);if(!p)return;const u=F.mkUnit(t,sk.value||null,p[0],p[1]);u.moved=u.acted=false;G.units.push(u);upd()})));
 bd.append(el("h4",{},"Foyers"),row(el("span",{},`Toi ${A.foyer.str}/${A.foyer.max} · adv. ${K.foyer.str}/${K.foyer.max}`),btn("Foyer adverse à 1",()=>{K.foyer.str=1;upd()}),btn("Le mien à 1",()=>{A.foyer.str=1;upd()})));
 bd.append(el("h4",{},"Fin de partie"),row(btn("Gagner",()=>F.gameOver("af","Victoire forcée (mode dev).")),btn("Perdre",()=>F.gameOver("ak","Défaite forcée (mode dev).")),btn("Finir mon tour",()=>{if(F.G.cur==="af"&&!F.busy)F.endTurn("af")}),btn("Effacer la sauvegarde",()=>F.clearSave())));
}

// ---------- IA ----------
function tIA(bd){const n=need();if(n)return bd.append(n);
 bd.append(el("p",{cls:"mut"},"Touche une unité (à toi ou adverse) : la carte affiche la note que l'IA donnerait à chaque case qu'elle peut atteindre. La meilleure case est encadrée en or."));
 bd.append(row(btn(overlay?"Notes sur la carte : affichées":"Notes sur la carte : cachées",()=>{overlay=!overlay;render()})));
 const u=F.sel;if(!u){bd.append(el("p",{},"Aucune unité sélectionnée."));return}
 const sc=scores(u);if(!sc.length)return;const best=sc[0];
 bd.append(el("h4",{},`${nm(u)} — meilleure case (${best.x},${best.y}) : ${best.s.toFixed(1)}`));
 const t=el("table");t.append(el("tr",{},el("th",{},"case"),el("th",{},"note"),el("th",{},"détail")));
 for(const c of sc.slice(0,8))t.append(el("tr",{},el("td",{},`${c.x},${c.y}`),el("td",{},c.s.toFixed(1)),el("td",{cls:"mut"},Object.entries(c.d).map(([k,v])=>`${k} ${v>0?"+":""}${(+v).toFixed(1)}`).join(" · "))));
 bd.append(t);
 bd.append(el("h4",{},"Objectifs vus par cette unité"));const ob=F.objectives(u).sort((a,b)=>b[2]-a[2]).slice(0,10);
 bd.append(el("div",{cls:"mut"},ob.map(o=>`(${o[0]},${o[1]}) valeur ${o[2]}`).join(" · ")));
 bd.append(el("p",{cls:"mut"},"note = objectif (valeur − 0,55 × distance) + autel + village + attaque − danger + fonder + forêt"));
}
let scCache={u:null,turn:0,at:0,list:[]};
function scores(u){const now=performance.now();if(scCache.u===u&&now-scCache.at<500)return scCache.list;
 const obs=F.objectives(u),R=F.reachOf2(u),L=[];for(const k of [u.x+","+u.y,...R.dest]){const[x,y]=k.split(",").map(Number);const r=F.tileScore(u,x,y,obs);L.push({x,y,s:r.s,d:r.d})}
 L.sort((a,b)=>b.s-a.s);scCache={u,at:now,list:L};return L}
window.__devDraw=(ctx,ox,oy,T)=>{if(!overlay||!F.G||!F.sel||F.G.over)return;const L=scores(F.sel);if(!L.length)return;const mx=L[0].s,mn=L[L.length-1].s;
 ctx.font="bold 9px monospace";ctx.textAlign="center";
 for(const c of L){const k=(c.s-mn)/Math.max(.01,mx-mn);ctx.fillStyle=`rgba(${Math.round(255*(1-k))},${Math.round(200*k+40)},60,.35)`;ctx.fillRect(c.x*T+ox+1,c.y*T+oy+1,T-2,T-2);
  ctx.fillStyle="#0d0907";ctx.fillText(c.s.toFixed(1),c.x*T+ox+17,c.y*T+oy+20);ctx.fillStyle="#f6ebdc";ctx.fillText(c.s.toFixed(1),c.x*T+ox+16,c.y*T+oy+19)}
 const b=L[0];ctx.strokeStyle="#f2d27a";ctx.lineWidth=2;ctx.strokeRect(b.x*T+ox+1,b.y*T+oy+1,T-2,T-2)};

// ---------- Stats ----------
function tStats(bd){const n=need();if(n)return bd.append(n);const G=F.G,H=(G.hist||[]).slice();
 H.push({t:G.turn,fa:G.teams.af.fer,fk:G.teams.ak.fer,aa:F.altars.filter(a=>a.team==="af").length,ak:F.altars.filter(a=>a.team==="ak").length,ua:F.live().filter(u=>u.team==="af").length,uk:F.live().filter(u=>u.team==="ak").length,oa:G.teams.af.off,ok:G.teams.ak.off});
 bd.append(el("h4",{},"Ferveur par tour"),chart(H,[["fa","#2fae7e","toi"],["fk","#d4553a","adv."]],F.WIN));
 bd.append(el("h4",{},"Autels tenus"),chart(H,[["aa","#2fae7e","toi"],["ak","#d4553a","adv."]],F.altars.length));
 bd.append(el("h4",{},"Unités en jeu"),chart(H,[["ua","#2fae7e","toi"],["uk","#d4553a","adv."]]));
 const f=fun(H);bd.append(el("h4",{},"Indices de la partie"),el("div",{},`Changements de tête : ${f.swaps} · plus grand écart : ${f.maxGap} · écart actuel : ${f.gap}`),el("div",{},`Légendes vaincues : toi ${G.kills.af}, adversaire ${G.kills.ak}`));
 const st=G.st||{},keys=Object.keys(st).sort();if(keys.length){bd.append(el("h4",{},"Compteurs"));const t=el("table");for(const k of keys){const[c,w]=k.split(":");t.append(el("tr",{},el("td",{},c),el("td",{},F.HEROES[w]?F.HEROES[w].name:w),el("td",{},String(st[k]))))}bd.append(t)}}
function fun(H){let swaps=0,last=0,maxGap=0;for(const h of H){const d=h.fa-h.fk,sg=Math.sign(d);if(sg&&last&&sg!==last)swaps++;if(sg)last=sg;maxGap=Math.max(maxGap,Math.abs(d))}const z=H[H.length-1]||{fa:0,fk:0};return{swaps,maxGap,gap:z.fa-z.fk}}
function chart(H,series,ymax){const c=el("canvas",{width:340,height:120}),g=c.getContext("2d"),n=Math.max(2,H.length);let mx=ymax||1;for(const h of H)for(const[k]of series)mx=Math.max(mx,h[k]||0);
 g.strokeStyle="#3a2e27";for(let i=0;i<=4;i++){const y=110-i*25;g.beginPath();g.moveTo(24,y);g.lineTo(336,y);g.stroke()}g.fillStyle="#b8a48e";g.font="9px monospace";g.fillText(String(Math.round(mx)),2,14);g.fillText("0",2,112);
 for(const[k,col,lab]of series){g.strokeStyle=col;g.lineWidth=2;g.beginPath();H.forEach((h,i)=>{const x=24+i*(312/(n-1)),y=110-(h[k]||0)/mx*100;i?g.lineTo(x,y):g.moveTo(x,y)});g.stroke()}
 series.forEach(([,col,lab],i)=>{g.fillStyle=col;g.fillRect(40+i*60,4,8,8);g.fillStyle="#f6ebdc";g.fillText(lab,52+i*60,12)});return c}

// ---------- Journal ----------
function tJournal(bd){const n=need();if(n)return bd.append(n);const L=(F.G.dlog||[]).slice().reverse();
 bd.append(el("p",{cls:"mut"},`${L.length} messages, du plus récent au plus ancien.`));const d=el("div",{cls:"log"});for(const[t,c,x]of L)d.append(el("div",{cls:c==="ak"?"ak":""},`T${t} · ${x}`));bd.append(d)}

// ---------- Sagas ----------
function tSagas(bd){const d=F.campLoad();
 bd.append(row(btn("Tout débloquer (3 ★)",()=>{const d=F.campLoad();for(const m of F.MISSIONS)d[m.id]=3;F.campSave(d);render()}),btn("Effacer la progression",()=>{F.campSave({});render()})));
 for(const sg of F.SAGAS){bd.append(el("h4",{},sg.nom+(sg.soon?" (bientôt)":"")));for(const ch of sg.chapitres||[])for(const m of ch.missions)bd.append(row(el("span",{},`${m.id} · ${m.titre} ${d[m.id]?"★".repeat(d[m.id]):"—"}`),btn("Jouer",()=>{box.hidden=true;F.startMission(m)})))}}

// ---------- Tests ----------
let tRes=null,tRun=false;
function tTests(bd){
 const PANTH={Orishas:["shango","oya","yemoja","esu","ochosi"],"Orishas (autres)":["ogun","oshun","shango","oya","yemoja"],Akan:F.AKAN.slice()};
 const pa=el("select"),pb=el("select");for(const k in PANTH){pa.append(el("option",{},k));pb.append(el("option",{},k))}pb.value="Akan";
 const sa=el("select"),sb=el("select");for(const k of ["équilibré",...Object.keys(F.STYLES||{})]){sa.append(el("option",{},k));sb.append(el("option",{},k))}
 const df=el("select");for(const k of ["facile","normal","difficile"])df.append(el("option",{},k));df.value="normal";
 const nn=el("select");for(const k of [10,20,50,100])nn.append(el("option",{},String(k)));
 bd.append(el("p",{cls:"mut"},"Fait jouer l'IA contre elle-même, en accéléré, puis résume les parties. Le camp A joue en premier. La difficulté ne change que le camp B."));
 bd.append(row(el("span",{},"A"),pa,sa),row(el("span",{},"B"),pb,sb),row(el("span",{},"Difficulté"),df,el("span",{},"Parties"),nn));
 const go=btn(tRun?"En cours…":"Lancer",async()=>{if(tRun)return;tRun=true;render();tRes=await runTests(PANTH[pa.value],PANTH[pb.value],df.value,+nn.value,sa.value,sb.value,p=>{const e=$("#dv-prog");if(e)e.textContent=p});tRun=false;render()},tRun);
 bd.append(row(go,tRun?btn("Arrêter",()=>{tStop=true}):null,el("span",{id:"dv-prog",cls:"mut"},"")));
 if(tRes)bd.append(resume(tRes));}
let tStop=false;
async function runTests(A,B,diff,n,sa,sb,prog){tStop=false;const out=[];F.setFast(true);F.setAuto(true);F.show("partie");
 const S=F.STYLES||{};F.STRAT.af=S[sa]?sa:null;F.STRAT.ak=S[sb]?sb:null;
 for(let i=0;i<n&&!tStop;i++){prog(`partie ${i+1}/${n}`);F.newGame(A.slice(),{ai:B.slice(),diff});const t0=performance.now();
  while(!F.G.over&&performance.now()-t0<120000)await new Promise(r=>setTimeout(r,25));
  const G=F.G,H=(G.hist||[]).concat([{fa:G.teams.af.fer,fk:G.teams.ak.fer}]),f=fun(H);
  out.push({win:G.over?G.over.win:null,why:G.over?G.over.why:"bloquée",turn:G.turn,fa:G.teams.af.fer,fk:G.teams.ak.fer,ka:G.kills.af,kk:G.kills.ak,swaps:f.swaps,
   early:(()=>{const h=H.find(h=>h.t===6);return h?Math.sign(h.fa-h.fk):0})(),oa:G.teams.af.off,ok:G.teams.ak.off})}
 F.STRAT.af=F.STRAT.ak=null;F.setAuto(false);F.setFast(false);F.clearSave();prog("terminé");return{A:A.join(", "),B:B.join(", "),diff,sa,sb,out}}
function resume(R){const o=R.out,n=o.length;if(!n)return el("p",{},"Aucune partie.");const pc=x=>Math.round(100*x/n)+" %";
 const wa=o.filter(r=>r.win==="af").length,wb=o.filter(r=>r.win==="ak").length,why={};for(const r of o){const k=/Ferveur.*atteint/.test(r.why)?"Ferveur":/Foyer/.test(r.why)?"prise du Foyer":/Fin du tour/.test(r.why)?"fin des tours":r.why;why[k]=(why[k]||0)+1}
 const avg=f=>(o.reduce((s,r)=>s+f(r),0)/n).toFixed(1);
 const close=o.filter(r=>Math.abs(r.fa-r.fk)<=5).length,comeback=o.filter(r=>r.early&&r.win&&((r.early>0)!==(r.win==="af"))).length;
 const t=el("table");const tr=(a,b)=>t.append(el("tr",{},el("td",{},a),el("td",{},b)));
 tr("A (joue en premier)",`${R.A} — ${R.sa}`);tr("B",`${R.B} — ${R.sb} · ${R.diff}`);tr("Victoires A / B",`${wa} (${pc(wa)}) / ${wb} (${pc(wb)})`);
 tr("Fin de partie",Object.entries(why).map(([k,v])=>`${k} ${v}`).join(" · "));tr("Tours en moyenne",avg(r=>r.turn));tr("Légendes vaincues (A / B)",`${avg(r=>r.ka)} / ${avg(r=>r.kk)}`);
 tr("Changements de tête",avg(r=>r.swaps)+" par partie");tr("Parties serrées (écart ≤ 5)",`${close} (${pc(close)})`);tr("Remontées (mené au tour 6, gagne)",`${comeback} (${pc(comeback)})`);tr("Offrandes non dépensées (A / B)",`${avg(r=>r.oa)} / ${avg(r=>r.ok)}`);
 return el("div",{},el("h4",{},"Résultats"),t)}

render();
setInterval(()=>{if(!box.hidden&&(cur==="Stats")&&F.G)render()},1500);
})();
