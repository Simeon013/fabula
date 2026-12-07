# Usage : python3 tools/soldats_anim.py <zip_pixellab_decompresse> img
# Construit img/soldat_af_anim.png et soldat_ak_anim.png (repos, marche, attaque ; lance redessinée sur le coup).
import colorsys,sys
from PIL import Image,ImageDraw
SP=sys.argv[1].rstrip('/')+'/'  # dossier du zip PixelLab décompressé
B=SP+'Idle/animations/'
OUT=sys.argv[2]
def ld(n,f):
    im=Image.open(f'{B}{n}/east/frame_{f:03d}.png').convert('RGBA');o=Image.new('RGBA',(100,84));o.paste(im,(0,0));return o
idle=[ld('Idle',i) for i in range(8)];walk=[ld('Walking',i) for i in range(8)];atk=[ld('Right_Punch',i) for i in range(8)]
SH=(0x4d,0x2e,0x23,255);SHL=(0x6b,0x44,0x33,255);K=(2,2,2,255);IR=(0x7b,0x7b,0x86,255);IRL=(0xb8,0xb8,0xbc,255);GO=(0xe0,0xa8,0x2e,255)
def lance(im,fx,fy,arr,av):
    # lance horizontale tenue à la main (fx,fy) : manche de fx-arr à fx+av, pointe au bout, dessinée par-dessus le corps
    d=ImageDraw.Draw(im);x0=fx-arr;x1=fx+av
    d.line([(x0,fy-1),(x1,fy-1)],fill=SHL);d.line([(x0,fy),(x1,fy)],fill=SH)
    d.rectangle([x1-1,fy-2,x1,fy+1],fill=GO)
    d.polygon([(x1+1,fy-4),(x1+9,fy-1),(x1+9,fy),(x1+1,fy+3)],fill=K)
    d.polygon([(x1+2,fy-2),(x1+7,fy-1),(x1+7,fy),(x1+2,fy+1)],fill=IR)
    d.line([(x1+2,fy-1),(x1+6,fy-1)],fill=IRL)
    # la main repasse devant le manche
    return im
def sans_pointe(im):
    px=im.load();W,H=im.size
    for y in range(0,15):
        for x in range(W):px[x,y]=(0,0,0,0)
    for x in range(W):
        p=px[x,15]
        if p[3] and sum(p[:3])>90:px[x,15]=K
def poing(im):
    px=im.load();W,H=im.size;best=(-1,0)
    for y in range(25,46):
        for x in range(W-1,-1,-1):
            if px[x,y][3]:
                if x>best[0]:best=(x,y)
                break
    fx,_=best;ys=[y for y in range(25,46) if any(px[x,y][3] for x in range(fx-2,fx+1))]
    return fx,(min(ys)+max(ys))//2
def fix(im,av):
    sans_pointe(im);fx,fy=poing(im);sp=Image.new('RGBA',im.size,(0,0,0,0));sp.alpha_composite(im);return lance(sp,fx-2,fy,20,av)
for i,av in zip(range(4,8),(8,13,13,6)):atk[i]=fix(atk[i],av)
rows=[idle,walk,atk]
bb=[im.getbbox() for r in rows for im in r]
x0=min(b[0] for b in bb);x1=max(b[2] for b in bb);y0=min(b[1] for b in bb);y1=max(b[3] for b in bb)
x0-=x0%2;y0-=y0%2;x1+=x1%2;y1+=y1%2
fw,fh=(x1-x0)//2,(y1-y0)//2
def down(im):
    c=im.crop((x0,y0,x1,y1));o=Image.new('RGBA',(fw,fh));a=c.load();q=o.load()
    for y in range(fh):
        for x in range(fw):
            ps=[a[2*x+i,2*y+j] for i in (0,1) for j in (0,1)];op=[p for p in ps if p[3]>0]
            if len(op)>=1:
                # pixels fins (lance) : on garde la couleur la plus claire non noire
                dk=[p for p in op if sum(p[:3])<60];lt=[p for p in op if sum(p[:3])>=60]
                if len(op)<=2 and lt:src=lt
                else:src=dk if len(dk)>=2 else op
                q[x,y]=tuple(sum(p[k] for p in src)//len(src) for k in range(3))+(255,)
    return o
def red(o):
    o=o.copy();q=o.load()
    for y in range(o.height):
        for x in range(o.width):
            r,g,b,a=q[x,y]
            if not a:continue
            h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255)
            if .22<=h<=.5 and s>.25:
                r2,g2,b2=colorsys.hsv_to_rgb(.025,max(s,.75),min(1,v*1.7+.08));q[x,y]=(int(r2*255),int(g2*255),int(b2*255),255)
    return o
foot=None
for team in ('af','ak'):
    sh=Image.new('RGBA',(fw*8,fh*3))
    for r,row in enumerate(rows):
        for i,im in enumerate(row):
            o=down(im)
            if team=='ak':o=red(o)
            sh.paste(o,(i*fw,r*fh))
    sh.save(f'{OUT}/soldat_{team}_anim.png')
# pied : centre du corps au repos (colonne milieu du bbox des jambes)
f0=down(idle[0]);ys=[y for y in range(fh) if any(f0.getpixel((x,y))[3] for x in range(fw))];yb=max(ys)
xs=[x for x in range(fw) for y in range(yb-3,yb+1) if f0.getpixel((x,y))[3]]
print('frame',fw,fh,'foot',(min(xs)+max(xs))/2,'bottom',yb+1)
