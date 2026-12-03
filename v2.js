// Fabula v2 : icônes, emblèmes et composants propres à l'univers (braise + récit)
(function(){
const $=id=>document.getElementById(id);
const P={k:"#0d0907","1":"#a8461a","2":"#f08a3c","3":"#ffb26b","4":"#f2d27a","5":"#fff1c4","6":"#f6ebdc","7":"#4a2e1e","8":"#7a5236","9":"#a8743f",
 r:"#c8322b",R:"#e0473c",s:"#7e1d17",w:"#ffffff",g:"#4a4452",G:"#8d8a86",h:"#c9c4bf",c:"#d9c3a0"};
// ---------- moteur : on dessine les remplissages, le contour est ajouté automatiquement ----------
function sprite(size,draw,opts={}){const m=Array.from({length:size},()=>Array(size).fill(null));
 const put=(col,x,y)=>{x=Math.round(x);y=Math.round(y);if(x>=0&&y>=0&&x<size&&y<size)m[y][x]=col};
 const api={put,size,
  rect:(col,x,y,w,h)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++)put(col,x+i,y+j)},
  disc:(col,cx,cy,r)=>{for(let y=0;y<size;y++)for(let x=0;x<size;x++)if((x+.5-cx)**2+(y+.5-cy)**2<=r*r)put(col,x,y)},
  clear:(cx,cy,r)=>{for(let y=0;y<size;y++)for(let x=0;x<size;x++)if((x+.5-cx)**2+(y+.5-cy)**2<=r*r)m[y][x]=null},
  erase:(x,y)=>{if(m[y]&&x>=0&&x<size)m[y][x]=null},
  line:(col,x0,y0,x1,y1)=>{const n=Math.max(Math.abs(x1-x0),Math.abs(y1-y0))||1;for(let t=0;t<=n;t++)put(col,x0+(x1-x0)*t/n,y0+(y1-y0)*t/n)},
  rows:(rows,ox=0,oy=0)=>rows.forEach((r,y)=>[...r].forEach((ch,x)=>{if(ch!=="."&&ch!==" ")put(P[ch]?ch:ch,ox+x,oy+y)}))};
 draw(api);
 // contour automatique (4 voisins), sauf pixels marqués "sans contour"
 const out=m.map(r=>r.slice());
 if(opts.outline!==false)for(let y=0;y<size;y++)for(let x=0;x<size;x++){if(m[y][x])continue;
  if([[1,0],[-1,0],[0,1],[0,-1]].some(([dx,dy])=>m[y+dy]&&m[y+dy][x+dx]&&m[y+dy][x+dx]!=="~"))out[y][x]="k"}
 const c=document.createElement("canvas");c.width=size;c.height=size;const g=c.getContext("2d");
 for(let y=0;y<size;y++)for(let x=0;x<size;x++){const v=out[y][x];if(v&&v!=="~"){g.fillStyle=P[v]||v;g.fillRect(x,y,1,1)}}
 return c}
// petite flamme réutilisable (signature de Fabula)
// flamme pointue : pointe fine en haut, ventre large en bas, légère ondulation, cœur clair
function flame(a,cx,top,h,w){for(let y=0;y<h;y++){const t=(y+.5)/h;const half=(w/2)*Math.sin(Math.PI*Math.pow(t,.72)*.9);const sh=Math.round(Math.sin(t*6.2)*.9*(1-t));
 const lo=Math.round(-half),hi=Math.round(half);for(let x=lo;x<=hi;x++){const e=Math.abs(x)/Math.max(half,.6);
  let col;if(t<.22)col=e>.5?"2":"3";else if(e>.72)col="1";else if(t>.5&&e<.42)col=(t>.62&&e<.22)?"5":"4";else col=e>.45?"2":"3";
  a.put(col,Math.round(cx)+x+sh,top+y)}}}
