# voir.sh cle sortie.png : dix-huit cases d'une planche, agrandies deux fois
python3 -c "
import sys;from PIL import Image
im=Image.open('$1_planche.png');W=Image.new('RGB',(1920,900),(110,146,92));n=0
for r,c in [(0,0),(0,4),(1,0),(1,2),(1,4),(1,6),(1,8),(1,10),(2,2),(2,4),(2,5),(2,6),(2,8),(3,2),(3,5),(3,8),(4,2),(4,5)]:
    a=im.crop((c*160,r*160+10,c*160+160,r*160+160)).resize((320,300),0);W.paste(a,(n%6*320,n//6*300),a);n+=1
W.save('$2')"
