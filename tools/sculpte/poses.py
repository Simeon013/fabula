"""Mouvements : poses clés (temps, pose) lissées, t de 0 à 1. 12 images par mouvement."""
from egypte import *
N=12
ANG=('lance','fl','fm') # directions : on tourne, en passant toujours par le haut ou l'avant, jamais à travers la main
def tourne(a,b,t):
    a,b=norme(a),norme(b);g=lambda v:(np.degrees(np.arctan2(v[1],v[0]))+90)%360-90;x=rad(g(a)*(1-t)+g(b)*t);z=a[2]*(1-t)+b[2]*t;r=np.sqrt(max(1-z*z,.01));return A(np.cos(x)*r,np.sin(x)*r,z)
def mel(a,b,t):return {k:tourne(a[k],b[k],t) if k in ANG else a[k]*(1-t)+b[k]*t for k in a}
def cles(K,t):
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:u=(t-a)/(b-a+1e-9);return mel(p,q,u*u*(3-2*u))
    return dict(K[-1][1])
def V_(k,**d):P=dict(R[k]);P.update(d);return P
def repos(k,t):
    a=2*np.pi*t;s=np.sin(a);r=R[k];return V_(k,respire=.45*s,hip=r['hip']+A(0,.12*s,0),pan=.35*np.sin(a-1),aile=.015+.015*np.sin(a-.6) if 'ailes_magie' not in FICHES[k] else 0.,nod=1.5*np.sin(a-.8),main_p=r['main_p']+A(0,.4*s,0),main_l=r['main_l']+A(0,.35*s,0),lc=r['lc']-.35*s,queue=1.3*np.sin(a-.5))
def marche(k,t):
    f=2*np.pi*t;C=FICHES[k];r=R[k];lg=C.get('tenue') in('robe','linceul');Lp=4.4 if lg else 6.4;c_=np.cos(f)
    def pied(ph,z):
        c,s=np.cos(ph),np.sin(ph);return A(Lp*c+.3,(2.2 if lg else 3.4)*max(0,-s),z),(26. if lg else 38.)*max(0,-c)*(1 if s<=.35 else .4)-16.*max(0,c)*(s<.2)
    zz=abs(r['pied_p'][2])-.3;p1,t1=pied(f,zz);p2,t2=pied(f+np.pi,-zz);arme=C.get('objet') in(lance,was,heka)
    P=V_(k,yaw=24.,pied_p=p1,pied_l=p2,tp=t1,tl=t2,hip=A(.4,r['hip'][1]-(.45 if lg else .8)+(.35 if lg else .55)*np.cos(2*f+np.pi),0),lean=r['lean']+(3 if lg else 5),twist=(-7 if lg else -11)*c_,pan=.9*np.sin(2*f),nod=2.,ty=5*c_,queue=3.2*np.sin(f),
      main_p=A(r['main_p'][0]*.4-.6-(4. if lg else 6.)*c_,18.6+.9*abs(c_),r['main_p'][2]-.6))
    if k=='osiris':P['fm']=A(-.55+.25*np.sin(2*f),-.8,0);P['main_p']=r['main_p']+A(0,.3*np.cos(2*f),0)
    if arme:P.update(main_l=r['main_l']+A(.9*c_,-.7+.4*np.cos(2*f),.2),lance=A(.16,1,0),lc=.5)
    else:P['main_l']=A(3.6+5.2*c_*(.55 if k in('seth','isis') else 1),r['main_l'][1]-1+.6*abs(c_),r['main_l'][2])
    if 'ailes' in C and 'ailes_magie' not in C:P['aile']=.05+.035*np.sin(2*f)
    return P
def _fente(k,**d):
    P=V_(k,yaw=20.,hip=A(5.4,16.6,0),lean=17.,twist=-20.,pied_p=A(-7.6,0,3),pied_l=A(12.2,0,-3),tp=26.,pan=-2.2,nod=8.,ty=8.,main_p=A(-3,20,10),queue=-3.);P.update(d);return P
def _recul(k,**d):
    P=V_(k,yaw=44.,hip=A(-3.4,18.6,0),lean=-5.,twist=16.,pied_p=A(-6.6,0,3.4),pied_l=A(4,0,-3),nod=-3.,pan=-.9,ty=-22.,queue=3.);P.update(d);return P