// ---------- icônes 16 × 16 ----------
const ICONS2={
 "Ferveur":{sens:"Le cœur-flamme : la foi des peuples qui brûle encore et garde les mythes vivants.",d:a=>coeurFlamme(a),old:a=>{
   flame(a,7.5,1,9,7);a.put("5",7,6);a.put("5",8,6);
   a.rect("6",1,10,6,4);a.rect("6",9,10,6,4);a.rect("8",7,10,2,5);a.rect("9",1,13,6,1);a.rect("9",9,13,6,1);
   for(const y of[11,12]){a.rect("c",2,y,4,1);a.rect("c",10,y,4,1)}a.rect("9",2,14,12,1)}},
 "Points de vie":{sens:"Le cœur, avec une braise qui bat à l'intérieur.",d:a=>{
   a.rows(["..RR...RR..","RRRRR.RRRRR","RRRRRRRRRRR","RRRRRRRRRRR",".RRRRRRRRR.","..RRRRRRR..","...RRRRR...","....RRR....",".....R....."],2,3);
   a.rect("w",3,4,2,1);a.put("w",3,5);for(const[x,y]of[[11,6],[10,7],[11,7],[9,8],[10,8],[8,9],[9,9],[7,10]])a.put("r",x,y);
   a.put("4",7,6);a.put("2",6,7);a.put("2",7,7);a.put("2",8,7);a.put("1",7,8)}},
 "Offrandes":{sens:"Remplace « Or » : un bol d'offrandes, présent dans tous les cultes. On y dépose ce qui sert à bâtir et invoquer.",d:a=>{
   a.disc("4",4,5,1.6);a.disc("4",8,3,1.6);a.disc("4",11.5,6,1.6);a.put("5",4,4);a.put("5",8,2);a.put("5",11,5);
   a.rect("9",1,8,14,2);a.rect("8",2,10,12,2);a.rect("8",3,12,10,1);a.rect("7",4,13,8,1);a.rect("4",1,8,14,1);a.rect("1",3,10,10,1)}},
 "Coup":{sens:"Remplace l'épée : trois griffures de braise. Marche pour une hache, une lance ou des griffes.",d:a=>{
   for(let i=0;i<3;i++){const x0=5+i*4,y0=i===1?1:2;for(let t=0;t<11;t++){const x=x0+5-t*.55*1.6,y=y0+t;const col=t<2?"5":t<5?"4":t<8?"2":"1";a.put(col,x,y);a.put(col,x+1,y)}}}},
 "Égide":{sens:"Remplace le bouclier générique : un bouclier rond orné d'un soleil de braise.",d:a=>{
   a.disc("4",8,8,7);a.disc("8",8,8,5.8);a.disc("2",8,8,2.6);a.disc("4",8,8,1.2);
   for(const[x,y]of[[8,3],[8,12],[3,8],[12,8],[5,5],[11,5],[5,11],[11,11]])a.put("3",x,y);a.put("5",5,2);a.put("5",4,3)}},
 "Mythe éveillé":{sens:"Le pouvoir : une étoile de braise qui s'ouvre, comme une légende qui se réveille.",d:a=>{
   const cx=7.5,cy=7.5;for(let k=0;k<8;k++){const ang=k*Math.PI/4,len=k%2?4.5:7;for(let t=0;t<len;t++){a.put(t<2?"5":t<4?"4":"2",cx+Math.cos(ang)*t,cy+Math.sin(ang)*t)}}
   a.disc("5",8,8,2)}},
 "Chemin":{sens:"Le déplacement : des pas laissés dans la cendre chaude.",d:a=>{
   a.rows(["..33..",".3333.",".3333.",".3333.","..22..","..22.."],1,1);a.put("4",3,0);a.put("4",4,0);
   a.rows(["..33..",".3333.",".3333.",".3333.","..22..","..22.."],8,7);a.put("4",10,6);a.put("4",11,6);
   a.put("9",6,10);a.put("9",4,12);a.put("9",2,14)}},
 "Veillée":{sens:"Fin du tour : la lune se lève, la veillée continue jusqu'au tour suivant.",d:a=>{
   a.disc("4",7,8,6.2);a.clear(10.2,6.2,5);a.disc("5",4,7,1.2);a.put("5",13,2);a.put("5",12,3);a.put("5",14,3);a.put("5",13,4);a.put("4",11,11)}},
 "Carte":{sens:"Une carte de parchemin dépliée, avec le chemin du héros.",d:a=>{
   a.rect("6",1,3,14,10);a.rect("c",5,3,1,10);a.rect("c",10,3,1,10);a.rect("9",1,12,14,1);
   for(const[x,y]of[[3,10],[4,9],[6,8],[7,7],[8,7]])a.put("2",x,y);a.put("r",11,5);a.put("r",13,5);a.put("r",12,6);a.put("r",11,7);a.put("r",13,7)}},
 "Masque":{sens:"Remplace le casque : le masque, présent dans les rites et le théâtre de toutes les cultures. Chaque héros est un visage du mythe.",d:a=>{
   a.disc("9",8,7.5,6);a.rect("9",3,8,10,4);a.rect("9",5,12,6,2);a.rect("4",3,3,10,1);a.rect("4",2,4,12,1);
   a.rect("8",3,7,4,1);a.rect("8",9,7,4,1);a.erase(5,8);a.erase(4,8);a.erase(10,8);a.erase(11,8);
   a.rect("2",3,10,2,1);a.rect("2",11,10,2,1);a.rect("1",3,11,2,1);a.rect("1",11,11,2,1);a.rect("7",7,9,2,3);a.rect("8",6,13,4,1)}},
 "Constellation":{sens:"Remplace le temple : les panthéons sont des constellations à débloquer dans le ciel de Fabula.",d:a=>{
   const st=[[2,11],[5,4],[9,7],[13,2],[12,12]];a.line("1",2,11,5,4);a.line("1",5,4,9,7);a.line("1",9,7,13,2);a.line("1",9,7,12,12);
   for(const[x,y]of st){a.put("5",x,y);a.put("4",x+1,y);a.put("4",x-1,y);a.put("4",x,y+1);a.put("4",x,y-1)}}},
 "Réglages":{sens:"Les options : une roue dentée forgée.",d:a=>{
   a.disc("8",8,8,5);for(let k=0;k<8;k++){const ang=k*Math.PI/4;a.disc("8",8+Math.cos(ang)*5.6,8+Math.sin(ang)*5.6,1.3)}
   a.disc("9",7,7,3.2);a.clear(8,8,1.8);a.put("4",5,4);a.put("4",4,5)}},
 "Conte":{sens:"Le livre des légendes, avec son marque-page de braise.",d:a=>{
   a.rect("6",1,3,6,10);a.rect("6",9,3,6,10);a.rect("8",7,2,2,12);for(const y of[5,7,9]){a.rect("c",2,y,4,1);a.rect("c",10,y,4,1)}
   a.rect("2",12,1,2,5);a.put("1",12,6);a.put("1",13,6);a.put("3",12,1)}},
 "Vision":{sens:"Le regard qui perce le brouillard : un œil à l'iris de braise.",d:a=>{
   a.rows(["....666666....","..6666666666..",".666666666666.","66666666666666",".666666666666.","..6666666666..","....666666...."],1,4);
   a.disc("2",8,7.5,2.6);a.disc("7",8,7.5,1.1);a.put("5",7,6)}},
 "Autel":{sens:"L'autel sacré où brûle la Ferveur : le tenir rapporte des points de victoire.",d:a=>{
   flame(a,7.5,0,7,5);a.rect("9",3,7,10,2);a.rect("8",4,9,8,4);a.rect("c",3,7,10,1);a.rect("7",6,10,4,2);a.rect("9",2,13,12,2)}},
 "Foyer":{sens:"Remplace la case : un foyer avec sa fumée. Universel, chaque peuple a ses maisons.",d:a=>{
   a.rows([".......2.......","......222......",".....22222.....","....2222222....","...222222222...","..22222222222..",".1111111111111."],0,3);
   a.rect("6",3,10,9,5);a.rect("7",6,11,3,4);a.put("4",10,11);a.put("G",12,0);a.put("G",11,1);a.put("h",12,2)}}
};
// médaillon de braise autour d'une icône
function medal(ic){const S=24,c=document.createElement("canvas");c.width=S;c.height=S;const g=c.getContext("2d");
 const px=(col,x,y)=>{g.fillStyle=col;g.fillRect(x,y,1,1)};
 for(let y=0;y<S;y++)for(let x=0;x<S;x++){const d=Math.hypot(x+.5-12,y+.5-12);if(d<=11.5){px(d>10.5?P.k:d>9.5?(y<12?P["4"]:P["1"]):d>8.6?P.k:P["7"],x,y)}}
 g.drawImage(ic,4,4);return c}
