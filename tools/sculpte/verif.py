"""Contrôle de cohérence des mouvements : mains sur l'arme, pieds au-dessus du sol, pas de saut d'une image à l'autre, repos stable (la tête respire, les pieds ne glissent pas)."""
from poses import *
import sys
def verif(k):
    C=FICHES[k];pb=[]
    for m in ORDRE:
        S=[];Te=[]
        for i in range(N):
            t=i/N if m in('repos','marche','pouvoir') else i/(N-1);P=pose(k,m,t);_,X=modele(P,C);inv=X.V.T;pt=inv@X.pointe
            for n,c,v in(('main avant',X.mains[1],P['main_l']),('main arrière',X.mains[0],X.mpp)):
                if np.linalg.norm(c-v)>(1. if 'arr' in n and P['prise']>.9 else 8.):pb.append(f'{k} {m} {i} : {n} à {np.linalg.norm(c-v):.1f} de sa cible')
            if min(P['pied_p'][1],P['pied_l'][1])<-.01:pb.append(f'{k} {m} {i} : pied sous le sol')
            if C.get('objet') in HAMPES:
                y=min((X.ma-X.axl*(21.5-P['lc']))[1],pt[1])
                if y<-1.2:pb.append(f'{k} {m} {i} : arme dans le sol ({y:.1f})')
            Te.append((inv@X.C0)[1])
            S.append((X.mains[0],X.mains[1],P['pied_p'],P['pied_l'],P['hip'],pt))
        if m in('repos','marche'): # le corps respire, il ne plonge pas ; au repos les pieds ne glissent pas
            sa=max(abs(Te[a]-Te[(a+1)%N]) for a in range(N))
            if max(Te)-min(Te)>(1.6 if m=='repos' else 2.6) or sa>1.2:pb.append(f'{k} {m} : la tête monte et descend de {max(Te)-min(Te):.1f} (saut {sa:.1f})')
            if m=='repos' and max(np.linalg.norm(q[j]-S[0][j]) for q in S for j in(2,3))>.01:pb.append(f'{k} repos : les pieds glissent')
        Lp=[(i,(i+1)%N) for i in range(N if m in('repos','marche') else N-1)]+([(11,4)] if m=='pouvoir' else [])
        for a,b in Lp:
            vol=S[a][2][1]>6 or S[b][2][1]>6 # un saut ou un vol déplace vite tout le corps
            fr=1.8 if vol else 1.4 if m=='attaque' and a in(3,4,5) else 1. # une frappe va vite, et sa traînée la relie
            for j,(n,mx) in enumerate((('main arrière',13),('main avant',13),('pied',8.5),('pied',8.5),('bassin',5.5),('arme',30))):
                d=np.linalg.norm(S[a][j]-S[b][j])
                if d>mx*fr:pb.append(f'{k} {m} {a}->{b} : {n} saute de {d:.1f}')
    return pb
if __name__=='__main__':
    for k in sys.argv[1:] or [k for k in FICHES if k!='dan']:print('\n'.join(verif(k)) or k+' : tout est cohérent')
