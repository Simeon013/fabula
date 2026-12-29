"""Mouvements : poses clés (temps, pose) lissées, t de 0 à 1. 12 images par mouvement."""
from egypte import *
from akan import *
from orishas import *
from orishas2 import *
from vodun import *
FICHES.update(AKAN);R.update(RA);FICHES.update(ORISHAS);R.update(RO);FICHES.update(ORISHAS2);R.update(RO2);FICHES.update(VODUN);R.update(RV)
HAMPES=(lance,was,heka,lance_fer,crochu,houe,balai) # armes longues tenues debout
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
    a=2*np.pi*t;s=np.sin(a);r=R[k];return V_(k,respire=.45*s,hip=r['hip']+A(0,.12*s,0),pan=.35*np.sin(a-1),aile=r['aile']+.015+.015*np.sin(a-.6) if 'ailes_magie' not in FICHES[k] else 0.,nod=1.5*np.sin(a-.8),main_p=r['main_p']+A(0,.4*s,0),main_l=r['main_l']+A(0,.35*s,0),lc=r['lc']-.35*s,queue=1.3*np.sin(a-.5),pu=r['pu']+A(1.1*np.sin(a),.9*np.sin(a+1),0),pd=r['pd']+A(.9*np.sin(a+2.2),.7*np.sin(a+3),0))
def marche(k,t):
    f=2*np.pi*t;C=FICHES[k];r=R[k];lg=C.get('tenue') in('robe','linceul');Lp=4.4 if lg else 6.4;c_=np.cos(f)
    def pied(ph,z):
        c,s=np.cos(ph),np.sin(ph);return A(Lp*c+.3,(2.2 if lg else 3.4)*max(0,-s),z),(26. if lg else 38.)*max(0,-c)*(1 if s<=.35 else .4)-16.*max(0,c)*(s<.2)
    zz=abs(r['pied_p'][2])-.3;p1,t1=pied(f,zz);p2,t2=pied(f+np.pi,-zz);arme=C.get('objet') in HAMPES
    P=V_(k,yaw=24.,pied_p=p1,pied_l=p2,tp=t1,tl=t2,hip=A(.4,r['hip'][1]-(.45 if lg else .8)+(.35 if lg else .55)*np.cos(2*f+np.pi),0),lean=r['lean']+(3 if lg else 5),twist=(-7 if lg else -11)*c_,pan=.9*np.sin(2*f),nod=2.,ty=5*c_,queue=3.2*np.sin(f),
      main_p=A(r['main_p'][0]*.4-.6-(4. if lg else 6.)*c_,18.6+.9*abs(c_),r['main_p'][2]-.6))
    if k=='osiris':P['fm']=A(-.55+.25*np.sin(2*f),-.8,0);P['main_p']=r['main_p']+A(0,.3*np.cos(2*f),0)
    if arme:P.update(main_l=r['main_l']+A(.9*c_,-.7+.4*np.cos(2*f),.2),lance=A(.16,1,0),lc=.5)
    else:P['main_l']=A(3.6+5.2*c_*(.55 if k in('seth','isis') else 1),r['main_l'][1]-1+.6*abs(c_),r['main_l'][2])
    if 'ailes' in C and 'ailes_magie' not in C:P['aile']=.05+.035*np.sin(2*f)
    if k=='sasabonsam':P.update(aile=.14+.06*np.sin(2*f),main_l=A(10+4*c_,17.4,-8.4),main_p=A(4-5*c_,15.2,11),nod=-12.)
    if k=='anansi':P.update(pu=r['pu']+A(3*c_,2*np.sin(f),0),pd=r['pd']+A(-3*c_,-2*np.sin(f),0))
    if k in('asase','oshun'):P['main_l']=r['main_l']+A(.3*c_,-.6,0)
    if k=='ogun':P.update(lance=A(.9,-.3+.12*c_,0),main_l=r['main_l']+A(1.6*c_,.4*abs(c_),0))
    if k=='oya':P['main_p']=r['main_p']+A(-3.6*c_-.6,.6*abs(c_),0);P['fl']=A(.72,-.7+.16*c_,.1);P['danse']=.22+.08*np.sin(2*f)
    if k=='yemoja':P['main_p']=r['main_p']+A(-.8*c_,.3*abs(c_),0)
    if k=='ochosi':P['main_l']=r['main_l']+A(1.2*c_,-.6+.4*abs(c_),0);P['lance']=A(.3,1,0)
    if k=='shango':P['main_l']=r['main_l']+A(1.5*c_,-.6+.5*abs(c_),0)
    if k=='heviosso':P['main_l']=r['main_l']+A(1.3*c_,-.5+.5*abs(c_),0)
    if k=='legba':P.update(main_l=r['main_l']+A(1.*c_,.4*abs(c_),0),lean=4.)
    if k=='gu':P.update(main_l=r['main_l']+A(1.4*c_,-.4+.4*abs(c_),0),main_p=r['main_p']+A(-3.*c_-.6,.6*abs(c_),0))
    if k=='mamiwata':P.update(main_l=r['main_l']+A(.4*c_,-.3,0),main_p=r['main_p']+A(-.6*c_,.3*np.sin(2*f),0),queue=1.8*np.sin(f),onde=2.*np.cos(f),danse=.2,hip=r['hip']+A(.8,.4*np.sin(f),0),lean=2.,twist=-3*c_,pied_p=r['pied_p'],pied_l=r['pied_l'],pan=1.2*np.sin(f))
    if k=='mawulisa':P.update(main_l=r['main_l']+A(.4*c_,.3*np.sin(2*f),0),main_p=r['main_p']+A(-.4*c_,.3*np.sin(2*f),0))
    return P
