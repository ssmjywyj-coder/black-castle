# 붉은 강철이(가뭄을 부른다는 옛이야기 짐승). 바탕 게임 관절 그물 자리에 맞춰 새로 그려요
from scenery import *
K='#a8371f';D='#7c2416';s,c=surf(1024,1272);T=scales('#4a120c',26)
def leg(p,rs,x,y,far=0):
    k=dk(K,.25) if far else K;ink(c,shaggy(p,rs,4),k,5,tex=T)
    for i in range(3):brush(c,[(p[1][0]-20,p[1][1]-10+i*22),(p[1][0]-52,p[1][1]-26+i*22),(p[1][0]-70,p[1][1]-50+i*22)],15,2,YEL)
    ink(c,blob([(x-34,y-22),(x+8,y-40),(x+46,y-18),(x+52,y+4),(x-34,y+6)]),k,5,tex=T);claws(c,x+6,y-4,1.35,44,n=4,L=4)
leg([(300,440),(318,520),(292,575)],[44,32,22],306,604,1)
leg([(380,400),(420,500),(445,590)],[52,40,26],462,628,1)
ink(c,shaggy([(190,440),(260,420),(320,370),(345,300),(315,220),(300,150)],[95,105,92,66,52,46],4),K,6,tex=T)
q=spl([(250,490),(345,430),(385,350),(372,280),(335,210),(312,150)],8);c.drawPath(limb(q,[22,40,42,36,26,18],1,False),P('#e0c184'));[line(c,[(x-28,y-10),(x,y+6),(x+28,y-6)],3,'#8a5a2c') for x,y in q[3::3]]
leg([(165,390),(112,490),(58,570)],[78,48,26],56,622)
for i,(x,y) in enumerate(((262,290),(252,250),(246,210),(244,170),(240,130))):brush(c,[(x+14,y+20),(x-26,y-4),(x-62-(i%2)*12,y-22)],30,3,YEL if i%2 else '#d9702c')
c.save();c.translate(322,112);c.scale(.98,.98);h_dragon(c,62,K,dict(open=.55,mane='#e8a23a',hornc='#e9dcb4',eye='#ffe95a',horn=1));c.restore()
ink(c,shaggy([(212,350),(270,330)],[44,40],3),K,4,tex=T)
def fw(pt,tips,sh):
    a,m,b=pt
    for i,t in enumerate(tips):
        u=i/(len(tips)-1);S=(a[0]+(m[0]-a[0])*min(1,u*1.6),a[1]+(m[1]-a[1])*min(1,u*1.6));mid=((S[0]+t[0])/2+sh*18,(S[1]+t[1])/2-10)
        for w_,cc in((46,'#8c2a18'),(33,'#d0582a'),(17,'#f0a840')):brush(c,[S,mid,t],w_,3,cc)
        c.drawPath(limb([S,mid,t],[3,46,36,3],8,False),P(INK,.9,4))
    ink(c,limb([a,((a[0]+m[0])/2+sh*-8,(a[1]+m[1])/2),m],[30,24,20]),K,5,tex=T);claws(c,m[0],m[1]-6,-1.0 if sh<0 else -2.1,46,n=2,L=4)
fw([(950,385),(850,45),None],[(905,430),(860,450),(770,400),(680,470),(620,430),(578,570),(560,330),(630,190),(720,90)],1)
fw([(45,1040),(110,705),None],[(75,1120),(130,1060),(225,1150),(290,1080),(325,1230),(350,1090),(360,990),(320,850),(240,760)],-1)
ink(c,shaggy([(630,745),(540,770),(450,850),(425,930),(480,1020),(560,1040),(620,1060)],[62,54,44,34,24,16,8],3),K,6,tex=T)
for x,y in((560,712),(500,738),(450,780),(412,840),(392,900),(400,960),(430,1010)):brush(c,[(x+22,y+22),(x,y),(x-10,y-22)],22,2,YEL)
flame(c,612,1046,26,('#a8371f','#e8842c','#ffe29a'))
ink(c,shaggy([(785,690),(758,800),(738,915)],[40,38,24],3),K,5,tex=T);brush(c,[(735,790),(712,760),(706,730)],20,2,YEL);ink(c,blob([(700,930),(738,905),(782,928),(790,950),(700,952)]),K,5,tex=T);claws(c,742,946,1.45,42,n=4,L=4)
I=save(s,0);I.save('../../assets/drgrig.webp',quality=86)
s,c=surf(600,600);im=skia.Image.fromarray(s.makeImageSnapshot().toarray()*0) if 0 else None
from PIL import Image
c2=Image.new('RGBA',(600,600));
def part(b,p,sc=1,fl=0):
    t=I.crop(b);t=t.transpose(0) if fl else t;t=t.resize((int(t.width*sc),int(t.height*sc)),Image.LANCZOS);c2.alpha_composite(t,p)
part((380,670,680,1100),(0,260),.72);part((530,0,1000,610),(0,0),.66);part((0,670,390,1272),(320,30),.52);part((0,0,540,670),(70,10),.88)
c2.save('/tmp/dragon.png');c2.save('../../assets/dragon.webp',quality=86)
bg=Image.new('RGBA',(600,600),(28,34,33,255));bg.alpha_composite(c2);bg.convert('RGB').resize((128,128),Image.LANCZOS).save('../../assets/en/p_dragon.webp',quality=86)
I.save('/tmp/dr.png')