// ---------- emblèmes et icônes d'appli ----------
function appIcon(kind,S=32){const c=document.createElement("canvas");c.width=S;c.height=S;const g=c.getContext("2d");g.imageSmoothingEnabled=false;
 const px=(col,x,y,w=1,h=1)=>{g.fillStyle=col;g.fillRect(x,y,w,h)};const k=S/32;
 // fond : tuile charbon arrondie avec lueur de braise
 for(let y=0;y<S;y++)for(let x=0;x<S;x++){const cx=Math.min(x,S-1-x),cy=Math.min(y,S-1-y);if(cx+cy<3*k)continue;const d=Math.hypot(x-S/2,y-S*.8)/S;
  px(cx<1||cy<1||cx+cy<4*k?P.k:d<.16?"#3a1d10":d<.3?"#2a1710":"#1a1412",x,y)}
 if(kind==="livreHD"){const sp=S>=32?sprite(32,a=>{flame(a,15.5,1,17,11);book(a,2,18,28,8);a.put("5",6,4);a.put("4",26,6);a.put("4",24,3)}):sprite(16,livreOuvert);g.drawImage(sp,0,0,sp.width,sp.height,0,0,S,S)}
 else if(kind==="coeurHD"){const sp=S>=32?sprite(16,coeurFlamme):sprite(16,coeurFlamme);g.drawImage(sp,0,0,sp.width,sp.height,0,0,S,S)}
 else if(kind==="livre"){const em=sprite(16,ICONS2.Ferveur.d);g.drawImage(em,0,0,16,16,S*.0625,S*.06,S*.875,S*.875)}
 else if(kind==="F"){// F en or (2 px par pixel de lettre) et flamme sur la barre du haut
  const L=["######","######","##....","#####.","#####.","##....","##....","##...."];const sc=2*k,ox=10*k,oy=12*k;
  L.forEach((r,y)=>[...r].forEach((v,x)=>{if(v==="#")px(P.k,ox+x*sc+k,oy+y*sc+k,sc+k,sc+k)}));
  L.forEach((r,y)=>[...r].forEach((v,x)=>{if(v==="#")px(P.k,ox+x*sc-k,oy+y*sc-k,sc+2*k,sc+2*k)}));
  L.forEach((r,y)=>[...r].forEach((v,x)=>{if(v==="#")px(y<1?P["5"]:y<3?P["4"]:y<5?P["3"]:P["2"],ox+x*sc,oy+y*sc,sc,sc)}));
  const f=sprite(10,a=>flame(a,4.5,0,9,5));g.drawImage(f,ox+6*k,oy-9*k,10*k,10*k)}
 else if(kind==="etoiles"){g.strokeStyle=P["2"];g.lineWidth=Math.max(1,k);g.beginPath();g.moveTo(10.5*k,25.5*k);g.lineTo(10.5*k,7.5*k);g.lineTo(23.5*k,7.5*k);g.moveTo(10.5*k,16.5*k);g.lineTo(19.5*k,16.5*k);g.stroke();
  for(const[x,y]of[[10,25],[10,7],[23,7],[10,16],[19,16]]){px(P.k,(x-2)*k,(y-1)*k,5*k,3*k);px(P.k,(x-1)*k,(y-2)*k,3*k,5*k);px(P["4"],(x-1)*k,y*k,3*k,k);px(P["4"],x*k,(y-1)*k,k,3*k);px(P["5"],x*k,y*k,k,k)}
  for(let i=0;i<9;i++){const x=Math.floor(((i*37)%26)+3),y=Math.floor(((i*53)%24)+4);px("#f6ebdc55",x*k,y*k,k,k)}}
 return c}