def _sol(k,**d):P=V_(k);P.update(d);return P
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
         _fente('isis',main_l=A(14.6,30,-4),main_p=A(-5,25,9),pied_p=A(-4.6,0,2.6),pied_l=A(5.4,0,-2.5),hip=A(1.8,19.2,0),lance=A(.35,1,0),lean=8.,tp=16.,nod=2.)),
 'tano':(_recul('tano',main_l=A(-4,33.5,-6),main_p=A(10,30.5,7),lance=A(1,.1,-.06),lc=-1.),
         _fente('tano',main_l=A(17,31,-3.5),main_p=A(-5,22,11),lance=A(1,-.2,-.06),lc=-7.,lean=20.)),
 'yaa':(_recul('yaa',hip=A(-2.4,17.4,0),twist=24.,main_l=A(1.5,19.5,-7),lance=A(.62,-.78,0),main_p=A(8,27,7),lean=8.),
        _fente('yaa',main_l=A(15.2,29.5,-3.5),lance=A(.86,.5,0),main_p=A(-7,21,10),lean=10.,hip=A(4.6,17.8,0),pied_l=A(11,0,-3))),
 'sasabonsam':(_recul('sasabonsam',hip=A(-3.6,14.6,0),lean=26.,aile=.55,batt=.7,main_p=A(-2,18,13),main_l=A(7,22,-11),nod=-22.),
        _fente('sasabonsam',hip=A(4,25,0),lean=-30.,twist=0.,pied_p=A(18.5,15.5,3),pied_l=A(19,21,-3),tp=-48.,tl=-48.,aile=.95,batt=-.6,main_p=A(-6,30,14),main_l=A(4,37,-12),nod=-14.,ty=0.)),
 'anansi':(_recul('anansi',hip=A(-3.2,17.2,0),lean=6.,main_p=A(-1,22,10),main_l=A(7,25,-8),pu=A(-10,25,10),pd=A(-20,10,10)),
        _fente('anansi',lean=22.,main_p=A(-3,18,11),main_l=A(1,18,-10),pu=A(21,13,2.5),pd=A(19,4.5,3))),
 'asase':(_recul('asase',main_p=A(-7,27,10),pied_p=A(-4,0,2.6),pied_l=A(2.6,0,-2.4),hip=A(-1.8,19.7,0),main_l=A(5,23.6,-3.6),lean=0.,twist=22.),
        _fente('asase',main_p=A(15.5,30.5,4),main_l=A(6.4,22.6,-5),pied_p=A(-4.6,0,2.6),pied_l=A(5.4,0,-2.5),hip=A(1.8,19.2,0),lean=9.,tp=16.,nod=0.,twist=-24.)),
 'shango':(_recul('shango',yaw=26.,hip=A(-3,16.2,0),lean=8.,main_l=A(1.5,34.5,-3),prise=1.,ecart=5.,lance=A(-.6,.8,0)),
        _fente('shango',hip=A(6.4,13.8,0),lean=30.,main_l=A(18.,17.5,-2.5),prise=1.,ecart=6.,lance=A(.95,-.32,0),nod=-6.)),
 'ogun':(_recul('ogun',yaw=24.,hip=A(-3,17.4,0),twist=34.,lean=8.,main_l=A(.5,25.,6),lance=A(-.3,.2,.9),main_p=A(-7,22,9)),
        _fente('ogun',yaw=22.,twist=-30.,lean=12.,main_l=A(16.8,27.,-5),lance=A(1,-.02,-.12),main_p=A(-7,24,10),hip=A(4.8,17,0),pied_l=A(11.4,0,-3.4))),
 'oya':(_recul('oya',yaw=10.,twist=18.,main_p=A(-7.5,25,11),fl=A(-.35,.95,.3),main_l=A(8,27,-6),hip=A(-2.6,17.8,0)),
        _fente('oya',yaw=377.,twist=-26.,lean=11.,main_p=A(16.,27.,4),fl=A(1,.08,0),main_l=A(-6,26,-11),hip=A(4,17.4,0),pied_l=A(10,0,-3),danse=.8)),
 'yemoja':(_recul('yemoja',yaw=24.,ouvre=1.,main_p=A(-4.,31,10.5),fl=A(-.45,1,0),main_l=A(8,25,-7),pied_p=A(-4,0,2.8),pied_l=A(2.6,0,-2.6),hip=A(-1.8,19.7,0),lean=-3.,twist=20.),
        _fente('yemoja',ouvre=1.,main_p=A(14.6,27,5),fl=A(.95,.42,0),main_l=A(-3,22,-10),pied_p=A(-4.6,0,2.8),pied_l=A(5.4,0,-2.7),hip=A(1.8,19.2,0),lean=9.,tp=16.,nod=2.,twist=-26.)),
 'esu':(_recul('esu',yaw=26.,hip=A(-3.4,17,0),main_l=A(3.4,24.6,-1),prise=1.,ecart=4.5,lance=A(.55,.84,0),lc=0.,lean=2.),
        _fente('esu',yaw=26.,hip=A(4.6,14.2,0),lean=30.,main_l=A(16.4,17.5,-2.5),prise=1.,ecart=10.,lance=A(.94,-.3,0),lc=-1.,nod=-14.)),
 'heviosso':(_recul('heviosso',yaw=24.,twist=24.,lean=-4.,main_l=A(-3.6,33.,-5),lance=A(-.75,.66,0),main_p=A(6,25,9)),
        _fente('heviosso',yaw=22.,twist=-24.,lean=17.,main_l=A(16.4,26.,-4),lance=A(.98,-.1,0),main_p=A(-6,21.5,10),hip=A(4.8,16.8,0))),
 'sakpata':(_recul('sakpata',yaw=24.,main_l=A(4.8,29.,-1.6),prise=1.,ecart=4.,lance=A(-.3,1,0),lc=-3.,pied_p=A(-4,0,2.8),pied_l=A(2.8,0,-2.6),hip=A(-1.8,19.4,0),lean=-3.),
        _fente('sakpata',yaw=22.,main_l=A(14.4,20.5,-3),prise=1.,ecart=9.,lance=A(.95,-.1,0),lc=-5.,pied_p=A(-5,0,2.8),pied_l=A(6.4,0,-2.7),hip=A(2.4,17.6,0),lean=22.,tp=16.,nod=6.)),
 'legba':(_recul('legba',yaw=24.,hip=A(-2.6,16.8,0),lean=6.,twist=22.,main_l=A(-1.,27.,-6),lance=A(-.7,.7,0),main_p=A(5,23,8)),
        _fente('legba',yaw=22.,twist=-22.,lean=22.,main_l=A(14.6,20.,-4),lance=A(.96,.2,0),main_p=A(-7,20,9),hip=A(4,16.6,0),pied_l=A(10,0,-3),nod=-4.)),
 'mamiwata':(_sol('mamiwata',yaw=24.,hip=A(-4.4,26.,0),lean=-9.,twist=16.,main_l=A(3.4,36.,-5),main_p=A(-2.,28,11),queue=1.6,onde=-1.,danse=.05,nod=-3.),
        _sol('mamiwata',yaw=20.,hip=A(3.6,24.6,0),lean=13.,twist=-20.,main_l=A(17.4,27.5,-4),main_p=A(-7.,25.,11),queue=-1.8,onde=1.4,danse=.5,ouvre=1.,nod=4.)),
 'gu':(_recul('gu',yaw=24.,twist=22.,lean=4.,main_l=A(1.6,31.5,-4),lance=A(-.5,.86,0),prise=1.,ecart=2.6,hip=A(-3,17.8,0)),
        _fente('gu',yaw=22.,twist=-22.,lean=15.,main_l=A(16.,22.,-3),lance=A(.97,-.1,0),prise=1.,ecart=2.4,hip=A(4.8,17,0))),
 'mawulisa':(_recul('mawulisa',yaw=24.,ouvre=.5,main_l=A(3.6,25,-4),main_p=A(2.6,23.6,8),pied_p=A(-3.6,0,2.4),pied_l=A(2.4,0,-2.3),hip=A(-1.4,19.8,0),lean=-3.,nod=0.),
        _fente('mawulisa',yaw=22.,ouvre=1.,main_l=A(14.4,27.5,-4),main_p=A(-9.4,25.,9),pied_p=A(-4.4,0,2.5),pied_l=A(4.8,0,-2.4),hip=A(1.4,19.4,0),lean=5.,tp=14.,nod=0.,twist=-16.)),
 'dan':None,'ochosi':None,
 'oshun':(_recul('oshun',main_l=A(4.,33,-1),main_p=A(-1.,27,9),pied_p=A(-4,0,2.6),pied_l=A(2.6,0,-2.4),hip=A(-1.8,19.7,0),lance=A(-.12,1,0),lean=-4.),
        _fente('oshun',main_l=A(14.2,31.,-4),main_p=A(-8,31,9),pied_p=A(-4.6,0,2.6),pied_l=A(5.4,0,-2.5),hip=A(1.8,19.2,0),lance=A(.28,1,0),lean=7.,tp=16.,nod=0.,twist=-22.))}
