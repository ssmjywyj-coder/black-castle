# 밖에서 받은 그림을 게임에 넣어요 (도트로 줄이고 관절 그물까지 만들어요)
#   요괴:  python3 import_png.py yokai orc 받은그림.png     (투명 배경, 정사각형, 발이 아래쪽)
#   이야기: python3 import_png.py story 05 받은그림.png     (세로 2:3)
#   배경:  python3 import_png.py bg forest 받은그림.png     (세로 2:3, town 은 600:1066)
# 요괴는 한 장으로 움직여요. 팔다리를 나눈 그림보다 움직임이 부드럽지 않을 수 있어요
import sys,json
import numpy as np
from PIL import Image
import ink
from mkyokai import cells,RS,POS,M
def fit(im,w,h):return im.convert('RGBA').resize((w*ink.SS,h*ink.SS),Image.LANCZOS)
kind,k,f=sys.argv[1:4];im=Image.open(f)
if kind=='story':
    ink.pixel(fit(im,190,285),72,0,1,1.1,.045).convert('RGB').save(f'../../assets/st/{k}.webp',lossless=True);print('이야기 그림을 넣었어요. thumbs.webp 는 scenes.py 를 참고해 다시 만들어요')
elif kind=='bg':
    h=533 if k=='town' else 450;ink.pixel(fit(im,300,h),80,0,1,1.1,.03).convert('RGB').save(f'../../assets/bg_{k}.webp',lossless=True);print('배경을 넣었어요')
else:
    J=dict(POS['dragan_old' if k=='dragan' else k]);r=RS(k);n=int(600*r);a=ink.pixel(fit(im,n,n),30,1);al=np.array(a)[...,3];ys,xs=np.where(al>6);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;dy=590-y1/r
    b=[x0/r,y0/r+dy,x1/r,y1/r+dy];c=a.crop((x0,y0,x1,y1));W,H=c.width+4,(c.height+7)//4*4;at=Image.new('RGBA',(W,H));at.paste(c,(2,2));A=np.array(c)[...,3]
    J.update(r=r,w=W,h=H,l=[0]*len(J['c']),p=[[0,[round(v,1) for v in b],[2,2],cells(A,b,r,J['st'][0],0),cells(A,b,r,J['st'][1],0)]]);J.pop('two',None)
    at.save(f'../../assets/en/{k}.webp',lossless=True);E=json.load(open('../../assets/en.json'));E[k]=J;json.dump(E,open('../../assets/en.json','w'),separators=(',',':'),ensure_ascii=False);print('요괴 그림을 넣었어요',k)