ATT={
 'horus':(_recul('horus',main_l=A(4.6,26.2,1.5),prise=1.,lance=A(1,.04,-.4),lc=-8.,aile=.16),
          _fente('horus',main_l=A(17.4,24.6,-2.5),prise=1.,lance=A(1,0,-.32),lc=-6.,aile=.4,lean=19.)),
 'anubis':(_recul('anubis',main_l=A(1.5,37,-3),prise=1.,ecart=8.,lance=A(-.6,.85,-.5),lc=-3.),
          _fente('anubis',main_l=A(15.8,25,-3),prise=1.,ecart=11.,lance=A(1,.12,-.3),lc=-5.)),
 'osiris':(_recul('osiris',main_l=A(7,27,-6.5),main_p=A(-5.5,34.5,9),fl=A(-.7,.7,0),fm=A(-.95,-.3,0),pied_p=A(-4.4,0,3),pied_l=A(3,0,-3),hip=A(-2,19.6,0)),
          _fente('osiris',twist=-26.,main_l=A(7,25,-9),main_p=A(15.5,27,3),fl=A(1,.25,0),fm=A(1,-.35,0),pied_p=A(-5.4,0,3),pied_l=A(7.4,0,-3),hip=A(2.8,18.7,0),lean=14.)),
 'seth':(_recul('seth',main_l=A(-1.,37.5,-4),lance=A(-.75,.65,0),main_p=A(3,24,10)),
         _fente('seth',main_l=A(15.6,20.5,-3),lance=A(.95,-.42,0),main_p=A(-6,23,11),lean=21.)),
 'sekhmet':(_recul('sekhmet',twist=26.,main_p=A(-7,33.5,9),main_l=A(7.5,24.5,-6)),
         _fente('sekhmet',twist=-34.,main_p=A(26,24,2),main_l=A(1,19,-10),lean=23.)),
 'sobek':(_recul('sobek',hip=A(-3,17.2,0),main_l=A(5,29,-9),main_p=A(-3,26,12),nod=-14.,gueule=34.,lean=-2.),
         _fente('sobek',hip=A(5,15.4,0),main_l=A(15,21,-7),main_p=A(9,18,10),nod=6.,gueule=2.,lean=27.,ty=-6.)),
 'isis':(_recul('isis',main_l=A(3.5,24,2),main_p=A(-2,24,8),pied_p=A(-4,0,2.6),pied_l=A(2.6,0,-2.4),hip=A(-1.8,19.7,0),lance=A(.2,1,0),lean=0.),
         _fente('isis',main_l=A(14.6,30,-4),main_p=A(-5,25,9),pied_p=A(-4.6,0,2.6),pied_l=A(5.4,0,-2.5),hip=A(1.8,19.2,0),lance=A(.35,1,0),lean=8.,tp=16.,nod=2.))}
def attaque(k,t):
    a,f=ATT[k];r=R[k];g=dict(f,hip=f['hip']+A(.5,-.2,0))
    if k=='sobek':return cles([(0,r),(.2,a),(.27,a),(.46,dict(f,gueule=36.,hip=a['hip']*.25+f['hip']*.75,nod=-8.)),(.55,f),(.68,g),(1,r)],t)
    return cles([(0,r),(.2,a),(.27,a),(.52,f),(.64,g),(1,r)],t)