def attaque(k,t):
    if k=='ochosi': # encocher, bander, lâcher
        r=R[k];v=dict(yaw=44.,ty=-30.,lean=0.,pied_p=A(-5.6,0,3.6),pied_l=A(6.,0,-3.4),hip=A(-.6,19.4,0),fl=A(1,.02,0))
        a=_sol(k,**v);a.update(main_l=A(9.5,26,-6.),main_p=A(5.6,24.5,3.),lance=A(.04,1,0),fleche=1.)
        b=dict(a);b.update(main_l=A(12.4,30.2,-6.2),main_p=A(-1.6,30.6,6.6),lance=A(0,1,0),corde=1.,lean=-3.,nod=0.)
        c=dict(b);c.update(corde=0.,fleche=0.,main_p=A(-6.4,30.4,9.),lean=-4.)
        a0=dict(a,main_p=A(-3.6,32,8.5),main_l=A(9.6,22.5,-6.4),fleche=0.) # la main prend une flèche dans le carquois
        return cles([(0,r),(.1,a0),(.2,a),(.36,b),(.44,b),(.4401,dict(b,fleche=0.,corde=0.)),(.5,c),(.66,c),(1,r)],t)
    a,f=ATT[k];r=R[k];g=dict(f,hip=f['hip']+A(.5,-.2,0))
    if k=='shango': # il saute, puis la hache tombe avec lui
        sa=_fente(k,hip=A(1.6,25.5,0),lean=4.,twist=0.,pied_p=A(-5.5,7.5,3),pied_l=A(6.5,9,-3),tp=40.,tl=10.,main_l=A(5,43,-3),prise=1.,ecart=6.,lance=A(-.25,1,0),nod=0.);return cles([(0,r),(.18,a),(.24,a),(.37,sa),(.53,f),(.66,g),(1,r)],t)
    if k=='oya':return cles([(0,r),(.18,a),(.22,a),(.5,f),(.66,g),(1,dict(r,yaw=r['yaw']+360))],t)
    if k=='esu':return cles([(0,r),(.2,a),(.27,a),(.5,f),(.58,f),(.76,dict(f,hip=A(-2.,17,0),lean=4.,main_l=A(8.,22,-3),lance=A(.9,.42,0),pied_l=A(6.,0,-3),nod=-4.)),(1,r)],t) # il croche la cheville, puis tire
    if k=='sobek':return cles([(0,r),(.2,a),(.27,a),(.46,dict(f,gueule=36.,hip=a['hip']*.25+f['hip']*.75,nod=-8.)),(.55,f),(.68,g),(1,r)],t)
    return cles([(0,r),(.2,a),(.27,a),(.52,f),(.64,g),(1,r)],t)
