// Partie à 3 ou 4 joueurs : écran de préparation (format, qui joue chaque couleur, difficulté), puis choix de 3 Légendes par personne.
// Le moteur (carte, tours, élimination, victoire) est dans jeu.js, fonction newMulti.
(()=>{
const F=window.__fabula,$=id=>document.getElementById(id),el=(t,p={},...c)=>{const e=Object.assign(document.createElement(t),p);e.append(...c.filter(x=>x!=null));return e};
const CLE="fabula-quatre",COINS=F.COINS,TOUS=[...F.ORISHAS,...F.AKAN],EQ={af:0,bl:0,ak:1,jn:1};
const R0={format:"solo",qui:{af:"h",ak:"h",jn:"o",bl:"o"},diff:"normal"};
let R=Object.assign({},R0);try{const d=JSON.parse(localStorage.getItem(CLE));if(d&&d.qui)R=Object.assign({},R0,d)}catch(e){}
const garder=()=>{try{localStorage.setItem(CLE,JSON.stringify(R))}catch(e){}};
const melange=L=>{const a=L.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const camps=()=>COINS.filter(t=>R.qui[t]!=="v"),hum=()=>COINS.filter(t=>R.qui[t]==="h");
function probleme(){if(!hum().length)return "Il faut au moins une personne.";if(camps().length<3)return "Il faut au moins 3 camps.";return ""}
function seg(opts,val,set){const d=el("div",{className:"seg"});for(const[v,l]of opts){const b=el("button",{type:"button",textContent:l});b.setAttribute("aria-pressed",String(v===val));b.onclick=()=>{set(v);F.son("select");garder();rendre()};d.append(b)}return d}
function rendre(){const c=$("qCorps");c.replaceChildren();const duel=R.format==="equipes";if(duel)for(const t of COINS)if(R.qui[t]==="v")R.qui[t]="o";
 c.append(el("div",{className:"q-l"},el("b",{textContent:"Format"}),seg([["solo","Chacun pour soi"],["equipes","2 contre 2"]],R.format,v=>{R.format=v})));
 c.append(el("p",{className:"q-p",textContent:duel?`Bleu et blanc contre rouge et jaune. Les alliés partagent leur vue et leur Ferveur : première équipe à ${F.QUATRE.winEq}, ou dernière debout.`:`Un seul gagnant : le premier à ${F.QUATRE.win} Ferveur, ou le dernier debout. Un joueur dont le Foyer tombe quitte la partie.`}));
 const g=el("div",{className:"q-g"});for(const t of duel?["af","bl","ak","jn"]:COINS){const l=el("div",{className:"q-j"+(R.qui[t]==="v"?" vide":"")});l.style.setProperty("--c",F.P[t]);
  l.append(el("i"),el("b",{textContent:F.NOMA[t][0].toUpperCase()+F.NOMA[t].slice(1)}),seg([["h","Joueur"],["o","Ordi"],...(duel?[]:[["v","Vide"]])],R.qui[t],v=>{R.qui[t]=v}));g.append(l)}
 c.append(g);if(COINS.some(t=>R.qui[t]==="o"))c.append(el("div",{className:"q-l"},el("b",{textContent:"Ordinateur"}),seg(Object.entries(F.DIFFS),R.diff,v=>{R.diff=v})));
 const p=probleme(),n=hum().length;$("qNote").textContent=p||(n>1?`${n} personnes sur cet appareil : on se le passe à chaque tour.`:"");$("qNote").classList.toggle("ko",!!p);$("qGo").disabled=!!p}
function ouvrir(){F.show("quatre");rendre()}
// chaque personne choisit ses 3 Légendes, puis l'ordinateur prend les siennes parmi celles qui restent
function choix(i=0,pk={}){const H=hum();if(i>=H.length){lancer(pk);return}const t=H[i],seul=H.length===1;
 F.choisir(seul?"Choisis tes 3 Légendes":`${F.NOMJ[t]} : choisis tes 3 Légendes`,"Les 2 premières entrent en jeu, la troisième attend à ton Foyer : tu l'invoqueras avec des Offrandes.",l=>{pk[t]=l;choix(i+1,pk)},
  {n:3,vide:!seul,bouton:i<H.length-1?"Joueur suivant":"Au combat",retour:()=>i?choix(i-1,pk):ouvrir()})}
// l'ordinateur prend ses Légendes parmi celles qui restent
function completer(pk,C){const pris=new Set(Object.values(pk).flat());for(const t of C)if(!pk[t]){const L=melange(TOUS.filter(k=>!pris.has(k)));if(L.length<3)L.push(...melange(TOUS.filter(k=>!L.includes(k))));pk[t]=L.slice(0,3);pk[t].forEach(k=>pris.add(k))}return pk}
function lancer(pk){const C=camps();completer(pk,C);
 const eq=R.format==="equipes"?Object.fromEntries(C.map(t=>[t,EQ[t]])):null;
 F.lancer([],{multi:{camps:C,hum:hum(),pk,eq,ordre:ordre(C,eq)},diff:R.diff});
 const o=F.G.ordre;F.log(`Le cauri a choisi : ${F.NOMJ[o[0]].toLowerCase()} commence. Les suivants reçoivent un peu de Ferveur.`)}
// on joue dans le sens des aiguilles d'une montre ; à 2 contre 2, une équipe puis l'autre. Le premier est tiré au sort.
function ordre(C,eq){const L=eq?["af","ak","bl","jn"]:C,i=Math.floor(Math.random()*L.length);return[...L.slice(i),...L.slice(0,i)]}
$("bQuatre").addEventListener("click",()=>{F.son("select");ouvrir()});$("qRetour").addEventListener("click",()=>{F.son("select");F.show("titre")});$("qGo").addEventListener("click",()=>{if(probleme())return;F.son("select");choix()});
window.FabulaQuatre={EQ,completer,ouvrir,ordre,lancer,get reglages(){return R}};
})();
