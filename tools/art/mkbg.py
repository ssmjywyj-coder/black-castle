# 사냥터·결계전 배경 7장. 걸어 다니는 자리(가운데)는 비우고 둘레를 채워요
from scenery import *
from cast import *
import sys
from PIL import Image
FG=dict(town=[[[0,742],[55,712],[105,740],[165,800],[235,888],[300,980],[352,1066],[0,1066]],[[318,940],[455,778],[474,752],[500,742],[600,684],[600,1066],[348,1066]]],gate=[[[0,748],[83,808],[175,900],[0,900]],[[600,688],[533,790],[425,900],[600,900]]],forest=[[[0,762],[110,836],[132,900],[0,900]],[[600,762],[515,846],[497,900],[600,900]]],night=[[[0,734],[92,790],[250,900],[0,900]],[[600,700],[530,780],[438,900],[600,900]]],ruins=[[[0,846],[129,789],[296,900],[0,900]],[[600,738],[540,800],[438,900],[600,900]]],swamp=[[[0,744],[85,830],[116,900],[0,900]],[[600,800],[500,900],[600,900]]])
def paving(c,y0,y1,col,cols,sz=1,gap=INK,seed=2,a=.55):
    """바닥 박석: 멀수록 작게"""
    r=random.Random(seed);p=P(col);p.setShader(skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[H(dk(col,.12)),H(dk(col,.3))]));c.drawRect(skia.Rect.MakeLTRB(-5,y0,605,y1),p);y=y0;j=0
    while y<y1:
        t=(y-y0)/(y1-y0);w=(20+22*t)*sz;h=(8+11*t)*sz;x=-r.uniform(0,w)
        while x<605:
            W_=w*r.uniform(.8,1.35);q=blob([(x+2,y+h*.5),(x+W_*.2,y+1),(x+W_*.78,y+1),(x+W_-2,y+h*.5),(x+W_*.8,y+h-1),(x+W_*.2,y+h-1)],5);k=r.choice(cols);c.drawPath(q,P(mix(k,col,r.uniform(.1,.6))));c.drawPath(q,P(gap,a,1.1));
            if r.random()<.3:brush(c,[(x+W_*.25,y+h*.4),(x+W_*.5,y+h*.3),(x+W_*.72,y+h*.42)],1.6,.5,'#fff0cf',.22)
            x+=W_
        y+=h;j+=1
def dirt(c,y0,y1,col,seed=2,n=900,d2=None):
    r=random.Random(seed);p=P(col);p.setShader(skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[H(lt(col,.04)),H(dk(col,.3))]));c.drawRect(skia.Rect.MakeLTRB(-5,y0,605,y1),p)
    for i in range(46):c.drawPath(circ(r.uniform(0,600),r.uniform(y0,y1),r.uniform(40,120),r.uniform(10,34)),P(r.choice([dk(col,.35),lt(col,.18),d2 or dk(col,.2)]),.22,0,14))
    for i in range(n):
        X,Y_=r.uniform(0,600),r.uniform(y0,y1);s=.5+.7*(Y_-y0)/(y1-y0);k=r.random()
        if k<.6:brush(c,[(X-9*s,Y_),(X,Y_-2*s),(X+10*s,Y_)],2.2*s,.6,dk(col,.5) if r.random()<.6 else lt(col,.3),.35)
        elif k<.9:c.drawPath(circ(X,Y_,3.4*s,2*s),P(r.choice(['#8a8272','#5d584c','#a39a86']),.75));c.drawPath(circ(X,Y_,3.4*s,2*s),P(INK,.5,.9))
        else:
            for d in(-3,0,3):brush(c,[(X+d*s,Y_),(X+d*1.5*s,Y_-6*s),(X+d*2.4*s,Y_-11*s)],1.8*s,.5,d2 or '#5a6a40',.8)