def _sol(k,**d):P=V_(k);P.update(d);return P
bas=lambda k:_sol(k,yaw=44.,hip=R[k]['hip']+A(-.5,-3.6,0),lean=16.,pied_p=A(-3.6,0,3.4),pied_l=A(3.6,0,-3.2),nod=12.)
POU={
 'heviosso':_sol('heviosso',yaw=24.,lean=-5.,hip=A(0,18.6,0),pied_p=A(-5.4,0,4.8),pied_l=A(5.4,0,-4.6),main_l=A(9.6,38.5,-7),lance=A(.5,.86,0),main_p=A(8.6,20.5,10.),nod=-10.),
 'sakpata':_sol('sakpata',yaw=24.,hip=A(0,20.4,0),lean=-3.,main_l=A(9.6,33.5,-7.4),lance=A(.05,1,0),lc=0.,main_p=A(5.4,33.,12.),pied_p=A(-3.4,0,2.8),pied_l=A(3.4,0,-2.7),nod=-6.),
 'legba':_sol('legba',yaw=24.,lean=-2.,hip=A(0,19.2,0),main_l=A(11.4,31.,-6),lance=A(.1,1,0),main_p=A(11.8,25.5,7.4),pied_p=A(-3.6,0,3.2),pied_l=A(4,0,-3),nod=-6.),
 'mamiwata':_sol('mamiwata',yaw=20.,hip=A(-1.,33.,0),lean=-5.,main_l=A(11.4,42.,-8),main_p=A(-10.4,38.,11),danse=.55,ouvre=1.6,nod=-5.),
 'gu':_sol('gu',yaw=20.,hip=A(0,17.6,0),lean=6.,pied_p=A(-5.4,0,4),pied_l=A(5.4,0,-3.8),main_l=A(12.6,28.5,-7),lance=A(1,.06,0),main_p=A(-9.6,26.,10),fl=A(-1,.06,0),nod=2.),
 'mawulisa':_sol('mawulisa',yaw=20.,ouvre=1.,hip=A(0,24.4,0),lean=-1.,pied_p=A(-1.2,4.2,2.2),pied_l=A(1.4,3.6,-2.2),tp=26.,tl=20.,main_l=A(10.4,36.,-7),main_p=A(-9.6,35.4,8.6),nod=-2.),
 'oya':_sol('oya',yaw=34.,hip=A(0,27.5,0),lean=-6.,pied_p=A(-5.4,8.6,2.8),pied_l=A(1.6,10.4,-2.6),tp=52.,tl=44.,main_p=A(12.5,41.,4.),fl=A(.42,1,0),main_l=A(8.6,33,-12.5),nod=-8.,danse=1.,pan=-1.4),
 'yemoja':_sol('yemoja',yaw=24.,ouvre=1.,lean=-4.,main_p=A(-5.5,36.,12.5),fl=A(-.3,1,0),main_l=A(12.4,27.5,-8.6),nod=-3.),
 'esu':_sol('esu',yaw=40.,hip=A(0,20.5,0),lean=4.,pied_p=A(6.4,16.6,-3.4),pied_l=A(6.4,15.4,3.4),main_l=A(8.,42.,-8.),lance=A(0,1,0),lc=1.5,main_p=A(6.6,22.4,8.6),nod=-2.),
 'ochosi':_sol('ochosi',yaw=44.,ty=-30.,hip=A(-1.4,12.6,0),lean=-6.,pied_p=A(-9,.8,3),pied_l=A(5.6,0,-3.2),tp=62.,main_l=A(11.6,25.6,-6.4),main_p=A(-2.4,22.2,6.6),lance=A(-.24,1,0),fl=A(1,.2,0),corde=1.,fleche=1.,nod=-8.),
 'horus':_sol('horus',yaw=62.,hip=A(0,27.4,0),lean=-3.,pied_p=A(-3.2,6.6,2.8),pied_l=A(1.2,8.8,-2.6),tp=48.,tl=42.,main_p=A(4,22,14.5),main_l=A(5,39.5,-10),lance=A(.1,1,-.05),lc=-4.,aile=1.,nod=-6.),
 'isis':_sol('isis',yaw=60.,hip=A(-1,12.4,0),lean=-2.,pied_p=A(-9,.8,2.6),pied_l=A(3.6,0,-2.6),tp=62.,main_p=A(2,25.5,16),main_l=A(2,25.5,-16),lance=A(.05,1,0),aile=1.,nod=2.),
 'osiris':_sol('osiris',yaw=46.,lean=-3.,main_l=A(6.5,34,-8),main_p=A(7,31,8.5),lc=-3.,nod=-8.),
 'seth':_sol('seth',yaw=52.,lean=-6.,hip=A(0,19.6,0),pied_p=A(-4.4,0,4.6),pied_l=A(4.4,0,-4.4),main_l=A(3,41,-8),main_p=A(2,40,10),lance=A(.2,1,-.35),nod=-12.),
 'anubis':_sol('anubis',yaw=40.,lean=-2.,main_p=A(9.5,28.5,7.5),main_l=A(7,30,-8),nod=2.),
 'sekhmet':_sol('sekhmet',yaw=16.,hip=A(3.2,17,0),lean=30.,pied_p=A(-7,0,3),pied_l=A(9,0,-3),tp=22.,main_p=A(-7,22,10),main_l=A(-3,20,-10),nod=2.,queue=-3.),
 'sobek':_sol('sobek',yaw=22.,hip=A(3.4,16,0),lean=24.,pied_p=A(-7,0,4),pied_l=A(9.6,0,-4),tp=22.,main_p=A(12,24,9),main_l=A(14,27,-9),nod=-6.,gueule=44.,queue=2.),
 'tano':_sol('tano',yaw=44.,hip=A(0,20,0),lean=10.,pied_p=A(-7,6.5,4),pied_l=A(7.5,5.5,-4),main_l=A(-2,37,-7),lance=A(1,-.16,-.06),lc=-2.,main_p=A(11.5,31,8),nod=2.),
 'yaa':_sol('yaa',yaw=30.,lean=-3.,hip=A(.6,19.4,0),pied_p=A(-5,0,3.4),pied_l=A(5,0,-3.2),main_l=A(13,33.5,-5),lance=A(1,.3,0),main_p=A(4.6,27.5,5.4),nod=-7.),
 'sasabonsam':_sol('sasabonsam',yaw=42.,hip=A(-1,26,0),lean=34.,pied_p=A(-10,15,3.4),pied_l=A(-6,13,-3.4),tp=70.,tl=60.,aile=1.,main_p=A(16,29,9),main_l=A(17,33,-8),nod=-20.),
 'anansi':_sol('anansi',yaw=56.,hip=A(0,17.5,0),lean=0.,pied_p=A(6.5,13,-3.2),pied_l=A(6.5,12,3.2),main_p=A(6.4,30,9.5),main_l=A(6.4,30,-9.5),pu=A(9,-17.3,14.5),pd=A(-10,-17.3,12.5),nod=3.),
 'asase':_sol('asase',yaw=34.,hip=A(-2.4,10.6,0),lean=34.,twist=-14.,pied_p=A(-10,.8,2.6),pied_l=A(4,0,-2.8),tp=62.,main_p=A(13.5,3.4,6),main_l=A(5.6,14.4,-6.4),nod=16.),
 'shango':_sol('shango',yaw=26.,lean=-7.,hip=A(0,18.8,0),pied_p=A(-5.4,0,4.8),pied_l=A(5.4,0,-4.6),main_l=A(3.4,42.5,-7.5),lance=A(.1,1,-.05),main_p=A(3.4,21.5,12),nod=-10.),
 'ogun':_sol('ogun',yaw=18.,hip=A(-1.5,16.6,0),lean=27.,pied_p=A(-7.5,0,4),pied_l=A(5.4,0,-4),tp=14.,main_l=A(11.4,15.2,-4),lance=A(1,.0,.12),main_p=A(6,38,9),nod=14.,chaud=1.,forge=1.),
 'oshun':_sol('oshun',yaw=30.,hip=A(0,20.2,0),lean=0.,pied_p=A(-1.4,0,2.),pied_l=A(1.6,1.4,-2.),tl=-14.,main_l=A(2.6,42,-5.5),lance=A(.06,1,0),main_p=A(3.5,35.,14),nod=-6.,danse=1.)}
