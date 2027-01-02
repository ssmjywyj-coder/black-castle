# 로고, 아이콘, 초상, 장비, 물건, 직업, 대장간, 대문, 타이틀, 간단 그림
from scenery import *
from cast import *
import scenes as SC
from PIL import Image
A='../../assets/'
BR=skia.Typeface.MakeFromFile('fonts/YeonSung.ttf');BT=skia.Typeface.MakeFromFile('fonts/Galmuri11.ttf')
import ink as INKM
Z=1.0;NC=32;ED=1;SO=0;DI=0
def setz(z,nc=32,ed=1,so=0,di=0):
    global Z,NC,ED,SO,DI
    Z,NC,ED,SO,DI=z,nc,ed,so,di;INKM.NOG=not so
def surf(w,h):return sheet(w,h,Z)
def img(s):return pixel(save(s,0),NC,ED,SO,1.12,DI)
def up(im,n):return im.resize((im.width*n,im.height*n),0)
setz(.16,24)
def tpath(t,f,size,x,y,sp=0):
    F_=skia.Font(f,size);q=skia.Path();X=x
    for ch in t:
        g=F_.textToGlyphs(ch);p=F_.getPath(g[0]) if g else None
        if p:p.offset(X,y);q.addPath(p)
        X+=F_.getWidths(g)[0]+sp
    return q,X-x-sp
def text(c,t,f,size,cx,y,col,sp=0,lw=0,ln=INK,blur=0):
    _,w=tpath(t,f,size,0,0,sp);q,_=tpath(t,f,size,cx-w/2,y,sp)
    if blur:c.drawPath(q,P('#000000',.9,lw+6,blur))
    if lw:c.drawPath(q,P(ln,1,lw))
    c.drawPath(q,P(col));return w
# ---- 로고
def logo(c,cx,y,size):
    """그믐방울: 먹 글씨 + 그믐달 방울"""
    _,w=tpath('그믐방울',BR,size,0,0,size*.02);q,_=tpath('그믐방울',BR,size,cx-w/2,y,size*.02);b=q.getBounds()
    c.drawPath(q,P('#0c0f10',1,size*.17));c.drawPath(q,P('#0c0f10',1,size*.2,size*.03))
    p=P('#f2e7cb');p.setShader(skia.GradientShader.MakeLinear([(0,b.top()),(0,b.bottom())],[H('#fff8e4'),H('#f0dfb4'),H('#c99f52')],[0,.5,1]));c.drawPath(q,P('#3f7a63',1,size*.075));c.drawPath(q,p)
    return b
s,c=surf(1407,618);themoon(c,703,250,0) if 0 else 0
glow(c,703,300,330,'#2f6a5a',.5);m=skia.Op(circ(703,300,262),circ(790,262,236),skia.PathOp.kDifference_PathOp);c.drawPath(m,P(INK,1,18));c.drawPath(m,P('#e2b350'))
b=logo(c,703,440,330);bell_(c,1180,470,70,74,L=5);brush(c,[(1180,544),(1194,580),(1180,606)],13,3,RED)
img(s).save(A+'logo.webp',lossless=True)
# 영문·한자 로고
for l,t,f,z in(('en','MOONLESS BELL','/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',150),('ja','晦の鈴','/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',300),('zh','晦夜铃','/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',300)):
    F_=skia.Typeface.MakeFromFile(f,0);s,c=surf(1407,618);glow(c,703,300,330,'#2f6a5a',.5);c.drawPath(m,P(INK,1,18));c.drawPath(m,P('#e2b350'))
    _,w=tpath(t,F_,z,0,0,4);q,_=tpath(t,F_,z,703-w/2,300+z*.36,4);bb=q.getBounds();p=P('#f2e7cb');p.setShader(skia.GradientShader.MakeLinear([(0,bb.top()),(0,bb.bottom())],[H('#fff8e4'),H('#f0dfb4'),H('#c99f52')],[0,.5,1]));c.drawPath(q,P('#0c0f10',1,z*.18));c.drawPath(q,P('#3f7a63',1,z*.07));c.drawPath(q,p);img(s).save(A+f'logo_{l}.webp',lossless=True)
