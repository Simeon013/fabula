// node film.js cle dossier : la Légende marche, attaque puis lance son pouvoir dans le vrai jeu ; horloge pilotée, 30 images par seconde
const {chromium}=require('playwright');const fs=require('fs');const [,,k,D]=process.argv;
const X={shango:{e:[[2,0],[3,0],[4,0]],pow:[2,0],t:"Foudre : 2 dégâts à tous les ennemis en ligne droite"},
ogun:{e:[[2,0]],a:[["shango",1,1],["oshun",0,-1]],pow:null,t:"Forge : ses alliés frappent plus fort, et leurs coups brûlent",suite:["shango",2,0]},
oshun:{e:[[2,0]],a:[["ogun",0,1]],bless:"ogun",pow:[0,1],t:"Eaux douces : rend 4 PV à un allié et le guérit"},
oya:{e:[[2,0],[1,1],[1,-1],[0,-1]],pow:null,t:"Ouragan : repousse et ralentit tous les ennemis autour d'elle"},
yemoja:{e:[[3,0]],a:[["ogun",1,1]],pow:[1,1],t:"Bras de la mère : un allié reçoit un bouclier de 4 PV"},
esu:{e:[[2,0]],pow:"autel",t:"Carrefour : se téléporte à côté d'un autel, avec +1 attaque"},
tano:{e:[[1,0],[3,0]],pow:[1,0],t:"Crue : la rivière déferle sur 3 cases, blesse et repousse tous ceux qu'elle croise"},
yaa:{e:[[2,0]],a:[["tano",0,2],[null,-1,1],["oya",-1,-1]],pow:null,t:"Guerre du Tabouret d'or : ses alliés à 2 cases gagnent +1 attaque et +1 déplacement"},
ochosi:{e:[[4,0]],pow:[4,0],t:"Flèche infaillible : 3 dégâts jusqu'à 5 cases, même derrière un bouclier"}}[k];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERR',e.message));await p.clock.install();
await p.goto('http://localhost:8765/');const run=async ms=>{for(let i=0;i<ms;i+=33)await p.clock.runFor(33)};await p.waitForTimeout(1200);await p.clock.pauseAt(Date.now()+60000);await run(1200);
await p.evaluate(([k,X])=>{const F=__fabula;window.LOG=[];for(const f of Object.keys(SFX))if(typeof SFX[f]==='function'){const o=SFX[f];SFX[f]=(...a)=>{if(window.REC)LOG.push([performance.now()-REC,f,a]);return o(...a)}}
const A=[k,...['shango','ogun','oshun','oya','yemoja'].filter(q=>q!==k)].slice(0,5);F.lancer(A,{ai:['gu','legba','sakpata','heviosso','dan'],first:'af'});F.setFog(false)},[k,X]);
await p.waitForTimeout(1500);await run(5000);
await p.evaluate(([k,X])=>{const F=__fabula,G=F.G,[x,y]=(()=>{let b=null,bs=-1e9;for(let y=4;y<F.map.length-4;y++)for(let x=5;x<F.map[0].length-7;x++){let s=0;for(const a of F.altars){const dx=a.x-x,dy=Math.abs(a.y-y);if(dx>-5&&dx<7&&dy<4)s-=10}for(const t in G.teams){const f=G.teams[t].foyer;if(f&&Math.abs(f.x-x)<7&&Math.abs(f.y-y)<4)s-=10}for(let i=-3;i<7;i++)for(let j=-3;j<4;j++)if(F.map[y+j][x+i].t==='grass')s+=.2;if(s>bs){bs=s;b=[x,y]}}return b})();window.P0=[x,y];G.units.length=0;for(let i=-3;i<7;i++)for(let j=-3;j<4;j++)if(F.map[y+j]&&F.map[y+j][x+i])F.map[y+j][x+i].t='grass';
const u=window.U=F.mkUnit('af',k,x-2,y);u.acted=u.moved=false;G.units.push(u);const EN=['gu','legba','sakpata','heviosso'];X.e.forEach(([i,j],n)=>{if(!n)i={yemoja:2,ochosi:3}[k]||1;const v=F.mkUnit('ak',EN[n],x+i,y+j);v.face=-1;G.units.push(v)});
(X.a||[]).forEach(([q,i,j])=>{const v=F.mkUnit('af',q,x+i,y+j);v.acted=v.moved=true;if(X.bless===q){v.pv=3;v.feu=1;v.feuPar='ak'}G.units.push(v)});F.deselect();F.zoomTest(k==='yaa'?1.55:1.9);F.centerOn(x+1,y)},[k,X]);
await run(600);
await p.evaluate(k=>{const d=document.createElement('div');d.id='titreFilm';const st=document.createElement('style');st.textContent='#conseil,#bulle{display:none!important}';document.head.append(st);d.style.cssText='position:fixed;left:50%;top:'+(k==='yaa'?590:78)+'px;transform:translateX(-50%);z-index:9999;background:#1c1410e6;color:#f7e3b0;border:2px solid #b98a3a;font:20px Georgia,serif;padding:8px 18px;border-radius:6px;white-space:nowrap;display:none';document.body.append(d);window.TX=t=>{d.textContent=t;d.style.display=t?'block':'none'}},k);
fs.rmSync(D,{recursive:true,force:true});fs.mkdirSync(D,{recursive:true});let n=0;await p.evaluate(()=>{window.REC=performance.now()});
const film=async ms=>{for(let i=0;i<ms;i+=33.333){await p.clock.runFor(n%3===2?34:33);await p.screenshot({path:`${D}/${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:88})}};
const ev=f=>p.evaluate(f,[k,X]);const pv=()=>p.evaluate(()=>JSON.stringify(__fabula.G.units.map(u=>[u.k,u.x,u.y,u.pv,u.bouclier||0])));
console.log(k,'début',await pv());
await film(700);await ev(()=>{const[x,y]=P0;__fabula.onTile(x-2,y)});await film(500);
await ev(()=>{const[x,y]=P0;__fabula.onTile(x,y)});await film(1700);
// attaque
await ev(([k,X])=>{const[x,y]=P0,G=__fabula.G;TX('Attaque');U.moved=false;U.dep=undefined;const e=X.e[0];window.EA=[x+e[0],y+e[1]];EA[0]=x+({yemoja:2,ochosi:3}[k]||1)});
await film(400);await ev(()=>{__fabula.deselect();U.moved=true;U.acted=false;__fabula.onTile(...P0)});await film(300);await ev(()=>__fabula.onTile(...EA));await film(200);await ev(()=>{if(!U.acted)__fabula.onTile(...EA)});await film(3000);
console.log(k,'après attaque',await pv());
await ev(()=>{TX('');U.acted=false;U.moved=true;U.cd=0;__fabula.deselect()});await film(500);
await ev(([k,X])=>{const F=__fabula,[x,y]=P0;TX(X.t);window.FINI=0;let t=X.pow;if(k==='shango')t=[x+1,y];else if(t==='autel'){const a=F.altars.slice().sort((p,q)=>Math.hypot(p.x-x,p.y-y)-Math.hypot(q.x-x,q.y-y)).find(q=>q.x>x)||F.altars[0];t=null;for(const[i,j]of[[-1,0],[0,1],[0,-1],[1,0]]){const c=F.map[a.y+j]&&F.map[a.y+j][a.x+i];if(c&&!t&&!F.G.units.some(v=>v.x===a.x+i&&v.y===a.y+j)){c.t='grass';t=[a.x+i,a.y+j]}}}else if(k==='ochosi')t=[...EA];else if(t)t=[x+t[0],y+t[1]];F.onTile(x,y);F.doPower(U,t).then(()=>FINI=1,e=>{console.error(e);FINI=1})});
for(let i=0;i<30;i++){await film(330);if(await p.evaluate(()=>FINI))break}await film(1500);
console.log(k,'après pouvoir',await pv());
if(X.suite){await ev(([k,X])=>{const F=__fabula;TX('Le coup de son allié brûle maintenant');const s=window.V=F.G.units.find(u=>u.k===X.suite[0]&&u.team==='af');const g=F.G.units.find(u=>u.team==='ak');if(g){g.x=s.x+1;g.y=s.y}s.acted=false;s.moved=true;window.EB=g&&[g.x,g.y];F.deselect();F.onTile(s.x,s.y)});await film(400);await ev(()=>EB&&__fabula.onTile(...EB));await film(200);await ev(()=>{if(EB&&!V.acted)__fabula.onTile(...EB)});await film(3000);console.log(k,'après allié',await pv())}
await film(400);fs.writeFileSync(D+'.json',JSON.stringify({dur:n/30,log:await p.evaluate(()=>LOG)}));console.log(k,n,'images');await b.close()})()