def pouvoir(k,t): # 4 images d'élan, puis 8 images en boucle
    i=t*N;v=POU[k];r=R[k];b=bas(k)
    if k=='sekhmet':b=_recul(k,main_p=A(-2,22,10),main_l=A(4,22,-8),lean=-10.,nod=-16.)
    if k=='sobek':b=_recul(k,hip=A(-2,17.4,0),nod=-10.,gueule=10.)
    if i<4:return cles([(0,r),(1.4,b),(1.7,b),(4.25,v)],i)
    a=2*np.pi*(i-4)/8;s,c=np.sin(a),np.cos(a);P=dict(v);P['pan']=.8*s;P['queue']=P['queue']+1.8*c
    if k=='oya':
        d=A(.6*c,1.1*s,0)
        for q in('hip','pied_p','pied_l','main_p','main_l'):P[q]=P[q]+d
        P['pan']=-1.4+.7*s;P['yaw']+=7*c
    elif k=='yemoja':P['main_p']=P['main_p']+A(1.1*c,.7*s,0);P['fl']=A(-.3+.28*c,1,0);P['main_l']=P['main_l']+A(0,.8*s,0);P['respire']=.5*s
    elif k=='esu':
        d=A(0,.9*s,0)
        for q in('hip','pied_p','pied_l','main_p'):P[q]=P[q]+d
        w_=rad(90-45*(i-4));P['lance']=A(np.cos(w_),np.sin(w_),0);P['main_l']=P['main_l']+d*.5
    elif k=='ochosi':P['respire']=.45*s;P['main_p']=P['main_p']+A(-.35*c,0,0)
    elif k=='isis':P['batt']=.7*c;P['main_p']=P['main_p']+A(0,.7*c,0);P['main_l']=P['main_l']+A(0,.7*c,0);P['respire']=.4*s
    elif k=='horus':
        d=A(0,1.0*s,0);P['batt']=.8*c-.1
        for q in('hip','pied_p','pied_l','main_p'):P[q]=P[q]+d
        P['main_l']=P['main_l']+d*.6
    elif k=='sobek':P['gueule']=[44,30,6,2,20,40,46,46][int(round(i-4))%8]*1.;P['hip']=P['hip']+A([0,1.2,2,2,1,0,0,0][int(round(i-4))%8],0,0)
    elif k=='tano':
        d=A(.5*c,.8*s,0)
        for q in('hip','pied_p','pied_l','main_p','main_l'):P[q]=P[q]+d
        P['lean']+=2*c
    elif k=='sasabonsam':
        d=A(0,1.2*s,0);P['batt']=.9*c
        for q in('hip','pied_p','pied_l','main_p','main_l'):P[q]=P[q]+d
    elif k=='anansi':
        d=A(0,.7*s,0);P['pu']=P['pu']-d;P['pd']=P['pd']-d
        for q in('hip','pied_p','pied_l'):P[q]=P[q]+d
        P['main_p']=P['main_p']+A(1.2*c,1.6*s,0);P['main_l']=P['main_l']+A(-1.2*c,-1.6*s,0)
    elif k=='ogun': # le poing monte, puis tombe sur la lame rougie
        u=[0,.06,.42,1,.92,.6,.25,.05][int(round(i-4))%8];P['main_p']=P['main_p']*(1-u)+A(16.8,19.2,1.5)*u;P['lean']+=5*u;P['twist']=8-20*u;P['nod']-=2*u
    elif k=='oshun':P['yaw']=30+360*(i-4)/8;P['hip']=P['hip']+A(0,.5*np.cos(2*a),0);P['main_p']=P['main_p']+A(0,1.*s,0)
    elif k=='gu': # il tournoie, un sabre de chaque côté
        P['yaw']=20+360*(i-4)/8;P['hip']=P['hip']+A(0,.5*np.cos(2*a),0);P['pan']=1.2
    elif k=='mawulisa':
        d=A(0,.9*s,0)
        for q in('hip','pied_p','pied_l','main_p','main_l'):P[q]=P[q]+d
        P['ouvre']=1.+.25*c
    elif k=='mamiwata':P['hip']=P['hip']+A(0,.8*s,0);P['pan']=1.3*s;P['queue']=1.4*c;P['onde']=.8*s;P['main_l']=P['main_l']+A(.4*c,.6*s,0);P['main_p']=P['main_p']+A(.3*c,-.5*s,0);P['respire']=.4*s
    elif k=='heviosso':P['main_l']=P['main_l']+A(0,.6*s,0);P['respire']=.6*s;P['pan']=1.6*np.sin(2*a)
    elif k=='shango':P['main_l']=P['main_l']+A(0,.7*s,0);P['respire']=.7*s;P['pan']=1.4*np.sin(2*a)
    elif k=='asase':P['respire']=.6*s;P['nod']+=2*c
    elif k=='sekhmet':P['hip']=P['hip']+A(.3*np.sin(4*a),0,0)
    else:P['respire']=.5*s;P['main_p']=P['main_p']+A(0,.5*s,0);P['main_l']=P['main_l']+A(0,.4*s,0)
    return P