setz(.25,80,0,1,.045)
# ---- 타이틀
def title(w,h,cx,sc,f):
    s,c=surf(w,h);c.scale(1,1);sky(c,w,h,'night');w>1000 and themoon(c,cx+150*sc,h*.16,64*sc);mount(c,w,h*.44,h*.16,'#2b4650',5,3);mount(c,w,h*.5,h*.1,'#21383f',6,8)
    palace(c,cx-10*sc,h*.545,360*sc,250*sc);mist(c,w,h*.53,6,'#b9cfc8',.35);paving0(c,w,h*.54,h);
    for x,y,z in((cx-330*sc,h*.64,1.25),(cx+335*sc,h*.64,1.25)):hanok(c,x,y,330*sc*z,250*sc*z)
    for i in range(7):
        for d in(-1,1):X=cx+d*(215+i*i*3.2)*sc;Y_=h*.575+i*i*6.6*sc;r=(7+i*2.4)*sc;line(c,[(X,Y_+r*5),(X,Y_-r*1.4)],2+i*.5,'#4a2c1c');lantern(c,X+d*-r*1.1,Y_,r,2+i*.25)
    for i in range(16):
        a=rnd.uniform(0,6.28);flame(c,cx+math.cos(a)*rnd.uniform(90,360)*sc,h*.42+math.sin(a)*rnd.uniform(20,150)*sc,rnd.uniform(5,12)*sc)
    c.save();c.translate(0,0);yk(c,'m2',cx+120*sc,h*.58,.42*sc,1,.9);c.restore()
    for q,x,y,z,pz,ff in((HERO['archer'],cx-250*sc,h*.79,330,'hold',1),(HERO['mage'],cx+245*sc,h*.79,345,'cast',-1),(HERO['berserker'],cx-150*sc,h*.745,300,'stand',1),(HERO['assassin'],cx+150*sc,h*.745,285,'hold',-1)):figure(c,x,y,z*sc,q,pz,ff)
    figure(c,cx,h*.855,470*sc,dict(SC.boss_,emb=GLD,wpn='sain'),'stand',1,'back');sotdae(c,cx-345*sc,h*.84,430*sc);f(c);vign(c,w,h,.7);return paper(img(s).convert('RGB'),.08)
def paving0(c,w,y0,h):
    c.save();c.scale(w/600,1);import mkbg;mkbg.paving(c,y0,h+10,'#56605c',['#5f6a66','#48524f','#6c7570','#525c58'],2.0 if w<1000 else 1.6);c.restore()
title(900,1598,450,1.18,lambda c:petals(c,900,1598,40,('#c9702c','#e2b350'))).save(A+'title2.webp',lossless=True)
t=title(1600,1093,800,.95,lambda c:0);up(t,4).save(A+'title_w.jpg',quality=84)
setz(1/16,40,0,1)
# ---- 앱 아이콘 (직접 그린 방울 + 그믐달)
def icon(z):
    s,c=surf(1024,1024);p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial((512,400),760,[H('#2f7a66'),H('#174a42'),H('#0a1f20')]));c.drawRect(skia.Rect.MakeWH(1024,1024),p)
    for i in range(10):c.drawPath(circ(512,1180,300+i*90),P('#e2b350',.10,7))
    glow(c,512,450,520,'#f2d27a',.4);mm=skia.Op(circ(512,440,330),circ(640,380,300),skia.PathOp.kDifference_PathOp);c.drawPath(mm,P(INK,1,34));c.drawPath(mm,P('#f2cf74'))
    bell_(c,560,330,430,430,'#c08f3a',L=20);brush(c,[(560,770),(600,860),(540,960)],70,14,RED);brush(c,[(560,770),(530,850),(590,930)],46,10,'#d9552f')
    for d in(-1,1):cloud(c,512+d*400,930,420,'#dfe9dd',1,INK,12)
    im=img(s).convert('RGB');return im.resize((z,z),0) if z%64==0 else im.resize((192,192),0).resize((z,z),Image.LANCZOS)
