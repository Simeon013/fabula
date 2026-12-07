// Images de l'aide : scènes mises en place sur une carte fixe, capturées en 400×224 (PNG).
// Usage : serveur sur http://localhost:8765 puis node tools/aide_images.js <dossier>, et conversion en webp vers img/aide/.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const pg=await b.newPage({viewport:{width:1280,height:800},deviceScaleFactor:1});const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.addInitScript(()=>{localStorage.setItem('fabula-aide','vue');localStorage.setItem('fabula-premiere','1');localStorage.setItem('fabula-nparties','9')});
await pg.goto('http://localhost:8765/index.html');await pg.waitForTimeout(700);
const OUT=process.argv[2]||'aide',W=400,H=224,Z=1;
await pg.evaluate(()=>{const F=__fabula;F.show('partie');const r=Math.random;Math.random=()=>0.37;F.newGame(['shango','oya','yemoja','ogun','oshun'],{});Math.random=r;F.setFog(false);F.computeVis()});await pg.waitForTimeout(1500);
await pg.addStyleTag({content:'#conseil,#journal,.mini,.zoom,#roster,#bulle,.haut,#bas,#tour,#bandeau,#banner{visibility:hidden!important}'});
await pg.evaluate(Z=>__fabula.zoomTest(Z),Z);
const crop=async(nom,x,y,dx=0)=>{await pg.evaluate(([x,y])=>__fabula.centerOn(x,y),[x,y]);await pg.waitForTimeout(1000);const [cx,cy]=await pg.evaluate(([x,y])=>__fabula.ecran(x,y),[x,y]);await pg.screenshot({path:`${OUT}/${nom}.png`,clip:{x:Math.round(cx-W/2+dx),y:Math.round(cy-H/2),width:W,height:H}})};
const place=async(L)=>pg.evaluate(L=>{const F=__fabula,G=F.G;for(const u of G.units){u.x=u.px=-9;u.y=u.py=-9;u.oubli=99}for(const [k,t,x,y,face] of L){const u=G.units.find(u=>u.team===t&&(k?u.k===k:!u.k)&&u.x===-9);u.x=u.px=x;u.y=u.py=y;u.moved=u.acted=false;u.oubli=0;if(face)u.face=face}F.select(null);F.computeVis()},L);
const sel=k=>pg.evaluate(k=>{const F=__fabula;F.select(F.G.units.find(u=>u.k===k))},k);
// 1 gagner : siège du Foyer adverse (22,15), solidité basse
await place([['shango','af',21,15,1],['oya','af',23,16,-1],[null,'af',21,16,1],[null,'ak',23,14,-1]]);await pg.evaluate(()=>{__fabula.G.teams.ak.foyer.str=2});await crop('gagner',22,14.7);
// 2 autels : Oya sélectionnée, le grand autel (13,9) à sa portée
await place([['oya','af',11,9,1],[null,'af',10,9,1]]);await sel('oya');await crop('autels',12.5,8.8);
// 3 bouger : Shango sélectionné, deux soldats collés
await place([['shango','af',11,6,1],[null,'af',10,6,1],[null,'af',11,7,1]]);await sel('shango');await crop('bouger',12,6.2);
// 4 combattre : Shango en mode pouvoir, Tano et un soldat alignés
await place([['shango','af',11,11,1],['tano','ak',13,11,-1],[null,'ak',14,11,-1],[null,'af',11,12,1]]);await sel('shango');await pg.waitForTimeout(200);
await pg.evaluate(()=>document.querySelector('#btns [data-g="pouvoir"]').click());await pg.waitForTimeout(300);await crop('pouvoirs',12.5,11);await pg.evaluate(()=>__fabula.select(null));
// 5 foyer : ton Foyer (4,3) prêt à invoquer
await place([[null,'af',5,4,1],['yemoja','af',3,4,1]]);await pg.evaluate(()=>{__fabula.G.teams.af.off=20});await crop('foyer',4,2.8);
// 6 terrain : Yemoja sélectionnée près de la rivière, du gué, des collines
await place([['yemoja','af',10,7,-1]]);await sel('yemoja');await crop('terrain',8.3,6.3);
console.log('errs',errs);await b.close()})();