// ---------- rendu des icônes ----------
const box=$("icons2");if(box){for(const n in ICONS2){const ic=sprite(16,ICONS2[n].d);const el=document.createElement("div");el.className="ic2";
  const a=document.createElement("canvas");a.width=16;a.height=16;a.getContext("2d").drawImage(ic,0,0);
  const m=medal(ic);el.appendChild(a);el.appendChild(m);
  const t=document.createElement("b");t.textContent=n;el.appendChild(t);const s=document.createElement("span");s.textContent=ICONS2[n].sens;el.appendChild(s);box.appendChild(el)}}
const ab=$("appicons");if(ab){for(const[kind,n,txt]of[["livreHD","Livre ardent · recommandé","Dessiné directement en 32 pixels : le livre ouvert et sa flamme, ton symbole de la Ferveur. L'icône du jeu et sa ressource racontent la même chose : Fabula, ce sont des récits qui brûlent encore."],["coeurHD","Cœur ardent","Le cœur-flamme dessiné à la main. Plus chaleureux et plus émotionnel, mais il dit « passion » plus que « récit »."],["livre","Ancienne version","Le premier livre, agrandi depuis 16 pixels : on voit la différence avec la version dessinée en grand."],["F","Le F de braise","L'initiale en or, une flamme qui s'échappe de sa barre du haut."],["etoiles","Le F constellation","Un F tracé par des étoiles, comme les panthéons dans le ciel."]]){
  const el=document.createElement("div");el.className="app";const big=appIcon(kind,32);big.className="a64";const mid=appIcon(kind,32);mid.className="a32";const fav=appIcon(kind,16);fav.className="a16";
  el.append(big,mid,fav);const b=document.createElement("b");b.textContent=n;const s=document.createElement("span");s.textContent=txt;el.append(b,s);ab.appendChild(el)}}
