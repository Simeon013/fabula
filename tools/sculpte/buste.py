from effets import *
import effets
def buste(k,sz=48,ech=1.95):
    P=pose(k,'repos',.25);P['yaw']=38.;C=dict(FICHES[k]);C['objet']=None;C.pop('dos',None)
    parts,X=modele(P,C);v=X.C0;pied=(sz*.47-v[0]*ech+(-3 if k in('sobek','seth','anubis') else 0),sz*.62+v[1]*ech);im=pixels(rendu(parts,sz,ech,pied),parts)
    oeil(im,X,C,lambda v:(int(np.floor(pied[0]+v[0]*ech)),int(np.floor(pied[1]-v[1]*ech))),k,'x',0,ech);im[0]=0;return im
