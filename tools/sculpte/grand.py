import os;os.environ["OMP_NUM_THREADS"]="1"
from anims import *;from PIL import Image;from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    J=[('repos',i,(100,1.5,(44,94))) for i in range(9)]
    with ProcessPoolExecutor(4) as e:
        for i,r in enumerate(e.map(cadre,J)):Image.fromarray(r).save(f'g_repos_{i}.png')
