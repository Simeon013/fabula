"""Fabrique les images du jeu : <clé>/m.png (12 × 5 cases), <clé>/repos.png, <clé>/pouvoir.png et img/bustes/<clé>.png.
Usage : python3 tools/sculpte/feuilles.py horus isis ... (40 s environ par Légende, 4 cœurs)"""
import os,sys;os.environ["OMP_NUM_THREADS"]="1"
from effets import *;from buste import buste
from concurrent.futures import ProcessPoolExecutor
RAC=os.path.dirname(os.path.abspath(__file__))+'/../../'
if __name__=='__main__':
    K=sys.argv[1:]
    with ProcessPoolExecutor(4) as e:
        for k in K:
            f=[e.submit(cadre,(k,m,i)) for m in ORDRE for i in range(N)];g=[e.submit(cadre,(k,m,i,1)) for m,i in(('repos',0),('pouvoir',6))];b=e.submit(buste,k) if k not in AKAN and k not in ORISHAS else None
            os.makedirs(RAC+k,exist_ok=True)
            W=Image.new('RGBA',(SZ*N,SZ*5));[W.paste(Image.fromarray(x.result()),(n%N*SZ,n//N*SZ)) for n,x in enumerate(f)];W.save(f'{RAC}{k}/m.png',optimize=True)
            for x,n in zip(g,('repos','pouvoir')):
                q=Image.fromarray(x.result());q=q if n=='repos' else q.crop(q.getbbox())
                q.save(f'{RAC}{k}/{n}.png',optimize=True)
            if b:Image.fromarray(b.result()).save(f'{RAC}img/bustes/{k}.png',optimize=True)
            print(k,flush=True)
