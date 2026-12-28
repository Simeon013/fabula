import os;os.environ["OMP_NUM_THREADS"]="1"
import sys,numpy as np;from PIL import Image;from concurrent.futures import ProcessPoolExecutor;from anims import *
if __name__=='__main__':
    K=sys.argv[1:] or list(F);J=[(k,i) for k in K for i in range(9)]
    with ProcessPoolExecutor(4) as e:R=list(e.map(cadre,J))
    for (k,i),r in zip(J,R):Image.fromarray(r).save(f'f_{k}_{i}.png')
    W=Image.new('RGB',(SZ*9*2,SZ*len(K)*2),(96,128,84))
    for n,r in enumerate(R):q=Image.fromarray(r).resize((SZ*2,SZ*2),0);W.paste(q,(n%9*SZ*2,n//9*SZ*2),q)
    W.save('planche.png')
