# GPT가 그린 첫 화면·아이콘(ops-hub art 가지 out/yokai/store)을 게임과 같은 도트로 바꿔요. mkui.py 다음에 돌려요
from PIL import Image
import ink
S=ink.SS
def px(f,w,h,col,box=None,d=.02):
    im=Image.open('gpt/'+f).convert('RGBA');im=im.crop(box) if box else im
    return ink.pixel(im.resize((w*S,h*S),Image.LANCZOS),col,0,1,1.12,d).convert('RGB')
up=lambda im,z:im.resize((im.width*z,im.height*z),0)
t=px('title.webp',258,559,72);t.save('../../assets/title2.webp',lossless=True)
up(px('wide.webp',400,273,72,(338,0,1920,1080)),4).save('../../assets/title_w.jpg',quality=86)
i=px('icon.webp',128,128,40,d=0);up(i,8).save('../../store/icon1024.png')
for z in(180,192,512):up(i,8).resize((z,z),0 if z==512 else Image.LANCZOS).save(f'../../icon{z}.png')
up(t,5).resize((1290,2796),0).save('../../store/title.webp',lossless=True)
up(px('wide.webp',480,270,72),4).save('../../store/wide.webp',lossless=True);up(px('feature.webp',256,125,64),4).save('../../store/feature.png')