// emblème à côté du logo
const emb=$("emblem");if(emb){const e=sprite(16,ICONS2.Ferveur.d);emb.width=16;emb.height=16;emb.getContext("2d").drawImage(e,0,0)}
// ---------- composants v2 : images 9-slice ----------
const R=document.documentElement.style;
function img(w,h,draw){const c=document.createElement("canvas");c.width=w;c.height=h;const g=c.getContext("2d");draw((col,x,y,ww=1,hh=1)=>{g.fillStyle=P[col]||col;g.fillRect(x,y,ww,hh)});return `url(${c.toDataURL()})`}
// bouton « tablette » : bouts biseautés, gravure intérieure, braise au pied
function tablet(base,light,dark,line,state){return img(16,12,px=>{
 const rowW=y=>y===0||y===11?10:y===1||y===10?12:14;
 for(let y=0;y<12;y++){const w=rowW(y),x0=(16-w)/2;px("k",x0,y,w,1)}
 for(let y=1;y<11;y++){const w=rowW(y)-2,x0=(16-w)/2;let col=base;if(state!=="p"){if(y<=2)col=light;if(y>=8)col=dark}else{if(y<=3)col=dark}px(col,x0,y,w,1)}
 if(state!=="p"){px(line,4,3,8,1);px(line,4,8,8,1)}else{px(line,4,4,8,1);px(line,4,9,8,1)}})}
const T2={a:["2","3","1","4"],o:["4","5","9","6"],k:["7","8","k","9"]};
for(const[k,[b,l,d,ln]]of Object.entries(T2)){R.setProperty("--t2-"+k,tablet(b,l,d,ln));R.setProperty("--t2-"+k+"-h",tablet(l,"5",b,ln));R.setProperty("--t2-"+k+"-p",tablet(b,l,d,ln,"p"))}
// panneau « page brûlée » : bord supérieur calciné avec braises
R.setProperty("--p2",img(24,24,px=>{
 px("k",0,2,24,20);px("k",2,0,20,24);px("k",1,1,22,22);
 px("#2a201b",2,2,20,20);px("#45362c",2,3,20,1);
 const burnt=[0,1,0,2,1,0,1,2,0,1,0,0,2,1,0,1,2,0,1,0];for(let i=0;i<20;i++){const h=burnt[i];if(h){px("k",2+i,2,1,h)}if(h===2)px(i%2?"2":"1",2+i,4,1,1)}
 px("4",3,3);px("2",20,4);px("1",12,4);px("#3a2d25",2,21,20,1);
 // coins : petites volutes de flamme
 for(const[x,y,f]of[[0,0,1],[20,0,-1]]){px("2",x+(f>0?1:2),y+1,1,1);px("4",x+(f>0?2:1),y,1,1)}}));
