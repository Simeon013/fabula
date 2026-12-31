/* Fabula — grands effets des Vodun : pouvoirs (une couche derrière les personnages, une devant) et ce qui reste au sol (portes, ponts, marques d'orage).
   Images tirées des maquettes validées : img/effets, voir tools/pantins/effets_jeu.py. Deux pixels d'image par pixel de carte. */
(function(){"use strict";
const IM={};for(const n of ["belier_calme","belier_rugit","porte","porte_petite","gubasa","miroir","miroir_verre","soleil","lune","dan_tete","oshe","machette","machette_feu","abebe","tabouret","fromager","aile","aile_loin"]){const i=new Image();i.src=`img/effets/${n}.png`;IM[n]=i}
// les guerriers d'or de Yaa Asantewaa : la marche des soldats du jeu, changée en lumière
let ARMEE=null;{const i=new Image();i.onload=()=>{const k=document.createElement("canvas");k.width=i.width;k.height=i.height;const g=k.getContext("2d");g.drawImage(i,0,0);const d=g.getImageData(0,0,k.width,k.height),p=d.data;for(let q=0;q<p.length;q+=4){const l=(p[q]*.4+p[q+1]*.4+p[q+2]*.2)/255;p[q]=min(255,96+230*l);p[q+1]=min(250,34+270*l);p[q+2]=16+190*l*l}g.putImageData(d,0,0);ARMEE=k};i.src="img/soldat_ak_anim.png"}
const lis=(a,b,t)=>{const k=Math.min(1,Math.max(0,(t-a)/(b-a)));return k*k*(3-2*k)},{sin,cos,PI,abs,max,min,floor,round,hypot,sqrt}=Math;
const OR="255,214,100",BL="255,252,228",BRAISE="255,132,40",TERRE="196,66,40",EAU="44,122,192",CLAIR="112,204,236",ECUME="232,250,255",ARG="190,206,248",ARC=["#e8413c","#f08a2c","#f6d23c","#4fb84a","#3a86e0","#8a52c8"];
let c,E; // toile et contexte du moment
const alea=n=>{const x=sin(n*127.1+3.7)*43758.5453;return x-floor(x)},px=v=>round(v*2)/2;
const carre=(x,y,k,col,al=1)=>{if(al<=0)return;c.globalAlpha=min(1,al);c.fillStyle=col;c.fillRect(px(x),px(y),k,k);c.globalAlpha=1};
const nuit=(k,col)=>{if(k<=0)return;c.fillStyle=`rgba(${col},${k})`;c.fillRect(-9,-9,E.W+99,E.H+99)};
function img(n,x,y,o={}){const i=IM[n];if(!i.complete||!i.width||o.al===0)return;const e=(o.e||1)*.5;c.save();c.imageSmoothingEnabled=false;c.globalAlpha=o.al==null?1:o.al;c.translate(px(x),px(y));if(o.ang)c.rotate(o.ang);if(o.mir)c.scale(-1,1);
 const h=i.height*(o.vis==null?1:o.vis),y0=o.bas?-h*e:-i.height*e/2,sx=o.sx||0,sw=o.sw||i.width;if(h>0)c.drawImage(i,sx,0,sw,h,-sw*e/2,y0,sw*e,h*e);c.restore()}
const ell=(x,y,rx,ry,col,al,w)=>{if(al<=0||rx<=0)return;c.beginPath();c.ellipse(x,y,rx,ry,0,0,7);if(w){c.strokeStyle=`rgba(${col},${al})`;c.lineWidth=w;c.stroke()}else{c.fillStyle=`rgba(${col},${al})`;c.fill()}};
const halo=(x,y,r,col,al)=>{for(let i=4;i>0;i--)ell(x,y,r*i/4,r*i/4,col,al*.3)}; // lumière en paliers nets
const rayons=(x,y,n,rot,L,col,al)=>{if(al<=0)return;if(E.reduce)rot=0;for(let i=0;i<n;i++){const a=rot+i*2*PI/n,w=.07+.08*(i%3)/2,g=c.createRadialGradient(x,y,4,x,y,L);g.addColorStop(0,`rgba(${col},${al})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.beginPath();c.moveTo(x,y);c.lineTo(x+cos(a-w)*L,y+sin(a-w)*L);c.lineTo(x+cos(a+w)*L,y+sin(a+w)*L);c.fill()}};
const flash=(d,col,al)=>{if(d>0&&!E.reduce)nuit(al*d,col)};
const cercle=(x,y,rx,ry,t,col,k)=>{if(k<=0)return;ell(x,y,rx,ry,col,.13*k);ell(x,y,rx,ry,col,.9*k,1.5);ell(x,y,rx*.8,ry*.8,col,.75*k,1);for(let i=0;i<10;i++){const a=t+i*PI/5;c.strokeStyle=`rgba(${col},${.8*k})`;c.lineWidth=1.5;c.beginPath();c.moveTo(x+cos(a)*rx*.82,y+sin(a)*ry*.82);c.lineTo(x+cos(a)*rx*.98,y+sin(a)*ry*.98);c.stroke()}};
function foudre(x0,y0,x1,y1,g,l,al=1,C=[BRAISE,OR,BL]){const p=[[x0,y0]],n=8;for(let i=1;i<n;i++)p.push([x0+(x1-x0)*i/n+(alea(g+i)-.5)*18,y0+(y1-y0)*i/n]);p.push([x1,y1]);c.lineJoin="miter";const tr=(q,w,col,a)=>{c.strokeStyle=`rgba(${col},${a})`;c.lineWidth=w;c.beginPath();q.forEach((z,i)=>i?c.lineTo(...z):c.moveTo(...z));c.stroke()};
 const br=[2,4,5].map(i=>{const a=p[i],s=alea(g+i*7)<.5?-1:1;return[a,[a[0]+s*(7+alea(g+i)*10),a[1]+10],[a[0]+s*(13+alea(g+i)*17),a[1]+23]]});tr(p,l*4,C[1],.22*al);tr(p,l*2,C[0],al);tr(p,l*1.4,C[1],al);for(const b of br)tr(b,l*.7,C[1],al);tr(p,l*.7,C[2],al)}
const onde=(x,y,z,R,col,w=3)=>{if(z>0&&z<1)ell(x,y,8+R*z,(8+R*z)*.4,col,1-z,w)};
const touche=(v,n,cols,k)=>{E.hitMark(v,E.t,n);if(v.k)v.pose="touche";E.burst(v.x*E.T+16,v.y*E.T+14,cols,k||22)};
const pied=(x,y)=>[x*E.T+16+E.ox,y*E.T+27+E.oy];
// ---------- sol : ce qui reste sur la carte ----------
function marque(x,y,k,al,t){ell(x,y,17*k,7.5*k,BRAISE,.32*al);ell(x,y,17*k,7.5*k,OR,al,1.5);ell(x,y,12.5*k,5.3*k,OR,.9*al,1);c.fillStyle=`rgba(${BL},${al})`;c.fillRect(px(x-.75),px(y-4*k),1.5,8*k);for(const s of [-1,1]){c.beginPath();c.moveTo(x+s*1.5,y-1);c.lineTo(x+s*7*k,y-3.6*k);c.lineTo(x+s*7*k,y+1.8*k);c.lineTo(x+s*1.5,y+.6);c.fill()}}
// un pont : l'arc-en-ciel couché en travers des cases, bombé s'il va de gauche à droite
function arc(x0,y0,x1,y1,b,k,al,ep,corps){const n=40,h=abs(x1-x0)>=abs(y1-y0),pt=u=>[x0+(x1-x0)*u+(h?0:b*.35*4*u*(1-u)),y0+(y1-y0)*u-(h?b*4*u*(1-u):0)],P=[];for(let i=0;i<=n*k;i++)P.push(pt(i/n));if(P.length<2)return pt(0);
 const nr=P.map((p,i)=>{const a=P[max(0,i-1)],d=P[min(P.length-1,i+1)],L=hypot(d[0]-a[0],d[1]-a[1])||1;return[(d[1]-a[1])/L*(x1>=x0?1:-1),-(d[0]-a[0])/L*(x1>=x0?1:-1)]}),tr=(o,w,col)=>{c.strokeStyle=col;c.lineWidth=w;c.beginPath();P.forEach((p,i)=>{const x=p[0]+nr[i][0]*o,y=p[1]+nr[i][1]*o;i?c.lineTo(x,y):c.moveTo(x,y)});c.stroke()};
 c.save();c.globalAlpha=al;c.lineJoin="round";tr(0,ep+3,corps?"#10102a":"rgba(255,255,255,.9)");const e=ep/6;
 if(corps){tr(0,ep,"#3a62b8");tr(-ep*.36,ep*.28,"#e2be78");for(let i=0;i<6;i++)tr(ep*(.12+i*.075),ep*.09,ARC[5-i]);c.setLineDash([1,3]);tr(-ep*.36,ep*.28,"rgba(120,84,52,.8)");tr(-ep*.05,ep*.3,"rgba(16,20,66,.55)");c.setLineDash([])}
 else for(let i=0;i<6;i++)tr(ep/2-e*(i+.5),e+.4,ARC[i]);c.restore();return pt(k)}
function sol(q){E=q;c=q.ctx;const{G,t,T}=q;
 const gr={};for(const p of G.ponts||[])(gr[p.n]=gr[p.n]||[]).push(p);
 for(const k in gr){const L=gr[k].sort((a,b)=>a.i-b.i),a=L[0],b=L[L.length-1];if(!L.some(p=>q.vu(p.x,p.y)))continue;const[ax,ay]=pied(a.x,a.y),[bx,by]=pied(b.x,b.y),h=!!a.dx,al=min(...L.map(p=>p.t))<=1?.62+.18*sin(t/260):.95,m=L.length>2?5:2;
  c.save();c.globalAlpha=.3;c.fillStyle="#0a1230";for(const p of L)c.fillRect(p.x*T+E.ox+(h?0:7),p.y*T+E.oy+(h?20:0),h?32:18,h?10:32);c.restore();
  arc(ax-(h?16*a.dx:0),ay-9-(h?0:16*a.dy),bx+(h?16*a.dx:0),by-9+(h?0:16*a.dy),h?m:0,1,al,17);
  if(!E.reduce)for(let i=0;i<5;i++){const u=(i*.21+t/2600)%1,p=L[min(L.length-1,floor(u*L.length))],[x,y]=pied(p.x,p.y);carre(x+(alea(i)-.5)*22,y-16-(t/40+i*17)%14,1.5,i%2?"#fff":ARC[i],.8)}}
 for(const o of G.orages||[]){const[x,y]=pied(o.x,o.y),p=.7+.3*sin(t/170);for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++)if(dx||dy){const X=(o.x+dx)*T+E.ox,Y=(o.y+dy)*T+E.oy;c.fillStyle=`rgba(${BRAISE},${.07+.05*p})`;c.fillRect(X+2,Y+2,T-4,T-4)}marque(x,y-9,1,p,t);if(!E.reduce&&floor(t/90)%9===0)foudre(x+(alea(floor(t/90))-.5)*26,y-34,x+(alea(floor(t/90)+3)-.5)*20,y-9,floor(t/90),.7,.8)}
 for(const p of [...(G.portes||[])].sort((a,b)=>a.y-b.y)){if(!q.vu(p.x,p.y))continue;const[x,y]=pied(p.x,p.y),a=q.allie(p.team);ell(x,y,13,4.5,"20,10,8",.35);ell(x,y,14,5,a?"90,160,235":"226,84,58",.8,1.5);img("porte_petite",x,y+1,{bas:1,al:p.t<=1?.72+.1*sin(t/240):1});halo(x,y-15,7,OR,.16+.08*sin(t/260+p.x+p.y))}
 for(const u of G.units)if(u.k==="mawulisa"&&!u.oubli&&!u.hide&&u.soleil&&q.vu(u.x,u.y)&&!(q.fx&&q.fx.u===u)){const[x,y]=pied(u.px,u.py);halo(x+(u.face<0?-1:1)*17,y-27,8,OR,.28)}}
// foudre du Jugement, un tour après la marque
function orage(q){E=q;c=q.ctx;const L=q.orfx;for(let i=L.length-1;i>=0;i--){const o=L[i],s=(q.t-o.t0)/1000;if(s>1.75){L.splice(i,1);continue}if(s<0)continue;const[x,y]=pied(o.x,o.y),n=lis(0,.25,s)*(1-lis(1.2,1.7,s));nuit(.55*n,"14,16,40");
  belier(x-14,y-34,lis(.05,.35,s)*(1-lis(1.15,1.6,s)),1,s>.3,s,1);marque(x,y-9,1,1-lis(.9,1.1,s),q.t);
  for(const[t0,d,l,g]of[[.45,0,5,3],[.6,-4,7,8],[.78,5,4.5,5]]){const z=(s-t0)/.15;if(z>=0&&z<1){foudre(x+d*6,E.oy-20>y-200?y-190:E.oy-20,x,y-8,g+floor(s*30),l*(1-z*.6),1);flash(1-z,BL,.22)}}
  if(!o.h&&s>.45){o.h=1;for(const[w,n]of o.vs){q.hitMark(w,q.t,n);if(w.k&&!w.pose){w.pose="touche";setTimeout(()=>{if(w.pose==="touche")w.pose=null},600)}}q.burst(o.x*q.T+16,o.y*q.T+18,["#fffce4","#ffd664","#f09628","#46342c"],44)}onde(x,y-8,(s-.45)/.8,54,BL);onde(x,y-8,(s-.62)/.8,54,OR);q.shake(s>.45&&s<.95)}}
function belier(x,y,k,d,rugit,s,seul){if(k<=0)return;const T0=x-d*54+d*60.5,h=rugit?-119.5+49.75:-119.5+46.75;img(rugit?"belier_rugit":"belier_calme",T0,y+h+(1-k)*-14,{al:k,mir:d<0});for(let i=0;i<16;i++){const a=x+d*(-22+i*3.6),b=y-(i>9?22:40)+sin(i*2.1)*4;ell(a,b,7+3*alea(i),4.5+2*alea(i+4),["28,30,62","44,48,90","66,72,124"][i%3],k)}}
// ---------- pouvoirs ----------
const ROUGE=["200,24,40","255,96,84","255,250,240"],SANG="226,40,48";
const fx={
// Shango : l'orage s'ouvre au-dessus de lui, sa double hache le boit, puis elle vole sur la ligne et la foudre tombe case après case
shango:{d:3000,axe:[-5.5,-50],t0:1.72,pas:.17,
 fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.75,3.15,s)),d=u.face<0?-1:1,ax=x+d*this.axe[0],ay=y+this.axe[1],L=f.ts;nuit(.66*n,"14,8,30");
  const o=lis(.05,.7,s)*(1-lis(2.6,3.05,s)),cy=y-118;if(o>0){const g=!E.reduce&&floor(s*16)%4===0?1:0;rayons(x,cy,12,s*.25,175,SANG,.3*o);for(let r=0;r<3;r++)for(let i=0;i<17;i++){const a=alea(i+r*31)*6.28+s*(.25+.1*r)*(i%2?1:-1),R=(20+46*alea(i+r*9))*o;ell(x+cos(a)*R*1.25,cy+sin(a)*R*.3+r*3,13-r*2+5*alea(i),7-r+2*alea(i+3),g&&r===2?"142,84,122":["22,16,40","42,30,64","74,54,92"][r],.9*o)}}
  cercle(x,y,34*lis(.1,.6,s),13*lis(.1,.6,s),-s*1.8,SANG,n);
  const c1=lis(.5,1.1,s)*(1-lis(1.6,1.75,s));if(c1>0){rayons(ax,ay,10,s*1.2,80,"255,196,150",.5*c1);halo(ax,ay,30,SANG,.7*c1)}
  for(let i=0;i<L.length;i++){const[X,Y]=pied(...L[i]),z=s-this.t0-i*this.pas,k=lis(0,.06,z)*(1-lis(.75,1.1,z));if(k>0){halo(X,Y-6,22,SANG,.6*k);for(let j=0;j<7;j++){let a=j*.9+alea(i*7+j),p=X,q=Y-5;c.strokeStyle=`rgba(${j%2?"255,226,190":"255,96,84"},${k})`;c.lineWidth=1.5;c.beginPath();c.moveTo(p,q);for(let h=0;h<4;h++){a+=(alea(j*5+h+i)-.5)*1.3;p+=cos(a)*4.5;q+=sin(a)*2.4;c.lineTo(p,q)}c.stroke()}}onde(X,Y-6,z/.5,28,ROUGE[2],2);onde(X,Y-6,(z-.08)/.55,34,SANG,2)}},
 devant(s,x,y,u,f){const d=u.face<0?-1:1,ax=x+d*this.axe[0],ay=y+this.axe[1],L=f.ts,t0=this.t0,pas=this.pas,g=floor(s*18);
  if(s>.6&&s<1.6&&g%3<2){foudre(x+(alea(g)-.5)*34,y-112,ax,ay,g,2.6,1,ROUGE);halo(ax,ay,14,ROUGE[2],.6)}flash(max(0,1-abs(s-.68)/.1),ROUGE[2],.25);
  const m=lis(1,1.45,s),v=(s-t0+.12)/(pas*L.length+.12);if(m>0&&v<1.25){const[bx,by]=pied(...L[L.length-1]),q=max(0,v),X=ax+(bx-ax)*q,Y=(ay-34*m)*(1-q)+(by-26)*q-20*sin(PI*min(1,q)),al=m*(1-lis(1,1.25,v)),e=.5+.9*m;halo(X,Y,34*m,SANG,.5*al);if(v<=0)rayons(X,Y,8,s*2,95,"255,226,190",.55*al);img("oshe",X,Y,{e,al,ang:d*(v>0?v*13:-.25+.1*sin(s*20))});if(v>0&&!E.reduce)for(let i=1;i<4;i++)img("oshe",X-(bx-ax)*.06*i,Y-(by-26-ay)*.03*i,{e,al:al*(.3-.08*i),ang:d*(v*13-i*.5)})}
  for(let i=0;i<L.length;i++){const[X,Y]=pied(...L[i]),z=(s-t0-i*pas)/.34;if(z>=0&&z<1){const h=floor(s*26);foudre(X+(alea(h+i)-.5)*30,Y-185,X,Y-5,h+i*9,5.2*(1-z*.6),1,ROUGE);if(z<.6)foudre(X+(alea(h+i+4)-.5)*60,Y-170,X+(alea(h+2)-.5)*14,Y-5,h+i*5+3,2.4*(1-z),.9,ROUGE);for(let j=0;j<12;j++){const a=-.2-2.8*j/11,R=30*sqrt(z);carre(X+cos(a)*R,Y-5+sin(a)*R*.9+22*z*z,2.5-2*z,["#fffaf0","#ff6054","#5c3a34"][j%3])}
    const w=f.vs.find(q=>q.x===L[i][0]&&q.y===L[i][1]);if(w&&!(f.h=f.h||{})[i]){f.h[i]=1;touche(w,f.dmgV||2,["#fffaf0","#ff6054","#ffd0a0"],34)}}flash(max(0,1-abs(s-t0-i*pas-.03)/.07),ROUGE[2],.2)}
  E.shake(s>t0&&s<t0+pas*L.length+.2);for(let j=0;j<22;j++){const h=(j*13+s*40*(2+j%3))%95;if(s>.3&&s<2.7)carre(x+sin(j*2.9)*40,y+4-h,1+(j%4===0)*.5,j%2?"#ff6054":"#ffe2be",.9)}}},
// Ogun : le fer fondu monte de la terre et devient une machette géante au-dessus de lui ; trois coups de marteau la forgent, puis chaque allié reçoit sa lame brûlante
ogun:{d:3000,cps:[1.02,1.3,1.58],
 fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.7,3.15,s)),HY=y-94;nuit(.64*n,"22,10,8");halo(x,y-6,88,BRAISE,.3*n);cercle(x,y,38*lis(.05,.5,s),15*lis(.05,.5,s),s*1.4,BRAISE,n);
  const m=lis(.2,.95,s),c1=lis(1.78,1.92,s),fer=lis(1.3,1.7,s),q=1-c1;
  if(m>0&&m<1)for(let j=0;j<34;j++){const t=(alea(j)+s*1.5)%1,a=j*2.4+t*5,R=(46-38*t)*(1-.3*m);carre(x+cos(a)*R,y-2-t*(62+52*m)+sin(a)*R*.3*(1-t),3-1.5*t,["#fff0b4","#ff9a30","#e2541c"][j%3],lis(0,.1,t)*(1-lis(.85,1,t)))}
  if(m>0&&q>0){rayons(x,HY,12,s*.4,150,s>1?OR:BRAISE,.5*m*q);halo(x,HY,58,BRAISE,.45*m*q);let k=0;for(const t of this.cps)k=max(k,1-abs(s-t-.02)/.09);const tr=E.reduce?0:sin(s*95)*2.2*max(0,k);
   const e=1.12+.1*max(0,k);this.lame(x+tr,HY,e,m,q*(1-fer),"machette_feu");if(fer>0)this.lame(x+tr,HY,e,1,q*fer,"machette")}
  for(const v of f.al){const[X,Y]=pied(v.x,v.y),i=f.al.indexOf(v),z=lis(2.17+i*.07,2.2+i*.07,s)*(1-lis(2.8,3.15,s));if(z>0){halo(X,Y-14,24,BRAISE,.55*z);ell(X,Y,15,6,BRAISE,.4*z);ell(X,Y,15,6,OR,z,1.5);const b=Y-48+2*sin(s*5+i);halo(X,b-8,17,OR,.5*z);img("machette_feu",X,b,{e:.5,al:z})}onde(X,Y,(s-2.2-i*.07)/.4,24,OR,2)}},
 lame(x,y,e,m,al,n){const i=IM[n];if(al<=0||!i.width)return;const h=i.height*e*.5;c.save();c.beginPath();c.rect(x-60,y+h/2-h*m-1,120,h*m+3);c.clip();img(n,x,y,{e,al});c.restore();if(m<1){halo(x,y+h/2-h*m,11,BL,.8*al);ell(x,y+h/2-h*m,9,2.5,BL,al)}},
 devant(s,x,y,u,f){const HY=y-94,d=u.face<0?-1:1;
  this.cps.forEach((t,i)=>{const z=(s-t)/.5;if(z<0||z>1)return;const hy=HY-26+i*20;flash(max(0,1-z*5),"255,226,176",.3);for(let j=0;j<30;j++){const g=j%2?1:-1,v=.3+.7*alea(j+i*40),X=x+g*(5+v*78*z**.65),Y=hy-26*v*sin(PI*min(1,z*1.1))*alea(j+9)*2+96*v*z*z;carre(X,Y,2.6-2.2*z,["#fffbe0","#ffc04a","#ff7a22"][j%3],1-z*.6)}ell(x,hy,12+64*z,3+11*z,BL,(1-z)*.9,2);onde(x,y,z,70,BRAISE,2.5)});
  E.shake(this.cps.some(t=>s>t&&s<t+.13));flash(max(0,1-abs(s-1.84)/.1),"255,214,140",.4);
  f.al.forEach((v,i)=>{const[X,Y]=pied(v.x,v.y),t0=1.8+i*.07,q=lis(t0,t0+.4,s),ar=t0+.4,fin=lis(2.75,3.1,s);if(s<t0||fin>=1)return;const gx=X,gy=Y-48;
   if(q<1){const P=z=>[x+(gx-x)*z,HY+(gy-HY)*z-26*sin(PI*z)];for(let k=3;k>=0;k--){const w=max(0,q-k*.05),[a,b]=P(w);img("machette_feu",a,b,{e:.5,ang:d*6.283*w,al:k?.22:1})}}
   else{const z=s-ar;for(let j=0;j<10;j++){const h=(j*7+s*40)%34;carre(X+10*sin(j*2.4+s*4),Y-h,1.5+(j%3===0)*.5,["#fff0b4","#ff9a30","#e2541c"][j%3],(1-fin)*(1-h/40))}
    if(!(f.hh=f.hh||{})[i]){f.hh[i]=1;v.flash=E.t;E.annonce(v,{atq:1});E.burst(v.x*E.T+16,v.y*E.T+14,["#fffbe0","#ffc04a","#ff7a22"],20)}}});
  for(let j=0;j<22;j++){const h=(j*17+s*46*(2+j%3))%100;if(s>.3&&s<2.8)carre(x+sin(j*3.1)*62,y+8-h,1+(j%5===0)*.5,j%2?"#ff8428":"#ffd678",.9)}}},
// Oshun : son miroir s'envole au-dessus d'elle, attrape le soleil et le renvoie sur l'allié, dans une source d'eau dorée
oshun:{d:2900,
 mir(s,x,y,d){const m=lis(.12,.95,s)*(1-lis(2.6,3.12,s));return[x+d*18*(1-m)+2.2*sin(s*2.4)*m,y-30-50*m-1.5*sin(s*4)*m,m]},
 fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.7,3.15,s)),d=u.face<0?-1:1,[mx,my,m]=this.mir(s,x,y,d),v=f.tg;nuit(.5*n,"14,28,44");
  const o=lis(.05,.8,s)*(1-lis(2.6,3.1,s)),X=46*o,Y=18*o;ell(x,y,X,Y,"40,116,150",.55*o);for(let i=0;i<5;i++){const q=(i/5+s*.32)%1;ell(x,y,X*q,Y*q,i%2?OR:CLAIR,.75*o*(1-q*.6),1)}ell(x,y,X,Y,OR,.95*o,1.5);for(let j=0;j<16;j++){const a=j*2.4+s*.7,r=.25+.7*alea(j);carre(x+cos(a)*X*r,y+sin(a)*Y*r,1.5,j%2?"#fff3b8":"#ffd25a",o*(.35+.65*abs(sin(s*5+j))))}
  const so=lis(.7,1.15,s)*(1-lis(2.45,2.8,s));if(so>0){const L=190*so;for(const[w,a]of[[34,.16],[20,.2],[8,.38]]){c.fillStyle=`rgba(255,226,130,${a*so})`;c.beginPath();c.moveTo(mx-d*110-w,my-190);c.lineTo(mx-d*110+w,my-190);c.lineTo(mx+w*.28,my);c.lineTo(mx-w*.28,my);c.fill()}}
  const g=lis(1.1,1.35,s)*(1-lis(2.5,2.8,s));rayons(mx,my-4,12,s*.5,135,OR,.6*g);halo(mx,my-4,46*max(.4*m,g),OR,.5*max(.5*m,g));
  if(v){const[tx,ty]=pied(v.x,v.y),r=lis(1.38,1.62,s)*(1-lis(2.5,2.85,s)),q=lis(1.38,1.62,s);if(r>0){const gx=mx+(tx-mx)*q,gy=my-4+(ty-14-my+4)*q;for(const[a,b,col,al]of[[5,17,OR,.34],[3,10,"255,238,170",.45],[1,4,BL,.8]]){const dx=gx-mx,dy=gy-my,l=hypot(dx,dy)||1,nx=-dy/l,ny=dx/l;c.fillStyle=`rgba(${col},${al*r})`;c.beginPath();c.moveTo(mx+nx*a,my-4+ny*a);c.lineTo(gx+nx*b*q,gy+ny*b*q);c.lineTo(gx-nx*b*q,gy-ny*b*q);c.lineTo(mx-nx*a,my-4-ny*a);c.fill()}}
   const w=lis(1.6,1.85,s)*(1-lis(2.65,3.05,s));if(w>0){ell(tx,ty,19*w,8*w,"40,116,150",.55*w);ell(tx,ty,19*w,8*w,OR,w,1.5);halo(tx,ty-18,27,OR,.6*w);const cg=c.createLinearGradient(0,ty-70,0,ty);cg.addColorStop(0,"rgba(255,232,150,0)");cg.addColorStop(1,`rgba(255,232,150,${.34*w})`);c.fillStyle=cg;c.beginPath();c.moveTo(tx-7,ty-70);c.lineTo(tx+7,ty-70);c.lineTo(tx+17,ty);c.lineTo(tx-17,ty);c.fill()}onde(tx,ty,(s-1.62)/.5,40,OR,2.5);onde(tx,ty,(s-1.78)/.5,40,BL,1.5)}},
 devant(s,x,y,u,f){const d=u.face<0?-1:1,[mx,my,m]=this.mir(s,x,y,d),v=f.tg,g=lis(1.1,1.35,s)*(1-lis(2.5,2.8,s));img("abebe",mx,my,{e:.29+.79*m,ang:d*(.12*sin(s*2.2)+.22*lis(1.15,1.4,s)*(1-lis(2.5,2.8,s)))});
  const e=max(g*.8,max(0,1-abs(s-1.22)/.2));if(e>0){const w=(9+16*max(0,1-abs(s-1.22)/.2)+2*sin(s*14))*e,cy=my-8.5*(.29+.79*m);c.fillStyle=`rgb(${BL})`;c.fillRect(px(mx-w),px(cy)-.5,2*w,1);c.fillRect(px(mx)-.5,px(cy-w),1,2*w);c.fillRect(px(mx)-1.5,px(cy)-1.5,3,3)}flash(max(0,1-abs(s-1.24)/.1),"255,240,180",.4);
  if(v){const[tx,ty]=pied(v.x,v.y),w=lis(1.6,1.85,s)*(1-lis(2.65,3.05,s));if(w>0)for(let j=0;j<26;j++){const h=(j*9+s*44)%62,a=s*3.4+j*.48+h*.07,R=15-h*.1,av=sin(a)>-.2;if(av)carre(tx+cos(a)*R,ty-h+sin(a)*3.5,2-(h/62)+(j%4===0)*.5,["#fffbe0","#ffd25a","#a8ecff","#ffe99a"][j%4],w*(1-h/66))}if(s>1.64&&!f.h){f.h=1;v.flash=E.t;E.burst(v.x*E.T+16,v.y*E.T+12,["#fffbe0","#ffd25a","#a8ecff"],34)}}
  for(let j=0;j<20;j++){const h=(j*15+s*24*(2+j%3))%80;if(s>.3&&s<2.8)carre(x+sin(j*2.7+s*.6)*48,y+4-h,1+(j%5===0)*.5,j%3?"#ffd25a":"#a8ecff",.85)}}},
// Oya, « mère de neuf » : neuf pans de tissu s'enroulent en une tornade géante autour d'elle, puis tout éclate et le vent chasse les ennemis
oya:{d:2900,t0:1.62,NEUF:["#7a2438","#b0532a","#5a2f7a","#c08a3a","#3a2450","#a03a52","#7f5aa6","#5c2030","#d8cbe8"],
 pan(s,x,y,av){const o=lis(.15,1.05,s),z=lis(this.t0-.04,this.t0+.5,s),al=1-z;if(o<=0||al<=0)return;const H=150*o;c.lineCap="butt";for(let i=0;i<9;i++){let ouvert=false;c.strokeStyle=this.NEUF[i];c.globalAlpha=al*.95;for(let k=0;k<=26;k++){const h=k/26,a=i*.698+h*4.6-s*(9-3.5*h)*(E.reduce?.3:1),R=(11+42*h**1.4)*(.5+.5*o)+z*120*(1-h*.4),X=x+R*cos(a)+7*sin(h*5-s*5)*h,Y=y-3-H*h*(1-.35*z)+R*.3*sin(a),dv=sin(a)>=0===!!av;if(dv){if(!ouvert){c.beginPath();c.lineWidth=(2.4+4.2*h)*(1-z*.5);c.moveTo(X,Y);ouvert=true}else c.lineTo(X,Y)}else if(ouvert){c.stroke();ouvert=false}}if(ouvert)c.stroke()}c.globalAlpha=1},
 fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.6,3.1,s)),o=lis(.1,.8,s)*(1-lis(1.7,2.2,s));nuit(.6*n,"22,14,34");
  if(o>0)for(let r=0;r<2;r++)for(let i=0;i<15;i++){const a=i*.42-s*(1.6+r),R=(26+62*alea(i+r*20))*o;ell(x+cos(a)*R,y-150+sin(a)*R*.26+r*4,15,7,["44,30,62","78,58,104"][r],.85*o)}
  cercle(x,y,50*lis(.05,.6,s),20*lis(.05,.6,s),-s*4,"200,160,236",.8*n);
  if(!E.reduce&&s<2.4)for(let j=0;j<34;j++){const p=(alea(j)+s*1.3)%1,Y=y-130+alea(j+40)*190,X=x-190+380*p;c.strokeStyle=`rgba(226,212,246,${.4*n*sin(PI*p)})`;c.lineWidth=1;c.beginPath();c.moveTo(X,Y);c.lineTo(X+16+14*alea(j+9),Y-1);c.stroke()}
  this.pan(s,x,y,0);const t=this.t0;for(let i=0;i<4;i++)onde(x,y,(s-t-i*.09)/.6,110,i%2?"255,250,255":"190,150,230",4-i*.6)},
 devant(s,x,y,u,f){this.pan(s,x,y,1);const t=this.t0,g=floor(s*15);if(s>.7&&s<t&&g%4<2)foudre(x+(alea(g)-.5)*50,y-150,x+(alea(g+3)-.5)*26,y-40,g,1.8,.95,["150,90,220","220,190,255",BL]);
  if(s>.35&&s<2.5)for(let j=0;j<36;j++){const h=(alea(j)+s*.8)%1,a=j*2.4-s*9,z=lis(t,t+.7,s),R=14+46*h+z*150;if(sin(a)>-.3||z)carre(x+cos(a)*R,y-4-140*h*(1-z*.6)+sin(a)*R*.3,1.5+(j%3)*.5,["#c08a3a","#a03a52","#e8dcf4","#6d8a3a"][j%4],(1-h)*(1-z)*1.2)}
  if(s>t&&s<t+.7)for(let i=0;i<18;i++){const a=i*.349,z=(s-t)/.7,R0=18+92*z,R1=R0+34*(1-z);c.strokeStyle=`rgba(244,236,255,${.9*(1-z)})`;c.lineWidth=2.5*(1-z)+.5;c.beginPath();c.moveTo(x+cos(a)*R0,y-6+sin(a)*R0*.5);c.lineTo(x+cos(a+.12)*R1,y-6+sin(a+.12)*R1*.5);c.stroke()}
  flash(max(0,1-abs(s-t-.02)/.1),"240,228,255",.4);E.shake(s>t&&s<t+.3);const k=lis(t+.02,t+.55,s);
  if(s>t)for(const p of f.ps){const v=p.v;v.px=p.from[0]+(p.to[0]-p.from[0])*k;v.py=p.from[1]+(p.to[1]-p.from[1])*k;v.pose="touche";if(k>=1&&!(f.hh=f.hh||new Set()).has(v)){f.hh.add(v);if(p.hit)touche(v,1,["#f4ecfc","#b28cd6","#a03a52"],24);else{v.flash=E.t;E.burst(v.px*E.T+16,v.py*E.T+22,["#f4ecfc","#b28cd6"],14)}}}},
 fin(f){for(const p of f.ps){p.v.x=p.to[0];p.v.y=p.to[1]}}},
// Yemoja : la mer monte derrière elle ; deux grands bras d'eau sortent du sol et se referment sur l'allié en coquille de perles
yemoja:{d:3000,
 bras(s,X,Y,av){const m=lis(1,1.5,s),f=lis(1.5,1.85,s),al=1-lis(2.55,2.95,s);if(m<=0||al<=0)return;for(const g of[-1,1]){if((g>0)!==!!av)continue;const P=[];for(let i=0;i<=16;i++){const h=i/16;if(h>m)break;const a=PI*.5*h*(.75+.55*f);P.push([X+g*(30-10*f)*cos(a*1.05)+g*2*sin(h*6+s*6),Y+3-58*sin(a)*(1-.1*f)])}if(P.length<2)continue;const tr=(w,col,a,d=0)=>{c.strokeStyle=`rgba(${col},${a*al})`;c.lineCap=c.lineJoin="round";for(let i=1;i<P.length;i++){c.lineWidth=max(.8,w*(1-.38*i/16));c.beginPath();c.moveTo(P[i-1][0]+d,P[i-1][1]-d);c.lineTo(P[i][0]+d,P[i][1]-d);c.stroke()}};tr(17,"16,48,96",1);tr(14,EAU,1);tr(8,CLAIR,.75,-g*.5);tr(2.5,ECUME,.95,-g*2);
   const[hx,hy]=P[P.length-1],[qx,qy]=P[P.length-2],an=Math.atan2(hy-qy,hx-qx);for(const[w,col]of[[7,"16,48,96"],[5,CLAIR]]){c.strokeStyle=`rgba(${col},${al})`;c.lineWidth=w*.62;for(let k=-1.5;k<=1.5;k++){const b=an+k*.36*(1-.4*f);c.beginPath();c.moveTo(hx,hy);c.lineTo(hx+cos(b)*10,hy+sin(b)*10);c.stroke()}ell(hx,hy,w*.95,w*.95,col,al)}}},
 fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.65,3.1,s)),m=lis(.1,.95,s)*(1-lis(1.9,2.6,s)),v=f.tg;nuit(.58*n,"8,22,52");
  if(m>0){const L=150;for(let r=0;r<4;r++){const b=y+4-r*3+0,h=(94-22*r)*m,co=["18,52,104","30,86,150","52,128,188","96,180,216"][r];c.fillStyle=`rgba(${co},${.92-.06*r})`;c.beginPath();c.moveTo(x-L,b);const pts=[];for(let i=-L;i<=L;i+=6){const e=cos(i/L*PI/2)**.7,Y=b-h*e-(5*sin(i/15+s*4+r*1.7)+3*sin(i/7-s*6+r))*m*e;pts.push([x+i,Y]);c.lineTo(x+i,Y)}c.lineTo(x+L,b);c.fill();for(const[w,col,d]of[[5,"150,210,236",2],[2.5,ECUME,0]]){c.strokeStyle=`rgba(${col},${(d?.55:.95)*m})`;c.lineWidth=w*(1-r*.15);c.beginPath();pts.forEach(([X,Y],i)=>i?c.lineTo(X,Y+d):c.moveTo(X,Y+d));c.stroke()}pts.forEach(([X,Y],i)=>{const a=alea(i+r*60);if(a>.55)carre(X+3*sin(s*5+i),Y-2-6*a*abs(sin(s*3+i)),1.5+a,"#f2fdff",.9*m);if(a<.35){c.fillStyle=`rgba(190,232,246,${.5*m})`;c.fillRect(px(X),px(Y+9+26*a),7+8*a,1)}})}halo(x,y-70*m,52,ECUME,.22*m)}
  ell(x,y,60*n,22*n,EAU,.7*n);for(let i=0;i<5;i++){const q=(i/5+s*.3)%1;ell(x,y,60*q*n,22*q*n,ECUME,.6*n*(1-q),1)}
  if(v){const[X,Y]=pied(v.x,v.y),o=lis(.85,1.2,s)*(1-lis(2.6,3,s));if(o>0){ell(X,Y,32*o,12*o,"16,48,96",.8*o);ell(X,Y,32*o,12*o,ECUME,.95*o,1.5);ell(X,Y,22*o,8*o,CLAIR,.6*o,1)}this.bras(s,X,Y,0)}},
 devant(s,x,y,u,f){const v=f.tg;if(!v)return;const[X,Y]=pied(v.x,v.y),k=lis(1.72,1.95,s),fin=lis(2.75,3.15,s);this.bras(s,X,Y,1);
  if(k>0&&fin<1){const a=k*(1-fin),cy=Y-20,g=c.createRadialGradient(X-7,cy-9,3,X,cy,29);g.addColorStop(0,`rgba(236,251,255,${.42*a})`);g.addColorStop(.55,`rgba(100,184,226,${.24*a})`);g.addColorStop(1,`rgba(30,96,168,${.6*a})`);c.fillStyle=g;c.beginPath();c.ellipse(X,cy,25*k,29*k,0,0,7);c.fill();ell(X,cy,25*k,29*k,ECUME,.95*a,1.5);for(let i=0;i<14;i++){const b=i*.449+s*.9,px1=X+cos(b)*25*k,py1=cy+sin(b)*29*k;ell(px1,py1,2.4,2.4,"96,130,176",a);ell(px1-.4,py1-.4,1.8,1.8,"255,255,255",a)}c.strokeStyle=`rgba(255,255,255,${.85*a})`;c.lineWidth=2;c.beginPath();c.ellipse(X,cy,19,23,0,3.5,4.4);c.stroke()}
  onde(X,Y,(s-1.78)/.5,46,ECUME,3);flash(max(0,1-abs(s-1.8)/.1),"214,242,255",.35);E.shake(s>1.74&&s<1.9);if(s>1.8&&!f.h){f.h=1;v.flash=E.t;E.burst(v.x*E.T+16,v.y*E.T+12,["#e8faff","#70ccec","#ffffff"],34)}
  if(s>1.9&&s<2.95){const b="+"+(f.val||4),h=10*lis(1.9,2.4,s);c.font="12px Tiny5,monospace";c.textAlign="center";c.globalAlpha=1-lis(2.7,2.95,s);c.fillStyle="#0c1e3c";for(const[i,j]of[[1,0],[-1,0],[0,1],[0,-1]])c.fillText(b,X+i,Y-60-h+j);c.fillStyle="#d6f4ff";c.fillText(b,X,Y-60-h);c.globalAlpha=1}
  for(let j=0;j<20;j++){const h=(j*13+s*30*(2+j%3))%70;if(s>.4&&s<2.7)carre(x+sin(j*2.7)*60,y-h,1+(j%4===0)*.5,j%2?"#e8faff":"#70ccec",.85)}}},
// Tano : il plante sa lance, la rivière sort de terre derrière lui, se dresse en une vague géante et l'emporte ; elle renverse tous ceux qu'elle croise, puis des roseaux poussent dans son lit
tano:{d:3200,PL:.32,DEP:1.2,FIN:2.02,
 or(f,u){return f.o=f.o||[u.x,u.y]},
 front(s,f){const n=f.c.ts.length;return -34+30*lis(.4,this.DEP,s)+(n*32+18)*lis(this.DEP,this.FIN,s)},
 haut(s){return lis(.42,1.1,s)*(1-lis(this.FIN-.05,2.6,s))},
 lit(s,x,y,f,al){const[dx,dy]=f.c.dir,W=this.front(s,f),n=f.c.ts.length,k=lis(.35,.8,s);if(al<=0)return;const L=max(0,W+8);
  for(let i=0;i<=n;i++){const q=lis(i*32-26,i*32+4,L);if(q<=0&&i)continue;const e=i?q:k,X=x+dx*i*32,Y=y+dy*i*32;ell(X,Y,(dx?24:20)*e,(dy?22:11)*e,EAU,.8*al);ell(X+dx*2,Y,(dx?20:16)*e,(dy?17:8)*e,"70,152,208",.7*al)}
  for(let i=0;i<=n*3;i++){const z=(i+s*2.4)%(n*3+1),d=z*32/3;if(d>L)continue;ell(x+dx*d,y+dy*d+(dx?5*sin(i*2.1):0),5,1.6,ECUME,.75*al,1)}},
 // de profil : la vague s'enroule vers l'avant
 profil(s,x,y,d,W,m){const H=88*m;if(m<=.02)return;c.save();c.translate(x+d*W,y+4);c.scale(d,1);const b=2.5*sin(s*9);
  for(let r=0;r<4;r++){const h=H*(1-r*.17),o=-r*9;c.fillStyle=["rgba(18,52,104,.96)","rgba(30,86,150,.95)","rgba(52,128,188,.93)","rgba(96,180,216,.9)"][r];c.beginPath();c.moveTo(-118+r*12,0);c.bezierCurveTo(-86+o*.4,-h*.12,-62+o*.5,-h*.95+b,-22+o,-h+b);c.bezierCurveTo(4+o,-h*1.04,20+o,-h*.86,21+o,-h*.6);c.bezierCurveTo(13+o,-h*.78,-5+o,-h*.74,-9+o,-h*.45);c.bezierCurveTo(-11+o,-h*.2,2+o*.6,-h*.05,10+o*.6,0);c.fill()}
  const tr=(w,col,q)=>{c.strokeStyle=`rgba(${col},.95)`;c.lineWidth=w;c.lineCap="round";c.beginPath();c.moveTo(-72,-H*.42+b);c.bezierCurveTo(-56,-H*.84+b+q,-40,-H*.98+b+q,-22,-H+b+q);c.bezierCurveTo(4,-H*1.04+q,20,-H*.86+q,21,-H*.6+q);c.stroke()};tr(5,"150,210,236",2.5);tr(3,ECUME,0);
  c.lineWidth=1;for(let i=0;i<9;i++){const q=(i/9+s*.9)%1;c.strokeStyle=`rgba(200,236,248,${.55*sin(PI*q)})`;c.beginPath();c.moveTo(-96+70*q+i%3*8,-H*.06-H*.72*q);c.lineTo(-88+70*q+i%3*8,-H*.12-H*.74*q);c.stroke()}
  for(let i=0;i<7;i++){const X=-10+i*5.4,Y=-H*(1.02-.42*(i/6)**2)+b;ell(X,Y,4.4-.2*i,3.4,"150,210,236",1);ell(X-.6,Y-.9,3.3-.2*i,2.4,"244,253,255",1)}
  for(let i=0;i<26;i++){const q=(alea(i)+s*1.6)%1;carre(-26+58*alea(i+9)+16*q,-H*(.95-.1*alea(i+3))-10*sin(PI*q)+H*.55*q*q,1.5+alea(i+5),i%3?"#f2fdff":"#96d2ec",1-q)}c.restore()},
 // vers le haut ou le bas : un mur d'eau vu de face
 mur(s,x,y,d,W,m){if(m<=.02)return;const Y0=y+d*W+5,L=50;for(let r=0;r<4;r++){const h=(62-14*r)*m,co=["18,52,104","30,86,150","52,128,188","84,166,210"][r],P=[];for(let i=-L;i<=L;i+=4){const e=min(1,1.5*cos(i/L*PI/2)**.6);P.push([x+i,Y0-r-h*e-(4*sin(i/8+s*7+r*1.7)+3*sin(i/4.3-s*9+r*2.1))*m*e])}c.fillStyle=`rgba(${co},.93)`;c.beginPath();c.moveTo(x-L,Y0);P.forEach(p=>c.lineTo(...p));c.lineTo(x+L,Y0);c.fill();if(r<3)for(const[w,col,q]of[[4,"150,210,236",2],[2.2,ECUME,0]]){c.strokeStyle=`rgba(${col},${(q?.6:.95)*(1-r*.25)})`;c.lineWidth=w*(1-r*.25);c.beginPath();P.forEach(([a,b],i)=>i?c.lineTo(a,b+q):c.moveTo(a,b+q));c.stroke()}}
  for(let i=0;i<15;i++){const X=x-L*.8+i*L*.114,q=(alea(i)+s*1.3)%1,h=58*m*(1-q);c.strokeStyle=`rgba(226,246,252,${.6*sin(PI*q)*m})`;c.lineWidth=1+alea(i+3);c.beginPath();c.moveTo(X,Y0-h);c.lineTo(X+1.5*sin(i),Y0-max(0,h-11));c.stroke()}
  for(let i=0;i<17;i++){const X=x-L+i*L/8,b=2.2*sin(s*11+i*1.7);ell(X,Y0+b*.4,5.2,3.6*m+1,"150,210,236",m);ell(X-.8,Y0-1.4+b*.4,3.8,2.4*m+.6,"244,253,255",m)}
  for(let i=0;i<30;i++){const q=(alea(i)+s*1.5)%1;carre(x-L+2*L*alea(i+9),Y0-62*m*(.95-.2*alea(i+2))-14*sin(PI*q)+40*m*q*q,1.5+alea(i+5),i%3?"#f2fdff":"#96d2ec",1-q)}},
 fond(s,x,y,u,f){const o=this.or(f,u),[ox,oy]=pied(...o),[dx,dy]=f.c.dir,n=lis(0,.4,s)*(1-lis(2.75,3.15,s));nuit(.56*n,"8,24,44");this.lit(s,ox,oy,f,lis(.32,.5,s)*(1-lis(2.6,3.1,s)));
  const W=this.front(s,f),m=this.haut(s);halo(ox+dx*W-dx*20,oy+dy*W-44*m,60,CLAIR,.2*m);if(dx)this.profil(s,ox,oy,dx,W,m);else if(dy<0||s<this.DEP&&dy>0&&W<0)this.mur(s,ox,oy,dy,W,m);
  onde(ox,oy,(s-this.PL)/.5,54,ECUME,3);onde(ox,oy,(s-this.PL-.1)/.5,54,CLAIR,2)},
 devant(s,x,y,u,f){const o=this.or(f,u),[ox,oy]=pied(...o),[dx,dy]=f.c.dir,W=this.front(s,f),m=this.haut(s),D=max(abs(f.c.dest[0]-o[0]),abs(f.c.dest[1]-o[1])),T=E.T;
  const a=min(D,max(0,(W-6)/T));if(s>this.DEP){u.px=o[0]+dx*a;u.py=o[1]+dy*a}const[mx,my]=pied(o[0]+dx*(s>this.DEP?a:0),o[1]+dy*(s>this.DEP?a:0));
  if(dy>0&&(s>=this.DEP||W>=0))this.mur(s,ox,oy,dy,W,m*.8);
  if(m>.05)for(let i=0;i<14;i++){const q=i/13,X=mx-24+48*q,b=2.5*sin(s*10+i*1.3);ell(X,my+3+b*.4,5,3.4,"96,180,216",.95*m);ell(X-1,my+1.6+b*.4,3.6,2.2,"244,253,255",m)}
  const z=(s-this.PL)/.5;if(z>0&&z<1)for(let j=0;j<26;j++){const g=j%2?1:-1,v=.3+.7*alea(j);carre(ox+g*(3+v*34*z),oy-50*v*sin(PI*min(1,z*1.05))*alea(j+5)*1.4,2.6-2*z,j%3?"#f2fdff":"#70ccec",1-z*.6)}
  E.shake(s>this.PL&&s<this.PL+.1||s>this.DEP+.1&&s<this.FIN);
  f.c.vs.forEach((p,i)=>{const d=max(abs(p.from[0]-o[0]),abs(p.from[1]-o[1])),v=p.v;f.h=f.h||{};if(W>d*T-15&&!f.h[i]){f.h[i]=s;touche(v,f.dmgV||2,["#f2fdff","#70ccec","#2c7ac0"],38)}
   if(f.h[i]&&p.to){const k=lis(f.h[i],f.h[i]+.34,s);v.px=p.from[0]+(p.to[0]-p.from[0])*k;v.py=p.from[1]+(p.to[1]-p.from[1])*k}
   if(f.h[i]){const q=(s-f.h[i])/.6,[X,Y]=pied(v.px==null?v.x:v.px,v.py==null?v.y:v.py);if(q<1)for(let j=0;j<22;j++){const w=-PI*(.12+.76*alea(j+i*30)),l=(16+42*alea(j+4))*q;carre(X+cos(w)*l,Y-12+sin(w)*l+40*q*q,3-2.4*q,j%3?"#f2fdff":"#70ccec",1-q)}onde(X,Y,q,40,ECUME,3)}});
  // les roseaux du fleuve poussent dans le lit, puis se couchent
  const g=lis(1.95,2.35,s)*(1-lis(2.75,3.15,s));if(g>0)for(let i=0;i<=f.c.ts.length;i++)for(let j=0;j<6;j++){const gch=j<3?-1:1,X=ox+dx*i*32+gch*(9+2.7*(j%3))+(dy?gch*3:0),Y=oy+dy*i*32+4-(j%3)*3+(alea(i*7+j)-.5)*3,h=(15+9*alea(i*9+j))*g,b=2.2*sin(s*4+j+i);c.lineCap="butt";for(const[w,col]of[[2.6,"#16321a"],[1.4,j%2?"#5fae35":"#3f8a2c"]]){c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(X,Y);c.quadraticCurveTo(X,Y-h*.6,X+b,Y-h);c.stroke()}}
  flash(max(0,1-abs(s-this.DEP-.1)/.1),"214,242,255",.3);for(let j=0;j<18;j++){const h=(j*13+s*30*(2+j%3))%70;if(s>.4&&s<2.8)carre(mx+sin(j*2.7)*52,my-h,1+(j%4===0)*.5,j%2?"#e8faff":"#8ed06a",.85)}},
 fin(f){f.u.px=f.c.dest[0];f.u.py=f.c.dest[1]}},
// Yaa Asantewaa : dans un nuage d'orage qui s'ouvre, le Tabouret d'or descend du ciel comme le raconte la tradition ashanti ; sa lumière va à chacun des siens et une armée d'or s'élance
yaa:{d:3400,ARR:1.45,DON:1.6,
 fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(3,3.35,s)),d=u.face<0?-1:1,k=lis(.45,this.ARR,s),q=1-lis(2.95,3.3,s),HY=y-204+110*k+(k>=1?2*sin(s*3):0);nuit(.6*n,"30,8,20");
  const o=lis(.3,.9,s)*q;if(o>0){for(const[w,a]of[[62,.1],[42,.14],[22,.2]]){const g=c.createLinearGradient(0,y-230,0,y+8);g.addColorStop(0,`rgba(255,226,140,${a*o})`);g.addColorStop(1,`rgba(255,190,80,${a*o*.55})`);c.fillStyle=g;c.beginPath();c.moveTo(x-w*.45,y-230);c.lineTo(x+w*.45,y-230);c.lineTo(x+w,y+6);c.lineTo(x-w,y+6);c.fill()}}
  halo(x,y-6,84,OR,.26*n);cercle(x,y,78*lis(this.ARR,this.ARR+.45,s)*q,32*lis(this.ARR,this.ARR+.45,s)*q,s*.8,OR,q);
  // les nuées s'écartent
  for(let j=0;j<16;j++){const g=j%2?1:-1,a=lis(.05,.45,s)*(1-lis(1.5,2.2,s)),X=x+g*(4+(j>>1)*13+34*k),Y=y-146+(j%3)*9-4*sin(s*2+j);ell(X,Y,19+(j%4)*3,10+(j%3)*2,j%3?"44,22,44":"62,32,54",.9*a);ell(X-g*4,Y+4,13,4,"232,164,74",.4*a*k)}
  if(k>0&&q>0){rayons(x,HY,13,s*.35,150,OR,.62*k*q);halo(x,HY,56,OR,.5*k*q)}
  // la portée : les cases du sol qui reçoivent la bénédiction
  const zz=lis(this.ARR+.05,this.ARR+.5,s)*q;if(zz>0)for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++){const r=max(abs(i),abs(j)),o=lis(r*.12,r*.12+.25,zz)*zz;if(o>0){const[X,Y]=pied(u.x+i,u.y+j);c.fillStyle=`rgba(255,206,92,${.2*o})`;c.fillRect(X-15,Y-27,30,30);c.strokeStyle=`rgba(255,226,140,${.55*o})`;c.lineWidth=1;c.strokeRect(X-14.5,Y-26.5,29,29)}}
  this.garde(s,f,u,0)},
 // deux guerriers d'or rejoignent chaque allié et entrent en lui : c'est leur force qu'il reçoit
 garde(s,f,u,av){if(!ARMEE)return;const w=ARMEE.width/8,h=ARMEE.height/3;f.al.forEach((v,n)=>{const[X,Y]=pied(v.x,v.y),t0=this.DON-.35+n*.05,z=(s-t0)/.75;if(z<=0||z>=1)return;for(const g of[-1,1]){if((g>0)!==!!av)continue;const k=z*z*(3-2*z),x=X-g*46*(1-k),y=Y+g*3,al=.95*lis(0,.25,z)*(1-lis(.8,1,z)),i=E.reduce?0:floor(s*13+n*3)%8;
   c.save();c.imageSmoothingEnabled=false;c.globalAlpha=al;c.translate(px(x),px(y));c.scale(g,1);c.drawImage(ARMEE,i*w,h,w,h,-w/2,-h+1,w,h);c.restore();for(let q=0;q<4;q++)carre(x-g*(8+q*6),y-6-14*alea(n+q*3),1.5,"#ffd664",al*(1-q*.22))}})},
 devant(s,x,y,u,f){const d=u.face<0?-1:1,k=lis(.45,this.ARR,s),q=1-lis(2.95,3.3,s),HY=y-204+110*k+(k>=1?2*sin(s*3):0),A=this.ARR;
  if(k>0&&q>0){img("tabouret",x,HY,{al:min(1,k*4)*q});for(let j=0;j<16;j++){const t=(alea(j)+s*.8)%1;carre(x+(alea(j+5)-.5)*62,HY+12+46*t,1+(j%3===0)*.5,j%2?"#fff3c0":"#ffc84e",(1-t)*k*q)}}
  onde(x,HY+4,(s-A)/.55,70,BL,3);onde(x,y,(s-A-.05)/.6,82,OR,3);onde(x,y,(s-A-.18)/.6,82,BL,2);flash(max(0,1-abs(s-A-.02)/.12),"255,226,150",.42);E.shake(s>A&&s<A+.16);
  f.al.forEach((v,i)=>{const[X,Y]=pied(v.x,v.y),moi=v===u,t0=this.DON+i*.05,z=lis(t0,t0+.38,s),ar=t0+.38,fin=lis(3,3.35,s);if(s<t0||fin>=1)return;
   if(z<1)for(let j=0;j<9;j++){const w=max(0,z-j*.035),a=x+(X-x)*w,b=HY+8+(Y-22-HY-8)*w-30*sin(PI*w)*(moi?0:1);if(!j)halo(a,b,13,OR,.8);carre(a-2,b-2,5-j*.45,j<3?"#fff8d8":"#ffc84e",1-j*.1)}
   else{const o=(1-fin);c.fillStyle=`rgba(255,214,100,${.26*o*(1-lis(ar+.1,ar+.6,s)*.6)})`;c.fillRect(X-9,Y-74,18,76);ell(X,Y,15,6,OR,o,1.5);for(let j=0;j<9;j++){const h=(j*7+s*46)%44;carre(X+11*sin(j*2.4+s*3),Y-h,1.5+(j%3===0)*.5,j%2?"#fff3c0":"#ffb93a",o*(1-h/50))}
    if(!(f.hh=f.hh||{})[i]){f.hh[i]=1;v.flash=E.t;E.annonce(v,{atq:1,dep:1});E.burst(v.x*E.T+16,v.y*E.T+14,["#fff8d8","#ffc84e","#e2741c"],20)}onde(X,Y,(s-ar)/.4,24,OR,2)}});
  this.garde(s,f,u,1)}},
// Asase Yaa : la terre bat sous elle, ses racines courent jusqu'aux cases voisines, un fromager géant se dresse dans son dos et la forêt sort du sol ; les racines saisissent les ennemis
asase:{d:3400,A:1.35,F:1.75,
 pas(i){return this.F+.06*(i*3%8)},
 racines(s,x,y,X,Y,g,o){const k=lis(.55+.05*(g%4),1.35+.05*(g%4),s);if(k<=0||o<=0)return;for(let b=0;b<3;b++){const P=[],n=16,L=k*(b?.8:1);for(let i=0;i<=n*L;i++){const u=i/n,w=sin(u*7+g*2+b*2.1)*(3+b*3)*sin(PI*min(1,u+.08));P.push([x+(X-x)*u-(Y-y)*.05*w+(b-1)*4*u,y+(Y-y)*u+w*.55-1])}if(P.length<2)continue;
   for(const[w,col]of[[4-b*.8,"20,12,14"],[2.4-b*.6,b?"104,64,36":"128,80,44"],[.6,"196,138,78"]]){c.strokeStyle=`rgba(${col},${o})`;c.lineCap="round";c.lineWidth=w;c.beginPath();P.forEach((p,i)=>i?c.lineTo(px(p[0]),px(p[1]-(w===1?1:0))):c.moveTo(px(p[0]),px(p[1])));c.stroke()}
   const[a,z]=P[P.length-1];if(k<1)halo(a,z,7,"170,230,96",.7*o)}},
 arbre(x,y,e,k,al,bal){const i=IM.fromager;if(k<=0||al<=0||!i.width)return;const h=i.height*e*.5*k;c.save();c.beginPath();c.rect(x-150,y-400,300,401);c.clip();c.translate(x,y);c.transform(1,0,bal||0,1,0,0);c.translate(-x,-y);img("fromager",x,y+(1-k)*i.height*e*.18,{e:e*(.55+.45*k),al,bas:1});c.restore()},
 fond(s,x,y,u,f){const n=lis(0,.35,s)*(1-lis(2.95,3.35,s)),q=1-lis(2.9,3.3,s);nuit(.56*n,"12,24,14");
  halo(x,y-4,92,"150,206,84",.26*n);for(const t of[.25,.6,.95])onde(x,y,(s-t)/.6,96,"196,232,120",3);
  // la terre se colore, case par case
  f.ts.forEach(([a,b],i)=>{const[X,Y]=pied(a,b),k=lis(1,1.4,s)*q;if(k>0){c.fillStyle=`rgba(74,132,52,${.5*k})`;c.fillRect(X-15,Y-26,30,30);c.strokeStyle=`rgba(176,226,110,${.6*k})`;c.lineWidth=1;c.strokeRect(X-14.5,Y-25.5,29,29)}});
  const g=lis(this.A,this.A+.55,s),reb=g>=1?1+.03*sin((s-this.A)*9)*(1-lis(this.A+.55,this.A+1.3,s)):g;if(g>0){rayons(x,y-88,12,s*.18,150,"216,236,130",.34*g*q);this.arbre(x-(u.face<0?-1:1)*4,y-3,1,reb,min(1,g*3)*q,E.reduce?0:.014*sin(s*2.4))}
  const D=[];for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)if(i||j)D.push([u.x+i,u.y+j]);D.forEach(([a,b],i)=>{const[X,Y]=pied(a,b);this.racines(s,x,y,X,Y,i,q)});
  // jeunes arbres des cases derrière elle
  f.ts.forEach(([a,b],i)=>{if(b<=u.y)this.jeune(s,a,b,i,q,u)})},
 jeune(s,a,b,i,q,u){if(E.G.units.some(o=>o.x===a&&o.y===b))return;const e=b<u.y?.24:.15,[X,Y]=pied(a,b),t=this.pas(i),z=(s-t)/.32,k=z<=0?0:z>=1?1+.07*sin(min(PI*2,(z-1)*7)):lis(0,1,z)*1.0;if(k<=0)return;this.arbre(X-8,Y-9,e*.85,k,.96*q,0);this.arbre(X+8,Y-3,e,k,.96*q,0);if(e<.2)this.arbre(X-3,Y+1,e*.9,k,.96*q,0);if(z<2)for(let j=0;j<9;j++){const w=min(1,z/2),d=(alea(i*9+j)-.5)*40;carre(X+d*w,Y-4-30*w*alea(j+i)+24*w*w,2-w,["#8ccf4e","#5a9a3c","#8a5a34"][j%3],1-w)}},
 devant(s,x,y,u,f){const q=1-lis(2.9,3.3,s);f.ts.forEach(([a,b],i)=>{if(b>u.y)this.jeune(s,a,b,i,q,u)});
  // les racines s'enroulent autour des ennemis pris dans la forêt
  (f.vs||[]).forEach((v,i)=>{const[X,Y]=pied(v.x,v.y),k=lis(1.95+i*.08,2.35+i*.08,s);if(k<=0)return;for(let b=0;b<3;b++){const h=(7+b*7)*k;for(const[w,col]of[[3.6,"20,12,14"],[2.2,"118,74,40"],[.6,"196,138,78"]]){c.strokeStyle=`rgba(${col},${q})`;c.lineWidth=w;c.lineCap="round";c.beginPath();const n=14*k;for(let j=0;j<=n;j++){const a=-.3+j/14*3.7+b*.5;const p=[X+cos(a)*(11-b*1.6),Y-2-h+sin(a)*4-j*.35];j?c.lineTo(px(p[0]),px(p[1])):c.moveTo(px(p[0]),px(p[1]))}c.stroke()}}
   if(k>=.9&&!(f.h=f.h||{})[i]){f.h[i]=1;v.flash=E.t;E.annonce(v,{_dep:1});E.burst(v.x*E.T+16,v.y*E.T+20,["#8ccf4e","#8a5a34","#d6965a"],16)}});
  flash(max(0,1-abs(s-this.F-.05)/.12),"210,240,150",.26);E.shake(s>this.A&&s<this.F+.35);
  for(let j=0;j<26;j++){const t=(alea(j)+s*.22)%1,a=lis(this.A+.3,this.A+.7,s)*q;carre(x+(alea(j+4)-.5)*150+10*sin(s*2+j),y-130+140*t,j%3?2:1.5,["#8ccf4e","#5fae3e","#f2d27a","#c8e88a"][j%4],a*(1-t*.5))}}},
// Sasabonsam : la nuit tombe sur la forêt, il disparaît dans le ciel, deux yeux rouges s'ouvrent ; il fond sur sa proie, la soulève dans ses serres et la lâche devant lui
sasa:{d:3700,
 vol(f,u,s){const A=[u.x,u.y],B=f.from,D=f.to,v=f.tg,m=(a,b,k)=>a+(b-a)*k;let X=A[0],Y=A[1],h=0;
  const k1=lis(.25,.7,s),k2=lis(1.05,1.42,s),k3=lis(1.5,2.15,s),k4=lis(2.4,3,s);h=2.6*k1;
  if(s>1.05){X=m(A[0],B[0],k2);Y=m(A[1],B[1],k2);h=2.6-1.95*k2}if(s>1.5){X=m(B[0],D[0],k3);Y=m(B[1],D[1],k3);h=.65+.9*sin(k3*PI)}if(s>2.4){X=m(D[0],A[0],k4);Y=m(D[1],A[1],k4);h=.65*(1-k4)+.7*sin(k4*PI)}
  u.px=X;u.py=Y;u.vol=h;u.al=1-lis(.5,.7,s)+lis(1.05,1.18,s);
  if(s>1.5){const c_=lis(2.13,2.32,s);v.px=X;v.py=Y;v.vol=max(0,h-.42)*lis(1.5,1.62,s);if(s>2.13){v.px=D[0];v.py=D[1];v.vol=.23*(1-c_*c_)}}
  if(s<2.4&&X!==A[0]||B[0]!==A[0])u.face=s>2.45?Math.sign(B[0]-A[0])||u.face:s>1.5&&D[0]!==B[0]?Math.sign(D[0]-B[0]):Math.sign(B[0]-A[0])||u.face},
 fond(s,x,y,u,f){this.vol(f,u,s);const n=lis(.1,.6,s)*(1-lis(2.9,3.4,s)),v=f.tg;nuit(.74*n,"8,4,12");const[X,Y]=pied(...f.from),[DX,DY]=pied(...f.to);
  // la proie visée, puis l'endroit où il va la lâcher
  const q=lis(.55,.85,s)*(1-lis(1.5,1.65,s));if(q>0){halo(X,Y-14,44,"220,40,40",.42*q);const r=22-6*lis(.6,1.3,s);for(let i=0;i<4;i++){const a=i*PI/2+PI/4+s*.8;c.strokeStyle=`rgba(255,96,80,${q})`;c.lineWidth=2;c.beginPath();c.ellipse(X,Y-1,r,r*.45,0,a-.45,a+.45);c.stroke()}}
  const p=lis(1.45,1.7,s)*(1-lis(2.35,2.6,s));if(p>0&&(f.to[0]!==f.from[0]||f.to[1]!==f.from[1])){c.fillStyle=`rgba(190,40,44,${.4*p})`;c.fillRect(DX-15,DY-26,30,30);c.strokeStyle=`rgba(255,120,96,${.85*p})`;c.lineWidth=1.5;c.strokeRect(DX-14.5,DY-25.5,29,29)}
  // son ombre court sur le sol
  const[SX,SY]=pied(u.px,u.py),h=u.vol;ell(SX,SY,max(8,17-h*2.5),max(3,5.5-h*.7),"0,0,0",.5*(1-lis(3.3,3.6,s)));
  // les yeux dans la nuit, entre deux grandes ailes
  const o=lis(.62,.85,s)*(1-lis(1.12,1.24,s));if(o>0){const ox=(x+X)/2,oy=min(y,Y)-62,b=.86<s&&s<.93?.15:1;c.save();c.globalAlpha=.8*o;c.fillStyle="#050308";for(const d of[-1,1]){const w=1+.06*sin(s*9);c.beginPath();c.moveTo(ox,oy+16);c.quadraticCurveTo(ox+d*50*w,oy-52,ox+d*132*w,oy-34);c.quadraticCurveTo(ox+d*112,oy-4,ox+d*116,oy+28);c.quadraticCurveTo(ox+d*92,oy+4,ox+d*78,oy+38);c.quadraticCurveTo(ox+d*58,oy+10,ox+d*42,oy+44);c.quadraticCurveTo(ox+d*24,oy+20,ox,oy+40);c.fill();c.beginPath();c.moveTo(ox+d*6,oy-14);c.quadraticCurveTo(ox+d*26,oy-26,ox+d*20,oy-50);c.quadraticCurveTo(ox+d*34,oy-22,ox+d*20,oy+6);c.fill()}c.beginPath();c.ellipse(ox,oy+4,24,28,0,0,PI*2);c.fill();c.restore();
   for(const d of[-1,1]){halo(ox+d*10,oy,13,"255,40,30",.45*o);c.fillStyle=`rgba(255,70,48,${o})`;c.beginPath();c.moveTo(ox+d*3,oy+3*b);c.quadraticCurveTo(ox+d*10,oy-5*b,ox+d*18,oy-6*b);c.quadraticCurveTo(ox+d*13,oy+5*b,ox+d*3,oy+3*b);c.fill();c.fillStyle=`rgba(255,232,170,${o})`;c.fillRect(px(ox+d*10-1),px(oy-2*b),2,max(1,3*b))}}},
 devant(s,x,y,u,f){const v=f.tg,[X,Y]=pied(...f.from),[DX,DY]=pied(...f.to);
  // la plongée laisse des traînées, les griffes se referment
  const z=(s-1.05)/.42;if(z>0&&z<1){const[UX,UY]=pied(u.px,u.py-u.vol);for(let i=0;i<7;i++){const d=(i-3)*6;c.strokeStyle=`rgba(${i%2?"220,60,56":"240,220,210"},${.7*sin(z*PI)})`;c.lineWidth=1.5;c.beginPath();c.moveTo(px(UX+d),px(UY-20));c.lineTo(px(UX+d+(x-X)*.35),px(UY-60-30*z));c.stroke()}}
  const g=(s-1.4)/.35;if(g>0&&g<1)for(let i=0;i<4;i++){c.strokeStyle=`rgba(255,${230-120*g},${200-140*g},${1-g})`;c.lineWidth=3-2*g;c.beginPath();const a=X-15+i*9;c.moveTo(a,Y-44);c.quadraticCurveTo(a+9,Y-26,a+1,Y-44+36*min(1,g*2.4));c.stroke()}
  if(s>1.42&&!f.g){f.g=1;v.pose="touche";E.burst(f.from[0]*E.T+16,f.from[1]*E.T+10,["#ffe6da","#e0503c","#7a1620"],18)}
  if(s>2.28&&!f.h){f.h=1;touche(v,f.dmgV,["#ffe6da","#e0503c","#7a1620","#a08a78"],34)}
  onde(DX,DY,(s-2.28)/.55,42,"240,200,170",3);for(let i=0;i<14;i++){const t=(s-2.28)/.6;if(t>0&&t<1)carre(DX+(i-6.5)*5*(1+t),DY-14*sin(t*PI)*alea(i),3-2*t,["#b89a78","#8a6a4a"][i%2],1-t)}
  flash(max(0,1-abs(s-1.43)/.09),"255,70,50",.28);E.shake(s>1.42&&s<1.55||s>2.28&&s<2.46);if(s>3.05){u.px=u.x;u.py=u.y;u.vol=0}},
 fin(f){for(const q of[f.u,f.tg]){delete q.vol;delete q.al}}},
// Anansi : une toile immense se tisse derrière lui, son fil attrape l'autre ; deux cocons de soie se croisent en l'air, la toile se déchire et les places sont échangées
anansi:{d:3400,
 toile(X,Y,r,k,al,ec=1,n=12){if(k<=0||al<=0)return;c.lineCap="round";for(const[w,col]of[[2.4,"60,30,84"],[1,"250,240,214"]]){c.strokeStyle=`rgba(${col},${al*(w>2?.55:1)})`;c.lineWidth=w;c.beginPath();const P=(i,q)=>[px(X+cos(i*PI*2/n+.2)*r*q),px(Y+sin(i*PI*2/n+.2)*r*q*ec)];
   for(let i=0;i<n;i++){const q=min(1,k*1.6);c.moveTo(px(X),px(Y));c.lineTo(...P(i,q))}
   for(let a=1;a<=6;a++){const q=a/6.4,m=lis(.25+a*.08,.45+a*.09,k)*n;for(let i=0;i<m;i++){const A=P(i,q),B=P(i+1,q),M=[(A[0]+B[0])/2,(A[1]+B[1])/2];c.moveTo(...A);c.quadraticCurveTo(M[0]+(X-M[0])*.16,M[1]+(Y-M[1])*.16,...B)}}c.stroke()}},
 cocon(X,Y,k,al){if(k<=0||al<=0)return;const h=46*k;c.save();c.beginPath();c.rect(X-30,Y-h-2,60,h+6);c.clip();c.globalAlpha=.8*al;c.fillStyle="#d9cfe6";c.beginPath();c.ellipse(X,Y-21,12.5,25,0,0,PI*2);c.fill();c.fillStyle="#f8f2ff";c.beginPath();c.ellipse(X-3,Y-25,7,18,0,0,PI*2);c.fill();c.globalAlpha=al;
  for(let i=0;i<12;i++){const y=Y+2-i*4.1,w=12.5*Math.sqrt(max(0,1-((y-Y+21)/26)**2));c.strokeStyle=i%3?"#a48fbe":"#ffffff";c.lineWidth=1;c.beginPath();c.moveTo(X-w,y);c.quadraticCurveTo(X,y+(i%2?4:-3),X+w,y-2);c.stroke()}c.restore()},
 lieu(f,u){if(!f.a){f.a=[u.x,u.y];f.b=[f.target.x,f.target.y]}return[pied(...f.a),pied(...f.b)]},
 fond(s,x,y,u,f){const[A,B]=this.lieu(f,u),n=lis(0,.35,s)*(1-lis(2.95,3.35,s)),v=f.target,mx=(A[0]+B[0])/2,my=(A[1]+B[1])/2-30;nuit(.6*n,"26,12,40");halo(mx,my,130,"170,110,230",.3*n);
  const q=1-lis(2.2,2.6,s);this.toile(mx,my,118+4*sin(s*2),lis(.15,1.1,s),n*q,.92,14);
  const w=1-lis(.9,1.4,s);if(w>0)onde(B[0],B[1],((s*1.6)%1),26,"250,224,140",2);
  // les deux places se croisent
  const k=lis(1.55,2.15,s),h=sin(k*PI);u.px=f.a[0]+(f.b[0]-f.a[0])*k;u.py=f.a[1]+(f.b[1]-f.a[1])*k-h*.95;v.px=f.b[0]+(f.a[0]-f.b[0])*k;v.py=f.b[1]+(f.a[1]-f.b[1])*k-h*.25;
  if(f.en){const t=lis(2.15,2.45,s);this.toile(A[0],A[1]-4,24,t,n,.55,10)}},
 devant(s,x,y,u,f){const[A,B]=this.lieu(f,u),v=f.target,U=pied(u.px,u.py),V=pied(v.px,v.py),q=1-lis(2.1,2.25,s);
  // son fil part de sa main et attrape l'autre
  const t=lis(.55,.95,s);if(t>0&&q>0)for(let i=0;i<3;i++){const X=U[0]+(V[0]-U[0])*t,Y=U[1]-24+(V[1]-U[1])*t,m=[(U[0]+X)/2,(U[1]-24+Y)/2-18*(1-t)-i*5+6*sin(s*14+i*2)*(1-lis(1,1.3,s))];for(const[w,col]of[[3,"70,36,96"],[1.2,"255,248,226"]]){c.strokeStyle=`rgba(${col},${q*(w>2?.6:1)})`;c.lineWidth=w;c.beginPath();c.moveTo(px(U[0]),px(U[1]-24+i*3));c.quadraticCurveTo(px(m[0]),px(m[1]),px(X),px(Y+i*4-4));c.stroke()}if(t<1)carre(X,Y,3,"#fff8e2",1)}
  const k=lis(.95,1.45,s);this.cocon(V[0],V[1],k,q);this.cocon(U[0],U[1],lis(1.1,1.5,s),q);
  if(s>2.12&&!f.h){f.h=1;for(const p of[A,B])E.burst(p[0]-E.ox,p[1]-22-E.oy,["#ffffff","#d9cfe6","#f6cf5e","#a06ad0"],30)}
  for(const p of[A,B]){const z=(s-2.12)/.8;if(z>0&&z<1)for(let i=0;i<14;i++){const a=i*.449+.2,d=8+44*Math.sqrt(z);c.strokeStyle=`rgba(250,244,255,${1-z})`;c.lineWidth=1;c.beginPath();const X=p[0]+cos(a)*d,Y=p[1]-22+sin(a)*d*.8+16*z*z;c.moveTo(px(X),px(Y));c.lineTo(px(X+cos(a)*7),px(Y+sin(a)*7+3));c.stroke()}}
  // l'ennemi reste collé à la toile
  if(f.en&&s>2.45&&!f.n){f.n=1;v.flash=E.t;const X=v.x,Y=v.y;v.x=f.a[0];v.y=f.a[1];E.annonce(v,{_dep:1});v.x=X;v.y=Y}
  if(f.en){const g=lis(2.2,2.45,s);if(g>0)for(let i=0;i<4;i++){c.strokeStyle=`rgba(255,250,236,${.95*g})`;c.lineWidth=1.4;c.beginPath();const y=A[1]-3-i*4;c.moveTo(px(A[0]-11),px(y));c.quadraticCurveTo(px(A[0]),px(y+(i%2?5:-2)),px(A[0]+11),px(y-2));c.stroke()}}
  flash(max(0,1-abs(s-2.14)/.12),"240,226,255",.3);E.shake(s>2.1&&s<2.35)}},
// Isis : ses grandes ailes de lumière s'ouvrent de chaque côté, comme sur les tombeaux ; une plume part vers chaque allié, et deux ailes se referment sur lui en bouclier
isis:{d:3600,
 aile(X,Y,sd,o,e,al,b=0){if(o<=0||al<=0)return;c.save();c.translate(px(X),px(Y));c.scale(sd*e,e);c.globalAlpha=al;c.lineCap="round";const A=u=>[u*66*o,-(13*sin(u*PI*.8)+13*u*o)-b*12*u];
  for(const[n,L,w,bord,corps,clair]of[[13,50,7,"#0e2a5c","#2f6fc0","#a8e8ff"],[12,31,6.4,"#0c4a58","#2bb5b0","#d8fff2"],[11,15,5.6,"#6a4210","#eeb63e","#fff6cc"]])for(let i=n-1;i>=0;i--){const u=(i+.4)/n,[x,y]=A(u),a=(.05+.95*u*u)*o+b*.25*u,l=L*(.62+.38*u),X1=x+sin(a)*l,Y1=y+cos(a)*l;
   for(const[k,col]of[[w+2,bord],[w,corps]]){c.strokeStyle=col;c.lineWidth=k;c.beginPath();c.moveTo(x,y);c.lineTo(X1,Y1);c.stroke()}c.strokeStyle=clair;c.lineWidth=1.3;c.beginPath();c.moveTo(x,y);c.lineTo(x+sin(a)*l*.93,y+cos(a)*l*.93);c.stroke()}
  for(const[k,col]of[[7,"#6a4210"],[4.5,"#ffd976"],[1.5,"#fffbe0"]]){c.strokeStyle=col;c.lineWidth=k;c.beginPath();for(let i=0;i<=12;i++)c.lineTo(...A(i/12));c.stroke()}c.restore()},
 fond(s,x,y,u,f){const T=E.T,n=lis(0,.4,s)*(1-lis(2.85,3.2,s));nuit(.52*n,"8,18,58");rayons(x,y-30,14,s*.25,170,"150,240,236",.34*n);
  // jusqu'où elle protège
  const a=lis(.1,.45,s)*(1-lis(1.7,2.1,s));if(a>0)for(let j=-2;j<=2;j++)for(let i=-2;i<=2;i++){const z=lis(0,1,lis(.1,.8,s)*3-max(abs(i),abs(j)));if(z>0&&(i||j)){c.fillStyle=`rgba(110,226,226,${.26*a*z})`;c.fillRect((u.x+i)*T+E.ox+2,(u.y+j)*T+E.oy+2,T-4,T-4)}}
  cercle(x,y,30*lis(.1,.6,s),11*lis(.1,.6,s),s*1.2,"130,236,230",n);
  const o=lis(.3,.95,s)*(1-lis(2.6,3,s)),b=E.reduce?0:.5*sin(s*5);halo(x,y-32,46*o,"255,226,130",.4*o);for(const d of[-1,1])this.aile(x+d*3,y-27,d,o,1.12,lis(.3,.5,s),b)},
 devant(s,x,y,u,f){const F=f.al.filter(v=>v!==u);
  F.forEach((v,i)=>{const[X,Y]=pied(v.px,v.py),q=(s-1.05-i*.06)/.5;if(q>0&&q<1)for(let k=5;k>=0;k--){const z=max(0,q-k*.05),e=z*z*(3-2*z),A=x+(X-x)*e,B=y-34+(Y-y+14)*e-34*sin(PI*e);ell(A,B,4.5-k*.6,4.5-k*.6,k?"110,226,226":"255,250,214",k?.6-k*.08:1)}});
  for(const v of f.al){const[X,Y]=pied(v.px,v.py),i=v===u?0:F.indexOf(v)*.06,z=s-1.5-i,o=v===u?0:lis(0,.28,z)*(1-lis(.95,1.2,z)),fe=lis(.4,.85,z);
   if(o>0)for(const d of[-1,1])this.aile(X+d*(2+9*fe),Y-27+2*fe,d*(fe>.5?-1:1),max(.16,o*(1-(fe>.5?2-2*fe:2*fe)))*(fe>.5?.42:1),.56,o,0);
   const k=lis(.8,1,z)*(1-lis(1.3,1.62,z));if(k>0){const R=19*(1+.25*(1-lis(.8,1,z)));ell(X,Y-15,R,R*1.12,"60,170,210",.24*k);ell(X,Y-15,R,R*1.12,"190,250,250",.95*k,2);ell(X,Y-15,R-3,R*1.12-3,"255,226,130",.7*k,1);for(let j=0;j<3;j++){const a=-2.5+s*2+j*2.1;c.strokeStyle=`rgba(255,255,255,${.8*k})`;c.lineWidth=2;c.beginPath();c.ellipse(X,Y-15,R-1,R*1.12-1,0,a,a+.5);c.stroke()}}
   const m=lis(.85,1.05,z)*(1-lis(1.45,1.68,z));if(m>0){const A=px(X-13),B=px(Y-55-5*lis(.85,1.3,z));c.globalAlpha=m;c.fillStyle="#0c1c38";c.fillRect(A-2,B-2,30,15);c.fillStyle="#7fd6e6";c.fillRect(A,B,9,6);c.fillRect(A+1,B+6,7,2);c.fillRect(A+2.5,B+8,4,2);c.fillStyle="#0c1c38";c.fillRect(A+4,B+1.5,1,6);c.fillRect(A+2,B+3,5,1);c.fillStyle="#d8fff2";const G=["0100111","1110001","0100111","0000100","0000111"];G.forEach((l,j)=>[...l].forEach((p,h)=>p==="1"&&c.fillRect(A+11+h*2,B+j*2,2,2)));c.globalAlpha=1}}
  if(s>2.32&&!f.h){f.h=1;for(const v of f.al){v.flash=E.t;E.burst(v.x*E.T+16,v.y*E.T+14,["#7fd6e6","#fff6cc","#f2c14e"],14)}}
  for(let i=0;i<22;i++){const q=(s*.45+alea(i))%1,r=lis(.4,.9,s)*(1-lis(2.6,3,s));carre(x+(alea(i+4)-.5)*140,y+4-72*q,1.5+alea(i),i%2?"#c8fff4":"#ffe9a0",sin(q*PI)*r)}flash(max(0,1-abs(s-.95)/.14),"200,255,246",.22);flash(max(0,1-abs(s-2.32)/.12),"200,255,246",.2)}},
// Osiris : son pilier djed se dresse derrière lui, la crue verte court jusqu'à la case, le blé pousse d'un coup et la Légende tombée se relève au milieu (ou l'allié est soigné)
osiris:{d:3800,LV:2.15,
 but:f=>f.tg?pied(f.tg.x,f.tg.y):pied(...f.dest),
 djed(x,y,k,e,al){if(k<=0||al<=0)return;const H=119*e;c.save();c.globalAlpha=al;c.beginPath();c.rect(x-60,y-H*k,120,H*k+2);c.clip();c.translate(px(x),px(y+H*(1-k)));const b=(a,h,w,g,col)=>{c.fillStyle="#0c2018";c.fillRect(px(-w/2-2),px(-a-g-2),w+4,g+4);c.fillStyle=col[1];c.fillRect(px(-w/2),px(-a-g),w,g);c.fillStyle=col[0];c.fillRect(px(-w/2),px(-a-g),w*.42,g);c.fillStyle=col[2];c.fillRect(px(-w/2),px(-a-g),w,1.5)};
  const O=["#ffe08a","#c98f2c","#fff6cc"],V=["#6fd08a","#2c8a58","#c8ffd8"],B=["#5aa0e0","#26589c","#bfe4ff"];b(0,0,30,5*e,O);b(5*e,0,24,3*e,B);b(8*e,0,13,62*e,V);for(let i=0;i<4;i++)c.fillStyle=i%2?"#ffe08a":"#0c2018",c.fillRect(-1+(i-1.5)*3,px(-68*e),1,58*e);for(let i=0;i<4;i++)b((60+i*3.4)*e,0,16,1.6*e,i%2?B:O);
  for(let i=0;i<4;i++){const q=(75+i*9.5)*e;b(q,0,15,6*e,V);b(q+5*e,0,38-i*2,3.4*e,O);for(const g of[-1,1]){c.fillStyle="#fff6cc";c.fillRect(px(g*(18-i)-1),px(-q-9*e),2,4*e)}}b(113*e,0,18,4*e,O);c.restore()},
 ble(x,y,h,k,ph,al){if(k<=0||al<=0)return;const H=h*k,d=2.5*sin(ph)*k,X=i=>x+d*(i*i);c.globalAlpha=al;c.fillStyle="#5aa24a";for(let i=0;i<=1;i+=.12)c.fillRect(px(X(i)),px(y-H*i*.72),1.5,H*.12+1);if(k>.45){const e=(k-.45)/.55,n=4;for(let i=0;i<n*e;i++){const yy=y-H*(.72+.1*i);for(const[sx,col]of[[-2,"#b67d22"],[0,"#ffe27a"],[1.5,"#e0a832"]]){c.fillStyle=col;c.fillRect(px(X(.9)+sx),px(yy-(sx?0:1)),2,2.5)}}}c.globalAlpha=1},
 fond(s,x,y,u,f){const[X,Y]=this.but(f),n=lis(0,.4,s)*(1-lis(3.2,3.65,s)),d=u.face<0?-1:1;nuit(.56*n,"4,22,22");
  const k=lis(.15,.95,s)*(1-lis(3,3.5,s));rayons(x-d*4,y-74,14,s*.25,150,"150,230,140",.34*k);halo(x-d*4,y-66,62*k,"120,220,130",.36*k);this.djed(x-d*4,y+1,k,1,.9);
  cercle(x,y,28*lis(.1,.6,s),10*lis(.1,.6,s),s*.8,"150,236,150",n);
  // la crue verte, et le blé qui pousse sur son passage
  const q=lis(.85,1.45,s),o=1-lis(2.9,3.35,s),N=26;for(let i=0;i<=N*q;i++){const z=i/N,a=x+(X-x)*z,b=y+(Y-y)*z+3*sin(z*9+s*4);ell(a,b,8,3.6,"30,120,110",.4*o);ell(a,b-.5,5.5,2.2,"130,240,190",.34*o)}
  ell(X,Y,26*lis(1.2,1.7,s),10*lis(1.2,1.7,s),"26,18,14",.85*o);ell(X,Y,26*lis(1.2,1.7,s),10*lis(1.2,1.7,s),"150,240,150",.95*o,1.5);
  for(let i=0;i<13;i++){const a=PI+i*PI/12;this.ble(X+cos(a)*(20+4*alea(i)),Y+sin(a)*8,24+9*alea(i+3),lis(1.3+.03*i,1.75+.03*i,s),s*3+i,o)}
  // la colonne de lumière
  const g=lis(1.55,1.95,s)*(1-lis(2.75,3.15,s));if(g>0)for(const[w,col,al]of[[21,"70,180,100",.3],[14,"150,240,140",.34],[7,"255,246,190",.55]]){const G=c.createLinearGradient(0,Y-150,0,Y);G.addColorStop(0,`rgba(${col},0)`);G.addColorStop(1,`rgba(${col},${al*g})`);c.fillStyle=G;c.fillRect(px(X-w),Y-150,2*w,150)}
  if(f.leve&&s>this.LV){f.leve();const v=f.v,z=lis(this.LV,2.75,s);v.al=z;v.vol=-.3*(1-z)}},
 devant(s,x,y,u,f){const[X,Y]=this.but(f),o=1-lis(2.9,3.35,s),d=u.face<0?-1:1;
  for(let i=0;i<9;i++){const a=.35+i*(PI-.7)/8;this.ble(X+cos(a)*24,Y+4+sin(a)*7,15+6*alea(i+9),lis(1.4+.03*i,1.85+.03*i,s),s*3+i*1.7,o)}
  // la tête de la crue : une étincelle qui part de la crosse
  const q=lis(.8,1.45,s);if(q>0&&q<1)for(let k=4;k>=0;k--){const z=max(0,q-k*.05),A=x+d*17+(X-x-d*17)*z,B=y-50*(1-lis(0,.3,z))-3+(Y-y)*z;ell(A,B,5-k*.7,5-k*.7,k?"130,240,170":"255,252,214",k?.6-k*.09:1)}
  const h=lis(.45,.75,s)*(1-lis(1,1.3,s));if(h>0){halo(x+d*17,y-50,17*h,"170,255,150",.7*h)}
  for(let i=0;i<34;i++){const v=(alea(i)+s*.55)%1,g=lis(1.5,1.9,s)*o;carre(X+cos(i*2.4+s*2)*(8+15*alea(i+3)),Y-86*v,1.5+1.5*alea(i+5),["#c8ffb0","#ffe27a","#7fe0a0"][i%3],g*sin(v*PI))}
  for(let i=0;i<3;i++)onde(X,Y,(s-this.LV-.35-i*.13)/.6,34,i%2?"255,240,160":"140,240,150",2.5);
  if(s>2.5&&!f.h){f.h=1;const v=f.tg;if(v)v.flash=E.t;E.burst(X-E.ox,Y-E.oy-16,["#c8ffb0","#ffe27a","#ffffff","#5fb46a"],40)}
  flash(max(0,1-abs(s-2.5)/.16),"220,255,190",.34);E.shake(s>1.25&&s<1.6)},
 fin(f){const v=f.v;if(v){delete v.al;delete v.vol}}},
// Sobek : le Nil déborde sous l'ennemi ; une gueule de crocodile faite d'eau jaillit, se referme sur lui, et l'eau tourne autour de ses jambes
sobek:{d:3600,L:58,
 // une mâchoire d'eau vue de profil, charnière en (x,y), pointe vers d ; a : angle d'ouverture ; haut : celle du dessus
 mach(x,y,d,a,haut,k,s,al){if(k<=0||al<=0)return;const L=this.L*k,g=haut?-1:1;c.save();c.globalAlpha=al;c.translate(px(x),px(y));c.scale(d,1);c.rotate(g*a);
  const P=haut?[[-15,3],[-17,-9],[-10,-19],[2,-24],[12,-21],[19,-14],[40,-12],[53,-15],[61,-12],[63,-4],[60,1]]:[[-15,-3],[-16,8],[-8,15],[14,16],[40,12],[57,9],[62,3],[60,-1]],r=L/62;
  const T=(col,e,dx=0,dy=0)=>{c.fillStyle=col;c.beginPath();P.forEach((p,i)=>{const X=(p[0]*e+dx)*r,Y=(p[1]*e+dy)*r;i?c.lineTo(X,Y):c.moveTo(X,Y)});c.closePath();c.fill()};
  // crocs d'abord, puis la chair d'eau par-dessus leurs racines
  for(const[w,col]of[[1.4,"#06182e"],[0,"#f2fdff"]])for(let i=0;i<9;i++){const X=(8+i*6)*r,h=(i%3===1?12:8)*r*(i>6?1.15:1);c.fillStyle=col;c.beginPath();c.moveTo(X-2.7*r-w,0);c.lineTo(X+2.7*r+w,0);c.lineTo(X+.6*r,-g*(h+w*1.8));c.fill()}
  c.save();c.scale(1.06,1.1);T("#06182e",1);c.restore();T("#1c5c9c",.98);T("#3a92cc",.8,4,haut?-2:2);T("#7fd0ee",.5,12,haut?-6:4);
  // l'eau coule sur les écailles
  for(let i=0;i<16;i++){const v=(alea(i)+s*.9)%1,X=(56-66*v)*r,Y=g*(3+7*alea(i+4))*r;c.fillStyle=i%2?"#d8f6ff":"#2a76b4";c.fillRect(px(X),px(Y),5*r,1.5)}
  if(haut){for(let i=0;i<5;i++){c.fillStyle="#06182e";c.fillRect(px((-12+i*5)*r),px((-20-(i%2)*3)*r),3*r,3*r)}c.fillStyle="#06182e";c.fillRect(px(3*r),px(-22*r),11*r,8*r);c.fillStyle="#ffe24a";c.fillRect(px(5*r),px(-20*r),7*r,4.5*r);c.fillStyle="#201400";c.fillRect(px(8.5*r),px(-20*r),1.5,4.5*r);c.fillStyle="#06182e";c.fillRect(px(54*r),px(-13*r),4*r,2.5*r)}
  c.restore();c.globalAlpha=1},
 geo(s,u,f){const[X,Y]=pied(f.tg.px,f.tg.py),d=f.tg.x===u.x?(u.face<0?1:-1):Math.sign(u.x-f.tg.x),k=lis(1.05,1.5,s),mord=lis(1.98,2.1,s),o=1-lis(2.55,2.95,s);return{X,Y,d,k,o,a:(.12+.62*lis(1.25,1.75,s))*(1-mord)+.05*mord,hx:X-d*(31-3*mord),hy:Y-15+26*(1-k)+18*(1-o)}},
 fond(s,x,y,u,f){const g=this.geo(s,u,f),{X,Y,d}=g,n=lis(0,.4,s)*(1-lis(2.9,3.4,s));nuit(.55*n,"4,18,40");
  // la case visée
  const T=E.T,z=lis(.1,.4,s)*(1-lis(1.1,1.4,s));if(z>0){const A=f.tg.x*T+E.ox,B=f.tg.y*T+E.oy;c.fillStyle=`rgba(90,190,240,${.28*z})`;c.fillRect(A,B,T,T);c.strokeStyle=`rgba(180,236,255,${z})`;c.lineWidth=2;c.strokeRect(A+1,B+1,T-2,T-2)}
  // la crue : elle part de ses pieds et noie le sol autour de l'ennemi
  const q=lis(.2,1.1,s),o=1-lis(3.1,3.5,s);for(const[A,B,R,k]of[[x,y,34,lis(.1,.6,s)],[(x+X)/2,(y+Y)/2,44,q],[X,Y,56,lis(.5,1.2,s)]]){ell(A,B,R*k+2,(R*k)*.42+2,"216,246,255",.55*o);ell(A,B,R*k,R*k*.42,"16,62,118",.95*o)}
  for(const[A,B,R,k]of[[x,y,34,lis(.1,.6,s)],[(x+X)/2,(y+Y)/2,44,q],[X,Y,56,lis(.5,1.2,s)]]){ell(A,B,R*k*.86,R*k*.35,"32,102,168",.9*o);for(let i=0;i<3;i++){const v=(s*.7+i/3)%1;ell(A,B,R*k*v*.95,R*k*v*.4,"150,220,245",.55*(1-v)*o,1.5)}}
  halo(X,Y-30,64*g.k,"60,160,230",.32*n);
  this.mach(g.hx,g.hy,d,g.a,1,.55+.45*g.k,s,min(1,g.k*1.6)*g.o)},
 devant(s,x,y,u,f){const g=this.geo(s,u,f),{X,Y,d}=g,v=f.tg,o=1-lis(3.1,3.5,s);
  this.mach(g.hx,g.hy+3,d,g.a*.55,0,.55+.45*g.k,s,min(1,g.k*1.6)*g.o*.96);
  // l'eau bouillonne quand la gueule sort
  const b=lis(.95,1.25,s)*(1-lis(1.7,2,s));for(let i=0;i<34;i++){const t=(alea(i)+s*1.7)%1,A=X+(alea(i+3)-.5)*92;if(b>0)carre(A,Y+4-38*sin(t*PI)*(.4+alea(i+6)),2+2*alea(i+2),["#e8faff","#7fd0ee","#2a76b4"][i%3],b)}
  // le claquement
  if(s>2.06&&!f.h){f.h=1;touche(v,3,["#e8faff","#7fd0ee","#2a76b4","#c8322b"],40)}
  const m=(s-2.06)/.7;if(m>0&&m<1)for(let i=0;i<46;i++){const a=PI+alea(i)*PI,r=(26+54*alea(i+5))*m;carre(X+cos(a)*r,Y-16+sin(a)*r*.95+66*m*m,2+2.5*alea(i+8),["#ffffff","#9fe0f6","#3a92cc"][i%3],1.5*(1-m))}
  for(let i=0;i<3;i++)onde(X,Y,(s-2.08-i*.13)/.7,48,i%2?"255,255,255":"110,206,240",3);
  // il reste pris : des anneaux d'eau lui serrent les jambes
  const e=lis(2.4,2.7,s)*o;if(e>0){ell(X,Y,17,7,"24,84,146",.95*e);for(let i=0;i<4;i++){const a=s*7+i*1.7,R=16-i*1.5;for(const[w,col]of[[4,"10,40,84"],[2.4,"96,196,236"],[1,"236,252,255"]]){c.strokeStyle=`rgba(${col},${e})`;c.lineWidth=w;c.beginPath();c.ellipse(X,Y-2-i*4.5,R,R*.36,0,a,a+3.4);c.stroke()}}}
  flash(max(0,1-abs(s-2.08)/.1),"200,240,255",.4);E.shake(s>1.05&&s<1.4||s>2.06&&s<2.4)}},
// Seth : la foudre rouge frappe son épée levée, le désert se lève derrière elle ; une trombe de sable prend toute la zone, soulève les ennemis et les laisse ensablés
seth:{d:3700,H:128,
 geo(f){const[X,Y]=pied(...f.at);return[X,Y]},
 // une trombe : anneaux empilés, étroite au sol, large au ciel ; av : la moitié de devant
 trombe(X,Y,s,k,al,av){if(k<=0||al<=0)return;const n=30,H=this.H*k;for(let i=0;i<n;i++){const v=i/(n-1),y=Y-2-H*v,r=(9+45*v**1.25+3*sin(i*1.9+s*7))*(.45+.55*k),x=X+(10*sin(s*3.1+v*3.4)*v+3*sin(s*8+v*9))*(E.reduce?.3:1),q=r*.3,a=al*(1-.45*v*v);
   const col=["#5a1a16","#8e2f1c","#c4552a","#e2944a","#f4c87e"];c.lineCap="butt";c.globalAlpha=a*(av?.62:.9);
   if(!av){c.fillStyle=i%3?"#7a2619":"#5a1a16";c.beginPath();c.ellipse(px(x),px(y),r,q,0,0,7);c.fill()}
   for(let j=0;j<3;j++){const w=s*(9-3.5*v)+i*.75+j*2.1,m=((w%(2*PI))+2*PI)%(2*PI),dv=m<PI;if(dv!==!!av)continue;c.strokeStyle=col[(i*2+j*3)%5];c.lineWidth=2+1.6*alea(i*5+j);c.beginPath();c.ellipse(px(x),px(y),r,q,0,m,min(m+1.5,dv?PI:2*PI));c.stroke()}}c.globalAlpha=1},
 fond(s,x,y,u,f){const[X,Y]=this.geo(f),T=E.T,n=lis(0,.45,s)*(1-lis(3.1,3.55,s));nuit(.55*n,"44,10,10");halo(X,Y-50,120*lis(.9,1.5,s),"224,96,40",.34*n);
  // la zone prise dans la tempête
  const z=lis(.1,.45,s)*(1-lis(3,3.4,s));for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++){const A=(f.at[0]+i)*T+E.ox,B=(f.at[1]+j)*T+E.oy,g=lis(1.2+.12*hypot(i,j),1.5+.12*hypot(i,j),s);c.fillStyle=`rgba(${g>.5?"206,140,66":"230,70,40"},${(.26+.3*g)*z})`;c.fillRect(A,B,T,T);for(let q=0;q<5;q++){const v=(alea(q+i*3+j*7)+s*1.6)%1;c.fillStyle=`rgba(255,216,150,${.8*g*z*sin(v*PI)})`;c.fillRect(px(A+v*26),px(B+5+q*5.5),7,1.5)}}
  c.strokeStyle=`rgba(255,150,80,${.95*z})`;c.lineWidth=2;c.strokeRect((f.at[0]-1)*T+E.ox+1,(f.at[1]-1)*T+E.oy+1,T*3-2,T*3-2);
  // le mur de sable du désert roule derrière lui
  const m=lis(.25,.9,s)*(1-lis(1.5,2.1,s));if(m>0)for(const[e,dy,col]of[[1,0,"#40201a"],[.84,3,"#7a4630"],[.66,7,"#ad7644"],[.44,12,"#d8ac70"]]){c.globalAlpha=.86*m;c.fillStyle=col;for(let i=-32;i<=32;i++){const a=i/32,h=(20+42*(1-a*a)+7*sin(i*.55+s*3)+6*sin(i*1.25-s*5)+5*alea(i+floor(s*8)))*m*e*sqrt(max(0,1-a*a*.96));if(h>dy)c.fillRect(px(x+i*3*(.6+.4*e)*1.05),floor((y+2-h)/3)*3,4,h-dy*.7)}c.globalAlpha=1}
  if(m>0)for(let i=0;i<34;i++){const q=(alea(i)+s*1.3)%1;carre(x+(alea(i+2)-.5)*190,y-6-62*q*m,2+2*alea(i+5),["#f4c87e","#d98f4a","#7d2f1c"][i%3],sin(q*PI)*m)}
  cercle(x,y,26*lis(.1,.5,s),9.5*lis(.1,.5,s),-s*1.6,"255,90,50",n*(1-lis(2.6,3,s)));
  const k=lis(1.15,1.75,s),o=1-lis(2.75,3.25,s);this.trombe(X,Y+12,s,k,o,0);
  // les ennemis sont soulevés et tournent
  const l=lis(1.55,1.95,s)*(1-lis(2.42,2.62,s));f.vs.forEach((v,i)=>{v.vol=l*(.55+.12*sin(s*8+i*2))})},
 devant(s,x,y,u,f){const[X,Y]=this.geo(f),d=u.face<0?-1:1,ex=x+d*13,ey=y-53,k=lis(1.15,1.75,s),o=1-lis(2.75,3.25,s);
  // la foudre rouge sur l'épée
  const e=max(0,1-abs(s-.68)/.2);if(e>0)foudre(ex+d*26,ey-120,ex,ey,floor(s*16),2.4,min(1,e*1.6),["200,20,24","255,96,60","255,236,210"]);const ch=lis(.62,.75,s)*(1-lis(1.25,1.5,s));if(ch>0){halo(ex,ey,20*ch,"255,60,40",.7*ch);for(let i=0;i<8;i++){const a=alea(i+floor(s*18))*6.3;carre(ex+cos(a)*13,ey+sin(a)*13,2,i%2?"#ffd8b0":"#ff5a3c",ch)}}
  // le sable part de l'épée vers la zone
  for(let i=0;i<60;i++){const q=(s-.85-alea(i)*.5)/.5;if(q<=0||q>=1)continue;const z=q*q*(3-2*q);carre(ex+(X-ex)*z+(alea(i+3)-.5)*26*sin(q*PI),ey+(Y-ey)*z-30*sin(q*PI)+(alea(i+7)-.5)*24*sin(q*PI),2+2*alea(i+2),["#f4c87e","#e2944a","#c4552a"][i%3],sin(q*PI)*1.4)}
  this.trombe(X,Y+12,s,k,o,1);
  if(k*o>0){for(let i=0;i<40;i++){const v=(alea(i)+s*.5)%1,a=s*(8-3*v)+i*2.4,r=(20+50*v)*(.5+.5*k);if(sin(a)>-.3)carre(X+cos(a)*r,Y+10-this.H*v*k+sin(a)*r*.3,2+2.5*alea(i+4),["#f4c87e","#8e2f1c","#3a1410"][i%3],k*o)}
   if(floor(s*7)%2===0&&s>1.5&&s<2.7)foudre(X+(alea(floor(s*7))-.5)*40,Y-this.H+6,X+(alea(floor(s*7)+4)-.5)*50,Y+6,floor(s*7),1.3,.95*o,["200,20,24","255,96,60","255,236,210"])}
  if(s>2.58&&!f.h){f.h=1;for(const v of f.vs){v.vol=0;touche(v,1,["#f4c87e","#e2944a","#8e2f1c"],24)}}
  if(s>2.95&&!f.n){f.n=1;for(const v of f.vs)E.annonce(v,{_dep:1})}
  // ils retombent ensablés : le sable leur serre les jambes
  const b=lis(2.6,2.8,s)*(1-lis(3.5,3.7,s));if(b>0)for(const v of f.vs){const[A,B]=pied(v.px,v.py);ell(A,B,14,5.5,"150,84,40",.9*b);ell(A,B-2,11,4,"222,160,88",.95*b);for(let i=0;i<3;i++){const a=s*6+i*2.1;c.strokeStyle=`rgba(255,220,150,${.9*b})`;c.lineWidth=1.6;c.beginPath();c.ellipse(A,B-3-i*4,13-i*2,4.5-i*.7,0,a,a+2.4);c.stroke()}}
  flash(max(0,1-abs(s-.68)/.12),"255,120,90",.42);flash(max(0,1-abs(s-2.6)/.1),"255,200,140",.24);E.shake(s>.62&&s<.85||s>1.3&&s<2.65)},
 fin(f){for(const v of f.vs)delete v.vol}},
// Sekhmet : l'Œil de Rê rougit derrière elle, elle aspire la chaleur du désert, puis son rugissement la rend en un torrent de feu qui change le sol en braise
sekhmet:{d:3500,R:1.32,
 geo(u,f){const[x,y]=pied(u.px,u.py),[dx,dy]=f.dir,h=abs(dx),d=u.face<0?-1:1,mx=x+(h?dx:d)*(h?13:9),my=y-36;return{x,y,mx,my,dx,dy,ax:x+dx*74,ay:h?y-12:y-12+dy*74}},
 q:(u,p)=>1.42+.2*(max(abs(p[0]-u.x),abs(p[1]-u.y))-1)+.05*abs(max(-1,min(1,(p[0]-u.x)*(p[1]-u.y)))),
 fond(s,x,y,u,f){const g=this.geo(u,f),T=E.T,n=lis(0,.4,s)*(1-lis(2.8,3.2,s));nuit(.56*n,"46,6,10");
  // le disque de l'Œil de Rê
  const k=lis(.05,.85,s)*(1-lis(2.6,3.05,s)),cy=y-58,p=E.reduce?0:sin(s*9)*1.5;if(k>0){rayons(x,cy,16,s*.3,150+40*lis(1.2,1.5,s),"255,96,40",.42*k);halo(x,cy,58*k,"255,70,30",.5*k);ell(x,cy,37*k+p,37*k+p,"255,150,60",.95*k);ell(x,cy,34*k+p,34*k+p,"206,30,28",k);ell(x,cy-4,27*k+p,26*k+p,"232,56,34",k);ell(x-5,cy-10,16*k,14*k,"250,98,48",.9*k)
   for(let i=0;i<20;i++){const a=i*PI/10+s*.5,h=6+6*alea(i+floor(s*12)),R=37*k;c.fillStyle=`rgba(255,${120+80*(i%2)},50,${.8*k})`;c.beginPath();c.moveTo(x+cos(a-.09)*R,cy+sin(a-.09)*R);c.lineTo(x+cos(a)*(R+h*k),cy+sin(a)*(R+h*k));c.lineTo(x+cos(a+.09)*R,cy+sin(a+.09)*R);c.fill()}}
  // les cases visées, puis la braise
  for(const q of f.ts){const X=q[0]*T+E.ox,Y=q[1]*T+E.oy,a=lis(.1,.4,s)*(1-lis(1.3,1.5,s)),b=lis(0,.15,s-this.q(u,q))*(1-lis(2.75,3.2,s));if(a>0){c.fillStyle=`rgba(255,110,60,${.3*a})`;c.fillRect(X+1,Y+1,T-2,T-2);c.strokeStyle=`rgba(255,170,90,${.95*a})`;c.lineWidth=1.5;c.strokeRect(X+2.5,Y+2.5,T-5,T-5)}
   if(b>0){c.fillStyle=`rgba(120,34,20,${.72*b})`;c.fillRect(X,Y,T,T);for(let i=0;i<11;i++){const z=.55+.45*sin(s*7+i*2+q[0]);c.fillStyle=`rgba(${i%3?"255,122,36":"255,206,96"},${z*b})`;c.fillRect(px(X+3+alea(i+q[0]*7)*24),px(Y+4+alea(i*3+q[1]*5)*24),2+3*alea(i+9),1.5)}}}
 },
 devant(s,x,y,u,f){const g=this.geo(u,f),R=this.R,T=E.T,{mx,my,dx,dy,ax,ay}=g,nx=dx?0:1,ny=dx?1:0;
  // elle aspire la chaleur
  if(s>.35&&s<R)for(let i=0;i<44;i++){const z=((s-.35)*1.5+alea(i)*1.2)%1.2/1;if(z>1)continue;const a=alea(i+3)*6.28,r=(26+62*alea(i+8))*(1-z)**1.4,o=lis(.35,.6,s);carre(mx+cos(a+z*2)*r,my+sin(a+z*2)*r*.8,1.5+1.5*alea(i+5),["#ffe9a8","#ffb040","#f0642c"][i%3],o*min(1,z*3))}
  const ch=lis(.7,R,s)*(1-lis(R,R+.12,s));if(ch>0){halo(mx,my,15*ch,"255,170,60",.7*ch);ell(mx,my,3.5*ch,3.5*ch,"255,250,214",ch)}
  // le torrent
  const o=lis(R,R+.3,s)*(1-lis(2.25,2.6,s)),L=lis(R,R+.42,s),fi=lis(2.2,2.6,s);if(o>0){const w=48*(.92+.08*sin(s*40)),pt=(v,e)=>{const D=fi*.8+(1-fi*.8)*v*L,b=4+(w-4)*D**1.15;return[mx+(ax-mx)*D+nx*b*e,my+(ay-my)*D+ny*b*e*.95]};
   for(const[e,col,al]of[[1,"176,30,18",.42],[.8,"232,84,26",.6],[.55,"255,158,46",.75],[.26,"255,238,170",.95]]){c.fillStyle=`rgba(${col},${al*o})`;c.beginPath();const N=12;for(let i=0;i<=N;i++){const[X,Y]=pt(i/N,e*(1+.16*sin(i*2.3-s*34)));i?c.lineTo(X,Y):c.moveTo(X,Y)}for(let i=0;i<=6;i++){const v=1-i/3,[X,Y]=pt(1+.1*(1-v*v)+.05*sin(i*3+s*40),e*v);c.lineTo(X,Y)}for(let i=N;i>=0;i--){const[X,Y]=pt(i/N,-e*(1+.16*sin(i*2.7-s*31)));c.lineTo(X,Y)}c.fill()}
   if(!E.reduce)for(let i=0;i<64;i++){const v=(alea(i)+s*(1.6+alea(i+2)))%1,[X,Y]=pt(v*1.08,(alea(i+6)-.5)*1.9);carre(X,Y-5*v,2+3*alea(i+4)*v,v<.35?"#fff6cc":v<.62?"#ffc04a":v<.85?"#f0682a":"#8a2a20",o)}}
  // l'onde du rugissement
  for(let i=0;i<4;i++){const z=(s-R-i*.17)/.55;if(z>0&&z<1){const a=Math.atan2(ay-my,ax-mx),r=8+62*z;c.strokeStyle=`rgba(255,244,204,${.85*(1-z)})`;c.lineWidth=2.5-1.5*z;c.beginPath();c.arc(mx,my,r,a-.62,a+.62);c.stroke()}}
  // flammes sur les cases, coups sur chaque victime
  for(const q of f.ts){const[X,Y]=pied(...q),z=s-this.q(u,q),b=lis(0,.12,z)*(1-lis(2.6,3.05,s));if(b>0)for(let i=0;i<5;i++){const h=(9+9*alea(i+floor(s*11)*3+q[0]))*b*(1-.35*lis(2,2.6,s)),X0=X-12+i*6+alea(i+q[1])*3,Y0=Y+3-(i%2)*7;for(const[e,col]of[[1,"#d8401e"],[.7,"#ff9a2e"],[.4,"#ffeaa0"]]){c.fillStyle=col;c.beginPath();c.moveTo(X0-3.6*e,Y0);c.quadraticCurveTo(X0-3.6*e,Y0-h*.5*e,X0+1.5*sin(s*14+i),Y0-h*e);c.quadraticCurveTo(X0+3.6*e,Y0-h*.5*e,X0+3.6*e,Y0);c.fill()}}}
  f.vus=f.vus||[];for(const v of f.vs)if(!f.vus.includes(v)&&s>this.q(u,[v.x,v.y])+.06){f.vus.push(v);touche(v,f.dmgV,["#ffeaa0","#ff9a2e","#d8401e"],26)}
  flash(max(0,1-abs(s-R-.03)/.12),"255,190,100",.4);E.shake(s>R&&s<2.2)}},
// Horus : l'Œil s'ouvre dans le ciel, ses deux ailes se déploient ; il monte dans le soleil, son ombre de faucon court sur le sol, puis il fond sur l'ennemi
horus:{d:3700,H:2.12,
 vol(f,u,s){const k1=lis(.85,1.35,s),k2=lis(1.78,this.H,s),A=f.from,B=f.to,d=Math.sign(f.tg.x-B[0])||Math.sign(f.tg.x-A[0])||(u.face<0?-1:1),w=s<1.7?0:1,q=k2*k2;
  u.px=w?B[0]-d*2.6*(1-q):A[0];u.py=w?B[1]:A[1];u.vol=w?3.6*(1-q):3.4*k1*k1+.12*sin(s*9)*lis(.5,.8,s)*(1-k1);u.al=w?lis(1.78,1.86,s):1-lis(1.18,1.34,s);u.face=w?d:Math.sign(f.tg.x-A[0])||u.face;return d},
 aile(X,Y,d,ang,e,al,loin){const i=IM[loin?"aile_loin":"aile"];if(!i||!i.complete||!i.width||al<=0||e<=0)return;c.save();c.imageSmoothingEnabled=false;c.globalAlpha=al;c.translate(px(X),px(Y));c.scale(d,1);c.rotate(ang);c.scale(e*.5,.5*(.55+.45*e));c.drawImage(i,-213,-154);c.restore()},
 ailes(s,u,al){const[X,Y0]=pied(u.px,u.py-u.vol),d=u.face<0?-1:1,o=lis(.35,.85,s)*(1-lis(2.55,2.95,s)),b=sin(s*(s<1.7?13:8))*.16*(1-lis(2.1,2.4,s)),p=s>1.7?lis(1.78,1.95,s)*(1-lis(2.05,2.3,s)):0;if(o<=0)return;this.aile(X-d*1,Y0-33,d,.85*o-.5-b*.8-p*.9,.92*o,al,1);this.aile(X-d*4,Y0-31,d,.28*o-.45-b-p*.75,o,al)},
 oeil(X,Y,k,ouv,al,e){if(k<=0||al<=0)return;c.save();c.translate(X,Y);c.scale(e,e);c.lineCap="round";c.lineJoin="round";const P=[[[-50,-20],[-24,-36],[14,-35],[52,-19]],[[-50,0],[-26,-20*ouv-2],[12,-20*ouv-2],[34,0],[58,4]],[[-50,0],[-26,17*ouv+1],[10,17*ouv+1],[34,0]],[[-4,15],[-3,26],[-7,40]],[[10,14],[20,30],[38,38],[52,32],[52,20],[42,19],[41,27]]];
  const tr=(w,col,a)=>{c.strokeStyle=`rgba(${col},${a*al})`;c.lineWidth=w;for(const L of P){const n=24,m=n*k;c.beginPath();for(let i=0;i<=m;i++){const t=i/n*(L.length-1),j=min(L.length-2,floor(t)),q=t-j,p0=L[max(0,j-1)],p1=L[j],p2=L[j+1],p3=L[min(L.length-1,j+2)],h=z=>.5*(2*p1[z]+(p2[z]-p0[z])*q+(2*p0[z]-5*p1[z]+4*p2[z]-p3[z])*q*q+(3*p1[z]-p0[z]-3*p2[z]+p3[z])*q*q*q);c.lineTo(h(0),h(1))}c.stroke()}};
  tr(15,OR,.16);tr(9,"30,22,60",.9);tr(5.5,"226,172,62",1);tr(1.8,"255,246,206",1);if(ouv>.2){c.save();c.scale(1,min(1,ouv));ell(-4,-1,14,14,"255,190,60",al);ell(-4,-1,9.5,9.5,"24,34,92",al);ell(-7,-4,3,3,"255,255,255",al);c.restore()}c.restore()},
 fond(s,x,y,u,f){this.vol(f,u,s);const n=lis(0,.4,s)*(1-lis(3,3.45,s)),A=pied(...f.from),B=pied(...f.to),V=pied(f.tg.x,f.tg.y),cx=(A[0]+V[0])/2,cy=max(52,min(A[1],V[1])-92),T=E.T;nuit(.55*n,"12,26,72");
  // le soleil se lève derrière l'Œil
  const so=lis(.2,.9,s)*(1-lis(2.5,3,s)),z=lis(1.45,1.7,s)*(1-lis(2.2,2.6,s));rayons(cx,cy,14,s*.35,190,OR,(.4+.3*z)*so);halo(cx,cy,64,"255,190,90",.42*so);ell(cx,cy,42,42,"255,206,110",.32*so);
  this.oeil(cx,cy,lis(.15,.75,s),lis(.55,.85,s)*(1-.9*max(0,1-abs(s-1.4)/.07)),1-lis(2.5,2.9,s),.8);
  // la portée, puis la proie
  const a=.36*lis(.05,.3,s)*(1-lis(.9,1.25,s));if(a>0)for(let j=-5;j<=5;j++)for(let i=-5;i<=5;i++)if((i||j)&&abs(i)+abs(j)<=5){c.fillStyle=`rgba(${OR},${a})`;c.fillRect((f.from[0]+i)*T+E.ox+3,(f.from[1]+j)*T+E.oy+3,T-6,T-6)}
  cercle(V[0],V[1],30-7*lis(1.2,1.9,s),12-3*lis(1.2,1.9,s),-s*2,s>1.2?"255,110,70":OR,n*lis(.7,1,s));
  // son ombre de faucon passe sur le sol
  const q=(s-1.3)/.5;if(q>0&&q<1){const X=A[0]+(V[0]-A[0])*q,Y=A[1]+(V[1]-A[1])*q,d=V[0]<A[0]?-1:1,b=5*sin(q*14);c.fillStyle=`rgba(4,8,28,${.62*sin(q*PI)})`;c.beginPath();c.moveTo(X+d*17,Y);c.quadraticCurveTo(X+d*9,Y-4,X+d*2,Y-4);c.quadraticCurveTo(X-d*8,Y-15-b,X-d*22,Y-18-b);c.quadraticCurveTo(X-d*12,Y-7,X-d*9,Y-2);c.lineTo(X-d*22,Y-4);c.lineTo(X-d*22,Y+4);c.lineTo(X-d*9,Y+2);c.quadraticCurveTo(X-d*12,Y+7,X-d*22,Y+18+b);c.quadraticCurveTo(X-d*8,Y+15+b,X+d*2,Y+4);c.quadraticCurveTo(X+d*9,Y+4,X+d*17,Y);c.fill()}
  const[SX,SY]=pied(u.px,u.py);if(u.vol>.05)ell(SX,SY,max(7,15-u.vol*2.4),max(2.5,5-u.vol*.7),"0,0,0",.42*u.al);
  // traînée de lumière du piqué
  const t=lis(1.78,this.H,s)*(1-lis(2.2,2.5,s));if(t>0){const d=u.face<0?-1:1,X0=B[0]-d*110,Y0=B[1]-150;for(const[w,col,al]of[[26,"255,190,80",.28],[13,"255,220,130",.55],[4,"255,252,230",.95]]){const[X,Y]=pied(u.px,u.py-u.vol),l=hypot(X-X0,Y-22-Y0)||1,nx=-(Y-22-Y0)/l*w/2,ny=(X-X0)/l*w/2;c.fillStyle=`rgba(${col},${al*t})`;c.beginPath();c.moveTo(X0,Y0);c.lineTo(X+nx,Y-22+ny);c.lineTo(X-nx,Y-22-ny);c.fill()}}
  this.ailes(s,u,u.al)},
 devant(s,x,y,u,f){const A=pied(...f.from),V=pied(f.tg.x,f.tg.y),H=this.H,v=f.tg;
  // le souffle de l'envol
  onde(A[0],A[1],(s-.85)/.5,54,BL,3);for(let i=0;i<16;i++){const q=(s-.85)/.6;if(q>0&&q<1)carre(A[0]+(i-7.5)*5*(1+1.4*q),A[1]-9*sin(q*PI)*alea(i),2.5-1.5*q,i%2?"#e8dcc0":"#b8a888",1-q)}
  if(s>H&&!f.h){f.h=1;touche(v,f.dmgV,["#fff6d8","#f2c14e","#3a62b8","#2fa39a"],40)}
  onde(V[0],V[1],(s-H)/.5,64,OR,3);onde(V[0],V[1],(s-H-.1)/.5,64,BL,2);const g=(s-H)/.3;if(g>0&&g<1)for(let i=0;i<8;i++){const a=i*PI/4+.2,r=8+30*g;c.strokeStyle=`rgba(255,240,180,${1-g})`;c.lineWidth=3-2*g;c.beginPath();c.moveTo(V[0]+cos(a)*r*.5,V[1]-18+sin(a)*r*.5);c.lineTo(V[0]+cos(a)*r,V[1]-18+sin(a)*r);c.stroke()}
  // des plumes d'or et de lapis retombent
  for(let i=0;i<14;i++){const q=(s-.7-alea(i)*1.7)/1.1;if(q>0&&q<1){const P=i%2?A:V,X=P[0]+(alea(i+5)-.5)*80+7*sin(q*7+i),Y=P[1]-64+62*q;c.save();c.globalAlpha=sin(q*PI);c.translate(px(X),px(Y));c.rotate(.9*sin(q*7+i)+.5);c.fillStyle="#16204e";c.fillRect(-1.75,-5.5,3.5,11);c.fillStyle=["#3a62b8","#2fa39a","#e2ae44"][i%3];c.fillRect(-1,-4.75,2,9.5);c.fillStyle="#fff0b4";c.fillRect(-.25,-4.75,.5,10);c.restore()}}
  flash(max(0,1-abs(s-1.33)/.1),"255,226,150",.3);flash(max(0,1-abs(s-H)/.12),"255,236,180",.45);E.shake(s>H&&s<H+.22);if(s>2.2){u.px=f.to[0];u.py=f.to[1]}},
 fin(f){delete f.u.vol;delete f.u.al}},
// Anubis : la pesée du cœur, comme dans le Livre des morts. Le cœur de l'ennemi quitte sa poitrine et monte sur la grande balance, face à la plume de Maât ; il est trop lourd
anubis:{d:3600,P:1.25,V:2.3,
 geo(x,y,f){const[X,Y]=pied(f.tg.x,f.tg.y),d=X<x?-1:1;return{X,Y,d,cx:(x+X)/2,by:min(max(y,Y),max(min(y,Y)-22,117)),get e(){return min(1,max(.5,(this.by-17)/98))}}}, // toute la balance reste sous la barre du haut
 // inclinaison du fléau : il hésite, puis le côté du cœur s'effondre
 inc(s){return s<this.P?0:s<1.9?.13*sin((s-this.P)*11)*(1-lis(1.55,1.9,s)):.34*lis(1.92,2.12,s)-.05*sin((s-2.12)*22)*(s>2.12?max(0,1-(s-2.12)/.35):0)},
 coeur(X,Y,k,al){if(al<=0)return;c.save();c.globalAlpha=al;c.translate(px(X),px(Y));c.scale(k,k);const f=(col,g)=>{c.fillStyle=col;c.beginPath();c.moveTo(0,8+g);c.bezierCurveTo(-13-g,0,-10-g,-10-g,-4,-8-g);c.quadraticCurveTo(0,-7-g,0,-4);c.quadraticCurveTo(0,-7-g,4,-8-g);c.bezierCurveTo(10+g,-10-g,13+g,0,0,8+g);c.fill()};f("#2a060c",1.6);f("#b3202c",0);c.fillStyle="#e8505a";c.beginPath();c.ellipse(-4,-3,2.6,3.2,-.4,0,7);c.fill();c.fillStyle="#ffd0c4";c.fillRect(-5,-5,1.5,1.5);c.fillStyle="#7a1420";c.fillRect(-1,-12,2.5,4);c.fillRect(2.5,-11,2,3);c.restore()},
 plume(X,Y,k,al){if(al<=0)return;c.save();c.globalAlpha=al;c.translate(px(X),px(Y));c.scale(k,k);const F=(col,g)=>{c.fillStyle=col;c.beginPath();c.moveTo(0,2);c.bezierCurveTo(-8-g,-6,-8-g,-26,-2,-32-g);c.bezierCurveTo(5,-37-g,12+g,-32,9+g,-26);c.bezierCurveTo(9+g,-14,7+g,-6,0,2);c.fill()};F("#2b3a58",1.5);F("#f4f8ff",0);c.strokeStyle="#9fb4d8";c.lineWidth=.9;c.beginPath();for(let i=0;i<7;i++){const y=-5-i*3.8;c.moveTo(.6+i*.25,y);c.lineTo(-5,y-3.5);c.moveTo(.6+i*.25,y);c.lineTo(7,y-3.5)}c.stroke();c.strokeStyle="#d9a43a";c.lineWidth=1.5;c.beginPath();c.moveTo(0,5);c.quadraticCurveTo(0,-14,3,-29);c.stroke();c.restore()},
 balance(s,g,k,al){const{cx,by,d}=g,H=88*k,a=this.inc(s)*d,L=47,top=by-H,bx=(q)=>[cx+cos(a)*L*q,top+10+sin(a)*L*q],N="#241608";c.save();c.globalAlpha=al;c.translate(cx,by);c.scale(1,g.e);c.translate(-cx,-by);
  const bar=(x,y,w,h,col="#e2ae44")=>{c.fillStyle=N;c.fillRect(px(x-1),px(y-1),w+2,h+2);c.fillStyle=col;c.fillRect(px(x),px(y),w,h);c.fillStyle="#fff0b4";c.fillRect(px(x),px(y),max(1,w*.28),h);c.fillStyle="#a06a1e";c.fillRect(px(x+w*.75),px(y),max(1,w*.25),h)};
  bar(cx-2.5,top+8,5,max(1,H-8));bar(cx-15,by-3,30,4);bar(cx-9,by-7,18,4);for(let i=0;i<3;i++){c.fillStyle=["#2f6fb8","#c03a2c","#2f8f86"][i];c.fillRect(px(cx-2.5),px(top+30+i*4),5,2)}
  // le petit chacal d'or posé en haut
  c.fillStyle=N;c.beginPath();c.arc(cx,top+10,6.5,0,7);c.fill();c.fillStyle="#f2c65a";c.beginPath();c.arc(cx,top+10,5,0,7);c.fill();c.fillStyle="#2f6fb8";c.beginPath();c.arc(cx,top+10,2.2,0,7);c.fill();
  c.fillStyle=N;c.beginPath();c.moveTo(cx-d*8,top+4);c.lineTo(cx-d*8,top-4);c.lineTo(cx-d*2,top-7);c.lineTo(cx-d*1,top-15);c.lineTo(cx+d*2,top-9);c.lineTo(cx+d*10,top-7);c.lineTo(cx+d*9,top-4);c.lineTo(cx+d*3,top-2);c.lineTo(cx+d*6,top+4);c.fill();c.fillStyle="#ffd35a";c.fillRect(px(cx+d*3-.7),px(top-7),1.5,1.5);
  for(const[w,col]of[[6,N],[3.6,"#e2ae44"],[1.1,"#fff0b4"]]){c.strokeStyle=col;c.lineWidth=w;c.lineCap="round";c.beginPath();const A=bx(-1),B=bx(1);c.moveTo(...A);c.lineTo(...B);c.stroke()}
  const O=[];for(const q of[-1,1]){const[X,Y]=bx(q),yb=Y+40*k;for(const w of[-1,0,1]){c.strokeStyle=N;c.lineWidth=1.8;c.beginPath();c.moveTo(X,Y);c.lineTo(X+w*15,yb);c.stroke();c.strokeStyle="#f2d27a";c.lineWidth=.8;c.stroke()}c.fillStyle=N;c.beginPath();c.ellipse(X,yb,19,9,0,0,PI);c.fill();c.fillStyle="#c8902e";c.beginPath();c.ellipse(X,yb,17.5,7.5,0,0,PI);c.fill();c.fillStyle="#fff0b4";c.beginPath();c.ellipse(X,yb,18,2.4,0,0,7);c.fill();c.fillStyle="#a06a1e";c.beginPath();c.ellipse(X,yb,15.5,1.4,0,0,7);c.fill();O.push([X,by+(yb-by)*g.e])}
  c.restore();return d>0?{pl:O[0],co:O[1]}:{pl:O[1],co:O[0]}},
 fond(s,x,y,u,f){const g=this.geo(x,y,f),{X,Y,cx,by}=g,n=lis(0,.4,s)*(1-lis(3,3.45,s)),k=lis(.3,.95,s),q=1-lis(2.85,3.2,s),T=E.T;nuit(.68*n,"8,10,30");
  // la salle du jugement : des colonnes dans l'ombre
  for(let i=0;i<8;i++){const w=20,xx=cx+(i<4?i-4:i-3)*46-w/2,m=lis(.02*i,.4+.04*i,s)*n,h=190*m;c.fillStyle=`rgba(40,34,74,${.62*m})`;c.fillRect(px(xx),px(by+18-h),w,h);c.fillStyle=`rgba(96,74,60,${.6*m})`;c.fillRect(px(xx-4),px(by+18-h),w+8,7);c.fillRect(px(xx-3),px(by+13),w+6,5);for(let j=0;j<4;j++){c.fillStyle=`rgba(${["214,160,62","60,120,190","190,70,50","214,160,62"][j]},${.42*m})`;c.fillRect(px(xx),px(by+30-h+j*4),w,2)}}
  // la portée au sol, puis l'ennemi jugé
  const a=.42*lis(.05,.3,s)*(1-lis(1,1.4,s));if(a>0)for(let j=-2;j<=2;j++)for(let i=-2;i<=2;i++)if((i||j)&&abs(i)+abs(j)<=2){c.fillStyle=`rgba(${OR},${a})`;c.fillRect((u.x+i)*T+E.ox+2,(u.y+j)*T+E.oy+2,T-4,T-4)}
  cercle(X,Y,24*lis(.4,.8,s),9.5*lis(.4,.8,s),s*1.5,s>2?"255,90,70":OR,n);
  if(k>0){rayons(cx,by-70,12,s*.3,150,OR,.34*k*q);halo(cx,by-60,66,OR,.26*k*q);f.pb=this.balance(s,g,k,k*q);this.plume(f.pb.pl[0],f.pb.pl[1]-1-14*(1-lis(.8,1.15,s)),.82*g.e,lis(.75,1,s)*q)}
  const z=lis(2.12,2.3,s)*(1-lis(2.7,3.1,s));if(z>0){const G=c.createLinearGradient(0,Y-170,0,Y);G.addColorStop(0,"rgba(255,214,100,0)");G.addColorStop(1,`rgba(255,226,150,${.6*z})`);c.fillStyle=G;c.fillRect(px(X-15),Y-170,30,172)}},
 devant(s,x,y,u,f){const g=this.geo(x,y,f),{X,Y}=g,v=f.tg,p=f.pb;if(!p)return false;
  // le cœur sort de la poitrine et monte sur le plateau
  const t=lis(.72,this.P,s),fin=1-lis(2.5,2.85,s),yo=Y-17,cx=p.co[0],cy=p.co[1]-8*g.e,hx=X+(cx-X)*t,hy=yo+(cy-yo)*t-30*sin(t*PI)*(1-t),b=1+.09*max(0,sin(s*15));
  if(s>.68&&s<this.P+.05){v.pose="touche";for(let i=0;i<18;i++){const w=t*i/18,X1=X+(cx-X)*w,Y1=yo+(cy-yo)*w-30*sin(w*PI)*(1-w);carre(X1+(alea(i)-.5)*3,Y1+(alea(i+4)-.5)*3,2,i%2?"#ffd76a":"#e8505a",.85)}}
  if(s>.68&&fin>0){halo(hx,hy,16,"255,70,60",.4*fin);this.coeur(hx,hy,(.62+(.92*g.e-.62)*t)*b,fin)}
  for(let i=0;i<16;i++){const q=(s-this.P)/.45;if(q>0&&q<1)carre(cx+(i-7.5)*2.6*(1+q),cy+6-14*sin(q*PI)*alea(i),2-q,"#ffe9a0",1-q)}
  // trop lourd : le jugement tombe
  if(s>this.V&&!f.h){f.h=1;touche(v,f.dmgV,["#ffe9a0","#e2ae44","#b3202c","#241608"],40)}
  onde(X,Y,(s-this.V)/.55,60,OR,3);onde(X,Y,(s-this.V-.1)/.55,60,"255,90,70",2);flash(max(0,1-abs(s-this.V)/.12),"255,222,140",.42);E.shake(s>2.1&&s<2.18||s>this.V&&s<this.V+.22);
  // son âme s'en va en poussière d'or
  for(let i=0;i<22;i++){const q=(s-this.V-.1-alea(i)*.4)/.9;if(q>0&&q<1)carre(X+(alea(i+3)-.5)*22+6*sin(q*6+i),Y-6-78*q,2.5-1.5*q,i%3?"#ffe9a0":"#ffffff",1-q)}}},
// Èṣù : le monde se coupe en deux, moitié rouge moitié noir ; il disparaît dans le carrefour et ressort près de l'autel
esu:{d:3000,A:1.45,B:1.85,R:"214,40,44",N:"22,18,28",
 porte(s,x,y,o){if(o<=0)return;const X=40*o,Y=16*o,r=s*2.6;for(let i=0;i<2;i++){c.fillStyle=`rgba(${i?this.N:this.R},.95)`;c.beginPath();for(let k=0;k<=16;k++){const a=r+i*PI+k*PI/16;c.lineTo(x+cos(a)*X,y+sin(a)*Y)}c.fill()}for(let i=0;i<2;i++){c.fillStyle=`rgba(${i?this.R:this.N},1)`;const a=r+PI/2+i*PI;c.beginPath();c.ellipse(x+cos(a)*X*.5,y+sin(a)*Y*.5,X*.16,Y*.16,0,0,7);c.fill()}ell(x,y,X,Y,"255,238,206",1,1.5);
  for(let i=0;i<16;i++){const a=-r*.6+i*PI/8,p=x+cos(a)*X*1.14,q=y+sin(a)*Y*1.14;ell(p,q,3,2.2,"120,96,72",o);ell(p,q-.4,2.4,1.6,"255,246,224",o);c.fillStyle=`rgba(96,70,54,${o})`;c.fillRect(p-1.5,q-.6,3,.7)}},
 helice(s,x,y,o,av){if(o<=0)return;for(let i=0;i<2;i++)for(const bord of[1,0])for(let k=0;k<44;k++){const h=k/44,a=i*PI+h*9-s*8;if(sin(a)>=0!==!!av)continue;const w=(1-h*.5)*8*o,R=(23-8*h)*o;c.globalAlpha=(1-h*h)*.95;if(bord){c.fillStyle="#f0dcb8";c.fillRect(px(x+cos(a)*R-w/2)-1,px(y-3-h*112*o+sin(a)*R*.32),w+2,6);continue}c.fillStyle=i?"#d6282c":"#16121c";c.fillRect(px(x+cos(a)*R-w/2),px(y-2-h*112*o+sin(a)*R*.32),w,4);if(k%4===0){c.fillStyle="#fff0d2";c.fillRect(px(x+cos(a)*R-.75),px(y-2-h*112*o+sin(a)*R*.32),1.5,1.5)}}c.globalAlpha=1},
 fond(s,x,y,u,f){const n=lis(0,.35,s)*(1-lis(2.6,3.1,s)),[dx,dy]=pied(...f.dest),k=f.pt=f.pt||[x,y,u.x,u.y];const sx=u.hide||f.back?pied(k[2],k[3])[0]:x,sy=u.hide||f.back?pied(k[2],k[3])[1]:y;
  if(n>0){const cx=f.back?dx:sx;c.fillStyle=`rgba(150,16,28,${.62*n})`;c.fillRect(-9,-9,max(0,cx+9),E.H+99);c.fillStyle=`rgba(8,6,14,${.7*n})`;c.fillRect(cx,-9,E.W+99,E.H+99);for(const[w,a]of[[7,.18],[3,.4],[1,1]]){c.fillStyle=`rgba(255,240,208,${a*n})`;c.fillRect(cx-w/2,-9,w,E.H+99)}}
  const o=lis(.2,.8,s)*(1-lis(this.A+.1,this.A+.4,s)),p=lis(this.A-.1,this.B,s)*(1-lis(2.55,2.95,s));
  if(o>0){const L=175*lis(.35,1,s)*(1-lis(this.A,this.A+.3,s));for(let i=0;i<4;i++){const a=PI/4+i*PI/2,X=cos(a),Y=sin(a)*.5,l=hypot(X,Y),nx=-Y/l,ny=X/l;for(const[w,col,al]of[[13,"255,240,208",.85],[11,i%2?this.R:this.N,1],[1,"255,240,208",.8]]){c.fillStyle=`rgba(${col},${al*o})`;c.beginPath();c.moveTo(sx+nx*w,sy+ny*w*.6);c.lineTo(sx+X*L+nx*w*.8,sy+Y*L+ny*w*.5);c.lineTo(sx+X*L-nx*w*.8,sy+Y*L-ny*w*.5);c.lineTo(sx-nx*w,sy-ny*w*.6);c.fill()}}this.porte(s,sx,sy,o);this.helice(s,sx,sy,lis(.55,1.25,s)*(1-lis(this.A,this.A+.25,s)),0)}
  if(p>0){this.porte(-s,dx,dy,p);this.helice(-s,dx,dy,lis(this.B-.25,this.B,s)*(1-lis(2.1,2.6,s)),0);onde(dx,dy,(s-this.B)/.5,60,"255,240,208",3);onde(dx,dy,(s-this.B-.1)/.5,60,this.R,3)}
  if(s>this.A&&s<this.B){const q=lis(this.A,this.B,s);for(let j=0;j<26;j++){const w=q-j*.012;if(w<0)continue;carre(sx+(dx-sx)*w+(alea(j)-.5)*10,sy-14+(dy-sy)*w-46*sin(PI*w)+(alea(j+7)-.5)*10,4-j*.12,j%2?"#d6282c":"#16121c",1);if(j<3)halo(sx+(dx-sx)*w,sy-14+(dy-sy)*w-46*sin(PI*w),10,"255,220,170",.4)}}},
 devant(s,x,y,u,f){const k=f.pt||[0,0,u.x,u.y],[sx,sy]=pied(k[2],k[3]),[dx,dy]=pied(...f.dest),A=this.A,B=this.B;
  if(s<A+.25)this.helice(s,sx,sy,lis(.55,1.25,s)*(1-lis(A,A+.25,s)),1);if(s>B-.25)this.helice(-s,dx,dy,lis(B-.25,B,s)*(1-lis(2.1,2.6,s)),1);
  if(s>A&&!f.gone){f.gone=1;E.burst(u.x*E.T+16,u.y*E.T+14,["#d6282c","#16121c","#fff0d2"],36);u.hide=true}if(s>B&&!f.back){f.back=1;u.x=u.px=f.dest[0];u.y=u.py=f.dest[1];u.hide=false;E.burst(u.x*E.T+16,u.y*E.T+14,["#d6282c","#16121c","#fff0d2"],40);if(E.panTo)E.panTo(u.x,u.y)}
  flash(max(0,1-abs(s-A)/.1),"255,236,204",.45);flash(max(0,1-abs(s-B)/.1),"255,236,204",.45);E.shake(s>B&&s<B+.18);const[cx,cy]=f.back?[dx,dy]:[sx,sy];
  if(s>.3&&s<2.7)for(let j=0;j<18;j++){const h=(j*17+s*70*(1+alea(j)))%130,X=cx+(alea(j)-.5)*130,Y=cy-130+h,w=abs(cos(s*7+j));c.globalAlpha=sin(PI*h/130);const co=(rx,ry,col)=>{c.fillStyle=col;c.beginPath();c.ellipse(X,Y,max(.6,rx*w),ry,0,0,7);c.fill()};co(3.6,5,"#7a5a42");co(2.9,4.3,"#fff6e0");if(w>.4){c.fillStyle="#6a4a38";c.fillRect(px(X-.4),px(Y-3),1,6)}c.globalAlpha=1}}},
// Ochosi : l'ofà, l'arc de la forêt, se dresse en lumière derrière lui ; la flèche ne peut pas manquer sa cible
ochosi:{d:2700,T:1.62,H:1.86,VERT:"150,226,96",
 geo(s,x,y,u,f){const[tx,ty]=pied(...f.at),X=x,Y=y-34,a=Math.atan2(ty-16-Y,tx-X);return{tx,ty:ty-16,X,Y,a}},
 fond(s,x,y,u,f){f.at=f.at||(f.tg?[f.tg.x,f.tg.y]:[u.x+3,u.y]);const n=lis(0,.4,s)*(1-lis(2.4,2.85,s)),{tx,ty,X,Y,a}=this.geo(s,x,y,u,f),m=lis(.25,.85,s),t=lis(.85,1.5,s)*(s<this.T?1:0),al=m*(1-lis(this.T+.25,this.T+.6,s)),v=s>this.T?sin((s-this.T)*60)*5*max(0,1-(s-this.T)/.3):0;nuit(.62*n,"8,26,18");
  for(let r=0;r<3;r++)for(let i=0;i<10;i++){const A=alea(i+r*17),k=lis(.05+.03*i,.75+.03*i,s)*(1-lis(2.3,2.7,s)),X1=x-172+i*38+r*13+10*A,b=y-16+r*9,h=(74+34*A-r*14)*k,co=["12,44,30","18,62,38","28,86,46"][r],q=2.5*sin(s*2+i);if(k<=.05)continue;c.fillStyle=`rgba(${["22,26,22","30,34,24","38,42,26"][r]},${.75*n})`;c.fillRect(px(X1-1.5),px(b-h),3,h);const f=(dx,dy,rx,ry)=>ell(X1+dx*k+q,b-h+dy*k,rx*k,ry*k,co,.8*n);
   if((i+r)%3===0){c.strokeStyle=`rgba(${co},${.95*n})`;c.lineWidth=3;for(let j=0;j<7;j++){const g=-PI+j*PI/6;c.beginPath();c.moveTo(X1,b-h);c.quadraticCurveTo(X1+cos(g)*14*k+q,b-h+sin(g)*14*k-5*k,X1+cos(g)*25*k+q,b-h+sin(g)*9*k+9*k);c.stroke()}}else{f(0,-4,20,10);f(-12,1,12,7);f(12,0,13,8);f(2,-10,12,7)}}
  cercle(x,y,34*lis(.1,.6,s),13*lis(.1,.6,s),s*1.5,this.VERT,n);
  if(al>0){halo(X,Y,60,this.VERT,.32*al);rayons(X,Y,10,s*.3,120,this.VERT,.3*al);c.save();c.translate(X,Y);c.rotate(a);const C=-16,R=54*m,ti=-10-20*t+v;for(const[w,col,o]of[[9,"40,110,50",.75],[5.5,this.VERT,1],[2,"246,255,220",1]]){c.strokeStyle=`rgba(${col},${o*al})`;c.lineWidth=w;c.lineCap="round";c.beginPath();for(let i=-12;i<=12;i++){const q=i/12,yy=R*q*(1-.08*t),xx=22*(1-q*q)*(1+.35*t)+(abs(q)>.82?(abs(q)-.82)*26:0)+C+8;c.lineTo(xx,yy)}c.stroke()}
   const xe=C+8+4.7;c.strokeStyle=`rgba(255,255,236,${.95*al})`;c.lineWidth=1.2;c.beginPath();c.moveTo(xe,-R*(1-.08*t));c.lineTo(ti,0);c.lineTo(xe,R*(1-.08*t));c.stroke();if(s<this.T&&s>.6)this.fleche(ti,lis(.6,.95,s),1.25);c.restore()}
  const g=lis(.9,1.25,s)*(1-lis(this.H,this.H+.25,s));if(g>0){for(const[r,w]of[[24-6*g,1.5],[17-5*g,1]])ell(tx,ty,r,r,"255,240,170",g,w);c.fillStyle=`rgba(255,240,170,${g})`;for(let i=0;i<4;i++){const b=i*PI/2+s*1.6;for(let k=11;k<27;k+=1.5)c.fillRect(px(tx+cos(b)*k),px(ty+sin(b)*k),1.5,1.5)}halo(tx,ty,24,"255,230,130",.4*g)}},
 fleche(x0,al,e){const L=62*e;c.globalAlpha=al;for(const[w,col]of[[5*e,"rgba(150,226,96,.5)"],[2.4*e,"#e6ffc4"]]){c.fillStyle=col;c.fillRect(x0,-w/2,L,w)}c.fillStyle="#f8ffe6";c.beginPath();c.moveTo(x0+L+14*e,0);c.lineTo(x0+L-2,-6*e);c.lineTo(x0+L+2,0);c.lineTo(x0+L-2,6*e);c.fill();c.fillStyle="#f2c14e";for(const g of[-1,1])for(let i=0;i<3;i++){c.beginPath();c.moveTo(x0+i*5*e,0);c.lineTo(x0-5*e+i*4*e,g*3.8*e);c.lineTo(x0+i*4*e-1,g*3.8*e);c.lineTo(x0+2.5*e+i*4*e,0);c.fill()}c.globalAlpha=1},
 devant(s,x,y,u,f){const{tx,ty,X,Y,a}=this.geo(s,x,y,u,f),T0=this.T,H=this.H;if(s>T0)f.tire=1;
  if(s>.35&&s<T0)for(let j=0;j<26;j++){const q=(alea(j)+s*.9)%1,b=j*2.4+q*5,R=78*(1-q);const X1=X+cos(b)*R,Y1=Y+sin(b)*R*.8;c.save();c.translate(X1,Y1);c.rotate(b+s*4);c.globalAlpha=sin(PI*q);c.fillStyle=["#96e260","#4f9a3c","#f2c14e"][j%3];c.beginPath();c.ellipse(0,0,3.6,1.6,0,0,7);c.fill();c.restore()}
  const q=(s-T0)/(H-T0);if(q>0&&q<1.35){const p=min(1,q),l=hypot(tx-X,ty-Y),d0=p*l,al=1-lis(1,1.35,q);c.save();c.translate(X,Y);c.rotate(a);const g=c.createLinearGradient(max(0,d0-170),0,d0,0);g.addColorStop(0,"rgba(150,226,96,0)");g.addColorStop(1,`rgba(214,255,160,${.75*al})`);c.fillStyle=g;c.beginPath();c.moveTo(max(0,d0-170),0);c.lineTo(d0,-11);c.lineTo(d0,11);c.fill();if(q<1)this.fleche(d0-74,1,1);c.restore()}
  const z=(s-H)/.6;if(z>0&&z<1){halo(tx,ty,44*(1-z)+10,"226,255,170",1-z);for(let j=0;j<34;j++){const b=j*2.4,R=(14+58*alea(j))*sqrt(z);c.save();c.translate(tx+cos(b)*R,ty+sin(b)*R*.8+26*z*z);c.rotate(b*3+z*9);c.globalAlpha=1-z;c.fillStyle=["#96e260","#4f9a3c","#f2c14e","#f8ffe6"][j%4];c.fillRect(-2.5,-1,5,2);c.restore()}for(let i=0;i<8;i++){const b=i*PI/4+.2;c.strokeStyle=`rgba(248,255,230,${1-z})`;c.lineWidth=2.5*(1-z);c.beginPath();c.moveTo(tx+cos(b)*8,ty+sin(b)*8);c.lineTo(tx+cos(b)*(16+40*z),ty+sin(b)*(16+40*z));c.stroke()}}
  onde(tx,ty+16,(s-H)/.5,48,"226,255,170",3);flash(max(0,1-abs(s-H-.02)/.09),"236,255,200",.4);E.shake(s>H&&s<H+.22);if(s>H&&f.tg&&!f.h){f.h=1;touche(f.tg,f.dmgV,["#f8ffe6","#96e260","#f2c14e"],30)}}},
heviosso:{d:2700,fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.6,3.1,s)),d=u.face<0?-1:1,[tx,ty]=pied(...f.at);nuit(.6*n,"14,16,40");belier(x,y,lis(.4,1,s)*(1-lis(2.5,2.95,s)),d,s>1.7,s);cercle(x,y,31,12,s*2,OR,n);
  const o=lis(.95,1.2,s)*(1-lis(2.4,2.7,s)),ex=x+d*31,ey=y-68.5;if(o>0){halo(ex,ey,22,OR,.6*o);ell(ex,ey,8,3.6*o,BL,1);c.fillStyle=`rgba(${BL},${.8*o})`;c.fillRect(ex-22*o,ey-.5,44*o,1)}
  const r=lis(1.15,1.4,s)*(1-lis(1.9,2.1,s));if(r>0){const q=lis(1.15,1.4,s),X=ex+(tx-ex)*q,Y=ey+(ty-9-ey)*q;for(const[w,col,a]of[[7,OR,.35],[1.5,BL,1]]){c.strokeStyle=`rgba(${col},${a*r})`;c.lineWidth=w;c.beginPath();c.moveTo(ex,ey);c.lineTo(X,Y);c.stroke()}}
  marque(tx,ty-9,lis(1.35,1.6,s),lis(1.35,1.5,s),E.t);onde(tx,ty-9,(s-1.4)/.6,34,OR,2)},
 devant(s,x,y,u){const d=u.face<0?-1:1;if(s>.5&&s<2.2){const g=floor(s*14);if(g%3<2)foudre(x+d*17+(alea(g)-.5)*14,y-110,x+d*17,y-58,g,1.6);halo(x+d*17,y-56,17,OR,.45)}E.shake(s>1.35&&s<1.6)}},
sakpata:{d:2700,fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.6,3.1,s));nuit(.46*n,"64,18,8");halo(x,y,95,TERRE,.34*n);for(let r=0;r<7;r++){const R=13+14*r,q=8+5*r;if(R<112*lis(.1,1,s))for(let j=0;j<q;j++){const a=2*PI*j/q+(r%2?1:-1)*s*.5,k=.5+.5*sin(s*9-r*1.1);carre(x+R*cos(a),y+R*.44*sin(a),1.5,"#fff4e0",(.45+.55*k)*n)}}},
 devant(s,x,y,u,f){const v=f.tg,[vx,vy]=pied(v.x,v.y),k=lis(.4,1.1,s),av=lis(1.4,1.85,s),dis=lis(1.9,2.4,s),X=x+(vx-x)*av,Y=y+(vy-y)*av,H=94*k*(1-.25*av);
  if(k>0&&dis<1)for(let j=0;j<260;j++){const h=alea(j)**.8,a=alea(j+999)*6.28+s*(12-5*h),R=(6+33*h**1.25)*(.72+.4*alea(j+50))*k+dis*40;if(alea(j+77)<dis)continue;const S=4.5*sin(h*7-s*8)*h;carre(X+S+R*cos(a),Y-H*h+R*.3*sin(a),1.5+(j%4===0)*.5,["#962c1e","#c64a2a","#ec9246","#fff4e0","#601c1c"][floor(alea(j+7)*5)],1)}
  const fi=lis(1.85,2.1,s)*(1-lis(2.9,3.3,s));if(fi>0){ell(vx,vy,15,6,TERRE,.5*fi);halo(vx,vy-16,21,"255,70,44",.5*fi);for(let j=0;j<11;j++){const h=(j*8.5+s*23)%37;carre(vx+11*sin(j*2.3+s*3),vy-h,1.5+(j%3===0)*.5,["#fff4e0","#f09c4c","#e2402c"][j%3],fi)}if(!f.h){f.h=1;v.flash=E.t;if(v.k)v.pose="touche";E.burst(v.x*E.T+16,v.y*E.T+14,["#fff4e0","#e2402c","#f09c4c"],26)}}E.shake(s>1.85&&s<2.05)}},
legba:{d:3000,fond(s,x,y,u,f){const n=lis(0,.45,s)*(1-lis(2.95,3.4,s)),r=lis(.1,.75,s)*(1-lis(2.6,3.1,s)),L=140*r;nuit(.6*n,"30,10,14");for(const[a,b,w,h]of[[x-L,y-9,2*L,18],[x-9,y-L,18,2*L]]){c.fillStyle=`rgba(206,58,40,${.26*r})`;c.fillRect(a,b,w,h)}
  c.fillStyle=`rgba(${OR},${.8*r})`;for(const d of [-9.5,8.5]){for(const g of [-1,1]){c.fillRect(g<0?x-L:x+9,y+d,max(0,L-9),1);c.fillRect(x+d,g<0?y-L:y+9,1,max(0,L-9))}}for(let i=0;i<7;i++)for(const[dx,dy]of[[1,0],[-1,0],[0,1],[0,-1]]){const d=(i*22+s*50)%150;if(d<L&&d>12)carre(x+dx*d-1.5,y+dy*d-1.5,3,"#fff4d6",.9*n)}
  const o=lis(.5,1.1,s),cl=lis(1.25,1.45,s)**2,fin=lis(2.2,2.6,s),bas=y-6,tr=s>1.45&&s<1.8&&!E.reduce?sin(s*90)*2:0;if(o>0&&fin<1){const q=1-fin;for(const g of [-1,1]){const X=x+g*(21.5+37*(1-cl))+tr;img("porte",X,bas,{bas:1,vis:o,sx:g<0?0:86,sw:86,al:q});ell(X,bas,26,3.5,OR,.5*q*(o<1?1:.35))}if(s>1.4){rayons(x,bas-46,9,s*.5,150,OR,.5*q);halo(x,bas-46,36,BL,.5*q)}}
  for(let i=0;i<f.ts.length;i++){const[g,h]=pied(...f.ts[i]),v=lis(2.1+i*.1,2.42+i*.1,s);if(v>0)img("porte_petite",x+(g-x)*v,bas+(h+1-bas)*v-14*sin(PI*v),{bas:1,e:1+(1-v)*1.6,al:v});onde(g,h,(s-2.42-i*.1)/.35,24,BL,2)}},
 devant(s,x,y){E.shake(s>1.45&&s<1.7);flash(max(0,1-abs(s-1.47)/.1),"255,240,206",.4);if(s>1.45&&s<2.1){const z=(s-1.45)/.65;for(let j=0;j<40;j++){const g=j%2?1:-1,v=.35+(j*17%23)/23;carre(x+g*(4+v*88*z**.6),y-2-(j*7%11)*4.5*z*(1-z)*1.6*v,2.5-2*z,["#ce9668","#965436","#f0ce96"][j%3])}}}},
gu:{d:2900,fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.6,3.05,s)),R=105*lis(.1,.9,s);nuit(.6*n,"24,10,8");halo(x,y,80,BRAISE,.3*n);
  for(const[w,col,a]of[[4.5,BRAISE,.3],[2.5,"150,34,16",1],[1.5,BRAISE,1],[.6,"255,226,150",1]]){c.strokeStyle=`rgba(${col},${a*n})`;c.lineWidth=w;c.beginPath();for(let j=0;j<11;j++){let a0=2*PI*j/11+alea(j)*.35,X=x,Y=y,d=0;c.moveTo(X,Y);for(let i=0;i<13&&d<R;i++){a0+=(alea(j*13+i)-.5);const g=4.5+4*alea(j+i*7);X+=cos(a0)*g;Y+=sin(a0)*g*.5;d+=g;c.lineTo(X,Y)}}c.stroke()}
  this.lames(s,x,y,0)},
 lames(s,x,y,av){const lev=lis(.4,.85,s),vol=lis(.9,1.3,s),HY=y-61,rot=.35*s+3.1*max(0,s-1)**1.5,q=vol*(1-lis(1.72,1.85,s));if(!av&&q>.6){const g=(q-.6)/.4;rayons(x,HY,14,rot*.5,130,BRAISE,.5*g);halo(x,HY,46,"255,214,120",.45*g);ell(x,HY,13*g,13*g,"110,34,20",1);ell(x,HY,9*g,9*g,"255,226,150",.9);ell(x,HY,12*g,12*g,"255,206,110",1,2)}
  if(s<1.85)for(let j=0;j<16;j++){const a=2*PI*j/16,dev=sin(a)>0&&vol<.3;if(dev!==!!av)continue;const gx=x+44*cos(a),gy=y+1+16*sin(a),b=a+rot,X=gx+(x+29*cos(b)-gx)*vol,Y0=gy-14+29*(1-lev),Y=Y0+(HY+29*sin(b)-Y0)*vol;let an=(b*180/PI+90-180)%360;an=((an+540)%360)-180;if(lev>.05)img("gubasa",X,Y,{ang:(180+(an+180>180?an-180+180:an+180)*0+an*vol)*PI/180,al:lev*(1-lis(1.75,1.85,s))})}},
 devant(s,x,y,u,f){this.lames(s,x,y,1);const T=E.T,co=1.95;if(s>1.72){for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++)if(dx||dy){const gx=x+dx*T,gy=y+dy*T,k=min(1,max(0,(s-1.72)/(co-1.72)))**2,fin=lis(2.45,2.85,s);img("gubasa",gx,gy-150+(134)*k,{e:1.3,al:min(1,k*3)*(1-fin)});onde(gx,gy,(s-co)/.45,20,OR,2);const z=(s-co)/.45;if(z>0&&z<1)for(let j=0;j<7;j++){const a=-.3-2.5*j/6;carre(gx+cos(a)*26*z,gy+sin(a)*26*z+17*z*z,2-1.5*z,["#783e28","#ff8428","#ffd678"][j%3])}}
   onde(x,y,(s-co)/.55,110,BL,3);flash(max(0,1-abs(s-co-.02)/.1),"255,226,176",.4);E.shake(s>co&&s<co+.3);if(s>co&&!f.h){f.h=1;for(const v of f.vs)touche(v,3,["#fff6dc","#ff8428","#c8322b"])}}
  for(let j=0;j<24;j++){const h=(j*20+s*50*(2+j%3))%85;if(s>.3&&s<2.7)carre(x+sin(j*3.7)*85,y+20-h,1+(j%5===0)*.5,j%2?"#ff8428":"#ffd678",.9)}}},
dan:{d:3000,fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.6,3.1,s));nuit(.52*n,"16,20,62");if(!E.reduce)for(let j=0;j<46;j++){const X=(j*71+s*100)%E.W,Y=(j*53+s*340)%E.H;c.strokeStyle=`rgba(170,196,240,${.4*n})`;c.lineWidth=.8;c.beginPath();c.moveTo(X,Y);c.lineTo(X-2,Y+7);c.stroke()}
  const L=f.ts,a=L[0],b=L[L.length-1],[ax,ay]=pied(...a),[bx,by]=pied(...b),h=a[1]===b[1]&&(L.length>1||a[1]===u.y),dx=Math.sign(a[0]-u.x),dy=Math.sign(a[1]-u.y),X0=ax-16*dx,Y0=ay-9-16*dy,X1=bx+16*dx,Y1=by-9+16*dy,k=lis(.45,1.25,s),lu=lis(1.35,1.75,s),z=lis(1.4,2.1,s);
  if(k>0){const H=(1-z)*(24+11*L.length)+z*(h?(L.length>2?5:2):0),R=.3+.7*lu;if(lu>0)rayons((X0+X1)/2,(Y0+Y1)/2-H,10,s*.3,120,"246,250,255",.3*lu*n);if(lu<1)arc(X0,Y0,X1,Y1,H,k,1,16,true);const p=arc(X0,Y0,X1,Y1,H,k,lu,17);if(lu<1){const q=arc(X0,Y0,X1,Y1,H,max(0,k-.04),0,1),an=Math.atan2(p[1]-q[1],p[0]-q[0]);const m=dx<0;img("dan_tete",p[0],p[1],{mir:m,ang:m?an-PI+.7*0:an-.0,al:1-lu})}onde(X1,Y1,(s-1.25)/.55,34,"246,250,255",2);onde(X0,Y0,(s-1.35)/.55,34,"246,250,255",2)}
  cercle(x,y,30,11.5,s*1.6,"150,196,255",n)},
 devant(s,x,y,u,f){if(s>1.3)for(let j=0;j<20;j++){const u0=(j*.381+s*.22)%1,q=f.ts[min(f.ts.length-1,floor(u0*f.ts.length))],[X,Y]=pied(...q);carre(X+(alea(j)-.5)*26,Y-14-((j*11+s*20)%22),1+(j%2)*.5,j%2?ARC[j%6]:"#f6faff",1-lis(2.7,3.2,s))}flash(max(0,1-abs(s-1.4)/.14),"246,250,255",.28);E.shake(s>1.25&&s<1.45)}},
mamiwata:{d:2300,fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.3,2.75,s)),o=lis(.05,.6,s)*(1-lis(2.3,2.75,s)),k=lis(.35,.95,s)*(1-lis(2.25,2.65,s));nuit(.6*n,"10,26,60");
  const X=15+59*o,Y=4.5+22*o;ell(x,y,X,Y,EAU,.85);for(let i=0;i<6;i++){const q=((i/6+s*.35)%1);ell(x,y,X*q,Y*q,CLAIR,.6*o,1)}ell(x,y,X,Y,ECUME,o,1.5);if(k<=0)return;rayons(x,y-58,9,s*.35,130,CLAIR,.36*k);halo(x,y-56,80,CLAIR,.22*k);
  const H=102.5*k,hv=80.5,ty=y-1-H;c.save();c.beginPath();c.rect(x-60,ty-2,120,H+3);c.clip();c.save();c.beginPath();c.ellipse(x+1,ty+53,25,40.5,0,0,7);c.clip();const g=c.createLinearGradient(0,ty,0,ty+100);g.addColorStop(0,"rgb(60,150,210)");g.addColorStop(1,"rgb(16,54,120)");c.fillStyle=g;c.fillRect(x-40,ty,80,110);c.strokeStyle=`rgba(${CLAIR},.6)`;c.lineWidth=1.5;for(let i=0;i<6;i++){c.beginPath();for(let a=-30;a<=30;a+=5)c.lineTo(x+a,ty+14+i*16+3*sin(a/8+s*5+i));c.stroke()}
  const F=E.figure(f.tg.k),r=lis(.95,1.25,s);if(F&&r>0){c.globalAlpha=r*.95;const w=F.hd||F,e=1.35*F.width/w.width;c.imageSmoothingEnabled=false;c.drawImage(w,x+1-F.footX*1.35+4*sin(s*9)*(1-r),ty+88-F.bottom*1.35,w.width*e,w.height*e);c.globalAlpha=.4;c.fillStyle="rgb(80,180,230)";c.fillRect(x-40,ty,80,110);c.globalAlpha=1}
  c.strokeStyle="rgba(190,236,250,.7)";c.lineWidth=4;c.beginPath();c.moveTo(x-8,ty+8);c.lineTo(x-30,ty+44);c.stroke();c.restore();img("miroir",x,ty+51,{});c.restore();
  const q=lis(.8,1,s)*(1-lis(1.5,1.8,s)),[tx,ty2]=pied(f.tg.x,f.tg.y);if(q>0){halo(tx,ty2-20,24,CLAIR,.5*q);for(let j=0;j<24;j++){const a=(j/24+s*.9)%1;carre(tx+(x-tx)*a,ty2-22+(y-50-ty2+22)*a-24*sin(a*PI),2-a,j%3?"#e8faff":"#70ccec",q)}}},
 devant(s,x,y,u){const d=u.face<0?-1:1;const o=lis(.4,.7,s)*(1-lis(2.2,2.5,s));if(o>0){const w=(7+2*sin(s*12))*o,X=x+d*15,Y=y-41;c.fillStyle=`rgb(${ECUME})`;c.fillRect(X-w,Y-.5,2*w,1);c.fillRect(X-.5,Y-w,1,2*w);c.fillRect(X-1.5,Y-1.5,3,3)}flash(max(0,1-abs(s-1.62)/.12),ECUME,.3)}},
mawulisa:{d:3000,fond(s,x,y,u,f){const n=lis(0,.4,s)*(1-lis(2.75,3.15,s)),so=f.so,ecl=lis(1.2,1.5,s),rev=lis(1.75,1.95,s),fin=lis(2.6,3.05,s),HY=y-64;nuit(.62*n,"18,16,44");cercle(x,y,64*lis(.05,.6,s),25*lis(.05,.6,s),s*1.6,s<1.75?ARG:so?OR:ARG,.8*n);if(s<1.75)cercle(x,y,50*lis(.05,.6,s),19*lis(.05,.6,s),-s*1.6,OR,.6*n);
  if(s<1.75){if(ecl>.5)rayons(x,HY,9,s*.8,100,OR,.55*ecl);for(const[k,q]of[["soleil",0],["lune",PI]]){const p=this.pos(s,q,x,y,ecl);if(p[2]<=0||ecl>0){halo(p[0],p[1],p[3]*2.6,k==="soleil"?OR:ARG,.45*n);img(k,p[0],p[1],{e:p[3]/13})}}if(ecl>.9){ell(x,HY,12.8,12.8,"26,20,46",.8);ell(x,HY,14.5,14.5,"255,240,184",.95,2);ell(x,HY,17.5,17.5,OR,.5,2);halo(x+9.5,HY-9.5,6,"255,255,255",.9)}}
  else{const g=rev*(1-fin),r=(13+13*rev)*(1-fin)+3.2*fin,col=so?OR:ARG;rayons(x,HY,11,s*.6,150,col,.55*g);halo(x,HY,r*2.4,col,.45*g);img(so?"soleil":"lune",x,HY,{e:r/13,al:1-lis(2.9,3.1,s)});for(const v of f.vs){const[a,b]=pied(v.x,v.y),q=lis(1.85,2.1,s)*(1-lis(2.5,2.8,s));c.fillStyle=`rgba(${so?"255,240,184":"236,242,255"},${.4*q})`;c.fillRect(a-7,b-150,14,150);ell(a,b,14,5,col,.55*q)}}},
 pos(s,q,x,y,e){const w=2*PI*(.35*s+1.15*s*s)+q,r=lis(0,.5,s),R=15+19*r;return[x+cos(w)*R*(1-e),y-33-10*r+(sin(w)*10*r)*(1-e)+(-21)*e,sin(w)*(1-e),3.2+2.8*r+7*e]},
 devant(s,x,y,u,f){const ecl=lis(1.2,1.5,s);if(s<1.75&&ecl===0)for(const[k,q]of[["soleil",0],["lune",PI]]){const p=this.pos(s,q,x,y,0);if(p[2]>0){halo(p[0],p[1],p[3]*2.6,k==="soleil"?OR:ARG,.4);img(k,p[0],p[1],{e:p[3]/13})}}
  flash(max(0,1-abs(s-1.77)/.1),"255,250,232",.45);const q=lis(1.85,2.1,s)*(1-lis(2.5,2.8,s));for(const v of f.vs){const[a,b]=pied(v.x,v.y);if(q>.1)for(let j=0;j<9;j++){const h=(j*8.5+s*40)%31;f.so?carre(a-10+j*2.5,b-h,1.5+(j%2)*.5,j%2?"#f68c2c":"#fff0b8",q):(carre(a-10+j*2.5,b-h,.5,"#ecf2ff",q),carre(a-10.5+j*2.5,b-h+.5,1.5,"#ecf2ff",q))}}
  if(s>1.95&&!f.h){f.h=1;for(const v of f.vs)if(f.so)touche(v,1,["#fff0b8","#f68c2c","#ffc854"]);else v.flash=E.t}for(let j=0;j<20;j++){const h=(j*14+s*30*(3+j%3))%65,a=j*2.4;if(s>.3&&s<2.7)carre(x+cos(a)*(20+j*18%50),y+sin(a)*17-h,1,j%2?"#fff0b8":"#ecf2ff",.9)}}}
};
const joue=(w,k,q)=>{E=q;c=q.ctx;const f=q.fx,u=f.u,[x,y]=pied(u.px==null?u.x:u.px,u.py==null?u.y:u.py),s=q.e/fx[k].d*3.2;c.save();fx[k][w](s,x,y,u,f);c.restore();const fini=q.e>fx[k].d;if(fini&&w==="devant"&&fx[k].fin)fx[k].fin(f);return fini};
window.FabulaVodun={fx,img:IM,sol(q){q.ctx.save();sol(q);q.ctx.restore()},orage(q){if(!q.orfx.length)return;q.ctx.save();orage(q);q.ctx.restore()},fond:(k,q)=>joue("fond",k,q),devant:(k,q)=>joue("devant",k,q)};
})();
