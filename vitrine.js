/* Fabula — la vitrine : le vrai jeu, sans interface, qui joue une petite scène avec la Légende choisie.
   Deux moitiés dans ce fichier : dans la page, Vitrine.poser(boîte, clé) ouvre un cadre ; dans le cadre (window.VITRINE), la scène tourne en boucle. */
(function(){"use strict";
if(!window.VITRINE){
 // ---------- côté page ----------
 let page=null;const lire=()=>page||(page=fetch(location.pathname).then(r=>{if(!r.ok)throw 0;return r.text()}).then(h=>{
  const hors=["music","sfx","titre","quatre","enligne","enligne4","reactions","compte"];
  h=h.replace(/<script[^>]*src="([\w]+)\.js[^>]*><\/script>/g,(m,n)=>hors.includes(n)?"":m);
  // rien n'est lu ni écrit dans les sauvegardes du joueur
  const av=`<base href="${document.baseURI}"><script>window.VITRINE=1;try{Object.defineProperty(window,"localStorage",{value:{getItem:k=>k==="fabula-reglages"?${JSON.stringify(JSON.stringify({reduit:document.body.classList.contains("reduit"),vitesse:1}))}:k==="fabula-premiere"?"1":null,setItem(){},removeItem(){},key:()=>null,length:0}})}catch(e){}<\/script><style>#partie>*:not(#jeu):not(#cutin),.voile,.marque,#titre,#guide{display:none!important}#cutin small{display:none}.cutin{border-width:3px}</style>`;
  return h.replace("<head>","<head>"+av)}));
 window.Vitrine={poser(boite,k){let f=boite.querySelector("iframe");const leg=boite.querySelector(".vit-leg");boite.dataset.k=k;
   const dire=t=>{if(leg)leg.textContent=t||"";boite.classList.toggle("pret",!!t)};
   if(f&&f.contentWindow&&f.contentWindow.jouerVitrine){dire("");f.contentWindow.jouerVitrine(k);return}if(f)return;
   f=document.createElement("iframe");f.title="La Légende en jeu";f.tabIndex=-1;f.setAttribute("allow","fullscreen 'none'");f.setAttribute("aria-hidden","true");boite.prepend(f);
   lire().then(h=>{if(!f.isConnected)return;f.srcdoc=h;f.onload=()=>{const w=f.contentWindow;if(!w||!w.jouerVitrine)return;w.direVitrine=dire;w.jouerVitrine(boite.dataset.k)}}).catch(()=>{page=null;boite.classList.add("panne")})},
  fermer(boite){const f=boite&&boite.querySelector("iframe");if(f)f.remove();if(boite)boite.classList.remove("pret")}};
 return}
// ---------- côté cadre ----------
const F=window.__fabula,E=window.FabulaEcole;if(!F||!E)return;
let tour=0;const att=ms=>new Promise(r=>setTimeout(r,ms)),dire=t=>{if(window.direVitrine)window.direVitrine(t)};
const libre=async()=>{for(let i=0;i<400&&(F.busy||F.fx||(F.G&&F.G.cur!=="af"));i++)await att(40)};
const FINS={heviosso:1,sakpata:2,horus:0,oya:0,dan:0};
// la caméra se cale sur les unités et sur les cases touchées
function cadre(c,sol){const X=[],Y=[];for(const u of c.u)if(u.x>=0){X.push(u.x);Y.push(u.y)}for(const[a,,x,y]of sol)if(typeof x==="number"){X.push(x+c.X0);Y.push(y+c.Y0)}const m=L=>(Math.min(...L)+Math.max(...L))/2,l=Math.max(...X)-Math.min(...X),h=Math.max(...Y)-Math.min(...Y);F.vueSur(m(X),m(Y)-.7,Math.max(7.4,l+3,(h+3.4)*innerWidth/innerHeight))}
async function scene(def,sol,h,moi){E.lancer(Object.assign({id:"vitrine"},def,{ok:null,perdu:null,tours:0,refaire:false,lecon:null,actif:!!def.actif}));const c=E.cours;F.setFog(false);cadre(c,sol);await att(500);let fins=0;
 for(const[a,i,x,y,x2,y2]of sol){if(!moi())return;await libre();if(!moi())return;const u=c.u[i]; 
  if(a==="fin"){if(fins++>=(def.actif?1:FINS[def.k]||0))break;dire(def.actif?"Tour de l'adversaire":"Tour suivant");await att(500);document.getElementById("bFin").click();await att(900);await libre();await att(def.k==="heviosso"?1900:500);continue}
  if(!u)continue;if(F.sel!==u)F.select(u);await att(260);
  if(a==="p"){dire("Pouvoir : "+h.pow);const b=document.querySelector('#btns [data-g="pouvoir"]');if(!b||b.disabled)return;b.click();await att(450);if(x===null){const q=[...document.querySelectorAll("#btns .btn2")].find(b=>b.textContent.startsWith("Lancer"));if(q)q.click()}else{F.tap(x+c.X0,y+c.Y0);if(x2!==undefined){await att(500);F.tap(x2+c.X0,y2+c.Y0)}}}
  else{dire(a==="m"?"Se déplace":"Attaque");F.tap(x+c.X0,y+c.Y0)}
  await att(120);await libre();await att(a==="m"?150:600)}
 F.deselect();await att(900)}
window.jouerVitrine=async k=>{const n=++tour,moi=()=>n===tour,h=F.HEROES[k],e=E.EPREUVES.find(e=>e.k===k),r=h.range||1;if(!h||!e)return;
 F.charger([k,...e.unites.map(u=>u.k).filter(Boolean)]);for(let i=0;i<60&&!(h.anim&&h.anim.repos);i++)await att(60);if(!moi())return;await libre();
 const duel={k,carte:[".......","..f..h.",".......",".......","......s","..h....","......."],unites:[{e:"af",k,x:1,y:3},{e:"ak",k:null,x:5,y:3,pv:4}]};
 while(moi()){await scene(e,e.sol,h,moi);if(!moi())return;await scene(duel,[["m",0,5-r,3],["a",0,5,3]],h,moi)}};
})();