for z in(180,192,512):icon(z).save(f'../../icon{z}.png')
icon(1024).save('../../store/icon1024.png') if __import__('os').path.isdir('../../store') else 0
setz(1/3,28,0,1)
# ---- 초상 37
FB=['#3a5060','#50524a','#3d4f63','#3f5238','#6a3a24','#5a3a22','#4a4a44','#6a4a30','#3a5a66','#5a2e22','#6a5a3a','#4a4636','#34525c','#6a5424','#2c4558','#443a5a']
def face(sp,bg,y=80,r=39,extra=None,view='q'):
    s,c=surf(144,144);p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial((88,44),130,[H(lt(bg,.25)),H(bg),H(dk(bg,.6))]));c.drawRect(skia.Rect.MakeWH(144,144),p)
    if extra:extra(c)
    else:
        g=sp.get;k=g('armor') or g('robe',JJ);fat=g('fat',1)
        if g('cape'):ink(c,blob([(6,150),(20,112),(72,100),(124,112),(138,150)]),g('cape'),2.4)
        ink(c,blob([(72-52*fat,152),(72-44*fat,122),(56,106),(88,106),(72+44*fat,122),(72+52*fat,152)]),k,2.6,tex=studs(GLD,11,1.7) if g('armor') else folds(dk(k,.6),5,.5,2))
        if not g('armor'):line(c,[(54,104),(74,128),(84,150)],11,INK);line(c,[(54,104),(74,128),(84,150)],7.5,g('collar',g('under',WHT)));line(c,[(92,104),(78,126)],11,INK);line(c,[(92,104),(78,126)],7.5,g('collar',g('under',WHT)))
        if g('fur'):ink(c,blob([(8,132),(26,108),(60,104),(72,116),(86,104),(120,108),(136,132),(100,130),(72,136),(40,130)]),g('fur'),2.4,tex=fur(dk(g('fur'),.5),60,8,1.2,1.2))
        head(c,73,y,r,sp,1,view)
    return img(s).convert('RGB')
def ykf(k,x,y,sc,bg):return face({},bg,extra=lambda c:yk(c,k,x,y,sc))
LF=lambda k:LORDS[k]
fs=[face(q,FB[i],84 if q.get('hat') in('satgat','jeonrip','helm') else 80,36 if q.get('hat') in('satgat','gat','paer','jeonrip') else 39) for i,q in enumerate(MEM)]
fs+=[face(HERO[k],b,86,35) for k,b in(('knight','#2c4a5c'),('berserker','#5a2e1e'),('archer','#34523c'),('mage','#443a5a'),('assassin','#2a2634'))]
fs+=[face(LF(k),b,86,35) for k,b in(('valtor','#3c6478'),('dragan','#3a3c44'),('godric','#5e2c1c'),('nera','#3a2448'),('edelbar','#5e4c28'))]
fs+=[face(STORY[k],b,86,35) for k,b in(('mentor','#3c4648'),('minister','#4a1c1c'),('soldier','#3a5866'),('refugee','#5a5040'),('boy','#4a5a4c'))]
# 요괴 얼굴은 머리 쪽을 크게
def ykhead(k,bg,zoom=.62):
    b=[z for z in POS[k]['c'] if z[0] in'hs'][0];p=pts(b);hx,hy=((p[0][0]+p[-1][0])/2,(p[0][1]+p[-1][1])/2) if b[0]=='h' else p[-1]
    return ykf(k,72-(hx-300)*zoom,78-(hy-590)*zoom,zoom,bg)
fs+=[ykhead('undead','#3c463a'),ykhead('orc','#4a3a2c',.5),ykhead('skeleton','#3a4650'),ykhead('m18','#2c5054'),ykhead('e4','#4a1c1c'),face({},'#4a1a14',extra=lambda c:(c.save(),c.translate(66,84),c.scale(.95,.95),h_dragon(c,46,'#a8371f',dict(open=.55,mane='#e8a23a',hornc='#e9dcb4',eye='#ffe95a')),c.restore()))]
assert len(fs)==37,len(fs)
t=Image.new('RGB',(48*37,48));[t.paste(f,(i*48,0)) for i,f in enumerate(fs)];t.save(A+'faces.webp',lossless=True)
setz(.25,40)
# ---- 직업 전신
PZ={'knight':('guard',K,620,1),'berserker':('stand',B,620,1),'archer':('bow',A_:=globals()['HERO']['archer'],620,1),'mage':('cast',M,620,1),'assassin':('guard',D,620,1)}
def full(n,w,h,mx=.5,z=.93):
    po,q,_,f=PZ[n];q=dict(q,wrot=4,ws=.82) if n=='berserker' else q;s,c=surf(w,h);figure(c,w*mx,h*.985,h*z*(.9 if n in('mage','knight') else .95),q,po,f);return img(s)
for n in PZ:full(n,620,620,{'archer':.42,'mage':.45}.get(n,.45)).save(A+f'fg_{n}.webp',lossless=True)
t=Image.new('RGBA',(500,135))
for i,n in enumerate(('knight','berserker','archer','mage','assassin')):
    f=full(n,400,500,.5);t.paste(f,(i*100,10))