def froof(c,pg,ang=0,col='#2f383f',thatch=0):
    """앞쪽을 가리는 지붕. 게임이 사람을 이 뒤로 숨겨요"""
    q=poly([tuple(p) for p in pg]);ink(c,q,col,4,.4,.1);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);b=q.getBounds();L_=b.left()<5
    d=(-.55,1) if L_ else(.55,1);x=b.left()-500
    while x<b.right()+500:
        if thatch:brush(c,[(x,b.top()-10),(x+d[0]*-120,b.top()+160),(x+d[0]*-250,b.bottom()+20)],3,1,rnd.choice(['#5c4522','#c9a058','#8a6a34']),.8);x+=5
        else:
            line(c,[(x-d[0]*0,b.top()-20),(x-d[0]*(b.height()+40),b.bottom()+20)],5,dk(col,.7),.95,1);line(c,[(x-4,b.top()-20),(x-4-d[0]*(b.height()+40),b.bottom()+20)],2.4,lt(col,.35),.7,1);x+=17
    if not thatch:
        y=b.top()
        while y<b.bottom():
            for i in range(50):c.drawArc(skia.Rect.MakeXYWH(b.left()+i*17-((y-b.top())*-d[0]*-1)%17,y,13,9),0,180,False,P('#11161a',.5,1.6))
            y+=19
    c.restore();e=[p for p in pg if 0<p[0]<600 and p[1]<pg[-1][1]-.1 or p[0] in(0,600)][:len(pg)-1]
    e=[tuple(p) for p in pg if not(p[0] in(0,600) and p[1]>=b.bottom()-1)];
    if not thatch:c.drawPath(curve(e,1),P(INK,1,17));c.drawPath(curve(e,1),P('#4a555d',1,11));c.drawPath(curve(e,1),P('#7d8a90',.6,3))
def torch(c,x,y,s=1):
    line(c,[(x,y),(x,y-34*s)],4*s,'#4a2c1c');[line(c,[(x-9*s*d,y),(x,y-12*s)],3*s,'#4a2c1c') for d in(-1,1)];ink(c,poly([(x-9*s,y-34*s),(x+9*s,y-34*s),(x+6*s,y-26*s),(x-6*s,y-26*s)]),'#3a3a40',2);flame(c,x,y-42*s,9*s,('#a8371f','#e8842c','#ffe29a'));glow(c,x,y-42*s,90*s,'#ff9a3a',.35)
def pool(c,x,y,r,col='#35505a'):
    q=blob([(x-r,y),(x-r*.5,y-r*.28),(x+r*.3,y-r*.3),(x+r,y),(x+r*.4,y+r*.3),(x-r*.5,y+r*.27)]);ink(c,q,col,2,.35,.2);[line(c,[(x-r*.5,y+d),(x,y+d-3),(x+r*.45,y+d)],1.6,'#b9d4d0',.5) for d in(-r*.1,r*.08)]
def b_gate(c):
    sky(c,600,1200,'dusk');mount(c,600,90,90,'#33474e',5,3);paving(c,150,905,'#6b604f',['#7d7160','#5c5344','#8a7c66','#6f6452'])
    gate(c,455,205,200,250,1,lit=1);wall(c,-10,360,205,62);wall(c,552,610,205,62);hanok(c,70,260,190,150);hanok(c,232,212,150,110);torch(c,388,225);torch(c,525,225)
    stall(c,45,360,.9);jars(c,110,330,.9,3);pine(c,10,470,200);maple(c,585,360,190);well(c,565,395,.9);jars(c,585,470,.8,2);rocks(c,8,690,.7);rocks(c,590,640,.7,2);cart(c,150,300,.42)
    for x,y in((66,660),(343,282),(527,682)):
        ink(c,poly([(x-22,y+4),(x+22,y+4),(x+17,y-16),(x-17,y-16)]),'#9a907a',2.6);line(c,[(x,y-14),(x,y-178 if y>400 else y-148)],6,INK);line(c,[(x,y-14),(x,y-178 if y>400 else y-148)],3.6,'#8a5632')
        t=y-178 if y>400 else y-148;ink(c,blob([(x-20,t-3),(x-3,t-8),(x+9,t-5),(x+13,t-15),(x+18,t-18),(x+26,t-13),(x+18,t-11),(x+15,t),(x,t+5),(x-13,t+3)]),'#8a5a34',2);line(c,[(x-16,t+8),(x+20,t+8)],3,'#5a3420')
        h=96 if y>400 else 86;ink(c,poly([(x-15,t+14),(x+16,t+14),(x+16,t+14+h*.92),(x,t+14+h),(x-15,t+14+h*.92)]),'#1d3f7a',2.4,.25,.3)
    petals(c,600,900,70,('#a8432a','#c9702c','#d9a03a'));[froof(c,p) for p in FG['gate']]