// bannière « flamme » : extrémités en langues de feu
R.setProperty("--ban2",img(32,14,px=>{
 px("k",8,0,16,1);px("k",8,13,16,1);px("1",8,1,16,12);px("2",8,2,16,9);px("3",8,2,16,1);px("1",8,10,16,1);
 const tong=(x0,dir)=>{const sh=[[0,6],[1,4],[2,3],[3,2],[4,2],[5,1],[6,1],[7,0]];for(const[i,o]of sh){const x=dir>0?x0+i:x0-i;px("k",x,o,1,14-o*2);if(14-o*2>2){px(i<3?"2":"1",x,o+1,1,12-o*2)}if(i===2||i===5){px("k",x,6,1,2)}}};
 tong(7,-1);tong(24,1)}));
// ---------- composants v2 : construction ----------
const bt=$("btn2row");if(bt){for(const[k,txt,ic]of[["a","Mythe éveillé","Mythe éveillé"],["o","Coup","Coup"],["k","Veillée","Veillée"]]){const b=document.createElement("button");b.type="button";b.className="btn2 t-"+k;
 const c=sprite(16,ICONS2[ic].d);c.className="bi";b.appendChild(c);const s=document.createElement("span");s.textContent=txt;b.appendChild(s);
 if(k==="a"){const e=document.createElement("i");e.className="embers";e.innerHTML="<em></em><em></em><em></em><em></em>";b.appendChild(e)}bt.appendChild(b)}}
const fb=$("fbar2");if(fb){const on=sprite(10,a=>flame(a,4.5,0,9,6)),off=sprite(10,a=>{for(let y=0;y<9;y++){const h=Math.round(3*Math.sin(Math.min(1,y/9*1.15)*Math.PI*.62));for(let x=-h;x<=h;x++)a.put("#3a2d25",4.5+x,y)}});
 for(let i=0;i<10;i++){const c=document.createElement("canvas");c.width=10;c.height=10;c.getContext("2d").drawImage(i<4?on:off,0,0);fb.appendChild(c)}}
const pl=$("pills2");if(pl){for(const[n,v]of[["Ferveur","4/10"],["Offrandes","12"],["Points de vie","3"]]){const s=document.createElement("span");s.className="pill2";const c=medal(sprite(16,ICONS2[n].d));s.appendChild(c);s.appendChild(document.createTextNode(v));pl.appendChild(s)}}
// ---------- formes réutilisables (toutes tailles) ----------
function heart(a,cx,cy,sx,sy,mode){const S=a.size;for(let y=0;y<S;y++)for(let x=0;x<S;x++){const nx=(x+.5-cx)/sx,ny=-(y+.5-cy)/sy;
  if(Math.pow(nx*nx+ny*ny-1,3)-nx*nx*ny*ny*ny<=0){let col;
   if(mode==="rouge"){col=ny>.35?"R":ny>-.4?"r":"s";}else{col=ny>.45?"3":ny>-.25?"2":"1"}
   const d=Math.hypot(nx,ny+.15);if(mode!=="rouge"){if(d<.3)col="4";if(d<.14)col="5"}
   a.put(col,x,y)}}}
function book(a,ox,oy,W,H){const half=Math.floor(W/2);for(let i=0;i<half;i++){const top=oy+Math.round((half-1-i)*.3*-1+(half-1)*.3);
  for(let y=top;y<=top+H;y++){const r=y-top;const col=r===0?"5":r===H?"9":(r%2===0&&i>1&&i<half-2)?"c":"6";a.put(col,ox+i,y);a.put(col,ox+W-1-i,y)}}
 const sp=oy+Math.round((half-1)*.3);a.rect("8",ox+half-1,sp,2,H+2)}
