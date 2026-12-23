// Vignettes du mémo du terrain (Aide) : une case de chaque sorte, capturée dans le jeu.
// Usage : serveur sur http://localhost:8765 puis node tools/tuiles_aide.js <fichier.png>, conversion en webp vers img/aide/tuiles.webp.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:800}});
await p.goto('http://localhost:8765/');await p.waitForTimeout(700);
const u=await p.evaluate(async()=>{const E=FabulaEcole,F=__fabula,L=".fghdcrm";E.lancer({carte:[...L].map(c=>c.repeat(3)).join("|").split("|").flatMap(r=>[r+"....",r+"...."]).slice(0,16),unites:[],clair:true},{});
 const c=E.cours,s=F.base(),T=s.t,o=document.createElement('canvas');o.width=320;o.height=40;const g=o.getContext('2d');g.imageSmoothingEnabled=false;[...L].forEach((_,i)=>g.drawImage(s.cv,(c.X0+1)*T,(c.Y0+i*2)*T,T,T,i*40,0,40,40));return o.toDataURL()});
require('fs').writeFileSync(process.argv[2],Buffer.from(u.split(',')[1],'base64'));await b.close()})();
