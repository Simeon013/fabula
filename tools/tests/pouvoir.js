// node tools/tests/pouvoir.js cle dossier [frappe] : le vrai pouvoir (ou la vraie attaque) d'une Légende dans le vrai jeu, sur terrain dégagé -> dossier/pv_<cle>.png + dégâts
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');const [,,k,D,mode='']=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:700}});p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));await p.goto('http://localhost:8765/');await p.waitForTimeout(1500);
const r=await p.evaluate(async([k,mode])=>{const F=__fabula,D=m=>new Promise(r=>setTimeout(r,m)),A=[k,...['heviosso','gu','dan','sakpata','legba'].filter(q=>q!==k)].slice(0,5);F.lancer(A,{ai:['anubis','isis','seth','sobek','sekhmet'],first:'af'});F.setFog(false);await D(1500);const G=F.G,x=9,y=9;G.units.length=0;for(let i=-3;i<6;i++)for(let j=-3;j<4;j++)if(F.map[y+j]&&F.map[y+j][x+i])F.map[y+j][x+i].t='grass';
const u=F.mkUnit('af',k,x,y),v=F.mkUnit('ak','anubis',x+(mode?1:2),y);G.units.push(u,v);u.acted=u.moved=false;F.deselect();F.centerOn(x,y);await D(400);window.AV=[u.pv,v.pv];window.FINI=0;
if(mode){F.onTile(x,y);await D(200);F.onTile(x+1,y);setTimeout(()=>{F.onTile(x+1,y)},150);setTimeout(()=>window.FINI=1,2500)}else F.doPower(u,[x+1,y]).then(()=>window.FINI=1,e=>{console.error(e);window.FINI=1});return[F.ecran(x,y),F.ecran(x+1,y)]},[k,mode]);
await p.addStyleTag({content:'#partie>*:not(canvas#jeu){visibility:hidden!important}'});const T=r[1][0]-r[0][0],clip={x:Math.max(0,r[0][0]-T*2.5),y:Math.max(0,r[0][1]-T*3.8),width:T*7,height:T*5};const d=D+'/pv_'+k+mode;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});let n=0,f=0;const t0=Date.now();
while(Date.now()-t0<9000&&f<5){await p.screenshot({path:`${d}/${String(n++).padStart(3,'0')}.png`,clip});if(await p.evaluate(()=>window.FINI))f++}
console.log(k,mode,n,'images ; PV avant',JSON.stringify(await p.evaluate(()=>window.AV)),'après',JSON.stringify(await p.evaluate(()=>__fabula.G.units.map(u=>[u.k,u.pv]))));await b.close();
execSync(`python3 -c "
from PIL import Image;import glob
L=sorted(glob.glob('${d}/*.png'));m=12;L=[L[int(i*(len(L)-1)/(m-1))] for i in range(m)];a=Image.open(L[0]);w,h=a.size;W=Image.new('RGB',(w*4,h*3))
for i,f in enumerate(L):W.paste(Image.open(f),(i%4*w,i//4*h))
W.thumbnail((1700,1300));W.save('${d}.png')"`)})()