def _sol(k,**d):P=V_(k);P.update(d);return P
bas=lambda k:_sol(k,yaw=44.,hip=R[k]['hip']+A(-.5,-3.6,0),lean=16.,pied_p=A(-3.6,0,3.4),pied_l=A(3.6,0,-3.2),nod=12.)
POU={
 'horus':_sol('horus',yaw=62.,hip=A(0,27.4,0),lean=-3.,pied_p=A(-3.2,6.6,2.8),pied_l=A(1.2,8.8,-2.6),tp=48.,tl=42.,main_p=A(4,22,14.5),main_l=A(5,39.5,-10),lance=A(.1,1,-.05),lc=-4.,aile=1.,nod=-6.),
 'isis':_sol('isis',yaw=60.,hip=A(-1,12.4,0),lean=-2.,pied_p=A(-9,.8,2.6),pied_l=A(3.6,0,-2.6),tp=62.,main_p=A(2,25.5,16),main_l=A(2,25.5,-16),lance=A(.05,1,0),aile=1.,nod=2.),
 'osiris':_sol('osiris',yaw=46.,lean=-3.,main_l=A(6.5,34,-8),main_p=A(7,31,8.5),lc=-3.,nod=-8.),
 'seth':_sol('seth',yaw=52.,lean=-6.,hip=A(0,19.6,0),pied_p=A(-4.4,0,4.6),pied_l=A(4.4,0,-4.4),main_l=A(3,41,-8),main_p=A(2,40,10),lance=A(.2,1,-.35),nod=-12.),
 'anubis':_sol('anubis',yaw=40.,lean=-2.,main_p=A(9.5,28.5,7.5),main_l=A(7,30,-8),nod=2.),
 'sekhmet':_sol('sekhmet',yaw=16.,hip=A(3.2,17,0),lean=30.,pied_p=A(-7,0,3),pied_l=A(9,0,-3),tp=22.,main_p=A(-7,22,10),main_l=A(-3,20,-10),nod=2.,queue=-3.),
 'sobek':_sol('sobek',yaw=22.,hip=A(3.4,16,0),lean=24.,pied_p=A(-7,0,4),pied_l=A(9.6,0,-4),tp=22.,main_p=A(12,24,9),main_l=A(14,27,-9),nod=-6.,gueule=44.,queue=2.)}
def pouvoir(k,t): # 4 images d'élan, puis 8 images en boucle
    i=t*N;v=POU[k];r=R[k];b=bas(k)
    if k=='sekhmet':b=_recul(k,main_p=A(-2,22,10),main_l=A(4,22,-8),lean=-10.,nod=-16.)
    if k=='sobek':b=_recul(k,hip=A(-2,17.4,0),nod=-10.,gueule=10.)
    if i<4:return cles([(0,r),(1.4,b),(1.7,b),(4.25,v)],i)
    a=2*np.pi*(i-4)/8;s,c=np.sin(a),np.cos(a);P=dict(v);P['pan']=.8*s;P['queue']=P['queue']+1.8*c
    if k=='isis':P['batt']=.7*c;P['main_p']=P['main_p']+A(0,.7*c,0);P['main_l']=P['main_l']+A(0,.7*c,0);P['respire']=.4*s
    elif k=='horus':
        d=A(0,1.0*s,0);P['batt']=.8*c-.1
        for q in('hip','pied_p','pied_l','main_p'):P[q]=P[q]+d
        P['main_l']=P['main_l']+d*.6
    elif k=='sobek':P['gueule']=[44,30,6,2,20,40,46,46][int(round(i-4))%8]*1.;P['hip']=P['hip']+A([0,1.2,2,2,1,0,0,0][int(round(i-4))%8],0,0)
    elif k=='sekhmet':P['hip']=P['hip']+A(.3*np.sin(4*a),0,0)
    else:P['respire']=.5*s;P['main_p']=P['main_p']+A(0,.5*s,0);P['main_l']=P['main_l']+A(0,.4*s,0)
    return P
def touche(k,t):
    r=R[k];lg=FICHES[k].get('tenue') in('robe','linceul');c=dict(r);c.update(yaw=46.,hip=A(-4.8,r['hip'][1]-2.4,0) if not lg else A(-3.4,19.2,0),lean=-22.,twist=14.,pied_p=A(-8.6,0,3.2) if not lg else A(-5.6,0,3),pied_l=A(3.4,1.8,-3) if not lg else A(1,1.2,-2.6),tl=-22.,main_p=A(-9,28,13),main_l=A(5.4,28.5,-8),nod=-20.,pan=2.4,queue=4.,gueule=24. if k=='sobek' else 0.)
    if FICHES[k].get('objet') in(lance,was,heka):c.update(lance=A(-.34,1,0),lc=0.)
    if k=='horus':c['aile']=.3
    return cles([(0,r),(.16,c),(.36,c),(1,r)],t)
F=dict(repos=repos,marche=marche,attaque=attaque,pouvoir=pouvoir,touche=touche);ORDRE=list(F)
def pose(k,m,t):return F[m](k,t)
