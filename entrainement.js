// Entraînement : leçons guidées, puzzles en un tour, une épreuve par Légende, survie et partie libre.
// Le moteur est dans jeu.js. Ici : les situations (petites îles dessinées en texte), le guide pas à pas et l'écran.
// Carte : . plaine  s savane  d sable  f forêt  h colline  r rivière  g gué  m montagne  w eau peu profonde
// Coordonnées : colonne puis ligne, à partir de 0, en haut à gauche de l'île.
// sol : solution connue, rejouée par les tests (m = va, a = attaque, p = pouvoir, fin = fin du tour).
(()=>{
const F=window.__fabula,$=id=>document.getElementById(id),L=F.HEROES;
const el=(t,p={},...c)=>{const e=Object.assign(document.createElement(t),p);e.append(...c);return e};
const PLAINE=[".......",".......",".......",".......",".......",".......","......."];
const af=(k,x,y,o={})=>Object.assign({e:"af",k,x,y},o),ak=(k,x,y,o={})=>Object.assign({e:"ak",k,x,y},o);
const TACTILE=matchMedia("(pointer:coarse)").matches;
// ---------- outils de vérification ----------
const U=()=>F.G.units,hors=u=>!u||u.oubli>0||!U().includes(u);
const rouges=()=>U().filter(u=>u.team==="ak"&&!u.oubli).length;
const tousVaincus=()=>rouges()===0;
const autelsBleus=n=>()=>F.G.turn>1&&F.altars.filter(a=>a.team==="af").length>=n;
const enVie=i=>()=>F.G.turn>1&&!hors(cours.u[i]);
const en=(i,x,y)=>()=>{const u=cours.u[i];return u.x===cours.X0+x&&u.y===cours.Y0+y};
const elle=k=>F.FEM.includes(k);

// ---------- les leçons ----------
// sur : ce qu'il faut toucher. [x,y] = une case, "#id" ou sélecteur = un bouton. Sans ok : simple explication, bouton Continuer.
const choisi=i=>()=>F.sel===cours.u[i],fini=t=>()=>F.G.turn>=t;
const LECONS=[
 {id:"l1",titre:"Se déplacer",sous:"Choisir une unité, avancer, finir son tour",k:"shango",
  carte:[".......",".......",".......",".......",".......",".......","......."],unites:[af("shango",1,3)],
  etapes:[
   {t:"Voici <b>Shango</b>, une de tes Légendes. Le <b>rond bleu</b> sous ses pieds veut dire qu'il est dans ton camp. Touche-le.",sur:[1,3],ok:choisi(0)},
   {t:"Les <b>cases claires</b> sont celles où il peut aller. Touche celle-ci.",sur:[4,3],ok:en(0,4,3)},
   {t:"Chaque unité se déplace <b>une fois par tour</b>. Quand tu as fini, touche <b>Fin du tour</b> : l'adversaire joue, puis c'est de nouveau à toi.",sur:"#bFin",ok:fini(2)},
   {t:"C'est ton deuxième tour : Shango peut repartir. Touche cette case.",sur:[5,1],ok:en(0,5,1)}],
  exo:{carte:["...m...","...m...","...h...","...m...",".......","..mm...","......."],unites:[af("shango",0,1)],marques:[[6,1]],tours:3,
   consigne:"Amène Shango sur la case dorée en 3 tours au plus.",indice:"Une colline coûte 2 déplacements au lieu de 1, et une montagne ne se traverse pas. Passe par la colline, au milieu.",
   ok:en(0,6,1),sol:[["m",0,2,2],["fin"],["m",0,5,2],["fin"],["m",0,6,1]]}},
 {id:"terrain",titre:"Le terrain",sous:"Ce qui ralentit, arrête, bloque ou cache",k:"oya",
  carte:["...m...",".fhm...","...c.f.","...m.f.","rrrrgrr",".......","......."],unites:[af("shango",0,1),af(null,1,3),af(null,4,3)],
  etapes:[
   {t:"À chaque tour, une unité a un nombre de <b>pas</b>. Shango en a 4. Une case de plaine coûte <b>1 pas</b>. Touche Shango.",sur:[0,1],ok:choisi(0)},
   {t:"Les cases <b>ambre</b> ralentissent : elles coûtent <b>2 pas</b>. C'est le cas des collines, du sable et des cols. Va sur la colline.",sur:[2,1],ok:en(0,2,1)},
   {t:"La <b>montagne</b> bloque tout le monde.",vue:[3,1]},
   {t:"Pour la franchir, passe par un <b>col</b>, le chemin entre les rochers. Il coûte 2 pas.",vue:[3,2]},
   {t:"La <b>rivière</b> arrête : l'unité qui y entre ne va pas plus loin ce tour-ci. Touche ce soldat.",sur:[1,3],ok:choisi(1)},
   {t:"Regarde : aucune case claire sur l'autre rive. Entre dans la rivière.",sur:[1,4],ok:en(1,1,4)},
   {t:"Ces pierres sont un <b>gué</b>. On y traverse la rivière sans s'arrêter. Touche l'autre soldat.",sur:[4,3],ok:choisi(2)},
   {t:"Il peut aller directement de l'autre côté.",sur:[4,5],ok:en(2,4,5)},
   {t:"La <b>forêt</b> coûte 1 pas et te <b>cache</b> : un ennemi ne t'y voit que s'il est collé à toi, ou si tu viens d'attaquer.",vue:[5,2]},
   {t:"Certaines Légendes ont un don. <b>Oya</b> passe les collines sans ralentir, <b>Yemoja</b> marche sur l'eau claire. En partie, touche une case vide : le jeu te dit ce qu'elle fait.",vue:[2,1]}],
  exo:{carte:["..r.m..","..r.m.f","..r.m.f","..r.m..","..r.mh.","..g....","..r.m.."],unites:[af("shango",0,4)],marques:[[6,4]],tours:2,
   consigne:"Amène Shango sur la case dorée en 2 tours. Trouve le chemin le plus rapide.",indice:"La rivière t'arrête, sauf au gué. Passe par les pierres, puis contourne la montagne par le bas.",
   ok:en(0,6,4),sol:[["m",0,3,5],["fin"],["m",0,6,4]]}},
 {id:"l2",titre:"Attaquer",sous:"Frapper, encaisser la riposte",k:"ogun",
  unites:[af("shango",1,3),ak(null,4,3)],
  etapes:[
   {t:"Le <b>rond rouge</b> montre un ennemi. Celui-ci est un soldat, il a 4 points de vie.",vue:[4,3]},
   {t:"Pour attaquer, il faut être <b>à côté</b> de l'ennemi. Touche Shango.",sur:[1,3],ok:choisi(0)},
   {t:"Avance-le juste à côté du soldat.",sur:[3,3],ok:en(0,3,3)},
   {t:"La case de l'ennemi devient <b>rouge</b> : il est à portée. "+(TACTILE?"Touche-le : le jeu montre les dégâts et la riposte. Touche encore pour frapper.":"Passe dessus : le jeu montre les dégâts et la riposte. Clique pour frapper."),sur:[4,3],ok:()=>cours.u[1].pv<4},
   {t:"Il a perdu 3 points de vie. Au corps à corps, un ennemi encore debout <b>riposte</b> : Shango en a perdu 1.",vue:[3,3]},
   {t:"Shango a attaqué, il ne peut plus agir ce tour-ci. Finis ton tour.",sur:"#bFin",ok:fini(2)},
   {t:"Shango frappe plus fort s'il ne s'est <b>pas déplacé</b> pendant le tour. Achève le soldat.",sur:[4,3],ok:()=>hors(cours.u[1])}],
  exo:{unites:[af("shango",1,3),af(null,1,4),ak(null,5,2),ak(null,5,4)],actif:true,tours:5,
   consigne:"Élimine les deux soldats rouges. Cette fois, ils se défendent.",indice:"Attaque le même soldat avec Shango et ton soldat : un ennemi éliminé ne riposte plus.",
   ok:tousVaincus,perdu:()=>hors(cours.u[0])}},
 {id:"l3",titre:"Prendre un autel",sous:"Gagner de la Ferveur à chaque tour",k:"yemoja",
  unites:[af("shango",1,3)],autels:[[4,3]],
  etapes:[
   {t:"Cette <b>case encadrée</b>, avec la pierre et la flamme, est un <b>autel</b>. Le cadre est doré : personne ne le tient encore.",vue:[4,3]},
   {t:"Touche Shango.",sur:[1,3],ok:choisi(0)},
   {t:"Pour prendre un autel, il faut <b>finir son tour dessus</b>. Va sur l'autel.",sur:[4,3],ok:en(0,4,3)},
   {t:"Reste dessus et finis ton tour.",sur:"#bFin",ok:fini(2)},
   {t:"Le cadre est <b>bleu</b> : l'autel est à toi. Il le reste même si Shango s'en va, tant qu'un ennemi ne vient pas le prendre.",vue:[4,3]},
   {t:"Chaque autel te donne de la <b>Ferveur</b> à chaque tour. C'est le score : il faut en avoir plus que l'adversaire.",vue:"#pFer"}],
  exo:{unites:[af("shango",1,1),af(null,1,5)],autels:[[5,1,null],[4,5,"ak"]],tours:3,
   consigne:"Prends les deux autels en 3 tours au plus. Le rouge est à l'adversaire, mais il ne le garde pas.",indice:"Envoie Shango sur l'un et ton soldat sur l'autre, puis finis ton tour.",
   ok:autelsBleus(2),sol:[["m",0,5,1],["m",1,4,5],["fin"]]}},
 {id:"l4",titre:"Utiliser un pouvoir",sous:"Chaque Légende a le sien",k:"oya",
  unites:[af("shango",1,3),ak(null,3,3,{pv:2}),ak(null,4,3,{pv:2})],
  etapes:[
   {t:"Chaque Légende a un <b>pouvoir</b>. Celui de Shango, <b>Foudre</b>, frappe tous les ennemis alignés devant lui, jusqu'à 3 cases. Touche Shango.",sur:[1,3],ok:choisi(0)},
   {t:"Deux ennemis sont sur la même ligne. Touche <b>Pouvoir</b>.",sur:'#btns [data-g="pouvoir"]',ok:()=>F.mode==="pow"},
   {t:"Les <b>cases dorées</b> sont celles que tu peux viser. Touche celle-ci pour tirer de ce côté.",sur:[3,3],ok:tousVaincus},
   {t:"Deux ennemis d'un seul coup ! Le pouvoir doit maintenant <b>se recharger</b> : le bouton indique dans combien de tours il sera prêt.",vue:'#btns [data-g="pouvoir"]'}],
  exo:{unites:[af("shango",4,5),ak(null,1,2,{pv:2}),ak(null,3,2,{pv:2})],tours:2,
   consigne:"Élimine les deux soldats en 2 tours au plus.",indice:"Déplace d'abord Shango pour que les deux soldats soient alignés avec lui, puis lance Foudre.",
   ok:tousVaincus,sol:[["m",0,4,2],["p",0,3,2]]}},
 {id:"l5",titre:"Le Foyer et les Offrandes",sous:"Invoquer des Légendes, recruter des soldats",k:"oshun",
  carte:PLAINE,foyer:[1,3],unites:[af("shango",3,4)],reserve:["oya"],offrandes:14,
  etapes:[
   {t:"Voici ton <b>Foyer</b>. S'il tombe, tu perds la partie. C'est aussi là que tu dépenses tes <b>Offrandes</b>.",vue:[1,3]},
   {t:"Tes Offrandes sont comptées ici. Tu en gagnes à chaque tour.",vue:"#pOff"},
   {t:"Touche ton Foyer.",sur:[1,3],ok:()=>F.selF==="af"},
   {t:"Deux Légendes de ton équipe attendent au Foyer au début d'une partie. Touche <b>Invoquer</b> pour en appeler une.",sur:'#btns [data-g="invoquer"]',ok:()=>!$("invoc").hidden},
   {t:"Oya est prête à venir. Touche-la.",sur:"#invList .inv",ok:()=>U().some(u=>u.k==="oya")},
   {t:"Oya arrive à côté du Foyer. Elle pourra <b>agir au prochain tour</b>. Chaque invocation coûte plus cher que la précédente.",vue:()=>{const u=U().find(u=>u.k==="oya");return[u.x-cours.X0,u.y-cours.Y0]}},
   {t:"Il te reste 4 Offrandes : assez pour un soldat. Touche de nouveau ton Foyer.",sur:[1,3],ok:()=>F.selF==="af"},
   {t:"Touche <b>Recruter</b>.",sur:'#btns [data-g="recruter"]',ok:()=>U().some(u=>!u.k)}],
  exo:{foyer:[1,3],unites:[af("shango",3,4)],reserve:["ochosi"],offrandes:9,tours:4,
   consigne:"Invoque Ochosi (10 Offrandes) et recrute un soldat (4) en 4 tours au plus.",indice:"Il te manque 1 Offrande : finis ton tour, tu en gagnes 3 à chaque tour.",
   ok:()=>U().some(u=>u.k==="ochosi")&&U().some(u=>!u.k)}},
 {id:"l6",titre:"Gagner la partie",sous:"La Ferveur ou le Foyer adverse",k:"tano",
  foyerAdv:[5,3],soliditeAdv:10,unites:[af("shango",2,3)],
  etapes:[
   {t:"Première façon de gagner : la <b>Ferveur</b>. Dans une partie normale, le premier à 40 l'emporte. Au dernier tour, c'est celui qui en a le plus.",vue:"#pFer"},
   {t:"Seconde façon : faire tomber le <b>Foyer adverse</b>. Touche-le pour voir sa solidité.",sur:[5,3],ok:()=>F.selF==="ak"},
   {t:"Il a 10 de solidité. On l'attaque comme une unité. Touche Shango.",sur:[2,3],ok:choisi(0)},
   {t:"Avance-le à côté du Foyer.",sur:[4,3],ok:en(0,4,3)},
   {t:"Touche le Foyer pour le frapper.",sur:[5,3],ok:()=>F.G.teams.ak.foyer.str<10},
   {t:"Il a perdu 3 de solidité, et un Foyer <b>ne riposte pas</b>. À zéro, tu gagnes aussitôt. À plusieurs, ça va vite !",vue:[5,3]}],
  exo:{carte:[".......",".f...f.",".......","..h.h..",".......",".f...f.","......."],foyer:[0,3],foyerAdv:[6,3],soliditeAdv:6,ferveur:8,autels:[[3,1],[3,5]],actif:true,tours:14,
   unites:[af("shango",1,2),af("oya",1,4),af(null,1,3),ak("tano",5,3,{pv:6}),ak(null,5,2),ak(null,5,4)],
   consigne:"Gagne cette petite partie : 8 Ferveur, ou le Foyer rouge à 0.",indice:"Prends les deux autels avec tes Légendes, puis garde-les : en quelques tours tu as 8 Ferveur.",
   ok:()=>false}}
];
// ---------- puzzles : un seul tour ----------
const PUZZLES=[
 {id:"p1",titre:"Rester en place",consigne:"Vaincs Tano pendant ce tour.",indice:"Shango gagne +1 attaque s'il ne s'est pas déplacé. Et Tano a 5 points de vie…",
  unites:[af("shango",2,3),af(null,1,1),ak("tano",3,3,{pv:5})],ok:tousVaincus,sol:[["m",1,3,2],["a",1,3,3],["a",0,3,3]]},
 {id:"p2",titre:"Deux autels",consigne:"Tiens les deux autels à la fin de ce tour.",indice:"L'autel le plus proche de Shango n'est pas forcément pour lui.",
  autels:[[1,2],[5,0]],unites:[af("shango",3,2),af("oya",2,5)],ok:autelsBleus(2),sol:[["m",0,5,0],["m",1,1,2],["fin"]]},
 {id:"p3",titre:"Chacun sa cible",consigne:"Élimine les trois ennemis pendant ce tour.",indice:"La flèche d'Ochosi fait 3 dégâts jusqu'à 5 cases. La foudre traverse toute une ligne.",
  unites:[af("shango",4,4),af("ochosi",2,5),ak(null,1,1,{pv:2}),ak(null,3,1,{pv:2}),ak("yaa",6,5,{pv:3})],ok:tousVaincus,sol:[["m",0,4,1],["p",0,3,1],["p",1,6,5]]},
 {id:"p4",titre:"Frappe surprise",consigne:"Fais tomber le Foyer rouge pendant ce tour (solidité 4).",indice:"La rivière arrête Shango, pas Anansi. Et Anansi peut échanger sa place avec un allié, qui n'a alors pas « bougé ».",
  carte:["....r..","....r..","....r..","....r..","....r..","....r..","....r.."],foyerAdv:[6,3],soliditeAdv:4,unites:[af("shango",3,3),af("anansi",1,3)],ok:()=>false,sol:[["m",1,5,3],["p",1,3,3],["a",0,6,3]]},
 {id:"p5",titre:"À la forge",consigne:"Fais tomber le Foyer rouge pendant ce tour (solidité 9).",indice:"Le pouvoir d'Ogun donne +1 attaque à tous les alliés à 2 cases ou moins. Lance-le avant d'attaquer, assez près de tout le monde.",
  foyerAdv:[3,1],soliditeAdv:9,unites:[af("ogun",3,5),af("shango",3,2),af(null,1,1),af(null,5,1)],ok:()=>false,sol:[["m",0,3,3],["p",0,null],["m",2,2,1],["m",3,4,1],["a",1,3,1],["a",2,3,1],["a",3,3,1]]},
 {id:"p6",titre:"Crochets et tonnerre",consigne:"Élimine les deux ennemis pendant ce tour.",indice:"Sasabonsam attire un ennemi juste à côté de lui. Place-le pour que l'ennemi tombe dans la ligne de Shango.",
  unites:[af("shango",1,3),af("sasabonsam",6,6),ak("yaa",4,2,{pv:4}),ak(null,3,3,{pv:2})],ok:tousVaincus,sol:[["m",1,4,4],["p",1,4,2],["p",0,3,3]]}
];
// ---------- une épreuve par Légende ----------
const EPREUVES=[
 {k:"shango",consigne:"Élimine les trois soldats pendant ce tour.",indice:"Mets Shango au bout de leur ligne, puis lance Foudre.",
  unites:[af("shango",6,4),ak(null,2,1,{pv:2}),ak(null,3,1,{pv:2}),ak(null,4,1,{pv:2})],ok:tousVaincus,sol:[["m",0,5,1],["p",0,4,1]]},
 {k:"ogun",consigne:"Vaincs Tano pendant ce tour.",indice:"Entoure Tano avec les soldats, place Ogun à 2 cases ou moins de chacun, lance Forge, puis attaque avec les soldats.",
  unites:[af("ogun",3,5),af(null,1,3),af(null,5,3),af(null,3,1),ak("tano",3,3,{pv:6})],ok:tousVaincus,sol:[["m",1,2,3],["m",2,4,3],["m",3,3,2],["m",0,3,4],["p",0,null],["a",1,3,3],["a",2,3,3],["a",3,3,3]]},
 {k:"oshun",consigne:"Shango est presque vaincu et a déjà agi. Garde-le en vie jusqu'à ton prochain tour.",indice:"Approche Oshun à 3 cases ou moins de Shango, puis soigne-le.",actif:true,
  unites:[af("oshun",1,5),af("shango",3,3,{pv:3,fige:true}),ak("tano",4,3)],ok:enVie(1),perdu:()=>hors(cours.u[1]),sol:[["m",0,1,4],["p",0,3,3],["fin"]]},
 {k:"oya",consigne:"Tano occupe l'autel. Prends-le pendant ce tour.",indice:"L'Ouragan d'Oya pousse les ennemis de 2 cases. Ton soldat n'a plus qu'à prendre la place.",
  autels:[[3,2,"ak"]],unites:[af("oya",3,5),af(null,1,2),ak("tano",3,2)],ok:autelsBleus(1),sol:[["m",0,3,3],["p",0,null],["m",1,3,2],["fin"]]},
 {k:"yemoja",consigne:"Ton soldat n'a plus qu'un point de vie et ne peut plus bouger. Protège-le jusqu'à ton prochain tour.",indice:"Approche Yemoja à 2 cases ou moins du soldat et donne-lui son bouclier.",actif:true,
  unites:[af("yemoja",1,5),af(null,3,3,{pv:1,fige:true}),ak("tano",4,3)],ok:enVie(1),perdu:()=>hors(cours.u[1]),sol:[["m",0,2,4],["p",0,3,3],["fin"]]},
 {k:"esu",consigne:"Prends l'autel de l'autre rive en 2 tours.",indice:"Aucun chemin à pied. Le pouvoir d'Èṣù le téléporte à côté d'un autel : il ne reste qu'un pas au tour suivant.",tours:2,
  carte:["...w...","...w...","...w...","...w...","...w...","...w...","...w..."],autels:[[5,3]],unites:[af("esu",1,3)],ok:()=>F.altars[0].team==="af",sol:[["p",0,4,3],["fin"],["m",0,5,3],["fin"]]},
 {k:"ochosi",consigne:"Vaincs Anansi pendant ce tour. Il est loin et il lui reste 3 points de vie.",indice:"La Flèche infaillible porte à 5 cases et fait 3 dégâts. Rapproche-toi d'abord.",
  unites:[af("ochosi",1,5),ak("anansi",6,1,{pv:3})],ok:tousVaincus,sol:[["m",0,3,3],["p",0,6,1]]},
 {k:"tano",consigne:"Rattrape Yaa Asantewaa et vaincs-la pendant ce tour.",indice:"Mets Tano sur la même ligne qu'elle, puis lance Crue : il fonce de 3 cases de plus.",
  unites:[af("tano",1,5),ak("yaa",5,2,{pv:2})],ok:tousVaincus,sol:[["m",0,2,2],["p",0,3,2]]},
 {k:"yaa",consigne:"Vaincs Tano pendant ce tour.",indice:"Le pouvoir de Yaa Asantewaa renforce ses alliés à 2 cases ou moins : lance-le avant de les déplacer.",
  unites:[af("yaa",3,5),af(null,2,5),af(null,4,5),ak("tano",3,2,{pv:4})],ok:tousVaincus,sol:[["p",0,null],["m",1,2,2],["m",2,4,2],["a",1,3,2],["a",2,3,2]]},
 {k:"sasabonsam",consigne:"Vaincs Oshun, réfugiée de l'autre côté de l'eau, pendant ce tour.",indice:"Les Crochets attrapent un ennemi à 2 cases et l'amènent sur ta rive. Laisse de la place pour tes soldats.",
  carte:["...w...","...w...","...w...","...w...","...w...","...w...","...w..."],unites:[af("sasabonsam",0,3),af("yaa",0,1),ak("oshun",4,3,{pv:4})],ok:tousVaincus,sol:[["m",0,2,3],["p",0,4,3],["m",1,1,2],["a",1,1,3]]},
 {k:"anansi",consigne:"Tano garde le grand autel et il est en pleine forme. Prends-le-lui pendant ce tour.",indice:"Approche Anansi à 3 cases ou moins, puis échange sa place avec celle de Tano.",
  autels:[[4,2,"ak",2]],unites:[af("anansi",0,5),ak("tano",4,2)],ok:autelsBleus(1),sol:[["m",0,2,3],["p",0,4,2],["fin"]]},
 {k:"asase",consigne:"Ton soldat blessé ne peut plus bouger. Cache-le jusqu'à ton prochain tour.",indice:"Asase Yaa fait pousser une forêt autour d'elle. En forêt, une unité n'est vue que par un ennemi collé à elle.",actif:true,
  unites:[af("asase",1,6),af(null,2,4,{pv:1,fige:true}),ak("tano",5,1)],ok:enVie(1),perdu:()=>hors(cours.u[1]),sol:[["m",0,1,4],["p",0,null],["fin"]]},
 {k:"horus",consigne:"Vaincs Oshun, réfugiée de l'autre côté de l'eau, pendant ce tour.",indice:"Horus vole par-dessus tout, mais à 5 cases au plus. Rapproche-le d'abord de la rive.",
  carte:["...w...","...w...","...w...","...w...","...w...","...w...","...w..."],unites:[af("horus",0,6),ak("oshun",5,2,{pv:2})],ok:tousVaincus,sol:[["m",0,2,4],["p",0,5,2]]},
 {k:"isis",consigne:"Tes deux soldats n'ont plus qu'un point de vie et ne peuvent plus bouger. Garde-les en vie jusqu'à ton prochain tour.",indice:"Le bouclier d'Isis touche tous les alliés à 2 cases ou moins : place-la entre les deux.",actif:true,
  unites:[af("isis",3,6),af(null,1,3,{pv:1,fige:true}),af(null,5,3,{pv:1,fige:true}),ak(null,1,2),ak(null,5,2)],ok:()=>enVie(1)()&&enVie(2)(),perdu:()=>hors(cours.u[1])||hors(cours.u[2]),sol:[["m",0,3,4],["p",0,null],["fin"]]},
 {k:"osiris",consigne:"Vaincs Tano pendant ce tour. Shango est oublié… pour l'instant.",indice:"Renaissance ramène Shango à côté d'Osiris, et il peut agir tout de suite. Avance Osiris assez près de Tano.",
  unites:[af("osiris",1,5),af("shango",0,0,{oubli:2}),ak("tano",4,2,{pv:3})],ok:tousVaincus,sol:[["m",0,3,4],["p",0,4,3],["a",1,4,2]]},
 {k:"seth",consigne:"Élimine les quatre soldats pendant ce tour.",indice:"La tempête couvre 3 cases sur 3. Vise une case d'où tu les touches tous.",
  unites:[af("seth",1,6),ak(null,3,1,{pv:1}),ak(null,5,1,{pv:1}),ak(null,4,2,{pv:1}),ak(null,3,3,{pv:1})],ok:tousVaincus,sol:[["m",0,2,3],["p",0,4,2]]},
 {k:"anubis",consigne:"Vaincs Yaa Asantewaa, protégée par un bouclier, pendant ce tour.",indice:"La Pesée du cœur ignore les boucliers, si l'ennemi a 4 PV ou moins et se trouve à 2 cases ou moins.",
  unites:[af("anubis",1,5),ak("yaa",4,2,{pv:4,bouclier:5})],ok:tousVaincus,sol:[["m",0,2,2],["p",0,4,2]]},
 {k:"sekhmet",consigne:"Élimine les quatre soldats pendant ce tour.",indice:"Le souffle touche la case devant Sekhmet, puis 3 cases de large. Mets-toi bien en face.",
  unites:[af("sekhmet",3,6),ak(null,3,2,{pv:2}),ak(null,2,1,{pv:2}),ak(null,3,1,{pv:2}),ak(null,4,1,{pv:2})],ok:tousVaincus,sol:[["m",0,3,3],["p",0,3,2]]},
 {k:"sobek",consigne:"Yaa Asantewaa veut achever ton soldat, qui ne peut plus bouger. Garde-le en vie jusqu'à ton prochain tour.",indice:"Une victime des Mâchoires du Nil ne peut pas se déplacer à son prochain tour. Colle Sobek à la reine.",actif:true,
  unites:[af("sobek",2,4),af(null,3,6,{pv:1,fige:true}),ak("yaa",3,2)],ok:enVie(1),perdu:()=>hors(cours.u[1]),sol:[["m",0,2,2],["p",0,3,2],["fin"]]},
 {k:"mawulisa",consigne:"Ce tour-ci, Mawu-Lisa montre le visage du Soleil. Élimine les trois soldats d'un coup.",indice:"Le Soleil touche tous les ennemis à 2 cases ou moins. Cherche la case qui est assez près des trois.",
  unites:[af("mawulisa",2,6,{soleil:true}),ak(null,1,2,{pv:1}),ak(null,5,2,{pv:1}),ak(null,3,1,{pv:1})],ok:tousVaincus,sol:[["m",0,3,3],["p",0,null]]},
 {k:"legba",consigne:"Ton soldat blessé ne peut plus bouger. Garde-le en vie jusqu'à ton prochain tour.",indice:"Les ennemis n'ont qu'un passage, large de 3 cases. Place Legba face à lui et ferme la case du milieu : ses deux côtés se ferment aussi.",actif:true,
  carte:[".......",".......",".......","mm...mm",".......",".......","......."],unites:[af("legba",1,6),af(null,3,5,{pv:1,fige:true}),ak("yaa",3,1),ak(null,2,1)],ok:enVie(1),perdu:()=>hors(cours.u[1]),sol:[["m",0,3,6],["p",0,3,3],["fin"]]},
 {k:"dan",consigne:"Prends l'autel de l'autre rive pendant ce tour.",indice:"Dan pose son arc-en-ciel droit devant lui, sur 4 cases. Aligne-le avec l'autel : ton soldat y avancera sans rien dépenser.",
  carte:["...ww..","...ww..","...ww..","...ww..","...ww..","...ww..","...ww.."],autels:[[5,3]],unites:[af("dan",0,6),af(null,2,1)],ok:autelsBleus(1),sol:[["m",0,1,3],["p",0,2,3],["m",1,5,3],["fin"]]},
 {k:"heviosso",consigne:"Tano et son soldat se croient à l'abri sur l'autre rive. Vaincs-les en 2 tours.",indice:"La foudre tombe au début de ton prochain tour : 4 dégâts sur la case marquée, 2 juste à côté. Marque la bonne case.",tours:2,
  carte:["...w...","...w...","...w...","...w...","...w...","...w...","...w..."],unites:[af("heviosso",0,4),ak("tano",5,2,{pv:4}),ak(null,6,3,{pv:2})],ok:tousVaincus,sol:[["m",0,2,3],["p",0,5,2],["fin"]]},
 {k:"sakpata",consigne:"Yaa Asantewaa et son soldat sont sur l'autre rive. Vaincs-les en 4 tours.",indice:"La fièvre dure 3 tours et gagne le voisin. Le premier malade perd donc un point de vie de plus que le second : choisis bien.",tours:4,
  carte:["...w...","...w...","...w...","...w...","...w...","...w...","...w..."],unites:[af("sakpata",0,5),ak("yaa",4,2,{pv:3}),ak(null,5,2,{pv:2})],ok:tousVaincus,sol:[["m",0,2,3],["p",0,4,2],["fin"],["fin"],["fin"]]},
 {k:"gu",consigne:"Élimine les quatre soldats pendant ce tour.",indice:"Les Lames frappent les 8 cases autour de Gu, même en diagonale. Va te placer au milieu.",
  unites:[af("gu",1,5),ak(null,2,2,{pv:2}),ak(null,4,2,{pv:2}),ak(null,4,4,{pv:2}),ak(null,3,2,{pv:2})],ok:tousVaincus,sol:[["m",0,3,3],["p",0,null]]},
 {k:"mamiwata",consigne:"Shango a déjà agi. Élimine quand même les trois soldats pendant ce tour.",indice:"Le Miroir copie le pouvoir d'une Légende à 3 cases ou moins, même si elle a déjà agi. Mets-toi au bout de la ligne des soldats.",
  unites:[af("mamiwata",1,5),af("shango",2,5,{fige:true}),ak(null,4,3,{pv:2}),ak(null,5,3,{pv:2}),ak(null,6,3,{pv:2})],ok:tousVaincus,sol:[["m",0,3,3],["p",0,2,5,4,3]]}
].map(e=>Object.assign({id:"e_"+e.k,titre:L[e.k].name},e));
// ---------- survie ----------
const SURVIE={id:"survie",titre:"Survie",carte:["....f......","..h.....f..",".....m.....","...........",".f.......h.","...........","..h........",".....m...f.","..f........"],foyer:[5,4],solidite:10,equipe:true,actif:true,survie:true};
const VAGUE_K=["tano","yaa","sasabonsam","anansi","shango","ogun","oya","seth","sobek","sekhmet","gu","heviosso","sakpata"];
function vague(G){const n=G.turn,bords=[[0,0],[10,8],[10,0],[0,8],[0,4],[10,4],[5,0],[5,8]],vivants=G.units.filter(u=>u.team==="ak"&&!u.oubli).length;
 let nb=Math.min(1+Math.floor(n/2),14-vivants);const leg=n%3===0;
 for(let i=0;i<nb;i++){const b=bords[(n*3+i)%bords.length],p=F.freeNear(b[0]+cours.X0,b[1]+cours.Y0);if(!p)continue;const k=leg&&i===0?VAGUE_K[(Math.floor(n/3)-1)%VAGUE_K.length]:null,u=F.mkUnit("ak",k,p[0],p[1]);
  if(k){u.pv=u.max=Math.min(u.max,5+Math.floor(n/3))}G.units.push(u);F.puff(p[0],p[1],["#d4553a","#f4ecd8"])}
 F.log(`Vague ${n} : ${nb} ennemi${nb>1?"s":""} en approche.`,"ia")}

// ---------- progression ----------
const CLE="fabula-ecole",lire=()=>{try{return JSON.parse(localStorage.getItem(CLE))||{}}catch(e){return{}}};
const ecrire=(id,v=1)=>{const d=lire();if(id==="survie")v=Math.max(d.survie||0,v);d[id]=v;try{localStorage.setItem(CLE,JSON.stringify(d))}catch(e){}};
const vu=()=>{try{localStorage.setItem("fabula-premiere","1")}catch(e){}};

// ---------- lancer une situation ----------
let cours=null,minut=0;const rates={}; // échecs par défi : l'indice s'affiche tout seul au deuxième
function lancer(def,o={}){arreter();vu();
 const c=cours=Object.assign({carte:PLAINE,autels:[],clair:true},def,o,{cible:null});
 const opts={ecole:c,seed:7,taille:"petite",win:c.ferveur||999,maxt:999,off:c.offrandes??(c.equipe?8:0),aiOff:0,ai:[],aiNoBuy:true,diff:c.survie?"normal":c.guide?"facile":c.lecon?"facile":"normal",startN:c.equipe?3:0,sold:c.equipe?2:0,aiStartN:0,aiSold:0};
 if(!c.actif)opts.aiSleep=999;if(c.survie)c.vague=vague;
 c.refaire=!c.guide&&!c.survie;
 if(c.survie){const r=lire().survie||0;c.consigne="Tiens ton Foyer le plus longtemps possible."+(r?` Record : ${r} tour${r>1?"s":""}.`:"")};
 {const p=$("partie");p.classList.add("ecole");p.classList.toggle("guide",!!c.guide);p.classList.remove("neuve");if(!c.guide){void p.offsetWidth;p.classList.add("neuve")}}$("partie").classList.toggle("sansfoyer",!c.foyer);
 F.lancer((c.equipe?c.pk:c.reserve||[]).slice(),opts);
 c.u=F.G.units.slice();minut=setInterval(suivre,90);marques();if(c.guide)etape(0)}
function arreter(){clearInterval(minut);minut=0;cours=null;F.zoomUn();const g=$("guide");if(g)g.hidden=true;document.querySelectorAll("#partie .marque").forEach(e=>e.remove());$("partie").classList.remove("ecole","guide","sansfoyer","neuve")}
function libre(immobile){F.choisir("Partie libre : choisis tes 5 Légendes","Pas de limite de tours et des Offrandes en quantité. Les 3 premières entrent en jeu, les 2 autres attendent au Foyer.",pk=>{arreter();vu();
  cours={id:"libre",titre:"Partie libre",consigne:immobile?"L'adversaire ne bouge pas. Essaie ce que tu veux.":"L'adversaire joue doucement. Fais tomber son Foyer, ou essaie ce que tu veux.",clair:true,refaire:true,rejouer:()=>libre(immobile)};
  $("partie").classList.add("ecole");const o={ecole:cours,win:999,maxt:999,off:80,diff:"facile"};if(immobile)o.aiSleep=9999;F.lancer(pk,o);cours.X0=cours.Y0=0;cours.pk=pk;cours.opts=o})}
function survie(){F.choisir("Survie : choisis tes 5 Légendes","Des vagues d'ennemis attaquent ton Foyer, de plus en plus nombreuses. Les 3 premières Légendes entrent en jeu, les 2 autres attendent au Foyer.",pk=>lancer(SURVIE,{pk}))}
// surveille la partie : étape suivante, réussite ou échec
function suivre(){const c=cours,G=F.G;if(!c||!G||c.fini)return;if(G.opts.ecole!==c){arreter();return}
 if(G.over||F.busy||F.fx)return;
 if(c.guide){const e=c.etapes[c.i];if(e&&e.ok&&G.cur==="af"&&e.ok())etape(c.i+1);return}
 if(!c.ok)return;if(c.ok()){finir(true);return}
 if(c.perdu&&c.perdu()){finir(false,"");return}
 if(G.cur==="af"&&G.turn>(c.tours||1))finir(false,(c.tours||1)>1?`Les ${c.tours} tours sont passés.`:"Le tour est passé.")}
// appelé par le moteur quand la partie s'arrête (Foyer tombé, Ferveur atteinte)
function fin(t,why){if(!cours||cours.fini)return;
 if(cours.survie){const n=F.G.turn-1,r=lire().survie||0;ecrire("survie",n);cours.fini=true;return dialogue(n>r?"Nouveau record !":"Ton Foyer est tombé",`Tu as tenu ${n} tour${n>1?"s":""}. ${n>r?(r?`Ton ancien record était de ${r}.`:""):`Ton record est de ${r}.`}`,[["Rejouer","t-a",()=>lancer(SURVIE,{pk:cours.pk})],["Changer d'équipe","t-k",()=>{arreter();F.vider();survie()}],["Entraînement","t-k",quitter]],n>r)}
 if(cours.id==="libre"){cours.fini=true;return dialogue(t==="af"?"Le Foyer rouge est tombé !":"Ton Foyer est tombé","",[["Rejouer","t-a",()=>refaire()],["Entraînement","t-k",quitter]],t==="af")}
 finir(t==="af",t==="af"?"":why)}
function finir(ok,why){const c=cours;c.fini=true;setTimeout(()=>{if(cours!==c)return;
 if(!ok){const n=rates[c.id]=(rates[c.id]||0)+1,base=why+(why?" ":""),voir=ind=>dialogue("Presque !",base+(ind?"Indice : "+c.indice:"Tu peux recommencer autant de fois que tu veux."),[["Recommencer","t-a",refaire],...(c.indice&&!ind?[["Voir un indice","t-o",()=>voir(true)]]:[]),...(c.lecon?[["Revoir la leçon","t-k",()=>lecon(c.def)]]:[]),["Entraînement","t-k",quitter]]);return voir(n>1&&!!c.indice)}
 ecrire(c.id);F.son("mission");const s=suivant(c);
 dialogue(c.lecon?"Leçon réussie !":"Réussi !",s?"":c.lecon?"Tu connais toutes les bases. Essaie les puzzles, ou lance une vraie partie.":"C'était la dernière de la série.",[...(s?[[s.lecon?"Leçon suivante":"Suivant","t-a",()=>s.lecon?lecon(s.d):exercice(s.d)]]:[]),["Recommencer","t-k",refaire],["Entraînement","t-k",quitter]],true)},ok?700:300)}
function suivant(c){for(const S of [LECONS,PUZZLES,EPREUVES]){const i=S.findIndex(d=>d.id===c.id);if(i>=0)return S[i+1]?{d:S[i+1],lecon:S===LECONS}:null}return null}
function refaire(){const c=cours;if(!c)return;fermer();if(c.id==="libre"){const pk=c.pk,o=c.opts;cours.fini=false;F.lancer(pk,o);return}
 if(c.survie)return lancer(SURVIE,{pk:c.pk});if(c.guide)return lecon(c.def);if(c.lecon)return exo(c.def);exercice(c.def)}
const lecon=d=>lancer(d,{guide:true,lecon:true,def:d,i:-1});
const exo=d=>lancer(d.exo,{id:d.id,titre:"À toi de jouer",lecon:true,def:d});
const exercice=d=>lancer(d,{def:d});
function quitter(){arreter();fermer();F.vider();$("menu").hidden=true;F.show("ecole");rendre()}

// ---------- guide pas à pas ----------
// écran assombri autour de la case ou du bouton à toucher ; le reste ne répond pas
const DOIGT="M7 0h3v1h1v8h1V7h2v1h1V7h2v1h1v1h1v8h-1v2h-1v2H8v-2H7v-1H6v-2H5v-1H4v-1H3v-1H2v-3h2v1h1v1h1V1h1z";
function boite(){let g=$("guide");if(g)return g;g=el("div",{id:"guide",hidden:true});
 for(const k of ["n","s","o","e"])g.append(el("div",{className:"gv gv-"+k}));
 g.append(el("div",{className:"g-cadre"}),el("div",{className:"g-doigt",innerHTML:`<svg viewBox="0 0 20 22" width="40" height="44" shape-rendering="crispEdges" aria-hidden="true"><path d="${DOIGT}" fill="#fff6e0" stroke="#1a110c" stroke-width="1.4"/></svg>`}));
 const b=el("div",{className:"g-bulle"});b.setAttribute("role","status");b.append(el("small",{className:"g-n"}),el("p"),el("div",{className:"g-b"}),el("button",{type:"button",className:"g-q",textContent:"×",ariaLabel:"Quitter la leçon",title:"Quitter la leçon",onclick:quitter}));g.append(b);$("partie").append(g);return g}
function etape(i){const c=cours,g=boite(),e=c.etapes[i];c.i=i;
 if(!e){c.cible=null;g.hidden=true;c.fini=true;F.son("tour");exo(c.def);return}
 if(e.ok&&e.ok()){etape(i+1);return}
 const s=e.sur||e.vue,cs=typeof s==="function"?s():s;c.vise=cs;c.cible=e.sur&&Array.isArray(cs)?[cs[0]+c.X0,cs[1]+c.Y0]:[-1,-1];
 if(Array.isArray(cs))F.panTo(cs[0]+c.X0,cs[1]+c.Y0);
 g.hidden=false;g.classList.toggle("lire",!e.sur);g.querySelector(".g-n").textContent=`${c.titre} · ${i+1}/${c.etapes.length}`;g.querySelector("p").innerHTML=e.t;
 const b=g.querySelector(".g-b");b.replaceChildren();
 if(!e.sur)b.append(el("button",{type:"button",className:"btn2 t-a g-c",textContent:"Continuer",onclick:()=>{F.son("select");etape(cours.i+1)}}));
 placer()}
function rectDe(s){const P=$("partie").getBoundingClientRect();if(Array.isArray(s)){const a=F.ecran(s[0]+cours.X0-.5,s[1]+cours.Y0-.5),b=F.ecran(s[0]+cours.X0+.5,s[1]+cours.Y0+.5);return{x:a[0]-P.left,y:a[1]-P.top,w:b[0]-a[0],h:b[1]-a[1]}}
 const e=document.querySelector(s);if(!e||!e.offsetParent&&getComputedStyle(e).position!=="fixed")return null;/^#(btns|invList)/.test(s)&&e.scrollIntoView({block:"nearest",inline:"nearest"});const r=e.getBoundingClientRect();return r.width?{x:r.left-P.left,y:r.top-P.top,w:r.width,h:r.height}:null}
function placer(){const c=cours,g=$("guide");if(!c||!c.guide||!g||g.hidden)return;const P=$("partie").getBoundingClientRect(),attend=F.busy||F.fx||F.G&&F.G.cur!=="af",r=attend?null:rectDe(c.vise);
 g.classList.toggle("attend",!r);const set=(k,x,y,w,h)=>{const e=g.querySelector(k);e.style.cssText+=`;left:${x}px;top:${y}px;width:${Math.max(0,w)}px;height:${Math.max(0,h)}px`};
 if(!r){set(".gv-n",0,0,P.width,P.height);for(const k of ["s","o","e"])set(".gv-"+k,0,0,0,0);return}
 const x=Math.max(0,r.x-3),y=Math.max(0,r.y-3),X=Math.min(P.width,r.x+r.w+3),Y=Math.min(P.height,r.y+r.h+3);
 set(".gv-n",0,0,P.width,y);set(".gv-s",0,Y,P.width,P.height-Y);set(".gv-o",0,y,x,Y-y);set(".gv-e",X,y,P.width-X,Y-y);set(".g-cadre",x,y,X-x,Y-y);
 const b=g.querySelector(".g-bulle"),bw=b.offsetWidth,bh=b.offsetHeight,m=10,doigt=g.classList.contains("lire")?0:46;
 // la bulle va dessous, sinon dessus, sinon sur le côté le plus large
 let bx=Math.max(8,Math.min(P.width-bw-8,(x+X)/2-bw/2)),by;const d=g.querySelector(".g-doigt");let haut=false;
 if(Y+doigt+m+bh<=P.height-8)by=Y+doigt+m;else if(y-doigt-m-bh>=8){by=y-doigt-m-bh;haut=true}
 else{by=Math.max(8,Math.min(P.height-bh-8,(y+Y)/2-bh/2));bx=P.width-X>x?Math.min(P.width-bw-8,X+m+doigt):Math.max(8,x-bw-m-doigt);haut=y>P.height/2}
 b.style.left=bx+"px";b.style.top=by+"px";
 d.style.left=(x+X)/2-14+"px";d.style.top=(haut?y-44:Y-4)+"px";d.classList.toggle("bas",haut)}
(function boucle(){requestAnimationFrame(boucle);placer();placerMarques()})();
// cases dorées à atteindre
function marques(){for(const m of cours.marques||[]){const e=el("div",{className:"marque"});e._c=m;$("partie").append(e)}}
function placerMarques(){if(!cours||!cours.marques)return;for(const e of document.querySelectorAll("#partie .marque")){const r=rectDe(e._c);if(r)e.style.cssText=`left:${r.x}px;top:${r.y}px;width:${r.w}px;height:${r.h}px`}}

// téléphone tourné : recadrer l'île
addEventListener("resize",()=>{const c=cours;if(c&&c.carte&&c.X0!=null)setTimeout(()=>{if(cours===c)F.cadrer(c)},60)});

// ---------- fenêtres ----------
function fermer(){const d=$("ecoFin");if(d)d.hidden=true}
function dialogue(titre,txt,bts,gagne,lien){let d=$("ecoFin");if(!d){d=el("div",{id:"ecoFin",className:"voile"});$("app").append(d)}
 const box=el("div",{className:"panel2 vbox pre-box"+(gagne?" gagne":"")},el("h2",{textContent:titre}));box.setAttribute("role","dialog");box.setAttribute("aria-label",titre);if(txt)box.append(el("p",{textContent:txt}));
 const b=el("div",{className:"pre-b"});for(const[t,cl,fn]of bts)b.append(el("button",{type:"button",className:"btn2 "+cl,textContent:t,onclick:()=>{F.son("select");fermer();fn()}}));
 if(lien)b.append(el("button",{type:"button",className:"btn2 t-k",textContent:"Entraînement",onclick:quitter}));
 box.append(b);d.replaceChildren(box);d.hidden=false;setTimeout(()=>{const q=b.querySelector("button");q&&q.focus()},40)}
function proposer(){dialogue("Première partie ?",`${LECONS.length} leçons courtes t'apprennent à jouer, geste par geste. Une à deux minutes chacune, et tu peux t'arrêter quand tu veux.`,[["Commencer les leçons","t-a big",()=>lecon(LECONS[0])],["Passer","t-k",vu]])}

// ---------- écran Entraînement ----------
function rendre(){const d=lire(),box=$("ecoListe");box.replaceChildren();
 const serie=(titre,txt,L0,fn,grille)=>{const n=L0.filter(q=>d[q.id]).length;box.append(el("h3",{className:"eco-h"},titre+" ",el("small",{textContent:`${n}/${L0.length}`})),el("p",{className:"eco-p",textContent:txt}));
  const g=el("div",{className:"eco-g "+(grille||"")});const prem=L0.findIndex(q=>!d[q.id]);
  L0.forEach((q,i)=>{const b=el("button",{type:"button",className:"eco-c"+(d[q.id]?" fait":"")+(i===prem?" ici":"")});if(q.k){const p=F.portrait(q.k,48);p.className="ep";b.append(p)}else b.append(el("span",{className:"en",textContent:i+1}));
   b.append(el("span",{className:"et"},el("b",{textContent:(grille==="leg"?"":q.sous?`${i+1}. `:"")+q.titre}),el("small",{textContent:q.sous||(grille==="leg"?L[q.k].pow:q.consigne)})),el("i",{className:"ec",textContent:d[q.id]?"✓":""}));
   if(d[q.id])b.setAttribute("aria-label",q.titre+", réussi");b.onclick=()=>{F.son("select");fn(q)};g.append(b)});box.append(g)};
 serie("Leçons","On te montre chaque geste, puis tu essaies seul.",LECONS,lecon);
 serie("Puzzles","Une situation, un seul tour pour réussir.",PUZZLES,exercice);
 serie("Une épreuve par Légende","Une petite situation pour comprendre chaque pouvoir.",EPREUVES,exercice,"leg");
 box.append(el("h3",{className:"eco-h",textContent:"Jouer librement"}));
 const g=el("div",{className:"eco-g"}),c=(ic,t,s,fn)=>{const b=el("button",{type:"button",className:"eco-c"},el("span",{className:"en",textContent:ic}),el("span",{className:"et"},el("b",{textContent:t}),el("small",{textContent:s})),el("i",{className:"ec"}));b.onclick=()=>{F.son("select");fn()};g.append(b)};
 c("∞","Survie",d.survie?`Ton record : ${d.survie} tour${d.survie>1?"s":""}`:"Tiens ton Foyer contre des vagues d'ennemis",survie);
 c("1","Partie libre, adversaire immobile","Pour essayer les Légendes sans pression",()=>libre(true));
 c("2","Partie libre, adversaire facile","Sans limite de tours, avec beaucoup d'Offrandes",()=>libre(false));box.append(g)}
$("bEcole").addEventListener("click",()=>{F.son("select");vu();F.show("ecole");rendre()});
$("ecoRetour").addEventListener("click",()=>{F.son("select");F.show("titre")});
window.FabulaEcole={fin,refaire,quitter,proposer,lecon,exo,exercice,rendre,lancer,libre,survie,LECONS,PUZZLES,EPREUVES,SURVIE,get cours(){return cours}};
})();