t.save(A+'jobs.webp',lossless=True)
setz(.2,24)
# ---- 물건 16
def item(fn,z=160):
    s,c=surf(z,z);fn(c);return img(s)
def bowl(col,lid):
    def f(c):
        ink(c,blob([(34,70),(40,118),(62,138),(98,138),(120,118),(126,70)]),'#dfe6da',4,tex=lambda c,b:cloud(c,80,108,54,'#8fb3a8',1,INK,2));ink(c,circ(80,70,47,15),'#c8d4c6',3.6);c.drawPath(circ(80,71,39,11),P(col));glow(c,80,70,30,lt(col,.5),.7);[brush(c,[(64+i*16,56),(58+i*17,38),(68+i*15,16)],7,1,lt(col,.45),.75) for i in range(3)]
        brush(c,[(44,128),(80,146),(116,128)],5,2,lid)
    return f
def gem(c,x,y,r,col='#3fae9a'):
    """여우구슬"""
    glow(c,x,y,r*1.9,col,.5);ink(c,circ(x,y,r),col,max(2,r*.12),.45,.6);c.drawCircle(x-r*.32,y-r*.36,r*.22,P('#f4fff8',.95));c.drawArc(skia.Rect.MakeXYWH(x-r*.65,y-r*.65,r*1.3,r*1.3),20,90,False,P('#d8fff0',.6,r*.12))
def coin(c,x,y,r):
    ink(c,circ(x,y,r),'#c9973f',3,.4,.5);c.drawPath(circ(x,y,r*.8),P('#7a5418',1,2));c.drawRect(skia.Rect.MakeXYWH(x-r*.26,y-r*.26,r*.52,r*.52),P('#2a1c10'));[line(c,[(x+a*r*.52-d*4,y+b*r*.52),(x+a*r*.52+d*4,y+b*r*.52)],2.4,'#6a4612') for a,b,d in((0,-1,1),(0,1,1),(-1,0,1),(1,0,1))]
def bottari(c,x,y,r,col=RED,op=0,k2=YEL):
    """보따리"""
    if op:
        glow(c,x,y-r*.25,r*1.55,'#ffdf8a',.9);ink(c,blob([(x-r*1.25,y+r*.1),(x-r*.5,y-r*.35),(x,y-r*.1),(x+r*.5,y-r*.35),(x+r*1.25,y+r*.1),(x+r*.8,y+r*.75),(x-r*.8,y+r*.75)]),col,4,tex=folds(dk(col,.5),9,.6,3.4));ink(c,circ(x,y-r*.08,r*.72,r*.24),'#3a1a14',3);coin(c,x-r*.3,y-r*.2,r*.22);gem(c,x+r*.12,y-r*.3,r*.2);coin(c,x+r*.42,y-r*.14,r*.18)
        for d in(-1,1):ink(c,blob([(x+d*r*.9,y+r*.05),(x+d*r*1.4,y-r*.35),(x+d*r*1.5,y+r*.25)]),k2,3)
    else:
        ink(c,blob([(x-r,y+r*.2),(x-r*.75,y-r*.45),(x,y-r*.68),(x+r*.75,y-r*.45),(x+r,y+r*.2),(x+r*.7,y+r*.78),(x-r*.7,y+r*.78)]),col,4,tex=folds(dk(col,.5),8,.6,3.4));
        for dx,dy,cc in((-.4,.1,k2),(.1,.35,JJ),(.5,.05,GRN),(-.1,-.15,WHT)):c.save();c.translate(x+dx*r,y+dy*r);c.rotate(18);c.drawRect(skia.Rect.MakeXYWH(-r*.15,-r*.15,r*.3,r*.3),P(cc,.85));c.restore()
        for d in(-1,1):ink(c,blob([(x,y-r*.6),(x+d*r*.5,y-r*1.25),(x+d*r*.85,y-r*.95),(x+d*r*.4,y-r*.6)]),k2,3.4,tex=folds(dk(k2,.5),4,.5,2.4))
        ink(c,circ(x,y-r*.66,r*.2,r*.17),k2,3)