def touche(k,t):
    r=R[k];lg=FICHES[k].get('tenue') in('robe','linceul');c=dict(r);c.update(yaw=26. if k in('shango','ogun','yemoja','ochosi') else 46.,hip=A(-4.8,r['hip'][1]-2.4,0) if not lg else A(-3.4,19.2,0),lean=-22.,twist=14.,pied_p=A(-8.6,0,3.2) if not lg else A(-5.6,0,3),pied_l=A(3.4,1.8,-3) if not lg else A(1,1.2,-2.6),tl=-22.,main_p=A(-9,28,13),main_l=A(5.4,28.5,-8),nod=-20.,pan=2.4,queue=4.,gueule=24. if k=='sobek' else 0.)
    if FICHES[k].get('objet') in HAMPES:c.update(lance=A(-.34,1,0),lc=0.)
    if k=='horus':c['aile']=.3
    if k=='gu':c.update(lance=A(-.3,1,0),fl=A(-.2,-1,0))
    if k=='mawulisa':c.update(main_l=A(6,26,-7),main_p=A(-9,24,9))
    if k=='mamiwata':c.update(hip=A(-5.4,24.6,0),main_l=A(5.,33.,-8),main_p=A(-10,31,12),danse=.3,queue=2.,pied_p=r['pied_p'],pied_l=r['pied_l'])
    if k=='legba':c['hip']=A(-4.4,16.4,0)
    if k=='sasabonsam':c.update(aile=.5,batt=.5)
    if k=='anansi':c.update(pu=A(6,20,13),pd=A(-12,14,14))
    if k=='asase':c['main_l']=A(3,25,-6)
    if k=='oya':c.update(danse=.5,fl=A(.5,-.8,.2),main_p=A(-6,24,12))
    if k=='yemoja':c.update(main_p=A(2,27,10),fl=A(.1,1,0))
    if k=='ochosi':c['lance']=A(-.2,1,0)
    return cles([(0,r),(.16,c),(.36,c),(1,r)],t)
F=dict(repos=repos,marche=marche,attaque=attaque,pouvoir=pouvoir,touche=touche);ORDRE=list(F)
# tête dessinée de profil : le corps reste presque de profil aussi (sauf ceux qui ont une tête de trois quarts)
for k_ in('yaa','asase','tano','anansi','isis','osiris'):R[k_]['yaw']=min(R[k_]['yaw'],17.)
def pose(k,m,t):
    if k=='dan':return dan_pose(m,t)
    P=F[m](k,t)
    if k in('yaa','asase','tano','osiris','shango','ogun','yemoja','heviosso','sakpata','legba','mamiwata','mawulisa') or(k=='gu' and m!='pouvoir'):P['yaw']=min(P['yaw'],26.)
    return P