def b_night(c):
    sky(c,600,1100,'night');themoon(c,470,70,34);mount(c,600,120,90,'#22343e',5,3);paving(c,170,905,'#39424a',['#454f56','#303840','#4f5a60','#3b444a'])
    gate(c,455,215,200,240,1);wall(c,-10,360,215,62);wall(c,552,610,215,62);hanok(c,80,290,200,160);hanok(c,240,225,150,110);[lantern(c,x,y,10,2) for x,y in((30,350),(150,300),(330,240),(560,330),(590,470))];pine(c,15,500,230,'#24463a');pine(c,590,430,240,'#24463a');jars(c,110,345,.9);[torch(c,x,y) for x,y in((390,240),(525,240))];[flame(c,x,y,7) for x,y in((70,640),(520,600),(300,180))];[froof(c,p,0,'#1f272d') for p in FG['night']]
def b_town(c):
    sky(c,600,1300,'dusk');mount(c,600,120,110,'#3d5054',5,8);dirt(c,230,1070,'#6d5b45');wall(c,-10,610,262,50);hanok(c,120,330,250,200);hanok(c,430,300,270,210,dan=0);maple(c,300,300,190);pine(c,590,360,260)
    stall(c,60,480,1.15);stall(c,150,420,.95,GRN);stall(c,40,640,1.2,JJ);well(c,420,440,1.05);cart(c,250,402,.5);jars(c,560,470,1.1,3);rocks(c,585,620,.8,2);sotdae(c,540,420,210,'#8c2f22');[lantern(c,x,y,10,2) for x,y in((20,300),(225,290),(300,262),(560,262))];torch(c,335,330);jars(c,20,705,.9,2)
    petals(c,600,1066,90,('#a8432a','#c9702c','#d9a03a'));froof(c,FG['town'][0],0,'#8a6a34',1);froof(c,FG['town'][1])
def b_forest(c):
    sky(c,600,1100,'fog');mount(c,600,130,110,'#4a6054',4,5);dirt(c,150,905,'#4a4a32',5,1100,'#5a7040');[pine(c,x,y,h,k) for x,y,h,k in((40,230,260,'#2c4a38'),(170,190,230,'#35593f'),(300,170,220,'#2c4a38'),(560,190,260,'#35593f'),(20,420,330,'#35593f'),(590,330,300,'#2c4a38'),(8,600,320,'#2f5040'),(596,560,330,'#35593f'))];mist(c,600,160,5,'#cfd8c0',.3)
    for x,y in((110,300),(520,420),(60,680)):rocks(c,x,y,.6,3)
    c.save();c.translate(505,250);[ink(c,blob([(-26+i*13,10),(-30+i*13,-4),(-22+i*13,-10),(-16+i*13,-2),(-16+i*13,10)]),'#8a8474',2) for i in range(5)];c.restore();line(c,[(25,300),(150,262)],3,RED);[brush(c,[(25+i*26,300-i*8),(27+i*26,318-i*8),(22+i*26,334-i*8)],5,1,(RED,YEL,JJ,WHT,GRN)[i]) for i in range(5)];[flame(c,x,y,6) for x,y in((90,400),(540,330),(530,640))]
    petals(c,600,900,60,('#7a6a34','#8a4a2a','#5a6a3a'))
    for p in FG['forest']:
        q=poly([tuple(a) for a in p]);ink(c,q,'#22352a',4,.4,.2,fur('#4f7a54',260,24,-1.57,1.4,2,.8))