def scroll(c):
    ink(c,poly([(40,34),(120,34),(120,128),(40,128)]),'#eadcb0',3.6,.2,.3);[line(c,[(58+i*15,48),(58+i*15,112-(i%2)*14)],5,'#3a2c22',.85) for i in range(4)];c.drawRect(skia.Rect.MakeXYWH(94,98,18,18),P(RED));[ink(c,limb([(28,y),(132,y)],[9,9]),'#8a5632',3.4) for y in(34,128)];brush(c,[(128,34),(140,54),(132,76)],8,2,RED)
def tal(col,mk):
    def f(c):
        c.save();c.translate(80,80);c.rotate(-8);talisman(c,0,0,58,5);ink(c,circ(0,46,15),col,3);
        if mk=='luck':[c.drawCircle(a,46+b,5,P('#f6ecd2')) for a,b in((-5,-5),(5,-5),(-5,5),(5,5))]
        else:c.drawPath(poly([(-8,38),(8,38),(7,49),(0,56),(-7,49)]),P('#f6ecd2'))
        c.restore()
    return f
def book(c):
    ink(c,poly([(40,26),(122,34),(118,136),(36,128)]),'#24505c',4.4);[line(c,[(50,34+i*22),(40,33+i*22)],4,WHT) for i in range(5)];line(c,[(52,28),(48,128)],3,WHT);ink(c,poly([(72,42),(94,44),(92,100),(70,98)]),'#eadcb0',2.6);[line(c,[(82,52+i*14),(82,60+i*14)],5,INK) for i in range(3)]
def heap(n):
    def f(c):
        for i,(x,y,r) in enumerate([(80,98,26),(50,112,20),(112,110,21),(80,122,18),(62,84,17),(100,82,18),(80,64,20),(38,128,14),(124,130,14)][:n]):gem(c,x,y,r,['#3fae9a','#57c0b0','#2f9488'][i%3])
    return f
def coins(c):[coin(c,x,y,r) for x,y,r in((52,112,27),(108,114,27),(80,88,29),(58,62,20),(108,64,22))];brush(c,[(30,70),(80,44),(136,92)],5,2,RED)
def feast(c):table(c,80,112,128,1,3.2);ink(c,circ(80,70,22,9),WHT,3);[ink(c,circ(80-16+i*11,62-(i%2)*6,9),['#e9a0a0','#f4eedd','#a8c87a','#f4eedd'][i],2.4) for i in range(4)]
def fort(c):gate(c,80,138,130,150,1,L=2.6)
def medal(c):brush(c,[(80,60),(60,20),(50,8)],14,8,RED);brush(c,[(80,60),(100,20),(110,8)],14,8,JJ);ink(c,circ(80,92,42),GLD,4,.4,.5);bellmark(c,80,94,28,'#5a2a14')
def ticket(c):c.save();c.rotate(-10,80,80);ink(c,poly([(22,52),(138,52),(138,112),(22,112)]),'#eadcb0',4);ink(c,poly([(112,52),(138,52),(138,112),(112,112)]),RED,3);gem(c,64,82,19);c.restore()
def fanvil(c):flame(c,80,62,30,('#a8371f','#e8842c','#ffe29a'));SC.anvil(c,90,146)
its=[bowl('#c8402c',RED),bowl('#2f7fa8',JJ),scroll,tal(GRN,'luck'),tal(JJ,'guard'),book,heap(3),heap(6),heap(9),coins,feast,fort,medal,lambda c:bottari(c,80,92,52),ticket,fanvil]
t=Image.new('RGBA',(512,32));[t.paste(item(f),(i*32,0)) for i,f in enumerate(its)];t.save(A+'items.webp',lossless=True)
# ---- 장비 6
def cellh(c,hat,**k):c.save();c.translate(84,122);c.scale(.5,.5);drawhat(c,hat,k.get('hatc'),6,0,k.get);c.restore()
def coat(c):
    k='#2c4f63';ink(c,poly(spl([(50,34),(34,92),(38,142)],6)+spl([(130,142),(134,92),(118,34),(84,24)],6)),k,4,tex=studs(GLD,15,2.8));[ink(c,blob([(84+d*30,26),(84+d*62,44),(84+d*66,76),(84+d*40,74)]),k,4,tex=studs(GLD,13,2.4)) for d in(-1,1)];line(c,[(84,26),(84,140)],5,GLD);ink(c,limb([(44,96),(84,102),(126,96)],[7,7,7]),RED,3)
