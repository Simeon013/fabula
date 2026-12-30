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
#dv label{display:flex;gap:6px;align-items:center}#dv input[type=number]{width:64px}
#dv .warn{background:#5a2a1a;border:1px solid #d4553a;padding:5px 7px;margin-bottom:8px}
#dv-bar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(var(--basH,150px) + 8px);z-index:8999;display:flex;gap:4px;align-items:center;flex-wrap:wrap;justify-content:center;max-width:96vw;background:#1a1412ee;border:2px solid #f08a3c;padding:5px 7px;font:12px monospace;color:#f6ebdc}
#dv-bar[hidden]{display:none}
@media (max-width:600px){#dv-bar{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;padding:4px;gap:3px}#dv-bar b{display:none}#dv-bar button{padding:4px 5px;flex:none}}
#dv-bar button{font:12px monospace;background:#2a201b;color:#f6ebdc;border:1px solid #6b5444;padding:4px 7px;cursor:pointer}
#dv-bar button.on{background:#f08a3c;color:#0d0907}
`;
document.head.append(el("style",{},css+"#dv .dv-slots{display:grid;grid-template-columns:1fr 1fr;gap:4px 8px;margin:4px 0 6px}#dv .dv-slots label{display:flex;flex-direction:column;gap:2px;font-size:11px;text-align:left}#dv .dv-slots select{width:100%}"));
const tab=el("div",{id:"dv-tab",title:"Mode développeur"},"DEV");document.body.append(tab);
const box=el("div",{id:"dv",hidden:""});document.body.append(box);
const TABS=["Partie","Regarder","Règles","Son","IA","Stats","Journal","Sagas","Tests"];let cur=localStorage.getItem("fabula-dev-tab")||"Partie",overlay=false;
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
 if(rulesChanged())bd.append(el("div",{cls:"warn"},"Règles modifiées (onglet Règles) : elles s'appliquent aux nouvelles parties dans ce navigateur."));
 ({Partie:tPartie,Regarder:tRegarder,"Règles":tRegles,Son:tSon,IA:tIA,Stats:tStats,Journal:tJournal,Sagas:tSagas,Tests:tTests}[cur]||tPartie)(bd)}

let tRes=null,tRun=false;
// ---------- règles réglables (gardées dans ce navigateur) ----------
const RK="fabula-dev-rules";try{const r=JSON.parse(localStorage.getItem(RK)||"null");if(r)Object.assign(F.RULES,r)}catch(e){}
const rulesChanged=()=>Object.keys(F.RULES0).some(k=>F.RULES[k]!==F.RULES0[k]);
const saveRules=()=>{try{rulesChanged()?localStorage.setItem(RK,JSON.stringify(F.RULES)):localStorage.removeItem(RK)}catch(e){}};
const RDEF=[["win","Ferveur pour gagner",10,99],["maxt","Nombre de tours",5,40],["offDep","Offrandes au départ",0,40],["foyer","Solidité du Foyer",5,60],["foyerUp","Solidité gagnée par renforcement",0,10],["foyerInc","Offrandes du Foyer par tour",0,10],["village","Offrandes par village et par tour",0,6],["soldat","Coût d'un soldat",1,12],["oubli","Tours d'oubli d'une Légende vaincue",1,6],["kill","Ferveur par Légende vaincue",0,6],["villFer","Villages pour +1 Ferveur par tour (0 = coupé)",0,10]];
function tRegles(bd){
 bd.append(el("p",{cls:"mut"},"Ces réglages valent pour les prochaines parties lancées dans ce navigateur (parties normales, parties regardées et tests). Les joueurs en ligne ne sont pas concernés."));
 for(const[k,lab,mn,mx]of RDEF){const i=el("input",{type:"number",min:mn,max:mx,value:F.RULES[k]});i.onchange=()=>{const v=Math.max(mn,Math.min(mx,+i.value||0));F.RULES[k]=v;saveRules();render()};
  bd.append(row(el("label",{},i,lab+(F.RULES[k]!==F.RULES0[k]?` (normal : ${F.RULES0[k]})`:""))))}
 for(const[k,lab]of [["sanct","Sanctuaire : une unité sur son propre autel subit 1 dégât de moins"],["offr","Offrande au récit : 8 Offrandes → +2 Ferveur, 1 fois par tour"]]){const c=el("input",{type:"checkbox"});c.checked=!!F.RULES[k];c.onchange=()=>{F.RULES[k]=c.checked;saveRules();render()};bd.append(row(el("label",{},c,lab)))}
 bd.append(row(btn("Revenir aux règles normales",()=>{Object.assign(F.RULES,F.RULES0);saveRules();render()})));exportBtn(bd)}

// ---------- son : choix des musiques, essai de la tension, effets ----------
const SFXN=["select","pas","ordre","achat","recrute","invoque","retour","defriche","cauris","autel","tour","cutin","mission","alerte","chute"];
function tSon(bd){const M=window.MUSIC;if(!M)return bd.append(el("p",{cls:"mut"},"music.js n'est pas chargé."));
 bd.append(el("p",{cls:"mut"},"Ces choix valent pour ce navigateur. Pour les rendre officiels pour tout le monde, utilise « Copier mes réglages dev » en bas et envoie-moi le texte."));
 const opts=[["code","Composée en code"],...Object.entries(M.FICHIERS).map(([k,f])=>[k,f.nom])],ch=M.choix;
 bd.append(el("h4",{},"Musiques"));const g=el("div",{cls:"dv-slots"});
 for(const[slot,lab]of[["titre","Écran titre"],["partie","Pendant la partie"]]){const s=el("select");for(const[v,t]of opts){const o=el("option",{value:v},t+(v===M.CHOIX0[slot]?" ★":""));if(v===ch[slot])o.selected=true;s.append(o)}
  s.onchange=()=>{M.choisir({[slot]:s.value});M.play(slot);render()};g.append(el("label",{},lab,s))}
 bd.append(g,el("p",{cls:"mut"},"★ = choix par défaut (Bible)."));
 const c=el("input",{type:"checkbox"});c.checked=!!ch.tension;c.onchange=()=>{M.choisir({tension:c.checked});render()};
 bd.append(row(el("label",{},c,"Ajouter les tambours de tension (code) par-dessus le morceau de partie")));
 bd.append(row(btn("▶ Titre",()=>{M.play("titre");setTimeout(render,700)}),btn("▶ Partie",()=>{M.play("partie");setTimeout(render,700)}),btn("■ Stop",()=>{M.stop();setTimeout(render,1400)}),
  el("span",{cls:"mut"},M.cur?`en cours : ${M.cur} (${M.src})`:"silence")));
 const t=el("input",{type:"range",min:0,max:100,step:5,value:Math.round((M.tens||0)*100)}),tv=el("span",{},Math.round((M.tens||0)*100)+" %");
 t.oninput=()=>{M.tension(+t.value/100);tv.textContent=t.value+" %"};
 bd.append(row(el("label",{},"Tension",t,tv)),el("p",{cls:"mut"},"En partie, le jeu règle la tension tout seul (menace sur le Foyer, fin proche…). Sur un morceau en fichier, elle ne s'entend qu'avec les tambours de tension cochés."));
 if(M.choix.titre!==M.CHOIX0.titre||M.choix.partie!==M.CHOIX0.partie||!!M.choix.tension!==!!M.CHOIX0.tension)bd.append(row(btn("Revenir aux musiques par défaut",()=>{M.choisir(Object.assign({},M.CHOIX0));render()})));
 bd.append(el("h4",{},"Effets"));const fx=row();
 if(window.SFX){for(const n of SFXN)if(SFX[n])fx.append(btn(n,()=>SFX[n](true)));fx.append(btn("attaque",()=>SFX.attaque("shango")),btn("touche",()=>SFX.touche("ogun")),btn("pouvoir",()=>SFX.pouvoir("shango")),btn("victoire",()=>SFX.fin(true)),btn("défaite",()=>SFX.fin(false)))}
 bd.append(fx);exportBtn(bd)}
// tous les réglages dev de ce navigateur, à coller dans un message pour les rendre officiels
function exportBtn(bd){const out=el("span",{cls:"mut"});bd.append(el("h4",{},"Partager"),row(btn("Copier mes réglages dev",async()=>{
 const d={regles:{},musique:window.MUSIC?MUSIC.choix:null};for(const k in F.RULES0)if(F.RULES[k]!==F.RULES0[k])d.regles[k]=F.RULES[k];
 const txt="Réglages dev Fabula : "+JSON.stringify(d);let ok=false;try{await Promise.race([navigator.clipboard.writeText(txt),new Promise((_,n)=>setTimeout(n,1500))]);ok=true}catch(e){}
 if(ok)out.textContent="Copié ✓";else{const ta=el("textarea",{rows:3,style:"width:100%"});ta.value=txt;out.replaceWith(ta);ta.select()}}),out))}

// ---------- barre de contrôle (vitesse, pause, pas à pas) ----------
const bar=el("div",{id:"dv-bar",hidden:""});document.body.append(bar);
const SPEEDS=[.25,.5,1,2,4,8];
function drawBar(){bar.innerHTML="";bar.append(el("b",{},"IA contre IA"),btn(F.PAUSE?"▶ Reprendre":"⏸ Pause",()=>{F.setPause(!F.PAUSE);drawBar()}),btn("⏭ Pas",()=>{F.setPause(true);F.step();drawBar()}));
 for(const v of SPEEDS){const b=btn("×"+v,()=>{F.setSpd(v);drawBar()});if(F.SPD===v)b.className="on";bar.append(b)}
 bar.append(btn(F.fog?"Brouillard ✓":"Brouillard ✗",()=>{F.setFog(!F.fog);try{F.computeVis()}catch(e){}drawBar()}),btn("Prendre la main",()=>{F.setAuto(false);F.setPause(false);drawBar()}),btn("Arrêter",()=>{F.setAuto(false);F.setPause(false);if(F.G&&!F.G.over)F.gameOver(null,"Partie arrêtée (mode développeur).")}))}
let barK="";setInterval(()=>{const on=!!(F.G&&!F.G.over&&(F.AUTO||F.PAUSE)&&!tRun);bar.hidden=!on;const k=[on,F.PAUSE,F.SPD,F.fog,F.AUTO].join();if(on&&k!==barK)drawBar();barK=k},300);

// ---------- Regarder une partie IA contre IA ----------
const PANTH={Orishas:["shango","oya","yemoja","esu","ochosi"],"Orishas (autres)":["ogun","oshun","shango","oya","yemoja"],Akan:["tano","yaa","sasabonsam","anansi","asase"],"Égypte":["horus","isis","osiris","seth","anubis"],"Égypte (autres)":["sekhmet","sobek","horus","isis","osiris"],Vodun:["mawulisa","legba","dan","heviosso","sakpata"],"Vodun (autres)":["gu","mamiwata","heviosso","legba","dan"]};
const styleSel=v=>{const s=el("select");s.append(el("option",{value:""},"équilibrée"));for(const k in F.STYLES)s.append(el("option",{value:k},k+" — "+F.STYLES[k].txt));s.value=v||"";return s};
const SUR="Sur mesure";
function teamPick(st,key){const ps=el("select");for(const k of [...Object.keys(PANTH),SUR])ps.append(el("option",{},k));ps.value=st[key];const slots=el("div",{cls:"dv-slots"});
 const draw=()=>{slots.innerHTML="";if(ps.value!==SUR)return;const L=st[key+"L"];const ss=[];
  for(let i=0;i<5;i++){const s=el("select");s.append(el("option",{value:""},i===0?"(choisir)":"(aucune)"));for(const k in F.HEROES)s.append(el("option",{value:k},F.HEROES[k].name));s.value=L[i]||"";
   s.onchange=()=>{L[i]=s.value;dis()};ss.push(s);slots.append(el("label",{},el("span",{cls:"mut"},i<3?"Carte "+(i+1):"Invoc. "+(i-2)),s))}
  const dis=()=>{for(const s of ss)for(const o of s.options)o.disabled=!!o.value&&o.value!==s.value&&ss.some(t=>t!==s&&t.value===o.value)};dis()};
 ps.onchange=()=>{if(ps.value===SUR&&!st[key+"L"])st[key+"L"]=PANTH[st[key]]?PANTH[st[key]].slice():PANTH.Orishas.slice();st[key]=ps.value;draw()};draw();
 return{node:el("div",{},ps,slots),get:()=>ps.value===SUR?st[key+"L"].filter(Boolean):PANTH[ps.value].slice()}}
const T={pa:"Orishas",pb:"Akan"};
let W={pa:"Orishas",pb:"Akan",sa:"",sb:"",diff:"normal",fog:false,spd:1,taille:"petite"};
function watch(){F.STRAT.af=W.sa||null;F.STRAT.ak=W.sb||null;F.setFast(false);F.setPause(false);F.setSpd(W.spd);F.setAuto(true);F.setFog(W.fog);box.hidden=true;F.show("partie");F.newGame(W.A.slice(),{ai:W.B.slice(),diff:W.diff,taille:W.taille})}
function tRegarder(bd){
 bd.append(el("p",{cls:"mut"},"Lance une partie où l'IA joue les deux camps, à la vitesse que tu veux. Une barre de contrôle apparaît au-dessus du panneau du bas : pause, pas à pas (une action à la fois), vitesse, brouillard, reprendre la main pour jouer le camp vert."));
 const pa=teamPick(W,"pa"),pb=teamPick(W,"pb"),sa=styleSel(W.sa),sb=styleSel(W.sb),df=el("select");for(const k of ["facile","normal","difficile"])df.append(el("option",{},k));df.value=W.diff;
 const tl=el("select");for(const k of ["petite","moyenne","grande"])tl.append(el("option",{},k));tl.value=W.taille;
 const fg=el("input",{type:"checkbox"});fg.checked=W.fog;const sp=el("select");for(const v of SPEEDS)sp.append(el("option",{value:v},"×"+v));sp.value=String(W.spd);
 bd.append(el("h4",{},"Camp vert (joue en premier)"),pa.node,row(sa),el("h4",{},"Camp rouge"),pb.node,row(sb),el("h4",{},"Réglages"),row(el("span",{},"Difficulté du camp rouge"),df),row(el("span",{},"Taille de carte"),tl),row(el("label",{},fg,"Brouillard (vu du camp vert)")),row(el("span",{},"Vitesse"),sp));
 bd.append(row(btn("▶ Lancer la partie",()=>{const A=pa.get(),B=pb.get();if(!A.length||!B.length)return alert("Choisis au moins une Légende par camp.");Object.assign(W,{A,B,sa:sa.value,sb:sb.value,diff:df.value,fog:fg.checked,spd:+sp.value,taille:tl.value});
  watch()})));
 if(F.G&&F.AUTO&&!F.G.over)bd.append(el("p",{cls:"ok"},"Une partie IA contre IA est en cours."));}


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
function tTests(bd){
 const pa=teamPick(T,"pa"),pb=teamPick(T,"pb");
 const sa=styleSel(""),sb=styleSel("");
 const df=el("select");for(const k of ["facile","normal","difficile"])df.append(el("option",{},k));df.value="normal";
 const nn=el("select");for(const k of [10,20,50,100])nn.append(el("option",{},String(k)));
 bd.append(el("p",{cls:"mut"},"Fait jouer l'IA contre elle-même. Le camp A joue en premier. La difficulté ne change que le camp B."));
 bd.append(el("h4",{},"Camp A"),pa.node,row(sa),el("h4",{},"Camp B"),pb.node,row(sb),row(el("span",{},"Difficulté"),df,el("span",{},"Parties"),nn));
 const go=btn(tRun?"En cours…":"Lancer",async()=>{if(tRun)return;tRun=true;render();const A=pa.get(),B=pb.get();if(!A.length||!B.length){tRun=false;render();return alert("Choisis au moins une Légende par camp.")}tRes=await runTests(A,B,df.value,+nn.value,sa.value,sb.value,p=>{const e=$("#dv-prog");if(e)e.textContent=p});tRun=false;render()},tRun);
 bd.append(row(go,tRun?btn("Arrêter",()=>{tStop=true}):null,btn("👁 Regarder une partie",()=>{const A=pa.get(),B=pb.get();if(!A.length||!B.length)return alert("Choisis au moins une Légende par camp.");Object.assign(W,{A,B,sa:sa.value,sb:sb.value,diff:df.value});watch()},tRun),el("span",{id:"dv-prog",cls:"mut"},"")));
 bd.append(el("p",{cls:"mut"},"« Lancer » joue les parties en accéléré et donne un résumé. « Regarder » lance une seule partie avec ces réglages, à suivre tour par tour (vitesse, pause, pas à pas dans la barre du bas ; plus de réglages dans l'onglet Regarder)."));
 if(tRes)bd.append(resume(tRes));
 bd.append(el("h4",{},"Tournoi des personnalités"),el("p",{cls:"mut"},"Chaque personnalité cochée affronte toutes les autres, avec chaque panthéon et dans chaque ordre (4 configurations par duel). Utilise les règles de l'onglet Règles."));
 const box2=el("div",{cls:"row"}),cks={};for(const k of ["",...Object.keys(F.STYLES)]){const c=el("input",{type:"checkbox"});c.checked=true;cks[k]=c;box2.append(el("label",{},c,k||"équilibrée"))}bd.append(box2);
 const per=el("select");for(const v of [1,2,3,5])per.append(el("option",{},String(v)));per.value="2";
 bd.append(row(el("span",{},"Parties par configuration"),per,btn(tRun?"En cours…":"Lancer le tournoi",async()=>{if(tRun)return;const L=Object.keys(cks).filter(k=>cks[k].checked);if(L.length<2)return;tRun=true;render();tTour=await runTour(L,+per.value,p=>{const e=$("#dv-prog2");if(e)e.textContent=p});tRun=false;render()},tRun),el("span",{id:"dv-prog2",cls:"mut"},"")));
 if(tTour)bd.append(resumeTour(tTour));}
let tTour=null;
async function oneGame(A,B,diff){F.newGame(A.slice(),{ai:B.slice(),diff});const t0=performance.now();while(!F.G.over&&performance.now()-t0<120000)await new Promise(r=>setTimeout(r,25));
 const G=F.G,H=(G.hist||[]).concat([{t:G.turn+1,fa:G.teams.af.fer,fk:G.teams.ak.fer}]),f=fun(H),h6=H.find(h=>h.t===6);
 return{win:G.over?G.over.win:null,why:G.over?G.over.why:"bloquée",turn:G.turn,fa:G.teams.af.fer,fk:G.teams.ak.fer,ka:G.kills.af,kk:G.kills.ak,swaps:f.swaps,early:h6?Math.sign(h6.fa-h6.fk):0,oa:G.teams.af.off,ok:G.teams.ak.off}}
async function runTour(L,per,prog){tStop=false;F.setFast(true);F.setAuto(true);F.setPause(false);F.show("partie");const jobs=[];
 for(const a of L)for(const b of L)if(a!==b)for(const pan of [0,1])jobs.push([a,b,pan]);const out=[];let i=0;
 for(const[a,b,pan]of jobs)for(let g=0;g<per&&!tStop;g++){prog(`partie ${++i}/${jobs.length*per}`);F.STRAT.af=a||null;F.STRAT.ak=b||null;const r=await oneGame(pan?PANTH.Akan:PANTH.Orishas,pan?PANTH.Orishas:PANTH.Akan,"normal");r.sa=a||"équilibrée";r.sb=b||"équilibrée";out.push(r)}
 F.STRAT.af=F.STRAT.ak=null;F.setAuto(false);F.setFast(false);F.clearSave();prog("terminé");return out}
function resumeTour(o){const n=o.length;if(!n)return el("p",{},"Aucune partie.");const S={};
 for(const r of o)for(const[me,w]of [[r.sa,"af"],[r.sb,"ak"]]){const x=S[me]||(S[me]={g:0,w:0,k:0});x.g++;if(r.win===w)x.w++;x.k+=w==="af"?r.ka:r.kk}
 const t=el("table");t.append(el("tr",{},el("th",{},"personnalité"),el("th",{},"victoires"),el("th",{},"Légendes vaincues / partie")));
 for(const k of Object.keys(S).sort((a,b)=>S[b].w/S[b].g-S[a].w/S[a].g))t.append(el("tr",{},el("td",{},k),el("td",{},`${Math.round(100*S[k].w/S[k].g)} % (${S[k].w}/${S[k].g})`),el("td",{},(S[k].k/S[k].g).toFixed(1))));
 const pc=x=>Math.round(100*x/n)+" %",avg=f=>(o.reduce((s,r)=>s+f(r),0)/n).toFixed(1),why={};for(const r of o){const k=/Ferveur.*atteint/.test(r.why)?"Ferveur":/Foyer/.test(r.why)?"prise du Foyer":/Fin du tour/.test(r.why)?"fin des tours":r.why;why[k]=(why[k]||0)+1}
 const t2=el("table"),tr=(a,b)=>t2.append(el("tr",{},el("td",{},a),el("td",{},b)));
 tr("Parties",String(n));tr("Fin de partie",Object.entries(why).map(([k,v])=>`${k} ${v}`).join(" · "));tr("Tours en moyenne",avg(r=>r.turn));tr("Changements de tête",avg(r=>r.swaps)+" par partie");
 tr("Parties serrées (écart ≤ 5)",pc(o.filter(r=>Math.abs(r.fa-r.fk)<=5).length));tr("Remontées (mené au tour 6, gagne)",pc(o.filter(r=>r.early&&r.win&&((r.early>0)!==(r.win==="af"))).length));
 return el("div",{},el("h4",{},"Résultats du tournoi"),t,el("p",{}),t2)}
let tStop=false;
async function runTests(A,B,diff,n,sa,sb,prog){tStop=false;const out=[];F.setFast(true);F.setAuto(true);F.show("partie");
 F.STRAT.af=sa||null;F.STRAT.ak=sb||null;F.setPause(false);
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
 tr("A (joue en premier)",`${R.A} — ${R.sa||"équilibrée"}`);tr("B",`${R.B} — ${R.sb||"équilibrée"} · ${R.diff}`);tr("Victoires A / B",`${wa} (${pc(wa)}) / ${wb} (${pc(wb)})`);
 tr("Fin de partie",Object.entries(why).map(([k,v])=>`${k} ${v}`).join(" · "));tr("Tours en moyenne",avg(r=>r.turn));tr("Légendes vaincues (A / B)",`${avg(r=>r.ka)} / ${avg(r=>r.kk)}`);
 tr("Changements de tête",avg(r=>r.swaps)+" par partie");tr("Parties serrées (écart ≤ 5)",`${close} (${pc(close)})`);tr("Remontées (mené au tour 6, gagne)",`${comeback} (${pc(comeback)})`);tr("Offrandes non dépensées (A / B)",`${avg(r=>r.oa)} / ${avg(r=>r.ok)}`);
 return el("div",{},el("h4",{},"Résultats"),t)}

render();
setInterval(()=>{if(!box.hidden&&(cur==="Stats")&&F.G)render()},1500);
})();
