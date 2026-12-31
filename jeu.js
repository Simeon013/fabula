// Fabula · prototype n° 1 : une partie complète contre l'ordinateur (règles v1 de la bible).
(function(){
"use strict";
const T=32,S=16,M=4;let W=27,H=19;
// tailles de carte (impaires : une vraie case centrale pour le grand autel)
const TAILLES={petite:{w:27,h:19,nom:"Petite",win:0,tours:0,paires:2,chaines:[1,2],rivieres:2},moyenne:{w:33,h:23,nom:"Moyenne",win:10,tours:3,paires:3,chaines:[2,3],rivieres:3},grande:{w:41,h:27,nom:"Grande",win:20,tours:5,paires:4,chaines:[2,4],rivieres:4}};
// carte à 3 ou 4 joueurs : carrée, un quart tourné quatre fois (hors de la liste des tailles au choix)
Object.defineProperty(TAILLES,"quatre",{value:{w:25,h:25,nom:"4 joueurs",win:0,tours:0},enumerable:false});
let TAILLE="petite";
// règles réglables (testées en simulation) : sanct = un défenseur sur son autel subit 1 dégât de moins ; kill = Ferveur par Légende vaincue ; offr = Offrande au récit (Offrandes → Ferveur)
const RULES={soin:4,bouclier:4,sanct:false,kill:2,prise:6,offr:false,win:40,maxt:15,foyer:10,foyerUp:2,chute:true,foyerInc:3,village:2,soldat:4,oubli:2,offDep:8,villFer:0};
const RULES0=Object.assign({},RULES),FOYER_MISSION=15;let WIN=40,MAXT=15;let BVW=15,BVH=8.5;
let zoom=1;const ZOOMS=[0.75,1,1.5,2];
const P={deep:"#1f3a5f",water:"#2f5d8a",shallow:"#4b86b4",foam:"#9cc3dd",sand:"#d9b56a",sav:"#c89b3c",savD:"#a87b2a",
 grass:"#6a9a3a",grassD:"#4f7a2c",forest:"#2f5a2a",forestD:"#1d3d1c",hill:"#8a6a45",hillD:"#6b4f33",mount:"#7a7480",mountL:"#a7a0ad",
 clay:"#b3452c",clayD:"#7e2e1d",thatch:"#e0b04a",thatchD:"#a87b2a",ink:"#1a1420",white:"#f4ecd8",ochre:"#e8a93d",
 af:"#3d8ee0",ak:"#d4553a",jn:"#f0c828",bl:"#f0ecf5",trunk:"#6b4a2e",skin:"#6b4228",skinL:"#8a5a36",gold:"#f2c14e",teal:"#2bb5b0",tealD:"#1a7d7a",
 red:"#c8322b",redD:"#8a1f1b",black:"#26222e",blackL:"#3d3848",purple:"#5b3a78",purpleD:"#3a2350"};
const $=id=>document.getElementById(id);
const cv=$("jeu"),ctx=cv.getContext("2d");ctx.imageSmoothingEnabled=false;
// taille logique de la carte à l'écran (LW × LH) ; la toile réelle est Q fois plus fine pour montrer les dessins en haute définition
let LW=cv.width,LH=cv.height,Q=1;
const mini=$("minimap"),mctx=mini.getContext("2d");mini.width=W*M;mini.height=H*M;
const base=document.createElement("canvas");base.width=W*T;base.height=H*T;const b=base.getContext("2d");
function setTaille(k){TAILLE=TAILLES[k]?k:"petite";const t=TAILLES[TAILLE];W=t.w;H=t.h;mini.width=W*M;mini.height=H*M;base.width=W*T;base.height=H*T;if(typeof dcache!=="undefined")dcache.clear();if(typeof resize==="function")resize()}
const REDUIT_OS=matchMedia("(prefers-reduced-motion: reduce)").matches;
// ---------- paramètres du joueur ----------
const REG0={vitesse:1,confirmFin:true,confirmAtq:true,reduit:false,vol:80,musique:70,taille:"petite",pleinEcran:true};
const REG=Object.assign({},REG0);try{Object.assign(REG,JSON.parse(localStorage.getItem("fabula-reglages"))||{})}catch(e){}
let reduce=REDUIT_OS||REG.reduit;document.body.classList.toggle("reduit",reduce);
const D4=[[1,0],[-1,0],[0,1],[0,-1]],D8=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1],[1,-1],[-1,-1]];
const key=(x,y)=>x+","+y,man=(a,b2)=>Math.abs(a.x-b2.x)+Math.abs(a.y-b2.y),cheb=(a,b2)=>Math.max(Math.abs(a.x-b2.x),Math.abs(a.y-b2.y));
let FAST=false,AUTO=false,SPD=1,PAUSE=false,STEP=0;
// attente entre deux actions : vitesse réglable, pause et coup par coup (mode développeur)
const sleep=async ms=>{if(!FAST)await new Promise(r=>setTimeout(r,ms/SPD));while(PAUSE&&!FAST){if(STEP>0){STEP--;break}await new Promise(r=>setTimeout(r,60))}};
// ---------- camps : 2 (bleu, rouge) ou 3-4 (jaune, blanc en plus), chacun pour soi ou 2 contre 2 ----------
const CRGB={af:"61,142,224",ak:"212,85,58",jn:"240,200,40",bl:"240,236,245"},CFOND={af:["#142a44","#1d4170"],ak:["#3b1714","#5e2219"],jn:["#3d3410","#665717"],bl:["#3a3842","#5c5966"]};
const NOMA={af:"bleu",ak:"rouge",jn:"jaune",bl:"blanc"},CAMPS2=["af","ak"];
const MULTI=()=>!!(G&&G.camps),CAMPS=()=>G&&G.camps||CAMPS2;
const allie=(a,c)=>a===c||!!(a&&c&&G&&G.eq&&G.eq[a]===G.eq[c]),elim=t=>!!(G&&G.elim&&G.elim[t]);
const rivaux=t=>CAMPS().filter(c=>!allie(c,t)&&!elim(c));
// Ferveur d'un camp, alliés compris
const ferEq=t=>CAMPS().reduce((n,c)=>n+(allie(c,t)?G.teams[c].fer:0),0),ferIncEq=t=>CAMPS().reduce((n,c)=>n+(allie(c,t)&&!elim(c)?ferOf(c):0),0);
const premierRival=t=>{const L=CAMPS().filter(c=>!allie(c,t)),V=L.filter(c=>!elim(c));return (V.length?V:L).sort((a,c)=>ferEq(c)-ferEq(a))[0]};
const ecartFer=t=>MULTI()?ferEq(premierRival(t))-ferEq(t):G.teams[other(t)].fer-G.teams[t].fer;
// adversaire principal d'un camp : l'autre à 2 ; à plus, le plus proche, le plus fragile ou celui qui mène (choisi une fois par tour)
function other(t){if(!MULTI())return t==="af"?"ak":"af";const c=G.rival;if(c&&c.t===G.turn&&c.tm===t&&!elim(c.v))return c.v;
 const f=G.teams[t].foyer,L=rivaux(t);if(!L.length)return premierRival(t);const d=distMap(f.x,f.y),sc=c2=>{const g=G.teams[c2].foyer;return d[g.y][g.x]*.6+g.str*.8-ferEq(c2)*.35-altars.filter(a=>a.team===c2).length};
 // à égalité, le voisin est tiré au sort (sinon le premier de la liste serait toujours visé)
 const h=c2=>hash(CAMPS().indexOf(t),CAMPS().indexOf(c2),seed)*1.5,v=L.sort((a,c2)=>sc(a)+h(a)-sc(c2)-h(c2))[0];G.rival={t:G.turn,tm:t,v};return v}
const diffDe=t=>MULTI()?(G.hum.includes(t)?"normal":G.diff):t==="ak"?G.diff:"normal";
const TACTILE=matchMedia("(pointer:coarse)").matches;let ME="af";const FOE=()=>MULTI()?premierRival(ME):other(ME),DUO=()=>!!(G&&!ONL()&&(G.opts&&G.opts.duo||G.camps&&G.hum.filter(t=>!elim(t)).length>1)),ONL=()=>!!(G&&G.opts&&G.opts.online),human=t=>!AUTO&&(ONL()?t===ME:MULTI()?G.hum.includes(t):(t==="af"||DUO()));

function mulberry(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function hash(x,y,s){let h=x*374761393+y*668265263+s*982451653;h=(h^(h>>>13))*1274126177;return((h^(h>>>16))>>>0)/4294967296}
function noise(x,y,s){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi,u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf);
 const a=hash(xi,yi,s),bb=hash(xi+1,yi,s),c=hash(xi,yi+1,s),d=hash(xi+1,yi+1,s);return a+(bb-a)*u+(c-a)*v+(a-bb-c+d)*u*v}
function fbm(x,y,s){let t=0,amp=1,f=1,n=0;for(let i=0;i<4;i++){t+=noise(x*f,y*f,s+i*17)*amp;n+=amp;amp*=.5;f*=2}return t/n}

// ---------- Légendes : chiffres des kits de la bible ----------
const BODY=["......oooo",".....osssso","....osssssso","....osesesso","....osssssso",".....ossmso","......osso",
 "....occcccco","...osccccccso","..osscchhccsso","..osscchhccsso","..os.cccccc.so","..oo.dddddd.oo","....oddddddo",
 "....odddddddo","....occo.occo","....osso.osso","....osso.osso","...oooo..oooo"];
const HEROES={
 shango:{name:"Shango",team:"af",origin:"Orisha du tonnerre · Yoruba",role:"Assaut",pv:9,atq:3,dep:4,cd:3,col:{s:P.skin,c:P.red,d:P.redD,h:P.white},
  pow:"Foudre",powText:"2 dégâts à chaque ennemi en ligne droite, jusqu'à 4 cases.",pas:"Grondement",pasText:"+1 attaque s'il ne s'est pas déplacé ce tour.",
  acc:r=>{r(P.trunk,19,2,1,14);r(P.mountL,17,1,5,3);r(P.mountL,17,5,5,3)}},
 ogun:{name:"Ogun",team:"af",origin:"Orisha du fer et de la forge · Yoruba",role:"Armée",pv:10,atq:2,dep:4,cd:4,col:{s:P.skin,c:"#2f5a2a",d:"#1d3d1c",h:P.mountL},
  pow:"Forge",powText:"Les alliés à 2 cases ou moins gagnent +1 attaque pendant 2 tours, et leurs coups brûlent : brûlure 1.",pas:"Armurier",pasText:"Tant qu'il est sur la carte, les soldats coûtent 3 Offrandes au lieu de 4.",
  acc:r=>{r(P.mountL,17,14,6,2);r(P.trunk,16,14,2,3)}},
 oshun:{name:"Oshun",team:"af",origin:"Orisha de la rivière et de l'amour · Yoruba",role:"Soin",pv:8,atq:2,dep:4,cd:3,ranged:"souffle",range:2,col:{s:P.skinL,c:P.gold,d:P.ochre,h:P.white},
  pow:"Eaux douces",powText:"Rend 4 PV à un allié à 3 cases ou moins et le guérit : brûlure, fièvre, ralenti, immobilisé.",pas:"Charme",pasText:"Le premier ennemi qui l'attaque à chaque tour inflige 1 dégât de moins.",acc:r=>{}},
 oya:{name:"Oya",team:"af",origin:"Orisha des vents et des tempêtes · Yoruba",role:"Contrôle",pv:9,atq:2,dep:5,cd:3,col:{s:P.skin,c:P.purple,d:P.purpleD,h:P.ochre},
  pow:"Ouragan",powText:"Pousse de 2 cases tous les ennemis autour d'elle : les voilà ralentis. Contre un obstacle, ils subissent 1 dégât.",pas:"Gardienne du seuil",pasText:"Quand un allié à 3 cases ou moins est oublié, il revient 1 tour plus tôt.",acc:r=>{}},
 yemoja:{name:"Yemoja",team:"af",origin:"Mère des eaux et de l'océan · Yoruba",role:"Rempart",pv:10,atq:2,dep:4,cd:4,ranged:"souffle",range:2,col:{s:P.skin,c:P.water,d:P.deep,h:P.white},
  pow:"Bras de la mère",powText:"Un allié à 2 cases ou moins reçoit un bouclier de 4 PV pendant 2 tours.",pas:"Mère de tous",pasText:"Les alliés à côté d'elle ripostent avec 1 dégât de plus.",acc:r=>{}},
 esu:{name:"Èṣù",team:"af",origin:"Messager des dieux, maître des carrefours · Yoruba",role:"Mobilité",pv:8,atq:2,dep:5,cd:4,col:{s:P.skin,c:P.red,d:P.black,h:P.white},
  pow:"Carrefour",powText:"Se téléporte à côté d'un autel visible, puis a +1 attaque jusqu'à la fin de son prochain tour.",pas:"Messager",pasText:"+1 case de vision, et traverse les cases occupées.",acc:r=>{}},
 ochosi:{name:"Ochosi",team:"af",origin:"Orisha chasseur, archer infaillible · Yoruba",role:"Tireur",pv:8,atq:2,dep:4,cd:3,ranged:"fleche",range:3,col:{s:P.skin,c:P.water,d:P.deep,h:P.ochre},
  pow:"Flèche infaillible",powText:"3 dégâts à un ennemi visible jusqu'à 5 cases, même derrière un bouclier.",pas:"Chasseur",pasText:"Attaque à 3 cases de distance. +1 dégât contre les créatures.",acc:r=>{}},
 tano:{name:"Tano",team:"ak",origin:"Dieu de la rivière Tano · Akan",role:"Assaut",pv:9,atq:3,dep:4,cd:3,col:{s:P.skin,c:P.water,d:P.deep,h:P.foam},
  pow:"Crue",powText:"La rivière déferle sur 3 cases en ligne droite et Tano avance avec elle : 2 dégâts à chaque ennemi touché, repoussé d'1 case.",pas:"Fils de la rivière",pasText:"Traverse les rivières sans pénalité.",
  acc:r=>{r(P.trunk,19,3,1,16);r(P.mountL,18,2,3,1);r(P.mountL,18,0,1,2);r(P.mountL,20,0,1,2);r(P.mountL,19,1,1,1)}},
 yaa:{name:"Yaa Asantewaa",team:"ak",origin:"Reine mère d'Ejisu · Ashanti",role:"Assaut",pv:9,atq:3,dep:4,cd:3,col:{s:P.skin,c:P.gold,d:P.red,h:P.af},
  pow:"Guerre du Tabouret d'or",powText:"Le Tabouret d'or descend du ciel : elle et tous ses alliés à 2 cases ou moins gagnent +1 attaque et +1 déplacement ce tour.",pas:"Résistance",pasText:"+1 attaque quand il lui reste moins de la moitié de ses PV.",
  acc:r=>{r(P.gold,8,6,8,2);r("#2fae7e",9,6,2,1);r("#2fae7e",13,6,2,1);r(P.mountL,19,7,1,11);r(P.gold,18,17,3,1)}},
 sasabonsam:{name:"Sasabonsam",team:"ak",origin:"Monstre des forêts · Akan",role:"Monstre",pv:9,atq:3,dep:4,cd:3,creature:true,col:{s:P.black,c:P.forestD,d:P.black,h:P.red},
  pow:"Serres",powText:"Fond sur un ennemi à 2 cases ou moins, l'emporte dans ses serres à côté de lui et lui inflige 2 dégâts.",pas:"Seigneur des arbres",pasText:"En forêt, il reste caché même quand il attaque, et subit 1 dégât de moins.",
  acc:r=>{r(P.mountL,8,4,1,4);r(P.mountL,15,4,1,4);r(P.blackL,1,12,3,9);r(P.blackL,20,12,3,9);r(P.mountL,1,21,1,2);r(P.mountL,22,21,1,2)}},
 anansi:{name:"Anansi",team:"ak",origin:"L'araignée conteuse · Akan",role:"Ruse",pv:9,atq:2,dep:5,cd:3,col:{s:P.skin,c:P.purple,d:P.purpleD,h:P.gold},
  pow:"Fil d'araignée",powText:"Échange sa place avec une Légende à 3 cases ou moins. Un ennemi échangé reste pris dans la toile : il est ralenti.",pas:"Toile",pasText:"Les ennemis qui commencent leur tour à côté de lui ont −1 déplacement.",
  acc:r=>{for(const s of [-1,1]){const x0=s<0?6:18;for(let k=0;k<3;k++){for(let i=0;i<4;i++)r(P.ink,x0+s*i,14+k*3-i,1,1);r(P.ink,x0+s*4,10+k*3,1,3)}}r(P.gold,10,11,1,1);r(P.gold,12,11,1,1)}},
 asase:{name:"Asase Yaa",team:"ak",origin:"Déesse de la Terre · Akan",role:"Rempart",pv:10,atq:2,dep:4,cd:4,ranged:"souffle",range:2,col:{s:P.skinL,c:P.grass,d:P.grassD,h:P.ochre},
  pow:"Terre nourricière",powText:"Les cases autour d'elle deviennent forêt pendant 3 tours. Les ennemis pris dans ses racines sont ralentis tant qu'ils y restent.",pas:"Enracinée",pasText:"Ne peut pas être déplacée de force. Regagne 1 PV par tour.",
  acc:r=>{r(P.forest,6,6,12,2);r(P.grass,7,5,2,1);r(P.grass,11,4,2,2);r(P.grass,15,5,2,1)}},
 horus:{name:"Horus",team:"jn",origin:"Dieu faucon du ciel et de la royauté · Égypte",role:"Mobilité",pv:8,atq:2,dep:5,cd:3,col:{s:P.skin,c:P.gold,d:P.deep,h:P.water},
  pow:"Vol du faucon",powText:"S'envole par-dessus tout, se pose à côté d'un ennemi à 5 cases ou moins et lui inflige 3 dégâts, sans riposte.",pas:"Œil d'Horus",pasText:"Voit 2 cases plus loin que les autres.",acc:()=>{}},
 isis:{name:"Isis",team:"jn",origin:"Déesse de la magie, sœur et épouse d'Osiris · Égypte",role:"Protection",pv:8,atq:2,dep:4,cd:5,ranged:"souffle",range:2,col:{s:P.skin,c:P.white,d:P.gold,h:P.black},
  pow:"Ailes protectrices",powText:"Elle et ses alliés à 2 cases ou moins reçoivent un bouclier de 2 pendant 2 tours.",pas:"Magie du Nom",pasText:"Une fois par partie, une autre Légende de ton équipe qui tombe revient dès ton prochain tour.",acc:()=>{}},
 osiris:{name:"Osiris",team:"jn",origin:"Roi des morts et du renouveau · Égypte",role:"Résurrection",pv:10,atq:2,dep:4,cd:3,col:{s:"#4f8a4a",c:P.white,d:P.gold,h:P.white},
  pow:"Renaissance",powText:"Ramène à côté de lui une Légende oubliée de ton équipe, avec la moitié de ses PV. Elle peut agir tout de suite. Si personne n'est oublié : rend 3 PV à un allié à 3 cases ou moins.",pas:"Mort et renaissant",pasText:"Quand il est oublié, il revient dès ton prochain tour.",acc:()=>{}},
 seth:{name:"Seth",team:"jn",origin:"Dieu du désert, de l'orage et du chaos · Égypte",role:"Chaos",pv:10,atq:2,dep:4,cd:3,col:{s:P.black,c:P.red,d:P.redD,h:P.red},
  pow:"Tempête du désert",powText:"Zone de 3×3 cases, à 3 cases ou moins : 1 dégât aux ennemis, ralentis pendant 2 tours.",pas:"Seigneur du chaos",pasText:"+1 attaque contre un ennemi ralenti, immobilisé ou protégé par un bouclier.",acc:()=>{}},
 anubis:{name:"Anubis",team:"jn",origin:"Dieu chacal, guide et juge des morts · Égypte",role:"Exécution",pv:9,atq:2,dep:4,cd:3,col:{s:P.black,c:P.gold,d:P.deep,h:P.black},
  pow:"Pesée du cœur",powText:"Un ennemi à 2 cases ou moins qui n'a plus que 4 PV ou moins est vaincu, même s'il a un bouclier. 5 PV s'il a la fièvre ou une brûlure.",pas:"Guide des âmes",pasText:"Regagne 1 PV quand une unité tombe à 2 cases de lui ou moins.",acc:()=>{}},
 sekhmet:{name:"Sekhmet",team:"jn",origin:"Déesse lionne de la guerre et des fièvres · Égypte",role:"Assaut",pv:9,atq:2,dep:4,cd:4,col:{s:P.ochre,c:P.red,d:P.redD,h:P.ochre},
  pow:"Souffle brûlant",powText:"Crache le feu devant elle (1 case, puis 3 de large) : 2 dégâts, puis 1 de brûlure au prochain tour des ennemis touchés.",pas:"Soif de bataille",pasText:"+1 attaque contre un ennemi déjà blessé.",acc:()=>{}},
 sobek:{name:"Sobek",team:"jn",origin:"Dieu crocodile du Nil · Égypte",role:"Monstre",pv:10,atq:2,dep:4,cd:3,creature:true,col:{s:P.grassD,c:P.gold,d:P.water,h:P.grassD},
  pow:"Mâchoires du Nil",powText:"Mord un ennemi collé à lui : 3 dégâts sans riposte, et l'ennemi ne peut pas se déplacer à son prochain tour.",pas:"Embusqué",pasText:"Dans l'eau ou une rivière, seul un ennemi collé à lui peut le voir, sauf s'il vient d'attaquer.",acc:()=>{}},
 heviosso:{name:"Heviosso",team:"jn",origin:"Vodun du tonnerre et de la justice · peuples fon et éwé",role:"Justice",pv:9,atq:3,dep:4,cd:3,col:{s:P.black,c:P.water,d:P.gold,h:P.gold},
  pow:"Jugement",powText:"Marque une case à 4 cases ou moins. À ton prochain tour, la foudre y fait 4 dégâts, et 2 aux ennemis collés. L'adversaire voit la marque.",pas:"Réplique du tonnerre",pasText:"Ses ripostes font 1 dégât de plus.",acc:()=>{}},
 sakpata:{name:"Sakpata",team:"jn",origin:"Vodun de la terre · peuples fon et éwé",role:"Usure",pv:10,atq:2,dep:4,cd:4,col:{s:P.skin,c:P.ochre,d:P.red,h:P.white},
  pow:"Fièvre",powText:"Un ennemi à 4 cases ou moins perd 1 PV au début de ses 3 prochains tours. La fièvre gagne ses alliés collés à lui.",pas:"Maître de la terre",pasText:"+1 Offrande s'il commence son tour sur un de tes autels ou collé à lui.",acc:()=>{}},
 legba:{name:"Legba",team:"jn",origin:"Vodun des carrefours, messager des dieux · peuples fon et éwé",role:"Contrôle",pv:8,atq:2,dep:5,cd:3,col:{s:P.skin,c:P.red,d:P.redD,h:P.ochre},
  pow:"Porte fermée",powText:"Ferme une case à 3 cases ou moins, et ses deux côtés : aucun ennemi ne peut y entrer pendant 2 tours. Tes unités passent.",pas:"Celui qui ouvre",pasText:"Les Légendes alliées collées à lui rechargent leur pouvoir 1 tour plus vite.",acc:()=>{}},
 mamiwata:{name:"Mami Wata",team:"jn",origin:"Vodun des eaux et de la richesse · côte du golfe de Guinée",role:"Copie",pv:8,atq:2,dep:4,cd:3,ranged:"souffle",range:2,col:{s:P.skin,c:P.water,d:P.gold,h:P.red},
  pow:"Miroir",powText:"Copie le pouvoir d'une Légende à 3 cases ou moins, alliée ou ennemie, et le lance aussitôt.",pas:"Richesse des eaux",pasText:"+2 Offrandes quand elle vainc une unité.",acc:()=>{}},
 gu:{name:"Gu",team:"jn",origin:"Vodun du fer et de la forge · peuples fon et éwé",role:"Mêlée",pv:10,atq:2,dep:4,cd:3,col:{s:P.skin,c:P.water,d:P.trunk,h:P.mount},
  pow:"Lames",powText:"3 dégâts à tous les ennemis collés à lui, sur les 8 cases voisines.",pas:"Peau de fer",pasText:"Les attaques à distance lui font 1 dégât de moins.",acc:()=>{}},
 dan:{name:"Dan",team:"jn",origin:"Vodun serpent de l'arc-en-ciel · peuples fon et éwé",role:"Passage",pv:9,atq:2,dep:5,cd:4,col:{s:P.water,c:P.gold,d:P.red,h:P.water},
  pow:"Arc-en-ciel",powText:"Pose un pont droit de 4 cases au plus pendant 2 tours, même sur l'eau ou la montagne. Tes unités y avancent gratuitement.",pas:"Mue",pasText:"Au début de ton tour, il guérit de la brûlure, de la fièvre et de tout ce qui le freine, et regagne alors 1 PV.",acc:()=>{}},
 mawulisa:{name:"Mawu-Lisa",team:"jn",origin:"Lune et Soleil, créatrice du monde · peuples fon et éwé",role:"Équilibre",pv:9,atq:2,dep:4,cd:3,ranged:"souffle",range:2,col:{s:P.skin,c:P.white,d:P.gold,h:P.white},
  pow:"Deux visages",powText:"Alterne, à 2 cases ou moins. Lune : rend 2 PV à elle et à ses alliés. Soleil : 1 dégât aux ennemis, puis 1 de brûlure au tour suivant.",pas:"Souffle de vie",pasText:"Tes nouveaux soldats arrivent avec 1 PV de plus.",acc:()=>{}}
};
const SOLDAT={name:"Soldat",pv:4,atq:1,dep:4};
const ORISHAS=["shango","ogun","oshun","oya","yemoja","esu","ochosi"],AKAN=["tano","yaa","sasabonsam","anansi","asase"],EGYPTE=["horus","isis","osiris","seth","anubis","sekhmet","sobek"],VODUN=["mawulisa","legba","dan","heviosso","sakpata","gu","mamiwata"];
// Légendes au féminin (accords des textes)
const FEM=["oshun","oya","yemoja","yaa","asase","isis","sekhmet","mamiwata","mawulisa"];
function makeSprite(h){const c=document.createElement("canvas");c.width=24;c.height=30;const g=c.getContext("2d");
 const r=(col,x,y,w=1,hh=1)=>{g.fillStyle=col;g.fillRect(x,y,w,hh)};const map0={o:P.ink,s:h.col.s,e:P.ink,m:P.ink,c:h.col.c,d:h.col.d,h:h.col.h};
 BODY.forEach((row,y)=>[...row.padEnd(16,".")].forEach((ch,x)=>{if(map0[ch])r(map0[ch],x+4,y+8)}));
 if(h.col.s===P.black){r(P.red,10,11,1,1);r(P.red,12,11,1,1)}h.acc(r);return c}
for(const k in HEROES)HEROES[k].sprite=makeSprite(HEROES[k]);
// Anciennes images gardées pour comparer : ajouter ?anciens à l'adresse. Shango, Oshun, Ogun (Gemini + pixeliseur), Égypte (planches) ; les Akan n'avaient qu'un dessin en code.
const SCULPTEES=["horus","isis","osiris","seth","anubis","sekhmet","sobek","tano","yaa","sasabonsam","anansi","asase","shango","ogun","oshun","oya","yemoja","esu","ochosi"],ANCIENS=/[?&]anciens(?!=0)/.test(location.search),SCULPT1=/[?&]v1(?!=0)/.test(location.search); // ?anciens : premières planches ; ?v1 : première version sculptée
// Oya, Yemoja, Èṣù et Ochosi avaient des planches PixelLab, rangées dans <clé>/pixellab/ (voir ANIM).
const REAL={shango:{36:{repos:[9.6,38],prep:[11,40],frappe:[10.9,35],pouvoir:[9.25,40],touche:[14.4,36],marche1:[10.8,38],marche2:[10.15,38]},64:{repos:[15.9,66],pouvoir:[14.9,70]}},
 oshun:{36:{repos:[10.2,38],prep:[13.3,37],frappe:[14.2,37],pouvoir:[16,39],touche:[14.9,37],marche1:[11.3,37],marche2:[11.2,37]},64:{repos:[19.1,66],pouvoir:[26.6,67]}},
 ogun:{36:{repos:[8.3,38],prep:[17.9,37],frappe:[13.1,35],pouvoir:[10.7,39],touche:[20.4,33],marche1:[11.8,34],marche2:[8.3,38]},64:{repos:[13.3,66],pouvoir:[18.3,68]}},
 anubis:{36:{repos:[12.0,43],marche1:[11.0,43],frappe:[13.5,40],pouvoir:[10.0,46],prep:[16.0,44],touche:[18.5,45]},64:{repos:[20.0,74],pouvoir:[16.5,79]}},
 horus:{36:{repos:[10.0,44],marche1:[11.0,42],frappe:[13.0,34],pouvoir:[14.0,41],prep:[15.0,45],touche:[19.5,44]},64:{repos:[16.0,76],pouvoir:[23.5,71]}},
 isis:{36:{repos:[7.5,43],marche1:[10.0,43],frappe:[10.0,43],pouvoir:[18.5,43],prep:[10.5,43],touche:[15.5,43]},64:{repos:[13.0,74],pouvoir:[32.0,74]}},
 seth:{36:{repos:[8.0,43],marche1:[10.0,40],frappe:[12.0,33],pouvoir:[13.5,44],prep:[12.5,44],touche:[15.5,43]},64:{repos:[14.0,74],pouvoir:[22.5,76]}},
 osiris:{36:{repos:[11.5,45],marche1:[10.5,45],frappe:[17.5,44],pouvoir:[11.5,44],prep:[17.0,45],touche:[21.0,45]},64:{repos:[18.5,77],pouvoir:[19.5,76]}},
 sekhmet:{36:{repos:[11.5,44],marche1:[13.5,43],frappe:[16.0,33],pouvoir:[16.0,39],prep:[12.5,45],touche:[17.0,44]},64:{repos:[19.5,76],pouvoir:[28.0,68]}},
 sobek:{36:{repos:[12.0,40],marche1:[14.0,40],frappe:[16.5,33],pouvoir:[17.0,35],prep:[12.5,40],touche:[13.5,40]},64:{repos:[20.0,68],pouvoir:[29.0,59]}}};
const onImg=()=>{if(!$("equipe").hidden)renderPicks();if(G)updatePanel()};
if(ANCIENS)for(const hk in REAL){const H0=HEROES[hk];H0.frames={};H0.big={};const R=REAL[hk];
 for(const s of [36,64])for(const k in R[s]){const im=new Image();im.onload=()=>{im.ok=true;onImg()};im.footX=R[s][k][0];im.bottom=R[s][k][1];im.src=`${hk}/${k}${s}.png`;(s===36?H0.frames:H0.big)[k]=im}}
const ANIM={oya:{d:"/pixellab",m:[26,46],g:[41,72],sz:53},yemoja:{d:"/pixellab",m:[26,45],g:[41,71],sz:53},esu:{d:"/pixellab",m:[29,49],g:[46,78],sz:58,idle:[0,1,2,3,4,4,3,2,1]},ochosi:{d:"/pixellab",m:[29,49],g:[46,78],sz:58,k:["repos","marche","attaque"],idle:[0,1,2,3,4,3,2,1]}},ANIM_K=["repos","marche","attaque","pouvoir","touche"];
// Légendes sculptées en code (tools/sculpte) : 12 images par mouvement ; « haut » = vide au-dessus de la tête
if(!ANCIENS)for(const k of SCULPTEES)ANIM[k]={m:[36,68],g:[60,112],sz:80,n:12,haut:22,d:SCULPT1?"/v1":""};
// Vodun et Orishas redessinés : dessins tirés d'un modèle d'images, animés en pantin (tools/pantins), deux fois plus fins que la carte
const FINES=[...VODUN,"shango","ogun","oshun","oya","yemoja","esu","ochosi","tano","yaa","asase","anansi","sasabonsam","anubis","horus","sekhmet","isis","seth","osiris","sobek"];for(const k of FINES)ANIM[k]={m:[36,68],g:[60,112],sz:160,n:12,haut:22,fin:2,d:"/flux"};
ANIM.mawulisa.k=ANIM.oshun.k=ANIM.ochosi.k=[...ANIM_K,"nu"]; // « nu » : bras levés sans les astres, qui volent au-dessus d'elle pendant le pouvoir
// dans la vitrine (petit jeu dans un cadre), on ne charge que les Légendes de la scène
function chargeAnim(hk){const H0=HEROES[hk],A0=ANIM[hk];if(!A0||H0.anim)return;H0.anim={};H0.big={};const ks=A0.k||ANIM_K;
 const sh=new Image();sh.onload=()=>{ks.forEach((k,r)=>{H0.anim[k]=[];for(let i=0;i<(A0.n||9);i++){const c=document.createElement("canvas");c.width=c.height=A0.sz;c.getContext("2d").drawImage(sh,i*A0.sz,r*A0.sz,A0.sz,A0.sz,0,0,A0.sz,A0.sz);c.footX=A0.m[0];c.bottom=A0.m[1];c.ok=true;H0.anim[k].push(A0.fin?figHD(c,A0.m[0],A0.m[1],A0.fin):c)}})};sh.src=`${hk}${A0.d||""}/m.png`;
 for(const n of ["repos","pouvoir"]){const im=new Image();im.footX=A0.g[0];im.bottom=A0.g[1];im.onload=()=>{im.ok=true;onImg()};im.src=`${hk}${A0.d||""}/${n}.png`;H0.big[n]=im}}
if(!window.VITRINE)for(const hk in ANIM)chargeAnim(hk);
function animFrame(u,H0,t){if(ANIM[u.k].n)return animSculpte(u,H0,t);const key0=u.walking?"marche":(u.pose==="prep"||u.pose==="frappe")?"attaque":(u.pose||"repos"),L=H0.anim[key0]||(key0==="pouvoir"&&H0.anim.attaque)||H0.anim.repos;if(!L)return null;
 if(u.animK!==key0){u.animK=key0;u.animT=t}const e=t-u.animT;let i;
 if(key0==="repos"){const q=ANIM[u.k].idle;i=q?q[Math.floor((t+u.id*170)/150)%q.length]:Math.floor((t+u.id*170)/140)%9}else if(key0==="marche")i=1+Math.floor(e/62)%8;
 else if(key0==="pouvoir")i=Math.floor(e/85)%9;else i=Math.min(8,Math.floor(e/(key0==="attaque"?92:70)));return L[i]}
// l'arme arrive au moment où le jeu compte le coup : 0-4 élan, 5 et 6 frappe, 7-11 retour ; une riposte part de l'image 3
// en marche, les jambes suivent la distance parcourue : le pied posé reste planté au sol (cycles de deux pas par case ; serpent et sirène ondulent plus lentement)
const PAS_CASE={dan:.5,mamiwata:.5};
function animSculpte(u,H0,t){const p=u.walking&&u.pose!=="pouvoir"?"marche":u.pose||"repos",L=H0.anim[p==="prep"||p==="frappe"?"attaque":p==="pouvoir"&&H0.anim.nu&&fx&&fx.k===u.k&&fx.u===u&&(u.k!=="ochosi"||fx.tire)?"nu":p]||H0.anim.repos;if(!L)return null;
 if(u.animK!==p){u.animD=p==="frappe"&&u.animK!=="prep"?3:5;u.animK=p;u.animT=t}const e=Math.max(0,t-u.animT)*SPD,m=Math.floor;
 return L[p==="marche"?(fx&&fx.k==="walk"&&fx.u===u&&u.pas!=null?(3+m(u.pas*(PAS_CASE[u.k]||1.5)*12))%12:m(e/45)%12):p==="prep"?Math.min(4,m(e/62)):p==="frappe"?Math.min(11,u.animD+m(e/(u.animD===3?75:55))):p==="pouvoir"?(e<300?m(e/75):4+m((e-300)/85)%8):p==="touche"?Math.min(11,m(e/53)):m((t+u.id*170)/130)%12]}
// image au pixel plus fin que la carte (« fin » pixels de dessin par pixel de carte), voir tools/pantins ; pied en px,bas
function figHD(src,px,bas,fin=2){return{hd:src,width:src.width/fin,height:src.height/fin,footX:px,bottom:bas+1,pas:1/fin,ok:true}}
const HDC=document.createElement("canvas"),HDG=HDC.getContext("2d");
// posée sur les pixels de l'écran pour rester nette ; souffle : le haut du corps descend d'un pixel fin
function dessineHD(f,x,y,souffle){const s=f.hd,k=Q*zoom,n=Math.max(1,Math.ceil(f.height*k/s.height-.02)),net=Math.abs(f.height*k-n*s.height)<1.5;x=Math.round(x*k)/k;y=Math.round(y*k)/k;const d=souffle?1:0,c=Math.round(s.height*.6);
 if(HDC.width!==s.width*n||HDC.height!==s.height*n){HDC.width=s.width*n;HDC.height=s.height*n}else HDG.clearRect(0,0,HDC.width,HDC.height);HDG.imageSmoothingEnabled=false;
 if(d){HDG.drawImage(s,0,c,s.width,s.height-c,0,c*n,s.width*n,(s.height-c)*n);HDG.drawImage(s,0,0,s.width,c,0,n,s.width*n,c*n)}else HDG.drawImage(s,0,0,s.width*n,s.height*n);
 ctx.save();ctx.imageSmoothingEnabled=!net;ctx.imageSmoothingQuality="high";if(f.miroir){ctx.translate(x+f.width,0);ctx.scale(-1,1)}else ctx.translate(x,0);ctx.drawImage(HDC,0,y,f.width,f.height);ctx.restore()}
function flipped(f){if(f.hd)return f._m||(f._m=Object.assign({},f,{miroir:true,footX:f.width-f.footX}));if(!f._m){const c=document.createElement("canvas");c.width=f.width;c.height=f.height;const g=c.getContext("2d");g.translate(c.width,0);g.scale(-1,1);g.drawImage(f,0,0);c.footX=f.width-(f.footX||12);c.bottom=f.bottom;c.ok=true;f._m=c}return f._m}
// ---------- vues de face (PixelLab) et illustrations des fiches (Hugging Face) ----------
const FACES={},ILLUS=new Set(["oya","yemoja","esu","ochosi","shango","ogun","oshun","tano","yaa","sasabonsam","anansi","asase","horus","isis","osiris","seth","anubis","sekhmet","sobek",...VODUN]);
for(const k of ["oya","yemoja","esu","ochosi"]){const im=new Image();im.onload=()=>{const c=document.createElement("canvas");c.width=im.width;c.height=im.height;const g=c.getContext("2d");g.drawImage(im,0,0);
 let d;try{d=g.getImageData(0,0,c.width,c.height).data}catch(e){d=null}let top=1;if(d)find:for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++)if(d[(y*c.width+x)*4+3]>40){top=y;break find}
 im.top=top;FACES[k]=im;if(!$("equipe").hidden)renderPicks()};im.src=`img/faces/${k}.png`}
// bustes pixel tirés des illustrations, ou des planches (48×48, voir tools/bustes.py et tools/bustes_planche.py)
const BUSTES={};if(!window.VITRINE)for(const k of ILLUS){const im=new Image();im.onload=()=>{BUSTES[k]=im;if(!$("equipe").hidden)renderPicks()};im.src=`img/bustes/${k}.png`}
// copie adverse d'une Légende déjà jouée en face : mêmes traits, autre palette (la peau ne bouge pas)
const VAR=new WeakMap();
function variante(f,tm="ak"){if(!f||!f.width||f.hd)return f;let vm=VAR.get(f);if(!vm){vm={};VAR.set(f,vm)}let v=vm[tm];if(v)return v;v=document.createElement("canvas");v.width=f.width;v.height=f.height;const g=v.getContext("2d");g.drawImage(f,0,0);
 let im;try{im=g.getImageData(0,0,v.width,v.height)}catch(e){vm[tm]=f;return f}const d=im.data;
 // teinte des habits → couleur du camp ; si l'original la porte déjà (Shango en rouge…), violet pour bien les distinguer
 const hsl=i=>{const r=d[i]/255,gg=d[i+1]/255,b=d[i+2]/255,mx=Math.max(r,gg,b),mn=Math.min(r,gg,b),l=(mx+mn)/2,dd=mx-mn;if(dd<.08)return null;
  const sa=dd/(1-Math.abs(2*l-1)||1);let hh=mx===r?((gg-b)/dd)%6:mx===gg?(b-r)/dd+2:(r-gg)/dd+4;hh*=60;if(hh<0)hh+=360;
  if((hh>=4&&hh<=50)||((hh>=325||hh<4)&&sa<.56))return null;return[hh,sa,l]}; // peau, cuir, bois : tons bruns gardés
 let cx=0,cy=0;for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const q=hsl(i);if(q){cx+=Math.cos(q[0]*Math.PI/180)*q[1];cy+=Math.sin(q[0]*Math.PI/180)*q[1]}}
 let cible={af:214,ak:4,jn:48,bl:260}[tm];if(cible===undefined)cible=4;if(tm!=="bl"){const dom=(Math.atan2(cy,cx)*180/Math.PI+360)%360,ec=Math.abs(((dom-cible+540)%360)-180);if(Math.hypot(cx,cy)>1&&ec<60)cible=282}
 for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const z=hsl(i);if(!z)continue;const sa=tm==="bl"?z[1]*.1:z[1],l=tm==="bl"?Math.min(.95,z[2]*1.3+.12):z[2];
  const hh=cible;const C=(1-Math.abs(2*l-1))*sa,X=C*(1-Math.abs((hh/60)%2-1)),m=l-C/2;const q=[[C,X,0],[X,C,0],[0,C,X],[0,X,C],[X,0,C],[C,0,X]][Math.floor(hh/60)%6];
  d[i]=(q[0]+m)*255;d[i+1]=(q[1]+m)*255;d[i+2]=(q[2]+m)*255}
 g.putImageData(im,0,0);v.footX=f.footX;v.bottom=f.bottom;v.ok=true;vm[tm]=v;return v}
const estVariante=u=>{if(!u||!u.k||!G)return false;const nat=HEROES[u.k].team;if(MULTI())return G.units.some(v=>v!==u&&v.k===u.k&&v.team!==u.team);return u.team!==nat&&G.units.some(v=>v!==u&&v.k===u.k&&v.team!==u.team&&(v.team===nat||nat==="jn"&&u.team==="ak"))};
function portrait(k,size,tm0,vari){const h=k?HEROES[k]:null,bu=k&&BUSTES[k],face=k&&!bu&&FACES[k],big=h&&h.big&&h.big.repos&&h.big.repos.ok?h.big.repos:null,S0=bu?(vari?48:bu.width):face?34:big?48:32;
 const c=document.createElement("canvas");c.width=c.height=S0;const g=c.getContext("2d");g.imageSmoothingEnabled=false;const tm=tm0||(h?h.team:"af");
 g.fillStyle=CFOND[tm][0];g.fillRect(0,0,S0,S0);g.fillStyle=CFOND[tm][1];for(let i=0;i<S0;i+=4)g.fillRect(i,0,2,S0);
 if(!h){const sp=soldierSprite(tm,false,false),k0=S0/sp.height*1.05;g.drawImage(sp,Math.round((S0-sp.width*k0)/2),Math.round(S0*.04),Math.round(sp.width*k0),Math.round(sp.height*k0))}
 else if(bu){g.drawImage(bu,0,0,S0,S0);if(vari){g.fillStyle=P[tm]||P.ak;g.fillRect(0,0,48,2);g.fillRect(0,46,48,2);g.fillRect(0,0,2,48);g.fillRect(46,0,2,48);
  g.fillRect(36,2,10,9);g.fillStyle="#f6ebdc";g.fillRect(38,4,2,5);g.fillRect(42,4,2,5)}}
 else if(face){const src=vari?variante(face,tm):face;g.drawImage(src,15,Math.max(0,face.top-3),34,34,0,1,34,34)}
 else if(big&&h.anim){const s=36,sx=Math.round(big.footX-s/2+2);g.drawImage(big,sx,8,s,s,0,2,S0,S0)}
 else if(big){const s=Math.round(big.width*.62),sx=Math.max(0,Math.min(big.width-s,Math.round(big.footX-s/2+4)));g.drawImage(big,sx,0,s,s,0,3,S0,S0)}
 else g.drawImage(h.sprite,0,4,24,22,-4,2,48,44);
 c.style.width=c.style.height=size+"px";return c}
function foyerPortrait(team,size){const c=document.createElement("canvas");c.width=c.height=32;const g=c.getContext("2d");
 g.fillStyle=CFOND[team][0];g.fillRect(0,0,32,32);const r=(col,x,y,w,h)=>{g.fillStyle=col;g.fillRect(x,y,w,h)};
 r(P.clayD,7,16,18,10);r(P.clay,7,16,14,10);r(P.ink,14,19,4,7);for(let j=0;j<9;j++)r(j%2?P.thatchD:P.thatch,16-j-2,6+j,2*j+4,1);r(P.ink,26,4,1,12);r(P[team],27,4,4,3);
 c.style.width=c.style.height=size+"px";return c}

// ---------- état de la partie ----------
let seed,rnd,map,altars,villages,G=null,vis=null,explored=null,fogOn=true,cam={x:0,y:0},camGoal=null,sel=null,selF=null,fx=null,fxDone=null,busy=false,mode=null,powTiles=null,parts=[],picks=[],uid=0;
const nomSold=t=>t==="ak"&&G&&G.opts&&G.opts.nomSold||"Soldat",name=u=>u.k?HEROES[u.k].name:nomSold(u.team),kit=u=>u.k?HEROES[u.k]:SOLDAT;
const live=()=>G.units.filter(u=>!u.oubli);
const unitAt=(x,y)=>G.units.find(u=>!u.oubli&&u.x===x&&u.y===y);
const passable=(x,y)=>x>=0&&y>=0&&x<W&&y<H&&!["deep","water","mount"].includes(map[y][x].t);
const foyerAt=(x,y)=>CAMPS().find(t=>G.teams[t].foyer.x===x&&G.teams[t].foyer.y===y);
const altarAt=(x,y)=>altars.find(a=>a.x===x&&a.y===y),villageAt=(x,y)=>villages.find(v=>v.x===x&&v.y===y);
// posés par les Vodun, gardés avec la partie : G.portes (Legba), G.ponts (Dan), G.orages (Heviosso)
const porteEn=(x,y)=>(G&&G.portes||[]).find(p=>p.x===x&&p.y===y),pontEn=(x,y)=>(G&&G.ponts||[]).find(p=>p.x===x&&p.y===y),ferme=(x,y,team)=>{const p=porteEn(x,y);return!!p&&!allie(p.team,team)},pontDe=(x,y,team)=>!!(G&&G.ponts)&&G.ponts.some(p=>p.x===x&&p.y===y&&allie(p.team,team));
function blocked(x,y,team){if(!passable(x,y)&&!(team&&pontDe(x,y,team)))return true;if(team&&ferme(x,y,team))return true;const f=foyerAt(x,y);if(f&&(f===team||G.teams[f].foyer.str>0))return true;return false}
function atqOf(u){let a=kit(u).atq;for(const q of u.buf)a+=q.atq||0;if(u.k==="shango"&&!u.moved)a+=1;if(u.k==="yaa"&&u.pv*2<u.max)a+=1;return a}
const COUT={sand:2,hill:2,col:2};
// facultés de terrain des Légendes (catalogue réutilisable : voir docs/TERRAIN_V3.md)
const TER={yemoja:["Enfant des eaux","Se déplace sur l'eau peu profonde et les rivières sans s'arrêter."],oshun:["Amie des rivières","Ne s'arrête pas sur les rivières."],
 ochosi:["Pisteur · Œil des hauteurs","Repère les unités cachées en forêt jusqu'à 2 cases. Sur une colline : +1 portée."],ogun:["Défricheur","Action : transforme une forêt voisine en plaine."],
 oya:["Portée par le vent","Les collines et les cols lui coûtent 1."],asase:["Pied sûr","Collines et sable lui coûtent 1."],
 anansi:["Pont de soie","Ne s'arrête pas sur les rivières : il y tisse un pont."],yaa:["Guerrière de la forêt","+1 attaque quand elle attaque depuis une forêt."],
 horus:["Ailes du faucon","Les collines et les cols lui coûtent 1."],isis:["Fille du Nil","Ne s'arrête pas sur les rivières."],
 osiris:["Crue fertile","Regagne 2 PV s'il commence son tour en forêt, dans une rivière ou à côté."],seth:["Maître du désert","Le sable lui coûte 1."],
 anubis:["Flair du chacal","Repère les unités cachées jusqu'à 2 cases."],sekhmet:["Lionne du désert","Collines et sable lui coûtent 1."],
 sobek:["Seigneur du Nil","Se déplace sur l'eau peu profonde et les rivières sans s'arrêter."],
 heviosso:["Dieu des hauteurs","Les collines et les cols lui coûtent 1."],sakpata:["Roi de la terre","Collines et sable lui coûtent 1."],legba:["Maître des chemins","Collines, cols et sable lui coûtent 1."],
 mamiwata:["Reine des lagunes","Se déplace sur l'eau peu profonde et les rivières sans s'arrêter."],gu:["Ouvreur de routes","Action : transforme une forêt voisine en plaine."],
 dan:["Serpent des eaux","Se déplace sur l'eau peu profonde et les rivières sans s'arrêter."],mawulisa:["Marche céleste","Les collines et les cols lui coûtent 1."]};
const TNOM={grass:"Plaine",sav:"Savane",sand:"Sable",forest:"Forêt",hill:"Colline",col:"Col",river:"Rivière",gue:"Gué",water:"Eau peu profonde",deep:"Mer profonde",mount:"Montagne"};
const TEFF={grass:"déplacement 1",sav:"déplacement 1",sand:"déplacement 2",forest:"déplacement 1 · cache les unités (vues seulement par un ennemi collé)",hill:"déplacement 2 · +1 vision",col:"déplacement 2 · seul passage dans la montagne",river:"l'unité s'y arrête · traverse au gué",gue:"déplacement 1 · traverse la rivière sans s'arrêter",water:"infranchissable",deep:"infranchissable",mount:"infranchissable · passe par un col"};
function terTxt(x,y){const t=map[y][x].t;let s=`<b>${TNOM[t]||t}</b> · ${TEFF[t]||""}`;const u=sel&&sel.k&&!sel.oubli?sel:null;
 if(u){const n=HEROES[u.k].name;if(["water"].includes(t)&&!bloqueU(u,x,y))s+=` · <b>${n}</b> y marche`;else if(t==="river"&&!arreteSur(u,x,y))s+=` · <b>${n}</b> ne s'y arrête pas`;else if((COUT[t]||1)>coutCase(u,x,y))s+=` · pour <b>${n}</b> : déplacement 1`}
 {const p=porteEn(x,y),q=pontEn(x,y),o=(G.orages||[]).find(o=>Math.max(Math.abs(o.x-x),Math.abs(o.y-y))<=1),v=n=>`encore ${n} tour${n>1?"s":""}`;if(p)s+=` · <b>Porte de Legba</b> : ${allie(p.team,ME)?"tes ennemis ne passent pas":"tu ne passes pas"} (${v(p.t)})`;if(q)s+=` · <b>Pont de Dan</b> : ${allie(q.team,ME)?"tu y avances gratuitement":"seuls tes ennemis y passent"} (${v(Math.max(1,q.t))})`;if(o)s+=` · <b>Jugement</b> : la foudre tombe au prochain tour ${allie(o.team,ME)?"à toi":"adverse"}, ${o.x===x&&o.y===y?4:2} dégâts ${allie(o.team,ME)?"aux ennemis":"à tes unités"}`}
 return s}
let infoCase=null;
const NAGE=["yemoja","sobek","mamiwata","dan"],HAUTEURS=["oya","horus","heviosso","mawulisa","legba"],SOLS=["asase","sekhmet","sakpata","legba"],DEFRICHE=["ogun","gu"];
function coutCase(u,x,y){const t=map[y][x].t,k=u.k;if(pontDe(x,y,u.team))return 0;if(HAUTEURS.includes(k)&&(t==="hill"||t==="col"))return 1;if(SOLS.includes(k)&&(t==="hill"||t==="sand"))return 1;if(k==="seth"&&t==="sand")return 1;if(NAGE.includes(k)&&t==="water")return 1;return COUT[t]||1}
const arreteSur=(u,x,y)=>map[y][x].t==="river"&&!["tano","oshun","yemoja","anansi","isis","sobek","mamiwata","dan"].includes(u.k)&&!pontDe(x,y,u.team);
const bloqueU=(u,x,y)=>NAGE.includes(u.k)&&inB(x,y)&&map[y][x].t==="water"?false:blocked(x,y,u.team);
// forêt qui cache : une unité en forêt n'est vue que par un ennemi collé à elle (sauf si elle vient d'attaquer)
const eau=t=>t==="river"||t==="gue"||t==="water";
const cache=v=>(map[v.y][v.x].t==="forest"||v.k==="sobek"&&eau(map[v.y][v.x].t))&&!v.rev;
// les racines d'Asase Yaa retiennent l'ennemi qui commence son tour dans sa forêt
const racine=u=>G.forests.some(f=>f.rac&&f.x===u.x&&f.y===u.y&&!allie(f.team,u.team));
const vuPar=(v,team)=>!cache(v)||live().some(o=>allie(o.team,team)&&cheb(o,v)<=(o.k==="ochosi"||o.k==="anubis"?2:1));
function depOf(u){if(u.cloue)return 0;let d=kit(u).dep;for(const q of u.buf)d+=q.dep||0;d-=u.toile||0;if(porteur(u))d--;return Math.max(1,d)}
const rangeOf=(u,x=u.x,y=u.y)=>(u.k&&HEROES[u.k].range||1)+(u.k==="ochosi"&&map[y]&&map[y][x]&&map[y][x].t==="hill"?1:0);
function mkUnit(team,k,x,y){return{id:++uid,team,k:k||null,x,y,px:x,py:y,pv:kit({k}).pv,max:kit({k}).pv,moved:true,acted:true,cd:0,oubli:0,buf:[],shield:null,face:team==="af"?1:-1,toile:0}}
function freeNear(x,y){for(let r=1;r<=3;r++){const c=[];for(let dy=-r;dy<=r;dy++)for(let dx=-r;dx<=r;dx++){if(Math.max(Math.abs(dx),Math.abs(dy))!==r)continue;const X=x+dx,Y=y+dy;if(passable(X,Y)&&!foyerAt(X,Y)&&!(inB(X,Y+1)&&foyerAt(X,Y+1))&&!unitAt(X,Y)&&map[Y][X].t!=="river")c.push([X,Y])}
 if(c.length){const CX=(W-1)/2,CY=(H-1)/2,d=q=>(Math.abs(q[0]-x)+Math.abs(q[1]-y))*100+Math.hypot(q[0]-CX,q[1]-CY);return c.sort((a,b2)=>d(a)-d(b2))[0]}}return null}

// ---------- carte ----------
// génération v3 : carte en miroir (symétrie autour du centre), relief en chaînes avec cols,
// rivières qui descendent vers la mer avec des gués, forêts près de l'eau
function genMap(s){if(TAILLE==="quatre")return genMap4(s);seed=s;rnd=mulberry(s);const CX=(W-1)/2,CY=(H-1)/2,R=()=>rnd();
 const src=(x,y)=>x<CX||(x===CX&&y<=CY),mir=(x,y)=>[W-1-x,H-1-y],inb=(x,y)=>x>=0&&y>=0&&x<W&&y<H;
 // 1. relief de base et côtes (côté gauche, haut ou bas ; le miroir fait l'autre côté)
 const cote={g:R()<.45?.9:.25,h:R(),b:R()};if(Math.max(cote.h,cote.b)<.55)cote[R()<.5?"h":"b"]=.85;
 const E=[],Mo=[];for(let y=0;y<H;y++){E.push([]);Mo.push([]);for(let x=0;x<W;x++){
  let e=fbm(x/6.5,y/6.5,s)*.55+.3;
  const pen=(d,w)=>w*Math.max(0,3.2-d)/3.2*.42;e-=Math.max(pen(x,cote.g),pen(y,cote.h),pen(H-1-y,cote.b));
  E[y].push(e);Mo[y].push(fbm(x/5,y/5,s+99))}}
 const T0=[];for(let y=0;y<H;y++){T0.push([]);for(let x=0;x<W;x++){const e=E[y][x];T0[y].push(e<.28?"deep":e<.34?"water":e<.38?"sand":"land")}}
 const sol=(x,y)=>inb(x,y)&&T0[y][x]!=="deep"&&T0[y][x]!=="water";
 // 2. chaînes de montagnes (dans la moitié source) avec un ou deux cols
 const TP=TAILLES[TAILLE],chaines=[];const nC=TP.chaines[0]+Math.floor(R()*(TP.chaines[1]-TP.chaines[0]+1));
 for(let c=0;c<nC;c++){const haut=R()<.5,centrale=c===1;const haut2=c>=2?!chaines.length||R()<.5:haut;let x=centrale?CX-1-Math.floor(R()*2):Math.round(W*.19)+Math.floor(R()*Math.round(W*.19)),y=haut2?0:H-1;const L=Math.round((centrale?4+Math.floor(R()*2):6+Math.floor(R()*4))*H/19),ch=[];
  for(let k=0;k<L;k++){if(sol(x,y)&&src(x,y))ch.push([x,y]);y+=haut2?1:-1;if(R()<.35)x+=R()<.5?-1:1;x=Math.max(2,Math.min(CX-1,x))}
  if(ch.length>=3)chaines.push(ch)}
 for(const ch of chaines){for(const[x,y]of ch){T0[y][x]="mount";for(const[dx,dy]of D4){const X=x+dx,Y=y+dy;if(sol(X,Y)&&T0[Y][X]==="land"&&src(X,Y)&&R()<.55)T0[Y][X]="hill"}}
  const nCol=ch.length>=7?2:1;for(let i=0;i<nCol;i++){const k=Math.floor(ch.length*(i+1)/(nCol+1)),[x,y]=ch[k];T0[y][x]="col";for(const dx of[-1,1])if(sol(x+dx,y)&&T0[y][x+dx]==="mount")T0[y][x+dx]="hill"}}
 // quelques collines isolées sur les hauteurs
 for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(T0[y][x]==="land"&&src(x,y)&&E[y][x]>.69)T0[y][x]="hill";
 // 3. rivières : des montagnes ou des hauteurs vers l'eau, sans quitter la moitié source
 const dEau=[...Array(H)].map(()=>Array(W).fill(99)),q=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(!sol(x,y)&&src(x,y)){dEau[y][x]=0;q.push([x,y])}
 while(q.length){const[x,y]=q.shift();for(const[dx,dy]of D4){const X=x+dx,Y=y+dy;if(!inb(X,Y)||!src(X,Y)||dEau[Y][X]<99||T0[Y][X]==="mount"||T0[Y][X]==="col")continue;dEau[Y][X]=dEau[y][x]+1;q.push([X,Y])}}
 const departs=[];for(const ch of chaines){const[x,y]=ch[ch.length-1];for(const[dx,dy]of D4)if(inb(x+dx,y+dy)&&dEau[y+dy][x+dx]<99&&dEau[y+dy][x+dx]>=4)departs.push([x+dx,y+dy])}
 for(let i=0;i<60&&departs.length<TP.rivieres+1;i++){const x=1+Math.floor(R()*(CX-1)),y=1+Math.floor(R()*(H-2));if(T0[y][x]==="hill"&&dEau[y][x]>=4&&dEau[y][x]<99)departs.push([x,y])}
 const riv=new Set();let nR=0;
 for(const d of departs){if(nR>=TP.rivieres)break;let[x,y]=d;if(riv.has(key(x,y)))continue;const ch=[];
  while(dEau[y][x]>0&&ch.length<W+3){ch.push([x,y]);let best=null;for(const[dx,dy]of D4){const X=x+dx,Y=y+dy;if(!inb(X,Y)||!src(X,Y))continue;if(dEau[Y][X]<dEau[y][x]&&(!best||R()<.5))best=[X,Y]}if(!best)break;[x,y]=best}
  if(ch.length<4)continue;nR++;ch.forEach(([x,y],k)=>{riv.add(key(x,y));T0[y][x]=k%5===2?"gue":"river"})}
 // 4. végétation : humide près de l'eau et au pied des montagnes
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){if(T0[y][x]!=="land")continue;let m=Mo[y][x],pe=9,pm=9;
  for(let dy=-3;dy<=3;dy++)for(let dx=-3;dx<=3;dx++){const X=x+dx,Y=y+dy;if(!inb(X,Y))continue;const t=T0[Y][X],d=Math.max(Math.abs(dx),Math.abs(dy));if(t==="river"||t==="water"||t==="gue")pe=Math.min(pe,d);if(t==="mount")pm=Math.min(pm,d)}
  if(pe<=3)m+=.2*(4-pe)/3;if(pm<=2)m+=.08;T0[y][x]=m>.63?"forest":m<.43?"sav":"grass"}
 // 5. miroir : la moitié rouge reprend la moitié verte
 map=[];for(let y=0;y<H;y++){map.push([]);for(let x=0;x<W;x++){const[a,b]=src(x,y)?[x,y]:mir(x,y);map[y].push({t:T0[b][a],e:E[b][a]})}}
 // 6. Foyers, villages et autels, placés deux par deux en miroir
 const used=[],flat=t=>t==="grass"||t==="sav",C=[CX,CY];
 for(let y=C[1]-3;y<=C[1]+3;y++)for(let x=C[0]-3;x<=C[0]+3;x++){const c=map[y][x];if(!["hill","gue"].includes(c.t))c.t=hash(...(src(x,y)?[x,y]:mir(x,y)),s)<.5?"grass":"sav"}
 const pick=(cx,cy)=>{let best=null,bd=1e9;for(let y=2;y<H-2;y++)for(let x=2;x<W-2;x++){if(!src(x,y)||(x===CX)||!flat(map[y][x].t)||used.some(([a,c])=>Math.max(Math.abs(a-x),Math.abs(c-y))<=2))continue;const d=(x-cx)**2+(y-cy)**2;if(d<bd){bd=d;best=[x,y]}}
  if(best){used.push(best,mir(...best))}return best};
 const A=pick(W*.12,H*(R()<.5?.3:.7));if(!A)return null;
 for(const[dx,dy]of D8)for(const[x,y]of[[A[0]+dx,A[1]+dy],mir(A[0]+dx,A[1]+dy)]){const c=map[y][x];if(!["grass","sav","forest","hill"].includes(c.t))c.t="grass"}
 used.push(C);const vA=pick(A[0]+3,A[1]+(A[1]<CY?3:-3));if(!vA)return null;
 const PA=[[.3,.84],[.1,.8],[.4,.12],[.24,.5]].slice(0,TP.paires).map(([fx,fy])=>pick(W*fx,H*fy));if(PA.some(p=>!p))return null;
 const B=mir(...A),vB=mir(...vA),al=[C];for(const p of PA)al.push(p,mir(...p));
 // 7. contrôles : tout est relié par la terre, assez de terre, Foyers pas trop près de l'eau
 const seen=new Set([key(...A)]),qq=[A];while(qq.length){const[x,y]=qq.pop();for(const[dx,dy]of D4){const X=x+dx,Y=y+dy;if(passable(X,Y)&&!seen.has(key(X,Y))){seen.add(key(X,Y));qq.push([X,Y])}}}
 if(![B,vA,vB,...al].every(p=>seen.has(key(...p))))return null;if(seen.size<W*H*.5)return null;
 return{A,B,vA,vB,al}}

// Entraînement : une petite île dessinée à la main (entrainement.js), posée au milieu de la carte
const ECO=()=>G&&G.opts&&G.opts.ecole||null;
const TCAR={c:"col",".":"grass",s:"sav",d:"sand",f:"forest",h:"hill",r:"river",g:"gue",m:"mount",w:"water"};
function carteEcole(c){seed=7;rnd=mulberry(7);const R=c.carte,h=R.length,w=R[0].length,X0=Math.floor((W-w)/2),Y0=Math.floor((H-h)/2),g=(x,y)=>{const q=R[y-Y0]&&R[y-Y0][x-X0];return q&&TCAR[q]||null};
 c.X0=X0;c.Y0=Y0;map=[];for(let y=0;y<H;y++){map.push([]);for(let x=0;x<W;x++){let t=g(x,y);if(!t)t=D8.some(([a,b2])=>g(x+a,y+b2))?"water":"deep";map[y].push({t,e:.5})}}
 const o=([x,y])=>[x+X0,y+Y0],A=c.foyer?o(c.foyer):[0,0],B=c.foyerAdv?o(c.foyerAdv):[W-1,H-1];return{A,B,vA:null,vB:null,al:(c.autels||[]).map(o)}}
function poserEcole(c){altars.forEach((a,i)=>{const q=c.autels[i];a.team=q[2]||null;a.v=q[3]||1});villages=[];const f=G.teams;f.af.foyer.absent=!c.foyer;f.ak.foyer.absent=!c.foyerAdv;
 if(c.solidite)f.af.foyer.str=f.af.foyer.max=c.solidite;if(c.soliditeAdv)f.ak.foyer.str=f.ak.foyer.max=c.soliditeAdv;
 for(const q of c.unites||[]){const u=mkUnit(q.e||"af",q.k||null,q.x+c.X0,q.y+c.Y0);if(q.pv){u.pv=q.pv;if(!q.k)u.max=Math.max(q.pv,1)}u.fige=!!q.fige;if(q.soleil)u.soleil=true;if(q.bouclier)u.shield={v:q.bouclier,t:3};if(q.oubli){u.oubli=q.oubli+1;u.x=u.px=u.y=u.py=-9;u.fx=u.fy=0}G.units.push(u)}}
// partie à 3 ou 4 : opts.multi={camps (dans l'ordre des coins), hum (joués par des personnes), pk:{camp:[Légendes]}, eq:{camp:équipe}|null, ordre:[camps]}
const COINS=["af","ak","jn","bl"],MULTI_FER={3:[0,1,2],4:[0,0,1,2],eq:[0,2,0,2]}; // Ferveur de départ selon l'ordre de jeu (tournoi : 22 à 27 % chacun à 4, 51/49 en équipes)
function genMap4(s){seed=s;rnd=mulberry(s);const R=rnd,c=(W-1)/2,N=W,rot=([x,y])=>[N-1-y,x],inQ=(x,y)=>x<c&&y<=c,quart=(x,y)=>{let k=0,p=[x,y];while(!inQ(...p)&&k<4){p=rot(p);k++}return p};
 const E={},T0={},gt=(x,y)=>T0[key(x,y)],Q=[];for(let y=0;y<=c;y++)for(let x=0;x<c;x++)Q.push([x,y]);
 for(const[x,y]of Q){const pen=d=>.55*Math.max(0,2.6-d)/2.6;let e=fbm(x/6,y/6,s)*.5+.36-pen(x+.4)-pen(y+.4);if(Math.max(Math.abs(x-c),Math.abs(y-c))<=8)e=Math.max(e,.4);E[key(x,y)]=e;T0[key(x,y)]=e<.24?"deep":e<.31?"water":e<.36?"sand":"land"}
 const sol=(x,y)=>{const t=gt(x,y);return t&&t!=="deep"&&t!=="water"};
 // une chaîne de montagnes entre deux voisins, avec un col, et des collines au pied
 {let x=c-2-Math.floor(R()*3),y=2+Math.floor(R()*2);const L=5+Math.floor(R()*3),ch=[];for(let k=0;k<L;k++){if(sol(x,y))ch.push([x,y]);y++;if(R()<.4)x+=R()<.5?-1:1;x=Math.max(6,Math.min(c-1,x))}
  for(const[a,d]of ch)T0[key(a,d)]="mount";for(const[a,d]of ch)for(const[dx,dy]of D4)if(gt(a+dx,d+dy)==="land"&&R()<.4)T0[key(a+dx,d+dy)]="hill";if(ch.length>2){const[a,d]=ch[Math.floor(ch.length/2)];T0[key(a,d)]="col";for(const dx of[-1,1])if(gt(a+dx,d)==="mount")T0[key(a+dx,d)]="hill"}}
 // une rivière une fois sur deux, du milieu du quart vers la côte gauche, avec des gués
 if(R()<.6){let x=5+Math.floor(R()*4),y=8+Math.floor(R()*3),k=0;while(x>=0&&sol(x,y)&&k<14){if(gt(x,y)!=="mount"&&gt(x,y)!=="col")T0[key(x,y)]=k%4===2?"gue":"river";if(R()<.3&&y<c-1&&k%4!==2)y++;else x--;k++}}
 for(const[x,y]of Q){if(gt(x,y)!=="land")continue;let m=fbm(x/4.5,y/4.5,s+99);for(const[dx,dy]of D8){const t=gt(x+dx,y+dy);if(t==="river"||t==="water")m+=.05}T0[key(x,y)]=E[key(x,y)]>.7?"hill":m>.6?"forest":m<.44?"sav":"grass"}
 map=[];for(let y=0;y<N;y++){map.push([]);for(let x=0;x<N;x++){if(x===c&&y===c){map[y].push({t:"grass",e:.5});continue}const[a,d]=quart(x,y);map[y].push({t:T0[key(a,d)],e:E[key(a,d)]})}}
 const pose=(x,y,t)=>{let p=[x,y];for(let k=0;k<4;k++){map[p[1]][p[0]].t=t;p=rot(p)}};
 for(const[x,y]of Q)if(Math.max(c-x,c-y)<=2&&!["hill","gue"].includes(map[y][x].t))pose(x,y,hash(x,y,s)<.5?"grass":"sav");
 const used=[[c,c]],flat=t=>t==="grass"||t==="sav"||t==="forest",pick=(cx,cy)=>{let b=null,bd=1e9;for(const[x,y]of Q){if(x<2||y<2||!flat(map[y][x].t)||used.some(([a,d])=>Math.max(Math.abs(a-x),Math.abs(d-y))<=2))continue;const d=(x-cx)**2+(y-cy)**2;if(d<bd){bd=d;b=[x,y]}}
  if(b){let p=b;for(let k=0;k<4;k++){used.push(p);p=rot(p)}if(map[b[1]][b[0]].t==="forest")pose(b[0],b[1],"grass")}return b};
 const A=pick(4,4);if(!A||Math.max(Math.abs(A[0]-4),Math.abs(A[1]-4))>2)return null;for(const[dx,dy]of D8)if(!["grass","sav","forest","hill"].includes(map[A[1]+dy][A[0]+dx].t))pose(A[0]+dx,A[1]+dy,"grass");
 const V=pick(3,8),a1=pick(8,7),a2=pick(c-1,3);if(!V||!a1||!a2)return null;const r4=p=>{const o=[p];for(let k=0;k<3;k++)o.push(rot(o[k]));return o},F4=r4(A),V4=r4(V),al=[[c,c],...r4(a1),...r4(a2)];
 const vus=new Set([key(...A)]),qq=[A];while(qq.length){const[x,y]=qq.pop();for(const[dx,dy]of D4){const X=x+dx,Y=y+dy;if(passable(X,Y)&&!vus.has(key(X,Y))){vus.add(key(X,Y));qq.push([X,Y])}}}
 if(![...F4,...V4,...al].every(p=>vus.has(key(...p)))||vus.size<N*N*.5)return null;return{F4,V4,al,A:F4[0],B:F4[1],vA:V4[0],vB:V4[1]}}
function newMulti(opts){const M0=opts.multi;ME=opts.moi||M0.hum[0]||M0.camps[0];PIL=false;IA_EN=null;NETQ=[];if(!AUTO)fogOn=true;const rl=document.getElementById("relais");if(rl)rl.hidden=true;setTaille("quatre");opts.taille="quatre";WIN=opts.win||(M0.eq?QUATRE.winEq:QUATRE.win);MAXT=opts.maxt||QUATRE.maxt;
 let g=null;const s=opts.seed??Math.floor(Math.random()*99999);for(let i=0;i<400&&!g;i++)g=genMap4(s+i*7919);
 altars=g.al.map(([x,y],i)=>({x,y,team:null,v:i===0?2:1}));uid=0;parts=[];const teams={},kills={};villages=[];
 for(const t of M0.camps){const i=COINS.indexOf(t),[x,y]=g.F4[i],r=M0.ordre.indexOf(t);villages.push({x:g.V4[i][0],y:g.V4[i][1],team:t});kills[t]=0;
  teams[t]={off:RULES.offDep+(!M0.hum.includes(t)&&(opts.diff||DIFF)==="difficile"?4:0),fer:(opts.multiFer||MULTI_FER[M0.eq?"eq":M0.camps.length])[r]||0,foyer:{x,y,str:RULES.foyer,max:RULES.foyer,lvl:0},roster:M0.pk[t].slice(2),nInv:1,recit:false}}
 G={turn:1,cur:M0.ordre[0],first:M0.ordre[0],over:null,units:[],forests:[],opts,diff:opts.diff||DIFF,kills,teams,camps:M0.camps.slice(),hum:M0.hum.slice(),eq:M0.eq||null,ordre:M0.ordre.slice(),elim:{}};
 for(const t of G.camps){const f=teams[t].foyer;for(const k of [...M0.pk[t].slice(0,2),null,null]){const p=freeNear(f.x,f.y);const u=mkUnit(t,k,p[0],p[1]);u.face=f.x<W/2?1:-1;G.units.push(u)}}
 explored=explInit();drawBase();sel=null;selF=null;mode=null;const f=G.teams[ME].foyer;centerOn(f.x,f.y);startTurn(G.ordre[0])}
const QUATRE={win:30,winEq:50,maxt:14};
function newGame(team,opts={}){if(opts.multi){newMulti(opts);return}ME=opts.moi||"af";if(!AUTO)fogOn=true;{const r=document.getElementById("relais");if(r)r.hidden=true}setTaille(opts.taille||"petite");WIN=opts.win||RULES.win+TAILLES[TAILLE].win;MAXT=opts.maxt||RULES.maxt+TAILLES[TAILLE].tours;const aiT=opts.ai||AKAN,nA=opts.startN??3,nB=opts.aiStartN??3;const EC=opts.ecole&&opts.ecole.carte?opts.ecole:null;let g=EC?carteEcole(EC):null,s=opts.seed??Math.floor(Math.random()*99999);for(let i=0;i<60&&!g;i++)g=genMap(s+i*7919);
 altars=g.al.map(([x,y],i)=>({x,y,team:null,v:i===0?2:1}));villages=EC?[]:[{x:g.vA[0],y:g.vA[1],team:"af"},{x:g.vB[0],y:g.vB[1],team:"ak"}];uid=0;parts=[];
 const FS=opts.mission?FOYER_MISSION:RULES.foyer;if(!AUTO&&!opts.mission&&!opts.ecole)try{localStorage.setItem("fabula-nparties",String((+localStorage.getItem("fabula-nparties")||0)+1))}catch(e){}
 G={turn:1,cur:opts.first||"af",first:opts.first||"af",over:null,units:[],forests:[],opts,diff:opts.diff||DIFF,kills:{af:0,ak:0},teams:{
  af:{off:opts.off??RULES.offDep,fer:opts.fer||0,foyer:{x:g.A[0],y:g.A[1],str:FS,max:FS,lvl:0},roster:team.slice(nA),nInv:1,recit:false},
  ak:{off:(opts.aiOff??RULES.offDep)+((opts.diff||DIFF)==="difficile"?4:0),fer:opts.aiFer||0,foyer:{x:g.B[0],y:g.B[1],str:FS,max:FS,lvl:0},roster:aiT.slice(nB),nInv:1,recit:false}}};
 if(EC)poserEcole(EC);if(opts.ecole&&opts.ecole.clair)fogOn=false;if(!EC||EC.equipe)for(const[t,ks,n,ns]of[["af",team,nA,opts.sold??2],["ak",aiT,nB,opts.aiSold??2]]){const f=G.teams[t].foyer;for(const kk of [...ks.slice(0,n),...Array(ns).fill(null)]){const p=freeNear(f.x,f.y);G.units.push(mkUnit(t,kk,p[0],p[1]))}}
 if(opts.aiFoyer){const f=G.teams.ak.foyer;f.str=f.max=opts.aiFoyer}
 if(opts.chef){const u=G.units.find(u=>u.team==="ak"&&u.k===opts.chef.k);if(u){u.pv=u.max=opts.chef.pv;u.chef=true}}
 dcache.clear();poserMission();explored=explInit();if(G.but)for(const[dx,dy]of[[0,0],...D8])if(inB(G.but[0]+dx,G.but[1]+dy))explored[G.but[1]+dy][G.but[0]+dx]=1;drawBase();sel=null;selF=null;mode=null;
 const f=G.teams[ME].foyer;if(EC)centerOn(EC.X0+Math.floor(EC.carte[0].length/2),EC.Y0+Math.floor(EC.carte.length/2));else centerOn(f.x+2,f.y+1);startTurn(G.first);
 if(EC){for(const u of G.units)if(u.fige)u.moved=u.acted=true;sel=null;const v=EC.centre||[Math.floor(EC.carte[0].length/2),Math.floor(EC.carte.length/2)];updatePanel();cadrerEcole(EC);centerOn(EC.X0+v[0],EC.Y0+v[1])}}
// zoom choisi pour que l'île tienne entre les panneaux
function cadrerEcole(c){zoom=1;const p=uiPad(),vw=BVW*T-p.l-Math.max(p.r,0),vh=BVH*T-p.t-p.b;zoom=Math.max(c.guide?.75:c.survie?.7:.55,Math.min(1,vw/((c.carte[0].length+.3)*T),vh/((c.carte.length+.5)*T)))}

// ---------- vision ----------
function computeVis(){vis=[];const src=[];
 for(const u of live().filter(u=>allie(u.team,ME)))src.push([u.x,u.y,(u.k?4:3)+(u.k==="esu"?1:u.k==="horus"?2:0)+(map[u.y][u.x].t==="hill"?1:0)]);
 for(const c of CAMPS())if(allie(c,ME)&&!elim(c)){const f=G.teams[c].foyer;src.push([f.x,f.y,3])}for(const v of villages.filter(v=>allie(v.team,ME)))src.push([v.x,v.y,2]);
 for(let y=0;y<H;y++){vis.push([]);for(let x=0;x<W;x++){let v=0;for(const[sx,sy,r]of src)if(Math.hypot(x-sx,y-sy)<=r+.25){v=2;break}if(v)explored[y][x]=1;vis[y].push(v||explored[y][x])}}}
function seen(u){if(!fogOn||allie(u.team,ME))return true;if(!vis||vis[u.y][u.x]<2)return false;
 return vuPar(u,ME)}
const tileSeen=(x,y)=>!fogOn||(vis&&vis[y]&&vis[y][x]===2);
const tileSeenOrExpl=(x,y)=>!fogOn||(explored&&explored[y]&&explored[y][x]);

// ---------- dessin du terrain ----------
const px=(c,x,y,w=1,h=1)=>{b.fillStyle=c;b.fillRect(x,y,w,h)};
function tile(x,y){const c=map[y][x];for(let sy=0;sy<2;sy++)for(let sx=0;sx<2;sx++)sub(c,x*T+sx*S,y*T+sy*S);
 const wet=t=>["deep","water","river","gue"].includes(t);
 if(!wet(c.t))for(const[dx,dy,ax,ay,w,hh]of[[0,-1,0,0,T,1],[0,1,0,T-1,T,1],[-1,0,0,0,1,T],[1,0,T-1,0,1,T]]){const n=map[y+dy]&&map[y+dy][x+dx];if(n&&wet(n.t))px(P.foam,x*T+ax,y*T+ay,w,hh)}
 px("rgba(20,14,30,.16)",x*T,y*T,T,1);px("rgba(20,14,30,.16)",x*T,y*T,1,T)}
function sub(c,X,Y){const h=(i,j,k=0)=>hash(X+i,Y+j,seed+k);const fill=(a,bb,th)=>{for(let j=0;j<S;j++)for(let i=0;i<S;i++)px(h(i,j)<th?a:bb,X+i,Y+j)};
 switch(c.t){
  case"deep":fill(P.deep,P.water,.85);break;
  case"water":fill(P.water,P.shallow,.8);break;
  case"river":fill("#3d7cc0","#5b9bd6",.7);break;
  case"sand":fill(P.sand,P.sav,.8);break;
  case"gue":fill("#5b9bd6","#7fb5e0",.7);for(const[a,c2]of[[1,2],[9,6],[3,11]]){px("rgba(0,0,0,.3)",X+a,Y+c2+4,7,1);px("#6b5a44",X+a,Y+c2,7,4);px("#e8d4a0",X+a,Y+c2,6,3);px("#fff4d6",X+a+1,Y+c2,3,1)}break;
  case"col":fill(P.hill,P.hillD,.65);for(let j=0;j<S;j+=2)px("#c2a274",X+6+Math.round(Math.sin((Y+j)/3)*2),Y+j,3,2);px(P.mount,X,Y,3,5);px(P.mountL,X,Y,2,3);px(P.mount,X+S-3,Y+S-5,3,5);px(P.mountL,X+S-3,Y+S-5,2,3);break;
  case"sav":fill(P.sav,P.savD,.82);if(h(1,1,7)<.18){px("rgba(0,0,0,.18)",X+3,Y+13,11,2);px(P.trunk,X+6,Y+7,4,8);px(P.trunk,X+5,Y+14,6,1);px(P.forest,X+2,Y+3,12,4);px(P.grassD,X+3,Y+2,10,2);px(P.forestD,X+2,Y+6,12,1)}
   else for(let k=0;k<4;k++)px(P.savD,X+Math.floor(h(k,2,5)*14),Y+Math.floor(h(2,k,6)*13),1,2);break;
  case"grass":fill(P.grass,P.grassD,.8);for(let k=0;k<5;k++)px(P.grassD,X+Math.floor(h(k,3,5)*15),Y+Math.floor(h(3,k,6)*14),1,2);if(h(4,4,9)<.06){px(P.gold,X+5,Y+6,2,2);px(P.white,X+10,Y+9,2,2)}break;
  case"forest":fill(P.grassD,P.forestD,.7);for(const[cx,cy]of[[4,5],[11,4],[8,11]]){px("rgba(0,0,0,.2)",X+cx-3,Y+cy+3,7,2);for(let j=-3;j<=3;j++)for(let i=-3;i<=3;i++)if(i*i+j*j<=10)px(i+j>1?P.forestD:P.forest,X+cx+i,Y+cy+j);px(P.grass,X+cx-1,Y+cy-2)}break;
  case"hill":fill(P.grass,P.grassD,.7);for(let j=0;j<7;j++)px(j<2?P.hillD:P.hill,X+1+j,Y+14-j,14-j*2,1);px(P.hillD,X+8,Y+9,4,5);break;
  case"mount":fill(P.hill,P.hillD,.6);for(let j=0;j<12;j++){const w=Math.max(1,j);px(P.mountL,X+8-w,Y+3+j,w,1);px(P.mount,X+8,Y+3+j,w,1)}px(P.white,X+7,Y+3,2,2);break}}
function drawBase(){for(let y=0;y<H;y++)for(let x=0;x<W;x++)tile(x,y)}
function redraw(x,y){tile(x,y);for(const[dx,dy]of D4)if(map[y+dy]&&map[y+dy][x+dx])tile(x+dx,y+dy)}
function hutAt(X,Y,team,s=1){const r=(c,x,y,w,h)=>{ctx.fillStyle=c;ctx.fillRect(X+x*s,Y+y*s,w*s,h*s)};
 r("rgba(0,0,0,.2)",2,13,12,2);r(P.clayD,3,8,10,6);r(P.clay,3,8,8,6);r(P.ink,7,10,2,4);for(let j=0;j<6;j++)r(j%2?P.thatchD:P.thatch,8-j-1,2+j,2*j+2,1);
 if(team){r(P.ink,13,1,1,7);r(P[team],14,1,3,2)}}

// Foyer : grand sanctuaire au toit conique, bannières, braseros
function drawFoyer(X,Y,tm,t,lvl){const r=(c,x,y,w,h)=>{ctx.fillStyle=c;ctx.fillRect(X+x,Y+y,w,h)},fl=.5+.5*Math.sin(t/90)*Math.sin(t/37),col=P[tm];
 const hg=ctx.createRadialGradient(X+16,Y+18,2,X+16,Y+18,40+lvl*4);hg.addColorStop(0,"rgba(240,138,60,"+(.22+.08*fl)+")");hg.addColorStop(1,"rgba(240,138,60,0)");ctx.fillStyle=hg;ctx.fillRect(X-30,Y-30,92,84);
 // socle de terre battue en deux marches
 ctx.fillStyle="rgba(0,0,0,.3)";ctx.beginPath();ctx.ellipse(X+16,Y+29,25,6,0,0,7);ctx.fill();
 ctx.fillStyle=P.clayD;ctx.beginPath();ctx.ellipse(X+16,Y+26,23,6,0,0,7);ctx.fill();ctx.fillStyle=P.clay;ctx.beginPath();ctx.ellipse(X+16,Y+24,19,4.5,0,0,7);ctx.fill();
 // palissade de pieux taillés sur les côtés
 for(const x of [-9,-5,33,37]){r(P.trunk,x,6,3,18);r(P.thatchD,x+1,4,1,2);r(P.ink,x+2,7,1,17)}
 // mur rond en banco, frise en zigzag
 r(P.clayD,1,4,30,20);r(P.clay,1,4,25,20);r("#e6c08a",3,4,4,20);
 for(let i=0;i<14;i++)r(i%2?P.ink:P.ochre,2+i*2,10+(i%2),2,1);for(let i=0;i<7;i++)r(P.white,3+i*4,17,1,1);
 for(let k=0;k<lvl;k++)r(P.gold,1,5+k*2,30,1);
 // porte en arche, lueur du feu sacré
 r(P.ink,11,11,10,13);r(P.ink,12,10,8,1);r("rgba(240,138,60,"+(.55+.35*fl)+")",13,13,6,11);r("rgba(242,210,122,"+(.4+.4*fl)+")",14,18,4,6);
 // toit conique en couches de chaume
 for(let j=0;j<32;j++){const w=Math.round(4+j*1.2);r(Math.floor(j/4)%2?P.thatchD:P.thatch,16-Math.round(w/2),-26+j,w,1)}
 for(let i=0;i<14;i++)r(P.thatchD,-5+i*3,6,2,2+(i%3===0?2:i%2));
 r(P.ink,15,-30,2,5);r(P.gold,13,-34,6,4);r(P.white,15,-33,2,1);r(col,14,-27,4,2);
 // bannières de l'équipe
 for(const sd of [-1,1]){const px=sd<0?-12:43;r(P.ink,px,-16,1,42);r(P.gold,px-1,-18,3,2);
  for(let i=0;i<8;i++){const xx=px+(sd<0?-8+i:1+i),w=Math.round(Math.sin(t/170+i*.8)*1.2);r(col,xx,-15+w,1,11);r(P.gold,xx,-15+w+8,1,1)}}
 // braseros
 for(const bx of [-3,30]){r(P.ink,bx,25,6,4);r(P.mount,bx+1,25,4,2);
  const h1=4+Math.round(fl*3),h2=3+Math.round((1-fl)*3);r("#d4553a",bx+1,25-h1,4,h1);r("#f08a3c",bx+2,25-h1-1,2,h1);r("#f2d27a",bx+2,25-h2+1,2,h2-1);
  if(Math.random()<.04)parts.push({x:X-ox_+bx+3,y:Y-oy_+18,vx:(Math.random()-.5)*.4,vy:-.8,life:.9,c:"#f2d27a"})}}
let ox_=0,oy_=0;
// Chute du Foyer : il tremble, s'enfonce dans la poussière et brûle, puis il reste des décombres
const CHUTE=1900;
function drawChute(X,Y,tm,e,lvl){const k=Math.min(1,e/1500),d=Math.round(k*k*30),sx=e<1300?Math.round((Math.random()-.5)*3*(1-k)):0;shake(e<900);
 ctx.save();ctx.beginPath();ctx.rect(X-40,Y-60,112,88);ctx.clip();ctx.translate(sx,d);drawFoyer(X,Y,tm,e,lvl);ctx.restore();
 ctx.fillStyle="rgba(20,14,20,"+(.6*k)+")";ctx.fillRect(X+4,Y+14,24,12);ctx.fillStyle=P.clayD;if(k>.6){ctx.fillRect(X+6,Y+18,6,4);ctx.fillRect(X+18,Y+20,8,3)}
 const R=Math.random;
 if(R()<.9)parts.push({x:X-ox_+2+R()*28,y:Y-oy_+24,vx:(R()-.5)*2.4,vy:-R()*1.4,life:1,c:R()<.5?"#b8a48e":"#8a7356"});
 if(e>250&&R()<.8)parts.push({x:X-ox_+6+R()*20,y:Y-oy_+4+d*.5,vx:(R()-.5)*.8,vy:-1.2-R()*2,life:.9,c:R()<.4?"#f2c14e":R()<.6?"#f08a3c":"#c8322b"});
 if(e>700&&R()<.5)parts.push({x:X-ox_+8+R()*16,y:Y-oy_+10,vx:(R()-.5)*.5,vy:-.9,life:1,c:"#5a5560"})}

// Soldats : sprite propre par équipe ; une image img/soldat_af.png ou img/soldat_ak.png le remplace si elle existe
// Mettre IMG_SOLDATS=true après avoir déposé img/soldat_af.png et img/soldat_ak.png (voir docs/IMAGES.md)
const IMG_SOLDATS=true;
const SOLD_IMG={},SOLD_C={};if(IMG_SOLDATS)for(const t0 of ["af","ak","jn","bl"]){const im=new Image();im.onload=()=>{SOLD_IMG[t0]=im;for(const k in SOLD_C)delete SOLD_C[k]};im.src=`img/soldat_${t0}.png`}
// Animations PixelLab des soldats : 3 rangées (repos, marche, attaque) × 8 images de 37×31, pied à x=12.5
const SA={fw:37,fh:31,foot:12.5},SOLD_AN={},DYING=[];
for(const t0 of ["af","ak","jn","bl"]){const im=new Image();im.onload=()=>{const R=[];for(let r=0;r<3;r++){R.push([]);for(let i=0;i<8;i++){const c=document.createElement("canvas");c.width=SA.fw;c.height=SA.fh;c.getContext("2d").drawImage(im,i*SA.fw,r*SA.fh,SA.fw,SA.fh,0,0,SA.fw,SA.fh);c.footX=SA.foot;c.bottom=SA.fh;c.ok=true;R[r].push(c)}}SOLD_AN[t0]=R};im.src=`img/soldat_${t0}_anim.png`}
function soldierFrame(u,t,sx){const R=SOLD_AN[u.team];if(!R)return null;const k0=u.walking?"m":u.pose==="prep"?"p":u.pose==="frappe"?"f":"r";
 if(u.sK!==k0){u.sK=k0;u.sT=t}const e=t-u.sT,j=sx>0?0:1;
 if(k0==="m")return R[1][Math.floor((t+j*190)/95)%8];if(k0==="p")return R[2][Math.min(3,Math.floor(e/75))];if(k0==="f")return R[2][4+Math.min(3,Math.floor(e/90))];
 return R[0][Math.floor((t+u.id*170+j*400)/150)%8]}
function soldierSprite(team,flip,flash){const key0=team+(flip?"l":"r")+(flash?"f":"");if(SOLD_C[key0])return SOLD_C[key0];
 const c=document.createElement("canvas");let g;
 if(SOLD_IMG[team]){const im=SOLD_IMG[team],h=30,w=Math.round(im.width*h/im.height);c.width=w;c.height=h;g=c.getContext("2d");g.imageSmoothingEnabled=false;g.drawImage(im,0,0,w,h)}
 else{c.width=20;c.height=28;g=c.getContext("2d");const r=(col,x,y,w=1,h=1)=>{g.fillStyle=col;g.fillRect(x,y,w,h)},col=team==="af"?"#3d8ee0":"#d4553a",cd=team==="af"?"#1f5a9e":"#8e3524",cl=team==="af"?"#8cc4ff":"#ff9b80",sk="#8a5232",skd="#5e3620";
  r(P.trunk,15,3,1,24);r(P.mountL,14,2,3,1);r(P.mountL,15,0,1,3);r("#f6ebdc",15,1,1,1);
  r(skd,7,20,2,6);r(sk,11,20,2,6);r(P.ink,6,26,3,1);r(P.ink,11,26,3,1);
  r(col,6,12,8,9);r(cd,6,12,2,9);r(cl,12,12,1,8);r(P.clayD,6,16,8,1);r(P.gold,9,16,2,1);r("#f2d27a",6,20,8,1);
  r(sk,14,13,2,3);r(sk,15,12,1,1);
  r(sk,7,5,6,7);r(skd,7,10,6,2);r(skd,7,5,1,6);r(P.ink,11,7,1,1);r("#f6ebdc",12,9,1,1);
  r(col,6,3,8,3);r(cd,6,5,8,1);r(cd,5,4,1,3);r(cl,8,3,3,1);
  r(P.gold,2,12,6,9);r(cd,3,13,4,7);r(col,3,14,3,5);r(P.gold,4,16,2,1);
  // contour sombre automatique
  const id=g.getImageData(0,0,20,28),d=id.data,op=(x,y)=>x>=0&&y>=0&&x<20&&y<28&&d[(y*20+x)*4+3]>0,out=[];
  for(let y=0;y<28;y++)for(let x=0;x<20;x++)if(!op(x,y)&&(op(x+1,y)||op(x-1,y)||op(x,y+1)||op(x,y-1)))out.push([x,y]);g.fillStyle="#0d0907";for(const[x,y]of out)g.fillRect(x,y,1,1)}
 if(flash){g.globalCompositeOperation="source-atop";g.fillStyle="rgba(255,255,255,.7)";g.fillRect(0,0,c.width,c.height)}
 let res=c;if(flip){const f=document.createElement("canvas");f.width=c.width;f.height=c.height;const fg=f.getContext("2d");fg.translate(c.width,0);fg.scale(-1,1);fg.drawImage(c,0,0);res=f}
 SOLD_C[key0]=res;return res}
// ---------- caméra & entrées ----------
// place prise par l'interface au-dessus de la carte (en pixels du monde) : la caméra peut dépasser le bord d'autant
function uiPad(){const p={t:0,b:0,l:0,r:0};const R=cv.getBoundingClientRect();if(!R.width)return p;const k=LW/R.width/zoom;
 const h=document.querySelector("#partie .haut");if(h){const r=h.getBoundingClientRect();if(r.height)p.t=Math.max(0,r.bottom-R.top)}
 if(ECO()&&ECO().consigne){const r=$("conseil").getBoundingClientRect();if(r.height&&r.bottom-R.top<R.height*.4)p.t=Math.max(p.t,r.bottom-R.top)}
 for(const id of ["roster","bas"]){const e=$(id);if(!e||e.hidden)continue;const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;
  if(r.width>=R.width*.6)p.b=Math.max(p.b,R.bottom-r.top);else if(r.left>R.left+R.width/2)p.r=Math.max(p.r,R.right-r.left);else if(r.height>=R.height*.6)p.l=Math.max(p.l,r.right-R.left);else p.b=Math.max(p.b,R.bottom-r.top)}
 const mi=document.querySelector("#partie .mini");if(mi){const r=mi.getBoundingClientRect();if(r.width&&r.left>R.left+R.width/2){p.mr=R.right-r.left;p.mt=Math.max(0,r.bottom-R.top)}}
 for(const q in p)p[q]=Math.min(p[q]*k,(q==="t"||q==="b"||q==="mt"?BVH:BVW)*T/zoom*.45);return p}
function clampAxe(v,vue,monde,a,b){const lib=vue-a-b;if(lib>=monde)return(monde-vue)/2+(b-a)/2;return Math.max(-a,Math.min(monde-vue+b,v))}
// la mini-carte ne réduit pas la zone visée, mais on peut faire défiler le coin qu'elle cache
function clampCam(){const vw=(BVW/zoom)*T,vh=(BVH/zoom)*T,p=uiPad();cam.x=clampAxe(cam.x,vw,W*T,p.l,Math.max(p.r,p.mr||0));const lo=clampAxe(-1e9,vh,H*T,Math.max(p.t,p.mt||0),p.b),hi=clampAxe(1e9,vh,H*T,Math.max(p.t,p.mt||0),p.b);cam.y=Math.max(lo-CIEL,Math.min(hi,cam.y))}
// pendant un grand pouvoir, la caméra monte pour montrer le ciel, même au bord de la carte ; elle redescend ensuite doucement
let CIEL=0,cielOn=false;
function panCiel(x,y,sous){const vh=(BVH/zoom)*T,p=uiPad(),pied=y*T+28,v=visee(x,y),lo=clampAxe(-1e9,vh,H*T,Math.max(p.t,p.mt||0),p.b);
 const cy=Math.min(v.y,Math.max(pied-140-p.t,pied+36+sous+p.b-vh));CIEL=Math.max(0,lo-cy);cielOn=true;$("partie").classList.add("ciel");camGoal={x:v.x,y:cy}}
function visee(x,y){const vw=(BVW/zoom)*T,vh=(BVH/zoom)*T,p=uiPad();return{x:x*T+16-(p.l+(vw-p.l-p.r)/2),y:y*T+16-(p.t+(vh-p.t-p.b)/2)}}
function centerOn(x,y){const v=visee(x,y);cam.x=v.x;cam.y=v.y;clampCam();camGoal=null}
function panTo(x,y){camGoal=visee(x,y)}
let drag=null,hover=null,escorte=true,VISE=null;
const toTile=e=>{const r=cv.getBoundingClientRect(),k=LW/r.width/zoom;return[Math.floor(((e.clientX-r.left)*k+cam.x)/T),Math.floor(((e.clientY-r.top)*k+cam.y)/T)]};
cv.addEventListener("pointerdown",e=>{let du=null;if(G&&!locked()&&!mode){const[tx,ty]=toTile(e);du=G.units.find(u=>u.team===ME&&!u.oubli&&!u.acted&&u.x===tx&&u.y===ty)||null}
 drag={x:e.clientX,y:e.clientY,cx:cam.x,cy:cam.y,moved:false,unit:du,fige:!!(ECO()&&ECO().cible)};cv.setPointerCapture(e.pointerId)});
cv.addEventListener("pointermove",e=>{hover=toTile(e);if(e.pointerType==="mouse"&&hover&&(!infoCase||infoCase[0]!==hover[0]||infoCase[1]!==hover[1])&&G&&!drag){infoCase=hover;majConseil()}if(!drag||drag.fige)return;const r=cv.getBoundingClientRect(),k=LW/r.width/zoom;const dx=(e.clientX-drag.x)*k,dy=(e.clientY-drag.y)*k;
 if(Math.abs(dx)+Math.abs(dy)>5&&!drag.moved){drag.moved=true;if(drag.unit&&sel!==drag.unit)select(drag.unit)}if(drag.moved&&drag.unit)return;if(drag.moved){camGoal=null;cam.x=drag.cx-dx;cam.y=drag.cy-dy;clampCam()}});
cv.addEventListener("pointerup",e=>{const d=drag;drag=null;if(!d)return;const[tx,ty]=toTile(e);
 const doigt=e.pointerType!=="mouse";if(doigt)hover=null;
 if(!d.moved)onTile(tx,ty,doigt);else if(d.unit&&sel===d.unit&&!(tx===d.unit.x&&ty===d.unit.y)&&!locked()){const hit=(sel.reach&&sel.reach.dest.has(key(tx,ty)))||farOk(sel,tx,ty)||targetsFrom(sel,sel.x,sel.y,true).some(q=>q.x===tx&&q.y===ty);if(hit)onTile(tx,ty,doigt);else S_("select")}});
cv.addEventListener("pointerleave",e=>{hover=null;if(e.pointerType==="mouse"&&infoCase){infoCase=null;if(G)majConseil()}});
mini.addEventListener("click",e=>{const r=mini.getBoundingClientRect();centerOn((e.clientX-r.left)/r.width*W-.5,(e.clientY-r.top)/r.height*H-.5)});
function setZoom(z,fx0,fy0){const cx=cam.x+(fx0??BVW*T/zoom/2),cy=cam.y+(fy0??BVH*T/zoom/2),rx=(fx0??BVW*T/zoom/2)/(BVW*T/zoom),ry=(fy0??BVH*T/zoom/2)/(BVH*T/zoom);
 zoom=z;cam.x=cx-rx*BVW*T/zoom;cam.y=cy-ry*BVH*T/zoom;clampCam();camGoal=null}
function stepZoom(d,fx0,fy0){let i=ZOOMS.indexOf(zoom);if(i<0)i=zoom<1?(d>0?0:1):1;const j=Math.max(0,Math.min(ZOOMS.length-1,i+d));if(ZOOMS[j]!==zoom)setZoom(ZOOMS[j],fx0,fy0)}
$("zin").addEventListener("click",()=>stepZoom(1));$("zout").addEventListener("click",()=>stepZoom(-1));
cv.addEventListener("wheel",e=>{e.preventDefault();const r=cv.getBoundingClientRect(),k=LW/r.width/zoom;stepZoom(e.deltaY<0?1:-1,(e.clientX-r.left)*k,(e.clientY-r.top)*k)},{passive:false});
const pts=new Map();let pinch=null;
cv.addEventListener("pointerdown",e=>{pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size===2){const[a,c]=[...pts.values()];pinch=Math.hypot(a[0]-c[0],a[1]-c[1]);drag=null}});
cv.addEventListener("pointermove",e=>{if(!pts.has(e.pointerId))return;pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size===2&&pinch){const[a,c]=[...pts.values()],d=Math.hypot(a[0]-c[0],a[1]-c[1]);if(d>pinch*1.25){stepZoom(1);pinch=d}else if(d<pinch/1.25){stepZoom(-1);pinch=d}}});
["pointerup","pointercancel","pointerleave"].forEach(ev=>cv.addEventListener(ev,e=>{pts.delete(e.pointerId);if(pts.size<2)pinch=null}));
const S_=(f,...a)=>{if(window.SFX&&SFX[f])try{SFX[f](...a)}catch(e){}};

// ---------- règles : déplacement, cibles ----------
function reachOf(u){const dep=depOf(u),best=new Map([[key(u.x,u.y),dep]]),prev=new Map(),q=[[u.x,u.y,dep]];const occ=new Map(live().map(v=>[key(v.x,v.y),v]));
 while(q.length){let bi=0;for(let i=1;i<q.length;i++)if(q[i][2]>q[bi][2])bi=i;const[x,y,r]=q.splice(bi,1)[0];if(r<0||!dep||best.get(key(x,y))>r)continue;
  for(const[dx,dy]of D4){const X=x+dx,Y=y+dy,k=key(X,Y);if(bloqueU(u,X,Y))continue;const o=occ.get(k);if(o&&!allie(o.team,u.team)&&u.k!=="esu")continue;
   const nr=arreteSur(u,X,Y)?0:r-coutCase(u,X,Y);if(nr<0)continue;if(!best.has(k)||best.get(k)<nr){best.set(k,nr);prev.set(k,key(x,y));q.push([X,Y,nr])}}}
 const dest=new Set();for(const k of best.keys())if(k!==key(u.x,u.y)&&!occ.has(k))dest.add(k);return{dest,prev}}
function pathTo(u,R,tx,ty){const p=[];let k=key(tx,ty);while(k&&k!==key(u.x,u.y)){p.unshift(k.split(",").map(Number));k=R.prev.get(k)}p.unshift([u.x,u.y]);return p}
function targetsFrom(u,x,y,forPlayer){const r=rangeOf(u,x,y),out=[];
 for(const v of live())if(!allie(v.team,u.team)&&Math.abs(v.x-x)+Math.abs(v.y-y)<=r&&(forPlayer?seen(v):vuPar(v,u.team)))out.push({v,x:v.x,y:v.y});
 for(const tm of rivaux(u.team)){const f=G.teams[tm].foyer;if(f.str>0&&Math.abs(f.x-x)+Math.abs(f.y-y)<=r)out.push({foyer:tm,x:f.x,y:f.y})}return out}
function dmgCalc(a,d,noForest){let n=atqOf(a);if(a.k==="yaa"&&map[a.y][a.x].t==="forest")n+=1;if(a.k==="ochosi"&&d.k&&HEROES[d.k].creature)n+=1;if(!noForest&&d.k==="sasabonsam"&&map[d.y][d.x].t==="forest")n-=1;if(a.k==="sekhmet"&&d.pv<d.max)n+=1;if(a.k==="seth"&&(d.shield||d.cloue||d.toile||d.buf.some(q=>q.dep<0)))n+=1;if(d.k==="oshun"&&!d.charme)n-=1;if(d.k==="gu"&&rangeOf(a)>1)n-=1;if(RULES.sanct&&d.team){const a=altarAt(d.x,d.y);if(a&&a.team===d.team)n-=1}return Math.max(1,n)}
const brule=u=>u.buf.some(q=>q.feu); // forgé par Ogun : ses coups laissent une brûlure
function riposteOf(d,vu){return 1+(d.k==="heviosso"?1:0)+(live().some(y=>(!vu||seen(y))&&y.k==="yemoja"&&y.team===d.team&&y!==d&&cheb(y,d)<=1)?1:0)}
const soldierCost=t=>RULES.soldat-(live().some(u=>u.k==="ogun"&&u.team===t)?1:0);
const invokeCost=t=>[10,14,18,22][G.teams[t].nInv-1]||99;
function canFound(u){if(u.k||u.acted||G.teams[u.team].off<6)return false;const t=map[u.y][u.x].t;if(t==="river"||t==="gue"||altarAt(u.x,u.y))return false;
 return!villages.some(v=>cheb(v,u)<=2)&&!CAMPS().some(t2=>cheb(G.teams[t2].foyer,u)<=2)}

// ---------- effets sur l'état ----------
const incOf=t=>RULES.foyerInc+G.teams[t].foyer.lvl+RULES.village*villages.filter(v=>v.team===t).length+(diffDe(t)==="difficile"?2:0),ferOf=t=>altars.filter(a=>a.team===t).reduce((s0,a)=>s0+a.v,0)+(RULES.villFer&&villages.filter(v=>v.team===t).length>=RULES.villFer?1:0);
function addFer(t,n){if(!n||G.over)return;G.teams[t].fer+=n;if(t===ME)setTimeout(checkGoal,0);if(MULTI()){if(ferEq(t)>=WIN)gameOver(t,`${cap(nomCote(t))} ${G.eq?"atteignent":"atteint"} ${WIN} Ferveur : ${G.eq?"leur":"son"} récit l'emporte.`);return}if(G.teams[t].fer>=WIN)gameOver(t,t===ME?`Ta Ferveur atteint ${WIN} : ton récit l'emporte.`:`La Ferveur adverse atteint ${WIN} : le récit adverse l'emporte.`)}
// ---------- objectifs de mission ----------
function goalState(){const g=G&&G.opts&&G.opts.goal;if(!g)return null;const na=altars.filter(a=>a.team==="af").length;
 if(g.type==="autels")return{txt:`Tiens ${g.n} autels à la fin d'un tour`,prog:`${na}/${g.n}`,done:false};
 if(g.type==="appel"){const inv=!G.teams.af.roster.includes(g.k);return{txt:`Invoque ${HEROES[g.k].name} et atteins ${g.fer} Ferveur`,prog:`${inv?"invoquée ✓":"à invoquer"} · ${G.teams.af.fer}/${g.fer}`,done:inv&&G.teams.af.fer>=g.fer}}
 if(g.type==="kills")return{txt:`Vaincs ${g.n} Légendes adverses`,prog:`${G.kills.af}/${g.n}`,done:G.kills.af>=g.n};
 if(g.type==="tenir")return{txt:`Garde ton Foyer et ${g.n} autels jusqu'à la fin du tour ${g.turn}`,prog:`autels ${na}/${g.n}`,done:false};
 if(g.type==="rejoindre")return{txt:g.txt||`Amène ${HEROES[g.k].name} sur l'autel le plus loin de ton Foyer`,prog:`tour ${G.turn}/${MAXT}`,done:G.units.some(u=>u.team==="af"&&u.k===g.k&&!u.oubli&&u.x===butLoin().x&&u.y===butLoin().y)};
 if(g.type==="collecte"){const n=(G.coll||[]).length;return{txt:g.txt||`Fais prendre ${g.n} autels différents par tes unités`,prog:`${n}/${g.n} ${g.mots||"morceaux"}`,done:n>=g.n}}
 if(g.type==="foyer"){const f=G.teams.ak.foyer;return{txt:"Fais tomber le Foyer adverse",prog:`solidité ${f.str}/${f.max}`,done:f.str<=0}}
 if(g.type==="course"){const n=ombreTours();return{txt:`Amène ${HEROES[g.k].name} au chevet du malade avant l'ombre d'Owuo`,prog:`l'ombre arrive dans ${n} tour${n>1?"s":""}`,done:G.units.some(u=>u.team==="af"&&u.k===g.k&&!u.oubli&&u.x===G.but[0]&&u.y===G.but[1])}}
 if(g.type==="porter"){const u=G.units.find(porteur);return{txt:PORTE().txt,prog:!u?"à aller chercher":u.team==="af"?`porté par ${u.k?name(u):"un soldat"}`:"volé ! Rattrape-le",done:!!u&&u.team==="af"&&u.x===G.but[0]&&u.y===G.but[1]}}
 if(g.type==="proteger"){const u=G.units.find(u=>u.team==="af"&&u.k===g.k);return{txt:`Garde ${HEROES[g.k].name} en vie jusqu'à la fin du tour ${g.turn}`,prog:u?`${u.pv}/${u.max} PV`:"",done:false}}
 if(g.type==="avance"){const d=G.teams.af.fer-G.teams.ak.fer;return{txt:`Aie ${g.n} Ferveur de plus que l'adversaire à la fin du tour ${g.turn}`,prog:`${d>0?"+":""}${d}/+${g.n}`,done:false}}
 if(g.type==="parcours"){const n=G.pas||0;return{txt:`Conduis ${HEROES[g.k].name} aux ${g.n} coins du monde, dans l'ordre`,prog:`${n}/${g.n}`,done:n>=g.n}}
 if(g.type==="forge"){const n=G.feux||0;return{txt:`Tiens la forge (l'autel du milieu) à la fin de ${g.n} de tes tours`,prog:`${n}/${g.n} lames`,done:n>=g.n}}
 if(g.type==="affaiblir"){const v=chef(),ch=intouchable(v),n=HEROES[g.k].name;
  return{txt:g.foyer?`Fais tomber le Foyer adverse, puis vaincs ${n}`:`Tiens ${g.n} autels pour affaiblir ${n}, puis vaincs-le`,prog:ch?(g.foyer?`Foyer ${G.teams.ak.foyer.str}/${G.teams.ak.foyer.max}`:`autels ${na}/${g.n}`):v?`${n} vulnérable : ${v.pv}/${v.max} PV`:"",done:!!G.chefKO}}
 return null}
// mission « rejoindre » : l'autel le plus loin de ton Foyer
const butLoin=()=>{const f=G.teams.af.foyer;return altars.reduce((b,a)=>man(a,f)>man(b,f)?a:b)};
const chuteGagne=()=>RULES.chute&&(!G.opts.mission||!!G.opts.goal&&G.opts.goal.type==="foyer");
// lieu à atteindre des missions « rejoindre », « course » et « porter »
const lieu=()=>{const g=G&&G.opts&&G.opts.goal;if(!g)return null;if(g.type==="course"&&G.but)return{x:G.but[0],y:G.but[1],nom:g.lieu,vers:g.vers};if(g.type==="rejoindre"){const a=butLoin();return{x:a.x,y:a.y,nom:g.lieu||"coffre d'Osiris",vers:g.vers||"Va vers le coffre d'Osiris"}}if(g.type==="parcours"){const a=etape();return a?{x:a.x,y:a.y,nom:g.lieux[G.pas||0],vers:"Va vers « "+g.lieux[G.pas||0]+" »"}:null}if(g.type==="forge"){const a=forge();return a?{x:a.x,y:a.y,nom:"forge",vers:"Tiens la forge"}:null}return g.type==="porter"&&G.but?{x:G.but[0],y:G.but[1],nom:PORTE().but,vers:PORTE().vers}:null};
// ce que l'on porte : textes et dessin selon la mission
const OBJETS={tabouret:{nom:"Tabouret d'or",le:"le Tabouret d'or",but:"cachette",vers:"Porte le Tabouret à la cachette",txt:"Porte le Tabouret d'or jusqu'à la cachette, dans la forêt",vol:"Un soldat du gouverneur s'empare du Tabouret d'or ! Rattrape-le.",perdu:"Les soldats ont rapporté le Tabouret au gouverneur. Ce n'est pas ainsi que l'histoire s'est passée : réessaie.",des:(x,y,t,k)=>dessinTab(x,y,t,k)},
 wututu:{nom:"Wututu",le:"l'oiseau Wututu",but:"grand feu",vers:"Conduis Wututu au grand feu",txt:"Conduis l'oiseau Wututu jusqu'au grand feu",vol:"L'oiseau Wututu est attrapé par l'adversaire ! Délivre-le.",perdu:"Wututu n'a pas pu porter le conseil de Legba. Ce n'est pas ainsi qu'on raconte l'histoire : réessaie.",des:(x,y,t,k)=>dessinOiseau(x,y,t,k)},
 miroir:{nom:"miroir de Mami Wata",le:"le miroir de Mami Wata",but:"lagune",vers:"Rapporte le miroir à la lagune",txt:"Rapporte le miroir de Mami Wata à la lagune avant que l'eau monte",vol:"Un pillard s'empare du miroir ! Rattrape-le.",perdu:"Les pillards se sont enfuis avec le miroir. Ce n'est pas ainsi qu'on raconte l'histoire : réessaie.",des:(x,y,t,k)=>dessinMiroirM(x,y,t,k)}},
 PORTE=()=>OBJETS[G&&G.opts.goal&&G.opts.goal.objet||"tabouret"];
// mission « parcours » : des étapes à visiter dans l'ordre ; mission « forge » : un autel à tenir plusieurs tours
const etape=()=>{const g=G&&G.opts&&G.opts.goal,e=G&&G.etapes;return g&&g.type==="parcours"&&e&&(G.pas||0)<e.length?altars[e[G.pas||0]]:null},forge=()=>G&&G.forge!=null&&G.opts.goal&&G.opts.goal.type==="forge"?altars[G.forge]:null;
// mission « porter » : le Tabouret passe à l'unité qui s'arrête dessus et tombe avec elle ; le porteur perd 1 déplacement
const porteur=u=>!!(u&&G&&G.tab&&G.tab.by===u.id);
function poserMission(){const g=G.opts.goal;if(!g)return;const A=G.teams.af.foyer,B=G.teams.ak.foyer;
 if(g.type==="parcours"){const L=[];let p=A;while(L.length<g.n){const d=distMap(p.x,p.y);let b=-1;altars.forEach((a,i)=>{if(!L.includes(i)&&d[a.y][a.x]>=(L.length?5:3)&&(b<0||d[a.y][a.x]<d[altars[b].y][altars[b].x]))b=i});if(b<0)break;L.push(b);p=altars[b]}G.etapes=L;G.pas=0;g.n=L.length}
 if(g.type==="forge"){const dA=distMap(A.x,A.y),dB=distMap(B.x,B.y);let b=0;const e=a=>Math.abs(dA[a.y][a.x]-dB[a.y][a.x])*3+dA[a.y][a.x]-(a.v>1?4:0);altars.forEach((a,i)=>{if(e(a)<e(altars[b]))b=i});G.forge=b;G.feux=0}
 if(g.type==="porter"){const bord=(x,y)=>D4.some(([q,w])=>inB(x+q,y+w)&&["water","deep","river"].includes(map[y+w][x+q].t)),bon=g.objet==="wututu"?(x,y)=>map[y][x].t==="hill":g.objet==="miroir"?(x,y)=>["grass","sav","sand"].includes(map[y][x].t)&&bord(x,y):(x,y)=>map[y][x].t==="forest";const dA=distMap(A.x,A.y),dB=distMap(B.x,B.y);let b=null,bs=99;for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(bon(x,y)&&dB[y][x]>=8&&!altarAt(x,y)&&Math.abs(dA[y][x]-20)<bs){bs=Math.abs(dA[y][x]-20);b=[x,y]}
  G.but=b||[butLoin().x,butLoin().y];const p=freeNear(A.x,A.y);G.tab={x:p[0],y:p[1],by:null}}
 if(g.type==="course"){const dA=distMap(A.x,A.y),but=altars.reduce((b,a)=>Math.abs(dA[a.y][a.x]-20)<Math.abs(dA[b.y][b.x]-20)?a:b),d=distMap(but.x,but.y),N=Math.ceil(dA[but.y][but.x]/3.2)+1;G.but=[but.x,but.y];let b=null;for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(d[y][x]<99&&cheb({x,y},A)>=3&&map[y][x].t!=="river"&&(!b||d[y][x]>b[2]))b=[x,y,d[y][x]];
  const ch=[[b[0],b[1]],...chemin({x:b[0],y:b[1]},but.x,but.y)];G.ombre={ch,p:0,pas:(ch.length-1)/N}}}
const ombreTours=()=>G.ombre?Math.max(1,Math.ceil((G.ombre.ch.length-1-G.ombre.p)/G.ombre.pas-.001)):0;
// l'ombre avance à la fin du tour adverse ; une unité sur son chemin la retient un tour, contre 3 PV
function ombreAvance(){const o=G.ombre;if(!o||G.over)return;const fin=o.ch.length-1;let p1=Math.min(fin,o.p+o.pas);
 for(let i=Math.floor(o.p+1e-6)+1;i<=Math.floor(p1+1e-6);i++){const u=live().find(u=>u.team==="af"&&u.x===o.ch[i][0]&&u.y===o.ch[i][1]);if(u){log(`${name(u)} retient l'ombre d'Owuo ce tour-ci, mais perd 3 PV.`,"ia");floatAt(u.x,u.y,"Retenue !","#c9a0ff",200);o.p=Math.max(o.p,i-1);u.dmg=performance.now();u.dmgV=3;hurt(u,3,"ak");return}}
 o.p=p1;if(p1>=fin-1e-6)gameOver("ak","L'ombre d'Owuo est arrivée la première au chevet du malade. Réessaie : la retenir, c'est gagner un tour.")}
function prendreTab(u){const t=G.tab;if(!t||t.by||u.x!==t.x||u.y!==t.y)return;t.by=u.id;t.pris=[t.x,t.y];log(u.team==="af"?`${name(u)} porte ${PORTE().le} (−1 déplacement).`:PORTE().vol,u.team==="af"?"ok":"ia");if(tileSeen(u.x,u.y))floatAt(u.x,u.y,PORTE().nom,P.gold,200);S_("autel",u.team==="af")}
// « parcours » : l'étape est franchie dès que la bonne Légende s'y arrête
function passerEtape(u){const g=G.opts.goal,a=etape();if(!a||u.team!=="af"||u.k!==g.k||u.x!==a.x||u.y!==a.y)return;const n=g.lieux[G.pas];G.pas=(G.pas||0)+1;floatAt(a.x,a.y,cap(n)+" ✓",P.gold,150);S_("autel",true);log(`${name(u)} façonne « ${n} » (${G.pas}/${g.n}).`,"ok");const q=etape();if(q)setTimeout(()=>{if(G&&!G.over)panTo(q.x,q.y)},700)}
// « crue » : l'eau gagne les cases basses, qui deviennent des gués (jamais un autel, un village ou un Foyer)
function monterEau(){const L=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++){if(!["grass","sav","sand","forest"].includes(map[y][x].t)||altarAt(x,y)||villages.some(v=>v.x===x&&v.y===y)||CAMPS().some(c=>cheb(G.teams[c].foyer,{x,y})<=1)||G.but&&G.but[0]===x&&G.but[1]===y)continue;if(D4.some(([a,b])=>inB(x+a,y+b)&&eau(map[y+b][x+a].t)))L.push([x,y])}
 G.inonde=(G.inonde||[]).concat(L);for(const[x,y]of L)map[y][x].t="gue";dcache.clear();drawBase();if(L.length){log("L'eau monte : les cases basses deviennent des gués.","ia");banner("L'eau monte",true,"Les cases basses se couvrent d'eau")}}
// l'oiseau Wututu : brun-roux, queue relevée, il sautille
function dessinOiseau(cx,by,t,k=1){const h=Math.abs(Math.sin(t/260))*2,R=(c,x,y,w,q)=>{ctx.fillStyle=c;ctx.fillRect(Math.round(cx+x*k),Math.round(by-h+y*k),Math.max(1,Math.round(w*k)),Math.max(1,Math.round(q*k)))};
 const g=ctx.createRadialGradient(cx,by-7,1,cx,by-7,15*k);g.addColorStop(0,"rgba(255,226,150,.5)");g.addColorStop(1,"rgba(255,226,150,0)");ctx.fillStyle=g;ctx.fillRect(cx-16,by-22,32,30);
 R("#1c100a",-10,-13,5,8);R("#1c100a",-7,-11,13,9);R("#1c100a",1,-16,9,9);R("#1c100a",9,-13,4,4);
 R("#7a3a1c",-9,-12,3,6);R("#a5532a",-6,-10,11,7);R("#7a3a1c",-5,-9,8,3);R("#c06a34",-3,-8,5,1);R("#e8cfa0",1,-6,4,3);R("#8a4624",2,-15,7,7);R("#e8cfa0",5,-10,3,2);R("#f4e9d0",5,-14,2,2);R("#1c100a",6,-13,1,1);R("#e0a83a",9,-12,3,2);R("#c98a2a",-1,-2,1,3);R("#c98a2a",2,-2,1,3)}
function dessinMiroirM(cx,by,t,k=1){const im=window.FabulaVodun&&FabulaVodun.img.miroir;const g=ctx.createRadialGradient(cx,by-9,1,cx,by-9,17*k);g.addColorStop(0,"rgba(120,230,240,"+(.45+.15*Math.sin(t/260))+")");g.addColorStop(1,"rgba(120,230,240,0)");ctx.fillStyle=g;ctx.fillRect(cx-18,by-27,36,36);if(im&&(im.complete||im.width)&&im.width)ctx.drawImage(im,cx-9*k,by-23*k,18*k,25*k)}
function dessinFeu(cx,by,t){for(let i=0;i<7;i++){const f=(t/700+i/7)%1,w=9*(1-f);ctx.fillStyle=f<.35?"#ffe08a":f<.65?"#f08a3c":"rgba(120,110,110,"+(1-f)+")";ctx.fillRect(Math.round(cx-w/2+Math.sin(t/160+i*2)*3),Math.round(by-4-f*26),Math.ceil(w),4)}ctx.fillStyle="#3a2418";ctx.fillRect(cx-8,by-2,16,3)}
// mission « affaiblir » : le chef adverse ne perd pas de PV tant que la condition n'est pas remplie
const butAff=()=>{const g=G&&G.opts&&G.opts.goal;return g&&g.type==="affaiblir"?g:null};
const chef=()=>{const g=butAff();return g?G.units.find(u=>u.team==="ak"&&u.k===g.k&&!u.oubli):null};
function intouchable(v){const g=v&&butAff();if(!g||v.team!=="ak"||v.k!==g.k)return false;return g.foyer?G.teams.ak.foyer.str>0:altars.filter(a=>a.team==="af").length<g.n}
function checkGoal(endAf){const g=G&&G.opts&&G.opts.goal;if(!g||G.over)return;const st=goalState(),na=altars.filter(a=>a.team==="af").length;
 if(endAf&&g.type==="forge"&&forge().team==="af"){G.feux=(G.feux||0)+1;const f=forge();floatAt(f.x,f.y,`Lame ${G.feux}/${g.n}`,"#ffb45a",150);S_("pouvoir","ogun")}
 if(st.done||(g.type==="forge"&&G.feux>=g.n)||(endAf&&g.type==="autels"&&na>=g.n)||(endAf&&g.type==="tenir"&&G.turn>=g.turn&&na>=g.n&&G.teams.af.foyer.str>0)||(endAf&&g.type==="proteger"&&G.turn>=g.turn)||(endAf&&g.type==="avance"&&G.turn>=g.turn&&G.teams.af.fer-G.teams.ak.fer>=g.n))gameOver("af",G.opts.mission.outro);
 if(!G.over&&g.type==="porter"){const u=G.units.find(porteur),f=G.teams.ak.foyer;if(u&&u.team==="ak"&&cheb(u,f)<=1)gameOver("ak",PORTE().perdu)}}
const cap=t=>t[0].toUpperCase()+t.slice(1),pseudo=t=>G&&G.opts&&G.opts.noms&&G.opts.noms[t]||"",nomCamp=t=>pseudo(t)?`${pseudo(t)} (${NOMA[t]})`:"le joueur "+NOMA[t],nomCote=t=>G.eq?(ONL()?"":"les joueurs ")+CAMPS().filter(c=>allie(c,t)).map(c=>ONL()?nomCamp(c):NOMA[c]).join(" et "):nomCamp(t);
// une seule personne regarde cet écran (contre l'ordinateur, ou en ligne)
const SEUL=()=>ONL()||G.hum.length===1;
// classement : les cotés encore debout d'abord, puis Ferveur, puis autels, puis le dernier éliminé
function classement(){const na=t=>altars.filter(a=>allie(a.team,t)).length,deb=t=>CAMPS().some(c=>allie(c,t)&&!elim(c))?1:0,rg=t=>G.elim[t]||0;
 return CAMPS().slice().sort((a,c)=>deb(c)-deb(a)||(deb(a)?ferEq(c)-ferEq(a)||na(c)-na(a):rg(c)-rg(a)))}
// un Foyer tombe à 3 ou 4 joueurs : son camp quitte la partie, celui qui l'a fait tomber gagne de la Ferveur
function eliminer(t,by){const n=Object.keys(G.elim).length+1;G.elim[t]=n;for(const u of G.units.filter(u=>u.team===t&&!u.oubli))puff(u.x,u.y,[P[t],P.white,"#8a7356"]);G.units=G.units.filter(u=>u.team!==t);
 for(const a of altars)if(a.team===t)a.team=null;for(const v of villages)if(v.team===t)v.team=by;G.rival=G.siegeT=null;if(sel&&sel.team===t)sel=null;computeVis();
 log(`Le Foyer ${NOMA[t]} est tombé : ${nomCamp(t)} quitte la partie. +${RULES.prise} Ferveur pour ${nomCamp(by)}.`,allie(t,ME)?"ia":"ok");banner(`Le Foyer ${NOMA[t]} est tombé`,allie(t,ME),`+${RULES.prise} Ferveur pour ${nomCamp(by)}`);
 if(!rivaux(by).length){gameOver(by,`${cap(nomCote(by))} ${G.eq?"sont les derniers":"est le dernier"} debout.`,2600);return}
 addFer(by,RULES.prise);if(G.over||AUTO)return;
 if(!CAMPS().some(c=>!elim(c)&&G.hum.some(h=>allie(h,c)))){const w=classement()[0];gameOver(w,G.hum.length>1?"Plus aucun joueur en jeu : l'ordinateur l'emporte.":"Ton Foyer est tombé : tu quittes la partie.",2600)}}
function timeUp(){if(MULTI()){const c=classement(),w=c[0],e=c.find(t=>!allie(t,w)),na=t=>altars.filter(a=>allie(a.team,t)).length,nul=ferEq(w)===ferEq(e)&&na(w)===na(e);
  gameOver(nul?null:w,`Fin du tour ${MAXT}. `+(nul?"Égalité parfaite en tête.":`${cap(nomCote(w))} ${G.eq?"ont":"a"} le plus de Ferveur${ferEq(w)===ferEq(e)?", à égalité mais avec plus d'autels":""}.`));return}if(G.opts&&G.opts.goal){gameOver("ak",`Fin du tour ${MAXT} : l'objectif n'est pas atteint. Réessaie, la veillée n'est pas finie.`);return}const a=G.teams.af.fer,b=G.teams.ak.fer,na=altars.filter(x=>x.team==="af").length,nb=altars.filter(x=>x.team==="ak").length;
 const w=a!==b?(a>b?"af":"ak"):na!==nb?(na>nb?"af":"ak"):null;
 gameOver(w,DUO()?`Fin du tour ${MAXT}. Ferveur : bleu ${a}, rouge ${b}.`:`Fin du tour ${MAXT}. Ferveur : toi ${G.teams[ME].fer}, adversaire ${G.teams[FOE()].fer}.`+(a===b?(w?` Égalité départagée par les autels (${na} contre ${nb}).`:" Égalité parfaite."):""))}
// Exploits des Légendes pour l'écran de fin (dégâts, autels pris, Légendes oubliées)
let ACTEUR=null;
function exploit(u,c,n){if(!G||!u||!u.k)return;const ex=G.ex||(G.ex={}),k=u.team+":"+u.k,e=ex[k]||(ex[k]={dmg:0,aut:0,ko:0});e[c]+=n}
function hurt(v,n,by,perce){if(v.oubli||n<=0)return 0;if(intouchable(v)){floatAt(v.x,v.y,"Protégé","#c9a0ff",200);return 0}if(v.shield&&!perce){const s=Math.min(v.shield.v,n);v.shield.v-=s;n-=s;if(v.shield.v<=0)v.shield=null}v.pv-=n;if(ACTEUR&&ACTEUR.team===by){exploit(ACTEUR,"dmg",n);if(v.pv<=0&&v.k)exploit(ACTEUR,"ko",1);if(v.pv<=0&&ACTEUR.k==="mamiwata"){G.teams[by].off+=2;if(tileSeen(ACTEUR.x,ACTEUR.y))floatAt(ACTEUR.x,ACTEUR.y,"+2 Offrandes","#e8b25c",500)}}if(v.pv<=0)fall(v,by);return n}
function fall(v,by){if(porteur(v)){Object.assign(G.tab,{by:null,pris:null,x:v.x,y:v.y});log(cap(PORTE().le)+" est à terre : passe dessus pour le reprendre.",v.team===ME?"ia":"ok")}for(const o of live())if(o.k==="anubis"&&o!==v&&cheb(o,v)<=2&&o.pv<o.max){o.pv++;o.heal=performance.now();o.healV=1}
 puff(v.x,v.y,[P[v.team],P.white,v.team==="af"?P.gold:P.ochre]);
 if(v.k){stat("oubli",v.k);let t=RULES.oubli;if(live().some(o=>o.k==="oya"&&o.team===v.team&&o!==v&&cheb(o,v)<=3))t=Math.max(1,RULES.oubli-1);if(v.k==="osiris")t=1;else{const me=G.teams[v.team];if(t>1&&!me.isis&&live().some(o=>o.k==="isis"&&o.team===v.team&&o!==v)){me.isis=true;t=1;log(`Isis murmure le Nom secret : ${name({k:v.k})} reviendra dès le prochain tour.`,v.team===ME?"ok":"ia")}}v.oubli=t;v.feu=v.cloue=0;v.fievre=null;const gl=G.opts&&G.opts.goal;if(gl&&gl.type==="affaiblir"&&v.team==="ak"&&v.k===gl.k)G.chefKO=true;v.fx=v.x;v.fy=v.y;v.pv=0;v.buf=[];v.shield=null;v.x=v.px=-9;v.y=v.py=-9;
  log(`${name({k:v.k})} est oublié${FEM.includes(v.k)?"e":""} pour ${t} tour${t>1?"s":""}. +${RULES.kill} Ferveur pour ${by===ME?"toi":MULTI()?nomCamp(by):"l'adversaire"}.`,by===ME?"ok":"ia");if(G.kills)G.kills[by]++;if(gl&&gl.type==="proteger"&&v.team==="af"&&v.k===gl.k){gameOver("ak",`${name({k:v.k})} est tombé${FEM.includes(v.k)?"e":""} avant la fin de la mission. Entoure-${FEM.includes(v.k)?"la":"le"} mieux et réessaie.`);return}addFer(by,RULES.kill);checkGoal()}
 else{DYING.push({team:v.team,px:v.px,py:v.py,face:v.face||1,t:performance.now()});G.units.splice(G.units.indexOf(v),1);log(`Un soldat ${v.team===ME?"à toi":MULTI()?NOMA[v.team]:"adverse"} tombe.`,v.team===ME?"ia":"ok")}
 if(sel===v)sel=null}
function puff(x,y,cols){if(!tileSeen(x,y))return;for(let i=0;i<26;i++)parts.push({x:x*T+16+(Math.random()-.5)*14,y:y*T+16+(Math.random()-.5)*14,vx:(Math.random()-.5)*3,vy:-Math.random()*3,life:1,c:cols[i%cols.length]})}
// Écran de fin : Légende du match, barre de Ferveur, tuiles de stats
const esc=t=>String(t).replace(/[&<>"]/g,c=>"&#"+c.charCodeAt(0)+";");
function finRangs(t){const box=$("finBox");box.classList.toggle("perdu",!!t&&!(SEUL()?allie(ME,t):G.hum.some(h=>allie(h,t))));box.classList.toggle("nul",!t);const L=classement(),mx=Math.max(1,...L.map(c=>G.teams[c].fer));
 $("finBar").innerHTML=`<ol class="rangs">${L.map(c=>`<li class="${elim(c)?"mort":""}" style="--c:${P[c]}"><i></i><b>${cap(NOMA[c])}${SEUL()&&c===ME?" (toi)":pseudo(c)?" · "+esc(pseudo(c)):G.hum.includes(c)?"":" (ordi)"}</b><span class="rj"><u style="width:${G.teams[c].fer/mx*100}%"></u></span><span class="rv">${G.teams[c].fer}${elim(c)?" · éliminé":""}</span></li>`).join("")}</ol>`;
 const tu=(v,l)=>`<span class="tuile"><b>${v}</b>${l}</span>`;$("finS").className="stats tuiles";$("finS").innerHTML=tu(G.turn,"tours")+tu(Object.values(G.kills).reduce((a,c)=>a+c,0),"Légendes oubliées")+tu(Object.keys(G.elim).length,"Foyers tombés")}
function finEcran(t){const box=$("finBox");if(MULTI())finRangs(t);else{box.classList.toggle("perdu",!DUO()&&t!==ME&&!!t);box.classList.toggle("nul",!t);
 const A=DUO()?"af":ME,B=other(A),fa=G.teams[A].fer,fb=G.teams[B].fer,na=altars.filter(a=>a.team===A).length,nb=altars.filter(a=>a.team===B).length;
 const lb=DUO()?["Bleu","Rouge"]:["Toi","Adversaire"],tot=Math.max(1,fa+fb);
 $("finBar").innerHTML=`<div class="fb-l"><b>${lb[0]}</b> ${fa}</div><div class="fb-j" role="img" aria-label="Ferveur : ${lb[0]} ${fa}, ${lb[1]} ${fb}"><i class="fb-a" style="width:${fa/tot*100}%"></i><i class="fb-b" style="width:${fb/tot*100}%"></i></div><div class="fb-l">${fb} <b>${lb[1]}</b></div>`;
 const tu=(v,l)=>`<span class="tuile"><b>${v}</b>${l}</span>`;
 $("finS").className="stats tuiles";$("finS").innerHTML=tu(G.turn,"tours")+tu(`${na}<small>/${altars.length}</small>`,DUO()?"autels bleus":"autels à toi")+tu(G.kills?G.kills[A]:0,"Légendes oubliées")+(DUO()?tu(`${nb}<small>/${altars.length}</small>`,"autels rouge"):tu(G.teams[B].foyer.str,"solidité du Foyer adverse"));
 }const A=MULTI()?ME:DUO()?"af":ME;
 // Légende du match : celle du gagnant (ou la tienne) qui a le plus brillé
 const eq=t||A,ex=G.ex||{},sc=e=>e.dmg+e.aut*3+e.ko*3;let best=null;
 for(const k in ex){const[tm,h]=k.split(":");if(tm!==eq||!HEROES[h])continue;if(!best||sc(ex[k])>sc(ex[best.k]))best={k,h}}
 const mv=$("finMvp");mv.innerHTML="";mv.hidden=!best||!sc(ex[best.k]);if(mv.hidden)return;
 const e=ex[best.k],h=HEROES[best.h],fig=document.createElement("div");fig.className="mvp-p";
 if(ILLUS.has(best.h)){const im=new Image();im.src=`img/legendes/${best.h}.webp`;im.alt="";fig.appendChild(im)}else fig.appendChild(portrait(best.h,72,eq));
 const pl=(n,a,b)=>n+" "+(n>1?b:a),bits=[];if(e.dmg)bits.push(pl(e.dmg,"dégât","dégâts"));if(e.aut)bits.push(pl(e.aut,"autel pris","autels pris"));if(e.ko)bits.push(pl(e.ko,"Légende oubliée","Légendes oubliées"));
 const tx=document.createElement("div");tx.className="mvp-t";tx.innerHTML=`<small>Légende du match</small><b>${h.name}</b><span>${bits.join(" · ")}</span>`;mv.append(fig,tx)}
function gameOver(t,why,delai=1100){if(G.over)return;G.over={win:t,why};if(ECO()){const g=G;mode=null;updatePanel();setTimeout(()=>{if(G===g)FabulaEcole.fin(t,why)},delai);return}if(window.MUSIC)MUSIC.stop();if(!ONL())clearSave();mode=null;setTimeout(()=>{if(!G)return;$("finT").textContent=MULTI()?(!t?"Égalité":SEUL()?(allie(t,ME)?"Victoire !":"Défaite"):cap(nomCote(t))+(G.eq?" gagnent !":" gagne !")):DUO()?(t?NOMJ[t]+" gagne !":"Égalité"):t===ME?"Victoire !":t?"Défaite":"Égalité";$("finP").textContent=why;
 finEcran(t);
 const rl=$("relais");if(rl)rl.hidden=true;
 if(G.opts.mission)campFin(t===ME);else{$("rejouer").textContent=ONL()?"Nouvelle partie":"Rejouer";$("finCamp").hidden=true}
 $("bRevanche").hidden=$("finRev").hidden=true;if(ONL()&&window.FabulaEnLigne)FabulaEnLigne.finPartie();
 $("fin").hidden=false;$("menu").hidden=true;if(G.opts.mission&&t===ME)S_("mission");else S_("fin",MULTI()?(SEUL()?!!t&&allie(ME,t):G.hum.some(h=>allie(h,t))):DUO()?!!t:t===ME);updatePanel()},delai)}

// ---------- tour par tour ----------
// ---------- sauvegarde de la partie en cours ----------
const SAVE_K="fabula-partie",TRANS=["pose","walking","pas","animK","animT","sK","sT","flash","dmg","dmgV","heal","healV","hit","reach","undo"];
function stat(c,k){if(!G)return;const s0=G.st||(G.st={});s0[c+":"+k]=(s0[c+":"+k]||0)+1}
function saveGame(){if(!G||G.over||AUTO||ONL()||ECO())return;try{const o=Object.assign({},G.opts);if(o.mission)o.mission=o.mission.id;
 const units=G.units.map(u=>{const c=Object.assign({},u);for(const k of TRANS)delete c[k];return c});
 localStorage.setItem(SAVE_K,JSON.stringify({v:2,date:Date.now(),seed,WIN,MAXT,altars,villages,uid,explored,G:Object.assign({},G,{opts:o,units})}));cloud()}catch(e){console.warn("Sauvegarde impossible :",e)}}
function clearSave(){try{localStorage.removeItem(SAVE_K);localStorage.setItem("fabula-partie-fin",String(Date.now()))}catch(e){}cloud()}
function cloud(){try{window.FabulaCompte&&FabulaCompte.change()}catch(e){}}
function loadSave(){try{const d=JSON.parse(localStorage.getItem(SAVE_K));return d&&d.v===2&&d.G?d:null}catch(e){return null}}
function resumeGame(){const d=loadSave();if(!d)return false;try{setTaille(d.G.opts.taille||"petite");genMap(d.seed);WIN=d.WIN;MAXT=d.MAXT;altars=d.altars;villages=d.villages;uid=d.uid;explored=d.explored;
 const g=d.G;if(g.opts.mission){const m=MISSIONS.find(m=>m.id===g.opts.mission);if(!m)throw 0;g.opts.mission=m;CAMP=m;SAGA=m.saga}else CAMP=null;
 for(const u of g.units){u.px=u.x;u.py=u.y}for(const[x,y]of g.defr||[])map[y][x].t="grass";for(const[x,y]of g.inonde||[])map[y][x].t="gue";for(const f of g.forests)map[f.y][f.x].t="forest";G=g;ME=g.opts.duo||g.camps?g.cur:"af";parts=[];fx=null;busy=false;
 $("journal").innerHTML="";show("partie");drawBase();sel=null;selF=null;mode=null;const f=G.teams[ME].foyer;centerOn(f.x+2,f.y+1);
 computeVis();log("Partie reprise là où tu l'avais laissée.","ok");if(DUO()){updatePanel();relais(ME,()=>debutTour(ME,"Partie reprise"))}else debutTour(ME,"Partie reprise");return true}
 catch(e){console.error(e);clearSave();G=null;return false}}
function explInit(){const e=[...Array(H)].map(()=>Array(W).fill(0));for(const a of altars)for(const[dx,dy]of[[0,0],...D8])if(inB(a.x+dx,a.y+dy))e[a.y+dy][a.x+dx]=1;return e}
function startTurn(team){if(G.over)return;ACTEUR=null;G.cur=team;for(const u of G.units)if(u.team===team)u.rev=false;if(!AUTO)SPD=human(team)?1:REG.vitesse*(MULTI()?1.6:1);if(human(team)){if((DUO()||MULTI())&&ME!==team){G.expl=G.expl||{};G.expl[ME]=explored;explored=G.expl[team]||explInit()}ME=team}const me=G.teams[team],first=G.turn===1;
 for(const u of G.units)u.charme=false;
 for(const f of G.forests)if(f.team===team&&--f.t<=0){map[f.y][f.x].t=f.orig;redraw(f.x,f.y)}G.forests=G.forests.filter(f=>f.t>0);
 // Vodun : la foudre d'Heviosso tombe, les portes de Legba et les ponts de Dan s'usent
 foudroyer(team);if(G.over)return;if(G.portes)G.portes=G.portes.filter(p=>p.team!==team||--p.t>0);if(G.ponts)G.ponts=G.ponts.filter(p=>p.team!==team||--p.t>0||!passable(p.x,p.y)&&live().some(u=>u.x===p.x&&u.y===p.y));
 for(const u of G.units.filter(u=>u.team===team)){
  if(u.oubli){if(--u.oubli<=0){let p=null,where="au Foyer";for(const a of altars.filter(a=>a.team===team).sort((a,c)=>Math.hypot(a.x-(u.fx||0),a.y-(u.fy||0))-Math.hypot(c.x-(u.fx||0),c.y-(u.fy||0)))){p=freeNear(a.x,a.y);if(p){where="sur un autel";break}}
  if(!p)p=freeNear(me.foyer.x,me.foyer.y);if(p){u.x=u.px=p[0];u.y=u.py=p[1];u.pv=u.max;u.moved=u.acted=false;u.undo=null;log(`${name(u)} revient ${where}.`,team===ME?"ok":"ia");if(team===ME)S_("retour");if(team===ME)floatAt(p[0],p[1],"De retour !",P.gold,400)}else u.oubli=1}continue}
  if(u.k==="dan"&&malade(u)){guerir(u);if(u.pv<u.max)u.pv++;if(tileSeen(u.x,u.y))floatAt(u.x,u.y,"Mue","#8fe08a",300)}
  u.moved=u.acted=false;u.undo=null;if(u.cd>0)u.cd--;if(u.cd>0&&live().some(o=>o.k==="legba"&&o!==u&&allie(o.team,team)&&cheb(o,u)<=1))u.cd--;u.buf=u.buf.filter(q=>--q.t>0);if(racine(u)&&!u.buf.some(q=>q.dep<0))u.buf.push({dep:-1,t:1});if(u.shield&&--u.shield.t<=0)u.shield=null;if(u.k==="asase"&&u.pv<u.max)u.pv++;
  u.toile=live().some(o=>o.k==="anansi"&&!allie(o.team,team)&&cheb(o,u)<=1)?1:0;
  if(u.cloue)u.cloue--;if(u.k==="osiris"&&u.pv<u.max&&(map[u.y][u.x].t==="forest"||[[0,0],...D4].some(([dx,dy])=>inB(u.x+dx,u.y+dy)&&["river","gue"].includes(map[u.y+dy][u.x+dx].t))))u.pv=Math.min(u.max,u.pv+2)}
 // brûlure de Sekhmet : 1 dégât au début du tour
 for(const u of G.units.filter(u=>u.team===team&&u.feu&&!u.oubli)){u.feu=0;if(tileSeen(u.x,u.y))floatAt(u.x,u.y,"Brûlure −1","#f08a3c",200);hurt(u,1,u.feuPar);if(G.over)return}
 // fièvre de Sakpata : 1 dégât, puis elle gagne les alliés collés au malade, pour les tours qui lui restent
 {const L=live().filter(u=>u.team===team&&u.fievre);for(const u of L){const f=u.fievre;f.t--;if(f.t>0)for(const v of live())if(v!==u&&!v.fievre&&allie(v.team,team)&&v.k!=="dan"&&cheb(u,v)<=1)v.fievre={t:f.t,par:f.par};if(f.t<=0)u.fievre=null;if(tileSeen(u.x,u.y))floatAt(u.x,u.y,"Fièvre −1","#ff8a6a",200);hurt(u,1,f.par);if(G.over)return}}
 if(team==="ak"&&ECO()&&ECO().vague)ECO().vague(G);
 if(!first){const o=incOf(team),f=ferOf(team);me.off+=o;for(const u of live())if(u.team===team&&u.k==="sakpata"&&altars.some(a=>allie(a.team,team)&&cheb(a,u)<=1)){me.off++;if(team===ME)floatAt(u.x,u.y,"+1","#e8b25c",500)}
  if(team===ME){log(`Revenus : +${o} Offrandes${f?`, +${f} Ferveur`:""}.`,"ok");floatAt(me.foyer.x,me.foyer.y,"+"+(RULES.foyerInc+me.foyer.lvl),"#e8b25c",300);
   for(const v of villages.filter(v=>v.team===ME))floatAt(v.x,v.y,"+"+RULES.village,"#e8b25c",500);for(const a of altars.filter(a=>a.team===ME))floatAt(a.x,a.y,`+${a.v} Ferveur`,"#f2c14e",700)}addFer(team,f)
  // « Le ciel fermé » : la sécheresse reprend une part des Offrandes, de plus en plus
  if(G.opts.seche&&team==="af"){const k=Math.min(me.off,1+Math.floor((G.turn-2)/3));if(k>0){me.off-=k;log(`Sécheresse : −${k} Offrande${k>1?"s":""}.`,"ia");floatAt(me.foyer.x,me.foyer.y,`Sécheresse −${k}`,"#ff9a5a",900)}}
  if(G.opts.crue&&team==="af"&&G.turn>=G.opts.crue&&(G.turn-G.opts.crue)%2===0)monterEau()}
 if(G.over)return;if(team==="af"&&!MULTI()){(G.hist||(G.hist=[])).push({t:G.turn,fa:G.teams.af.fer,fk:G.teams.ak.fer,oa:G.teams.af.off,ok:G.teams.ak.off,aa:altars.filter(a=>a.team==="af").length,ak:altars.filter(a=>a.team==="ak").length,ua:live().filter(u=>u.team==="af").length,uk:live().filter(u=>u.team==="ak").length})}computeVis();sel=null;selF=null;mode=null;
 if(human(team)){PIL=false;IA_EN=null;saveGame();if(DUO()){updatePanel();relais(team,()=>debutTour(team))}else debutTour(team)}
 else if(ONL()&&!pilote(team)){PIL=false;IA_EN=null;banner(MULTI()?`Tour de ${pseudo(team)||"l'ordinateur"} (${NOMA[team]})`:"Tour de l'adversaire",true,"");updatePanel()}
 else{if(ONL())PIL=true;banner(MULTI()?`Tour du joueur ${NOMA[team]}`:"Tour de l'adversaire",true,"");updatePanel();aiTurn(team).catch(err=>{console.error(err);if(!G.over)endTurn(team)})}}
// foudre d'Heviosso : dégâts tout de suite, éclair dessiné à part (ORFX) pour ne pas bloquer le tour
const ORFX=[],foudreVue=(o,vs)=>{if(AUTO||FAST)return;ORFX.push({x:o.x,y:o.y,vs:vs||[],t0:performance.now()+250});if(ORFX.length===1)S_("pouvoir","orage")};
function foudroyer(team){const L=(G.orages||[]).filter(o=>o.team===team);if(!L.length)return;G.orages=G.orages.filter(o=>o.team!==team);
 for(const o of L){const vs=live().filter(v=>!allie(v.team,team)&&cheb(v,o)<=1),nv=v=>v.x===o.x&&v.y===o.y?4:2;foudreVue(o,vs.map(v=>[v,nv(v)]));ACTEUR=G.units.find(u=>u.id===o.par)||null;for(const v of vs){hurt(v,nv(v),team);if(G.over)return}
  log(vs.length?`La foudre d'Heviosso tombe : ${vs.length} unité${vs.length>1?"s":""} touchée${vs.length>1?"s":""}.`:"La foudre d'Heviosso tombe sur une case vide.",allie(team,ME)?"ok":"ia")}ACTEUR=null}
function debutTour(team,sub){banner((DUO()?NOMJ[team]+" · ":"")+`Tour ${G.turn}`+(ECO()?"":`/${MAXT}`),false,sub||(G.turn===MAXT?"Dernier tour !":MAXT-G.turn<3?`Plus que ${MAXT-G.turn+1} tours`:"À toi de jouer"));
 S_("tour");const f=G.teams[team].foyer;const u=live().find(u=>u.team===team&&u.k);if(u)sel=u;const va=()=>u?panTo(u.x,u.y):panTo(f.x,f.y),o0=ORFX.find(o=>performance.now()-o.t0<400);if(o0){panTo(o0.x,o0.y);setTimeout(()=>{if(G&&!fx&&!busy)va()},1900)}else va();updatePanel();if(live().some(u=>u.team===team&&u.order))setTimeout(runOrders,reduce?200:900)}
// ---------- mode 2 joueurs : écran de passage entre les tours ----------
const NOMJ={af:"Joueur bleu",ak:"Joueur rouge",jn:"Joueur jaune",bl:"Joueur blanc"};
// tirage au sort : un cauri décide qui commence
function cauri(cv,ouvert,ang){const g=cv.getContext("2d");g.clearRect(0,0,cv.width,cv.height);cv.style.rotate=((ang||0)*57.3).toFixed(0)+"deg";
 const px=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x+16,y+16,w,h)},R=[];for(let y=-11;y<=10;y++){const hw=Math.round(7.5*Math.sqrt(Math.max(0,1-((y+.5)/11)**2)));if(hw>0)R.push([y,hw])}
 for(const[y,hw]of R)px(-hw-1,y,2*hw+2,1,"#2a1a10");px(-R[0][1],R[0][0]-1,2*R[0][1],1,"#2a1a10");px(-R[R.length-1][1],R[R.length-1][0]+1,2*R[R.length-1][1],1,"#2a1a10");
 for(const[y,hw]of R)px(-hw,y,2*hw,1,ouvert?"#efe2c4":"#e9d6ae");
 if(ouvert){px(-1,-9,2,18,"#5a3a22");for(let y=-7;y<=7;y+=2){px(-3,y,2,1,"#8a6440");px(1,y,2,1,"#8a6440")}px(-5,-7,2,3,"#fff8e6")}
 else{px(-4,-8,5,6,"#fff6df");px(-5,-2,3,3,"#fff6df");for(const[x,y]of[[2,-5],[3,0],[1,4],[-3,5],[-1,-1]])px(x,y,2,2,"#c9a874")}}
function tirage(duo,go){if(AUTO||REG.tirage===false){go("af");return}let r=$("tirage");if(!r){r=document.createElement("div");r.id="tirage";document.body.appendChild(r)}
  r.innerHTML=`<div class="panel2 tir-box"><h2>Qui commence ?</h2><p>On lance un cauri. <b>Ouvert</b> : ${duo?"le joueur bleu commence":"tu commences"}. <b>Fermé</b> : ${duo?"le joueur rouge commence":"l'ordinateur commence"}.</p><canvas width="32" height="32" id="tirCv" aria-hidden="true"></canvas><p class="tir-r" id="tirR" aria-live="polite">&nbsp;</p><p class="tir-h">Touche l'écran pour passer</p></div>`;
 r.hidden=false;const cv=$("tirCv"),res=$("tirR"),ouvert=Math.random()<.5;cauri(cv,true,0);let fini=false,parti=false;
 // le cauri part tout seul, puis la partie commence ; un toucher (ou une touche) passe à la suite
 const suite=()=>{if(parti)return;parti=true;removeEventListener("keydown",passe,true);r.onclick=null;r.hidden=true;go(ouvert?"af":"ak")},passe=e=>{if(e&&e.key){if(!["Enter"," ","Escape"].includes(e.key)||e.repeat)return;e.preventDefault()}if(fini)suite();else fini="vite"};r.onclick=passe;addEventListener("keydown",passe,true);
 S_("cauris");const t0=performance.now(),D=reduce?150:1100;
  const step=t=>{const e=fini?1:Math.max(0,Math.min(1,(t-t0)/D));cv.style.transform=`translateY(${-Math.sin(e*Math.PI)*46}px)`;cauri(cv,e<1?Math.floor(e*14)%2===0:ouvert,e<1?e*9:.25);
   if(e<1){requestAnimationFrame(step);return}cv.style.transform="";fini=true;S_("tour");
   res.innerHTML=(ouvert?`<b>Ouvert !</b> ${duo?"Le joueur bleu commence.":"Tu commences."}`:`<b>Fermé !</b> ${duo?"Le joueur rouge commence.":"L'ordinateur commence."}`)+(duo?` L'autre reçoit ${TXT_SECOND}.`:DIFF==="facile"?"":ouvert?` Il reçoit ${TXT_SECOND}.`:` Tu reçois ${TXT_SECOND}.`);
   setTimeout(suite,duo?2600:1900)};requestAnimationFrame(step)}
function relais(team,go){let r=$("relais");if(!r){r=document.createElement("div");r.id="relais";document.body.appendChild(r)}
 const pan="",autre=MULTI()?"les autres, ne regardez pas":NOMJ[other(team)].toLowerCase()+", ne regarde pas";
 r.className="t-"+team;r.innerHTML=`<div class="panel2 rel-box"><h2>${NOMJ[team]}</h2><p class="rel-p">${pan}Tour ${G.turn}/${MAXT}</p><p>Passe l'appareil au <b>${NOMJ[team].toLowerCase()}</b>.<br>${cap(autre)} : chacun a son brouillard.</p><button type="button" class="btn2 t-a big" id="relaisOk">Je suis prêt</button></div>`;
 r.hidden=false;S_("select");$("relaisOk").onclick=()=>{r.hidden=true;S_("select");go()};setTimeout(()=>{try{$("relaisOk").focus()}catch(e){}},50)}
function endTurn(team){if(G.over)return;
 for(const u of live().filter(u=>u.team===team)){const a=altarAt(u.x,u.y);if(a&&!allie(a.team,team)){stat("autel",u.k||"soldat");exploit(u,"aut",1);const was=a.team;a.team=team;if(team==="af"&&G.opts.goal&&G.opts.goal.type==="collecte"){const c=G.coll||(G.coll=[]),i=altars.indexOf(a);if(!c.includes(i)){c.push(i);floatAt(a.x,a.y,`${G.opts.goal.mot||"Morceau"} ${c.length}/${G.opts.goal.n}`,P.gold,300)}}if(team===ME)S_("autel",true);else if(was===ME)S_("autel",false);log(team===ME?`${name(u)} prend un autel : +${a.v} Ferveur par tour.`:`L'adversaire prend un autel.`,team===ME?"ok":"ia")}
  const v=villageAt(u.x,u.y);if(v&&!allie(v.team,team)){const w0=v.team;v.team=team;log(team===ME?`${name(u)} prend un village adverse.`:MULTI()&&w0!==ME?`L'adversaire prend un village.`:`L'adversaire prend un de tes villages.`,team===ME?"ok":"ia")}}
 if(G.tab)G.tab.pris=null;if(team==="ak"&&G.ombre){ombreAvance();if(G.over)return}
 if(team==="af"){checkGoal(true);if(G.over)return}if(MULTI()){const o=G.ordre;let i=o.indexOf(team);for(let k=0;k<o.length;k++){i++;if(i>=o.length){if(G.turn>=MAXT){timeUp();return}G.turn++;i=0}if(!elim(o[i])){startTurn(o[i]);return}}return}
 const fst=G.first||"af";if(team===fst)startTurn(other(fst));else{if(G.turn>=MAXT){timeUp();return}G.turn++;startTurn(fst)}}
// Tabouret d'or : siège courbe, colonne ajourée, socle
function dessinTab(cx,by,t,k=1){const R=(c,x,y,w,h)=>{ctx.fillStyle=c;ctx.fillRect(Math.round(cx+x*k),Math.round(by+y*k),Math.max(1,Math.round(w*k)),Math.max(1,Math.round(h*k)))};
 const g=ctx.createRadialGradient(cx,by-6,1,cx,by-6,15*k);g.addColorStop(0,"rgba(255,214,110,"+(.4+.15*Math.sin(t/260))+")");g.addColorStop(1,"rgba(255,214,110,0)");ctx.fillStyle=g;ctx.fillRect(cx-15,by-20,30,30);
 R("#2a1a0a",-9,-14,18,6);R("#2a1a0a",-7,-9,14,10);R("#2a1a0a",-9,-2,18,4);
 R("#d9a63a",-8,-13,3,3);R("#d9a63a",5,-13,3,3);R("#f2cf6b",-8,-13,3,1);R("#f2cf6b",5,-13,3,1);R("#d9a63a",-7,-11,14,2);R("#f2cf6b",-4,-11,8,1);
 R("#b9842a",-2,-9,4,8);R("#e0b24a",-2,-9,1,8);R("#b9842a",-6,-8,2,7);R("#b9842a",4,-8,2,7);R("#d9a63a",-8,-1,16,2);R("#f2cf6b",-8,-1,16,1)}
function dessinCachette(X,Y,t){const g=.5+.5*Math.sin(t/300);ctx.fillStyle="rgba(242,193,78,"+(.12+.12*g)+")";ctx.fillRect(X+1,Y+1,T-2,T-2);ctx.strokeStyle="rgba(242,193,78,"+(.6+.35*g)+")";ctx.lineWidth=2;ctx.setLineDash([5,3]);ctx.strokeRect(X+2,Y+2,T-4,T-4);ctx.setLineDash([])}
// ombre d'Owuo (la Mort akan) : une fumée sans visage qui avance vers le malade, et son chemin en pointillé
function dessinOmbre(t,ox,oy,lab){const o=G.ombre,L=o.ch,q=o.v==null?o.p:o.v+(o.p-o.v)*.05;o.v=Math.abs(q-o.p)<.01?o.p:q;const i=Math.min(L.length-1,Math.floor(o.v)),f=o.v-i,a=L[i],b=L[Math.min(L.length-1,i+1)],cx=(a[0]+(b[0]-a[0])*f)*T+ox+16,cy=(a[1]+(b[1]-a[1])*f)*T+oy+27;
 ctx.fillStyle="rgba(190,150,240,.6)";for(let j=Math.floor(o.p)+1;j<L.length-1;j++)ctx.fillRect(L[j][0]*T+ox+14,L[j][1]*T+oy+14,4,4);
 {const n=L[Math.min(L.length-1,Math.floor(o.p+o.pas+1e-6))];ctx.strokeStyle="rgba(190,150,240,"+(.5+.3*Math.sin(t/250))+")";ctx.lineWidth=2;ctx.strokeRect(n[0]*T+ox+3,n[1]*T+oy+3,T-6,T-6)}
 const g=ctx.createRadialGradient(cx,cy-12,3,cx,cy-12,30);g.addColorStop(0,"rgba(20,8,34,.8)");g.addColorStop(1,"rgba(20,8,34,0)");ctx.fillStyle=g;ctx.fillRect(cx-30,cy-42,60,60);
 for(let y=0;y<38;y++){const h=y/37,w=h<.26?6.2*Math.sqrt(Math.max(0,1-((h-.17)/.18)**2)):h<.4?6+(h-.26)*36:11-(h-.4)*3+(h>.8?(h-.8)*22:0),dx=Math.sin(t/330+y*.2)*(h*h*3),X0=Math.round(cx-w+dx),Y0=Math.round(cy-37+y),L0=Math.round(w*2);if(w<1)continue;
  ctx.globalAlpha=h>.82?.95-(h-.82)*3.4:.97;ctx.fillStyle="#8f6cc4";ctx.fillRect(X0-1,Y0,L0+2,1);ctx.fillStyle="#1d1030";ctx.fillRect(X0,Y0,L0,1);if(h>.42){ctx.fillStyle="#3a2558";for(const k of[.28,.55,.78])ctx.fillRect(Math.round(X0+L0*k),Y0,1,1)}else if(h>.1&&h<.27){ctx.fillStyle="#06030c";ctx.fillRect(X0+2,Y0,Math.max(0,L0-4),1)}}
 ctx.globalAlpha=1;for(let k=0;k<5;k++){const e=((t/1100+k*.2)%1),x=cx+Math.sin(k*2.1+t/700)*12,y=cy-2-e*30;ctx.fillStyle="rgba(110,76,160,"+(.5*(1-e))+")";ctx.fillRect(Math.round(x),Math.round(y),3,3)}
 const n=ombreTours();if(!G.over)lab(`ombre d'Owuo · ${n} tour${n>1?"s":""}`,cx,cy-42,"#cfb0ff")}
let bannerT=0;function banner(txt,ia,sub){const el=$("bandeau");el.textContent=txt;if(sub){const s0=document.createElement("small");s0.textContent=sub;el.appendChild(s0)}el.className="on"+(ia?" ia":"");clearTimeout(bannerT);bannerT=setTimeout(()=>{el.className=ia?"ia":""},1500)}
function log(txt,cls){if(MULTI()&&G.cur!==ME)txt=txt.replace(/^L'adversaire/,()=>cap(nomCamp(G.cur))).replace(/l'adversaire/,()=>nomCamp(G.cur));if(G){const L=G.dlog||(G.dlog=[]);L.push([G.turn,G.cur,txt]);if(L.length>400)L.shift()}const j=$("journal"),s=document.createElement("span");s.textContent=txt;if(cls)s.className=cls;j.appendChild(s);while(j.children.length>3)j.removeChild(j.firstChild);setTimeout(()=>{if(s.parentNode)s.remove()},9000)}

// ---------- partie en ligne (enligne.js s'occupe de Firebase) ----------
// Le joueur dont c'est le tour envoie ses actions et l'état complet après chacune ;
// l'autre écran rejoue les actions (pour voir les animations) puis charge l'état envoyé.
let REPLAY=false,NETQ=[],PIL=false,IA_EN=null;const RATES_MAX=2;
// à 3 ou 4 en ligne, l'écran d'une personne fait jouer l'ordinateur : celui du prochain joueur encore en jeu (enligne4.js peut le confier à un autre)
function conducteur(t){const o=G.ordre,i=o.indexOf(t),L=[...o.slice(i+1),...o.slice(0,i+1)].filter(c=>G.hum.includes(c));return L.find(c=>!elim(c))||L[0]||null}
const pilote=t=>MULTI()&&!G.hum.includes(t)&&G.hum.includes(ME)&&(PIL||conducteur(t)===ME);
const mainLibre=()=>!(ONL()&&MULTI())||!window.FabulaEnLigne||FabulaEnLigne.main();
function netPiloter(){if(!G||G.over||IA_EN===G)return;PIL=true;const g0=G,t=G.cur;aiTurn(t).catch(e=>{console.error(e);if(G===g0&&!G.over)endTurn(t)})}
function rec(a,u){if(ONL()&&!REPLAY&&u&&u.team===G.cur&&(G.cur===ME||IA_EN===G))NETQ.push(JSON.parse(JSON.stringify(a)))}
function netEtat(){const units=G.units.map(u=>{const c=Object.assign({},u);for(const k of TRANS)delete c[k];delete c.px;delete c.py;delete c.order;return c});
 const g=Object.assign({},G,{units});delete g.dlog;delete g.expl;return JSON.stringify({WIN,MAXT,altars,villages,uid,G:g})}
function netTexte(ov){if(MULTI())return ov.why;const t=ov.win,moi=G.teams[ME],lui=G.teams[FOE()],fe=`Ferveur : toi ${moi.fer}, adversaire ${lui.fer}.`;
 if(ov.k==="temps")return t===ME?"L'adversaire n'a pas joué à temps deux tours de suite : la partie est à toi.":"Temps écoulé deux tours de suite : la partie est perdue.";
 if(G.teams[FOE()].foyer.str<=0&&t===ME)return "Le Foyer adverse est tombé : il est à toi.";if(moi.foyer.str<=0&&t!==ME)return "Ton Foyer est tombé : la partie est perdue.";
 if(t&&G.teams[t].fer>=WIN)return (t===ME?"Tu atteins ":"L'adversaire atteint ")+WIN+" Ferveur. "+fe;return `Fin du tour ${MAXT}. `+fe}
function netCharger(str){if(!G||G.over)return;const d=JSON.parse(str),g=d.G,avant=G.cur,ov=g.over;g.over=null;
 genMap(seed);for(const[x,y]of g.defr||[])map[y][x].t="grass";for(const f of g.forests||[])map[f.y][f.x].t="forest";
 altars=d.altars;villages=d.villages;uid=d.uid;WIN=d.WIN;MAXT=d.MAXT;for(const u of g.units){u.px=u.x;u.py=u.y}
 g.opts=G.opts;g.dlog=G.dlog;const sid=sel&&sel.id;for(const o of G.orages||[])if(!(g.orages||[]).some(q=>q.x===o.x&&q.y===o.y&&q.par===o.par))foudreVue(o);G=g;fx=null;busy=false;PIL=false;IA_EN=null;NETQ=[];sel=sid?G.units.find(u=>u.id===sid&&u.team===ME)||null:null;selF=null;mode=null;powTiles=null;
 drawBase();computeVis();
 if(ov){gameOver(ov.win,netTexte(ov),ov.k==="temps"?300:1100);return}
 if(G.cur===ME&&avant!==ME){const me=G.teams[ME];if(G.turn>1){const o=incOf(ME),f=ferOf(ME);log(`Revenus : +${o} Offrandes${f?`, +${f} Ferveur`:""}.`,"ok");floatAt(me.foyer.x,me.foyer.y,"+"+(RULES.foyerInc+me.foyer.lvl),"#e8b25c",300);
  for(const a of altars.filter(a=>a.team===ME))floatAt(a.x,a.y,`+${a.v} Ferveur`,"#f2c14e",700)}debutTour(ME)}else{if(MULTI()&&G.cur!==avant)banner(`Tour de ${pseudo(G.cur)||"l'ordinateur"} (${NOMA[G.cur]})`,true,"");updatePanel()}}
async function netRejouer(acts){if(!G||G.over||!acts||!acts.length)return;REPLAY=true;busy=true;
 for(const a of acts){if(!G||G.over)break;const u=G.units.find(v=>v.id===a.id);if(!u||u.oubli)continue;
  try{await Promise.race([netUne(u,a),new Promise(r=>setTimeout(r,9000))])}catch(e){console.warn("[en ligne] rejeu",a,e)}}
 REPLAY=false;if(G)busy=false}
async function netUne(u,a){if(a.a==="m"){if(u.x!==a.x||u.y!==a.y)await doMove(u,a.x,a.y,reachOf(u),a.per)}
   else if(a.a==="a"){const tg=targetsFrom(u,u.x,u.y,false).find(q=>q.x===a.x&&q.y===a.y);if(tg)await doAttack(u,tg)}
   else if(a.a==="p")await doPower(u,a.t);else if(a.a==="d")await doDefr(u,a.x,a.y);else if(a.a==="f")await doFound(u)}
// fin du tour : bouton du joueur, ou temps écoulé (auto). Deux temps écoulés de suite : partie perdue.
function netFinTour(auto){if(!G||G.over||G.cur!==ME||busy)return false;closeInvoc();sel=null;selF=null;mode=null;powTiles=null;const R0=G.rates||(G.rates={});
 if(auto){R0[ME]=(R0[ME]||0)+1;if(R0[ME]>=RATES_MAX&&MULTI()){R0[ME]=0;return"absent"}if(R0[ME]>=RATES_MAX){gameOver(other(ME),"Temps écoulé deux tours de suite : la partie est perdue.",300);G.over.k="temps";updatePanel();return true}
  log("Temps écoulé : ton tour se termine. Encore une fois et "+(MULTI()?"l'ordinateur jouera à ta place.":"la partie est perdue."),"ia")}else R0[ME]=0;endTurn(ME);return true}
function netDemarrer(pk,opts){CAMP=null;$("journal").innerHTML="";$("fin").hidden=true;$("menu").hidden=true;show("partie");newGame(pk,Object.assign({online:true,diff:"normal",ai:AKAN.slice()},opts))}
function netEquipe(cb,info={}){equipe(false);EQCLE="ligne";ONLP=cb;const q=s=>document.querySelector("#equipe "+s);$("eqDiff").hidden=$("eqTaille").hidden=$("eqAdv").hidden=true;
 q("h2").textContent=info.hote?`Partie de ${info.hote} : choisis tes 5 Légendes`:"Partie en ligne : choisis tes 5 Légendes";
 q("p").textContent="";
 q(".vs").textContent=`En face : ${info.hote||"un autre joueur"}. Un cauri décide qui commence ; celui qui joue en second reçoit ${TXT_SECOND}.`;ONLT=info.hote?"Rejoindre":"Continuer";renderPicks()}

// ---------- actions (communes au joueur et à l'ordinateur) ----------
function play(o,hidden){if(hidden||FAST)return Promise.resolve();return new Promise(res=>{fx=Object.assign({t0:performance.now(),parts},o);fxDone=res})}
function cutin(k){if(FAST)return Promise.resolve();return new Promise(res=>{const h=HEROES[k],ci=$("cutin");ci.innerHTML="";
 const bigP=h.big&&h.big.pouvoir&&h.big.pouvoir.ok?h.big.pouvoir:null,p=document.createElement("canvas");
 if(bigP){p.width=bigP.width;p.height=bigP.height;p.getContext("2d").drawImage(bigP,0,0)}else{p.width=24;p.height=30;p.getContext("2d").drawImage(h.sprite,0,0)}p.className="cp";
 const t=document.createElement("div");t.className="ct";t.innerHTML=`<small>${h.name}</small><b>${h.pow.toUpperCase()}\u00a0!</b>`;
 ci.appendChild(p);ci.appendChild(t);ci.className="cutin "+h.team;void ci.offsetWidth;ci.classList.add("go");setTimeout(()=>{ci.classList.remove("go");res()},(reduce?300:1150)/SPD)})}
const vis2=(...us)=>us.some(u=>u&&tileSeen(u.x,u.y));
const seenFoes=()=>new Set(live().filter(v=>!allie(v.team,ME)&&seen(v)).map(v=>v.id));
const escBack=e=>G.units.includes(e.s)&&!e.s.oubli&&!e.s.acted;
const canUndo=u=>!!(u&&u.undo&&u.moved&&!u.acted&&!live().some(v=>v!==u&&v.x===u.undo.x&&v.y===u.undo.y&&!u.undo.esc.some(e=>e.s===v&&escBack(e))));
function undoMove(u){if(!canUndo(u))return false;const d=u.undo;const back=d.esc.filter(escBack);
 for(const e of back){e.s.x=e.s.px=-50-e.s.id;e.s.y=e.s.py=-50}u.x=u.px=d.x;u.y=u.py=d.y;u.moved=false;u.undo=null;if(porteur(u)&&G.tab.pris)Object.assign(G.tab,{by:null,x:G.tab.pris[0],y:G.tab.pris[1],pris:null});
 for(const e of back){const s0=e.s;let p=[e.x,e.y];if(live().some(v=>v!==s0&&v.x===e.x&&v.y===e.y))p=freeNear(e.x,e.y)||p;s0.x=s0.px=p[0];s0.y=s0.py=p[1];s0.moved=false}
 computeVis();return true}
function reachFor(u){if(!u.moved)return reachOf(u);const d=u.undo,sx=u.x,sy=u.y;u.x=d.x;u.y=d.y;const R=reachOf(u);u.x=sx;u.y=sy;R.dest.delete(key(sx,sy));R.dest.add(key(d.x,d.y));return R}
async function playerMove(u,tx,ty,order){const again=u.moved;if(again)undoMove(u);if(!order)u.order=null;
 if(again&&u.x===tx&&u.y===ty){S_("select");return}
 const o={x:u.x,y:u.y},before=seenFoes(),esc=u.k&&escorte?escortOf(u).map(s0=>({s:s0,x:s0.x,y:s0.y})):[];
 await doMove(u,tx,ty,reachOf(u),again?90:undefined);if(u.k&&escorte&&!G.over)await escortMove(u,o);
 u.undo={x:o.x,y:o.y,esc};const now=seenFoes();if([...now].some(id=>!before.has(id))){u.undo=null;log("Ennemi repéré : déplacement validé.","ia")}}
// ordres de marche : une destination lointaine, atteinte sur plusieurs tours
function farOk(u,tx,ty){if(!u||u.team!==ME||u.acted||!inB(tx,ty)||(u.moved&&!canUndo(u)))return false;if(fogOn&&!explored[ty][tx])return false;
 if(bloqueU(u,tx,ty)||arreteSur(u,tx,ty))return false;if(live().some(v=>v.x===tx&&v.y===ty&&(v.team===ME||seen(v))))return false;
 const o=u.moved?u.undo:u;return distMap(tx,ty)[o.y][o.x]<99}
function orderStep(u){const d=distMap(u.order.x,u.order.y),R=reachOf(u);let best=null,bd=d[u.y][u.x];for(const k of R.dest){const[x,y]=k.split(",").map(Number);if(d[y][x]<bd){bd=d[y][x];best=[x,y]}}return best}
const turnsTo=(u,x,y)=>{const o=u.moved&&u.undo?u.undo:u;return Math.max(1,Math.ceil(distMap(x,y)[o.y][o.x]/Math.max(1,depOf(u))))};
function giveOrder(u,tx,ty){if(u.moved)undoMove(u);u.order={x:tx,y:ty};S_("ordre");const n=turnsTo(u,tx,ty);const st=orderStep(u);
 log(`${name(u)} part vers cette case : environ ${n} tour${n>1?"s":""} de marche.`,"ok");
 if(st)act(async()=>{await playerMove(u,st[0],st[1],true);if(u.order&&u.x===u.order.x&&u.y===u.order.y)u.order=null});else updatePanel()}
function runOrders(){const us=live().filter(u=>u.team===ME&&u.order&&!u.acted);if(!us.length||G.over)return;
 act(async()=>{for(const u of us){if(G.over||u.oubli||!u.order)continue;
  const e=live().find(v=>!allie(v.team,ME)&&seen(v)&&man(v,u)<=depOf(v)+rangeOf(v)+1);if(e){u.order=null;log(`${name(u)} s'arrête : ${name(e)} en vue.`,"ia");floatAt(u.x,u.y,"Ennemi en vue !","#ff9b80");continue}
  const st=orderStep(u);if(!st){u.order=null;continue}sel=u;panTo(st[0],st[1]);await playerMove(u,st[0],st[1],true);
  if(u.order&&u.x===u.order.x&&u.y===u.order.y){u.order=null;log(`${name(u)} est arrivé${FEM.includes(u.k)?"e":""}.`,"ok")}}})}
const escortOf=(u,o)=>u.k?live().filter(s=>s.team===u.team&&!s.k&&!s.moved&&!s.acted&&cheb(s,o||u)<=1):[];
async function escortMove(u,o){const n0=escortOf(u,o).sort((a,c)=>man(a,u)-man(c,u));let n=0;
 for(const s of n0){if(G.over)break;const R=reachOf(s);let best=null,bs=1e9;for(const kk of R.dest){const[x,y]=kk.split(",").map(Number);if(map[y][x].t==="river")continue;const sc=cheb({x,y},u)*10+man({x,y},u);if(sc<bs){bs=sc;best=[x,y]}}
  if(best&&cheb({x:best[0],y:best[1]},u)<cheb(s,u)+1){await doMove(s,best[0],best[1],R,110);n++}}
 if(n)log(`${n} soldat${n>1?"s suivent":" suit"} ${name(u)}.`,"ok")}
async function doMove(u,tx,ty,R,per){rec({a:"m",id:u.id,x:tx,y:ty,per},u);const path=pathTo(u,R||reachOf(u),tx,ty),hidden=u.team!==ME&&!path.some(([x,y])=>tileSeen(x,y));
 if(!hidden&&u.team!==ME)panTo(tx,ty);await play({k:"walk",u,path,per:per||Math.min(u.team===ME?400:360,2400/Math.max(1,path.length-1))},hidden);
 u.x=u.px=tx;u.y=u.py=ty;u.moved=true;computeVis();
 if(G.tab)prendreTab(u);if(G.etapes)passerEtape(u);if(G.tab||u.team==="af"&&lieu())checkGoal();if(G.over)return;
 const f=foyerAt(tx,ty);if(f&&f!==u.team&&!MULTI()&&!(u.team==="af"&&butAff()))gameOver(u.team,u.team===ME?`${name(u)} entre dans le Foyer adverse : il est à toi.`:`${name(u)} entre dans ton Foyer : la partie est perdue.`)}
const forestsNear=u=>D4.map(([dx,dy])=>[u.x+dx,u.y+dy]).filter(([x,y])=>inB(x,y)&&map[y][x].t==="forest"&&!G.units.some(v=>!v.oubli&&v.x===x&&v.y===y));
async function doDefr(u,x,y){rec({a:"d",id:u.id,x,y},u);if(!G.units.some(v=>!v.oubli&&v.x===x&&v.y===y)&&map[y][x].t==="forest"){G.forests=G.forests.filter(f=>f.x!==x||f.y!==y);map[y][x].t="grass";(G.defr=G.defr||[]).push([x,y]);redraw(x,y);if(u.team===ME||tileSeen(x,y))S_("defriche")}
 log(`${name(u)} abat la forêt : le chemin est ouvert.`,u.team===ME?"ok":"ia");floatAt(x,y,"Défriché","#d9b56a");u.acted=true;u.moved=true;computeVis();await new Promise(r=>setTimeout(r,250))}
async function doAttack(a,tg){rec({a:"a",id:a.id,x:tg.x,y:tg.y},a);ACTEUR=a;if(cache(a)&&a.k!=="sasabonsam")a.rev=true;const ranged=rangeOf(a)>1,hidden=a.team!==ME&&!vis2(a,tg);if(!hidden)panTo((a.x+tg.x)/2,(a.y+tg.y)/2);
 if(tg.foyer){const f=G.teams[tg.foyer].foyer,n=Math.max(1,atqOf(a));if(!hidden){S_("attaque",a.k||"soldat",ranged);S_("touche","soldat",ranged?800:380)}
  await play({k:"att",u:a,target:{x:f.x,y:f.y},dmgV:n},hidden);exploit(a,"dmg",Math.min(n,f.str));f.str=Math.max(0,f.str-n);
  log(tg.foyer!==ME?`Foyer ${MULTI()?NOMA[tg.foyer]:"adverse"} : −${n} (${f.str} restants).`:`Ton Foyer subit ${n} dégâts (${f.str} restants).`,tg.foyer!==ME?"ok":"ia");
  if(f.str===0){f.chute=performance.now();if(!hidden||tg.foyer===ME){panTo(f.x,f.y);S_("chute")}}
  if(f.str===0&&MULTI()){eliminer(tg.foyer,a.team);a.acted=a.moved=true;return}
  if(f.str===0&&RULES.chute&&!G.opts.mission){gameOver(a.team,a.team===ME?`${name(a)} fait tomber le Foyer adverse : il est à toi.`:`${name(a)} fait tomber ton Foyer : la partie est perdue.`,2600);return}
  if(f.str===0&&a.team==="af"&&G.opts.goal&&G.opts.goal.type==="foyer"){checkGoal();return}
  if(f.str===0)log(tg.foyer!==ME?(butAff()?`Le Foyer adverse est tombé : ${HEROES[butAff().k].name} n'est plus protégé !`:"Le Foyer adverse est tombé : entre dedans avec une unité pour gagner !"):"Ton Foyer est tombé ! Empêche l'adversaire d'y entrer.",tg.foyer!==ME?"ok":"ia")}
 else{const v=tg.v,n=dmgCalc(a,v);if(v.k==="oshun")v.charme=true;if(!hidden){S_("attaque",a.k||"soldat",ranged);S_("touche",v.k||"soldat",ranged?800:380)}
  await play({k:"att",u:a,target:v,dmgV:n},hidden);hurt(v,n,a.team);if(brule(a)&&!v.oubli&&G.units.includes(v)&&!intouchable(v)){v.feu=1;v.feuPar=a.team}
  if(!ranged&&!v.oubli&&G.units.includes(v)&&!G.over){const r=riposteOf(v);if(!hidden){S_("attaque",v.k||"soldat",false);S_("touche",a.k||"soldat",260)}
   await play({k:"hit",u:a,att:v,dmgV:r},hidden);hurt(a,r,v.team)}}
 a.acted=true;a.moved=true}
async function doFound(u){rec({a:"f",id:u.id},u);const me=G.teams[u.team];me.off-=6;villages.push({x:u.x,y:u.y,team:u.team});u.acted=u.moved=true;puff(u.x,u.y,[P.thatch,P.clay,P.white]);
 log(u.team===ME?`Nouveau village : +${RULES.village} Offrandes par tour.`:"L'adversaire fonde un village.",u.team===ME?"ok":"ia");S_("achat");computeVis()}
function recruit(t){if(t==="af"&&G.opts.noBuy)return false;const me=G.teams[t],c=soldierCost(t),p=freeNear(me.foyer.x,me.foyer.y);if(me.off<c||!p)return false;me.off-=c;const nu=mkUnit(t,null,p[0],p[1]);if(me.vet){nu.pv++;nu.max++}if(live().some(u=>u.k==="mawulisa"&&u.team===t)){nu.pv++;nu.max++}G.units.push(nu);puff(p[0],p[1],[P[t],P.white]);if(t===ME)S_("recrute");return true}
// nouvelles dépenses du Foyer
const COST={rappel:6,soin:3,vet:8};
const oublies=t=>G.units.filter(u=>u.team===t&&u.k&&u.oubli>0);
const soinCibles=t=>{const f=G.teams[t].foyer;return live().filter(u=>u.team===t&&u.pv<u.max&&cheb(u,f)<=2)};
function rappel(t){const me=G.teams[t],u=oublies(t).sort((a,c)=>c.oubli-a.oubli)[0],p=freeNear(me.foyer.x,me.foyer.y);if(!u||!p||me.off<COST.rappel)return false;
 me.off-=COST.rappel;u.oubli=0;u.x=u.px=p[0];u.y=u.py=p[1];u.pv=u.max;u.moved=u.acted=true;u.undo=null;puff(p[0],p[1],[P[t],P.white,P.gold]);if(t===ME){S_("achat");floatAt(p[0],p[1],"De retour !",P.gold)}
 log(t===ME?`${name(u)} est rappelé${FEM.includes(u.k)?"e":""} au Foyer. ${FEM.includes(u.k)?"Elle":"Il"} agira au prochain tour.`:`L'adversaire rappelle ${name(u)} au Foyer.`,t===ME?"ok":"ia");return true}
function soin(t){const me=G.teams[t],L=soinCibles(t);if(!L.length||me.off<COST.soin||me.soinT===G.turn||t==="ak"&&G.opts.aiFoyer&&me.foyer.str<=0)return false;me.off-=COST.soin;me.soinT=G.turn;
 for(const u of L){const n=Math.min(RULES.soin,u.max-u.pv);u.pv+=n;u.heal=performance.now();u.healV=n}if(t===ME)S_("achat");log(t===ME?`Soins du Foyer : ${L.length} unité${L.length>1?"s":""} soignée${L.length>1?"s":""}.`:"L'adversaire soigne ses unités au Foyer.",t===ME?"ok":"ia");return true}
const COST_OFFR=8;
function offrande(t){const me=G.teams[t];if(!RULES.offr||me.off<COST_OFFR||me.offrT===G.turn)return false;me.off-=COST_OFFR;me.offrT=G.turn;if(t===ME)S_("achat");log(t===ME?"Offrande au récit : +2 Ferveur.":"L'adversaire fait une offrande au récit.",t===ME?"ok":"ia");addFer(t,2);return true}
function aguerrir(t){const me=G.teams[t];if(me.vet||me.off<COST.vet)return false;me.off-=COST.vet;me.vet=true;for(const u of live().filter(u=>u.team===t&&!u.k)){u.max++;u.pv++}
 if(t===ME)S_("achat");log(t===ME?"Soldats aguerris : +1 PV pour tous, maintenant et à l'avenir.":"L'adversaire aguerrit ses soldats.",t===ME?"ok":"ia");return true}
function upgrade(t){const me=G.teams[t],f=me.foyer;if(t==="ak"&&G.opts.aiFoyer)return false;if(me.off<10||f.lvl>=3)return false;me.off-=10;f.lvl++;f.str+=RULES.foyerUp;f.max+=RULES.foyerUp;if(t===ME)S_("achat");log(t===ME?`Foyer renforcé : solidité ${f.str}, +1 Offrande par tour.`:"L'adversaire renforce son Foyer.",t===ME?"ok":"ia");return true}
function invoke(t,k){const me=G.teams[t],c=invokeCost(t),p=freeNear(me.foyer.x,me.foyer.y);if(me.off<c||!p||!me.roster.includes(k))return false;
 me.off-=c;me.nInv++;me.roster=me.roster.filter(x=>x!==k);const u=mkUnit(t,k,p[0],p[1]);G.units.push(u);puff(p[0],p[1],[P.gold,P.white,P[t]]);if(t===ME||tileSeen(p[0],p[1]))S_("invoque");
 log(t===ME?`${HEROES[k].name} répond à ton appel !`:`L'adversaire invoque ${HEROES[k].name}.`,t===ME?"ok":"ia");computeVis();checkGoal();return u}
function recit(t){const me=G.teams[t];if(me.recit||ecartFer(t)<6)return false;me.recit=true;for(const u of G.units)if(u.team===t)u.cd=0;
 for(const u of live())if(u.team===t&&u.k){puff(u.x,u.y,[P.gold,P.white,P[t]]);if(t===ME)floatAt(u.x,u.y,"Pouvoir rechargé",P.gold,200)}
 if(t===ME){banner("Dernier récit",false,"Les griots racontent ta légende : tous tes pouvoirs sont rechargés");S_("invoque")}else if(!FAST)banner("Dernier récit adverse",true,"Ses pouvoirs sont rechargés");
 log(t===ME?"Dernier récit : tous tes pouvoirs sont rechargés !":"L'adversaire raconte son Dernier récit : ses pouvoirs sont rechargés.",t===ME?"ok":"ia");return true}

// ---------- les cinq états ----------
// nom, couleur, règle courte, et motif 7×7 dessiné dans une pastille au-dessus de l'unité, dans sa fiche et dans l'aide
const ETATS={
 feu:{n:"Brûlure",c:"#f08a3c",d:"−1 PV au début de son prochain tour.",g:["...#...","..##...","..###.#",".######","##.####","#...###",".#..##."]},
 fievre:{n:"Fièvre",c:"#e2504a",d:"−1 PV au début de ses tours. Passe à ses alliés collés.",g:["##...##","##.#.##","..###..",".#####.","..###..","##.#.##","##...##"]},
 lent:{n:"Ralenti",c:"#c9a05a",d:"−1 déplacement.",g:["#######",".#####.","..###..","...#...","..#.#..",".#.#.#.","#######"]},
 cloue:{n:"Immobilisé",c:"#b98ae0",d:"Ne peut pas se déplacer à son prochain tour.",g:[".#####.",".#...#.",".#...#.","#######","###.###","###.###","#######"]},
 bouclier:{n:"Bouclier",c:"#7fb8e8",d:"Prend les dégâts avant les PV.",g:["###.###","#..#..#","#..#..#","#..#..#","#..#..#",".#.#.#.","..###.."]}};
// états d'une unité, avec ce qu'il en reste
function etatsDe(u){const o=[];if(u.feu)o.push(["feu",""]);if(u.fievre)o.push(["fievre",u.fievre.t]);if(u.cloue)o.push(["cloue",""]);else if(u.toile||u.buf.some(q=>q.dep<0))o.push(["lent",""]);if(u.shield)o.push(["bouclier",u.shield.v]);return o}
// pastille de 11 px (coin en haut à gauche en x,y)
function pastille(c,k,x,y){const e=ETATS[k];c.fillStyle=P.ink;c.fillRect(x+1,y,9,11);c.fillRect(x,y+1,11,9);c.fillStyle=e.c;c.fillRect(x+1.5,y+1,8,9);c.fillRect(x+1,y+1.5,9,8);c.fillStyle=P.ink;e.g.forEach((l,j)=>{for(let i=0;i<7;i++)if(l[i]==="#")c.fillRect(x+2+i,y+2+j,1.02,1.02)})}
const etatIco=(k,px=22)=>{const c=document.createElement("canvas");c.width=c.height=44;c.className="et-i";c.style.width=c.style.height=px+"px";c.setAttribute("aria-hidden","true");const x=c.getContext("2d");x.scale(4,4);pastille(x,k,0,0);return c};
// ---------- hausses et baisses : ce qu'une unité gagne ou perd en attaque et en déplacement ----------
// une marque verte qui monte ou rouge qui descend reste à côté d'elle tant que l'effet dure ; au moment où il arrive, « +1 » s'envole au-dessus de sa tête
const HAUT="#8fe08a",BAS="#ff8a6c",VUES=new WeakMap(),AVANT=new WeakMap();let GAINS=[];
function bonusDe(u){const b={atq:0,dep:0,_atq:0,_dep:0};for(const q of u.buf)for(const k of["atq","dep"]){const n=q[k]||0;if(n>0)b[k]+=n;else b["_"+k]-=n}b._dep+=u.toile||0;return b}
// pendant l'effet d'un pouvoir : le gain se montre à l'instant où il touche l'unité, avant d'être compté
function annonce(v,g){if(AVANT.has(v))return;AVANT.set(v,g);gagne(v,g)}
function gagne(u,g){const L=[];for(const[k,i]of[["atq","Coup"],["dep","Chemin"]]){if(g[k]>0)L.push(["+"+g[k],i,HAUT]);if(g["_"+k]>0)L.push(["−"+g["_"+k],i,BAS])}for(const k of g.etats||[])L.push([ETATS[k].n,k,ETATS[k].c]);if(L.length)GAINS.push({u,L,t0:performance.now()})}
function suivreGains(){for(const u of G.units){if(u.oubli){VUES.delete(u);AVANT.delete(u);continue}const b=bonusDe(u);b.e=etatsDe(u).map(x=>x[0]).filter(k=>k!=="lent");const v=VUES.get(u);VUES.set(u,b);if(!v)continue;
  const g={etats:b.e.filter(k=>!v.e.includes(k))};let n=g.etats.length;for(const k of["atq","dep","_atq","_dep"]){g[k]=Math.max(0,b[k]-v[k]);n+=g[k]}
  if(!n)continue;const a=AVANT.get(u);if(a){AVANT.delete(u);for(const k in a)g[k]=Math.max(0,g[k]-a[k])}if(seen(u)&&!FAST)gagne(u,g)}}
const fleche=(c,x,y,haut,col)=>{c.fillStyle=col;for(let i=0;i<3;i++)c.fillRect(x+2-i,haut?y+i:y+6-i,1+2*i,1.02);c.fillRect(x+1,haut?y+3:y,3,4)};
// une plaque par sens, centrée sous la barre de vie : flèche, puis ce qui change (griffes = attaque, pas = déplacement)
function marque(c,cx,y,haut,L,t){const w=9+L.reduce((a,[,n])=>a+(n>1?14:9),0),x=Math.round(cx-w/2),col=haut?HAUT:BAS,d=reduce?0:Math.sin(t/260)*.6;c.fillStyle=P.ink;c.fillRect(x-1,y,w+2,11);c.fillRect(x,y-1,w,13);c.fillStyle=haut?"#1f4a2c":"#5a2018";c.fillRect(x,y,w,11);fleche(c,x+2,y+2+(haut?-d:d),haut,col);
 let X=x+8;for(const[icn,n]of L){c.drawImage(icoImg(icn),X,y+1,9,9);X+=9;if(n>1){c.font="8px Tiny5,monospace";c.textAlign="left";c.fillStyle=col;c.fillText(n,X,y+9);X+=5}}}
function marques(t,ox,oy){for(const u of G.units){if(u.oubli||u.hide||!seen(u))continue;const b=bonusDe(u),a=AVANT.get(u);if(a)for(const k in a)b[k]+=a[k];let y=Math.round(u.py*T+oy)+35;for(const h of[1,0]){const L=[["Coup",b[h?"atq":"_atq"]],["Chemin",b[h?"dep":"_dep"]]].filter(q=>q[1]>0);if(L.length){marque(ctx,Math.round(u.px*T+ox)+16,y,h,L,t);y+=13}}}}
function dessineGains(t,ox,oy){GAINS=GAINS.filter(g=>t-g.t0<2300);for(const g of GAINS){const e=t-g.t0,u=g.u,k=Math.min(1,e/220),a=Math.min(1,(2300-e)/400),z=(k<1?.4+.8*k:Math.max(1,1.2-(e-220)/500))*.85,X=u.px*T+ox+16,Y=u.py*T+oy-(u.k?20:4)-Math.min(1,e/500)*6;if(u.oubli||!seen(u))continue;
  ctx.save();ctx.globalAlpha=a;ctx.translate(X,Y);ctx.scale(z,z);ctx.font="11px Tiny5,'Pixelify Sans',monospace";ctx.textAlign="left";
  g.L.forEach(([txt,icn,col],i)=>{const w=Math.ceil(ctx.measureText(txt).width)+19,x=-w/2,y=-14*(g.L.length-i);ctx.fillStyle=P.ink;ctx.fillRect(x,y,w,13);ctx.fillStyle=col;ctx.fillRect(x,y+12,w,1);if(ETATS[icn])pastille(ctx,icn,x+w-13,y+.5);else ctx.drawImage(icoImg(icn),x+w-14,y,12,12);ctx.fillStyle=col;ctx.fillText(txt,x+3,y+10)});ctx.restore()}ctx.globalAlpha=1}
// dans les textes de pouvoirs, les noms d'états prennent leur couleur
const MOTS=[["feu",/brûlures?/gi],["fievre",/fièvre/gi],["lent",/ralenti(?:e?s?)\b/gi],["cloue",/immobilisé(?:e?s?)/gi],["bouclier",/boucliers?/gi]];
const colore=s=>MOTS.reduce((a,[k,r])=>a.replace(r,m=>`<b class="mot" style="--e:${ETATS[k].c}">${m}</b>`),s);

// ---------- pouvoirs : cibles, effet, et choix de l'ordinateur ----------
const inB=(x,y)=>x>=0&&y>=0&&x<W&&y<H;
const FOUDRE=4,lineTiles=(u,n=3)=>{const o=[];for(const[dx,dy]of D4)for(let i=1;i<=n;i++)if(inB(u.x+dx*i,u.y+dy*i))o.push([u.x+dx*i,u.y+dy*i]);return o};
const dirOf=(u,[x,y])=>[Math.sign(x-u.x),Math.sign(y-u.y)];
const foesOf=u=>live().filter(v=>!allie(v.team,u.team)&&vuPar(v,u.team)),friendsOf=u=>live().filter(v=>allie(v.team,u.team)&&v!==u);
// les états qui gênent une unité, et de quoi les enlever d'un coup
const malade=u=>!!(u.feu||u.fievre||u.cloue||u.toile||u.buf.some(q=>q.dep<0)),guerir=u=>{u.feu=u.cloue=u.toile=0;u.fievre=null;u.buf=u.buf.filter(q=>!(q.dep<0))};
const valKill=(v,n,perce)=>intouchable(v)?0:n*(v.k?1.4:1)+(n>=v.pv+(v.shield&&!perce?v.shield.v:0)?(v.k?9:4):0);
function shangoVictims(u,t){const[dx,dy]=dirOf(u,t);return foesOf(u).filter(v=>{for(let i=1;i<=FOUDRE;i++)if(v.x===u.x+dx*i&&v.y===u.y+dy*i)return true;return false})}
function oyaPushes(u){const occ=new Set(live().map(v=>key(v.x,v.y))),out=[];
 for(const v of foesOf(u).filter(v=>cheb(v,u)<=1&&v.k!=="asase").sort((a,c)=>cheb(c,u)-cheb(a,u))){const dx=Math.sign(v.x-u.x),dy=Math.sign(v.y-u.y);let x=v.x,y=v.y,hit=false;
  for(let s=0;s<2;s++){const X=x+dx,Y=y+dy;if(blocked(X,Y,v.team)||occ.has(key(X,Y))){hit=true;break}x=X;y=Y}occ.delete(key(v.x,v.y));occ.add(key(x,y));out.push({v,from:[v.x,v.y],to:[x,y],hit})}return out}
// la crue file sur 3 cases (le relief et un Foyer l'arrêtent) : chaque ennemi touché est repoussé d'1 case, du plus loin au plus près, puis Tano avance tant que la voie est libre
function tanoCharge(u,t){const[dx,dy]=dirOf(u,t),ts=[];for(let i=1;i<=3;i++){const X=u.x+dx*i,Y=u.y+dy*i;if(blocked(X,Y,u.team))break;ts.push([X,Y])}
 const occ=new Set(live().map(v=>key(v.x,v.y))),vs=[];occ.delete(key(u.x,u.y));
 for(const[x,y]of ts.slice().reverse()){const v=unitAt(x,y);if(!v||allie(v.team,u.team))continue;const X=x+dx,Y=y+dy;let to=null;
  if(v.k!=="asase"&&!blocked(X,Y,v.team)&&!occ.has(key(X,Y))){to=[X,Y];occ.delete(key(x,y));occ.add(key(X,Y))}vs.unshift({v,from:[x,y],to})}
 let dest=[u.x,u.y];for(const q of ts){if(occ.has(key(...q)))break;dest=q}return{ts,vs,dest,dir:[dx,dy]}}
function sasaSpot(u,v){if(man(u,v)===1)return[v.x,v.y];let best=null;for(const[dx,dy]of D4){const X=u.x+dx,Y=u.y+dy;if(blocked(X,Y,v.team)||unitAt(X,Y))continue;const d=Math.abs(X-v.x)+Math.abs(Y-v.y);if(!best||d<best[2])best=[X,Y,d]}return best?[best[0],best[1]]:[v.x,v.y]}
const POW={
 shango:{tiles:u=>lineTiles(u,FOUDRE),
  ai:u=>{let best=null;for(const[dx,dy]of D4){const t=[u.x+dx,u.y+dy];const s=shangoVictims(u,t).reduce((a,v)=>a+valKill(v,2),0);if(!best||s>best.s)best={s,t}}return best},
  run:async(u,t,hid)=>{const vs=shangoVictims(u,t);u.face=Math.sign(t[0]-u.x)||u.face;const[dx,dy]=dirOf(u,t),ts=[];for(let i=1;i<=FOUDRE;i++)if(map[u.y+dy*i]?.[u.x+dx*i])ts.push([u.x+dx*i,u.y+dy*i]);await play({k:"shango",u,vs,ts,dir:[dx,dy],dmgV:2},hid);for(const v of vs)hurt(v,2,u.team)}},
 ogun:{tiles:null,run:async(u,t,hid)=>{const al=friendsOf(u).filter(v=>cheb(v,u)<=2);await play({k:"ogun",u,al},hid);for(const v of al)v.buf.push({atq:1,feu:1,t:2});log(`Forge : ${al.length} allié${al.length>1?"s":""} +1 attaque et coups brûlants pendant 2 tours.`,u.team===ME?"ok":"ia")}},
 oshun:{tiles:u=>friendsOf(u).filter(v=>man(v,u)<=3).map(v=>[v.x,v.y]),
  run:async(u,t,hid)=>{const v=unitAt(...t);await play({k:"oshun",u,tg:v},hid);if(v){const h=Math.min(RULES.soin,v.max-v.pv);v.pv+=h;v.heal=performance.now();v.healV=h;guerir(v)}}},
 oya:{tiles:null,run:async(u,t,hid)=>{const ps=oyaPushes(u);await play({k:"oya",u,ps},hid);for(const p of ps){p.v.x=p.v.px=p.to[0];p.v.y=p.v.py=p.to[1];p.v.buf.push({dep:-1,t:2});if(p.hit)hurt(p.v,1,u.team)}}},
 yemoja:{tiles:u=>friendsOf(u).filter(v=>man(v,u)<=2).map(v=>[v.x,v.y]),
  run:async(u,t,hid)=>{const v=unitAt(...t);await play({k:"yemoja",u,tg:v,val:RULES.bouclier},hid);if(v)v.shield={v:RULES.bouclier,t:2}}},
 esu:{tiles:u=>{const o=[],occ=new Set(live().map(v=>key(v.x,v.y)));for(const a of altars){if(u.team===ME&&fogOn&&!(vis[a.y][a.x]))continue;for(const[dx,dy]of D8){const X=a.x+dx,Y=a.y+dy;if(!blocked(X,Y,u.team)&&!occ.has(key(X,Y))&&!o.some(q=>q[0]===X&&q[1]===Y))o.push([X,Y])}}return o},
  run:async(u,t,hid)=>{await play({k:"esu",u,dest:t},hid);u.x=u.px=t[0];u.y=u.py=t[1];u.buf.push({atq:1,t:2});computeVis()}},
 ochosi:{tiles:u=>foesOf(u).filter(v=>man(v,u)<=5&&(u.team!==ME||seen(v))).map(v=>[v.x,v.y]),
  run:async(u,t,hid)=>{const v=unitAt(...t);u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"ochosi",u,tg:v,dmgV:v?3+(HEROES[v.k]&&HEROES[v.k].creature?1:0):0},hid);if(v)hurt(v,3+(v.k&&HEROES[v.k].creature?1:0),u.team,true)}},
 tano:{tiles:u=>lineTiles(u),
  ai:u=>{let best=null;for(const[dx,dy]of D4){const t=[u.x+dx,u.y+dy],c=tanoCharge(u,t);if(!c.vs.length)continue;const s=c.vs.reduce((a,p)=>a+valKill(p.v,2)+(p.to?0:.5),0);if(!best||s>best.s)best={s,t}}return best},
  run:async(u,t,hid)=>{const c=tanoCharge(u,t);u.face=c.dir[0]||u.face;await play({k:"tano",u,c,dmgV:2},hid);u.x=u.px=c.dest[0];u.y=u.py=c.dest[1];
   for(const p of c.vs.slice().reverse()){hurt(p.v,2,u.team);if(p.to&&!p.v.oubli&&G.units.includes(p.v)){p.v.x=p.v.px=p.to[0];p.v.y=p.v.py=p.to[1]}else{p.v.px=p.v.x;p.v.py=p.v.y}}computeVis()}},
 yaa:{tiles:null,
  ai:u=>{const F=foesOf(u),al=friendsOf(u).filter(v=>cheb(v,u)<=2&&!v.acted&&F.some(q=>man(q,v)<=(v.k?kit(v).dep:3)+rangeOf(v)+1));return{s:al.length*1.5}},
  run:async(u,t,hid)=>{const al=[u,...friendsOf(u).filter(v=>cheb(v,u)<=2)];await play({k:"yaa",u,al},hid);for(const v of al)v.buf.push({atq:1,dep:1,t:v.team===u.team?1:2});log(`Tabouret d'or : ${al.length>1?`Yaa et ${al.length-1} allié${al.length>2?"s":""} gagnent`:"Yaa gagne"} +1 attaque et +1 déplacement ce tour.`,u.team===ME?"ok":"ia")}},
 sasabonsam:{tiles:u=>foesOf(u).filter(v=>man(v,u)<=2&&v.k!=="asase").map(v=>[v.x,v.y]),
  ai:u=>{let best=null;for(const v of foesOf(u).filter(v=>man(v,u)<=2)){const s=valKill(v,2)+(man(v,u)>1?1:0);if(!best||s>best.s)best={s,t:[v.x,v.y]}}return best},
  run:async(u,t,hid)=>{const v=unitAt(...t);if(!v)return;const to=sasaSpot(u,v);await play({k:"sasa",u,tg:v,from:[v.x,v.y],to,dmgV:2},hid);v.x=v.px=to[0];v.y=v.py=to[1];hurt(v,2,u.team)}},
 anansi:{tiles:u=>live().filter(v=>v!==u&&v.k&&v.k!=="asase"&&man(v,u)<=3).map(v=>[v.x,v.y]),
  ai:u=>{let best=null;for(const v of foesOf(u).filter(v=>v.k&&man(v,u)<=3)){const s=friendsOf(u).filter(o=>cheb(o,u)<=1).length*2.5-friendsOf(u).filter(o=>cheb(o,v)<=1).length;if(!best||s>best.s)best={s,t:[v.x,v.y]}}return best},
  run:async(u,t,hid)=>{const v=unitAt(...t);if(!v)return;const en=!allie(v.team,u.team);await play({k:"anansi",u,target:v,en},hid);const a=[u.x,u.y];u.x=u.px=v.x;u.y=u.py=v.y;v.x=v.px=a[0];v.y=v.py=a[1];if(en){v.buf.push({dep:-1,t:2});log(`${HEROES[v.k].name} est pris dans la toile : ralenti.`,u.team===ME?"ok":"ia")}computeVis()}},
 asase:{tiles:null,
  ai:u=>{const F=foesOf(u);return{s:(F.some(v=>man(v,u)<=3)?3:0)+F.filter(v=>cheb(v,u)<=1).length}},
  run:async(u,t,hid)=>{const ts=[];for(const[dx,dy]of D8){const X=u.x+dx,Y=u.y+dy;if(!inB(X,Y))continue;const c=map[Y][X];if(["grass","sav","sand","hill"].includes(c.t)&&!foyerAt(X,Y)&&!altarAt(X,Y))ts.push([X,Y])}
   const vs=foesOf(u).filter(v=>cheb(v,u)<=1&&(map[v.y][v.x].t==="forest"||ts.some(q=>q[0]===v.x&&q[1]===v.y)));await play({k:"asase",u,ts,vs},hid);for(const[X,Y]of ts){G.forests.push({x:X,y:Y,orig:map[Y][X].t,t:3,team:u.team,rac:1});map[Y][X].t="forest";redraw(X,Y)}
   for(const v of vs)v.buf.push({dep:-1,t:2});if(vs.length)log(`Racines : ${vs.length} ennemi${vs.length>1?"s":""} ralenti${vs.length>1?"s":""}.`,u.team===ME?"ok":"ia")}},
 // ----- Égypte -----
 horus:{tiles:u=>foesOf(u).filter(v=>man(v,u)<=5&&(u.team!==ME||seen(v))&&horusPose(u,v)).map(v=>[v.x,v.y]),
  ai:u=>{let best=null;for(const v of foesOf(u).filter(v=>man(v,u)<=5)){const q=horusPose(u,v);if(!q)continue;const dg=danger(u,q[0],q[1]),s=valKill(v,3)+(man(v,u)>1?.6:0)+(v.pv<=3?0:v.k?.8:0)-(dg>=u.pv?5:dg*.2);if(!best||s>best.s)best={s,t:[v.x,v.y]}}return best},
  run:async(u,t,hid)=>{const v=unitAt(...t);if(!v)return;const q=horusPose(u,v);if(!q)return;await play({k:"horus",u,tg:v,from:[u.x,u.y],to:q,dmgV:3},hid);u.x=u.px=q[0];u.y=u.py=q[1];computeVis();hurt(v,3,u.team)}},
 isis:{tiles:null,
  ai:u=>{const f=foesOf(u);let s=0;for(const v of [u,...friendsOf(u).filter(v=>cheb(v,u)<=2)])if(!v.shield&&f.some(o=>man(o,v)<=depOf(o)+rangeOf(o)))s+=v.k?1.9:1.1;return{s}},
  run:async(u,t,hid)=>{const al=[u,...friendsOf(u).filter(v=>cheb(v,u)<=2)];await play({k:"isis",u,al},hid);for(const v of al)v.shield={v:Math.max(2,v.shield?v.shield.v:0),t:2}}},
 osiris:{tiles:u=>osirisQui(u.team)?D8.map(([dx,dy])=>[u.x+dx,u.y+dy]).filter(([x,y])=>!blocked(x,y,u.team)&&!unitAt(x,y)&&!foyerAt(x,y)):friendsOf(u).filter(v=>v.pv<v.max&&man(v,u)<=3).map(v=>[v.x,v.y]),
  ai:u=>{const v=osirisQui(u.team),ts=POW.osiris.tiles(u);if(!ts.length)return null;let best=null;if(!v){for(const t of ts){const w=unitAt(...t),m=Math.min(3,w.max-w.pv),s=m*1.2+(w.k?1:0);if(m>1&&(!best||s>best.s))best={s,t}}return best}for(const t of ts){const s=7-danger(v,t[0],t[1])*.3;if(!best||s>best.s)best={s,t}}return best},
  run:async(u,t,hid)=>{const v=osirisQui(u.team),w=unitAt(...t);if(!v&&w){await play({k:"osiris",u,tg:w},hid);const h=Math.min(3,w.max-w.pv);w.pv+=h;w.heal=performance.now();w.healV=h;return}if(!v||w)return;
   const leve=()=>{if(v.oubli){v.oubli=0;v.x=v.px=t[0];v.y=v.py=t[1];v.pv=Math.ceil(v.max/2);v.buf=[];v.shield=null;v.undo=null;v.moved=v.acted=false}};await play({k:"osiris",u,dest:t,qui:v.k,v,leve},hid);leve();G.renait=v.id;
   log(`${name(v)} revient${FEM.includes(v.k)?", ramenée":", ramené"} par Osiris.`,u.team===ME?"ok":"ia");computeVis()}},
 seth:{tiles:u=>{const o=[];for(let y=u.y-3;y<=u.y+3;y++)for(let x=u.x-3;x<=u.x+3;x++)if(inB(x,y)&&man({x,y},u)<=3)o.push([x,y]);return o},
  ai:u=>{let best=null;for(const t of POW.seth.tiles(u)){const vs=sethVictimes(u,t),s=vs.reduce((a,v)=>a+valKill(v,1)+1,0);if(vs.length&&(!best||s>best.s))best={s,t}}return best},
  run:async(u,t,hid)=>{const vs=sethVictimes(u,t);u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"seth",u,at:t,vs},hid);for(const v of vs){v.buf.push({dep:-1,t:3});hurt(v,1,u.team)}}},
 anubis:{tiles:u=>foesOf(u).filter(v=>man(v,u)<=2&&pesable(v)&&(u.team!==ME||seen(v))).map(v=>[v.x,v.y]),
  ai:u=>{let best=null;for(const v of foesOf(u).filter(v=>man(v,u)<=2&&pesable(v))){const s=v.pv*(v.k?1.4:1)+(v.k?9:3.2);if(!best||s>best.s)best={s,t:[v.x,v.y]}}return best},
  run:async(u,t,hid)=>{const v=unitAt(...t);if(!v||!pesable(v))return;u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"anubis",u,tg:v,dmgV:v.pv},hid);v.shield=null;hurt(v,v.pv,u.team)}},
 sekhmet:{tiles:u=>D4.flatMap(d=>souffle(u,d)),
  ai:u=>{let best=null;for(const d of D4){const s=sekhVictimes(u,d).reduce((a,v)=>a+valKill(v,2)+(v.pv>2?.8:0),0);if(s&&(!best||s>best.s))best={s,t:[u.x+d[0],u.y+d[1]]}}return best},
  run:async(u,t,hid)=>{const d=sekhDir(u,t),vs=sekhVictimes(u,d);u.face=d[0]||u.face;await play({k:"sekhmet",u,vs,ts:souffle(u,d),dir:d,dmgV:2},hid);for(const v of vs){hurt(v,2,u.team);if(!v.oubli&&G.units.includes(v)){v.feu=1;v.feuPar=u.team}if(G.over)return}}},
 sobek:{tiles:u=>foesOf(u).filter(v=>man(v,u)<=1&&(u.team!==ME||seen(v))).map(v=>[v.x,v.y]),
  ai:u=>{let best=null;for(const v of foesOf(u).filter(v=>man(v,u)<=1)){const s=valKill(v,3)+(v.pv>3?1:0);if(!best||s>best.s)best={s,t:[v.x,v.y]}}return best},
  run:async(u,t,hid)=>{const v=unitAt(...t);if(!v)return;u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"sobek",u,tg:v,dmgV:3},hid);hurt(v,3,u.team);if(!v.oubli)v.cloue=2}},
 // ----- Vodun -----
 heviosso:{tiles:u=>{const o=[];for(let y=u.y-4;y<=u.y+4;y++)for(let x=u.x-4;x<=u.x+4;x++)if(inB(x,y)&&man({x,y},u)<=4&&(x!==u.x||y!==u.y)&&!foyerAt(x,y)&&!(G.orages||[]).some(o=>o.x===x&&o.y===y))o.push([x,y]);return o},
  ai:u=>{let best=null;const L=foesOf(u);if(!L.some(v=>man(v,u)<=6))return null;for(const t of POW.heviosso.tiles(u)){let s=0;for(const v of L){const d=cheb(v,{x:t[0],y:t[1]});if(d>1)continue;const a=altarAt(v.x,v.y);s+=valKill(v,d?2:4)*(a?.65:.5)}if(s&&(!best||s>best.s))best={s,t}}return best},
  run:async(u,t,hid)=>{u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"heviosso",u,at:t},hid&&!tileSeen(...t));(G.orages=G.orages||[]).push({x:t[0],y:t[1],team:u.team,par:u.id})}},
 sakpata:{tiles:u=>foesOf(u).filter(v=>man(v,u)<=4&&!v.fievre&&(u.team!==ME||seen(v))).map(v=>[v.x,v.y]),
  ai:u=>{let best=null;for(const v of foesOf(u).filter(v=>man(v,u)<=4&&!v.fievre)){const n=live().filter(o=>o!==v&&allie(o.team,v.team)&&cheb(o,v)<=1).length,s=valKill(v,3)*.75+n*1.4;if(!best||s>best.s)best={s,t:[v.x,v.y]}}return best},
  run:async(u,t,hid)=>{const v=unitAt(...t);if(!v)return;u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"sakpata",u,tg:v},hid);v.fievre={t:3,par:u.team}}},
 legba:{tiles:u=>{const o=[];for(let y=u.y-3;y<=u.y+3;y++)for(let x=u.x-3;x<=u.x+3;x++)if(inB(x,y)&&man({x,y},u)<=3&&murLibre(x,y))o.push([x,y]);return o},
  ai:u=>{const buts=[...altars.filter(a=>allie(a.team,u.team)),G.teams[u.team].foyer],ch=[];for(const v of foesOf(u)){if(man(v,u)>8)continue;let b=null;for(const q of buts){const d=distMap(q.x,q.y)[v.y][v.x];if(d<99&&(!b||d<b.d))b={d,q}}if(b&&b.d>0&&b.d<=9)ch.push({v,c:new Set(chemin(v,b.q.x,b.q.y).slice(0,5).map(q=>key(...q)))})}
   if(!ch.length)return null;let best=null;for(const t of POW.legba.tiles(u)){const m=murs(u,t);let s=0;for(const{v,c}of ch)if(m.some(q=>c.has(key(...q))))s+=v.k?2.4:1.6;if(s&&(!best||s>best.s))best={s,t}}return best},
  run:async(u,t,hid)=>{const m=murs(u,t);u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"legba",u,ts:m,at:t},hid);G.portes=(G.portes||[]).filter(p=>!m.some(q=>q[0]===p.x&&q[1]===p.y));for(const[x,y]of m)G.portes.push({x,y,team:u.team,t:2})}},
 mamiwata:{tiles:u=>miroirs(u).filter(v=>u.team!==ME||seen(v)).map(v=>[v.x,v.y]),
  ai:u=>{let best=null;for(const v of miroirs(u)){if(!allie(v.team,u.team)&&!vuPar(v,u.team))continue;const q=POW[v.k].ai&&POW[v.k].ai(u);if(q&&q.s&&(POW[v.k].tiles?q.t:true)&&(!best||q.s>best.s))best={s:q.s,t:[v.x,v.y,...(POW[v.k].tiles?q.t:[])]}}return best},
  run:async(u,t,hid)=>{const v=unitAt(t[0],t[1]);if(!v||!v.k||v.k==="mamiwata")return;const k=v.k;await play({k:"mamiwata",u,tg:v},hid);u.pose="pouvoir";log(`Le miroir copie ${name(v)} : ${HEROES[k].pow}.`,u.team===ME?"ok":"ia");if(!hid)S_("pouvoir",k);await POW[k].run(u,t.length>2?[t[2],t[3]]:null,hid)}},
 gu:{tiles:null,ai:u=>({s:foesOf(u).filter(v=>cheb(v,u)<=1).reduce((a,v)=>a+valKill(v,3),0)}),
  run:async(u,t,hid)=>{const vs=foesOf(u).filter(v=>cheb(v,u)<=1);await play({k:"gu",u,vs},hid);for(const v of vs){hurt(v,3,u.team);if(G.over)return}}},
 dan:{tiles:u=>D4.flatMap(d=>arcVers(u,d)),
  ai:u=>{let best=null;const al=[u,...friendsOf(u).filter(v=>man(v,u)<=4&&!v.acted)];for(const d of D4){const p=arcVers(u,d);if(p.length<3||p.every(([x,y])=>passable(x,y)&&map[y][x].t!=="river"&&(COUT[map[y][x].t]||1)===1))continue;const e=[...p].reverse().find(([x,y])=>passable(x,y));if(!e||man({x:e[0],y:e[1]},u)<3)continue;let s=0;for(const v of al){let g=0;for(const a of altars)if(!allie(a.team,u.team)){const D=distMap(a.x,a.y);g=Math.max(g,Math.min(8,D[v.y][v.x]-D[e[1]][e[0]]-man(v,u)))}s+=g*.3}if(!best||s>best.s)best={s,t:p[0]}}return best},
  run:async(u,t,hid)=>{const p=arcVers(u,D4.find(d=>arcVers(u,d).some(q=>q[0]===t[0]&&q[1]===t[1]))||[1,0]);u.face=Math.sign(t[0]-u.x)||u.face;await play({k:"dan",u,ts:p},hid);G.ponts=(G.ponts||[]).filter(o=>!p.some(q=>q[0]===o.x&&q[1]===o.y));const n=(G.nPont=(G.nPont||0)+1);p.forEach(([x,y],i)=>G.ponts.push({x,y,team:u.team,t:2,n,i,l:p.length,dx:Math.sign(p[0][0]-u.x),dy:Math.sign(p[0][1]-u.y)}))}},
 mawulisa:{tiles:null,ai:u=>u.soleil?{s:foesOf(u).filter(v=>cheb(v,u)<=2).reduce((a,v)=>a+valKill(v,1)+.9,0)}:{s:[u,...friendsOf(u).filter(v=>cheb(v,u)<=2)].reduce((a,v)=>a+Math.min(2,v.max-v.pv)*(v.k?1.4:1.1),0)},
  run:async(u,t,hid)=>{const so=!!u.soleil,vs=so?foesOf(u).filter(v=>cheb(v,u)<=2):[u,...friendsOf(u).filter(v=>cheb(v,u)<=2)];await play({k:"mawulisa",u,vs,so},hid);u.soleil=!so;
   for(const v of vs){if(so){hurt(v,1,u.team);if(!v.oubli&&G.units.includes(v)){v.feu=1;v.feuPar=u.team}if(G.over)return}else{const h=Math.min(2,v.max-v.pv);if(h>0){v.pv+=h;v.heal=performance.now();v.healV=h}}}}}
};
// Vodun : calculs partagés entre le pouvoir, l'aperçu et l'ordinateur
const murLibre=(x,y)=>inB(x,y)&&passable(x,y)&&!foyerAt(x,y)&&!unitAt(x,y);
// la case choisie et ses deux côtés, en travers du regard de Legba
const murs=(u,t)=>{const h=Math.abs(t[0]-u.x)>=Math.abs(t[1]-u.y);return[t,h?[t[0],t[1]-1]:[t[0]-1,t[1]],h?[t[0],t[1]+1]:[t[0]+1,t[1]]].filter(q=>murLibre(...q))};
const arcVers=(u,[dx,dy])=>{const o=[];for(let i=1;i<=4;i++){const x=u.x+dx*i,y=u.y+dy*i;if(!inB(x,y)||foyerAt(x,y))break;o.push([x,y])}return o};
// Légendes dont le pouvoir peut servir d'ici ; COPIE : celle que le joueur vient de choisir
let COPIE=null;const miroirs=u=>live().filter(v=>v!==u&&v.k&&v.k!=="mamiwata"&&man(v,u)<=3&&(!POW[v.k].tiles||POW[v.k].tiles(u).length)),pk=u=>u&&COPIE&&COPIE.id===u.id?COPIE.k:u&&u.k;
// Égypte : calculs partagés entre le pouvoir, l'aperçu et l'ordinateur
const PESEE=4,pesable=v=>v.pv<=PESEE+(v.feu||v.fievre?1:0)&&!intouchable(v);
function horusPose(u,v){let best=null;for(const[dx,dy]of D4){const x=v.x+dx,y=v.y+dy;if(x===u.x&&y===u.y)return[x,y];if(!inB(x,y)||blocked(x,y,u.team)||foyerAt(x,y)||unitAt(x,y))continue;const d=man({x,y},u);if(!best||d<best[2])best=[x,y,d]}return best&&[best[0],best[1]]}
const osirisQui=t=>oublies(t).filter(u=>u.k!=="osiris").sort((a,c)=>c.oubli-a.oubli)[0];
const sethVictimes=(u,t)=>foesOf(u).filter(v=>cheb(v,{x:t[0],y:t[1]})<=1);
const souffle=(u,[dx,dy])=>[[1,0],[2,-1],[2,0],[2,1]].map(([a,b])=>[u.x+dx*a+(dx?0:b),u.y+dy*a+(dy?0:b)]).filter(([x,y])=>inB(x,y));
const sekhDir=(u,t)=>D4.find(d=>souffle(u,d).some(q=>q[0]===t[0]&&q[1]===t[1]))||[1,0];
const sekhVictimes=(u,d)=>{const z=souffle(u,d);return foesOf(u).filter(v=>z.some(q=>q[0]===v.x&&q[1]===v.y))};
// pouvoirs simples côté ordinateur pour les Orishas (utile si on inverse les camps plus tard)
POW.oshun.ai=u=>{let best=null;for(const v of friendsOf(u).filter(v=>man(v,u)<=3)){const m=Math.min(3,v.max-v.pv),e=(v.feu?1.2:0)+(v.fievre?2.4:0)+(v.cloue?1.5:0);if(m+e<2)continue;const sc=m*1.3+e+(v.k?1:0);if(!best||sc>best.s)best={s:sc,t:[v.x,v.y]}}return best};
POW.yemoja.ai=u=>{let best=null;for(const v of friendsOf(u).filter(v=>man(v,u)<=2&&!v.shield)){const th=foesOf(u).filter(f=>man(f,v)<=3).length;if(!th)continue;const sc=th*1.2+(v.k?1.5:0);if(!best||sc>best.s)best={s:sc,t:[v.x,v.y]}}return best};
POW.ochosi.ai=u=>{let best=null;for(const v of foesOf(u).filter(v=>man(v,u)<=5)){const sc=valKill(v,3+(v.k&&HEROES[v.k].creature?1:0),true)+(v.shield?1:0);if(!best||sc>best.s)best={s:sc,t:[v.x,v.y]}}return best};
POW.esu.ai=u=>{const ts=POW.esu.tiles(u);let best=null;for(const a of altars.filter(a=>!allie(a.team,u.team))){if(man(a,u)<=depOf(u)+1)continue;for(const t of ts){if(cheb({x:t[0],y:t[1]},a)>1)continue;const sc=(a.v>1?5:4)-danger(u,t[0],t[1])*.5;if(!best||sc>best.s)best={s:sc,t}}}return best};
for(const k of ["ogun","oya"])POW[k].ai=u=>({s:k==="oya"?oyaPushes(u).length*2.4:friendsOf(u).filter(v=>cheb(v,u)<=2).length*1.5});
async function doPower(u,t){rec({a:"p",id:u.id,t:t||null},u);ACTEUR=u;stat("pouvoir",u.k);if(u.team===ME&&human(ME))voir("pouvoir");const h=HEROES[u.k],hid=u.team!==ME&&!vis2(u);if(t&&t[0]!==u.x)u.face=Math.sign(t[0]-u.x);u.pose="pouvoir";COPIE=null;
 const ciel=!hid&&!!window.FabulaVodun&&FINES.includes(u.k);if(!hid){if(ciel)panCiel(u.x,u.y,t&&t[1]>u.y?(t[1]-u.y)*T:0);else panTo(u.x,u.y);S_("cutin");await cutin(u.k);S_("pouvoir",u.k)}
 log(`${h.name} : ${h.pow}.`,u.team===ME?"ok":"ia");try{await POW[u.k].run(u,t,hid)}finally{if(ciel){cielOn=false;$("partie").classList.remove("ciel");panTo(u.x,u.y)}}u.pose=null;u.cd=h.cd;u.acted=true;u.moved=true;computeVis()}

// ---------- ordinateur ----------
const dcache=new Map();
// guides des premières parties (3 premières parties rapides, et toujours dans les missions)
function guide(){if(!G||ECO())return false;if(G.opts.mission)return true;let n=0;try{n=+localStorage.getItem("fabula-nparties")||0}catch(e){}return n<=3}
// ennemis visibles qui pourront attaquer le Foyer au prochain tour
// tension de la musique : Foyer menacé, fin de partie proche, Ferveur près du but
function musiqueTension(){if(!window.MUSIC||!G)return;if(G.over){MUSIC.tension(0);return}const fs=CAMPS().map(ferEq);let x=0;
 try{if(menaces(ME).length)x=1}catch(e){}{const m=x===1&&G.cur===ME&&human(ME);if(m&&!G.alerteVue){G.alerteVue=true;S_("alerte")}if(!m&&G.cur===ME)G.alerteVue=false}if(x<1&&(G.turn>=MAXT-2||Math.max(...fs)>=WIN*.75))x=.6;if(x<.6&&G.turn>=4&&live().some(u=>!allie(u.team,ME)&&seen(u)&&live().some(v=>v.team===ME&&cheb(u,v)<=2)))x=.35;MUSIC.tension(x)}
function menaces(tm,foes){const f=G.teams[tm].foyer,d=distMap(f.x,f.y);return (foes||live().filter(v=>!allie(v.team,tm)&&inB(v.x,v.y)&&seen(v))).filter(v=>inB(v.x,v.y)&&d[v.y][v.x]<=depOf(v)+rangeOf(v)).sort((a,c)=>d[a.y][a.x]-d[c.y][c.x])}
function chemin(u,x,y){const d=distMap(x,y),out=[];let cx=u.x,cy=u.y;for(let i=0;i<40&&d[cy][cx]>0;i++){let b=null;for(const[dx,dy]of D4){const nx=cx+dx,ny=cy+dy;if(inB(nx,ny)&&d[ny][nx]<d[cy][cx]&&(!b||d[ny][nx]<d[b[1]][b[0]]))b=[nx,ny]}if(!b)break;cx=b[0];cy=b[1];out.push(b)}return out}
function distMap(x,y){const k=key(x,y);if(dcache.has(k))return dcache.get(k);const d=[...Array(H)].map(()=>Array(W).fill(99)),q=[[x,y]];d[y][x]=0;
 while(q.length){const[cx,cy]=q.shift();for(const[dx,dy]of D4){const X=cx+dx,Y=cy+dy;if(!passable(X,Y))continue;const t=map[Y][X].t,nd=d[cy][cx]+(t==="river"?2:COUT[t]||1);if(nd>=d[Y][X])continue;d[Y][X]=nd;q.push([X,Y])}}dcache.set(k,d);return d}
function objectives(u){const tm=u.team,me=G.teams[tm],foe=G.teams[other(tm)],o=[],myN=live().filter(v=>v.team===tm).length;
 for(const a of altars)if(!allie(a.team,tm))o.push([a.x,a.y,a.team?8:7]);
 for(const v of villages)if(!allie(v.team,tm))o.push([v.x,v.y,5]);
 o.push([foe.foyer.x,foe.foyer.y,4+(foe.foyer.str<=8?6:0)+(foe.foyer.str===0?20:0)+(myN>=6?4:0)+(G.turn>=10?3:0)+(ecartFer(tm)>=6?5:0)+(siege(tm)?SIEGE.obj:0)]);
 {const g=G.opts.goal;if(G.tab){const p=G.units.find(porteur);if(!p)o.push([G.tab.x,G.tab.y,tm==="af"?16:10]);else if(p===u)o.push(tm==="af"?[G.but[0],G.but[1],26]:[me.foyer.x,me.foyer.y,24]);else if(p.team!==tm&&(tm==="af"||vuPar(p,tm)))o.push([p.x,p.y,tm==="af"?16:10])}if(g){const c=g.type==="proteger"&&tm==="ak"&&live().find(v=>v.team==="af"&&v.k===g.k&&vuPar(v,tm));if(c)o.push([c.x,c.y,9]);
  if(g.type==="forge"){const f=forge();if(!(f.team===tm&&live().some(v=>v!==u&&v.team===tm&&v.x===f.x&&v.y===f.y)))o.push([f.x,f.y,tm==="af"?16:9])}if(tm==="af"){if(g.type==="parcours"&&u.k===g.k&&etape())o.push([etape().x,etape().y,40]);if((g.type==="rejoindre"||g.type==="course")&&u.k===g.k)o.push([lieu().x,lieu().y,g.type==="course"?26:16]);if(g.type==="foyer")o.push([foe.foyer.x,foe.foyer.y,14]);if(g.type==="affaiblir"){const v=chef();if(v&&!intouchable(v))o.push([v.x,v.y,14]);else if(g.foyer)o.push([foe.foyer.x,foe.foyer.y,12])}if(g.type==="collecte")altars.forEach((a,i)=>{if(!(G.coll||[]).includes(i))o.push([a.x,a.y,11])})}}}
 const threat=foesOf(u).filter(v=>man(v,me.foyer)<=5);for(const v of threat)o.push([v.x,v.y,9]);
 if(u.k||(ECO()&&foe.foyer.absent))for(const v of foesOf(u))o.push([v.x,v.y,u.pv*2>u.max?5:2]);
 return o}
// IA « Normale » : passer au siège du Foyer adverse quand la course à la Ferveur est perdue ou que l'armée est nettement plus forte
const SIEGE={obj:14,force:1.1,atq:1.5};
function naive(tm){return diffDe(tm)==="facile"}
function forceOf(tm){return live().filter(u=>u.team===tm).reduce((s0,u)=>s0+u.pv+2*atqOf(u)+(u.k?3:0),0)}
function siege(tm){if(naive(tm)||G.opts.goal&&!(G.opts.goal.type==="foyer"&&tm==="af"))return false;const c=G.siegeT;if(c&&c.t===G.turn&&c.tm===tm)return c.v;
 const me=G.teams[tm],foe=G.teams[other(tm)],ttw=t=>{const f=ferIncEq(t);return f>0?(WIN-ferEq(t))/f:99};
 const v=foe.foyer.str<=8||ttw(other(tm))+1<ttw(tm)||forceOf(tm)>=forceOf(other(tm))*SIEGE.force;G.siegeT={t:G.turn,tm,v};return v}
function objScore(x,y,obs){let s=-1e9;for(const[ox,oy,v]of obs){const d=distMap(ox,oy)[y][x];s=Math.max(s,v-.55*d)}return s}
function danger(u,x,y){let sum=0;for(const v of foesOf(u)){const d=Math.abs(v.x-x)+Math.abs(v.y-y);if(d<=depOf(v)+rangeOf(v))sum+=atqOf(v)}for(const o of G.orages||[])if(!allie(o.team,u.team)&&cheb(o,{x,y})<=1)sum+=o.x===x&&o.y===y?8:4;return sum}
function bestAttack(u,x,y){let best=null;for(const tg of targetsFrom(u,x,y,false)){let s;
 if(tg.foyer){const n=Math.max(1,atqOf(u)),f=G.teams[tg.foyer].foyer;s=n*1.8*(siege(u.team)?SIEGE.atq:1)+(f.str<=n?14:0)}
 else{const v=tg.v,ox=u.x,oy=u.y;if(intouchable(v))continue;u.x=x;u.y=y;const n=dmgCalc(u,v);u.x=ox;u.y=oy;s=valKill(v,n);const dies=n>=v.pv+(v.shield?v.shield.v:0);
  if(rangeOf(u)===1&&!dies){const r=riposteOf(v);s-=r>=u.pv?(u.k?9:3):r*.6}}
 if(!best||s>best.s)best={s,tg}}return best}
async function aiTurn(tm="ak"){const me=G.teams[tm],g0=G,on=ONL();if(on)IA_EN=g0;dcache.clear();await sleep(reduce?200:700);if(!G||G!==g0||G.over)return;
 if(tm==="ak"&&G.opts.aiSleep>=G.turn){endTurn(tm);return}
 if(ecartFer(tm)>=6&&live().some(u=>u.team===tm&&u.k&&u.cd>1))recit(tm);
 // Foyer : invoquer, recruter, renforcer
 if(!(tm==="ak"&&G.opts.aiNoBuy))while(me.roster.length&&me.off>=invokeCost(tm)){if(!invoke(tm,me.roster[0]))break;await sleep(250);if(G!==g0)return}
 if(!(tm==="ak"&&G.opts.aiNoBuy)){while(oublies(tm).length&&oublies(tm)[0].oubli>=1&&me.off>=COST.rappel){if(!rappel(tm))break}
  if(soinCibles(tm).reduce((a,u)=>a+u.max-u.pv,0)>=3)soin(tm);
  if(!me.vet&&me.off>=COST.vet+4&&live().filter(u=>u.team===tm&&!u.k).length>=4)aguerrir(tm)}
 if(!(tm==="ak"&&G.opts.aiNoBuy)&&RULES.offr&&me.off>=(STRAT[tm]==="econome"?COST_OFFR:COST_OFFR+6))offrande(tm);
 const sold=()=>live().filter(u=>u.team===tm&&!u.k).length,sty=STYLES[STRAT[tm]],wantV=villages.filter(v=>v.team===tm).length<(sty?sty.villages:4);
 if(sty&&sty.renforce&&!(tm==="ak"&&G.opts.aiNoBuy)&&me.off>=10&&me.foyer.lvl<3&&G.turn>=3)upgrade(tm);
 if(!(tm==="ak"&&G.opts.aiNoBuy)&&me.off>=14&&me.foyer.lvl<3&&G.turn>=7)upgrade(tm);
 if(!(tm==="ak"&&G.opts.aiNoBuy))while(sold()<Math.min(diffDe(tm)==="facile"?6:10,Math.round((2+Math.floor(G.turn/2))*(STYLES[STRAT[tm]]?STYLES[STRAT[tm]].recrute:1)))&&me.off>=soldierCost(tm)+(wantV&&sold()>=3?6:0)){if(!recruit(tm))break}
 updatePanel();
 const order=live().filter(u=>u.team===tm&&!u.acted).sort((a,c)=>(c.k?1:0)-(a.k?1:0)||Math.min(...foesOf(a).map(v=>man(v,a)),99)-Math.min(...foesOf(c).map(v=>man(v,c)),99));
 for(const u of order){if(!G||G!==g0||G.over)return;if(u.oubli||!G.units.includes(u)||u.acted)continue;if(on)busy=true;try{await aiUnit(u)}finally{if(on&&G===g0)busy=false}if(G&&G.renait){const v=G.units.find(o=>o.id===G.renait);G.renait=null;if(v&&!order.slice(order.indexOf(u)+1).includes(v))order.push(v)}if(on&&G===g0)FabulaEnLigne.change(true);await sleep(reduce?50:160)}
 if(G&&G===g0&&!G.over)endTurn(tm)}
// note d'une case pour l'IA, détaillée (utilisée aussi par le mode développeur)
function tileScore(u,x,y,obs){const d={};let s=d.objectif=objScore(x,y,obs);
 const a=altarAt(x,y);if(a&&!allie(a.team,u.team)){s+=6;d.autel=6}const vl=villageAt(x,y);if(vl&&!allie(vl.team,u.team)){s+=4;d.village=4}
 const at=bestAttack(u,x,y);if(at&&at.s>0){s+=at.s*1.6;d.attaque=at.s*1.6}
 const dg=danger(u,x,y),pen=dg>=u.pv?(u.k?5:1.5):dg*.25;if(pen){s-=pen;d.danger=-pen}
 if(!u.k&&G.teams[u.team].off>=6&&villages.filter(v=>v.team===u.team).length<vMax(u.team)){const ox=u.x,oy=u.y;u.x=x;u.y=y;if(canFound(u)){s+=3.2;d.fonder=3.2}u.x=ox;u.y=oy}
 if(map[y][x].t==="forest"){s+=.4;d.foret=.4}if(diffDe(u.team)==="difficile"&&dg>=u.pv){const q=u.k?3:1;s-=q;d.prudence=-q}
 const sty=STYLES[STRAT[u.team]];if(sty){const q=sty.tile(u,x,y,d);if(q){s+=q;d.style=q}}return{s,d}}
// personnalités d'IA : un bonus par case et quelques choix d'achat
const STRAT={af:null,ak:null},vMax=t=>STYLES[STRAT[t]]?Math.max(5,STYLES[STRAT[t]].villages):5;
const nearAlly=(t,x,y,r)=>altars.some(a=>a.team===t&&Math.abs(a.x-x)+Math.abs(a.y-y)<=r)||Math.abs(G.teams[t].foyer.x-x)+Math.abs(G.teams[t].foyer.y-y)<=r;
const STYLES={
 fonceur:{txt:"attaque le Foyer adverse dès le début",tile:(u,x,y,d)=>{const f=G.teams[other(u.team)].foyer,dd=distMap(f.x,f.y)[y][x];return Math.max(0,9-.45*dd)+(d.danger?-d.danger*.5:0)},recrute:1.3,villages:2},
 econome:{txt:"fonde des villages et renforce son Foyer, se bat peu",tile:(u,x,y,d)=>(d.fonder?3:0)+(d.village?2:0)-(d.attaque?d.attaque*.4:0)+(d.danger?d.danger*.6:0),recrute:.8,villages:7,renforce:true},
 prudent:{txt:"tient ses autels et son Foyer, évite les risques",tile:(u,x,y,d)=>{const a=altarAt(x,y);return (a&&a.team===u.team?3:nearAlly(u.team,x,y,1)?1.5:0)+(d.danger?d.danger*1.2:0)},recrute:1,villages:4},
 chasseur:{txt:"traque les Légendes adverses",tile:(u,x,y,d)=>{let b=d.attaque?d.attaque*.6:0;let m=99;for(const v of live())if(!allie(v.team,u.team)&&v.k)m=Math.min(m,Math.abs(v.x-x)+Math.abs(v.y-y));return b+(u.k?Math.max(0,4-.4*m):0)},recrute:1.1,villages:3}};
async function aiUnit(u){const obs=objectives(u),P0=POW[u.k];
 const powNow=u.k&&u.cd===0&&P0&&P0.ai?P0.ai(u):null;
 const easy=diffDe(u.team)==="facile",hard=diffDe(u.team)==="difficile";
 if(powNow&&powNow.s>=(easy?6:4)){await doPower(u,powNow.t);return}
 const R=u.moved?{dest:new Set(),prev:new Map()}:reachOf(u);let best=null;
 for(const k of [key(u.x,u.y),...R.dest]){const[x,y]=k.split(",").map(Number);const s=tileScore(u,x,y,obs).s+(easy?Math.random()*6:0);if(!best||s>best.s)best={s,x,y}}
 if(best&&(best.x!==u.x||best.y!==u.y))await doMove(u,best.x,best.y,R);if(G.over||u.oubli)return;
 const pw=u.k&&u.cd===0&&P0&&P0.ai?P0.ai(u):null,at=bestAttack(u,u.x,u.y);
 if(pw&&pw.s>=(easy?5:3)&&(!at||pw.s>=at.s))await doPower(u,pw.t);
 else if(at&&at.s>0)await doAttack(u,at.tg);
 else if(canFound(u)&&villages.filter(v=>v.team===u.team).length<vMax(u.team))await doFound(u);
 else if(DEFRICHE.includes(u.k)&&!naive(u.team)){const d=defrAI(u,obs);if(d){stat("defr",u.k);await doDefr(u,d[0],d[1])}}
 u.acted=true}
// Ogun abat une forêt qui lui barre la route vers son objectif, ou qui cacherait un ennemi près de ses autels
function defrAI(u,obs){let best=null;const goal=obs.reduce((b,o)=>!b||o[2]-.55*distMap(o[0],o[1])[u.y][u.x]>b[2]-.55*distMap(b[0],b[1])[u.y][u.x]?o:b,null);
 for(const[x,y]of forestsNear(u)){let sc=0;if(goal){const dm=distMap(goal[0],goal[1]);if(dm[y][x]<dm[u.y][u.x])sc+=1}
  if(altars.some(a=>a.team===u.team&&cheb(a,{x,y})<=1)||cheb(G.teams[u.team].foyer,{x,y})<=2)sc+=1.5;if(!best||sc>best.sc)best={sc,x,y}}
 return best&&best.sc>=1?[best.x,best.y]:null}

// ---------- joueur : interface de jeu ----------
const ICO=window.FABULA_ICONS2||{},SPR=window.FABULA_SPRITE;
const icoCache={};function icoImg(n){if(!icoCache[n]&&SPR&&ICO[n])icoCache[n]=SPR(16,ICO[n].d);return icoCache[n]}
function ico(n){const c=document.createElement("canvas");c.width=c.height=16;const s=icoImg(n);if(s)c.getContext("2d").drawImage(s,0,0,16,16);c.setAttribute("aria-hidden","true");return c}
function paintIco(c,n){c.width=c.height=16;const s=icoImg(n);if(s)c.getContext("2d").drawImage(s,0,0,16,16)}
const locked=()=>!G||G.over||busy||G.cur!==ME||!mainLibre();
const POW_AREA={ogun:u=>ring(u,2),oya:u=>ring(u,1),yaa:u=>ring(u,2),asase:u=>ring(u,1),isis:u=>ring(u,2),gu:u=>ring(u,1),mawulisa:u=>ring(u,2)};
// cases touchées quand on vise une case (surlignées au survol)
const zoneVisee=(u,t)=>{const k=pk(u);return k==="legba"?murs(u,t):k==="dan"?arcVers(u,D4.find(d=>arcVers(u,d).some(q=>q[0]===t[0]&&q[1]===t[1]))||[1,0]):k==="heviosso"?[t,...D8.map(([dx,dy])=>[t[0]+dx,t[1]+dy])].filter(q=>inB(...q)):k==="shango"||k==="tano"?(([dx,dy])=>[1,2,3,4].slice(0,k==="shango"?FOUDRE:3).map(i=>[u.x+dx*i,u.y+dy*i]))(dirOf(u,t)):k==="seth"?[t,...D8.map(([dx,dy])=>[t[0]+dx,t[1]+dy])].filter(q=>inB(...q)):k==="sekhmet"?souffle(u,sekhDir(u,t)):[t]};
function ring(u,r){const o=[];for(let dy=-r;dy<=r;dy++)for(let dx=-r;dx<=r;dx++)if((dx||dy)&&inB(u.x+dx,u.y+dy))o.push([u.x+dx,u.y+dy]);return o}
// ---------- aperçu d'une attaque ou d'un pouvoir ----------
// à la souris : la case survolée ; au doigt : la case touchée une première fois (VISE), un second toucher confirme
const POW_AP=new Set(["shango","ochosi","tano","sasabonsam","horus","seth","anubis","sekhmet","sobek","heviosso","sakpata","legba","dan"]);
const uniteVue=(x,y)=>G.units.find(u=>!u.oubli&&u.x===x&&u.y===y&&seen(u)),foyVu=(x,y)=>{const f=foyerAt(x,y);return f&&(f===ME||!fogOn||explored[y][x])?f:null};
// le toit d'un Foyer dépasse sur la case du dessus
const caseVisee=(x,y)=>!uniteVue(x,y)&&!foyVu(x,y)&&inB(x,y+1)&&foyVu(x,y+1)&&!(sel&&sel.reach&&sel.reach.dest.has(key(x,y)))?y+1:y;
const viser=(u,x,y)=>{const m=mode||"";if(!REG.confirmAtq||VISE&&VISE.u===u&&VISE.m===m&&VISE.ux===u.x&&VISE.uy===u.y&&VISE.x===x&&VISE.y===y){VISE=null;return true}VISE={u,m,ux:u.x,uy:u.y,x,y};infoCase=null;S_("select");updatePanel();return false};
// effet de n dégâts sur une unité, bouclier compris
function effet(v,n,perce){if(intouchable(v))return{v,x:v.x,y:v.y,n,b:0,p:0,mort:false,reste:v.pv,prot:true};const b=v.shield&&!perce?Math.min(v.shield.v,n):0,p=Math.min(v.pv,n-b);return{v,x:v.x,y:v.y,n,b,p,mort:p>=v.pv,reste:v.pv-p}}
function apercu(){if(VISE&&(VISE.u!==sel||VISE.m!==(mode||"")||VISE.ux!==VISE.u.x||VISE.uy!==VISE.u.y||VISE.u.acted))VISE=null;
 if(!G||G.over||busy||G.cur!==ME||!sel||sel.team!==ME||sel.oubli||sel.acted)return null;const u=sel;
 const K=pk(u);if(mode==="powself")return K==="gu"?{u,pow:true,L:foesOf(u).filter(v=>seen(v)&&cheb(v,u)<=1).map(v=>effet(v,3)),vide:"Personne à toucher autour de Gu."}:K==="mawulisa"&&u.soleil?{u,pow:true,L:foesOf(u).filter(v=>seen(v)&&cheb(v,u)<=2).map(v=>effet(v,1)),vide:"Aucun ennemi à 2 cases ou moins."}:K==="mawulisa"?{u,pow:true,L:[],vide:"Lune : rend 2 PV à elle et à ses alliés à 2 cases ou moins."}:K==="oya"?{u,pow:true,L:oyaPushes(u).map(q=>({...effet(q.v,q.hit?1:0),pousse:true}))}:null;
 const c=VISE?[VISE.x,VISE.y]:hover;if(!c||!inB(...c))return null;const x=c[0],y=VISE?c[1]:caseVisee(x,c[1]);
 if(mode==="pow"){if(!POW_AP.has(K)||!powTiles||!powTiles.some(q=>q[0]===x&&q[1]===y))return null;const A={u,pow:true,x,y,fixe:!!VISE,L:[]};
  if(K==="heviosso"){A.L=foesOf(u).filter(v=>seen(v)&&cheb(v,{x,y})<=1).map(v=>effet(v,v.x===x&&v.y===y?4:2));A.avant="Au début de ton prochain tour, s'ils ne bougent pas : ";A.vide="La foudre tombera ici au début de ton prochain tour. Personne dans la zone pour l'instant."}
  else if(K==="sakpata"){const v=uniteVue(x,y);A.vide=v?`${name(v)} : fièvre, −1 PV par tour pendant 3 tours. Elle gagne ses alliés collés à ${FEM.includes(v.k)?"elle":"lui"}.`:""}
  else if(K==="legba"){const n=murs(u,[x,y]).length;A.vide=n>1?`Ferme ces ${n} cases aux ennemis pendant 2 tours.`:"Ferme cette case aux ennemis pendant 2 tours."}
  else if(K==="dan")A.vide=`Pont de ${zoneVisee(u,[x,y]).length} cases pour tes unités, pendant 2 tours.`;
  else if(K==="shango")A.L=shangoVictims(u,[x,y]).map(v=>effet(v,2));
  else if(K==="seth")A.L=sethVictimes(u,[x,y]).filter(seen).map(v=>effet(v,1));
  else if(K==="sekhmet")A.L=sekhVictimes(u,sekhDir(u,[x,y])).filter(seen).map(v=>effet(v,2));
  else if(K==="anubis"){const v=uniteVue(x,y);if(v)A.L=[{v,x,y,n:v.pv,b:0,p:v.pv,mort:true,reste:0}]}
  else if(K==="tano")A.L=tanoCharge(u,[x,y]).vs.filter(p=>seen(p.v)).map(p=>({...effet(p.v,2),pousse:!!p.to}));
  else{const v=uniteVue(x,y);if(v)A.L=[effet(v,K==="ochosi"?3+(v.k&&HEROES[v.k].creature?1:0):K==="sobek"||K==="horus"?3:2,K==="ochosi")]}return A}
 if(mode)return null;const tg=targetsFrom(u,u.x,u.y,true).find(q=>q.x===x&&q.y===y);if(!tg)return null;const A={u,x,y,fixe:!!VISE,loin:rangeOf(u)>1};
 if(tg.foyer){const f=G.teams[tg.foyer].foyer,n=Math.max(1,atqOf(u)),p=Math.min(n,f.str);A.L=[{foyer:tg.foyer,x,y,n,b:0,p,mort:p>=f.str,reste:f.str-p}]}
 else{A.L=[{...effet(tg.v,dmgCalc(u,tg.v)),feu:brule(u)}];if(!A.loin&&!A.L[0].mort)A.rip=effet(u,riposteOf(tg.v,true))}return A}
function apercuTxt(A){const b=e=>e.b?` (bouclier : −${e.b})`:"",
 un=e=>e.foyer?`Foyer ${MULTI()?NOMA[e.foyer]:"adverse"} <b>−${e.p}</b>${e.mort?", il <b>tombe</b> !":`, reste ${e.reste}`}`:e.prot?`${name(e.v)} est <b>protégé</b> : aucun dégât pour l'instant`:`${name(e.v)} <b>−${e.p} PV</b>${b(e)}${e.mort?`, <b>vaincu${FEM.includes(e.v.k)?"e":""}</b>${e.v.k?` (+${RULES.kill} Ferveur)`:""}`:`, reste ${e.reste}`}${e.pousse&&!e.mort?(pk(A.u)==="oya"?", repoussé et ralenti":", repoussé"):e.feu&&!e.mort?" et <b>brûlure</b>":""}`;
 let t=A.L.length?(A.avant||"")+A.L.map(un).join(" · "):A.vide!=null?A.vide:A.x==null?"Personne à repousser autour d'Oya.":(pk(A.u)==="seth"?"Personne à toucher dans cette zone.":"Personne à toucher de ce côté.");
 if(!A.pow&&!A.L[0].foyer)t+=A.rip?`<br>Riposte : ${name(A.u)} <b class="mal">−${A.rip.p} PV</b>${b(A.rip)}${A.rip.mort?", <b class=\"mal\">vaincu !</b>":`, reste ${A.rip.reste}`}`:`<br>Pas de riposte${A.loin&&!A.L[0].mort?" (attaque à distance)":""}.`;
 return`<span class="ap">${t}</span>`}
const canAct=u=>!u.oubli&&!u.acted&&(!u.moved||targetsFrom(u,u.x,u.y,true).length||(u.k&&u.cd===0)||canFound(u));
async function act(fn){busy=true;closeInvoc();updatePanel();try{await fn()}catch(e){console.error(e)}busy=false;mode=null;powTiles=null;if(sel&&(sel.oubli||!G.units.includes(sel)))sel=null;
 if(sel&&sel.team===ME&&sel.acted&&!G.over){const nx=live().find(u=>u.team===ME&&u.k&&canAct(u));if(nx){sel=nx;panTo(nx.x,nx.y)}}updatePanel()}
// sur téléphone, la mini-carte se décale sous le cadre d'aide s'ils se chevauchent
function placeMini(){const mi=document.querySelector("#partie .mini"),co=$("conseil");if(!mi)return;mi.style.top="";if(!co.innerHTML)return;const a=co.getBoundingClientRect(),b=mi.getBoundingClientRect(),pr=$("partie").getBoundingClientRect();
 if(a.width&&a.right>b.left&&a.left<b.right&&a.bottom+4>b.top)mi.style.top=(a.bottom-pr.top+6)+"px"}
function majConseil(){if(!G)return;if(ECO()&&ECO().consigne){OBJ=null;const ap=apercu(),hc=!ap&&mode?hint():"";$("conseil").innerHTML=`<span class="mis"><b>${ECO().titre}</b> · ${ECO().consigne}</span>`+(ap?apercuTxt(ap):hc?`<span class="hc">${hc}</span>`:"");placeMini();return}
 {const ap=apercu();if(ap){OBJ=null;$("conseil").innerHTML=apercuTxt(ap);placeMini();return}}
 OBJ=objectif();const hc=hint();const gs=goalState();$("conseil").innerHTML=(gs?`<span class="mis"><b>Mission</b> · ${gs.txt} <i>(${gs.prog})</i></span>`:"")+(OBJ?`<span class="obj${OBJ.danger?" danger":""}" role="button" tabindex="0"><b>${OBJ.danger?"Danger":"Objectif"}</b> · ${OBJ.t}</span>`:"")+(hc&&(!OBJ||!hc.includes("Fin du tour")||!OBJ.t.includes("Fin du tour"))?`<span class="hc">${hc}</span>`:"")+(infoCase&&inB(...infoCase)&&tileSeenOrExpl(...infoCase)?`<span class="ter-l">${terTxt(...infoCase)}</span>`:sel&&sel.reach&&sel.team===ME&&!mode?`<span class="leg"><i class="c1"></i>1 <i class="c2"></i>lent (2) <i class="c3"></i>s'arrête <i class="c4"></i>bloqué</span>`:"");
 {const co=$("conseil");let pr=null;try{pr=localStorage.getItem("fabula-conseil")}catch(_){}co.classList.toggle("ouvert",pr==="1");const ex=co.querySelector(".hc,.leg");if(ex){const t=document.createElement("button");t.type="button";t.className="co-t";t.setAttribute("aria-label",co.classList.contains("ouvert")?"Masquer l'aide":"Afficher l'aide");t.setAttribute("aria-expanded",co.classList.contains("ouvert"));t.textContent=co.classList.contains("ouvert")?"−":"?";t.onclick=e=>{e.stopPropagation();const o=co.classList.toggle("ouvert");try{localStorage.setItem("fabula-conseil",o?"1":"0")}catch(_){}majConseil()};co.prepend(t)}}
 const ob=$("conseil").querySelector(".obj");if(ob)ob.onclick=()=>{if(!OBJ)return;if(OBJ.u&&!locked())select(OBJ.u);if(OBJ.foyer&&!locked())selectFoyer(ME);if(OBJ.x!=null)panTo(OBJ.x,OBJ.y)};
 placeMini();
}
function select(u){VISE=null;sel=u;selF=null;infoCase=null;mode=null;powTiles=null;closeInvoc();S_("select");updatePanel()}
// Mami Wata : la Légende copiée est choisie, on vise maintenant avec son pouvoir
function copier(u,x,y){const v=unitAt(x,y);if(!v)return;COPIE={id:u.id,k:v.k,x,y};VISE=null;S_("select");const P1=POW[v.k];if(P1.tiles){powTiles=P1.tiles(u);mode="pow"}else{mode="powself";powTiles=POW_AREA[v.k]?POW_AREA[v.k](u):[]}updatePanel()}
function onTile(tx,ty,doigt){if(!G||!inB(tx,ty))return;{const c=ECO()&&ECO().cible;if(c&&!(c[0]===tx&&c[1]===ty))return}
 const unitOn=uniteVue,foyVis=foyVu;ty=caseVisee(tx,ty);
 const k=key(tx,ty);
 const uAt=unitOn(tx,ty)||(!foyVis(tx,ty)&&!(sel&&sel.reach&&sel.reach.dest.has(k))?unitOn(tx,ty+1):null);
 if(locked()){if(uAt&&!busy){sel=uAt;selF=null;updatePanel()}return}
 if(mode==="pow"){if(powTiles&&powTiles.some(([x,y])=>x===tx&&y===ty)){const u=sel;if(u.k==="mamiwata"&&!COPIE){copier(u,tx,ty);return}if(doigt&&POW_AP.has(pk(u))&&!viser(u,tx,ty))return;VISE=null;const c=COPIE;act(()=>doPower(u,c?[c.x,c.y,tx,ty]:[tx,ty]))}else{mode=null;powTiles=null;updatePanel()}return}
 if(mode==="powself"){mode=null;powTiles=null;updatePanel();return}
 if(mode==="defr"){if(powTiles&&powTiles.some(([x,y])=>x===tx&&y===ty)){const u=sel;act(()=>doDefr(u,tx,ty))}else{mode=null;powTiles=null;updatePanel()}return}
 if(sel&&sel.team===ME&&!sel.acted){const tg=targetsFrom(sel,sel.x,sel.y,true).find(q=>q.x===tx&&q.y===ty);if(tg){const u=sel;if(doigt&&!viser(u,tx,ty))return;VISE=null;act(()=>doAttack(u,tg));return}
  if(VISE){VISE=null;if(!uAt&&!(sel.reach&&sel.reach.dest.has(k))){updatePanel();return}}
  if(sel.reach&&sel.reach.dest.has(k)&&(!sel.moved||canUndo(sel))){const u=sel;act(()=>playerMove(u,tx,ty));return}
  if(!mode&&farOk(sel,tx,ty)&&!foyerAt(tx,ty)){giveOrder(sel,tx,ty);return}}
 if(uAt){select(uAt);return}
 const f=foyerAt(tx,ty);if(f&&(f===ME||!fogOn||explored[ty][tx])){selectFoyer(f);return}
 const a=altarAt(tx,ty);if(a){sel=null;selF=null;log((a.v>1?"Grand autel. ":"")+(a.team===ME?`Cet autel est à toi : +${a.v} Ferveur à chaque tour.`:allie(a.team,ME)?`Autel de ton allié ${NOMA[a.team]} : il compte pour vous deux.`:a.team?(MULTI()?`Autel ${NOMA[a.team]}`:"Autel adverse")+" : finis un tour dessus pour le reprendre.":`Autel libre : finis ton tour dessus avec une unité pour le prendre (+${a.v} Ferveur par tour).`));updatePanel();return}
 sel=null;selF=null;infoCase=[tx,ty];updatePanel()}
function selectFoyer(f){sel=null;selF=f;mode=null;foyerPlus=false;S_("select");const fo=G.teams[f].foyer;panTo(fo.x,fo.y);updatePanel()}
function btn(txt,cls,fn,dis,icn,sub){const e=document.createElement("button");e.type="button";e.className="btn2 "+(cls||"t-k");if(icn)e.appendChild(ico(icn));
 const s=document.createElement("span");s.textContent=txt;e.appendChild(s);if(sub){const m=document.createElement("small");m.textContent=sub;e.appendChild(m)}
 e.disabled=!!dis;e.addEventListener("click",fn);$("btns").appendChild(e);return e}
function nextUnit(){const list=live().filter(u=>u.team===ME&&canAct(u)).sort((a,c)=>(c.k?1:0)-(a.k?1:0));if(!list.length)return;const i=(list.indexOf(sel)+1)%list.length;select(list[i]);centerOn(list[i].x,list[i].y)}
const qui=t=>MULTI()?(allie(t,ME)?"allié ":"joueur ")+NOMA[t]:"adversaire";
function hint(){if(!G||G.over)return"";if(G.cur!==ME)return MULTI()?`${cap(nomCamp(G.cur))} joue son tour…`:"L'adversaire joue son tour…";if(busy)return"";
 const me=G.teams[ME],ic=invokeCost(ME);
 if(mode==="pow"&&sel.k==="mamiwata"&&!COPIE)return"<b>Miroir</b> : touche une Légende dorée pour copier son pouvoir. Touche ailleurs pour annuler.";
 if(mode==="pow")return`<b>${HEROES[pk(sel)].pow}</b> : touche une case dorée pour viser. Touche ailleurs pour annuler.`;
 if(mode==="defr")return`<b>Défricher</b> : touche une forêt dorée pour l'abattre. Touche ailleurs pour annuler.`;
 if(mode==="powself")return`<b>${HEROES[pk(sel)].pow}</b> agit sur la zone dorée. Touche <b>Lancer</b> pour confirmer.`;
 if(selF===ME)return me.roster.length&&me.off>=ic?`Tu as <b>${me.off} Offrandes</b> : touche <b>Invoquer</b> pour appeler une Légende.`:me.roster.length?`Invoquer coûte <b>${ic} Offrandes</b> (tu en as ${me.off}, +${incOf(ME)} par tour).`:"Toutes tes Légendes sont en jeu.";
 if(selF===FOE())return chuteGagne()?"Le Foyer adverse : fais tomber sa solidité à 0 et tu gagnes.":"Le Foyer adverse : fais-le tomber à 0, puis entre dedans.";
 if(sel&&sel.team!==ME)return`${name(sel)} (${qui(sel.team)}) : PV ${sel.pv}/${sel.max}, attaque ${atqOf(sel)}.`;
 if(sel&&!sel.oubli){const a=altarAt(sel.x,sel.y);
  if(sel.acted)return a&&!allie(a.team,ME)?"Cette unité garde l'autel : il sera à toi à la fin du tour.":`${name(sel)} a fini. ${live().some(u=>u.team===ME&&canAct(u))?"Touche <b>Unité suivante</b>.":"Touche <b>Fin du tour</b>."}`;
  if(a&&!allie(a.team,ME))return"Tu es sur un autel : reste ici et il sera à toi à la fin du tour (<b>+1 Ferveur</b> par tour).";
  const tg=targetsFrom(sel,sel.x,sel.y,true).length;
  if(sel.order&&!tg){const n=Math.max(1,Math.ceil(distMap(sel.order.x,sel.order.y)[sel.y][sel.x]/Math.max(1,depOf(sel)))-(sel.moved?0:0));return`${name(sel)} est en marche (encore ~${n} tour${n>1?"s":""}). Touche une autre case pour changer de destination.`}
  if(sel.moved&&canUndo(sel))return tg?`Attaque un ennemi en <b>rouge</b>, ou replace ${name(sel)} sur une case claire (rien n'est validé).`:`Tu peux encore replacer ${name(sel)} : touche une case claire, ou <b>Annuler le déplacement</b>.`;
  if(sel.cloue&&!sel.moved)return`${name(sel)} est ${FEM.includes(sel.k)?"prise":"pris"} dans les mâchoires de Sobek et ne peut pas bouger ce tour.`+(tg?" Mais tu peux attaquer.":"");
  if(!sel.moved&&sel.k&&escorte&&escortOf(sel).length&&!tg)return`Glisse ${name(sel)} (ou touche une case claire) : les soldats collés à ${name(sel)} le suivent.`;
  if(!sel.moved)return tg?"Ennemi à portée (case <b>rouge</b>) : touche-le pour attaquer, ou déplace-toi sur une case claire.":"Glisse l'unité ou touche une case claire pour la déplacer. Une case plus loin : elle s'y rend sur plusieurs tours. Vise les <b>autels ✦</b> : ils donnent la Ferveur.";
  return tg?"Touche un ennemi en <b>rouge</b> pour attaquer, ou lance le <b>pouvoir</b>.":"Plus de cible à portée : lance le pouvoir ou touche <b>Attendre</b>."}
 if(me.roster.length&&me.off>=ic)return`Tu as assez d'Offrandes pour <b>invoquer une Légende</b> : touche ton Foyer.`;
 if(G.turn===1&&!sel&&G.opts.goal)return"Touche une de tes unités pour commencer.";
 if(G.turn===1&&!sel)return`Objectif : <b>${WIN} Ferveur</b> avant la fin du tour ${MAXT}. Prends les autels ✦ qui brillent sur la carte. Touche une de tes unités pour commencer.`;
 const n=live().filter(u=>u.team===ME&&canAct(u)).length;return n?`${n} unité${n>1?"s":""} peu${n>1?"vent":"t"} encore agir.`:"Tout le monde a joué : touche <b>Fin du tour</b>."}
function objectif(){if(!G||G.over||G.cur!==ME||busy)return null;const me=G.teams[ME],mine=live().filter(u=>u.team===ME),foes=live().filter(v=>!allie(v.team,ME)&&seen(v));
 {const f=me.foyer,e=menaces(ME,foes)[0];if(e)return{t:`Ton Foyer est menacé : ${name(e)} peut l'attaquer au prochain tour (solidité ${f.str}). Bloque-le, attaque-le ou renforce le Foyer.`,x:e.x,y:e.y,danger:true}}
 for(const a of altars.filter(a=>a.team===ME)){const e=foes.find(v=>cheb(v,a)<=2);if(e)return{t:`Défends ton autel : ${name(e)} approche.`,x:e.x,y:e.y}}
 {const f=me.foyer,e=foes.find(v=>cheb(v,f)<=3);if(e)return{t:`Protège ton Foyer : ${name(e)} est tout près.`,x:e.x,y:e.y}}
 {const p=G.tab&&G.units.find(porteur);if(p&&p.team!==ME)return{t:"L'adversaire a "+PORTE().le+" : fais tomber le porteur !",x:p.x,y:p.y,danger:true}}
 for(const u of mine.filter(u=>!u.acted).sort((a,c)=>(c.k?1:0)-(a.k?1:0))){const tg=targetsFrom(u,u.x,u.y,true).find(q=>!q.v||!intouchable(q.v));if(tg)return{t:`${name(u)} peut attaquer ${tg.v?name(tg.v):"le Foyer adverse"}.`,x:tg.x,y:tg.y,u}}
 if(me.roster.length&&me.off>=invokeCost(ME))return{t:"Invoque une nouvelle Légende : touche ton Foyer.",x:me.foyer.x,y:me.foyer.y,foyer:true};
 const gl=G.opts&&G.opts.goal;
 const dir=(k,x,y,t)=>{const u=mine.find(u=>(!k||u.k===k)&&u.k&&!u.acted&&(!u.moved||canUndo(u)));if(!u)return null;const n=turnsTo(u,x,y);return{t:`${t} avec ${name(u)}`+(isFinite(n)&&n<20?` (${n} tour${n>1?"s":""}).`:"."),x,y,u}};
 if(G.tab){const p=G.units.find(porteur);if(!p){const q=mine.filter(u=>!u.acted&&(!u.moved||canUndo(u))).sort((a,c)=>man(a,G.tab)-man(c,G.tab))[0];if(q)return{t:`Va chercher ${PORTE().le} avec ${q.k?name(q):"un soldat"}.`,x:G.tab.x,y:G.tab.y,u:q}}
  else if(!p.acted&&(!p.moved||canUndo(p))){const n=turnsTo(p,G.but[0],G.but[1]);return{t:`${PORTE().vers} avec ${p.k?name(p):"le soldat"}`+(isFinite(n)&&n<20?` (${n} tour${n>1?"s":""}).`:"."),x:G.but[0],y:G.but[1],u:p}}}
 if(gl&&gl.type==="forge"&&!mine.some(u=>u.x===forge().x&&u.y===forge().y)){const a=forge(),q=dir(null,a.x,a.y,"Tiens la forge");if(q)return q}
 if(gl&&(gl.type==="rejoindre"||gl.type==="course"||gl.type==="parcours")&&lieu()){const a=lieu(),q=dir(gl.k,a.x,a.y,a.vers);if(q)return q}
 if(gl&&gl.type==="foyer"){const f=G.teams.ak.foyer,q=dir(null,f.x,f.y,"Attaque le Foyer adverse");if(q)return q}
 if(gl&&gl.type==="affaiblir"){const v=chef(),f=G.teams.ak.foyer;if(v&&!intouchable(v)&&seen(v)){const q=dir(null,v.x,v.y,`${name(v)} est affaibli : attaque-le`);if(q)return q}else if(gl.foyer&&f.str>0){const q=dir(null,f.x,f.y,"Attaque le Foyer adverse");if(q)return q}}
 // mission « vaincre » : guider vers les Légendes adverses plutôt que vers les autels
 if(gl&&gl.type==="kills"){const hs=mine.filter(u=>u.k&&!u.acted&&(!u.moved||canUndo(u)));const fl=foes.filter(v=>v.k);let b2=null;
  for(const u of hs){if(fl.length){for(const v of fl){const d=man(u,v);if(!b2||d<b2.d)b2={d,u,v}}}else{const f=G.teams[FOE()].foyer,d=man(u,f);if(!b2||d<b2.d)b2={d,u,f}}}
  if(b2){if(b2.v){const n=turnsTo(b2.u,b2.v.x,b2.v.y);return{t:`Va affronter ${name(b2.v)} avec ${name(b2.u)}`+(isFinite(n)?` (${n} tour${n>1?"s":""}).`:"."),x:b2.v.x,y:b2.v.y,u:b2.u}}
   return{t:`Pars à la recherche des Légendes adverses avec ${name(b2.u)} : elles gardent leur Foyer.`,x:b2.f.x,y:b2.f.y,u:b2.u}}}
 let best=null;for(const a of altars.filter((a,i)=>!allie(a.team,ME)&&!(gl&&gl.type==="collecte"&&(G.coll||[]).includes(i))&&!mine.some(u=>u.x===a.x&&u.y===a.y)))for(const u of mine.filter(u=>u.k&&!u.acted&&(!u.moved||canUndo(u)))){const d=distMap(a.x,a.y)[u.y][u.x]-(a.v>1?3:0)-(a.team?1:0);if(!best||d<best.d)best={d,a,u}}
 if(best){const a=best.a,n=turnsTo(best.u,a.x,a.y);return{t:`Prends ${a.v>1?"le grand autel":a.team?"l'autel adverse":"l'autel"} avec ${name(best.u)} (${n} tour${n>1?"s":""}).`,x:a.x,y:a.y,u:best.u}}
 if(!mine.some(canAct))return{t:"Tout le monde a joué : touche Fin du tour."};
 return null}
let OBJ=null,foyerPlus=false,ficheOuverte=false;
function statLine(u){const s=document.createElement("span");s.className="st";
 const add=(icn,txt,title)=>{const e=document.createElement("span");e.title=title;e.appendChild(ico(icn));e.appendChild(document.createTextNode(txt));s.appendChild(e)};
 add("Points de vie",`${u.pv}/${u.max}${u.shield?" +"+u.shield.v:""}`,"Points de vie");add("Coup",String(atqOf(u)),"Attaque");add("Chemin",String(depOf(u)),"Déplacement");
 if(rangeOf(u)>1)add("Vision","portée "+rangeOf(u),"Attaque à distance");return s}
function updatePanel(){if(!G)return;if(ONL()&&window.FabulaEnLigne)FabulaEnLigne.change();musiqueTension();const me=G.teams[ME],foe=G.teams[FOE()],my=G.cur===ME&&!G.over;$("partie").classList.toggle("tour-adv",!my&&!G.over);
 // ressources et tour
 const inc=3+me.foyer.lvl+2*villages.filter(v=>v.team===ME).length;$("off").textContent=me.off;$("offp").textContent="+"+inc+"/tour";
 $("fer").textContent=ferEq(ME);$("ferMax").textContent=WIN>=99?"":" /"+WIN;$("ferp").textContent=ferIncEq(ME)?"+"+ferIncEq(ME)+"/tour":"";const WB=WIN>=99?30:WIN;$("barA").style.width=Math.min(100,ferEq(ME)/WB*100)+"%";$("barE").style.width=Math.min(100,ferEq(FOE())/WB*100)+"%";majScores();
 $("pFer").title=`Ferveur : toi ${me.fer} (+${ferOf(ME)}/tour), adversaire ${foe.fer} (+${ferOf(FOE())}/tour). ${WIN} pour gagner.`;
 const na=altars.filter(a=>a.team===ME).length,nb=altars.filter(a=>a.team===FOE()).length;$("aut").textContent=`${na}/${altars.length}`;$("autE").textContent=MULTI()?"":`adv. ${nb}`;$("pAut").title=`Autels : ${na} à toi, ${nb} à l'adversaire, ${altars.length-na-nb} libres.`;
 const tr=$("tour"),last=MAXT-G.turn;tr.textContent=G.over?"Partie terminée":(ECO()?`Tour ${G.turn} · `:`Tour ${G.turn}/${MAXT} · `)+(DUO()||MULTI()&&!my?pseudo(G.cur)||cap(NOMA[G.cur]):my?"À toi":"Adversaire");tr.classList.toggle("ia",!my);tr.classList.toggle("fin",!G.over&&last<3);
 // colonne : Foyer, Légendes, soldats
 const bar=$("roster");bar.innerHTML="";if(!bar._sc){bar._sc=1;bar.addEventListener("scroll",()=>{bar.classList.toggle("debX",bar.scrollWidth>bar.clientWidth+2&&bar.scrollLeft+bar.clientWidth<bar.scrollWidth-4);bar.classList.toggle("debY",bar.scrollHeight>bar.clientHeight+2&&bar.scrollTop+bar.clientHeight<bar.scrollHeight-4)},{passive:true})}
 const canInv=my&&me.roster.length&&me.off>=invokeCost(ME);
 const fb=document.createElement("button");fb.type="button";fb.className="rb foy"+(canInv?" alerte":"")+(G.cur===ME&&menaces(ME).length?" menace":"");fb.setAttribute("aria-pressed",String(selF===ME));
 const fp=foyerPortrait(ME,52);fp.className="p";fb.appendChild(fp);const fs=document.createElement("span");fs.textContent="Foyer";fb.appendChild(fs);
 if(canInv){const b=document.createElement("i");b.className="bd go";b.textContent="!";fb.appendChild(b)}
 fb.title="Ton Foyer : invoquer, recruter, renforcer";fb.addEventListener("click",()=>selectFoyer(ME));if(!me.foyer.absent)bar.appendChild(fb);
 for(const u of G.units.filter(u=>u.team===ME&&u.k)){const e=document.createElement("button");e.type="button";e.className="rb"+(u.oubli?" oub":"")+(!u.oubli&&my&&!canAct(u)?" done":"");e.setAttribute("aria-pressed",String(u===sel));
  const p=portrait(u.k,52,u.team,estVariante(u));p.className="p";e.appendChild(p);const hp=document.createElement("span");hp.className="hp";const hi=document.createElement("i");hi.style.width=(u.oubli?0:u.pv/u.max*100)+"%";hp.appendChild(hi);e.appendChild(hp);
  const s=document.createElement("span");{const n=HEROES[u.k].name,c={sasabonsam:"Sasabo.",yaa:"Yaa A.",asase:"Asase"}[u.k]||n;s.innerHTML=`<span class="nl">${n}</span><span class="nc">${c}</span>`}e.appendChild(s);
  const bd=document.createElement("i");bd.className="bd"+(!u.oubli&&!u.cd?" go":"");bd.textContent=u.oubli?"":u.cd?String(u.cd):"★";if(!u.oubli)e.appendChild(bd);
  if(u.oubli){const o=document.createElement("span");o.className="oubt";o.textContent=`↺ ${u.oubli}`;e.appendChild(o)}
  e.title=u.oubli?`${HEROES[u.k].name} est oublié : revient dans ${u.oubli} tour(s)`:u.cd?`Pouvoir prêt dans ${u.cd} tour(s)`:"Pouvoir prêt";
  e.addEventListener("click",()=>{if(u.oubli)return;select(u);centerOn(u.x,u.y)});bar.appendChild(e)}
 const sold=live().filter(u=>u.team===ME&&!u.k);if(sold.length){const e=document.createElement("button");e.type="button";e.className="rb";const fr=sold.filter(canAct);if(my&&!fr.length)e.classList.add("done");
  const p=portrait(null,52,ME);p.className="p";e.appendChild(p);const s=document.createElement("span");s.innerHTML=`Soldats<span class="ns"> ${sold.length}</span>`;e.appendChild(s);
  if(my&&fr.length){const bd=document.createElement("i");bd.className="bd";bd.textContent=fr.length;e.appendChild(bd)}e.title="Sélectionner le prochain soldat";
  e.addEventListener("click",()=>{const list=fr.length?fr:sold,i=(list.indexOf(sel)+1)%list.length;select(list[i]);centerOn(list[i].x,list[i].y)});bar.appendChild(e)}
 requestAnimationFrame(()=>{const sx=bar.scrollWidth>bar.clientWidth+2,sy=bar.scrollHeight>bar.clientHeight+2;bar.classList.toggle("debX",sx&&bar.scrollLeft+bar.clientWidth<bar.scrollWidth-4);bar.classList.toggle("debY",sy&&bar.scrollTop+bar.clientHeight<bar.scrollHeight-4)});
 // fiche + actions
 const pan=$("fiche");pan.innerHTML="";$("btns").innerHTML="";
 if(sel&&!sel.oubli){const h=kit(sel),mine=sel.team===ME,pp=portrait(sel.k,64,sel.team,estVariante(sel));pp.className="pp"+(mine?"":" ak");pan.appendChild(pp);
  if(sel.k){const k0=sel.k;pp.title="Voir la fiche";pp.style.cursor="pointer";pp.addEventListener("click",()=>codex(k0))}
  pan.classList.toggle("ouvert",ficheOuverte);
  const d=document.createElement("div");d.className="fi";d.title="Touche pour tout lire";d.addEventListener("click",()=>{ficheOuverte=!ficheOuverte;updatePanel()});const nm=document.createElement("b");nm.className="nm";nm.textContent=sel.k?h.name:name(sel);const tg=document.createElement("span");tg.className="tg"+(mine?"":" ak");tg.textContent=(mine?"à toi":qui(sel.team))+(sel.k?" · "+h.role:"");nm.appendChild(tg);d.appendChild(nm);
  d.appendChild(statLine(sel));{const L=etatsDe(sel),B=bonusDe(sel);if(L.length||B.atq||B.dep){const z=document.createElement("span");z.className="ets";for(const[k,n]of L){const q=document.createElement("span");q.style.setProperty("--e",ETATS[k].c);q.title=ETATS[k].d;q.appendChild(etatIco(k,16));q.appendChild(document.createTextNode(ETATS[k].n+(n?" "+n:"")));if(ficheOuverte){const i=document.createElement("i");i.textContent=ETATS[k].d;q.appendChild(i)}z.appendChild(q)}for(const[k,m]of[["atq","attaque"],["dep","déplacement"]])if(B[k]){const q=document.createElement("span");q.style.setProperty("--e",HAUT);q.textContent=`▲ +${B[k]} ${m}`;z.appendChild(q)}d.appendChild(z)}}const pw=document.createElement("span");pw.className="pw";
  pw.innerHTML=sel.k?`<b>${h.pow}</b>${sel.cd?` (dans ${sel.cd} tour${sel.cd>1?"s":""})`:""} : ${colore(h.powText)}`:mine?"Soldat : peut fonder un village sur sa case (6 Offrandes).":"Soldat adverse : 4 PV, 1 attaque.";if(porteur(sel))pw.innerHTML=`<b>Porte ${PORTE().le}</b> : −1 déplacement. S'il tombe, il faut revenir le chercher.<br>`+pw.innerHTML;d.appendChild(pw);if(sel.k&&TER[sel.k]){const tr=document.createElement("span");tr.className="pw ter";tr.innerHTML=`<b>${TER[sel.k][0]}</b> : ${TER[sel.k][1]}`;d.appendChild(tr)}pan.appendChild(d);
  if(mine&&my){const P0=sel.k&&POW[sel.k];
   if(apercu()&&VISE){const v=VISE;btn(mode==="pow"?`Lancer ${HEROES[pk(sel)].pow}`:"Attaquer","t-a",()=>onTile(v.x,v.y,true),busy,mode==="pow"?"Mythe éveillé":"Coup").dataset.g="confirmer";btn("Annuler","t-k",()=>{VISE=null;updatePanel()})}
   else if(mode==="pow"||mode==="defr")btn("Annuler","t-k",()=>{mode=null;powTiles=null;updatePanel()});
   else if(mode==="powself"){btn(`Lancer ${HEROES[pk(sel)].pow}`,"t-a",()=>{const u=sel,c=COPIE;act(()=>doPower(u,c?[c.x,c.y]:null))},busy,"Mythe éveillé");btn("Annuler","t-k",()=>{mode=null;powTiles=null;updatePanel()})}
   else{if(sel.k)btn("Pouvoir","t-o",()=>{COPIE=null;if(!P0.tiles){mode="powself";powTiles=POW_AREA[sel.k]?POW_AREA[sel.k](sel):[];updatePanel();return}
      powTiles=P0.tiles(sel);if(!powTiles.length){log(sel.k==="osiris"?"Renaissance : personne à ramener ni à soigner à 3 cases ou moins.":sel.k==="anubis"?`${h.pow} : aucun ennemi à 2 cases n'a ${PESEE} PV ou moins (${PESEE+1} avec fièvre ou brûlure).`:sel.k==="mamiwata"?"Miroir : aucun pouvoir à copier à 3 cases ou moins.":`${h.pow} : aucune cible possible d'ici.`);return}mode="pow";updatePanel()},busy||sel.acted||sel.cd>0,"Mythe éveillé",sel.cd?`dans ${sel.cd}`:sel.acted?"":h.pow).dataset.g="pouvoir";
    else btn("Fonder un village","t-o",()=>{const u=sel;act(()=>doFound(u))},busy||!canFound(sel),"Offrandes","6");
    if(DEFRICHE.includes(sel.k)&&!sel.acted){const fo=forestsNear(sel);btn("Défricher","t-k",()=>{powTiles=forestsNear(sel);mode="defr";updatePanel()},busy||!fo.length,"Chemin",fo.length?"forêt":"aucune forêt")}
    if(sel.k&&!sel.moved&&!sel.acted){const ne=escortOf(sel).length;if(ne)btn(escorte?`Escorte : ${ne} soldat${ne>1?"s":""}`:"Escorte : non","t-k",()=>{escorte=!escorte;updatePanel()},busy,"Égide",escorte?(ne>1?"le suivent":"le suit"):"seul")}
    if(!sel.acted)btn("Attendre","t-k",()=>{sel.acted=sel.moved=true;const nx=live().find(u=>u.team===ME&&canAct(u));if(nx){select(nx);panTo(nx.x,nx.y)}else updatePanel()},busy,"Veillée");
    else if((!ECO()||ECO().equipe||ECO().id==="libre")&&live().some(u=>u.team===ME&&canAct(u)))btn("Unité suivante","t-k",nextUnit,busy,"Chemin")}
   if(sel.order)btn("Arrêter la marche","t-k",()=>{sel.order=null;updatePanel()},busy,"Chemin");
   if(canUndo(sel))btn("Annuler le déplacement","t-k",()=>{if(undoMove(sel)){S_("select");updatePanel()}},busy,"Chemin","retour");
   sel.reach=!sel.acted&&!busy&&!mode&&(!sel.moved||canUndo(sel))?reachFor(sel):null}}
 else if(selF){const f=G.teams[selF].foyer,mine=selF===ME,pp=foyerPortrait(selF,64);pp.className="pp"+(mine?"":" ak");pan.appendChild(pp);
  pan.classList.toggle("ouvert",ficheOuverte);
  const d=document.createElement("div");d.className="fi";d.title="Touche pour tout lire";d.addEventListener("click",()=>{ficheOuverte=!ficheOuverte;updatePanel()});d.innerHTML=`<b class="nm">${mine?"Ton Foyer":MULTI()?"Foyer "+NOMA[selF]:"Foyer adverse"}</b>`;const st=document.createElement("span");st.className="st";
  const e1=document.createElement("span");e1.appendChild(ico("Égide"));e1.appendChild(document.createTextNode(`solidité ${f.str}/${f.max}`));st.appendChild(e1);
  if(mine){const e2=document.createElement("span");e2.appendChild(ico("Offrandes"));e2.appendChild(document.createTextNode(`+${inc} par tour`));st.appendChild(e2)}d.appendChild(st);
  const pw=document.createElement("span");pw.className="pw";pw.textContent=mine?`${foyerPlus?`Renforcer : +${RULES.foyerUp} solidité et +1 Offrande par tour. Soigner : +${RULES.soin} PV à tes unités à 2 cases ou moins (1 fois par tour). Aguerrir : +1 PV à tous tes soldats, pour toujours.`:"Ici, tu dépenses tes Offrandes : invoquer une Légende, rappeler une Légende oubliée, recruter un soldat…"}`:MULTI()?(elim(selF)?"Ce Foyer est en ruine : son joueur a quitté la partie.":allie(selF,ME)?"Le Foyer de ton allié. S'il tombe, il quitte la partie.":`Fais tomber sa solidité à 0 : son joueur quitte la partie et tu gagnes ${RULES.prise} Ferveur.`):(chuteGagne()?"Fais tomber sa solidité à 0 : tu gagnes aussitôt.":"Fais-le tomber à 0, puis entre dedans avec une unité pour gagner.");d.appendChild(pw);pan.appendChild(d);
  if(mine&&my){const c=soldierCost(ME),ic=invokeCost(ME);
   const ob=oublies(ME).sort((a,c)=>c.oubli-a.oubli)[0];
   if(!foyerPlus){const bi=btn("Invoquer","t-a",openInvoc,busy||!me.roster.length,"Offrandes",me.roster.length?(me.off<ic?`${me.off}/${ic}`:`${ic}`):"complet");bi.dataset.g="invoquer";if(me.roster.length&&me.off<ic){bi.classList.add("manque");bi.setAttribute("aria-label",`Invoquer : il te faut ${ic} Offrandes, tu en as ${me.off}`)}
    if(ob)btn("Rappeler "+name(ob),"t-a",()=>{if(rappel(ME))updatePanel()},busy||me.off<COST.rappel||!freeNear(f.x,f.y),"Offrandes",String(COST.rappel));
    btn("Recruter","t-o",()=>{if(recruit(ME)){log("Un soldat rejoint ton Foyer. Il agira au prochain tour.","ok");updatePanel()}},busy||G.opts.noBuy||me.off<c||!freeNear(f.x,f.y),"Offrandes",G.opts.noBuy?"plus de fer":String(c)).dataset.g="recruter";
    btn("Autres…","t-k",()=>{foyerPlus=true;updatePanel()},busy,"Foyer")}
   else{btn("Renforcer","t-k",()=>{if(upgrade(ME))updatePanel()},busy||me.off<10||f.lvl>=3,"Égide",f.lvl>=3?"max":"10");
    btn(me.soinT===G.turn?"Soigné":"Soigner","t-k",()=>{if(soin(ME))updatePanel()},busy||me.off<COST.soin||me.soinT===G.turn||!soinCibles(ME).length,"Offrandes",String(COST.soin));
    if(RULES.offr)btn(me.offrT===G.turn?"Offert":"Offrande au récit","t-a",()=>{if(offrande(ME))updatePanel()},busy||me.off<COST_OFFR||me.offrT===G.turn,"Ferveur",String(COST_OFFR));
    btn(me.vet?"Aguerris":"Aguerrir","t-k",()=>{if(aguerrir(ME))updatePanel()},busy||me.vet||me.off<COST.vet,"Offrandes",me.vet?"fait":String(COST.vet));
    btn("Retour","t-o",()=>{foyerPlus=false;updatePanel()},false)}}}
 else if(my){const d=document.createElement("div");d.className="fi";d.innerHTML=`<b class="nm">Tour ${G.turn}</b><span class="pw">Touche une unité, ton Foyer ou un autel pour en savoir plus.</span>`;pan.appendChild(d);
  if((!ECO()||ECO().equipe||ECO().id==="libre")&&live().some(u=>u.team===ME&&canAct(u)))btn("Unité suivante","t-o",nextUnit,busy,"Chemin")}
 if(my&&!me.recit&&ecartFer(ME)>=6){if(!me.recitVu){me.recitVu=true;log("Tu as 6 points de Ferveur de retard ou plus : tu peux raconter ton Dernier récit (bouton en bas). Une fois par partie, il recharge tous les pouvoirs de tes Légendes.","ok")}
  btn("Dernier récit","t-o",()=>demander("Dernier récit · une seule fois par partie. Tu es loin derrière en Ferveur : les griots racontent ta légende et tous les pouvoirs de tes Légendes sont rechargés tout de suite. Le raconter maintenant ?",()=>{recit(ME);updatePanel()},"Raconter","Plus tard"),busy,"Conte","rattrapage · 1 fois")}
 {const b=$("bRefaire");b.hidden=!(ECO()&&ECO().refaire&&!G.over&&(G.turn>1||G.units.some(u=>u.team===ME&&!u.fige&&(u.moved||u.acted))));b.disabled=busy}
 const fin=$("bFin");fin.disabled=!my||busy;{const n=my?live().filter(u=>u.team===ME&&canAct(u)).length:0;if(n)fin.dataset.n=n;else delete fin.dataset.n;fin.title=n?`${n} unité${n>1?"s":""} peu${n>1?"vent":"t"} encore agir`:""}fin.classList.toggle("pret",my&&!busy&&!live().some(u=>u.team===ME&&canAct(u))&&!(me.roster.length&&me.off>=invokeCost(ME)));
 majConseil();
 requestAnimationFrame(()=>{const b=$("bas");if(b)$("partie").style.setProperty("--basH",(b.offsetHeight+14)+"px");majBulles()})}
// à 3 ou 4 joueurs : la Ferveur de chacun, dans l'ordre du tour
function majScores(){const b=$("scores"),pt=$("partie");if(!MULTI()){b.hidden=true;pt.style.removeProperty("--allie");pt.style.removeProperty("--ennemi");return}b.hidden=false;pt.style.setProperty("--allie",P[ME]);pt.style.setProperty("--ennemi",P[FOE()]);b.replaceChildren(...G.ordre.map(t=>{const e=document.createElement("button");e.type="button";e.className="sc"+(G.cur===t&&!G.over?" on":"")+(elim(t)?" mort":"");e.style.setProperty("--c",P[t]);
 e.innerHTML=`<i></i><b>${elim(t)?"✕":G.teams[t].fer}</b>`+(t===ME?"<small>toi</small>":(pseudo(t)?`<small class="pn">${esc(pseudo(t).slice(0,10))}</small>`:"")+(G.eq&&allie(t,ME)?"<small>allié</small>":""));e.title=`${pseudo(t)?cap(nomCamp(t)):NOMJ[t]} : ${elim(t)?"éliminé":`${G.teams[t].fer} Ferveur (+${ferOf(t)} par tour), Foyer ${G.teams[t].foyer.str}/${G.teams[t].foyer.max}`}`;e.setAttribute("aria-label",e.title);
 e.onclick=()=>{log(e.title+".");const f=G.teams[t].foyer;if(!fogOn||allie(t,ME)||explored[f.y][f.x])panTo(f.x,f.y)};return e}))}
// bulles d'aide des premières parties : une seule fois chacune
const vu=k=>{try{return !!localStorage.getItem("fabula-vu-"+k)}catch(e){return true}},voir=k=>{try{localStorage.setItem("fabula-vu-"+k,"1")}catch(e){}};
let bulleK=null;
function majBulles(){let b=$("bulle");const cache=()=>{if(b)b.hidden=true;bulleK=null};
 if(!G||G.over||G.cur!==ME||busy||!guide()||$("partie").hidden)return cache();
 let k=null,el=null,txt="";const pb=document.querySelector('#btns [data-g="pouvoir"]');
 const P1=sel&&sel.k&&POW[sel.k];
 if(sel&&sel.team===ME&&sel.k&&!sel.acted&&sel.cd===0&&pb&&!pb.disabled&&!mode&&!vu("pouvoir")&&G.turn>=2&&(!P1||!P1.tiles||P1.tiles(sel).length)){k="pouvoir";el=pb;const h=HEROES[sel.k];txt=`Essaie le pouvoir de ${name(sel)} : <b>${h.pow}</b>. ${h.powText}`}
 else if($("bFin").classList.contains("pret")&&!vu("fin")){k="fin";el=$("bFin");txt="Tout le monde a joué. Touche <b>Fin du tour</b> : l'adversaire joue, puis c'est de nouveau à toi."}
 if(!k||!el||!el.offsetParent)return cache();
 if(!b){b=document.createElement("div");b.id="bulle";b.setAttribute("role","status");$("partie").appendChild(b);b.addEventListener("click",()=>{if(bulleK)voir(bulleK);b.hidden=true;bulleK=null})}
 bulleK=k;b.innerHTML=txt+"<small>Touche cette bulle pour la fermer.</small>";b.hidden=false;
 const r=el.getBoundingClientRect(),pr=$("partie").getBoundingClientRect(),bw=b.offsetWidth,x=Math.max(8,Math.min(pr.width-bw-8,r.left-pr.left+r.width/2-bw/2));
 b.style.left=x+"px";b.style.bottom=(pr.bottom-r.top+12)+"px";b.style.setProperty("--fx",(r.left-pr.left+r.width/2-x)+"px")}
$("bFin").addEventListener("click",()=>{if(locked())return;const fin=()=>{if(locked())return;if(bulleK==="fin")voir("fin");sel=null;selF=null;mode=null;closeInvoc();if(ONL())(G.rates||(G.rates={}))[ME]=0;endTurn(ME)};
 const n=live().filter(u=>u.team===ME&&canAct(u)).length;if(REG.confirmFin&&n&&!ECO())demander(`${n===1?"Une unité peut":n+" unités peuvent"} encore agir. Finir le tour quand même ?`,fin,"Finir le tour");else fin()});
function demander(txt,oui,lOui,lNon){const d=$("demande");$("demT").textContent=txt;$("demOui").textContent=lOui||"Oui";$("demNon").textContent=lNon||"Annuler";d.hidden=false;S_("select");
 $("demOui").onclick=()=>{d.hidden=true;oui()};$("demNon").onclick=()=>{d.hidden=true};setTimeout(()=>$("demOui").focus(),30)}
// tiroir d'invocation
function openInvoc(){const me=G.teams[ME],c=invokeCost(ME);$("invP").innerHTML=(me.off<c?`<b>Il te manque ${c-me.off} Offrandes</b> (+${incOf(ME)} par tour). `:"")+`Coût : <b>${c} Offrandes</b> (tu en as ${me.off}). Les suivantes coûteront plus cher. La Légende arrive à côté du Foyer et agit au prochain tour.`;
 const L=$("invList");L.innerHTML="";for(const k of me.roster){const h=HEROES[k],b=document.createElement("button");b.type="button";b.className="inv";b.disabled=me.off<c||!freeNear(me.foyer.x,me.foyer.y);
  b.appendChild(portrait(k,56));const t=document.createElement("b");t.textContent=h.name;b.appendChild(t);const s=document.createElement("small");s.textContent=`${h.role} · PV ${h.pv} · ${h.pow}`;b.appendChild(s);b.title=`${h.pow} : ${h.powText}\n${h.pas} : ${h.pasText}`+(TER[k]?`\n${TER[k][0]} : ${TER[k][1]}`:"");
  b.addEventListener("click",()=>{const u=invoke(ME,k);if(u){closeInvoc();sel=u;selF=null;panTo(u.x,u.y);floatAt(u.x,u.y,"Invoqué !",P.gold)}updatePanel()});L.appendChild(b)}
 $("invoc").hidden=false}
function closeInvoc(){$("invoc").hidden=true}
$("invFerme").addEventListener("click",closeInvoc);
// losange au-dessus des unités qui n'ont pas fini : plein = pas encore bougé, creux = a bougé mais peut encore attaquer ou lancer son pouvoir
function peutAgir(u,x,y,t){if(u.team!==ME||G.cur!==ME||G.over||fx||busy||u.oubli||!canAct(u)||OBJ&&OBJ.x===u.x&&OBJ.y===u.y)return;const d=reduce?0:Math.round(Math.sin(t/260+u.x));y+=d;
 const los=(r,c)=>{ctx.fillStyle=c;for(let i=-r;i<=r;i++){const w=r-Math.abs(i);ctx.fillRect(x-w,y+i,w*2+1,1)}};los(5,"#0d0907");los(4,"#f2c14e");if(u.moved)los(2,"#0d0907");else{ctx.fillStyle="#fff6e0";ctx.fillRect(x-1,y-2,2,2)}}
// aperçu sur la carte : dégâts au-dessus des cibles, part de vie perdue qui clignote, riposte sur l'attaquant
function dessinApercu(t,ox,oy){const A=apercu();if(!A)return;const cl=.5+.5*Math.sin(t/110);ctx.textAlign="center";
 const pastille=(x,y,txt,fond,col,ph)=>{ctx.font=`${ph}px Tiny5,monospace`;const w=Math.ceil(ctx.measureText(txt).width)+8,X=Math.round(x-w/2),hh=ph+2;ctx.fillStyle="#0d0907";ctx.fillRect(X-1,y-hh-1,w+2,hh+2);ctx.fillStyle=fond;ctx.fillRect(X,y-hh,w,hh);ctx.fillStyle=col;ctx.fillText(txt,Math.round(x),y-3)};
 const marque=(e,fond)=>{const X=e.x*T+ox,Y=e.y*T+oy,haut=e.foyer?-26:e.v.k?-9:-3;
  if(!e.foyer&&e.p){const u=e.v,sh=u.shield?u.shield.v:0,tot=Math.max(u.max,u.pv+sh);ctx.fillStyle=`rgba(255,244,214,${.35+.65*cl})`;const a=Math.round(22*e.reste/tot),b=Math.round(22*u.pv/tot);ctx.fillRect(X+5+a,Y+30,Math.max(1,b-a),4)}
  pastille(X+16,Y+haut,e.p?"−"+e.p:"0",e.mort?"#b3261e":fond,"#fff6e0",12);if(e.mort)pastille(X+16,Y+haut-15,"K.-O.","#b3261e","#fff6e0",8)};
 for(const e of A.L)if(e.n)marque(e,"#a3431f");if(A.rip)marque(A.rip,A.rip.mort?"#b3261e":"#5b3a8a");
 if(A.fixe)pastille(A.x*T+ox+16,A.y*T+oy+T+12,"touche encore","#f2c14e","#1a110c",8)}
// textes flottants sur la carte
let floats=[];function floatAt(x,y,txt,col,delay=0){floats.push({x:x*T+16,y:y*T,txt,col,t0:performance.now()+delay})}
// explications des ressources
$("pOff").addEventListener("click",()=>log(`Offrandes : +${incOf(ME)} par tour (Foyer +${RULES.foyerInc+G.teams[ME].foyer.lvl}, villages +${RULES.village} chacun). Elles servent à invoquer (${invokeCost(ME)}), recruter (${soldierCost(ME)}), fonder un village (6), renforcer (10).`));
$("pAut").addEventListener("click",()=>{const na=altars.filter(a=>a.team===ME).length,nb=altars.filter(a=>a.team===FOE()).length;log(`Autels : ${na} à toi, ${nb} à l'adversaire, ${altars.length-na-nb} libres. Finis ton tour sur un autel pour le prendre.`)});
$("pFer").addEventListener("click",()=>log(`Ferveur : c'est le score. +${ferOf(ME)} par tour avec tes autels (le grand autel du centre donne +2), +${RULES.kill} par Légende ennemie vaincue. ${WIN} pour gagner, sinon le plus haut score au tour ${MAXT}.`));

// ---------- effets visuels ----------
function bolt(x1,y1,x2,y2){const p=[[x1,y1]];for(let i=1;i<7;i++){const t=i/7;p.push([x1+(x2-x1)*t+(Math.random()-.5)*14,y1+(y2-y1)*t])}p.push([x2,y2]);return p}
function drawBolt(p,a=1,branch){const path=()=>{ctx.beginPath();p.forEach((q,j)=>j?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1]))};ctx.lineJoin="round";path();
 ctx.strokeStyle="rgba(120,170,255,"+(.35*a)+")";ctx.lineWidth=9;ctx.stroke();ctx.strokeStyle="rgba(190,220,255,"+(.7*a)+")";ctx.lineWidth=4;ctx.stroke();ctx.strokeStyle="rgba(255,255,255,"+a+")";ctx.lineWidth=1.5;ctx.stroke();
 if(branch)for(let j=2;j<p.length-2;j+=2){const q=p[j];ctx.beginPath();ctx.moveTo(q[0],q[1]);ctx.lineTo(q[0]+(Math.random()-.5)*26,q[1]+8+Math.random()*10);ctx.strokeStyle="rgba(190,220,255,"+(.6*a)+")";ctx.lineWidth=1;ctx.stroke()}}
function burst(x,y,cols,n=24){for(let p=0;p<n;p++)parts.push({x,y,vx:(Math.random()-.5)*3,vy:-Math.random()*3,life:1,c:cols[p%cols.length]})}
function hitMark(v,t,n){v.hit=true;v.flash=t;v.dmg=t;v.dmgV=n}
// grands effets des Vodun (vodun.js) : une couche derrière les personnages, une devant
const VD=()=>window.FabulaVodun,envV=(t,q)=>({ctx,T,ox:-cam.x,oy:-cam.y,t,W:W*T,H:H*T,map,G,P,reduce,parts,burst,hitMark,shake,panTo,figure:k=>{const h=HEROES[k],L=h.anim&&h.anim.repos;return L&&L[Math.floor(t/130)%L.length]},poser:dessineHD,annonce,vu:(x,y)=>tileSeenOrExpl(x,y),allie:tm=>allie(tm,ME),...q});
const fxV=(t,q)=>envV(t,{fx,u:fx&&fx.u,e:fx?Math.max(0,(t-fx.t0)*SPD):0,...q});
function runFx(t){if(!fx)return;if(VD()&&VD().fx[fx.k]&&fx.u){const E=fxV(t);fx.u.pose="pouvoir";if(VD().devant(fx.k,E))end();return}const e=Math.max(0,(t-fx.t0)*SPD),u=fx.u,ox=-cam.x,oy=-cam.y;
 if(fx.k==="walk"){const per=fx.per,P0=fx.path,seg=Math.floor(e/per),k=(e%per)/per;
  if(seg>=P0.length-1){const z=P0[P0.length-1];u.px=z[0];u.py=z[1];u.walking=false;end();return}
  const a=P0[seg],c=P0[seg+1];u.pas=seg+k;u.px=a[0]+(c[0]-a[0])*k;u.py=a[1]+(c[1]-a[1])*k;u.walking=true;if(c[0]!==a[0])u.face=Math.sign(c[0]-a[0]);
  if(fx.seg!==seg){fx.seg=seg;if(tileSeen(a[0],a[1])){S_("pas");for(let i=0;i<6;i++)parts.push({x:a[0]*T+16+(Math.random()-.5)*8,y:a[1]*T+28,vx:(Math.random()-.5)*.8,vy:-Math.random()*.8,life:.6,c:i%2?"#d9b56a":"#a87b2a"})}}}
 else if(fx.k==="hit"){const a=fx.att,dx=Math.sign(u.x-a.x)||1,dy=Math.sign(u.y-a.y);a.face=Math.sign(u.x-a.x)||a.face;a.pose="frappe";
  if(e<260){const l=Math.min(1,e/260)*.45;a.px=a.x+dx*l*Math.min(1,Math.abs(u.x-a.x));a.py=a.y+dy*l*Math.min(1,Math.abs(u.y-a.y))}
  else if(e<900){if(!fx.h){fx.h=1;hitMark(u,t,fx.dmgV);burst(u.x*T+16,u.y*T,[P.white,P.red,P.ochre],26)}u.pose="touche";const kb=e<420?(e-260)/160*.3:.3*(1-(e-420)/480);u.px=u.x+dx*kb;a.px=a.x+(a.px-a.x)*.85;a.py=a.y+(a.py-a.y)*.85;shake(e<450)}
  else end()}
 else if(fx.k==="att"&&rangeOf(u)>1){const v=fx.target,tp=380,fl=420;const fl2=HEROES[u.k].ranged;
  if(e<tp){u.pose="prep";u.face=Math.sign(v.x-u.x)||u.face}
  else if(e<tp+fl+350){u.pose="frappe";const k=Math.min(1,(e-tp)/fl);const sx=u.x*T+16+ox+(u.face<0?-10:10),sy=u.y*T+8+oy,tx=v.x*T+16+ox,ty=v.y*T+14+oy;
   if(k<1){const x=sx+(tx-sx)*k,y=sy+(ty-sy)*k-Math.sin(k*3.14)*10;
    if(fl2==="fleche"){const q2=Math.max(0,k-.06),x2=sx+(tx-sx)*q2,y2=sy+(ty-sy)*q2-Math.sin(q2*3.14)*10;ctx.strokeStyle="#6b4a2e";ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x2,y2);ctx.lineTo(x,y);ctx.stroke();ctx.fillStyle="#f6ebdc";ctx.fillRect(Math.round(x)-1,Math.round(y)-1,3,3)}
    else if(u.k==="asase"){for(let i=0;i<9;i++){const q=Math.max(0,k-(i%3)*.05),a=i*2.4+k*9,r=2+i*.7,xx=Math.round(sx+(tx-sx)*q+Math.cos(a)*r),yy=Math.round(sy+(ty-sy)*q-Math.sin(q*3.14)*12+Math.sin(a)*r);ctx.fillStyle="#1c4a2a";ctx.fillRect(xx-1,yy-1,4,3);ctx.fillStyle=["#7fc24e","#4d9a3c","#f6c44e"][i%3];ctx.fillRect(xx,yy-1,2,2)}}
    else if(u.k==="oshun"){// le miroir renvoie un rayon de soleil
     const d=u.face<0?-1:1,mx=u.x*T+16+ox+d*21,my=u.y*T-6+oy,q=Math.min(1,k/.3),al=k>.75?(1-k)*4:1,gx=mx+(tx-mx)*q,gy=my+(ty-my)*q,L=Math.hypot(tx-mx,ty-my)||1,nx=-(ty-my)/L,ny=(tx-mx)/L,tr=reduce?0:Math.sin(t/28)*.8;
     for(const[a,b,c]of[[3,11,"255,190,60,.35"],[2,7,"255,226,120,.55"],[.7,3,"255,253,226,.95"]]){ctx.fillStyle="rgba("+c+")";ctx.globalAlpha=al;ctx.beginPath();ctx.moveTo(mx+nx*a,my+ny*a);ctx.lineTo(gx+nx*(b+tr)*q,gy+ny*(b+tr)*q);ctx.lineTo(gx-nx*(b+tr)*q,gy-ny*(b+tr)*q);ctx.lineTo(mx-nx*a,my-ny*a);ctx.fill()}
     const w=(1-k)*13;ctx.fillStyle="#fffce6";ctx.fillRect(mx-w,my-.5,2*w,1);ctx.fillRect(mx-.5,my-w,1,2*w);ctx.fillRect(mx-1.5,my-1.5,3,3);ctx.globalAlpha=1}
    else if(u.k==="yemoja"){// l'éventail lance une vague qui roule jusqu'à la cible
     const d=tx<sx?-1:1,wx=Math.round(sx+(tx-sx)*k),wy=Math.round(u.y*T+27+oy+(v.y-u.y)*T*k),h=9+13*Math.sin(Math.min(1,k*1.25)*1.9),al=k>.88?(1-k)/.12:1;ctx.save();ctx.translate(wx,wy);ctx.scale(d,1);ctx.globalAlpha=al;
     for(const[a,c]of[[1,"#17407e"],[.86,"#2f7fd0"],[.62,"#6fc0f0"]]){ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(-22*a,2);ctx.quadraticCurveTo(-7*a,-1,-3*a,-h*a);ctx.quadraticCurveTo(3*a,-h*1.35*a,12*a,-h*.78*a);ctx.quadraticCurveTo(5*a,-h*.85*a,6*a,-h*.4*a);ctx.quadraticCurveTo(8*a,0,14*a,2);ctx.fill()}
     ctx.fillStyle="#f4fbff";for(let i=0;i<9;i++){const q=i/8,b=reduce?0:Math.sin(t/60+i*1.7);ctx.fillRect(Math.round(-4+q*17),Math.round(-h*(1.02+.22*Math.sin(q*2.6))+q*q*h*.36+b),2,2)}for(let i=0;i<7;i++)ctx.fillRect(Math.round(-19+i*5+Math.sin(t/70+i)*1.5),Math.round(1-(i%2)),3,1);ctx.restore()}
    else if(u.k==="isis"){for(const[r,c]of[[6,"#2f8fb8"],[4.5,"#7fdfe6"],[2.5,"#f0fffb"]]){ctx.fillStyle=c;ctx.beginPath();ctx.arc(Math.round(x),Math.round(y),r,0,7);ctx.fill()}}
    else for(let i=0;i<5;i++){const q=Math.max(0,k-i*.05),xx=sx+(tx-sx)*q,yy=sy+(ty-sy)*q-Math.sin(q*3.14)*10;ctx.strokeStyle=(u.k==="asase"?"rgba(143,224,138,":"rgba(242,210,122,")+(1-i*.18)+")";ctx.lineWidth=2;ctx.beginPath();ctx.arc(xx,yy,6-i,-1.2,1.2);ctx.stroke()}
    if(Math.random()<.8)parts.push({x:x-ox,y:y-oy,vx:(Math.random()-.5),vy:(Math.random()-.5),life:.5,c:Math.random()<.5?"#f2d27a":"#9cc3dd"})}
   else if(!v.hit){hitMark(v,t,fx.dmgV);if(v.k)v.pose="touche";burst(v.x*T+16,v.y*T+14,["#f2d27a","#9cc3dd","#ffffff"],26);shake(true)}else shake(false)}
  else end()}
 else if(fx.k==="att"){const v=fx.target,dx=Math.sign(v.x-u.x),dy=Math.sign(v.y-u.y),tp=300,ts=260;if(dx)u.face=dx;
  if(e<tp){u.pose="prep";u.px=u.x-dx*.15;u.py=u.y-dy*.15}
  else if(e<tp+ts){const k=(e-tp)/ts,l=Math.min(1,k*2.5)*.55;u.pose="frappe";u.px=u.x+dx*l;u.py=u.y+dy*l;
   if(k>.3&&!v.hit){hitMark(v,t,fx.dmgV);if(v.k)v.pose="touche";burst(v.x*T+16,v.y*T+16,[P.white,P.ochre,P.red],28)}
   if(v.hit&&v.k){v.px=v.x+dx*.25*Math.min(1,(k-.3)*3);v.py=v.y+dy*.25*Math.min(1,(k-.3)*3)}
   if(k<.85&&!ANIM[u.k]?.n){ctx.strokeStyle="rgba(244,236,216,"+(1-k)+")";ctx.lineWidth=2;ctx.beginPath();ctx.arc(v.x*T+8+ox,v.y*T+12+oy,13,-1.9+k*.5,.7+k*.5);ctx.stroke()}
   shake(k>.3&&k<.7)}
  else if(e<tp+ts+320){const l=.55*(1-(e-tp-ts)/320);u.px=u.x+dx*l;u.py=u.y+dy*l;if(v.k&&v.px!==undefined){v.px=v.x+(v.px-v.x)*.9;v.py=v.y+(v.py-v.y)*.9}}
  else end()}
 else if(fx.k==="shango"){const cx=u.x*T+16+ox,cy=u.y*T+oy+6,f=HEROES.shango.frames?.pouvoir,CH=1000;
  const axe=f&&f.ok?[u.x*T+16-f.footX+f.width*.78+ox,u.y*T+28-f.bottom+3+oy]:ANIM.shango?[u.x*T+16+7*u.face+ox,u.y*T-19+oy]:[cx+6,cy-16];u.pose="pouvoir";
  const dk=Math.min(1,e/400)*Math.max(0,Math.min(1,1-(e-CH-900)/500));
  if(dk>0){const g=ctx.createRadialGradient(cx,cy,10,cx,cy,150);g.addColorStop(0,"rgba(8,10,30,0)");g.addColorStop(.3,"rgba(8,10,30,"+(.35*dk)+")");g.addColorStop(1,"rgba(8,10,30,"+(.62*dk)+")");ctx.fillStyle=g;ctx.fillRect(-ox,-oy,W*T,H*T)}
  if(e<CH+700){const pulse=.5+.5*Math.sin(e/55),r=18+6*pulse;const ag=ctx.createRadialGradient(cx,cy,2,cx,cy,r+12);ag.addColorStop(0,"rgba(190,220,255,"+(.5*Math.min(1,e/300))+")");ag.addColorStop(1,"rgba(120,170,255,0)");ctx.fillStyle=ag;ctx.fillRect(cx-r-14,cy-r-14,2*r+28,2*r+28);
   const n=e<CH?2+Math.floor(e/180):6;for(let i=0;i<n;i++){const a0=Math.random()*6.28,R0=7+Math.random()*6,R1=17+Math.random()*13;let x=cx+Math.cos(a0)*R0,y=cy+Math.sin(a0)*R0;
    ctx.strokeStyle=i%2?"#9ec7ff":"#f4ecd8";ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(x,y);for(let s=0;s<4;s++){const a=a0+(Math.random()-.5)*1.3,R=R0+(R1-R0)*(s+1)/4;x=cx+Math.cos(a)*R;y=cy+Math.sin(a)*R;ctx.lineTo(x,y)}ctx.stroke()}
   if(Math.random()<.7)parts.push({x:u.x*T+16+(Math.random()-.5)*24,y:u.y*T+24,vx:(Math.random()-.5)*.4,vy:-1-Math.random()*1.6,life:.8,c:Math.random()<.5?"#9ec7ff":"#f2c14e"});shake(e>CH-350&&e<CH)}
  if(e>CH-150&&e<CH+260)drawBolt(bolt(axe[0],axe[1],axe[0]+(Math.random()-.5)*8,axe[1]-120),1-(e-CH+150)/700);
  const line=[1,2,3,4].slice(0,FOUDRE).map(i=>[u.x+fx.dir[0]*i,u.y+fx.dir[1]*i]);
  line.forEach(([X,Y],i)=>{const st=CH+150+i*170;if(e>st&&e<st+420){const k=(e-st)/420,X0=X*T+16+ox,Y0=Y*T+20+oy;drawBolt(bolt(X0+(Math.random()-.5)*20,Y0-130,X0,Y0),1-k*.5,true);
   const v=fx.vs.find(q=>q.x===X&&q.y===Y);if(v&&!v.hit){hitMark(v,t,2);v.pose="touche";burst(X*T+16,Y*T+16,[P.white,"#9ec7ff",P.gold],40)}}});
  if(e>CH-100&&e<CH+150+3*170+350)shake(true);else if(e>=CH)shake(false);if(e>CH+1500)end()}
 else if(fx.k==="oshun"){u.pose="pouvoir";const tg=fx.tg,cx=u.x*T+16+ox,cy=u.y*T+8+oy;const g0=ctx.createRadialGradient(cx,cy,2,cx,cy,40);g0.addColorStop(0,"rgba(242,210,122,"+(.5*Math.min(1,e/400))+")");g0.addColorStop(1,"rgba(242,210,122,0)");ctx.fillStyle=g0;ctx.fillRect(cx-44,cy-44,88,88);
  if(tg){const k=Math.min(1,Math.max(0,(e-300)/700)),tx=tg.x*T+16+ox,ty=tg.y*T+12+oy;
   for(let i=0;i<16;i++){const q=(i/16+e/700)%1;if(q>k)continue;const xx=cx+(tx-cx)*q,yy=cy+(ty-cy)*q-Math.sin(q*3.14)*24+Math.sin(i+e/80)*2;ctx.fillStyle=i%2?"#9cc3dd":"#f2d27a";ctx.fillRect(Math.round(xx),Math.round(yy),3,3)}
   if(k>=1&&!fx.h){fx.h=1;tg.flash=t;burst(tg.x*T+16,tg.y*T+10,["#f2d27a","#9cc3dd","#ffffff"],30)}}if(e>1800)end()}
 else if(fx.k==="ogun"||fx.k==="yaa"){u.pose="pouvoir";const cx=u.x*T+16+ox,cy=u.y*T+20+oy,R=Math.min(1,e/700)*T*(fx.k==="ogun"?2.4:1.4),c1=fx.k==="ogun"?"240,138,60":"212,85,58";
  ctx.strokeStyle="rgba("+c1+","+Math.max(0,1-e/1600)+")";ctx.lineWidth=3;ctx.beginPath();ctx.arc(cx,cy,R,0,7);ctx.stroke();
  if(e<900&&Math.random()<.9)for(let i=0;i<3;i++)parts.push({x:u.x*T+16+(Math.random()-.5)*10,y:u.y*T,vx:(Math.random()-.5)*4,vy:-Math.random()*3.5,life:1,c:Math.random()<.5?"#f2c14e":fx.k==="ogun"?"#f08a3c":"#c8322b"});
  if(e>700&&!fx.buf){fx.buf=true;for(const v of fx.al){v.flash=t;burst(v.x*T+16,v.y*T+16,["#f2c14e","#f08a3c"],14)}}shake(e>650&&e<900);if(e>1700)end()}
 else if(fx.k==="oya"){u.pose="pouvoir";const cx=u.x*T+16+ox,cy=u.y*T+16+oy,R=8+Math.min(1,e/900)*T*2;
  for(let j=0;j<5;j++){const a0=e/140+j*1.26,r=R*(0.45+j*.13);ctx.strokeStyle="rgba("+(j%2?"244,236,252":"178,140,214")+","+Math.max(0,.85-e/2200)+")";ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(cx,cy+4,r,r*.45,0,a0,a0+2.2);ctx.stroke()}
  if(e<1500&&Math.random()<.9)parts.push({x:u.x*T+16+(Math.random()-.5)*40,y:u.y*T+16+(Math.random()-.5)*16,vx:(Math.random()-.5)*5,vy:-Math.random()*1.5,life:.8,c:Math.random()<.5?"#f4ecfc":"#b28cd6"});
  if(e>800){const k=Math.min(1,(e-800)/450);for(const p of fx.ps){const v=p.v;v.px=p.from[0]+(p.to[0]-p.from[0])*k;v.py=p.from[1]+(p.to[1]-p.from[1])*k;v.pose="touche";if(k>=1&&!v.hit){v.hit=true;v.flash=t;if(p.hit){v.dmg=t;v.dmgV=1;burst(v.px*T+16,v.py*T+16,["#f6ebdc","#b8a48e",P.red],18)}}}}
  shake(e>800&&e<1100);if(e>2000){for(const p of fx.ps){p.v.x=p.to[0];p.v.y=p.to[1]}end()}}
 else if(fx.k==="yemoja"){u.pose="pouvoir";const al=fx.tg,cx=u.x*T+16+ox,cy=u.y*T+20+oy;for(let j=0;j<3;j++){const r=((e/9)+j*14)%42;ctx.strokeStyle="rgba(156,195,221,"+Math.max(0,(1-r/42)*(1-e/2400))+")";ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(cx,cy+6,r,r*.4,0,0,7);ctx.stroke()}
  if(al&&e>700){const k=Math.min(1,(e-700)/500),bx=al.x*T+16+ox,by=al.y*T+14+oy;if(!fx.sh){fx.sh=1;al.flash=t;burst(bx-ox,by-oy,["#9cc3dd","#f6ebdc","#4b86b4"],18)}
   ctx.fillStyle="rgba(75,134,180,"+(.28*k)+")";ctx.strokeStyle="rgba(156,195,221,"+(.9*k)+")";ctx.lineWidth=2;ctx.beginPath();ctx.arc(bx,by,15*k+3,0,7);ctx.fill();ctx.stroke();
   if(e>900){ctx.font="10px Tiny5,monospace";ctx.textAlign="center";ctx.fillStyle=P.ink;ctx.fillText("+"+RULES.bouclier,bx+1,by-18);ctx.fillStyle="#9cc3dd";ctx.fillText("+"+RULES.bouclier,bx,by-19)}}
  if(e<1200&&Math.random()<.6)parts.push({x:u.x*T+16+(Math.random()-.5)*20,y:u.y*T+24,vx:(Math.random()-.5)*1.5,vy:-Math.random()*2,life:.7,c:Math.random()<.5?"#9cc3dd":"#f6ebdc"});if(e>2100)end()}
 else if(fx.k==="esu"){u.pose="pouvoir";const pf=(x,y)=>{for(let i=0;i<22;i++)parts.push({x:x*T+16+(Math.random()-.5)*14,y:y*T+18+(Math.random()-.5)*14,vx:(Math.random()-.5)*3,vy:(Math.random()-.5)*3,life:.9,c:["#c8322b","#26222e","#f6ebdc"][i%3]})};
  if(e>900&&!fx.gone){fx.gone=1;pf(u.x,u.y);u.hide=true}
  if(e>1300&&!fx.back){fx.back=1;u.x=u.px=fx.dest[0];u.y=u.py=fx.dest[1];u.hide=false;pf(u.x,u.y);panTo(u.x,u.y)}
  if(e<900&&ANCIENS){const cx=u.x*T+16+ox,cy=u.y*T+28+oy;ctx.strokeStyle="rgba(242,210,122,"+(e/900)+")";ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(cx-14,cy);ctx.lineTo(cx+14,cy);ctx.moveTo(cx,cy-6);ctx.lineTo(cx,cy+6);ctx.stroke()}if(e>1900)end()}
 else if(fx.k==="ochosi"){u.pose="pouvoir";const v=fx.tg;
  if(e<700&&!ANCIENS);else if(e<700){const cx=u.x*T+16+ox+(u.face<0?-8:8),cy=u.y*T+10+oy,r=4+Math.sin(e/60)*2;ctx.fillStyle="rgba(242,193,78,"+(e/700)+")";ctx.beginPath();ctx.arc(cx,cy,r,0,7);ctx.fill()}
  else if(v&&e<1050){const k=(e-700)/350,sx=u.x*T+16+ox,sy=u.y*T+10+oy,tx=v.x*T+16+ox,ty=v.y*T+14+oy,x=sx+(tx-sx)*k,y=sy+(ty-sy)*k,ang=Math.atan2(ty-sy,tx-sx);
   ctx.save();ctx.translate(x,y);ctx.rotate(ang);ctx.fillStyle="rgba(150,220,110,.4)";ctx.fillRect(-Math.min(40,Math.hypot(x-sx,y-sy)),-3,Math.min(40,Math.hypot(x-sx,y-sy)),6);ctx.fillStyle="#c4f08c";ctx.fillRect(-18,-1,18,2);ctx.fillStyle="#f6ebdc";ctx.fillRect(0,-2,4,4);ctx.restore();
   if(Math.random()<.8)parts.push({x:x-ox,y:y-oy,vx:0,vy:0,life:.4,c:"#c4f08c"})}
  else if(v&&!fx.h){fx.h=1;hitMark(v,t,fx.dmgV);v.pose="touche";burst(v.x*T+16,v.y*T+14,["#c4f08c","#56aa5c","#ffffff"],30);shake(true)}
  if(e>1300&&e<1500)shake(false);if(e>1800)end()}
 else if(fx.k==="anansi"){const v=fx.target,k=Math.min(1,Math.max(0,(e-500)/600));
  ctx.strokeStyle="rgba(244,236,216,.9)";ctx.lineWidth=1;for(let i=0;i<3;i++){ctx.beginPath();ctx.moveTo(u.px*T+16+ox,u.py*T+8+oy+i*2);ctx.quadraticCurveTo((u.px+v.px)/2*T+ox,(u.py+v.py)/2*T-40+oy,v.px*T+16+ox,v.py*T+8+oy+i*2);ctx.stroke()}
  if(!fx.a){fx.a=[u.x,u.y];fx.b=[v.x,v.y]}const ez=k*k*(3-2*k);u.px=fx.a[0]+(fx.b[0]-fx.a[0])*ez;u.py=fx.a[1]+(fx.b[1]-fx.a[1])*ez;v.px=fx.b[0]+(fx.a[0]-fx.b[0])*ez;v.py=fx.b[1]+(fx.a[1]-fx.b[1])*ez;
  if(k>=1&&!fx.sw){fx.sw=true;burst(fx.b[0]*T+16,fx.b[1]*T,[P.gold,P.purple,P.white]);burst(fx.a[0]*T+16,fx.a[1]*T,[P.gold,P.purple,P.white])}
  if(e>1700)end()}
 else if(fx.k==="sasa"){u.pose="pouvoir";const v=fx.tg,k=Math.min(1,Math.max(0,(e-400)/500)),ez=1-Math.pow(1-k,3);
  const sx=u.x*T+16+ox,sy=u.y*T+12+oy;v.px=fx.from[0]+(fx.to[0]-fx.from[0])*ez;v.py=fx.from[1]+(fx.to[1]-fx.from[1])*ez;const tx=v.px*T+16+ox,ty=v.py*T+12+oy;
  ctx.strokeStyle="#3d3848";ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(sx,sy);ctx.quadraticCurveTo((sx+tx)/2,Math.min(sy,ty)-16,tx,ty);ctx.stroke();ctx.strokeStyle=P.mountL;ctx.lineWidth=1;ctx.stroke();
  if(k>=1&&!fx.h){fx.h=1;hitMark(v,t,2);v.pose="touche";burst(v.px*T+16,v.py*T+14,[P.red,P.ink,P.white],26);shake(true)}if(e>1250)shake(false);if(e>1500)end()}
 else if(fx.k==="asase"){u.pose="pouvoir";const k=Math.min(1,e/900);
  for(const[X,Y]of fx.ts){const cx=X*T+16+ox,cy=Y*T+16+oy;ctx.fillStyle="rgba(47,90,42,"+(.55*k)+")";ctx.beginPath();ctx.arc(cx,cy,14*k,0,7);ctx.fill();if(Math.random()<.15)parts.push({x:X*T+16,y:Y*T+20,vx:(Math.random()-.5),vy:-1-Math.random()*1.5,life:.7,c:Math.random()<.5?"#6a9a3a":"#2f5a2a"})}
  shake(e>800&&e<1000);if(e>1600)end()}
 // ----- Égypte -----
 else if(fx.k==="horus"){const v=fx.tg,k=Math.min(1,Math.max(0,(e-300)/600)),ez=k*k*(3-2*k),A=fx.from,B=fx.to;u.pose="pouvoir";if(v.x!==A[0])u.face=Math.sign(v.x-A[0]);
  u.px=A[0]+(B[0]-A[0])*ez;u.py=A[1]+(B[1]-A[1])*ez-Math.sin(ez*3.14)*1.6;ctx.fillStyle="rgba(13,9,7,"+(.35*(1-Math.sin(ez*3.14)*.5))+")";ctx.beginPath();ctx.ellipse((A[0]+(B[0]-A[0])*ez)*T+16+ox,(A[1]+(B[1]-A[1])*ez)*T+28+oy,9,3,0,0,7);ctx.fill();
  if(k>0&&k<1)for(let i=0;i<2;i++)parts.push({x:u.px*T+16+(Math.random()-.5)*20,y:u.py*T+20,vx:(Math.random()-.5),vy:Math.random(),life:.7,c:["#f2c14e","#4b86b4","#f6ebdc"][Math.floor(Math.random()*3)]});
  if(k>=1&&!fx.h){fx.h=1;hitMark(v,t,2);v.pose="touche";burst(v.x*T+16,v.y*T+14,["#f2c14e","#f6ebdc","#4b86b4"],30);shake(true)}if(e>1150)shake(false);if(e>1500)end()}
 else if(fx.k==="isis"){u.pose="pouvoir";const cx=u.x*T+16+ox,cy=u.y*T+14+oy,k=Math.min(1,e/700),al=Math.max(0,1-Math.max(0,e-1300)/500);
  for(let j=0;j<2;j++){const r=Math.max(0,(e/1300-j*.28))*52;if(r>0&&r<52){ctx.strokeStyle="rgba(120,214,230,"+(.8*(1-r/52)*al)+")";ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(cx,cy+13,r,r*.42,0,0,7);ctx.stroke()}}
  if(e>800){const q=Math.min(1,(e-800)/350);for(const v of fx.al){const bx=v.x*T+16+ox,by=v.y*T+14+oy;ctx.fillStyle="rgba(70,170,210,"+(.25*q*al)+")";ctx.strokeStyle="rgba(150,226,236,"+(.95*q*al)+")";ctx.lineWidth=2;ctx.beginPath();ctx.arc(bx,by,4+13*q,0,7);ctx.fill();ctx.stroke()}
   if(!fx.h){fx.h=1;for(const v of fx.al){v.flash=t;burst(v.x*T+16,v.y*T+14,["#7fd6e6","#f6ebdc"],12)}}}if(e>1800)end()}
 else if(fx.k==="osiris"){u.pose="pouvoir";const[X,Y]=fx.dest,cx=X*T+16+ox,cy=Y*T+26+oy,k=Math.min(1,Math.max(0,(e-250)/800)),al=Math.max(0,1-Math.max(0,e-1250)/450);
  ctx.fillStyle="rgba(95,180,106,"+(.3*k*al)+")";ctx.fillRect(cx-11,cy-46*k,22,46*k);ctx.fillStyle="rgba(242,210,122,"+(.35*k*al)+")";ctx.fillRect(cx-5,cy-46*k,10,46*k);
  ctx.strokeStyle="rgba(143,224,138,"+(.9*al)+")";ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(cx,cy,14*k+2,5*k+1,0,0,7);ctx.stroke();
  for(let i=0;i<5;i++){const h=(8+i%2*5)*k,x=cx-12+i*6;ctx.fillStyle="#6a9a3a";ctx.fillRect(Math.round(x),Math.round(cy-h),1,Math.round(h));ctx.fillStyle="#f2c14e";ctx.fillRect(Math.round(x)-1,Math.round(cy-h)-3,3,3)}
  if(Math.random()<.7)parts.push({x:X*T+16+(Math.random()-.5)*20,y:Y*T+26,vx:(Math.random()-.5)*.4,vy:-1-Math.random()*1.5,life:.9,c:Math.random()<.5?"#8fe08a":"#f2d27a"});if(e>1100&&!fx.h){fx.h=1;burst(X*T+16,Y*T+12,["#8fe08a","#f2d27a","#f6ebdc"],34)}if(e>1700)end()}
 else if(fx.k==="seth"){u.pose="pouvoir";const[X,Y]=fx.at,cx=X*T+16+ox,cy=Y*T+16+oy,k=Math.min(1,e/500),al=Math.max(0,1-Math.max(0,e-1300)/450);
  ctx.fillStyle="rgba(214,150,70,"+(.3*k*al)+")";ctx.fillRect(cx-48,cy-48,96,96);
  for(let i=0;i<14;i++){const y=cy-44+i*6.6,ph=e/(90+i%4*22)+i*1.7,l=18+i%5*7,x=cx+Math.sin(ph)*(44-l*.4);ctx.strokeStyle=(i%3?"rgba(232,178,92,":"rgba(200,50,43,")+(.75*k*al)+")";ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x-l/2,y);ctx.quadraticCurveTo(x,y-5,x+l/2,y);ctx.stroke()}
  if(e<1400)for(let i=0;i<3;i++)parts.push({x:X*T+16+(Math.random()-.5)*96,y:Y*T+16+(Math.random()-.5)*96,vx:2+Math.random()*3,vy:(Math.random()-.5),life:.5,c:Math.random()<.6?"#e8b25c":"#a8702b"});
  if(e>750&&!fx.h){fx.h=1;for(const v of fx.vs){hitMark(v,t,1);v.pose="touche";burst(v.x*T+16,v.y*T+16,["#e8b25c","#c8322b"],14)}}shake(e>500&&e<1100);if(e>1750)end()}
 else if(fx.k==="anubis"){u.pose="pouvoir";const v=fx.tg,cx=v.x*T+16+ox,cy=v.y*T-14+oy,k=Math.min(1,e/300),al=Math.max(0,1-Math.max(0,e-1200)/350),inc=e<900?Math.sin(e/140)*.35*(1-e/900):Math.min(1,(e-900)/160)*.45;
  ctx.save();ctx.globalAlpha=k*al;ctx.translate(cx,cy);for(const[X,Y,W,H]of[[-3,-11,6,24],[-8,9,16,6]]){ctx.fillStyle="#0d0907";ctx.fillRect(X,Y,W,H)}ctx.strokeStyle="#0d0907";ctx.lineWidth=6;{const y=Math.sin(inc)*12;ctx.beginPath();ctx.moveTo(-14,-7+y);ctx.lineTo(14,-7-y);ctx.stroke();ctx.fillRect(-19,-5+y,13,10);ctx.fillRect(7,-6-y,13,11)}ctx.fillStyle="#f2c14e";ctx.fillRect(-1,-9,2,20);ctx.fillRect(-6,11,12,2);
  const dx=13,dy=Math.sin(inc)*12;ctx.strokeStyle="#f2d27a";ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-dx,-7+dy);ctx.lineTo(dx,-7-dy);ctx.stroke();ctx.fillStyle="#b8862e";ctx.fillRect(-dx-4,1+dy,9,2);ctx.fillRect(dx-4,1-dy,9,2);
  ctx.fillStyle="#d4553a";ctx.fillRect(-dx-2,-3+dy,5,4);ctx.fillStyle="#f6ebdc";ctx.fillRect(dx,-4-dy,2,5);ctx.restore();
  if(e>1060&&!fx.h){fx.h=1;hitMark(v,t,fx.dmgV);v.pose="touche";burst(v.x*T+16,v.y*T+12,["#26222e","#f2c14e","#9b6bd0"],34);shake(true)}if(e>1250)shake(false);if(e>1650)end()}
 else if(fx.k==="sekhmet"){u.pose="pouvoir";const k=Math.min(1,Math.max(0,(e-300)/500));
  if(e>300&&e<1300)for(let i=0;i<6;i++){const q=fx.ts[Math.floor(Math.random()*fx.ts.length)]||[u.x,u.y],a=Math.random()*k;parts.push({x:(u.x+(q[0]-u.x)*a)*T+16+(Math.random()-.5)*14,y:(u.y+(q[1]-u.y)*a)*T+16+(Math.random()-.5)*14,vx:fx.dir[0]*(1+Math.random()*2),vy:fx.dir[1]*(1+Math.random()*2)-.6,life:.7,c:["#f2c14e","#f08a3c","#d4553a","#fff3c4"][Math.floor(Math.random()*4)]})}
  for(const[X,Y]of fx.ts){const d=man({x:X,y:Y},u),a=Math.max(0,Math.min(1,k*3-d+1))*Math.max(0,1-Math.max(0,e-1100)/400);ctx.fillStyle="rgba(240,138,60,"+(.5*a)+")";ctx.fillRect(X*T+ox+1,Y*T+oy+1,T-2,T-2);for(let i=0;i<4;i++){const h=(8+((e/60+i*3)%5)*3)*a;ctx.fillStyle=i%2?"#f2c14e":"#d4553a";ctx.fillRect(X*T+ox+4+i*7,Y*T+oy+28-h,4,h)}}
  if(e>750&&!fx.h){fx.h=1;for(const v of fx.vs){hitMark(v,t,2);v.pose="touche";burst(v.x*T+16,v.y*T+14,["#f2c14e","#f08a3c","#d4553a"],20)}}shake(e>500&&e<950);if(e>1600)end()}
 else if(fx.k==="sobek"){u.pose="pouvoir";const v=fx.tg,dx=v.x-u.x,dy=v.y-u.y,k=Math.min(1,Math.max(0,(e-250)/220)),cx=v.x*T+16+ox,cy=v.y*T+14+oy,o=e<470?18*(1-k)+3:e<950?3:3+(e-950)/14,al=e<250?e/250:Math.max(0,1-Math.max(0,e-950)/350);
  const l=.25*k*(e<950?1:Math.max(0,1-(e-950)/300));u.px=u.x+dx*l;u.py=u.y+dy*l;ctx.globalAlpha=al;
  for(const sd of [-1,1])for(let i=0;i<5;i++){const x=Math.round(cx-13+i*5.5),h=i%2?6:8,y=Math.round(cy+sd*(o+4)-sd*Math.abs(i-2));
   for(const[c,g]of[["#0d0907",1],["#f6ebdc",0]]){ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(x-g,y+sd*g);ctx.lineTo(x+5+g,y+sd*g);ctx.lineTo(x+2.5,y-sd*(h+g*1.6));ctx.fill()}}ctx.globalAlpha=1;
  if(e>470&&!fx.h){fx.h=1;hitMark(v,t,3);v.pose="touche";burst(v.x*T+16,v.y*T+14,["#c8322b","#4b86b4","#f6ebdc"],30);shake(true)}if(e>800)shake(false);if(e>1400)end()}
 else end()}
function shake(on){cv.style.transform=on&&!reduce?`translate(${(Math.random()-.5)*6}px,${(Math.random()-.5)*4}px)`:""}
function end(){cv.style.transform="";for(const v of G.units){v.hit=false;if(!v.oubli){v.px=v.x;v.py=v.y}v.pose=null;v.walking=false}fx=null;const r=fxDone;fxDone=null;if(r)r()}

// ---------- boucle de rendu ----------
function frame(t){requestAnimationFrame(frame);if(!G)return;try{frameBody(t)}catch(err){console.error(err);ctx.setTransform(Q,0,0,Q,0,0);if(fx)end()}}
function frameBody(t){
 if(!cielOn&&CIEL){CIEL=CIEL<1?0:CIEL*.88;clampCam()}
 if(camGoal){cam.x+=(camGoal.x-cam.x)*.12;cam.y+=(camGoal.y-cam.y)*.12;clampCam();if(Math.abs(camGoal.x-cam.x)+Math.abs(camGoal.y-cam.y)<2)camGoal=null}
 ctx.setTransform(zoom*Q,0,0,zoom*Q,0,0);ctx.imageSmoothingEnabled=false;ctx.clearRect(0,0,LW/zoom,LH/zoom);
 const vw=(BVW/zoom)*T,vh=(BVH/zoom)*T;ctx.drawImage(base,cam.x,cam.y,vw,vh,0,0,vw,vh);if(G.opts.seche){ctx.fillStyle="rgba(226,150,52,"+Math.min(.24,.08+G.turn*.018)+")";ctx.fillRect(0,0,vw,vh)}
 const ox=-cam.x,oy=-cam.y,x0=Math.max(0,Math.floor(cam.x/T)),y0=Math.max(0,Math.floor(cam.y/T)),x1=Math.min(W-1,x0+Math.ceil(BVW/zoom)+1),y1=Math.min(H-1,y0+Math.ceil(BVH/zoom)+1);
 for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const c=map[y][x];if(c.t==="river"){for(let k=0;k<3;k++){const ph=(t/380+hash(x,y,k))%1;ctx.fillStyle="rgba(220,240,255,"+(.75*Math.sin(Math.PI*ph))+")";ctx.fillRect(x*T+ox+Math.floor(hash(x,y,k+3)*24),y*T+oy+Math.floor(ph*30),6,1)}continue}if(!["deep","water"].includes(c.t))continue;
  for(let k=0;k<4;k++){const ph=(t/700+hash(x,y,k))%1;ctx.fillStyle=ph<.5?P.foam:P.shallow;ctx.fillRect(x*T+ox+Math.floor(hash(x,y,k+3)*27),y*T+oy+Math.floor(ph*30),4,1)}}
 // villages et Foyers
 for(const v of villages){hutAt(v.x*T+ox+1,v.y*T+oy+12,v.team);hutAt(v.x*T+ox+15,v.y*T+oy+4,null)}
 for(const tm of CAMPS()){const f=G.teams[tm].foyer,X=f.x*T+ox,Y=f.y*T+oy;if(f.absent)continue;if(f.str>0){ox_=ox;oy_=oy;drawFoyer(X,Y,tm,t,f.lvl)}
  else if(f.chute&&t-f.chute>=0&&t-f.chute<CHUTE){ox_=ox;oy_=oy;drawChute(X,Y,tm,t-f.chute,f.lvl)}
  else{ctx.fillStyle="rgba(20,14,20,.6)";ctx.fillRect(X+4,Y+14,24,12);ctx.fillStyle=P.clayD;ctx.fillRect(X+6,Y+18,6,4);ctx.fillRect(X+18,Y+20,8,3);if(Math.random()<.2)parts.push({x:f.x*T+10+Math.random()*12,y:f.y*T+14,vx:0,vy:-.6,life:.8,c:"#5a5560"})}
  if(!fogOn||tm===ME||explored[f.y][f.x]){const w=28,r=f.str/f.max;ctx.fillStyle=P.ink;ctx.fillRect(X+2,Y+30,w,4);ctx.fillStyle=P[tm];ctx.fillRect(X+3,Y+31,Math.round((w-2)*r),2)}}
 // autels : dessinés sur leur propre case (cadre de la couleur du camp, flamme de Ferveur posée sur la pierre)
 {const fA=icoImg("Ferveur");for(const a of altars){const TX=a.x*T+ox,TY=a.y*T+oy,g=.5+.5*Math.sin(t/300),col=a.team?CRGB[a.team]:MULTI()?"150,132,112":"242,193,78";
  const rg=ctx.createRadialGradient(TX+16,TY+16,2,TX+16,TY+16,24);rg.addColorStop(0,"rgba("+col+","+(.3+.2*g)+")");rg.addColorStop(1,"rgba("+col+",0)");ctx.fillStyle=rg;ctx.fillRect(TX-8,TY-8,48,48);
  ctx.fillStyle="rgba("+col+","+(.1+.08*g)+")";ctx.fillRect(TX+1,TY+1,T-2,T-2);ctx.strokeStyle="rgba("+col+","+(.55+.4*g)+")";ctx.lineWidth=2;ctx.strokeRect(TX+1,TY+1,T-2,T-2);
  ctx.fillStyle=P.ink;ctx.fillRect(TX+7,TY+17,18,11);ctx.fillStyle=P.mount;ctx.fillRect(TX+9,TY+19,14,8);ctx.fillStyle=P.mountL;ctx.fillRect(TX+8,TY+17,16,3);
  if(a.v>1){ctx.fillStyle=P.gold;ctx.fillRect(TX+11,TY+22,10,2)}
  if(fA)ctx.drawImage(fA,TX+8,TY+2+Math.round(g));else{ctx.fillStyle="rgba("+col+",1)";ctx.fillRect(TX+13,TY+8,6,8)}}}
 // repères : autels à prendre, invocation possible au Foyer
 const fI=icoImg("Ferveur"),lab=(txt,x,y,col)=>{ctx.font="8px Tiny5,'Pixelify Sans',monospace";ctx.textAlign="center";const w=Math.ceil(ctx.measureText(txt).width)+6;ctx.fillStyle="rgba(13,9,7,.85)";ctx.fillRect(Math.round(x-w/2),y-8,w,11);ctx.fillStyle=col;ctx.fillText(txt,x,y)};
 const but=lieu();if(but&&(G.tab||G.etapes))dessinCachette(but.x*T+ox,but.y*T+oy,t);if(but&&G.opts.goal.objet==="wututu")dessinFeu(but.x*T+ox+16,but.y*T+oy+26,t);if(G.tab&&!G.tab.by&&tileSeen(G.tab.x,G.tab.y)){PORTE().des(G.tab.x*T+ox+16,G.tab.y*T+oy+26,t,1);if(G.cur===ME&&!G.over)lab(PORTE().nom,G.tab.x*T+ox+16,G.tab.y*T+oy+2,"#f2d27a")}
 if(but&&(G.tab||G.etapes||G.forge!=null)&&G.cur===ME&&!G.over)lab(but.nom,but.x*T+ox+16,but.y*T+oy-4,"#f2d27a");
 if(G.cur===ME&&!G.over)for(const a of altars){if(fogOn&&!explored[a.y][a.x])continue;const X=a.x*T+ox+16,tY=a.y*T+oy;
  const on=live().find(u=>u.team===ME&&u.x===a.x&&u.y===a.y);
  if(!allie(a.team,ME)){const cl=on?"#8cc4ff":a.team?(MULTI()?P[a.team]:"#ff9b80"):"#f2d27a";lab(but&&but.x===a.x&&but.y===a.y?but.nom:on?"à toi en fin de tour":a.team?(MULTI()?"autel "+NOMA[a.team]:"autel adverse"):`autel · +${a.v} Ferveur/tour`,X,tY-6,cl);ctx.fillStyle="rgba(13,9,7,.85)";ctx.beginPath();ctx.moveTo(X-4,tY-3);ctx.lineTo(X+4,tY-3);ctx.lineTo(X,tY+2);ctx.fill()}}
 {const me=G.teams[ME],f=me.foyer;if(G.cur===ME&&!G.over&&me.roster.length&&me.off>=invokeCost(ME)){const X=f.x*T+ox+16,Y=f.y*T+oy-42+Math.round(Math.sin(t/200)*2);if(fI)ctx.drawImage(fI,X-8,Y-14);lab("Invoquer !",X,Y+10,"#f08a3c")}}
 if(OBJ&&OBJ.u&&!OBJ.u.moved&&G.cur===ME&&!fx&&!G.over&&guide()&&G.turn<=3&&altarAt(OBJ.x,OBJ.y)){const pa=chemin(OBJ.u,OBJ.x,OBJ.y);
  pa.forEach(([x,y],i)=>{if(i===pa.length-1)return;const a=.35+.65*Math.max(0,Math.sin(t/180-i*.7));ctx.globalAlpha=a;ctx.fillStyle=P.ink;ctx.fillRect(x*T+ox+11,y*T+oy+11,11,11);ctx.fillStyle="#f2d27a";ctx.fillRect(x*T+ox+12,y*T+oy+12,9,9);ctx.fillStyle="#fff3c4";ctx.fillRect(x*T+ox+12,y*T+oy+12,3,3)});ctx.globalAlpha=1}
 if(OBJ&&OBJ.x!=null&&G.cur===ME&&!fx&&!G.over){const X=OBJ.x*T+ox+16,Y=OBJ.y*T+oy-30+Math.round(Math.abs(Math.sin(t/220))*-5);ctx.fillStyle=P.ink;ctx.beginPath();ctx.moveTo(X-7,Y-1);ctx.lineTo(X+7,Y-1);ctx.lineTo(X,Y+9);ctx.fill();ctx.fillStyle="#f2d27a";ctx.beginPath();ctx.moveTo(X-5,Y);ctx.lineTo(X+5,Y);ctx.lineTo(X,Y+7);ctx.fill()}
 // cases : déplacement, attaque, pouvoir
 const my=G.cur===ME&&!busy&&!G.over;
 if(my&&sel&&sel.team===ME&&!fx){
  if((mode==="pow"||mode==="powself"||mode==="defr")&&powTiles){const vz=VISE&&mode==="pow"?[VISE.x,VISE.y]:hover,hv=vz&&mode==="pow"&&powTiles.some(([x,y])=>x===vz[0]&&y===vz[1])?vz:null;
   if(hv){const ts=zoneVisee(sel,hv);for(const[x,y]of ts){ctx.fillStyle="rgba(240,138,60,.45)";ctx.fillRect(x*T+ox,y*T+oy,T,T)}}
   for(const[x,y]of powTiles){ctx.fillStyle="rgba(242,193,78,"+(.28+.1*Math.sin(t/180))+")";ctx.fillRect(x*T+ox,y*T+oy,T,T);ctx.strokeStyle="rgba(242,193,78,.9)";ctx.lineWidth=1;ctx.strokeRect(x*T+ox+1.5,y*T+oy+1.5,T-3,T-3)}}
  else{if(sel.reach){const R=sel.reach,pu=.05*Math.sin(t/250);
    if(!R.bloq){R.bloq=[];const dep=depOf(sel),vu=new Set();for(const k of [...R.dest,key(sel.x,sel.y)]){const[x,y]=k.split(",").map(Number);for(const[dx,dy]of D4){const X=x+dx,Y=y+dy,kk=key(X,Y);if(vu.has(kk)||!inB(X,Y))continue;vu.add(kk);
     const tt=map[Y][X].t;if(["mount","water","deep"].includes(tt)&&bloqueU(sel,X,Y)&&Math.abs(X-sel.x)+Math.abs(Y-sel.y)<=dep&&tileSeenOrExpl(X,Y))R.bloq.push([X,Y])}}}
    for(const[x,y]of R.bloq){ctx.fillStyle="rgba(214,64,52,"+(.2+pu)+")";ctx.fillRect(x*T+ox+2,y*T+oy+2,T-4,T-4);ctx.strokeStyle="rgba(255,110,90,.55)";ctx.lineWidth=1;ctx.setLineDash([3,3]);ctx.strokeRect(x*T+ox+2.5,y*T+oy+2.5,T-5,T-5);ctx.setLineDash([])}
    for(const k of R.dest){const[x,y]=k.split(",").map(Number);const stop=arreteSur(sel,x,y),lent=coutCase(sel,x,y)>1;
     const c=stop?"90,160,235":lent?"255,150,40":"244,236,216";ctx.fillStyle="rgba("+c+","+((stop||lent?.3:.14)+pu)+")";ctx.fillRect(x*T+ox+2,y*T+oy+2,T-4,T-4);ctx.strokeStyle="rgba("+c+","+(stop||lent?.7:.35)+")";ctx.lineWidth=1;ctx.strokeRect(x*T+ox+2.5,y*T+oy+2.5,T-5,T-5);
     if(stop){ctx.fillStyle="rgba(255,255,255,.85)";ctx.fillRect(x*T+ox+11,y*T+oy+15,10,3)}else if(lent){ctx.fillStyle="#2a1a0a";ctx.fillRect(x*T+ox+20,y*T+oy+23,9,5);ctx.fillStyle="#ffc25a";ctx.fillRect(x*T+ox+21,y*T+oy+24,3,3);ctx.fillRect(x*T+ox+25,y*T+oy+24,3,3)}}}
   if(!sel.acted)for(const tg of targetsFrom(sel,sel.x,sel.y,true)){ctx.fillStyle="rgba(212,85,58,"+(.3+.12*Math.sin(t/160))+")";ctx.fillRect(tg.x*T+ox,tg.y*T+oy,T,T);ctx.strokeStyle="rgba(255,140,110,.9)";ctx.lineWidth=2;ctx.strokeRect(tg.x*T+ox+1,tg.y*T+oy+1,T-2,T-2)}}}
 // soldats qui tombent : basculent en arrière puis s'effacent
 for(let i=DYING.length-1;i>=0;i--){const d=DYING[i],e=t-d.t,R=SOLD_AN[d.team];if(e>1100||e<-50||!R){DYING.splice(i,1);continue}let f=R[0][0];if(d.face<0)f=flipped(f);const X=Math.round(d.px*T+ox),Y=Math.round(d.py*T+oy),k=Math.min(1,e/380);
  ctx.globalAlpha=e<700?1:1-(e-700)/400;for(const[sx,sy]of[[-1,-3],[9,1]]){ctx.save();ctx.translate(X+sx+6.5-d.face*k*6,Y+sy+29);ctx.rotate(-d.face*k*1.45);ctx.drawImage(f,-f.footX,-f.bottom);ctx.restore()}ctx.globalAlpha=1}
 // socle et coins de case à la couleur du camp : on sait toujours qui est qui
 const socle=(X,Y,tm,rx,ry)=>{const c=CRGB[tm],a0=ctx.globalAlpha;ctx.fillStyle=`rgba(${c},.5)`;ctx.beginPath();ctx.ellipse(X+16,Y+28,rx,ry,0,0,7);ctx.fill();ctx.strokeStyle=`rgb(${c})`;ctx.lineWidth=2;ctx.stroke();
  ctx.globalAlpha=a0*.85;ctx.fillStyle=`rgb(${c})`;const L=7,e=2;for(const[cx,cy,sx,sy]of[[X+1,Y+1,1,1],[X+T-1,Y+1,-1,1],[X+1,Y+T-1,1,-1],[X+T-1,Y+T-1,-1,-1]]){ctx.fillRect(sx>0?cx:cx-L,sy>0?cy:cy-e,L,e);ctx.fillRect(sx>0?cx:cx-e,sy>0?cy:cy-L,e,L)}ctx.globalAlpha=a0};
if(VD()){VD().sol(envV(t,{orfx:ORFX}));if(fx&&VD().fx[fx.k])VD().fond(fx.k,fxV(t))}
suivreGains();
// unités triées par profondeur
 for(const u of [...G.units].filter(u=>!u.oubli&&!u.hide&&seen(u)).sort((a,c)=>a.py-c.py)){const X=Math.round(u.px*T+ox),Y=Math.round(u.py*T+oy),bob=Math.round(Math.sin(t/320+u.id*1.7));
  const fl=u.flash&&t-u.flash<250&&Math.floor((t-u.flash)/60)%2===0,tired=G.cur===ME&&u.team===ME&&u.acted&&!fx;if(tired)ctx.globalAlpha=.62;const vol=(u.vol||0)*T; // vol : hauteur au-dessus de sa case ; le socle et la barre restent au sol
  if(u.k){ctx.fillStyle="rgba(0,0,0,.3)";ctx.beginPath();ctx.ellipse(X+16,Y+28,10,3.5,0,0,7);ctx.fill();
   socle(X,Y,u.team,13,5);if(vol)ctx.translate(0,-vol);if(u.al!=null)ctx.globalAlpha=u.al;
   const H0=HEROES[u.k],hop=u.walking&&!(H0.anim&&ANIM[u.k].n)?-Math.round(Math.abs(Math.sin(t/55))*2):0,WALK=H0.frames&&!H0.frames.marche2?["marche1","repos","marche1","repos"]:["marche1","marche2","repos","marche2"];
   let f=H0.anim?animFrame(u,H0,t):H0.frames&&(H0.frames[u.walking?WALK[Math.floor(t/150)%4]:(u.pose||"repos")]||H0.frames.repos);const real=f&&f.ok;if(real&&estVariante(u))f=variante(f,u.team);if(real&&u.face<0)f=flipped(f);
   const top=real?Y+28-f.bottom+(H0.anim&&ANIM[u.k].haut||0):Y+2;
   if(u===sel&&!fx){ctx.fillStyle=P.gold;const k=Math.sin(t/150)>0?1:0;ctx.fillRect(X+15,top-9-k,3,3);ctx.fillRect(X+16,top-6-k,1,2)}else peutAgir(u,X+16,top-7,t);
   if(real){if(f.hd){const y0=Y+29-f.bottom+hop,sf=0;dessineHD(f,X+16-f.footX,y0,sf);if(fl){ctx.globalAlpha=.6;ctx.globalCompositeOperation="lighter";dessineHD(f,X+16-f.footX,y0,sf);ctx.globalCompositeOperation="source-over";ctx.globalAlpha=tired?.62:1}}
   else{const fx0=Math.round(X+16-f.footX),fy0=Math.round(Y+28-f.bottom+hop),cut=Math.floor(f.bottom*.55),br=u.pose||u.walking?0:(bob>0?1:0);
    ctx.drawImage(f,0,cut,f.width,f.height-cut,fx0,fy0+cut,f.width,f.height-cut);ctx.drawImage(f,0,0,f.width,cut,fx0,fy0+br,f.width,cut);
    if(fl){ctx.globalAlpha=.6;ctx.globalCompositeOperation="lighter";ctx.drawImage(f,fx0,fy0);ctx.globalCompositeOperation="source-over";ctx.globalAlpha=tired?.62:1}}}
   else{if(fl)ctx.globalCompositeOperation="lighter";{const sp0=estVariante(u)?variante(H0.sprite,u.team):H0.sprite;ctx.drawImage(u.face<0?flipped(sp0):sp0,X+4,Y+(u.walking?2+hop:2+bob*(u.pose?0:1)))};ctx.globalCompositeOperation="source-over"}}
  else{const dir=u.face||1;if(u===sel&&!fx){ctx.fillStyle=P.gold;const k=Math.sin(t/150)>0?1:0;ctx.fillRect(X+15,Y-6-k,3,3)}else peutAgir(u,X+16,Y-5,t);
   const sp=soldierSprite(u.team,dir<0,fl),hurtT=u.pose==="touche"||(u.flash&&t-u.flash<420);socle(X,Y,u.team,15,5.5);if(vol)ctx.translate(0,-vol);
   for(const[sx,sy,a]of[[-1,-3,.85],[9,1,1]]){let f=soldierFrame(u,t,sx);ctx.fillStyle="rgba(0,0,0,.28)";ctx.beginPath();ctx.ellipse(X+sx+10,Y+sy+29,7,2.2,0,0,7);ctx.fill();ctx.globalAlpha=(tired?.62:1)*a;
    if(f){if(hurtT)f=SOLD_AN[u.team][0][0];if(dir<0)f=flipped(f);const fx0=X+sx+6.5-f.footX,fy0=Y+sy+29-f.bottom;
     if(hurtT){ctx.save();ctx.translate(X+sx+6.5,Y+sy+29);ctx.rotate(-dir*.22);ctx.drawImage(f,-f.footX-dir*2,-f.bottom);if(fl){ctx.globalCompositeOperation="lighter";ctx.globalAlpha*=.6;ctx.drawImage(f,-f.footX-dir*2,-f.bottom)}ctx.restore()}
     else{ctx.drawImage(f,fx0,fy0);if(fl){ctx.globalCompositeOperation="lighter";ctx.globalAlpha*=.6;ctx.drawImage(f,fx0,fy0);ctx.globalCompositeOperation="source-over"}}}
    else{const yy=Y+sy+(u.walking?-Math.round(Math.abs(Math.sin(t/70+sx))*2):(sx>0?bob:0));ctx.drawImage(sp,X+sx,yy+28-sp.height+1)}
    ctx.globalAlpha=tired?.62:1}}
  ctx.globalAlpha=1;if(vol)ctx.translate(0,vol);
  // barre de PV
  const bw=22,bx=X+5,by=Y+31;ctx.fillStyle=P.ink;ctx.fillRect(bx-1,by-1,bw+2,4);const sh=u.shield?u.shield.v:0,tot=Math.max(u.max,u.pv+sh);
  ctx.fillStyle=u.pv*3<=u.max?"#e2724f":P[u.team];ctx.fillRect(bx,by,Math.round(bw*u.pv/tot),2);if(sh){ctx.fillStyle="#9cc3dd";ctx.fillRect(bx+Math.round(bw*u.pv/tot),by,Math.round(bw*sh/tot),2)}
  if(porteur(u))PORTE().des(X+27,Y+30,t,.8);
  if(u.chef){const ch=intouchable(u),g=.5+.5*Math.sin(t/220);ctx.strokeStyle=ch?"rgba(176,120,240,"+(.55+.4*g)+")":"rgba(212,85,58,"+(.4+.4*g)+")";ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(X+16,Y+14,15+g*1.5,20+g*1.5,0,0,7);if(ch){ctx.fillStyle="rgba(150,90,220,.14)";ctx.fill()}ctx.stroke()}
  // états : pastilles en colonne à gauche de l'unité (le bouclier se lit déjà sur la barre de PV)
  {const L=etatsDe(u);L.forEach(([k],i)=>pastille(ctx,k,X-5,Y+21-i*12-(Math.sin(t/260+i)>.6?1:0)));}
  if(u.heal&&t-u.heal<1400){ctx.font="11px Tiny5,monospace";ctx.textAlign="center";const yy=Y-4-(t-u.heal)/80;ctx.fillStyle=P.ink;ctx.fillText("+"+(u.healV||3),X+17,yy+1);ctx.fillStyle="#8fe08a";ctx.fillText("+"+(u.healV||3),X+16,yy)}
  if(u.dmg&&t-u.dmg<1400){ctx.font="11px Tiny5,monospace";ctx.textAlign="center";const yy=Y-4-(t-u.dmg)/80;ctx.fillStyle=P.ink;ctx.fillText("-"+u.dmgV,X+17,yy+1);ctx.fillStyle=P.gold;ctx.fillText("-"+u.dmgV,X+16,yy)}}
 // dégâts sur un Foyer
 if(my&&sel&&sel.team===ME&&canUndo(sel)&&!mode&&!fx){const d=sel.undo;ctx.setLineDash([3,3]);ctx.strokeStyle="rgba(242,210,122,.9)";ctx.lineWidth=1.5;ctx.strokeRect(d.x*T+ox+3.5,d.y*T+oy+3.5,T-7,T-7);ctx.setLineDash([])}
 for(const u of live().filter(u=>u.team===ME&&u.order)){const X=u.order.x*T+ox,Y=u.order.y*T+oy;ctx.fillStyle=P.ink;ctx.fillRect(X+14,Y+6,2,20);ctx.fillStyle=P[ME];const w=Math.round(Math.sin(t/200));ctx.fillRect(X+16,Y+6+w,9,6);ctx.fillStyle=P.gold;ctx.fillRect(X+16,Y+12+w,9,1);
  if(u===sel&&!fx){const d=distMap(u.order.x,u.order.y);let x=u.x,y=u.y;ctx.fillStyle="rgba(61,142,224,.85)";for(let i=0;i<60&&d[y][x]>0;i++){let nx=x,ny=y;for(const[dx,dy]of D4){const X2=x+dx,Y2=y+dy;if(inB(X2,Y2)&&d[Y2][X2]<d[ny][nx])nx=X2,ny=Y2}if(nx===x&&ny===y)break;x=nx;y=ny;ctx.fillRect(x*T+ox+14,y*T+oy+14,4,4)}}}
 // escorte : anneau doré sous les soldats qui suivront
 if(my&&sel&&sel.k&&sel.team===ME&&escorte&&!sel.moved&&!sel.acted&&!mode&&!fx)for(const s of escortOf(sel)){ctx.strokeStyle="rgba(242,210,122,"+(.6+.3*Math.sin(t/200))+")";ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(s.px*T+ox+16,s.py*T+oy+28,12,4.5,0,0,7);ctx.stroke()}
 if(drag&&drag.unit&&drag.moved&&hover&&!fx){ctx.globalAlpha=.55;ctx.fillStyle=P.af;ctx.beginPath();ctx.ellipse(hover[0]*T+ox+16,hover[1]*T+oy+28,12,4.5,0,0,7);ctx.fill();ctx.globalAlpha=1}
 // case survolée et chemin
 if(hover&&!fx&&(!drag||drag.unit)&&inB(hover[0],hover[1])){const[hx,hy]=hover,k=key(hx,hy),ok=my&&sel&&sel.reach&&mode!=="pow"&&sel.reach.dest.has(k);
  if(ok){const path=pathTo(sel,sel.reach,hx,hy);ctx.fillStyle="rgba(242,193,78,.9)";for(const[a,c]of path.slice(1))ctx.fillRect(a*T+ox+14,c*T+oy+14,4,4)}
  const far=!ok&&my&&sel&&!mode&&farOk(sel,hx,hy)&&!foyerAt(hx,hy);if(far){const n=turnsTo(sel,hx,hy);lab(`${n} tour${n>1?"s":""}`,hx*T+ox+16,hy*T+oy-2,"#8cc4ff")}
  ctx.strokeStyle=ok?"rgba(242,193,78,.95)":far?"rgba(127,224,184,.9)":"rgba(244,236,216,.55)";ctx.lineWidth=2;ctx.strokeRect(hx*T+ox+1,hy*T+oy+1,T-2,T-2)}
 // brouillard
 if(fogOn)for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const v=vis[y][x];if(v===2)continue;ctx.fillStyle="rgba(14,10,26,"+(v===1?.48:.9)+")";ctx.fillRect(x*T+ox,y*T+oy,T,T)}
 if(G.ombre)dessinOmbre(t,ox,oy,lab);
 if(VD())VD().orage(envV(t,{orfx:ORFX}));
 runFx(t);
 if(!fx)dessinApercu(t,ox,oy);
 marques(t,ox,oy);dessineGains(t,ox,oy);
 // textes flottants
 floats=floats.filter(f=>t-f.t0<1800);for(const f of floats){const e=t-f.t0;if(e<0)continue;const a=Math.min(1,(1800-e)/400);ctx.globalAlpha=a;ctx.font="10px Tiny5,'Pixelify Sans',monospace";ctx.textAlign="center";
  const y=f.y+oy-6-e/45;ctx.fillStyle="#0d0907";ctx.fillText(f.txt,f.x+ox+1,y+1);ctx.fillStyle=f.col;ctx.fillText(f.txt,f.x+ox,y);ctx.globalAlpha=1}
 for(const p of parts){p.x+=p.vx;p.y+=p.vy;p.vy+=.12;p.life-=.02;if(p.life>0){ctx.fillStyle=p.c;ctx.fillRect(Math.round(p.x+ox),Math.round(p.y+oy),2,2)}}parts=parts.filter(p=>p.life>0);if(fx)fx.parts=parts;
 if(window.__devDraw)try{window.__devDraw(ctx,ox,oy,T,t)}catch(e){}
 ctx.setTransform(Q,0,0,Q,0,0);
 // flèches vers les autels hors de l'écran
 if(G.cur===ME&&!G.over&&!(fx&&VD()&&VD().fx[fx.k])&&!ORFX.length){const r=cv.getBoundingClientRect(),k=r.width?LW/r.width:.5,mT=118*k,mB=(parseFloat(getComputedStyle($("partie")).getPropertyValue("--basH"))||150)*k+27,mL=(innerWidth<760?14:84)*k,mR=(innerWidth<760?26:14)*k;
  const fy=G.teams[ME].foyer,proches=but&&!["rejoindre","forge"].includes(G.opts.goal.type)?[{x:but.x,y:but.y,team:null,nom:but.nom},...(G.ombre?[{x:G.ombre.ch[Math.floor(G.ombre.p)][0],y:G.ombre.ch[Math.floor(G.ombre.p)][1],team:null,nom:"ombre",col:"#cfa8ff"}]:[])]:MULTI()?altars.filter(a=>!allie(a.team,ME)).sort((a,c)=>cheb(a,fy)-cheb(c,fy)).slice(0,3):altars;
  for(const a of proches){if(allie(a.team,ME))continue;const sx=(a.x*T+16-cam.x)*zoom,sy=(a.y*T+16-cam.y)*zoom;if(sx>=0&&sy>=0&&sx<=LW&&sy<=LH)continue;
   const cx=Math.max(mL,Math.min(LW-mR,sx)),cy=Math.max(mT,Math.min(LH-mB,sy)),ang=Math.atan2(sy-cy,sx-cx),bob=Math.sin(t/250)*2;
   ctx.save();ctx.translate(Math.round(cx+Math.cos(ang)*bob),Math.round(cy+Math.sin(ang)*bob));const cA=a.col||(a.team?P[a.team]:"#f2d27a");ctx.rotate(ang);ctx.fillStyle="rgba(13,9,7,.9)";ctx.beginPath();ctx.moveTo(25,0);ctx.lineTo(9,-9);ctx.lineTo(9,9);ctx.fill();ctx.fillStyle=cA;ctx.beginPath();ctx.moveTo(22,0);ctx.lineTo(11,-6);ctx.lineTo(11,6);ctx.fill();ctx.rotate(-ang);
   ctx.fillStyle="rgba(13,9,7,.9)";ctx.beginPath();ctx.arc(0,0,12,0,7);ctx.fill();ctx.strokeStyle=cA;ctx.lineWidth=1.5;ctx.stroke();if(fI)ctx.drawImage(fI,-8,-9);
   ctx.font="8px Tiny5,monospace";ctx.textAlign="center";ctx.fillStyle="rgba(13,9,7,.9)";{const tx=a.nom||"autel",w=Math.max(30,Math.ceil(ctx.measureText(tx).width)+6);ctx.fillRect(-w/2,13,w,10);ctx.fillStyle=cA;ctx.fillText(tx,0,21)};ctx.restore()}}
 const vg=ctx.createRadialGradient(LW/2,LH/2,Math.min(LW,LH)*.45,LW/2,LH/2,Math.max(LW,LH)*.62);vg.addColorStop(0,"rgba(0,0,0,0)");vg.addColorStop(1,"rgba(10,8,24,.4)");ctx.fillStyle=vg;ctx.fillRect(0,0,LW,LH);
 // minicarte
 mctx.drawImage(base,0,0,W*T,H*T,0,0,W*M,H*M);if(fogOn)for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(vis[y][x]<2){mctx.fillStyle="rgba(14,10,26,"+(vis[y][x]?.45:.85)+")";mctx.fillRect(x*M,y*M,M,M)}
 for(const a of altars){if(fogOn&&!explored[a.y][a.x])continue;mctx.fillStyle=a.team?P[a.team]:MULTI()?"#96846f":P.gold;mctx.fillRect(a.x*M,a.y*M,M,M)}
 for(const tm of CAMPS()){const f=G.teams[tm].foyer;if(fogOn&&tm!==ME&&!explored[f.y][f.x])continue;mctx.fillStyle=P.white;mctx.fillRect(f.x*M-1,f.y*M-1,M+2,M+2);mctx.fillStyle=P[tm];mctx.fillRect(f.x*M,f.y*M,M,M)}
 for(const u of live()){if(!seen(u))continue;mctx.fillStyle=P[u.team];mctx.fillRect(u.x*M,u.y*M,M,M)}
 mctx.strokeStyle=P.white;mctx.lineWidth=1;mctx.strokeRect(cam.x/T*M+.5,cam.y/T*M+.5,(BVW/zoom)*M,(BVH/zoom)*M)}

// ---------- écrans : titre, équipe, menu, aide, fin ----------
const GL={F:["######","######","##....","#####.","#####.","##....","##....","##...."],A:[".####.","######","##..##","##..##","######","######","##..##","##..##"],
 B:["#####.","######","##..##","#####.","#####.","##..##","######","#####."],U:["##..##","##..##","##..##","##..##","##..##","##..##","######",".####."],L:["##....","##....","##....","##....","##....","##....","######","######"]};
function drawLogo(c){const txt="FABULA",gap=1,pad=4;let w=pad*2;for(const ch of txt)w+=GL[ch][0].length+gap;c.width=w;c.height=8+pad*2+2;const g=c.getContext("2d");
 const mask=[];let x=pad;for(const ch of txt){GL[ch].forEach((row,yy)=>[...row].forEach((v,xx)=>{if(v==="#")mask.push([x+xx,pad+yy,yy])}));x+=GL[ch][0].length+gap}
 const set=new Set(mask.map(([a,b2])=>a+","+b2)),px=(col,a,b2)=>{g.fillStyle=col;g.fillRect(a,b2,1,1)};
 for(const[a,b2]of mask)px("#c4621e",a+2,b2+2);
 for(const[a,b2]of mask)for(const[dx,dy]of D8)if(!set.has((a+dx)+","+(b2+dy)))px("#0d0907",a+dx,b2+dy);
 for(const[a,b2,yy]of mask)px(yy<2?"#fff1c4":yy<4?"#f2d27a":yy<6?"#f2c14e":"#f08a3c",a,b2);
 for(const[a,b2,yy]of mask)if(yy===0&&!set.has(a+","+(b2-1)))px("#ffffff",a,b2)}
drawLogo($("logo"));
paintIco($("icOff"),"Offrandes");paintIco($("icFer"),"Ferveur");paintIco($("icAut"),"Autel");paintIco($("icMenu"),"Réglages");document.querySelectorAll("canvas[data-ic]").forEach(c=>paintIco(c,c.dataset.ic));
const show=id=>{for(const s of ["titre","equipe","partie","campagne","veillee","sagas","ecole","quatre"])$(s).hidden=s!==id;if(window.MUSIC)MUSIC.play(id==="partie"?"partie":"titre");if(id==="partie")resize();if(id==="titre")titreMaj()};
let DIFF="normal";try{DIFF=localStorage.getItem("fabula-diff")||"normal"}catch(e){}
const DIFFS={facile:"Facile",normal:"Normale",difficile:"Difficile"};
const enLigneCode=()=>{try{return localStorage.getItem("fabula-enligne")}catch(e){return null}};
function titreMaj(){menuMaj();const d=loadSave(),b=$("bReprendre"),on=enLigneCode();b.hidden=!d&&!on;if(on){b.querySelector("small").textContent="Partie en ligne · "+on;return}if(d){const m=d.G.opts.mission&&MISSIONS.find(m=>m.id===d.G.opts.mission);$("bReprendre").querySelector("small").textContent=(m?m.titre:d.G.camps?d.G.camps.length+" joueurs":d.G.opts.duo?"2 joueurs":"Partie rapide")+` · tour ${d.G.turn}`}
}
$("bReprendre").addEventListener("click",()=>{S_("select");const on=enLigneCode();if(on&&window.FabulaEnLigne){FabulaEnLigne.reprendre(on);return}if(!resumeGame())titreMaj()});
const diffDef=()=>{try{return localStorage.getItem("fabula-diff")||"normal"}catch(e){return"normal"}};
const etiq=(id,l,v)=>{$(id).innerHTML=`<span class="lb">${l}<i> : </i></span><span>${v}</span>`};
let TCH="petite";function tailleMaj(){etiq("eqTaille","Carte",TAILLES[TCH].nom)}
$("eqTaille").addEventListener("click",()=>{const L=Object.keys(TAILLES);TCH=L[(L.indexOf(TCH)+1)%L.length];S_("select");tailleMaj()});
function diffMaj(){for(const id of ["eqDiff","camDiff"])etiq(id,"Difficulté",DIFFS[DIFF])}
for(const id of ["eqDiff","camDiff"])$(id).addEventListener("click",()=>{const L=Object.keys(DIFFS);DIFF=L[(L.indexOf(DIFF)+1)%L.length];S_("select");diffMaj()});
// menu « Jouer »
// un seul menu : les cartes. L'accueil au feu de camp (un seul bouton) ne s'affiche qu'à la toute première visite.
let ENTRE=false;function menuMaj(){const neuf=!ENTRE&&premiereFois();$("gMain").hidden=!neuf;$("gJouer").hidden=neuf}
$("bMenuJouer").addEventListener("click",()=>{S_("select");ENTRE=true;menuMaj();if(premiereFois()&&window.FabulaEcole)FabulaEcole.proposer()});
// ---------- écran Paramètres ----------
function regSave(){try{localStorage.setItem("fabula-reglages",JSON.stringify(REG))}catch(e){}reduce=REDUIT_OS||REG.reduit;document.body.classList.toggle("reduit",reduce);if(window.SFX&&SFX.setVol)SFX.setVol(REG.vol/100);if(window.MUSIC)MUSIC.setVol(REG.musique/100)}
function regOuvrir(){$("reglages").hidden=false;regRender();S_("select")}
function regRender(){const c=$("regCorps");c.innerHTML="";const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,v]of Object.entries(a))e[x]=v;for(const q of k)if(q!=null)e.append(q);return e};
 const seg=(opts,val,set)=>{const d=el("div",{className:"seg"});for(const[v,l]of opts){const b=el("button",{type:"button",textContent:l});b.setAttribute("aria-pressed",String(v===val));b.onclick=()=>{set(v);S_("select");regRender()};d.append(b)}return d};
 const ligne=(lab,sub,ctl)=>el("div",{className:"reg-l"},el("span",{},lab,sub?el("small",{textContent:sub}):null),ctl);
 const son=!window.SFX||SFX.on;
 c.append(el("h3",{textContent:"Son"}),ligne("Son du jeu","Musique et effets",seg([[true,"Activé"],[false,"Coupé"]],son,v=>{if(window.SFX)SFX.on=v;sonTxt()})));
 const rg=el("input",{type:"range",min:0,max:100,step:5,value:REG.vol});rg.setAttribute("aria-label","Volume des effets");rg.oninput=()=>{REG.vol=+rg.value;regSave()};rg.onchange=()=>S_("select");
 const rm=el("input",{type:"range",min:0,max:100,step:5,value:REG.musique});rm.setAttribute("aria-label","Volume de la musique");rm.oninput=()=>{REG.musique=+rm.value;regSave()};
 c.append(ligne("Musique",null,rm),ligne("Effets",null,rg));
 c.append(el("h3",{textContent:"Partie"}),
  ligne("Difficulté par défaut","Modifiable au lancement de chaque partie",seg(Object.entries(DIFFS),diffDef(),v=>{try{localStorage.setItem("fabula-diff",v)}catch(e){}DIFF=v;cloud()})),
  ligne("Taille de carte par défaut","Petite ~20 min · Moyenne ~30 min · Grande ~40 min",seg(Object.entries(TAILLES).map(([k,t])=>[k,t.nom]),REG.taille,v=>{REG.taille=v;regSave()})),
  ligne("Vitesse de l'adversaire","Pendant le tour de l'ordinateur",seg([[1,"Normale"],[1.8,"Rapide"],[3,"Très rapide"]],REG.vitesse,v=>{REG.vitesse=v;regSave()})),
  ligne("Confirmer les attaques au doigt","Un toucher montre le résultat, un second attaque",seg([[true,"Oui"],[false,"Non"]],REG.confirmAtq,v=>{REG.confirmAtq=v;regSave()})),
  ligne("Confirmer la fin du tour","Si des unités peuvent encore agir",seg([[true,"Oui"],[false,"Non"]],REG.confirmFin,v=>{REG.confirmFin=v;regSave()})));
 c.append(el("h3",{textContent:"Affichage"}),ligne("Réduire les animations",REDUIT_OS?"Déjà demandé par ton appareil":"Moins de mouvements à l'écran",seg([[false,"Non"],[true,"Oui"]],REG.reduit,v=>{REG.reduit=v;regSave()})));
 if(TACTILE)c.append(ligne("Plein écran","Cache les barres du navigateur sur téléphone (pas possible sur iPhone)",seg([[true,"Oui"],[false,"Non"]],REG.pleinEcran!==false,v=>{REG.pleinEcran=v;regSave();if(v)pleinEcran();else if(document.fullscreenElement)document.exitFullscreen().catch(()=>{})})));
 const u=window.FabulaCompte&&FabulaCompte.user;
 const bc=el("button",{type:"button",className:"btn2 t-k",textContent:u?"Gérer mon compte":"Se connecter"});bc.onclick=()=>{if(window.FabulaCompte)FabulaCompte.ouvrir()};
 c.append(el("h3",{textContent:"Compte"}),ligne(u?"Connecté : "+(u.email||u.displayName||"joueur"):"Pas connecté",u?"Ta progression est sauvegardée en ligne":"Facultatif : garde ta progression sur tous tes appareils",bc));
 const b1=el("button",{type:"button",className:"btn2 t-k",textContent:"Effacer la partie en cours"});b1.disabled=!loadSave();b1.onclick=()=>demander("Effacer la partie en cours ? Elle ne pourra pas être reprise.",()=>{clearSave();titreMaj();regOuvrir()},"Effacer");
 const b2=el("button",{type:"button",className:"btn2 t-k",textContent:"Remettre les sagas à zéro"});b2.onclick=()=>demander("Remettre toute la progression des sagas à zéro (étoiles et sagas débloquées) ? C'est définitif.",()=>{campSave({});regOuvrir()},"Tout effacer");
 c.append(el("h3",{textContent:"Données"}),el("div",{className:"reg-act"},b1,b2));
 if(window.MUSIC&&MUSIC.credits().length)c.append(el("p",{className:"reg-cr",textContent:"Musiques : "+MUSIC.credits().join(" · ")+" (OpenGameArt)"}))}
$("bRegl").addEventListener("click",regOuvrir);
$("regFermer").addEventListener("click",()=>{$("reglages").hidden=true;S_("select")});
$("reglages").addEventListener("click",e=>{if(e.target.id==="reglages")$("reglages").hidden=true});
window.addEventListener("fabula-compte",()=>{if(!$("reglages").hidden)regRender()});
addEventListener("keydown",e=>{if(e.key==="Escape"){if(!$("demande").hidden)$("demande").hidden=true;else if(!$("reglages").hidden)$("reglages").hidden=true}});
window.addEventListener("fabula-synchro",()=>{try{DIFF=localStorage.getItem("fabula-diff")||DIFF}catch(e){}titreMaj();if(!$("sagas").hidden)renderSagas()});
const sonTxt=()=>{if(window.MUSIC)MUSIC.maj();const on=!window.SFX||SFX.on;$("mSon").textContent=on?"Son : activé":"Son : coupé"};sonTxt();
$("mSon").addEventListener("click",()=>{if(window.SFX)SFX.toggle();sonTxt()});
let DUOP=false,ONLP=null,CHX=false,ONLT="Rejoindre";
let NP=5;
// dernière équipe de chaque sorte : « solo » (Orishas), « ligne » (tous les panthéons), « trois » (3 ou 4 joueurs)
const eqLire=(cle,n,L)=>{try{const p=JSON.parse(localStorage.getItem("fabula-equipe-"+cle));return Array.isArray(p)&&p.length===n&&new Set(p).size===n&&p.every(k=>L.includes(k))?p:null}catch(e){return null}};
const eqGarder=(cle,p)=>{try{localStorage.setItem("fabula-equipe-"+cle,JSON.stringify(p))}catch(e){}};
let EQCLE=null;const TOUS=()=>[...ORISHAS,...AKAN,...EGYPTE,...VODUN];
function choisir(titre,texte,cb,o={}){equipe(false);PANV=null;NP=o.n||5;picks=[];EQCLE=o.vide?null:NP===3?"trois":"ligne";CHX=o.retour||"ecole";ONLP=pk=>{CHX=false;cb(pk)};ONLT=o.bouton||"Commencer";$("eqDiff").hidden=$("eqTaille").hidden=$("eqAdv").hidden=true;const q=s=>document.querySelector("#equipe "+s);q("h2").textContent=titre;q("p").textContent=texte;q(".vs").textContent="";renderPicks()}
function equipe(duo){NP=5;picks=[];EQCLE="solo";DUOP=duo;PANV=null;$("eqAdv").hidden=false;advMaj();ONLP=null;CHX=false;$("eqTaille").hidden=false;$("commencer").textContent="Au combat";DIFF=diffDef();diffMaj();TCH=TAILLES[REG.taille]?REG.taille:"petite";tailleMaj();$("eqDiff").hidden=duo;const q=s=>document.querySelector("#equipe "+s);
 q("h2").textContent=duo?"Joueur bleu : choisis tes 5 Légendes":"Choisis tes 5 Légendes";
 q("p").textContent="";
 show("equipe");renderPicks()}
// compensation de celui qui joue en second (tournoi : 49 % de victoires pour le premier, contre 58 % sans la Ferveur)
const DUO_BONUS=3,DUO_FER=4,TXT_SECOND=`+${DUO_BONUS} Offrandes et +${DUO_FER} Ferveur`;
// panthéon d'en face : un bouton qui tourne, comme la difficulté et la carte
const ADVS={akan:"Akan",egypte:"Égypte",vodun:"Vodun",orishas:"Orishas",melange:"Mélange"};let ADV="akan";try{const a=localStorage.getItem("fabula-adv");if(ADVS[a])ADV=a}catch(e){}
function advMaj(){etiq("eqAdv","En face",ADVS[ADV]);const L={akan:AKAN,egypte:EGYPTE,vodun:VODUN,orishas:ORISHAS}[ADV],n=L?L.length>5?`5 Légendes tirées parmi ${L.map(k=>HEROES[k].name).join(", ")}`:L.map(k=>HEROES[k].name).join(", "):"5 Légendes tirées dans tous les panthéons";
 document.querySelector("#equipe .vs").textContent=(DUOP?"En face, le joueur rouge : ":"En face, l'ordinateur : ")+n+"."+(DUOP?` Un cauri décide qui commence ; le second reçoit ${TXT_SECOND}.`:"")}
$("eqAdv").addEventListener("click",()=>{const L=Object.keys(ADVS);ADV=L[(L.indexOf(ADV)+1)%L.length];try{localStorage.setItem("fabula-adv",ADV)}catch(e){}S_("select");advMaj()});
// 5 Légendes pour l'adversaire, en évitant celles du joueur tant qu'il en reste assez
function equipeAdv(pk){const L=({akan:AKAN,egypte:EGYPTE,vodun:VODUN,orishas:ORISHAS}[ADV]||TOUS()).slice();if(L.length<=5)return L;for(let i=L.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[L[i],L[j]]=[L[j],L[i]]}
 return[...L.filter(k=>!pk.includes(k)),...L.filter(k=>pk.includes(k))].slice(0,5)}
const bonusSecond=first=>first==="af"?{aiOff:RULES.offDep+DUO_BONUS,aiFer:DUO_FER}:{off:RULES.offDep+DUO_BONUS,fer:DUO_FER};
$("bJouer").addEventListener("click",()=>{S_("select");CAMP=null;equipe(false)});
// première partie : les leçons sont proposées d'abord (voir entrainement.js)
function premiereFois(){let v=null;try{v=localStorage.getItem("fabula-premiere")}catch(e){}return !v&&!Object.keys(campLoad()).length}
$("bDuo").addEventListener("click",()=>{S_("select");CAMP=null;equipe(true)});
$("bRetour").addEventListener("click",()=>{if(CHX){const r=CHX;ONLP=null;CHX=false;if(typeof r==="function")r();else show(r);return}if(ONLP){ONLP=null;show("titre");if(window.FabulaEnLigne)FabulaEnLigne.ouvrir();return}show("titre")});
{const l=$("aEtats");for(const k in ETATS){const li=document.createElement("li");li.appendChild(etatIco(k,33));const s=document.createElement("span");s.innerHTML=`<b style="color:${ETATS[k].c}">${ETATS[k].n}</b>${ETATS[k].d}`;li.appendChild(s);l.appendChild(li)}}
const aideOpen=()=>{$("aide").hidden=false;$("aCartes").scrollLeft=0;aidePts();$("aFerme").focus()};
{const ca=$("aCartes"),n=()=>ca.children.length,i=()=>Math.round(ca.scrollLeft/Math.max(1,ca.clientWidth+12));
 window.aidePts=()=>{const k=i();$("aPts").innerHTML=[...Array(n())].map((_,j)=>`<i${j===k?' class="on"':""}></i>`).join("");$("aPrec").disabled=k===0;$("aSuiv").disabled=k>=n()-1};
 const aller=d=>{ca.scrollTo({left:Math.max(0,Math.min(n()-1,i()+d))*(ca.clientWidth+12),behavior:reduce?"auto":"smooth"})};
 $("aPrec").onclick=()=>aller(-1);$("aSuiv").onclick=()=>aller(1);ca.addEventListener("scroll",()=>aidePts(),{passive:true});
 ca.addEventListener("keydown",e=>{if(e.key==="ArrowRight"){aller(1);e.preventDefault()}if(e.key==="ArrowLeft"){aller(-1);e.preventDefault()}})}
$("bAide1").addEventListener("click",aideOpen);$("mAide").addEventListener("click",()=>{$("menu").hidden=true;aideOpen()});
$("aFerme").addEventListener("click",()=>{$("aide").hidden=true;try{localStorage.setItem("fabula-aide","vue")}catch(e){}});
$("bMenu").addEventListener("click",()=>{$("menu").hidden=false});$("mReprendre").addEventListener("click",()=>{$("menu").hidden=true});

$("mQuitter").addEventListener("click",()=>{$("menu").hidden=true;if(ONL()&&window.FabulaEnLigne){FabulaEnLigne.abandon();return}if(ECO()){FabulaEcole.quitter();return}G=null;if(CAMP){SAGA=CAMP.saga;show("campagne");renderCamp()}else show("titre")});
$("rejouer").addEventListener("click",()=>{$("fin").hidden=true;if(ONL()&&window.FabulaEnLigne){FabulaEnLigne.finQuitter();G=null;show("titre");FabulaEnLigne.ouvrir();return}const d=!!(G&&G.opts.duo),tl=G&&G.opts.taille,df=G&&G.diff,m4=MULTI();G=null;if(m4&&window.FabulaQuatre){FabulaQuatre.ouvrir();return}if(CAMP)startMission(CAMP);else{const pk=eqLire("solo",5,TOUS());equipe(d);if(tl&&TAILLES[tl])TCH=tl;if(!d&&DIFFS[df])DIFF=df;if(pk)lancerRapide(pk)}});
$("finTitre").addEventListener("click",()=>{if(window.FabulaEnLigne)FabulaEnLigne.finQuitter();$("fin").hidden=true;G=null;show("titre")});
document.addEventListener("keydown",e=>{if(e.key==="Escape"){if(!$("codex").hidden)codexFerme();else if(!$("aide").hidden)$("aide").hidden=true;else if(!$("reglages").hidden)$("reglages").hidden=true;else if(!$("menu").hidden)$("menu").hidden=true;else if(VISE){VISE=null;updatePanel()}else if(mode){mode=null;powTiles=null;updatePanel()}else if(!$("invoc").hidden)closeInvoc();else if(G&&!$("partie").hidden)$("menu").hidden=false;else{const b=document.querySelector(".ecran:not([hidden]) .tete .ret");if(b)b.click()}}});
// ---------- fiches des Légendes ----------
const PANTHEONS=[["Orishas · Yoruba",ORISHAS],["Akan",AKAN],["Égypte",EGYPTE],["Vodun · Fon et Éwé",VODUN]];
// ----- présentation d'une Légende : terrain vivant (vitrine.js) ou illustration, jauges, pouvoirs -----
const escH=t=>String(t).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"})[c]);
// Rien ne bouge d'une Légende à l'autre : chaque bloc de texte garde la place du plus long.
// Les textes des autres Légendes sont empilés au même endroit, invisibles et ignorés des lecteurs d'écran.
const pile=(ici,tous)=>`<span class="pile"><span>${ici}</span>${[...new Set(tous)].filter(t=>t!==ici).map(t=>`<span class="fant" aria-hidden="true">${t}</span>`).join("")}</span>`;
let NOMS=null;const nomPile=k=>pile(escH(HEROES[k].name),NOMS||(NOMS=TOUS().map(q=>escH(HEROES[q].name)).filter(n=>/[ -]/.test(n)||n.length>8)));
let VUE="jeu";
function ficheLeg(box,k,o={}){const h=HEROES[k];if(!box.firstChild){box.innerHTML=`<div class="lg-scene"><img alt=""><span class="vit-leg" aria-live="off"></span><div class="lg-vue seg" role="group" aria-label="Affichage"><button type="button" data-v="jeu">En jeu</button><button type="button" data-v="ill">Illustration</button></div></div><div class="lg-tx"></div>`;
  box.querySelectorAll(".lg-vue button").forEach(b=>b.addEventListener("click",()=>{VUE=b.dataset.v;S_("select");montrer(box)}))}
 box.dataset.k=k;const im=box.querySelector(".lg-scene img");im.src=`img/legendes/${k}.webp`;im.alt=`Illustration de ${h.name}`;box.querySelector(".lg-scene").style.setProperty("--ill",`url(${new URL(im.src).href})`);
 const j=(l,v,m)=>`<span class="lg-j"><i>${l}</i><b>${v}</b><u aria-hidden="true">${"<s></s>".repeat(v)}${"<s class='o'></s>".repeat(Math.max(0,m-v))}</u></span>`;
 const c=(cl,et,f)=>{const un=q=>{const[n,t,z]=f(q,HEROES[q]);return`<small><span>${et}</span><b>${escH(n)}</b>${z?`<em>${z}</em>`:""}</small><span class="t">${colore(escH(t))}</span>`};return`<div class="lg-c ${cl}">${pile(un(k),TOUS().map(un))}</div>`};
 box.querySelector(".lg-tx").innerHTML=`<div class="lg-nom"><b>${escH(h.name)}</b><span>${escH(h.role)}</span></div><p class="cx-orig">${pile(escH(h.origin),TOUS().map(q=>escH(HEROES[q].origin)))}</p>`+
  `<div class="lg-js">${j("Vie",h.pv,10)}${j("Attaque",h.atq,3)}${j("Déplacement",h.dep,5)}${j("Portée",h.range||1,3)}</div>`+
  `<div class="lg-cs">${c("po","Pouvoir",(q,z)=>[z.pow,z.powText,`<i>tous les </i>${z.cd} tours`])}${c("ta","Talent",(q,z)=>[z.pas,z.pasText,"toujours actif"])}${c("te","Terrain",q=>TER[q]||["Aucun","Se déplace comme tout le monde."])}</div>`;montrer(box)}
function montrer(box){const sc=box.querySelector(".lg-scene"),ill=VUE==="ill"||!window.Vitrine;sc.classList.toggle("ill",ill);sc.querySelectorAll(".lg-vue button").forEach(b=>b.setAttribute("aria-pressed",String((b.dataset.v==="ill")===ill)));if(ill){if(window.Vitrine)Vitrine.fermer(sc)}else Vitrine.poser(sc,box.dataset.k)}
const taire=box=>{const s=box&&box.querySelector(".lg-scene");if(s&&window.Vitrine)Vitrine.fermer(s)};
// onglets des peuples, partagés par « Les Légendes » et le choix d'équipe
function onglets(box,act,nb,cb){box.innerHTML="";PANTHEONS.forEach(([nom,ks],i)=>{const b=document.createElement("button"),n=nb?nb(ks):0;b.type="button";b.innerHTML=escH(nom.split(" ·")[0])+(n?`<i>${n}</i>`:"");b.title=nom;b.setAttribute("aria-pressed",String(i===act));b.addEventListener("click",()=>{S_("select");cb(i)});box.appendChild(b)})}
const panDe=k=>Math.max(0,PANTHEONS.findIndex(([,ks])=>ks.includes(k))),large=()=>innerWidth>=900&&innerHeight>=600;
let CXP=0,CXK=null;
function codex(k){const box=$("codex"),L=$("cxListe"),F=$("cxFiche"),neuf=box.hidden;box.hidden=false;const G2=large();if(!k&&G2)k=CXK&&neuf?CXK:PANTHEONS[CXP][1][0];if(k){CXP=panDe(k);CXK=k}
 box.classList.toggle("detail",!!k&&!G2);L.hidden=!!k&&!G2;F.hidden=!k;$("cxRetour").hidden=!k||G2;$("cxTitre").textContent=k&&!G2?HEROES[k].name:"Les Légendes";
 onglets($("cxPan"),CXP,null,i=>{CXP=i;codex(large()?PANTHEONS[i][1][0]:null)});$("cxPeuple").textContent=PANTHEONS[CXP][0];
 const gr=$("cxGrille");gr.innerHTML="";for(const k0 of PANTHEONS[CXP][1]){const b=document.createElement("button");b.type="button";b.className="pick";b.setAttribute("aria-pressed",String(k0===k));b.appendChild(portrait(k0,72));const n=document.createElement("b");n.innerHTML=nomPile(k0);const r=document.createElement("small");r.textContent=HEROES[k0].role;b.append(n,r);b.addEventListener("click",()=>{S_("select");codex(k0)});gr.appendChild(b)}
 if(k){ficheLeg(F,k);const cp=box.querySelector(".cx-corps");if(cp)cp.scrollTop=0;F.scrollTop=0;const ks=PANTHEONS[CXP][1],i=ks.indexOf(k),v=$("cxVoisins");v.hidden=G2;v.innerHTML="";if(!G2)for(const[d,t]of[[-1,"‹ "],[1," ›"]]){const q=ks[(i+d+ks.length)%ks.length],b=document.createElement("button");b.type="button";b.className="btn2 t-k";b.textContent=d<0?t+HEROES[q].name:HEROES[q].name+t;b.addEventListener("click",()=>{S_("select");codex(q)});v.appendChild(b)}}
 else{taire(F);$("cxVoisins").hidden=true}
 if(neuf)$("cxFerme").focus({preventScroll:true})}
const codexFerme=()=>{$("codex").hidden=true;taire($("cxFiche"));if(!$("equipe").hidden)renderPicks()};
$("bLegendes").addEventListener("click",()=>{S_("select");codex()});
$("mLegendes").addEventListener("click",()=>{$("menu").hidden=true;codex()});
$("cxRetour").addEventListener("click",()=>{S_("select");codex()});
$("bRefaire").addEventListener("click",()=>{if(!busy&&window.FabulaEcole)FabulaEcole.refaire()});
$("cxFerme").addEventListener("click",codexFerme);
let PANV=null,VUK=null; // onglet ouvert, Légende regardée
// Rien n'est choisi d'avance : on compose, on tire au hasard, ou on reprend sa dernière équipe.
// Le « ? » d'une case vide tire une Légende ; « Aléatoire » complète l'équipe, ou la retire en entier si elle est déjà complète.
const icoHasard=n=>{const c=document.createElement("img");c.src=`img/ui/${n}.png`;c.className="de";c.alt="";return c};
function hasard(n){if(picks.length>=NP)picks=[];const L=TOUS().filter(k=>!picks.includes(k));while(n--&&picks.length<NP)picks.push(L.splice(Math.floor(Math.random()*L.length),1)[0]);VUK=picks[picks.length-1];PANV=panDe(VUK)}
function eqOutils(){const d=EQCLE&&eqLire(EQCLE,NP,TOUS()),b=$("eqVider");b.dataset.a=picks.length||!d?"vider":"reprendre";b.textContent=b.dataset.a==="vider"?"Tout enlever":"Ma dernière équipe";b.disabled=!picks.length&&!d}
$("eqHasard").prepend(icoHasard("hasard"));$("eqHasard").addEventListener("click",()=>{hasard(NP);S_("select");renderPicks()});
$("eqVider").addEventListener("click",()=>{if($("eqVider").dataset.a==="vider")picks=[];else{picks=eqLire(EQCLE,NP,TOUS())||[];if(picks.length){VUK=picks[0];PANV=panDe(VUK)}}S_("select");renderPicks()});
function renderPicks(){eqOutils();const nb=ks=>ks.filter(k=>picks.includes(k)).length,enJeu=NP===3?2:3;
 if(PANV===null){PANV=0;PANTHEONS.forEach(([,ks],i)=>{if(nb(ks)>nb(PANTHEONS[PANV][1]))PANV=i});VUK=null}
 if(!VUK)VUK=picks[0]||PANTHEONS[PANV][1][0];
 // l'équipe : un emplacement par Légende ; toucher un emplacement rempli le libère
 const sl=$("eqSlots");sl.innerHTML="";for(const[a,b,t]of[[0,enJeu,"Entrent en jeu"],[enJeu,NP,NP-enJeu>1?"Attendent au Foyer":"Attend au Foyer"]]){const g=document.createElement("div"),r=document.createElement("div");g.className="sl-g";g.style.flexGrow=b-a;const l=document.createElement("small");l.textContent=t;r.className="sl-r";for(let i=a;i<b;i++){const k=picks[i],e=document.createElement("button");e.type="button";e.className="slot"+(k?"":" vide");if(k){e.append(portrait(k,48));const n=document.createElement("b");n.textContent=HEROES[k].name;e.append(n);e.title=`Retirer ${HEROES[k].name}`;e.addEventListener("click",()=>{picks.splice(i,1);VUK=k;PANV=panDe(k);S_("select");renderPicks()})}else{e.append(icoHasard("mystere"));e.title=e.ariaLabel="Une Légende au hasard";e.addEventListener("click",()=>{hasard(1);S_("select");renderPicks()})}r.append(e)}g.append(l,r);sl.append(g)}
 onglets($("eqPan"),PANV,nb,i=>{PANV=i;renderPicks()});
 const box=$("picks"),plein=picks.length>=NP;box.innerHTML="";for(const k of PANTHEONS[PANV][1]){const h=HEROES[k],e=document.createElement("button"),i=picks.indexOf(k);e.type="button";e.className="pick"+(k===VUK?" vu":"")+(plein&&i<0?" plein":"");e.dataset.k=k;e.setAttribute("aria-pressed",String(i>=0));
  if(i>=0){const n=document.createElement("span");n.className="n";n.textContent=i+1;e.appendChild(n)}
  e.appendChild(portrait(k,72));const b2=document.createElement("b");b2.innerHTML=nomPile(k);const r=document.createElement("small");r.textContent=h.role;e.append(b2,r);
  e.addEventListener("click",()=>{const j=picks.indexOf(k);VUK=k;if(j>=0)picks.splice(j,1);else if(picks.length<NP)picks.push(k);S_("select");renderPicks()});
  e.addEventListener("pointerenter",ev=>{if(ev.pointerType!=="mouse"||VUK===k||!large())return;clearTimeout(SURV);SURV=setTimeout(()=>{VUK=k;box.querySelectorAll(".pick").forEach(q=>q.classList.toggle("vu",q.dataset.k===k));regarder()},180)});e.addEventListener("pointerleave",()=>clearTimeout(SURV));box.appendChild(e)}
 const c=$("commencer"),m=NP-picks.length;c.disabled=m>0;c.textContent=m?`Encore ${m}`:ONLP?ONLT:"Au combat";regarder()}
let SURV=0;
function regarder(){const p=$("pickInfo"),k=VUK,h=HEROES[k];if(large()&&!$("equipe").hidden&&$("codex").hidden){$("eqDetail").hidden=false;p.hidden=true;ficheLeg($("eqDetail"),k);return}
 $("eqDetail").hidden=true;taire($("eqDetail"));p.hidden=false;const un=q=>{const z=HEROES[q];return`<span class="pi-n"><b>${escH(z.name)}</b> · ${escH(z.pow)}</span><span class="pi-t">${colore(escH(z.powText))}</span>`};p.innerHTML=`${pile(un(k),TOUS().map(un))}<button type="button" class="btn2 t-k">Voir en jeu</button>`;p.querySelector("button").addEventListener("click",()=>{S_("select");VUE="jeu";codex(k)})}
addEventListener("resize",()=>{if(!$("codex").hidden)codex(CXK&&!$("cxFiche").hidden?CXK:null);else if(!$("equipe").hidden)regarder()});
// ---------- Sagas : une par panthéon, chacune avec ses chapitres et ses missions ----------
const SAGAS=[
 {id:"orishas",nom:"La saga des Orishas",peuple:"Yoruba · Nigeria, Bénin",k:"shango",needs:0,intro:"Les divinités yoruba réveillent les autels où l'on raconte leurs histoires.",
  chapitres:[{id:"o1",titre:"L'éveil des autels",missions:[
 {id:"m1",titre:"Le premier autel",lecon:"Se déplacer, escorter, prendre un autel",k:"shango",team:["shango"],reward:"oya",
  opts:{startN:1,sold:2,ai:[],aiStartN:0,aiSold:2,aiOff:0,aiNoBuy:true,aiSleep:3,win:99,maxt:8,goal:{type:"autels",n:2}},etoiles:[3,5],
  veillee:[[null,"Approche-toi du feu. Ce soir, je te raconte comment les récits se disputent le monde."],
   [null,"Dans les villages, on raconte encore les histoires des Orishas. Chaque récit leur donne de la force : on l'appelle la <b>Ferveur</b>."],
   ["shango","Shango, maître du tonnerre, s'éveille près de ton Foyer. Mais les autels, ces pierres où l'on raconte les histoires, se sont tus."],
   ["shango","Fais avancer Shango avec ses soldats et <b>termine ton tour sur deux autels</b>. Glisse-le, ou touche une case au loin : il s'y rendra."]],
  outro:"Les autels chantent de nouveau. Dans le vent, une voix répond : Oya arrive."},
 {id:"m2",titre:"L'appel",lecon:"Gagner des Offrandes, invoquer une Légende",k:"oya",team:["shango","oya","yemoja"],reward:"yemoja",
  opts:{startN:2,sold:2,off:4,ai:["tano"],aiStartN:1,aiSold:2,aiOff:0,aiNoBuy:true,aiSleep:2,win:99,maxt:12,goal:{type:"appel",k:"yemoja",fer:8}},etoiles:[7,9],
  veillee:[["oya","Oya, reine des vents et des tempêtes, a entendu les autels. Elle rejoint Shango."],
   ["yemoja","Yemoja, la mère des eaux, attend encore au bord du fleuve. Pour l'appeler, il faut des <b>Offrandes</b>."],
   [null,"Ton Foyer et tes villages t'en donnent à chaque tour. Quand tu en as assez, touche ton Foyer et <b>invoque</b>-la."],
   ["tano","Prends garde : Tano, dieu du fleuve des Akan, raconte lui aussi ses histoires sur ces terres. Atteins <b>8 Ferveur</b> avant lui."]],
  outro:"Yemoja rejoint le cercle. Les eaux protègent désormais tes Légendes."},
 {id:"m3",titre:"Le tonnerre",lecon:"Utiliser les pouvoirs",k:"shango",team:["shango","oya","yemoja"],reward:"ochosi",
  opts:{startN:3,sold:2,ai:["tano","anansi"],aiStartN:2,aiSold:2,aiOff:4,win:99,maxt:12,goal:{type:"kills",n:2}},etoiles:[6,9],
  veillee:[["tano","Les conteurs akan n'aiment pas qu'on leur prenne leurs autels. Tano revient, et Anansi l'araignée l'accompagne."],
   ["anansi","Anansi est le plus rusé des conteurs : il échange sa place avec n'importe qui. Ne le laisse pas t'embrouiller."],
   ["shango","Chaque Légende a un <b>pouvoir</b> : la foudre de Shango frappe en ligne, l'ouragan d'Oya repousse, les bras de Yemoja protègent."],
   [null,"Vaincs <b>deux Légendes adverses</b>. Elles ne disparaissent pas pour toujours : elles reviennent, comme toute bonne histoire."]],
  outro:"Dans la forêt, un archer a vu ton tonnerre. Ochosi, le chasseur, te rejoint."},
 {id:"m4",titre:"Les Akan approchent",lecon:"Défendre et contre-attaquer",k:"ochosi",team:["shango","oya","yemoja","ochosi"],reward:"esu",
  opts:{startN:3,sold:2,off:6,ai:["yaa","sasabonsam","tano"],aiStartN:3,aiSold:3,aiOff:14,win:30,maxt:12,goal:{type:"tenir",turn:10,n:2}},etoiles:null,
  veillee:[["yaa","Yaa Asantewaa, la reine mère d'Ejisu, rassemble ses guerriers. Son courage est resté dans toutes les mémoires."],
   ["sasabonsam","Avec elle vient Sasabonsam, le monstre des forêts, qui frappe depuis les arbres sans jamais se montrer."],
   ["ochosi","Ochosi attend au Foyer : sa flèche ne manque jamais. <b>Invoque-le</b> dès que tu peux."],
   [null,"Tiens bon : garde ton Foyer et <b>au moins 2 autels jusqu'à la fin du tour 10</b>."]],
  outro:"Les Akan saluent ta résistance. Le messager des carrefours, Èṣù, vient voir qui raconte si bien."},
 {id:"m5",titre:"La grande veillée",lecon:"Une partie complète",k:"esu",team:["shango","oya","yemoja","ochosi","esu"],reward:null,
  opts:{},etoiles:[13,14],
  veillee:[["esu","Èṣù, messager des dieux, ouvre tous les chemins. Avec lui, ton cercle est complet."],
   ["asase","En face, Asase Yaa, déesse de la Terre, réunit tous les conteurs akan."],
   [null,"Cette fois, c'est une vraie joute : <b>40 Ferveur</b>, ou le meilleur récit à la fin du tour 15."],
   ["shango","Que le tonnerre ouvre la veillée."]],
  outro:"Ce soir, ton récit l'emporte. Mais les Akan ont encore bien des histoires à raconter… Mais une voix manque au cercle : celle de la rivière."}]},
 {id:"o2",titre:"Le fer et le miel",missions:[
 {id:"m6",titre:"La rivière oubliée",lecon:"Aller sur des autels différents",k:"oshun",team:["yemoja","shango","oya"],reward:"oshun",
  opts:{startN:2,sold:2,off:8,ai:["tano","anansi"],aiStartN:2,aiSold:2,aiOff:0,win:99,maxt:12,goal:{type:"collecte",n:3,txt:"Demande pardon à Oshun sur 3 autels différents",mot:"Pardon",mots:"pardons"}},etoiles:[5,7],
  veillee:[[null,"Au commencement, on raconte que les Orishas descendirent sur terre pour la rendre habitable. Ils étaient nombreux, et une seule était une femme : Oshun."],
   ["shango","Ils tinrent conseil sans elle, et ne lui demandèrent rien. Alors rien ne marcha : la pluie s'arrêta, les rivières baissèrent, plus rien ne poussait."],
   ["oshun","Oshun est la rivière, la douceur et la vie. Sans elle, aucun travail ne tient. Il fallait aller lui <b>demander pardon</b>."],
   ["yemoja","Fais prendre <b>3 autels différents</b> par tes unités. Pas besoin de les garder : à chaque nouvel autel, Oshun entend."]],
  outro:"L'eau revient dans le lit des rivières. Oshun a pardonné, et elle rejoint le cercle."},
 {id:"m7",titre:"La forge éteinte",lecon:"Traverser la carte sans renforts",k:"oshun",team:["oshun"],reward:"ogun",
  opts:{startN:1,sold:4,noBuy:true,ai:["sasabonsam"],aiStartN:1,aiSold:2,aiOff:0,aiNoBuy:true,win:99,maxt:15,goal:{type:"rejoindre",k:"oshun",txt:"Amène Oshun à la forge d'Ogun, l'autel le plus loin de ton Foyer",lieu:"forge d'Ogun",vers:"Va vers la forge d'Ogun"}},etoiles:[9,12],
  veillee:[["ogun","Ogun, maître du fer, se lassa des hommes et de leurs guerres. Il quitta sa forge et partit vivre seul au fond de la forêt."],
   [null,"Sans lui, plus de houes pour les champs, plus de machettes, plus de lances. <b>Tu ne peux donc plus recruter de soldats.</b>"],
   ["oshun","Les plus forts étaient allés le chercher, en vain. Oshun, elle, partit avec cinq foulards, une gourde de miel et ses chants."],
   ["oshun","Amène <b>Oshun jusqu'à la forge d'Ogun</b>, sur l'autel le plus loin de ton Foyer. Sasabonsam rôde sous les arbres : reste entourée."]],
  outro:"Oshun danse, et pose un peu de miel sur les lèvres d'Ogun. Il sourit, la suit, et le feu de la forge reprend."},
 {id:"m8",titre:"Le chemin d'Ogun",lecon:"Défendre une Légende",k:"ogun",team:["ogun","oshun","ochosi"],reward:null,
  opts:{startN:3,sold:3,off:8,ai:["yaa","sasabonsam"],aiStartN:2,aiSold:3,aiOff:6,win:99,maxt:9,goal:{type:"proteger",k:"ogun",turn:8}},etoiles:null,
  veillee:[["ogun","On dit d'Ogun qu'il marche devant. Quand la forêt était trop épaisse pour les autres, c'est sa machette de fer qui ouvrit la route."],
   ["ogun","Depuis, on le salue avant un voyage ou un travail. Forgerons, chasseurs, conducteurs : tous ceux qui vivent du fer sont à lui."],
   ["yaa","En face, les Akan ont compris : sans Ogun, plus de chemin. C'est lui qu'ils viendront chercher."],
   ["oshun","Garde <b>Ogun en vie jusqu'à la fin du tour 8</b>. Son bouton Défricher ouvre la forêt, et l'eau d'Oshun le soigne."]],
  outro:"La route est ouverte. Derrière Ogun, tous les Orishas peuvent maintenant avancer ensemble."},
 {id:"m9",titre:"Sept voix, un seul feu",lecon:"Attaquer un Foyer",k:"shango",team:["shango","ogun","oshun","oya","yemoja","ochosi","esu"],reward:null,
  opts:{startN:3,sold:4,off:14,ai:["asase","yaa","tano","sasabonsam","anansi"],aiStartN:2,aiSold:3,aiOff:6,aiFoyer:12,win:99,maxt:18,goal:{type:"foyer"}},etoiles:[10,14],
  veillee:[["oshun","Les Orishas ont appris leur leçon : cette fois, personne n'est oublié. Les sept voix sont autour du même feu."],
   ["asase","De l'autre côté, Asase Yaa a réuni tous les conteurs akan pour une dernière joute."],
   ["ogun","Un Foyer ne tombe pas tout seul : frappe-le jusqu'à ce que sa <b>solidité arrive à 0</b>. Touche-le pour voir ce qu'il lui reste."],
   ["esu","Tu commences avec trois Légendes. Appelle les autres depuis ton Foyer, et Èṣù leur ouvrira la porte."]],
  outro:"Sept voix, un seul feu. Autour, les conteurs akan se sont assis pour écouter : ce soir, on raconte les histoires ensemble."}]}]},
 {id:"akan",nom:"La saga des Akan",peuple:"Akan · Ghana, Côte d'Ivoire",k:"anansi",needs:1,intro:"Anansi l'araignée possède toutes les histoires du monde. Encore faut-il les faire entendre.",
  chapitres:[{id:"a1",titre:"La toile d'Anansi",missions:[
 {id:"a1",titre:"Le fil d'Anansi",lecon:"Se déplacer, escorter, prendre un autel",k:"anansi",team:["anansi"],reward:"yaa",
  opts:{startN:1,sold:2,ai:[],aiStartN:0,aiSold:2,aiOff:0,aiNoBuy:true,aiSleep:3,win:99,maxt:8,goal:{type:"autels",n:2}},etoiles:[3,5],
  veillee:[[null,"Autrefois, toutes les histoires du monde appartenaient à Nyame, le dieu du ciel. Il les gardait dans un grand coffre."],
   ["anansi","Anansi l'araignée voulut les acheter. Nyame lui demanda un prix impossible : le python, le léopard, les frelons et la fée Mmoatia."],
   ["anansi","Par la ruse, Anansi les captura tous. Depuis, les histoires sont à lui : on les appelle les <b>Anansesem</b>, les histoires de l'araignée."],
   ["anansi","Mais ces terres écoutent d'autres conteurs. <b>Tiens deux autels</b> à la fin d'un tour pour que les récits d'Anansi y résonnent."]],
  outro:"Les autels murmurent le nom d'Anansi. À Ejisu, une reine se lève : Yaa Asantewaa."},
 {id:"a2",titre:"Le Tabouret d'or",lecon:"Gagner des Offrandes, invoquer une Légende",k:"yaa",team:["yaa","anansi","tano"],reward:"tano",
  opts:{startN:2,sold:2,off:4,ai:["ogun"],aiStartN:1,aiSold:2,aiOff:0,aiNoBuy:true,aiSleep:2,win:99,maxt:12,goal:{type:"appel",k:"tano",fer:8}},etoiles:[7,9],
  veillee:[["yaa","Yaa Asantewaa, reine mère d'Ejisu, a défendu le Tabouret d'or, l'âme du peuple ashanti. Son courage est entré dans la légende."],
   ["tano","Tano, le dieu du fleuve, attend qu'on l'appelle. Il faut des <b>Offrandes</b> : invoque-le depuis ton Foyer."],
   ["ogun","En face, Ogun, le forgeron des Orishas, défend ses autels avec ses soldats."],
   [null,"Invoque Tano et atteins <b>8 Ferveur</b>."]],
  outro:"Le fleuve gronde : Tano rejoint le cercle. Dans la forêt profonde, quelque chose s'éveille…"},
 {id:"a3",titre:"L'ombre de la forêt",lecon:"Utiliser les pouvoirs et la forêt",k:"sasabonsam",team:["sasabonsam","yaa","tano"],reward:"asase",
  opts:{startN:3,sold:2,ai:["shango","oya"],aiStartN:2,aiSold:2,aiOff:4,win:99,maxt:12,goal:{type:"kills",n:2}},etoiles:[6,9],
  veillee:[["sasabonsam","Sasabonsam vit tout en haut des grands arbres de la forêt. Ses longues jambes pendent comme des lianes."],
   ["sasabonsam","Sous les arbres, il reste <b>caché</b> même quand il frappe. Sers-toi de la forêt pour surprendre l'ennemi."],
   ["shango","Shango et Oya, les Orishas de l'orage et du vent, ont traversé le fleuve."],
   [null,"Vaincs <b>deux Légendes adverses</b>. La Crue de Tano et les Serres de Sasabonsam t'y aideront."]],
  outro:"La forêt se tait. La Terre elle-même, Asase Yaa, a vu ta victoire."},
 {id:"a4",titre:"La Terre-Mère",lecon:"Une partie complète",k:"asase",team:["asase","yaa","tano","sasabonsam","anansi"],reward:null,
  opts:{ai:["shango","oya","yemoja","ochosi","esu"]},etoiles:[13,14],
  veillee:[["asase","Asase Yaa, la Terre-Mère, porte les vivants et accueille les ancêtres. Le jeudi, son jour, on laisse la terre se reposer."],
   ["anansi","Toutes les histoires sont réunies. En face, les Orishas aussi ont rassemblé leur cercle."],
   [null,"Une vraie joute : <b>40 Ferveur</b>, ou le meilleur récit à la fin du tour 15."],
   ["yaa","Que le Tabouret d'or nous guide."]],
  outro:"Les récits akan montent jusqu'au ciel de Nyame. Mais il en reste une, et celle-là est vraie."}]},
 {id:"ak2",titre:"Le Tabouret d'or",missions:[
 {id:"a5",titre:"Le pot de la sagesse",lecon:"Aller sur des autels différents",k:"anansi",team:["anansi","asase","tano"],reward:null,
  opts:{startN:2,sold:3,off:8,ai:["esu","oya"],aiStartN:2,aiSold:2,aiOff:0,win:99,maxt:12,goal:{type:"collecte",n:4,txt:"Ramasse la sagesse sur 4 autels différents",mot:"Sagesse",mots:"morceaux"}},etoiles:[6,8],
  veillee:[["anansi","Un jour, Anansi enferma toute la sagesse du monde dans un grand pot. Il la voulait pour lui seul, cachée tout en haut d'un arbre."],
   ["anansi","Il attacha le pot sur son ventre et grimpa. Il glissait, encore et encore. « Père, attache-le plutôt dans ton dos ! » lui cria son fils."],
   [null,"Ainsi donc, un enfant savait ce que le pot ne savait pas ! De colère, Anansi lâcha le pot. Il se brisa, et la pluie emporta la sagesse partout."],
   ["anansi","Fais prendre <b>4 autels différents</b> par tes unités pour en ramasser les morceaux. Èṣù et Oya les cherchent aussi."]],
  outro:"Chacun en a ramassé un peu. Voilà pourquoi personne n'a toute la sagesse, et pourquoi il faut écouter les autres."},
 {id:"a6",titre:"Tano contre la Mort",lecon:"Gagner une course",k:"tano",team:["tano","asase"],reward:null,
  opts:{startN:2,sold:2,off:4,ai:[],aiStartN:0,aiSold:4,aiOff:0,aiNoBuy:true,nomSold:"Serviteur d'Owuo",win:99,maxt:12,goal:{type:"course",k:"tano",lieu:"chevet du malade",vers:"Cours au chevet du malade"}},etoiles:null,
  veillee:[["tano","Tano, le dieu du fleuve, défia un jour Owuo, la Mort. Ils chantèrent l'un contre l'autre pendant tout un mois, et aucun ne gagna."],
   [null,"Alors ils firent un pacte. Quand quelqu'un tombe malade, tous deux se mettent en route. <b>Le premier arrivé au chevet décide.</b>"],
   ["tano","Si c'est Tano, le malade guérit. Si c'est Owuo, il l'emporte. Ce soir, un enfant a de la fièvre, et une ombre s'est levée."],
   ["asase","Amène <b>Tano au chevet du malade</b> avant elle. Une unité sur le chemin de l'ombre la <b>retient un tour</b>, mais y perd 3 PV."]],
  outro:"Tano pose sa main fraîche sur le front de l'enfant, et la fièvre tombe. L'ombre repart sans rien dire. Jusqu'à la prochaine course."},
 {id:"a7",titre:"La reine se lève",lecon:"Tenir le terrain",k:"yaa",team:["yaa","asase","sasabonsam"],reward:null,
  opts:{startN:2,sold:4,off:8,ai:[],aiStartN:0,aiSold:6,aiOff:10,nomSold:"Soldat du gouverneur",win:99,maxt:10,goal:{type:"tenir",turn:10,n:3}},etoiles:null,
  veillee:[[null,"Cette histoire-là n'est pas un conte. En 1900, à Kumasi, le gouverneur britannique exigea qu'on lui apporte le Tabouret d'or, pour s'asseoir dessus."],
   [null,"Personne ne s'assied sur le Tabouret d'or, pas même le roi. Il porte l'âme de tout le peuple ashanti."],
   ["yaa","Les chefs hésitaient. Yaa Asantewaa, reine mère d'Ejisu, se leva : si les hommes n'y allaient pas, les femmes iraient se battre."],
   ["yaa","Entoure le fort : garde ton Foyer et <b>au moins 3 autels jusqu'à la fin du tour 10</b>. En face, rien que des soldats, mais ils arrivent sans cesse."]],
  outro:"Le fort est encerclé pendant des semaines. Mais des renforts sont en route, et le gouverneur cherche toujours le Tabouret."},
 {id:"a8",titre:"Le Tabouret caché",lecon:"Porter et escorter",k:"yaa",team:["yaa","anansi","sasabonsam"],reward:null,
  opts:{startN:3,sold:3,off:8,ai:[],aiStartN:0,aiSold:5,aiOff:4,nomSold:"Soldat du gouverneur",win:99,maxt:16,goal:{type:"porter"}},etoiles:[8,11],
  veillee:[["yaa","Les renforts sont là, et le fort ne tombera pas. Il reste une chose à sauver, plus précieuse qu'une victoire."],
   ["anansi","Ramasse le <b>Tabouret d'or</b> en t'arrêtant sur sa case, et porte-le jusqu'à la <b>cachette</b>, au cœur de la forêt."],
   ["sasabonsam","Celui qui le porte avance d'une case de moins. S'il tombe, le Tabouret reste à terre : une autre unité peut le reprendre."],
   [null,"Les soldats aussi peuvent le ramasser. S'ils le rapportent à leur Foyer, tout est perdu."]],
  outro:"Yaa Asantewaa fut capturée et mourut en exil aux Seychelles, en 1921. Mais jamais les Britanniques ne prirent le Tabouret d'or. Il est toujours chez les Ashanti."}]}]},
 {id:"mande",nom:"La saga du Mandé",peuple:"Mali, Guinée",k:null,soon:true,intro:"L'épopée de Soundiata Keita, racontée par les griots."},
 {id:"egypte",nom:"La saga d'Égypte",peuple:"Vallée du Nil",k:"isis",needs:1,intro:"Seth a trahi son frère Osiris. Isis le cherche, et leur fils Horus réclame le trône.",
  chapitres:[{id:"e1",titre:"Le roi trahi",missions:[
 {id:"e1",titre:"Le coffre de Seth",lecon:"Traverser les lignes pour rejoindre un lieu",k:"isis",team:["isis"],reward:"anubis",
  opts:{startN:1,sold:3,ai:["seth"],aiStartN:1,aiSold:2,aiOff:0,aiNoBuy:true,win:99,maxt:14,goal:{type:"rejoindre",k:"isis"}},etoiles:[9,12],
  veillee:[[null,"Remontons un autre fleuve : le Nil. Là-bas régnait Osiris, qui apprit aux hommes à semer le blé et à vivre ensemble."],
   ["seth","Son frère Seth le jalousait. Lors d'un banquet, il promit un coffre magnifique à celui qui y tiendrait couché. Il l'avait taillé aux mesures d'Osiris."],
   ["seth","Osiris s'y allongea. Seth ferma le couvercle, le scella de plomb et jeta le coffre au Nil."],
   ["isis","Isis, son épouse, part à sa recherche. Le coffre s'est échoué très loin. <b>Amène Isis sur l'autel le plus éloigné de ton Foyer</b> : il brille sur la carte. Tes soldats peuvent lui ouvrir la route."]],
  outro:"Isis retrouve le coffre. Dans l'ombre, un chacal l'attendait : Anubis, le gardien des morts, lui offre son aide."},
 {id:"e2",titre:"Les morceaux du roi",lecon:"Courir d'autel en autel sans tout garder",k:"anubis",team:["isis","anubis"],reward:"osiris",
  opts:{startN:2,sold:3,off:8,ai:["sobek","seth"],aiStartN:2,aiSold:2,aiOff:0,win:99,maxt:12,goal:{type:"collecte",n:4}},etoiles:[6,8],
  veillee:[["seth","Une nuit de chasse, Seth découvre le coffre. Fou de rage, il déchire le corps de son frère et en disperse les morceaux dans tout le pays."],
   ["isis","Isis ne renonce pas. Elle remonte le fleuve, morceau après morceau. À chaque endroit, elle laisse un sanctuaire."],
   ["sobek","Dans les marais rôde Sobek, le crocodile. Personne ne sait encore de quel côté il se range."],
   [null,"Un morceau dort sous chaque autel. <b>Prends 4 autels différents</b>. Tu peux en perdre un ensuite : le morceau reste à toi."]],
  outro:"Anubis enveloppe le roi de lin, Isis bat des ailes, et Osiris respire. C'est la première momie. Il ne régnera plus sur les vivants, mais sur les morts."},
 {id:"e3",titre:"L'enfant des roseaux",lecon:"Protéger une Légende jusqu'au bout",k:"isis",team:["isis","anubis","osiris"],reward:"horus",
  opts:{startN:3,sold:3,off:10,ai:["seth","sekhmet"],aiStartN:2,aiSold:3,aiOff:6,win:99,maxt:9,goal:{type:"proteger",k:"isis",turn:8}},etoiles:null,
  veillee:[["isis","Isis porte un fils, Horus. Si Seth l'apprend, l'enfant ne vivra pas. Elle le cache dans les roseaux de Chemmis, au milieu du delta."],
   ["sekhmet","Seth lance ses troupes dans les marais. Sekhmet, la lionne, dont le souffle brûle comme la fièvre, marche avec elles."],
   ["osiris","Osiris veille : son pouvoir <b>Renaissance</b> ramène une Légende tombée. Mais si Isis tombe, tout est perdu."],
   [null,"<b>Garde Isis en vie jusqu'à la fin du tour 8</b>. Entoure-la, recule, sers-toi des forêts et de ses ailes."]],
  outro:"Les roseaux ont gardé leur secret. L'enfant grandit, et un faucon plane maintenant au-dessus du Nil : Horus."}]},
 {id:"e2",titre:"Le trône des Deux Terres",missions:[
 {id:"e4",titre:"L'œil d'Horus",lecon:"Affaiblir un chef avant de le vaincre",k:"horus",team:["horus","isis","osiris","anubis"],reward:"sobek",
  opts:{startN:3,sold:3,off:8,ai:["seth","sekhmet"],aiStartN:2,aiSold:3,aiOff:6,win:99,maxt:13,chef:{k:"seth",pv:12},goal:{type:"affaiblir",k:"seth",n:2}},etoiles:[7,10],
  veillee:[["horus","Horus est devenu un homme. Il vient réclamer le trône de son père."],
   ["seth","Seth se moque. Dans la lutte, il arrache l'œil gauche du jeune dieu. L'œil sera soigné, et deviendra le plus puissant des talismans : l'oudjat."],
   [null,"Tant que le pays écoute Seth, rien ne le blesse : regarde le voile violet autour de lui."],
   ["horus","<b>Tiens 2 autels en même temps</b> pour lever le voile, <b>puis vaincs Seth</b>. Si tu perds un autel, le voile revient."]],
  outro:"Seth plie le genou, mais ne cède pas. Sobek a vu le courage d'Horus : le crocodile sort de l'eau et se range à ses côtés."},
 {id:"e5",titre:"Le tribunal des dieux",lecon:"Prendre de l'avance en Ferveur",k:"osiris",team:["horus","sobek","isis","anubis","osiris"],reward:"sekhmet",
  opts:{startN:3,sold:3,ai:["seth","sekhmet"],aiStartN:2,aiSold:3,aiOff:6,win:99,maxt:10,goal:{type:"avance",turn:10,n:6}},etoiles:null,
  veillee:[[null,"L'affaire est portée devant le tribunal des dieux. Le procès dure quatre-vingts ans. À qui revient le trône, au fils ou au frère ?"],
   ["seth","« Je suis le plus fort », dit Seth. Et chaque soir, il est vrai, il se tient à l'avant de la barque du Soleil pour repousser le serpent Apophis."],
   ["osiris","Du royaume des morts, Osiris écrit aux juges : « Pourquoi mon fils serait-il privé de son héritage ? »"],
   [null,"Les juges écoutent celui dont le récit porte le plus loin. À la fin du tour 10, aie <b>6 Ferveur de plus que Seth</b>."]],
  outro:"Le tribunal penche pour Horus. On calme Sekhmet avec de la bière teinte en rouge : elle s'endort, puis se réveille à tes côtés."},
 {id:"e6",titre:"La bataille des Deux Terres",lecon:"La bataille finale",k:"horus",team:["horus","isis","osiris","sekhmet","sobek"],reward:null,
  opts:{startN:3,sold:4,off:14,ai:["seth"],aiStartN:1,aiSold:5,aiOff:8,aiFoyer:12,win:99,maxt:18,chef:{k:"seth",pv:12},goal:{type:"affaiblir",k:"seth",foyer:true}},etoiles:[10,14],
  veillee:[["seth","Seth refuse le jugement. Il rassemble l'armée du désert, et sa forteresse le protège de tous les coups."],
   ["sekhmet","Cette fois, la lionne marche avec toi. Sobek tient le fleuve, Isis étend ses ailes, Osiris rappelle ceux qui tombent."],
   ["horus","<b>Fais d'abord tomber le Foyer de Seth</b> : le voile violet se déchirera. <b>Puis vaincs-le.</b>"],
   [null,"Raconte bien cette bataille : c'est d'elle que sont nés tous les pharaons."]],
  outro:"Horus reçoit la double couronne, et chaque pharaon portera son nom. Seth, lui, garde le désert et l'orage : le monde a besoin de sa force aussi. La saga continue…"}]}]},
 {id:"vodun",nom:"La saga du Vodun",peuple:"Peuples fon et éwé",k:"mawulisa",needs:1,intro:"Le monde vient de naître. Le ciel et la terre se disputent la pluie, et un oiseau porte un conseil.",
  chapitres:[{id:"v1",titre:"La querelle de la pluie",missions:[
 {id:"v1",titre:"Le serpent et le monde",lecon:"Se déplacer loin et vite avec Dan",k:"dan",team:["dan","mawulisa"],reward:"legba",
  opts:{startN:2,sold:0,off:0,ai:[],aiStartN:0,aiSold:0,aiOff:0,aiNoBuy:true,win:99,maxt:14,goal:{type:"parcours",k:"dan",n:4,lieux:["les collines","les vallées","les rivières","le soleil couchant"]}},etoiles:[8,11],
  veillee:[[null,"Assieds-toi. Celle-ci vient des Fon et des Éwé. On raconte qu'au commencement il y avait Mawu-Lisa : la lune et le soleil, la douceur et la force, en un seul être."],
   ["mawulisa","Mawu-Lisa voulut façonner le monde. Pour aller partout, elle voyagea portée par Dan, le grand serpent arc-en-ciel."],
   ["dan","On raconte que là où Dan serpentait, la terre prenait des courbes : voilà d'où viennent les collines et les vallées."],
   [null,"Il n'y a encore personne ici, juste un monde à faire. <b>Conduis Dan aux 4 lieux, dans l'ordre</b> : le prochain brille sur la carte. Son pouvoir <b>Arc-en-ciel</b> passe par-dessus l'eau et les montagnes."]],
  outro:"Le monde est rond comme un serpent qui se mord la queue. On raconte que Dan s'est couché dessous, et qu'il le porte encore."},
 {id:"v2",titre:"Le partage",lecon:"Tenir plusieurs autels avec un messager",k:"legba",team:["legba","dan","mawulisa"],reward:"sakpata",
  opts:{startN:3,sold:3,off:6,ai:["gu","heviosso"],aiStartN:2,aiSold:2,aiOff:0,aiNoBuy:true,win:99,maxt:12,goal:{type:"autels",n:4}},etoiles:[6,9],
  veillee:[["mawulisa","Le monde était prêt. Mawu-Lisa le partagea entre ses enfants : la terre à Sakpata, le ciel et la foudre à Heviosso, le fer à Gu."],
   ["legba","Quand vint le tour du plus jeune, Legba, il ne restait rien. Alors on lui donna mieux : <b>la parole</b>. Lui seul comprend tous les domaines, et porte les messages de l'un à l'autre."],
   ["heviosso","Mais des frères qui viennent de recevoir un royaume n'aiment pas beaucoup les visiteurs."],
   [null,"Relie les domaines : <b>tiens 4 autels à la fin d'un de tes tours</b>. À côté de Legba, les pouvoirs de tes Légendes reviennent plus vite."]],
  outro:"Depuis ce jour, on salue Legba en premier. Sans lui, aucune parole ne passe."},
 {id:"v3",titre:"Le ciel fermé",lecon:"Tenir avec presque rien",k:"sakpata",team:["sakpata","legba","dan"],reward:null,
  opts:{startN:3,sold:3,off:12,ai:["heviosso"],aiStartN:1,aiSold:3,aiOff:4,win:99,maxt:9,seche:true,goal:{type:"tenir",turn:8,n:2}},etoiles:null,
  veillee:[["sakpata","Sakpata, l'aîné, descendit sur la terre avec toutes ses richesses. Heviosso, son frère, resta dans le ciel."],
   ["heviosso","Les deux frères se disputèrent : lequel était le plus grand ? Heviosso avait gardé une chose que son frère avait oubliée : <b>la pluie</b>. Il ferma le ciel."],
   ["sakpata","Les champs jaunirent. Les greniers se vidèrent. À quoi bon posséder la terre, si rien n'y pousse ?"],
   [null,"À chaque tour, <b>la sécheresse te reprend des Offrandes</b>, de plus en plus. Dépense-les tôt. <b>Garde ton Foyer et 2 autels jusqu'à la fin du tour 8</b>."]],
  outro:"La terre a tenu, mais elle a soif. Au carrefour, Legba a tout vu. Il siffle, et un petit oiseau se pose sur son bras."},
 {id:"v4",titre:"L'oiseau Wututu",lecon:"Escorter sans se faire rattraper",k:"legba",team:["legba","sakpata","dan"],reward:"heviosso",
  opts:{startN:3,sold:3,off:8,ai:["heviosso"],aiStartN:1,aiSold:4,aiOff:4,win:99,maxt:15,seche:true,goal:{type:"porter",objet:"wututu"}},etoiles:[8,11],
  veillee:[["legba","On raconte que Legba envoya l'oiseau <b>Wututu</b> à Sakpata, avec un conseil : « Allume un grand feu, si grand que sa fumée monte jusqu'au ciel. »"],
   ["sakpata","Là-haut, on verra la fumée. On comprendra que la terre brûle, et que le ciel pourrait brûler aussi."],
   [null,"<b>Conduis Wututu jusqu'au grand feu</b>, sur la colline. Il se pose sur l'unité qui s'arrête sur sa case, et la ralentit d'un pas. Si elle tombe, reviens le chercher vite."]],
  outro:"La fumée monte, et la première goutte tombe. Les deux frères font la paix. On raconte que depuis, quand la terre a soif, Wututu chante, et Heviosso ouvre le ciel."}]},
 {id:"v2",titre:"Le fer et le miroir",missions:[
 {id:"v5",titre:"Le don de Gu",lecon:"Tenir un seul lieu, coûte que coûte",k:"gu",team:["gu","sakpata","heviosso"],reward:"gu",
  opts:{startN:3,sold:3,off:8,ai:[],aiStartN:0,aiSold:6,aiOff:8,nomSold:"Pillard",win:99,maxt:13,goal:{type:"forge",n:5}},etoiles:[7,10],
  veillee:[["gu","La pluie est revenue, et avec elle la forêt, si épaisse que les hommes ne savaient où semer. Mawu-Lisa leur envoya <b>Gu</b>, le maître du fer."],
   ["gu","On raconte que Gu leur apprit à forger : la houe pour le champ, la hache pour la maison, la lame pour se défendre."],
   [null,"Des pillards veulent la forge. <b>Tiens l'autel du milieu à la fin de 5 de tes tours</b> : à chaque fois, une lame est prête. Gu encaisse bien les tirs, place-le devant."]],
  outro:"Cinq lames, cinq outils. Gu ne reprend rien : le fer appartient maintenant à ceux qui travaillent. Aujourd'hui encore, forgerons, mécaniciens et chauffeurs le saluent."},
 {id:"v6",titre:"Le miroir de Mami Wata",lecon:"Aller vite quand le terrain change",k:"mamiwata",team:["dan","legba","gu","heviosso","mawulisa"],reward:"mamiwata",
  opts:{startN:3,sold:3,off:8,ai:[],aiStartN:0,aiSold:6,aiOff:6,nomSold:"Pillard",win:99,maxt:14,crue:4,goal:{type:"porter",objet:"miroir"}},etoiles:[7,10],
  veillee:[[null,"La dernière histoire se passe sur la côte, là où la lagune rejoint la mer. On y raconte qu'une femme se coiffe au bord de l'eau en regardant son miroir."],
   ["mamiwata","C'est <b>Mami Wata</b>. Si quelqu'un approche, elle plonge, et son miroir reste sur le sable. Alors elle vient le réclamer en rêve."],
   ["mamiwata","À qui garde le miroir, elle ne donne rien de bon. À qui le lui rend, on dit qu'elle offre la chance."],
   [null,"<b>Rapporte le miroir à la lagune.</b> Dès le tour 4, <b>l'eau monte</b> un tour sur deux et couvre les cases basses. Des pillards rôdent : le miroir vaut cher."]],
  outro:"Une main sort de l'eau et prend le miroir. Le lendemain, les filets sont pleins. Mami Wata se joint à toi. Et la veillée continue…"}]}]}];
for(const sg of SAGAS)for(const ch of sg.chapitres||[])for(const m of ch.missions){m.saga=sg;m.chap=ch}
const MISSIONS=SAGAS.flatMap(sg=>(sg.chapitres||[]).flatMap(ch=>ch.missions));
let CAMP=null,SAGA=null;
const griotPortrait=()=>{const i=new Image();i.src="img/griot.png";i.alt="Le griot";i.className="griot";return i};
function campLoad(){try{return JSON.parse(localStorage.getItem("fabula-campagne"))||{}}catch(e){return{}}}
function campSave(d){try{localStorage.setItem("fabula-campagne",JSON.stringify(d))}catch(e){}cloud()}
const chapDone=(ch,d)=>ch.missions.every(m=>d[m.id]),nChaps=d=>SAGAS.reduce((a,sg)=>a+(sg.chapitres||[]).filter(ch=>chapDone(ch,d)).length,0);
const sagaOpen=(sg,d)=>!sg.soon&&nChaps(d)>=sg.needs;
function etoilesDe(m){const g=m.opts.goal;if(g&&g.type==="proteger"){const u=G.units.find(u=>u.team==="af"&&u.k===g.k),q=u?u.pv/u.max:0;return q>=.7?3:q>=.4?2:1}if(g&&g.type==="course"){const n=ombreTours();return n>=4?3:n>=2?2:1}if(g&&g.type==="avance"){const d=G.teams.af.fer-G.teams.ak.fer-g.n;return d>=6?3:d>=3?2:1}
 if(m.goal==="tenir"||m.opts.goal&&m.opts.goal.type==="tenir"){const na=altars.filter(a=>a.team==="af").length;const n=m.opts.goal&&m.opts.goal.n||2;return na>=n+2?3:na>n?2:1}return G.turn<=m.etoiles[0]?3:G.turn<=m.etoiles[1]?2:1}
function stars(n,max=3){return"★".repeat(n)+"☆".repeat(max-n)}
function renderSagas(){const d=campLoad(),box=$("sagaList");box.innerHTML="";
 for(const sg of SAGAS){const open=sagaOpen(sg,d),e=document.createElement("button");e.type="button";e.className="saga-c"+(open?"":" lock")+(sg.soon?" soon":"");e.disabled=!open;
  {const bn=new Image();bn.src=`img/saga_${sg.id}.png`;bn.alt="";bn.className="sban";e.appendChild(bn)}
  if(sg.k){const pc=portrait(sg.k,96);pc.className="sp";e.appendChild(pc)}else{const q=document.createElement("span");q.className="sp vide";q.textContent="?";e.appendChild(q)}
  const ms=(sg.chapitres||[]).flatMap(c=>c.missions),st=ms.reduce((a,m)=>a+(d[m.id]||0),0);
  const t=document.createElement("span");t.className="st2";t.innerHTML=`<b>${sg.nom}</b><small>${sg.peuple}</small><i>${sg.intro}</i>`;e.appendChild(t);
  const f=document.createElement("span");f.className="sf";f.textContent=sg.soon?"Bientôt":!open?"🔒 Termine un chapitre d'une autre saga":`${(sg.chapitres||[]).length} chapitre${(sg.chapitres||[]).length>1?"s":""} · ${st}/${ms.length*3} ★`;e.appendChild(f);
  e.addEventListener("click",()=>{S_("select");SAGA=sg;try{localStorage.setItem("fabula-saga",sg.id)}catch(e){}show("campagne");renderCamp()});box.appendChild(e)}}
function renderCamp(){const d=campLoad(),sg=SAGA,box=$("camList");box.innerHTML="";{const b=$("camBan");if(b){b.src=`img/saga_${sg.id}.png`}}$("camNom").textContent=sg.nom;$("camIntro").textContent=sg.intro;
 let prevDone=true;
 for(const ch of sg.chapitres){const h=document.createElement("h3");h.className="chap-t";h.textContent=`Chapitre ${sg.chapitres.indexOf(ch)+1} · ${ch.titre}`+(chapDone(ch,d)?" ✓":"");box.appendChild(h);
  ch.missions.forEach((m,i)=>{const open=prevDone&&(i===0||d[ch.missions[i-1].id]),e=document.createElement("button");e.type="button";e.className="mis-c"+(open?"":" lock")+(d[m.id]?" done":"");e.disabled=!open;
   const n=document.createElement("span");n.className="num";n.textContent=String(i+1);e.appendChild(n);
   const pc=portrait(m.k,56);pc.className="mp";e.appendChild(pc);
   const t=document.createElement("span");t.className="mt";t.innerHTML=`<b>${m.titre}</b><small>${open?m.lecon:"Termine la mission précédente"}</small>`;e.appendChild(t);
   const st=document.createElement("span");st.className="ms";st.textContent=d[m.id]?stars(d[m.id]):open?"Nouvelle":"🔒";e.appendChild(st);
   e.addEventListener("click",()=>{S_("select");startVeillee(m)});box.appendChild(e)});prevDone=chapDone(ch,d)}
 const ms=sg.chapitres.flatMap(c=>c.missions),cercle=[...new Set([ms[0].team[0],...ms.filter(m=>d[m.id]&&m.reward).map(m=>m.reward)])];
 $("camCercle").innerHTML="";for(const k of cercle){const c=portrait(k,40);c.title=HEROES[k].name;$("camCercle").appendChild(c)}
 $("camEt").textContent=`${ms.reduce((a,m)=>a+(d[m.id]||0),0)} / ${ms.length*3} ★`;
 // la liste s'ouvre sur la prochaine mission à jouer
 const pr=ms.findIndex(m=>!d[m.id]),el=pr>0&&box.querySelectorAll(".mis-c")[pr];if(el&&!el.disabled)requestAnimationFrame(()=>el.scrollIntoView({block:"center"}));else box.scrollTop=0}
let VP=0,VM=null;
function startVeillee(m){VM=m;VP=0;show("veillee");pageVeillee()}
function pageVeillee(){const m=VM,[k,txt]=m.veillee[VP],pc=$("vPortrait");pc.innerHTML="";
 if(k){const c=portrait(k,128);pc.appendChild(c);$("vNom").textContent=HEROES[k].name}else{pc.appendChild(griotPortrait());$("vNom").textContent="Le griot"}
 $("vTitre").textContent=`${m.saga.nom} · Chapitre ${m.saga.chapitres.indexOf(m.chap)+1} · Mission ${m.chap.missions.indexOf(m)+1} : ${m.titre}`;$("vTexte").innerHTML=txt;
 $("vDots").innerHTML=m.veillee.map((_,i)=>`<i class="${i===VP?"on":""}"></i>`).join("");
 $("vSuivant").textContent=VP===m.veillee.length-1?"Au combat !":"Suivant";$("vTexte").classList.remove("in");void $("vTexte").offsetWidth;$("vTexte").classList.add("in")}
$("vSuivant").addEventListener("click",()=>{S_("select");if(VP<VM.veillee.length-1){VP++;pageVeillee()}else startMission(VM)});
$("vPasser").addEventListener("click",()=>startMission(VM));
function startMission(m){CAMP=m;SAGA=m.saga;$("journal").innerHTML="";show("partie");newGame(m.team.slice(),Object.assign({mission:m},m.opts));}
let campNext=null;
function campFin(win){const m=CAMP,d=campLoad(),before=SAGAS.filter(sg=>sagaOpen(sg,d)).map(sg=>sg.id);$("finCamp").hidden=false;$("rejouer").textContent=win?"Rejouer":"Réessayer";campNext=null;
 if(win){const n=etoilesDe(m);d[m.id]=Math.max(d[m.id]||0,n);campSave(d);$("finT").textContent="Mission réussie !";$("finP").textContent=m.outro;
  const i=m.chap.missions.indexOf(m),nouv=SAGAS.filter(sg=>sagaOpen(sg,d)&&!before.includes(sg.id));
  let extra=m.reward?`<span>${HEROES[m.reward].name} rejoint ton cercle !</span>`:"";if(i===m.chap.missions.length-1)extra+=`<span>Chapitre « ${m.chap.titre} » terminé !</span>`;
  for(const sg of nouv)extra+=`<span class="nouv">Nouvelle saga ouverte : ${sg.nom} !</span>`;
  $("finS").className="stats";$("finS").innerHTML=`<span class="big-st">${stars(n)}</span><span>${G.turn} tours</span>`+extra;
  if(i<m.chap.missions.length-1){campNext=m.chap.missions[i+1];$("finCamp").textContent="Mission suivante"}else if(!nouv.length&&m.saga.chapitres[m.saga.chapitres.indexOf(m.chap)+1]){campNext=m.saga.chapitres[m.saga.chapitres.indexOf(m.chap)+1].missions[0];$("finCamp").textContent="Chapitre suivant"}else $("finCamp").textContent=nouv.length?"Voir les sagas":"Retour à la saga"}
 else{$("finT").textContent="Mission échouée";$("finCamp").textContent="Retour à la saga"}}
$("finCamp").addEventListener("click",()=>{$("fin").hidden=true;G=null;if(campNext)startVeillee(campNext);else if($("finCamp").textContent==="Voir les sagas"){show("sagas");renderSagas()}else{show("campagne");renderCamp()}});
$("bCamp").addEventListener("click",()=>{S_("select");DIFF=diffDef();diffMaj();let id=null;try{id=localStorage.getItem("fabula-saga")}catch(e){}
 // droit à la dernière saga ouverte ; « Autres sagas » montre la liste
 const d=campLoad(),ok=sg=>sg&&!sg.soon&&(sg.chapitres||[]).length&&sagaOpen(sg,d),sg=[SAGAS.find(q=>q.id===id),...SAGAS].find(ok);if(sg){SAGA=sg;show("campagne");renderCamp()}else{show("sagas");renderSagas()}});
$("camSagas").addEventListener("click",()=>{S_("select");show("sagas");renderSagas()});
$("camRetour").addEventListener("click",()=>show("titre"));
$("sagaRetour").addEventListener("click",()=>show("titre"));
$("commencer").addEventListener("click",()=>{if(picks.length!==NP)return;const pk=picks.slice();if(ONLP){if(EQCLE)eqGarder(EQCLE,pk);const cb=ONLP;ONLP=null;cb(pk);return}
 eqGarder("solo",pk);REG.taille=TCH;regSave();if(!DUOP)try{localStorage.setItem("fabula-diff",DIFF)}catch(e){}lancerRapide(pk)});
function lancerRapide(pk){tirage(DUOP,first=>{CAMP=null;$("journal").innerHTML="";show("partie");const bon=DUOP||DIFF!=="facile"?bonusSecond(first):{};newGame(pk,DUOP?Object.assign({duo:true,ai:equipeAdv(pk),diff:"normal",taille:TCH,first},bon):Object.assign({ai:equipeAdv(pk),taille:TCH,first},bon));
 })}
function resize(){const p=$("partie");if(p.hidden)return;const r=p.getBoundingClientRect();if(!r.width)return;
 let ps=r.width<760?1.6:r.width<1400?2:2.5;ps=Math.max(ps,r.width/(W*T*.92),r.height/(H*T*.92));
 LW=Math.round(r.width/ps);LH=Math.round(r.height/ps);Q=Math.max(1,ps*Math.min(window.devicePixelRatio||1,3));Q=Math.min(Q,Math.sqrt(3.2e6/(LW*LH)));cv.width=Math.round(LW*Q);cv.height=Math.round(LH*Q);BVW=LW/T;BVH=LH/T;ctx.imageSmoothingEnabled=false;if(G)clampCam()}
addEventListener("resize",resize);
window.__ft=()=>powTiles[0];window.__alt=()=>altars[0];window.__scr=(x,y)=>{const r=cv.getBoundingClientRect(),k=LW/r.width/zoom;return[r.left+((x+.5)*T-cam.x)/k,r.top+((y+.5)*T-cam.y)/k]};
window.__fabula={ETATS,etatsDe,VODUN,vueSur:(x,y,n)=>{zoom=Math.max(.6,LW/(n*T));centerOn(x,y)},charger:L=>L.forEach(chargeAnim),doPower:(u,t)=>doPower(u,t),startTurn:t=>startTurn(t),figHD,cutin:k=>cutin(k),onTile:(x,y,d)=>onTile(x,y,d),base:()=>({cv:base,t:T}),apercu:()=>apercu(),QUATRE,MULTI_FER,COINS,NOMA,NOMJ,P,allie,elim,ferEq,classement,other:t=>other(t),DIFFS,diffDef,genMap4,SOLDAT,choisir,demander,portrait,titreMaj:()=>titreMaj(),lancer:(pk,o)=>{CAMP=null;$("journal").innerHTML="";$("fin").hidden=true;$("menu").hidden=true;show("partie");newGame(pk,o)},bonusSecond,TXT_SECOND,vider:()=>{G=null;zoom=1},zoomUn:()=>{zoom=1},panTo:(x,y)=>panTo(x,y),deselect:()=>{sel=null;selF=null;mode=null;powTiles=null;closeInvoc();updatePanel()},son:(f,...a)=>S_(f,...a),premiereFois,puff,log,get mode(){return mode},net:{etat:()=>netEtat(),charger:s=>netCharger(s),rejouer:a=>netRejouer(a),finTour:a=>netFinTour(a),demarrer:netDemarrer,equipe:netEquipe,file:()=>NETQ.splice(0),remettre:a=>{NETQ.unshift(...(a||[]))},get on(){return ONL()},get moi(){return ME},get busy(){return busy},piloter:()=>netPiloter(),conducteur:t=>conducteur(t),get ia(){return !!G&&IA_EN===G},humains:L=>{if(G&&G.camps)G.hum=L},fin:(t,why)=>{if(G&&!G.over){gameOver(t,why,300)}},quitter:()=>{G=null;$("fin").hidden=true;show("titre")}},SIEGE,zoomTest:z=>setZoom(z),finTest:(t,w)=>gameOver(t,w,0),ecran:(x,y)=>{const r=cv.getBoundingClientRect(),k=LW/r.width/zoom;return[r.left+((x+.5)*T-cam.x)/k,r.top+((y+.5)*T-cam.y)/k]},locked:()=>locked(),targetsFrom:(u,x,y)=>targetsFrom(u,x,y,true),portraitTest:(k,v)=>portrait(k,64,v?"ak":null,v),estVariante:u=>estVariante(u),setTaille:k=>setTaille(k),reachOf:u=>reachOf(u),rangeOf:u=>rangeOf(u),updatePanel:()=>updatePanel(),genMap:s=>genMap(s),centerOn:(x,y)=>centerOn(x,y),cadrer:c=>{if(G){cadrerEcole(c);const v=c.centre||[Math.floor(c.carte[0].length/2),Math.floor(c.carte.length/2)];centerOn(c.X0+v[0],c.Y0+v[1])}},seen:u=>seen(u),computeVis:()=>computeVis(),get G(){return G},get ME(){return ME},get explored(){return explored},get map(){return map},get altars(){return altars},get villages(){return villages},get fog(){return fogOn},get selF(){return selF},get CAMP(){return CAMP},HEROES,ORISHAS,AKAN,EGYPTE,TOUS,PANTHEONS,FEM,STRAT,tileScore,objectives,reachOf2:u=>reachOf(u),mkUnit,freeNear,computeVis,updatePanel,drawBase,campLoad,campSave,renderSagas,stat,fall,select:u=>select(u),clearSave,get DIFF(){return DIFF},STYLES,RULES,RULES0,get SPD(){return SPD},setSpd:v=>{SPD=v},get PAUSE(){return PAUSE},setPause:v=>{PAUSE=v},step:()=>{STEP++},get fx(){return fx},gameOver,addFer,get busy(){return busy},get AUTO(){return AUTO},get WIN(){return WIN},saveGame,resumeGame,loadSave,tap:(x,y,doigt)=>onTile(x,y,doigt),reachOf,targetsFrom,get sel(){return sel},setFast:v=>{FAST=v},setAuto:v=>{AUTO=v},endTurn,aiTurn,aiUnit,live,newGame,setFog:v=>{fogOn=v},show,MISSIONS,SAGAS,startMission,checkGoal,goalState};
titreMaj();
// mode développeur : ?dev dans l'adresse (ou 7 touches sur le logo) ; ?dev=0 pour le couper
{let on=false;try{const q=new URLSearchParams(location.search);if(q.has("dev"))localStorage.setItem("fabula-dev",q.get("dev")==="0"?"0":"1");on=localStorage.getItem("fabula-dev")==="1"}catch(e){}
 const load=()=>{if(window.__devOn)return;window.__devOn=true;const sc=document.createElement("script");sc.src="dev.js";document.body.appendChild(sc)};if(on)load();
 let taps=0,tt=0;$("logo").addEventListener("click",()=>{clearTimeout(tt);tt=setTimeout(()=>taps=0,1500);if(++taps>=7){taps=0;try{localStorage.setItem("fabula-dev","1")}catch(e){}load()}})}
requestAnimationFrame(frame);if(window.MUSIC&&!$("titre").hidden)MUSIC.play("titre");
// plein écran sur téléphone : demandé au premier toucher d'un bouton (le navigateur exige un geste)
function pleinEcran(){if(window.VITRINE)return;const d=document.documentElement;if(document.fullscreenElement||!d.requestFullscreen)return;d.requestFullscreen({navigationUI:"hide"}).catch(()=>{})}
document.addEventListener("click",e=>{if(TACTILE&&REG.pleinEcran!==false&&e.target.closest&&e.target.closest("button"))pleinEcran()},true);
// page rechargée en pleine partie en ligne : proposer de la reprendre tout de suite (le temps tourne). Hors ligne, le bouton « Reprendre » du menu suffit.
setTimeout(()=>{if(G||$("titre").hidden||/[?&]partie=/.test(location.search))return;const on=enLigneCode();if(!on)return;
 demander(`Ta partie en ligne (${on}) est en cours. La reprendre ?`,()=>$("bReprendre").click(),"Reprendre","Plus tard")},400);
})();