def glove(c):
    c.save();c.rotate(28,84,84);ink(c,poly(spl([(58,24),(52,70),(60,104)],5)+spl([(108,104),(116,70),(110,24)],5)),'#6a3a24',4,tex=stripes(GLD,6,2.6));ink(c,blob([(58,100),(54,126),(62,152),(104,154),(114,128),(110,100)]),'#8a5632',4);[line(c,[(72+i*14,128),(72+i*14,152)],3) for i in range(3)];c.restore()
def shoes(c):
    for dx,dy in((-22,-10),(14,12)):ink(c,blob([(50+dx,70+dy),(86+dx,66+dy),(92+dx,96+dy),(128+dx,104+dy),(136+dx,122+dy),(54+dx,126+dy),(46+dx,100+dy)]),'#2b2628',4,.5,.35);line(c,[(50+dx,124+dy),(134+dx,121+dy)],6,WHT);brush(c,[(96+dx,98+dy),(112+dx,96+dy),(124+dx,106+dy)],6,2,RED)
def kwae(c):ink(c,poly(spl([(60,24),(52,70),(26,146)],6)+spl([(26,146),(84,156),(142,146)],6)+spl([(142,146),(116,70),(108,24)],6)),'#1f4a63',4,tex=folds('#000000',9,.45,4));line(c,[(60,24),(84,60),(108,24)],8,WHT);bellmark(c,84,104,18,GLD);line(c,[(30,140),(84,149),(138,140)],6,GLD)
def ring(c):ink(c,skia.Op(circ(84,98,46),circ(84,98,30),skia.PathOp.kDifference_PathOp),'#8fc0a4',4,.4,.6);gem(c,84,46,19,'#c8402c');[c.drawCircle(84+math.cos(a)*38,98+math.sin(a)*38,3,P('#3f7a63')) for a in [i*.6 for i in range(11)]]
t=Image.new('RGBA',(198,33));[t.paste(item(f,168),(i*33,0)) for i,f in enumerate((lambda c:cellh(c,'helm',hatc='#4b5560',flap='#2c4f63'),coat,glove,shoes,kwae,ring))];t.save(A+'gear.webp',lossless=True)
# ---- 무기 5
def wp(w,sc,x,y,rot):
    s,c=surf(260,260);weapon(c,w,x,y,rot,sc,2.6);return img(s)
t=Image.new('RGBA',(260,52));[t.paste(wp(*q),(i*52,0)) for i,q in enumerate((('sain',1.75,178,196,-38),('woldo',1.1,146,152,-32),('bow',1.7,130,130,-24),('bell',1.2,148,156,-32),('dagger',3.2,160,186,-38)))];t.save(A+'weps.webp',lossless=True)
setz(.25,20)
# ---- 문장 6 (둥근 방패연 모양)
def crest(col,fn):
    def f(c):q=poly(spl([(64,6),(112,20),(120,62),(104,104),(64,122),(24,104),(8,62),(16,20)],8,True));ink(c,q,col,5,.4,.3);c.drawPath(q,P(GLD,1,3));c.drawPath(circ(64,64,40),P(GLD,.6,2));fn(c)
    return f
