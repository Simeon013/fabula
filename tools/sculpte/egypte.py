from corps import *
FICHES=dict(
 horus=dict(peau='peau',tete=faucon,objet=lance,ailes=('lapis','turq','or','nuit'),oeil='faucon'),
 isis=dict(fem=1,peau='p_isis',cou_h=.4,cou_x=-.5,tenue='robe',tissu='azur',haut='azur',plis=.06,pan=('or','rouge'),tete=cou,objet=ankh,ailes=('azur','or','rouge','lapis'),ailes_magie=1,ailes_plat=1,oeil=0),
 osiris=dict(peau='vert',cou_h=.4,cou_x=-.5,tenue='linceul',tissu='lin',haut='lin',plis=0,pan=('turq','or'),tete=cou,objet=heka,objet2=fleau,collier=('or','lapis','or','rouge'),oeil=0),
 seth=dict(peau='sang',tissu='noir',plis=.1,pan=('rouge','or'),tete=seth,objet=khopesh,collier=('or','noir','or','rouge'),dos=cape,oeil=(255,226,90)),
 anubis=dict(peau='ebene',tissu='or',plis=.16,pan=('lapis','or'),tete=chacal,objet=was,collier=('or','lapis','or','turq'),oeil=(255,205,60)),
 sekhmet=dict(fem=1,peau='fauve',tenue='courte',tissu='rouge',haut='rouge',plis=.08,pan=('or','lapis'),tete=lionne,collier=('or','turq','or','lapis'),dos=queue_lionne,oeil=(255,240,150),bras=1.12,jambes=1.12),
 sobek=dict(peau='croco',ventre='ventre',torse=1.2,bras=1.36,jambes=1.2,tissu='lapis',pan=('or','rouge'),tete=croco,collier=('or','rouge','or','lapis'),dos=queue_croco,oeil=(255,214,60)))
R=dict(horus=base(),isis=base(yaw=30.,pied_p=A(-1.7,0,2.4),pied_l=A(1.9,0,-2.3),main_l=A(7.6,25,-6.2),main_p=A(-.6,18.8,7.6),lance=A(.1,-1,0)),
 osiris=base(pied_p=A(-1.7,0,2.6),pied_l=A(2,0,-2.5),main_l=A(8.4,26,-6.6),main_p=A(4.6,27,6.4)),
 seth=base(lean=6.,main_l=A(9,20.5,-7),lance=A(.75,.62,.0),main_p=A(-3.4,19.2,10.4)),anubis=base(yaw=36.,lean=0.,pied_p=A(-2.2,0,3),pied_l=A(2.4,0,-2.9),main_l=A(9,28.5,-6.6),lc=0.),
 sekhmet=base(lean=7.,main_l=A(8.4,22.5,-6.4),main_p=A(1.6,20.6,9.2),pied_p=A(-3.4,0,2.6),pied_l=A(3.2,0,-2.5)),
 sobek=base(lean=9.,hip=A(0,18.8,0),main_l=A(9.6,20.6,-8.2),main_p=A(2.,18.6,12),pied_p=A(-3.8,0,3.8),pied_l=A(3.6,0,-3.6)))