def b_pass(c):
    sky(c,600,1000,'snow');mount(c,600,140,130,'#7f97a4',4,6,'#dfe6e6');dirt(c,160,905,'#a9b6bb',3,500,'#8a9aa4');
    for i in range(60):x,y=rnd.uniform(0,600),rnd.uniform(170,900);brush(c,[(x-40,y),(x,y-5),(x+44,y)],7,1,'#eef2f0',.5)
    [pine(c,x,y,h,'#3f6050',1,1) for x,y,h in((50,250,260),(190,200,210),(330,175,180),(560,200,250),(14,420,290),(594,330,280),(598,620,300))];rocks(c,70,350,.9,3,'#76828a',1);rocks(c,560,330,.9,3,'#76828a',1);rocks(c,40,560,1,2,'#76828a',1);rocks(c,520,690,1.1,3,'#76828a',1);rocks(c,90,800,1.2,3,'#76828a',1);wall(c,380,520,190,46,snow=1);sotdae(c,420,205,150);hanok(c,120,210,150,110,snow=1);torch(c,535,250);snowfall(c,600,900,150)
def b_swamp(c):
    sky(c,600,1100,'fog');mount(c,600,130,90,'#4f665c',4,9);dirt(c,150,905,'#3f4a36',7,900,'#6a7a44');[pool(c,x,y,r) for x,y,r in((60,260,80),(20,520,90),(560,300,80),(590,560,100),(120,720,90),(430,740,110),(300,190,90),(40,640,60))];[reeds(c,x,y,.9,12) for x,y in((30,300),(110,260),(540,280),(585,420),(30,560),(560,620),(150,760),(470,800),(250,185))]
    hanok(c,110,215,170,130,lit=0,broken=1);giwa(c,530,215,160,50);bellhouse(c,330,210,110,150);boat(c,545,350,.45);[maple(c,x,y,h,('#4a5a3a','#5a6a40','#3c4a34')) for x,y,h in((20,420,220),(592,520,240))];[flame(c,x,y,7) for x,y in((70,250),(530,420),(60,610),(470,700),(300,175))];mist(c,600,240,6,'#cfe0cc',.3)
    for p in FG['swamp']:q=poly([tuple(a) for a in p]);ink(c,q,'#26362a',4,.4,.2,fur('#7a8a4c',200,34,-1.5,.5,2.6,.85))
def b_ruins(c):
    sky(c,600,1100,'violet');themoon(c,120,64,26);mount(c,600,120,90,'#33304a',5,4);paving(c,160,905,'#4b4650',['#5a545c','#3f3b46','#665f66','#4b4650'],1.1)
    hanok(c,130,250,250,190,lit=0,broken=1);hanok(c,400,215,250,170,lit=0,broken=1);wall(c,540,610,230,50);wall(c,-10,20,300,50);[rocks(c,x,y,.7,3,'#6a6470') for x,y in((40,420),(570,330),(30,640),(560,620),(150,770))];[reeds(c,x,y,.6,10,'#6a6a4a') for x,y in((60,350),(530,260),(590,430),(20,540),(80,720),(575,560))];maple(c,590,420,230,('#5a3a54','#7a3f4a','#43304a'));jars(c,80,330,1,3);ink(c,poly([(520,330),(560,316),(574,346),(534,360)]),'#39424a',2.4,tex=stripes(INK,4,2));[flame(c,x,y,7) for x,y in((60,300),(330,225),(540,470),(70,590))];c.save();c.translate(260,236);c.rotate(-14);line(c,[(0,0),(0,-90)],6,'#5a3826');c.restore();mist(c,600,260,4,'#b9b0cc',.2);[froof(c,p,0,'#3a3644') for p in FG['ruins']]
def b(n):
    HH={'town':1066}.get(n,900);W_=900 if n=='night' else 1000;k=W_/600;rnd.seed(len(n));s,c=surf(W_,round(HH*k));c.scale(k,k);globals()['b_'+n](c);
    p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial((300,HH*.5),HH*.62,[H('#000000',0),H('#000000',.06),H('#070608',.62)],[0,.5,1]));c.drawRect(skia.Rect.MakeWH(600,HH),p)
    im=paper(save(s,0).convert('RGB'),.09);im=Image.blend(im,Image.new('RGB',im.size,(10,12,14)),{'pass':.3,'night':.1}.get(n,.2));im.save(f'../../assets/bg_{n}.webp',quality=82,method=5);return im
if __name__=='__main__':
    L=sys.argv[1:] or ['town','gate','forest','pass','swamp','ruins','night'];sh=Image.new('RGB',(330*len(L),560))
    for i,n in enumerate(L):t=b(n);t.thumbnail((326,560));sh.paste(t,(i*330,0))
    sh.save('/tmp/bg.png')