G2='#f2d692'
def tiger(c):ink(c,blob([(36,54),(38,32),(54,42),(74,42),(90,32),(92,54),(88,82),(64,98),(40,82)]),'#f0ece0',3,tex=stripes(INK,5,4));[c.drawCircle(64+d*13,64,4,P(INK)) for d in(-1,1)];c.drawPath(poly([(58,76),(70,76),(64,83)]),P(RED))
def ringi(c):[c.drawPath(circ(x,64,17),P(k,1,w)) for w,k in((11,INK),(7,'#cfd4d8')) for x in(48,80)]
def pinei(c):pine(c,62,104,84,'#4f8a5c',1,0,2.4)
def owl(c):ink(c,blob([(36,44),(40,28),(54,38),(74,38),(88,28),(92,44),(90,84),(64,102),(38,84)]),'#8a7a9a',3,tex=fur('#3a2c4a',30,9,1.5));[(c.drawCircle(64+d*14,56,12,P('#f8ecc0')),c.drawCircle(64+d*14,56,6,P(INK))) for d in(-1,1)];c.drawPath(poly([(59,64),(69,64),(64,76)]),P(YEL))
def knot(c):[c.drawPath(curve([(64,34),(64+d*34,50),(64,70),(64-d*26,90),(64,98)]),P(k,1,w)) for w,k in((13,INK),(8,G2)) for d in(-1,1)]
t=Image.new('RGBA',(192,32));[t.paste(item(crest(k,f),128),(i*32,0)) for i,(k,f) in enumerate(((JJ,lambda c:bellmark(c,64,68,32,G2)),('#3f7f98',tiger),('#4a4e58',ringi),('#8c3420',pinei),('#3c2850',owl),('#7a5c24',knot)))];t.save(A+'crests.webp',lossless=True)
s,c=surf(480,190);bottari(c,120,118,72);bottari(c,360,118,72,op=1);img(s).save(A+'chest.webp',lossless=True)
setz(.25,64,0,1,.04)
# ---- 대장간
def forge(w,h,f):
    s,c=surf(w,h);k=w/760;c.scale(k,k);H_=h/k;sky(c,760,H_,'inside');ground(c,760,H_*.72,H_*.3,'#4a382c','dirt');[ink(c,poly([(x,0),(x+26,0),(x+26,H_*.74),(x,H_*.74)]),'#4a2c1c',4) for x in(20,360,700)];ink(c,poly([(0,60),(760,60),(760,92),(0,92)]),'#5a3624',4)
    for i,q in enumerate(('sain','woldo','bow','bell','dagger','spear')):weapon(c,q,90+i*46,300 if q!='bow' else 250,0,1.5,2.4)
    line(c,[(60,330),(350,330)],10,'#5a3624');SC.hearth(c,580,H_*.74);flame(c,600,H_*.70,70,('#c8401c','#f0942c','#ffeaa0'));c.save();c.translate(430,H_*.86);c.scale(1.5,1.5);SC.anvil(c,0,0);c.restore();jars(c,120,H_*.84,2.4,3);petals(c,760,H_,50,('#ffb03a','#ff7a2a'));vign(c,760,H_,.5);return paper(img(s).convert('RGB'),.08)
forge(760,847,0).save(A+'forge.webp',lossless=True);forge(720,737,0).save(A+'forge2.webp',lossless=True)
setz(.25,20,0,1)
# ---- 쾌자 무늬, 판 무늬
s,c=surf(256,512);c.clear(H('#1f4a63'));folds('#0c2230',16,.6,9,1.55)(c,skia.Rect.MakeWH(256,512));bellmark(c,128,190,52,GLD);[c.drawPath(curve([(0,470+d),(128,490+d),(256,470+d)]),P(GLD,1,w)) for d,w in((0,7),(16,3))];cloud(c,60,430,110,'#3f7f98',1,GLD,2);cloud(c,196,430,110,'#3f7f98',1,GLD,2);img(s).save(A+'cape.webp',lossless=True)
import numpy as np
def hanji(col,amp,seed):
    r=np.random.RandomState(seed);n=48;a=r.choice([-1,0,0,0,0,0,0,1],(n,n));base=np.array([int(col[i:i+2],16) for i in(1,3,5)]);x=(base+(a*amp*2.2)[...,None]).clip(0,255).astype('uint8');return Image.fromarray(x).resize((384,384),0)
hanji('#16211f',2.2,1).save(A+'parch.jpg',quality=86);hanji('#121a1a',1.8,2).save(A+'wood.jpg',quality=86)
setz(.5,24)
# ---- 장 대문
import sys;sys.path.insert(0,'../text');import story
ACC=['#e2b350','#a9d3dc','#9fc8a0','#e2b350','#e07a4a','#e2b350','#7fc6c8','#d9a35a','#b79ae0','#f0b070']
def deco(c,cx,y,w,col):
    for d in(-1,1):line(c,[(cx+d*26,y),(cx+d*w*.5,y)],2,col);cloud(c,cx+d*w*.5,y,46,col,1,None,0)
    bellmark(c,cx,y,16,col)