function coeurFlamme(a){a.rows(["...3........3...","...33......33...","..233..33..332..",".2333..33..3332.",".23333.33.33332.","2233344334433322","2233444554443322","1223445555443221",".12234555543221.","..122345543221..","...1223443221...","....12233221....",".....122221.....","......1221......",".......11.......","................"])}
function livreOuvert(a){flame(a,7.5,0,8,5);
 for(let x=0;x<7;x++){const top=Math.round(9+(6-x)*-.34+2),bot=top+4;for(let y=top;y<=bot;y++){a.put(y===top?"5":(y-top)%2===0&&x>0&&x<6?"c":"6",1+x,y);a.put(y===top?"5":(y-top)%2===0&&x>0&&x<6?"c":"6",14-x,y)}}
 a.rect("8",7,10,2,6)}
// ---------- Ferveur : 4 symboles plus lisibles ----------
const FERV={
 "Bulle ardente":{sens:"Une bulle de parole qui brûle : le récit est vivant. On lit tout de suite « parole » + « feu ».",d:a=>{
   a.rect("6",1,1,14,10);for(const[x,y]of[[1,1],[14,1],[1,10],[14,10]])a.erase(x,y);
   a.put("6",3,11);a.put("6",4,11);a.put("6",3,12);a.put("6",2,13);flame(a,7.5,2,8,7)}},
 "Livre ouvert":{sens:"Deux pages bien inclinées, une flamme au-dessus. Pourrait servir pour le Conte ou les légendes.",d:a=>{
   livreOuvert(a);return;
   for(let x=0;x<7;x++){const top=Math.round(9+(6-x)*-.34+2),bot=top+4;for(let y=top;y<=bot;y++){a.put(y===top?"5":(y-top)%2===0&&x>0&&x<6?"c":"6",1+x,y);a.put(y===top?"5":(y-top)%2===0&&x>0&&x<6?"c":"6",14-x,y)}}
   a.rect("8",7,10,2,6)}},
 "Flamme sacrée":{sens:"Une flamme dans un cercle d'or, comme un feu sacré qu'on entretient. Simple et très lisible en petit.",d:a=>{
   a.disc("4",8,8,7.4);a.clear(8,8,5.9);flame(a,7.5,2,12,7)}},
 "Cœur ardent (1re version)":{sens:"La première version, gardée pour comparer.",d:a=>{
   a.rows(["..222...222..","2222222222222","2222222222222",".22222222222.","..222222222..","...2222222...","....22222....",".....222.....","......2......"],1,6);
   a.rect("3",3,7,2,1);a.put("3",3,8);flame(a,4,0,7,4);flame(a,8,0,6,3);flame(a,12,1,6,4)}},
 "Cœur-flamme":{reco:"choix définitif",sens:"Dessiné pixel par pixel : un cœur de braise au centre doré, dont le haut se change en trois langues de feu. Appliqué partout dans la bible.",d:a=>{
   coeurFlamme(a)}},
 "Cœur dans la flamme":{sens:"Nouveau : un petit cœur rouge porté au creux d'une grande flamme. La foi qu'on garde au chaud.",d:a=>{
   flame(a,7.5,0,16,14);heart(a,8,11,3.2,2.8,"rouge");a.put("w",6,10)}}};
const fv=$("ferv");if(fv){for(const n in FERV){const ic=sprite(16,FERV[n].d);const el=document.createElement("div");el.className="fv";
  const big=document.createElement("canvas");big.width=16;big.height=16;big.getContext("2d").drawImage(ic,0,0);big.className="fbig";
  const m=medal(ic);m.className="fmed";
  const pill=document.createElement("span");pill.className="pill2";const pm=medal(ic);pill.appendChild(pm);pill.appendChild(document.createTextNode("Ferveur 4/10"));
  const real=document.createElement("canvas");real.width=16;real.height=16;real.getContext("2d").drawImage(ic,0,0);real.className="freal";
  const t=document.createElement("b");t.textContent=n+(FERV[n].reco?" · "+FERV[n].reco:"");
  const s=document.createElement("span");s.className="fs";s.textContent=FERV[n].sens;
  const sizes=document.createElement("div");sizes.className="fsizes";sizes.append(big,m,real);
  el.append(t,sizes,pill,s);fv.appendChild(el)}}
window.FABULA_ICONS2=ICONS2;window.FABULA_SPRITE=sprite;
})();
