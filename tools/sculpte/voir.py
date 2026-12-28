import os,sys;os.environ["OMP_NUM_THREADS"]="1"
from effets import *;from concurrent.futures import ProcessPoolExecutor
"""voir.py sortie.png zoom k,k,k m:i m:i ... : planche de contrôle"""
if __name__=='__main__':
    o,z,ks,*ms=sys.argv[1:];z=int(z);ks=ks.split(',');ms=[(q.split(':')[0],int(q.split(':')[1])) for q in ms];J=[(k,m,i) for m,i in ms for k in ks]
    with ProcessPoolExecutor(4) as e:R_=list(e.map(cadre,J))
    W=Image.new('RGB',(SZ*z*len(ks),SZ*z*len(ms)),(96,128,84))
    for n,r in enumerate(R_):q=Image.fromarray(r).resize((SZ*z,SZ*z),0);W.paste(q,(n%len(ks)*SZ*z,n//len(ks)*SZ*z),q)
    W.save(o)