for i,q in enumerate(story.CH):
    s,c=surf(810,480);deco(c,405,82,430,ACC[i]);text(c,f'제 {i+1} 장',BT,24,405,186,ACC[i],6,3);z=80 if len(q[0])<10 else 68;text(c,q[0],BR,z,405,288,'#fbf0d2',2,12,'#0c1214');deco(c,405,338,260,ACC[i]);text(c,q[4],BT,24,405,424,'#e6dcc2',0,5,'#0c1214');I=img(s);I.save(A+f'ch/t{i+1:02d}.webp',lossless=True)
    bgp=Image.open(A+f'st/{i*5+1:02d}.webp').convert('RGB').resize((190*2,285*2),0).crop((55,0,325,405));cv=Image.new('RGB',(270,480),(9,14,14));cv.paste(bgp,(0,0));gr=Image.new('L',(1,480));[gr.putpixel((0,y),int(255*max(0,min(1,(y-190)/130)))) for y in range(480)];cv=Image.composite(Image.new('RGB',(270,480),(9,14,14)),cv,gr.resize((270,480)));tt=I.resize((270,160),Image.LANCZOS);cv.paste(tt,(0,282),tt);cv.save(A+f'ch/c{i+1:02d}.webp',lossless=True)
s,c=surf(810,90);text(c,'그믐방울',BR,48,405,62,'#e9d9ae',10,7,'#0c1214');img(s).save(A+'ch/brand.webp',lossless=True)
setz(1.0,40)
# ---- 간단 그림(오래된 폰) 시트: 9동작 × 4방향
POSE['wA']=dict(POSE['stand'],l=[(20,-52),(28,-2)],r=[(-12,-48),(-26,-6)],a=[(24,-122),(26,-98)],o=[(-26,-120),(-30,-98)],ln=4,w=150);POSE['wB']=dict(POSE['stand'],l=[(-6,-50),(-20,-6)],r=[(14,-52),(24,-2)],a=[(20,-118),(14,-94)],o=[(-20,-118),(-14,-94)],ln=4,w=150);POSE['hit']=dict(POSE['stand'],ln=-10,l=[(16,-50),(22,0)],r=[(-12,-46),(-20,0)],w=120)
SEQ=['wA','stand','wB','stand','stand','over','slash','guard','hit']
LK=dict(k=K,b=B,a=HERO['archer'],m=M,d=D,p=HERO['healer'],foe=dict(STORY['guard'],armor='#6a2a22',shield='#6a4a30',hat='helm',hatc='#5a4a3c',flap='#6a2a22',wpn='sword'),orc=dict(robe='#7a4a2c',skin='#5f8a9a',bare=1,hat='none',hairc='#2a1e1c',beard='m',mad=1,wpn='club',fat=1.2,slv=8,hem=-50),ske=dict(robe='#6a5a4a',skin='#e6dcc4',hat='jeonrip',hatc='#4a2a26',wpn='sword',shield='#6a4a30',slv=9,hem=-44,eye='#58d6d0'),zom=dict(robe='#8a8a7c',skin='#b3bfa8',hat='none',long=1,wpn=None,slv=14,hem=-20,frown=1,eye='#c03a2c'))
G0=STORY['guard'];A0=dict(G0,quiver=1)
for i_,q in enumerate(MEM):
    cl='akk a m k a p m k p a k p k m'.replace(' ','');w_={'a':'bow','k':'sain','m':'bell','p':'lamp'}[['a','k','k','a','m','k','a','p','m','k','p','a','k','p','k','m'][i_]];LK[f'am{i_+1}']=dict({'slv':12,'hem':-26,'belt':RED},**dict(q,wpn={4:'bell',5:'hammer',1:'axe',9:'sword'}.get(i_,w_),**({'shield':'#8c5a2a'} if i_ in(2,12,14) else {})))
LK.update(foek=LK['foe'],foea=dict(robe='#7a2a22',hat='jeonrip',hatc='#3a2022',wpn='bow',quiver=1,slv=9,hem=-46,belt='#2b2322',mad=1),foem=dict(robe='#4a1a24',hat='gat',wpn='bell',slv=16,hem=-16,belt='#c9973f',mad=1,beard='s'),foeo=dict(LK['foe'],plume='#f2e8cf',cape='#5a1a18',armor='#3a2a34'))
Q=80
for k,q in LK.items():
    s,c=surf(Q*9,Q*4);rg='bow' if q.get('wpn')=='bow' else 'cast' if q.get('wpn') in('bell','lamp') else None
    for r,(v,f) in enumerate((('front',1),('q',1),('back',1),('q',-1))):
        for i,po in enumerate(SEQ):
            c.save();c.clipRect(skia.Rect.MakeXYWH(i*Q,r*Q,Q,Q));figure(c,i*Q+Q/2,r*Q+Q*.8211,50,dict(q),(rg if rg and i in(5,6) else po),f,v);c.restore()
    img(s).save(A+f'lite/{k}.webp',lossless=True,method=6)
