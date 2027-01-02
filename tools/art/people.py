# 조선 사람·퇴마사 그리기 (얼굴, 갓과 쓰개, 도포·철릭, 무기)
from ink import *
def tf(c,x,y,s,f=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*f,s)
def bd_(g):return g('beard')
def _lumeye(k):
    r,g,b=(int(k.lstrip('#')[i:i+2],16) for i in(0,2,4));return max(r,g,b)>90
def head(c,x,y,r,sp,f=1,view='q',rot=0):
    """얼굴 반지름 r. 단위 100"""
    sp={a:b for a,b in sp.items() if b is not None};s=r/100;tf(c,x,y,s,f,rot);g=sp.get;L=max(5,2.0/s if r<26 else 5.5);sk=g('skin',SKN);hc=g('hairc','#221a1a');hat=g('hat');old=g('old');fem=g('fem');bk=view=='back'
    o=14 if view=='q' else 0
    # 뒤쪽 머리·쓰개
    if hat=='hood':
        k=g('hatc',GRN);ink(c,blob([(-10,-135),(70,-112),(112,-20),(108,70),(140,150),(0,175),(-140,150),(-112,60),(-112,-30),(-78,-110)]),dk(k,.25),L)
    if g('long'):ink(c,blob([(0,-95),(85,-60),(105,30),(110,150),(60,175),(-60,175),(-112,150),(-105,30),(-85,-60)]),hc,L,tex=folds('#000000',9,.5,5))
    if hat=='gomo':ink(c,blob([(0,-60),(95,-40),(118,60),(100,130),(0,120),(-100,130),(-118,60),(-95,-40)]),g('hatc',BLK),L)
    # 목
    ink(c,poly([(-32,60),(34,60),(44,130),(-44,130)]),dk(sk,.12),L*.8)
    if not bk:
        for e in((-88,12),(84,12)) if view=='front' else((-84,14),):ink(c,circ(e[0],e[1],14,24),sk,L*.7)
        jaw=72 if fem else 84
        ink(c,blob([(0,-96),(62,-78),(88,-20),(80+o*.3,34),(44+o,jaw+4),(8+o,jaw+18),(-34,jaw),(-74,36),(-86,-18),(-62,-78)]),sk,L,.22,.35)
        # 볼
        for bx in(-38+o*1.6,46+o):glow(c,bx,34,26,'#c8583a',.35 if not old else .18)
        ec=INK;ey=2;ex=(-36+o*1.3,40+o*.9)
        br=g('brow',0);bw=g('browc',hc)
        u_=upx(c)
        for i,X in enumerate(ex):
            d=-1 if i==0 else 1
            if 100/u_<15:
                hb=g('smile') or g('closed');big=100/u_>9.5
                dot(c,X,ey+(4 if hb else 0),2 if hb and big else 1,1 if hb else 2,g('eye','#20120f') if _lumeye(g('eye','#20120f')) else '#20120f')
                if big and not hb and (old or g('mad') or bd_(g)):dot(c,X,ey-26,2,1,bw)
                continue
            brush(c,[(X-24,-30+(br*9 if d>0 else -br*9)*1),(X,-38),(X+24,-30+(-br*9 if d>0 else br*9))],11 if not fem else 6,2,bw)
            if g('mad'):brush(c,[(X-d*26,-20),(X+d*20,-38)],13,3,bw)
            if g('smile'):brush(c,[(X-20,ey+4),(X,ey-8),(X+20,ey+4)],8,2,ec)
            elif g('closed'):brush(c,[(X-20,ey-3),(X,ey+6),(X+20,ey-3)],7,2,ec)
            else:
                e=poly(spl([(X-23,ey+3),(X-6,ey-11),(X+12,ey-10),(X+24,ey+1),(X+8,ey+10),(X-10,ey+9)],6,True));c.drawPath(e,P('#f8f0df'));c.save();c.clipPath(e,skia.ClipOp.kIntersect,True);c.drawCircle(X+3+g('look',4),ey-1,10.5,P(g('eye','#2c1a14')));c.restore();c.drawCircle(X+6+g('look',4),ey-5,3,P('#ffffff'))
                brush(c,[(X-25,ey+2),(X-5,ey-13),(X+14,ey-11),(X+27,ey-1)],8 if not fem else 9,2,ec)
        tiny=100/upx(c)<15
        nx=10+o*1.6;tiny or brush(c,[(nx-4,-8),(nx+13,26),(nx-2,33)],5,1.5,dk(sk,.65))
        my=56;mx=6+o*1.2
        if g('grin'):ink(c,blob([(mx-26,my-5),(mx,my),(mx+27,my-6),(mx+12,my+16),(mx-10,my+16)]),'#7c2018',L*.6,0,0);c.drawRect(skia.Rect.MakeXYWH(mx-18,my-3,36,6),P('#fff8e8'))
        else:
            brush(c,[(mx-20,my+(2 if not g('frown') else 6)),(mx,my+(5 if not g('frown') else 0)),(mx+21,my+(1 if not g('frown') else 7))],7,2,'#6e2018')
            if fem:c.drawOval(skia.Rect.MakeXYWH(mx-11,my,22,10),P('#b53a2c',.85))
        if old:
            for d in(-1,1):line(c,[(mx+d*30,24),(mx+d*38,46)],4,dk(sk,.5),.6)
            line(c,[(-30,-58),(0,-62),(34,-57)],4,dk(sk,.5),.5)
        bd=g('beard')
        if bd:
            bc=g('beardc',hc);ln={'s':28,'m':62,'l':115}[bd]
            brush(c,[(mx-3,44),(mx-22,48),(mx-44,66)],10,2,bc);brush(c,[(mx+3,44),(mx+22,48),(mx+44,64)],10,2,bc)
            if bd=='s':brush(c,[(mx,72),(mx+1,90),(mx,100)],22,3,bc)
            else:ink(c,blob([(-66,34),(-40,70),(mx,76),(62+o,66),(80+o*.3,30),(74,74),(mx+30,74+ln*.8),(mx,84+ln),(mx-30,72+ln*.75),(-60,78)]),bc,L*.6,tex=folds(dk(bc,.6) if bc!=hc else '#000000',10,.5,4))
        if g('mask'):ink(c,blob([(-84,16),(-20,22),(mx,14),(50,20),(88,12),(78,60),(30,98),(-30,96),(-72,60)]),g('mask'),L*.8,tex=folds('#000000',5,.4,4,.3))
        if g('scar'):line(c,[(52,-46),(66,30)],5,'#8c3324')
    else:
        ink(c,blob([(0,-98),(70,-76),(92,-10),(78,60),(0,88),(-78,60),(-92,-10),(-70,-76)]),hc if not(hat in('hood',)) else g('hatc',GRN),L,tex=folds('#000000',8,.6,5))
    # 머리카락
    if hat not in('hood','bok'):
        if not bk and not g('bald'):
            ink(c,poly(spl([(-90,-8),(-84,-66),(-40,-102),(20,-106),(72,-80),(92,-14)],6)+spl([(80,-34),(50,-62),(10,-70),(-40,-60),(-74,-30)],6)),hc,L*.7,.3,.2,folds('#000000',8,.5,3,.9))
            if not fem and hat!='none':c.drawPath(poly(spl([(-80,-34),(-40,-64),(10,-73),(52,-64),(82,-36)],6)+spl([(84,-50),(52,-82),(10,-92),(-42,-82),(-84,-50)],6)),P('#0f0d10',.9))
        if g('braid'):
            bx=-70;ink(c,limb([(bx,40),(bx-26,90),(bx-16,150),(bx-30,200)],[20,22,18,8]),hc,L*.8,tex=stripes('#000000',5,5,.5));ink(c,poly([(bx-30,190),(bx-8,196),(bx-14,262),(bx-50,256)]),RED,L*.7)
        if g('jjok'):ink(c,circ(-82,44,34,28),hc,L*.8);line(c,[(-128,30),(-38,56)],10,GLD);c.drawCircle(-128,30,11,P('#4fa08a'))
        if hat in(None,'sangtu'):
            ink(c,blob([(-14,-98),(-24,-128),(-8,-152),(16,-150),(28,-126),(16,-98)]),hc,L*.8);line(c,[(-20,-108),(22,-108)],8,RED)
    drawhat(c,hat,g('hatc'),L,bk,g)
    c.restore()
def drawhat(c,hat,k,L,bk,g):
    if hat=='gat':
        c.drawPath(circ(0,-62,172,40),P('#0e0d12',.92));c.drawPath(circ(0,-62,172,40),P(INK,1,L));
        for i in range(9):c.drawArc(skia.Rect.MakeLTRB(-160+i*9,-98+i*2,160-i*9,-28-i*2),0,360,False,P('#57505c',.35,1.6))
        ink(c,poly(spl([(-66,-66),(-60,-130),(-50,-188),(0,-196),(50,-188),(60,-130),(66,-66)],6)+spl([(66,-66),(0,-50),(-66,-66)],6)),'#1a1820',L,.5,.35);c.drawPath(poly([(-66,-88),(0,-76),(66,-88),(65,-68),(0,-54),(-66,-68)]),P(k or '#3a3644'))
        if not bk:
            for i in range(9):
                u=i/8;X=-96+192*u;Y=-40+ (1-(2*u-1)**2)*165
                if not(abs(2*u-1)<.2):c.drawCircle(X*.96,Y,8,P('#c98a2c' if i%2 else '#7c2a1c'))
    elif hat=='jeonrip':
        ink(c,circ(0,-58,140,36),k or '#3a2a2c',L);ink(c,poly(spl([(-74,-62),(-66,-130),(-30,-172),(0,-178),(30,-172),(66,-130),(74,-62)],6)+spl([(74,-62),(0,-44),(-74,-62)],6)),k or '#3a2a2c',L)
        line(c,[(-74,-74),(0,-56),(74,-74)],13,RED);c.drawCircle(0,-180,13,P(GLD))
        for a in range(6):brush(c,[(0,-184),(34+a*6,-205+a*5),(74+a*5,-168+a*16)],9,1.5,g('plume') or RED)
        brush(c,[(0,-184),(-40,-232),(-20,-262)],16,2,'#2f5c86')
    elif hat=='helm':
        ink(c,poly(spl([(-92,-20),(-88,-90),(-44,-150),(0,-172),(44,-150),(88,-90),(92,-20)],6)+spl([(92,-20),(0,-44),(-92,-20)],6)),k or '#4a4c56',L,.5,.45);
        ink(c,poly([(-94,-34),(0,-58),(94,-34),(92,-14),(0,-38),(-92,-14)]),GLD,L*.7);line(c,[(0,-170),(0,-46)],10,GLD);ink(c,circ(0,-182,15,13),GLD,L*.7);line(c,[(0,-194),(0,-232)],8,GLD)
        for i in range(9):brush(c,[(0,-232),((i-4)*10,-236+abs(i-4)*3),((i-4)*15,-196+abs(i-4)*3)],9,2,g('plume') or RED)
        for d in((-1,1) if not bk else(-1,0,1)):ink(c,poly([(d*92-22,-18),(d*92+22,-18),(d*98+20,86),(d*84-18,92)]) if d else poly([(-90,-20),(90,-20),(100,100),(-100,100)]),g('flap') or RED,L*.9,tex=studs(GLD,26,5))
    elif hat=='paer':
        ink(c,circ(0,-58,150,34),k or '#c59a55',L,tex=folds('#7c5522',26,.5,4,.2));ink(c,poly(spl([(-78,-62),(-62,-122),(0,-146),(62,-122),(78,-62)],6)+[(0,-46)]),k or '#c59a55',L,tex=folds('#7c5522',14,.5,4))
        for X in(-70,64):ink(c,circ(X,-104,25),'#f4ecdc',L*.8)
    elif hat=='satgat':
        ink(c,poly(spl([(0,-178),(70,-120),(176,-28)],6)+spl([(176,-28),(90,2),(0,10),(-90,2),(-176,-28)],6)+spl([(-176,-28),(-70,-120),(0,-178)],6)),k or '#a8834a',L,.5,.35)
        for i in range(13):line(c,[(0,-176),(-168+i*28,-22+14*(1-((i-6)/6)**2)*2)],3,'#5c3f1c',.65)
    elif hat=='hopi':
        ink(c,blob([(-104,-6),(-108,-76),(-62,-134),(0,-150),(62,-134),(108,-76),(104,-6),(52,-42),(0,-50),(-52,-42)]),k or '#c98236',L,tex=many(stripes(INK,7,15),fur('#7a4a18',60,26)))
        for d in(-1,1):ink(c,circ(d*72,-136,27),k or '#c98236',L);c.drawCircle(d*72,-134,13,P('#f0e2c4'))
        ink(c,blob([(-34,-112),(0,-124),(34,-112),(22,-78),(0,-70),(-22,-78)]),'#f0e2c4',L*.7);c.drawCircle(0,-94,9,P(INK))
        for d in(-1,1):c.drawCircle(d*40,-106,8,P('#f2c33c'));c.drawCircle(d*40,-106,4,P(INK))
    elif hat=='jeongja':
        for i,(w,y0,y1) in enumerate(((62,-82,-214),(78,-76,-176),(94,-64,-136))):
            ink(c,poly([(-w,y0),(-w-8,y1),(-w*.5,y1+24),(0,y1-16),(w*.5,y1+24),(w+8,y1),(w,y0),(0,y0+16)]),k or '#1c1a22',L*.9,.35,.4,tex=folds('#565060',12,.5,2.5,1.5))
    elif hat=='gwan':
        ink(c,poly([(-62,-84),(-70,-130),(-34,-118),(0,-168),(34,-118),(70,-130),(62,-84),(0,-70)]),k or GLD,L,.4,.5);c.drawCircle(0,-112,13,P(g('gem') or RED));line(c,[(-96,-100),(96,-100)],8,GLD)
    elif hat=='hood':
        k=k or GRN
        ink(c,poly(spl([(-96,120),(-116,20),(-96,-80),(-10,-138),(84,-104),(112,-10),(96,120)],8)+spl([(74,92),(90,0),(66,-70),(0,-92),(-62,-72),(-88,0),(-70,92)],8)) if not bk else blob([(0,-138),(96,-90),(116,20),(100,130),(-100,130),(-116,20),(-96,-90)]),k,L,tex=folds(dk(k,.6),8,.6,6));
        if not bk:
            e=spl([(74,92),(90,0),(66,-70),(0,-92),(-62,-72),(-88,0),(-70,92)],8);c.drawPath(poly(e,False),P(g('trim') or WHT,1,11));c.drawPath(poly(e,False),P(INK,.7,2))
    elif hat=='bok':
        k=k or '#1d2230';ink(c,poly(spl([(-98,50),(-100,-40),(-60,-122),(10,-142),(78,-106),(100,-30),(96,40)],8)+spl([(84,-30),(0,-52),(-84,-30)],6)),k,L);ink(c,poly([(-90,30),(-60,20),(-70,190),(-130,180)]),k,L*.8,tex=folds('#000000',4,.5,4))
    elif hat=='gomo':
        k=k or '#2a2e40';ink(c,poly(spl([(-104,40),(-102,-50),(-54,-120),(0,-132),(54,-120),(102,-50),(104,40)],8)+spl([(80,-34),(0,-58),(-80,-34)],6)),k,L);line(c,[(-104,40),(-82,-36),(0,-62),(82,-36),(104,40)],24,'#e9dfca');c.drawCircle(0,-130,16,P(RED))
    elif hat=='jokduri':
        ink(c,poly([(-50,-90),(-56,-146),(0,-160),(56,-146),(50,-90),(0,-80)]),k or '#1b1a24',L);[c.drawCircle(X,-118,9,P(q)) for X,q in((-30,RED),(0,GLD),(30,'#4fa08a'))]
    elif hat=='bun':
        ink(c,blob([(-92,-20),(-96,-70),(-40,-108),(30,-110),(90,-74),(92,-20),(40,-60),(-40,-60)]),k or WHT,L,tex=folds('#8d8068',5,.5,4,.2));ink(c,poly([(-88,-40),(-150,-10),(-140,18),(-84,-20)]),k or WHT,L*.8)
# ---- 무기: 손(0,0)에서 위(-y)로 뻗어요. 단위는 몸 200
def weapon(c,w,x,y,rot,s=1,L=2.2,gl=None):
    tf(c,x,y,s,1,rot)
    if gl:
        glow(c,0,-60,60,gl,.35)
    if w in('sain','sword','ice','gold'):
        b={'sain':'#d9dfe2','sword':'#c4cacd','ice':'#a9e2ee','gold':'#ecd08a'}[w]
        ink(c,poly(spl([(-3.6,-8),(-4.6,-50),(-2,-104),(3.5,-118)],6)+spl([(3.5,-118),(4.6,-60),(3.8,-8)],6)),b,L*.8,.25,.6);line(c,[(0,-14),(0,-98)],1,'#5a6268',.8)
        if w=='sain':
            for i in range(7):c.drawCircle((-1)**i*1.2,-20-i*11,1.5,P('#b88a2c'))
        ink(c,circ(0,-7,8.5,3.6),GLD,L*.7);ink(c,limb([(0,-4),(-.5,20)],[3.2,3]),'#3a1c1a',L*.7,tex=stripes('#c9973f',4,1.4));brush(c,[(0,20),(5,32),(1,46)],4.5,1,RED) if s<2.2 else 0
    elif w=='woldo':
        ink(c,limb([(0,66),(0,-70)],[2.8,2.8]),'#6e2a1e',L*.8);ink(c,circ(0,-70,6,4),GLD,L*.6)
        ink(c,blob([(-4,-72),(-7,-92),(-2,-118),(12,-142),(28,-152),(25,-126),(18,-96),(7,-74)]),'#d3d9db',L*.8,.25,.6);brush(c,[(-4,-78),(-16,-92),(-10,-104)],6,1,RED);brush(c,[(0,-68),(-12,-52),(-8,-36)],6,1.2,RED)
    elif w=='axe':
        ink(c,limb([(0,50),(0,-76)],[3,3]),'#5d3a20',L*.8);ink(c,blob([(-3,-82),(18,-96),(38,-88),(42,-62),(30,-44),(12,-52),(-3,-58)]),g3(w),L*.8,.3,.5);ink(c,poly([(-3,-78),(-16,-72),(-16,-64),(-3,-60)]),'#7c8288',L*.6)
    elif w=='club':
        ink(c,limb([(0,24),(1,-20),(3,-78)],[4.5,7,15]),'#8a5a2c',L,tex=folds('#4a2c12',5,.6,1.5))
        for i in range(12):
            a=-28-(i//3)*15;X=(-10,1,12)[i%3]*(.55+.15*(i//3));ink(c,poly([(X-3.4,a+3),(X+3.4,a+3),(X+(i%3-1)*4,a-7)]),'#d8d3c4',L*.5)
    elif w=='hammer':
        ink(c,limb([(0,52),(0,-74)],[3.2,3.2]),'#5d3a20',L*.8);ink(c,poly([(-32,-96),(32,-96),(34,-62),(-34,-62)]),'#565a63',L,.5,.4);[ink(c,poly([(d*32-4,-99),(d*32+5,-99),(d*33+5,-59),(d*33-5,-59)]),GLD,L*.6) for d in(-1,1)];c.drawCircle(0,-79,7,P(RED))
    elif w=='spear':
        ink(c,limb([(0,80),(0,-90)],[2.5,2.3]),'#6a3a22',L*.8);ink(c,poly([(-6,-90),(0,-126),(6,-90)]),'#ccd3d6',L*.8);brush(c,[(0,-88),(12,-76),(8,-58)],7,1,RED);brush(c,[(0,-88),(-9,-76),(-6,-62)],6,1,RED)
    elif w=='trident':
        ink(c,limb([(0,80),(0,-76)],[2.6,2.6]),'#3c5a55',L*.8);[brush(c,[(0,-74),(d*16,-82),(d*16,-118)],6,1.5,'#b9cfca') for d in(-1,1)];brush(c,[(0,-74),(0,-128)],6,1.5,'#d4e6e0');ink(c,circ(0,-76,7,5),GLD,L*.6)
    elif w=='bell':
        ink(c,limb([(0,74),(0,-74)],[2.7,2.5]),'#6e2a1e',L*.8);ink(c,circ(0,-80,8,6),GLD,L*.6)
        for i in range(7):
            a=math.radians(200+i*23);X,Y=math.cos(a)*20,-86+math.sin(a)*18;line(c,[(0,-82),(X,Y)],1.6,INK);ink(c,circ(X,Y,6),GLD,L*.6,.4,.6);c.drawRect(skia.Rect.MakeXYWH(X-3.4,Y+1,6.8,1.3),P(INK))
        for d,q in((-1,JJ),(0,RED),(1,YEL)):brush(c,[(d*3,-74),(d*9-3,-52),(d*12,-28)],5,1.4,q)
    elif w=='dagger':
        ink(c,poly(spl([(-3,-5),(-4,-28),(4,-50)],5)+spl([(4,-50),(4.5,-26),(3,-5)],5)),'#d2d8da',L*.7);ink(c,circ(0,-4,6,2.6),GLD,L*.5);ink(c,limb([(0,0),(0,13)],[2.8,2.6]),'#2b2438',L*.6);brush(c,[(0,13),(4,22),(1,30)],3,1,RED)
    elif w=='fan':
        for i in range(7):
            a=math.radians(-150+i*20);ink(c,poly([(0,0),(math.cos(a)*54,math.sin(a)*54),(math.cos(a+.36)*54,math.sin(a+.36)*54)]),'#e9e0c9' if i%2 else '#d8c9a4',L*.5,0,0)
        c.drawCircle(0,0,4,P(RED))
    elif w=='lamp':
        line(c,[(0,8),(0,-30),(22,-34)],3,'#5d3a20');lantern(c,22,-10,13,L)
    elif w=='talis':
        for d in(-14,0,14):
            c.save();c.rotate(d);talisman(c,0,-26,15,L);c.restore()
    elif w=='bow':
        bowd(c,L)
    c.restore()
def g3(w):return '#a9afb3'
def bowd(c,L,draw=0):
    p=[(6,-62),(-8,-52),(8,-26),(13,0),(8,26),(-8,52),(6,62)];c.drawPath(curve(p),P(INK,1,8));c.drawPath(curve(p),P('#9c5a26',1,5));
    for y in(-26,0,26):c.drawCircle(9 if y else 13,y,3.4,P(RED if not y else GLD))
    line(c,[(5,-60),(-4-draw,0),(5,60)],1.3,'#efe6cf',1,1)
def lantern(c,x,y,r,L=2,col=RED):
    """청사초롱"""
    glow(c,x,y,r*3.4,'#ffbe5a',.55);ink(c,poly([(x-r*.8,y-r),(x+r*.8,y-r),(x+r,y),(x-r,y)]),col,L*.7,.2,.5);ink(c,poly([(x-r,y),(x+r,y),(x+r*.8,y+r),(x-r*.8,y+r)]),JJ,L*.7,.2,.5);line(c,[(x-r*.5,y-r*1.25),(x+r*.5,y-r*1.25)],3,INK);brush(c,[(x,y+r),(x+2,y+r*1.9)],4,1,YEL);glow(c,x,y,r*1.1,'#ffe9a8',.6)
def talisman(c,x,y,w,L=1.6,a=1):
    h=w*2.2;c.save();c.translate(x,y);p=poly([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]);ink(c,p,'#e9c55c',L*.7,.15,.3)
    r='#a8261a';t=w/15;c.drawRect(skia.Rect.MakeXYWH(-w*.38,-h*.44,w*.76,h*.88),P(r,.7,t));line(c,[(-w*.25,-h*.3),(w*.25,-h*.3)],t*1.6,r);brush(c,[(0,-h*.34),(-w*.16,-h*.08),(w*.2,h*.02),(-w*.2,h*.14),(w*.05,h*.36)],t*2.2,t*.6,r);c.drawCircle(0,-h*.18,w*.1,P(r,1,t*1.3));c.restore()
# ---- 몸
POSE={# 앞다리, 뒷다리 (엉덩이 기준 무릎,발), 팔(어깨 기준 팔꿈치,손), 기울기, 무기각
'stand':dict(l=[(12,-50),(14,0)],r=[(-10,-50),(-12,0)],a=[(24,-118),(20,-92)],o=[(-24,-118),(-22,-92)],ln=0,w=180),
'guard':dict(l=[(26,-54),(32,0)],r=[(-22,-52),(-36,0)],a=[(32,-124),(44,-108)],o=[(-10,-118),(20,-112)],ln=4,w=28),
'slash':dict(l=[(34,-54),(44,0)],r=[(-26,-46),(-50,0)],a=[(34,-150),(54,-164)],o=[(-28,-128),(-46,-112)],ln=8,w=62),
'over':dict(l=[(30,-54),(36,0)],r=[(-24,-48),(-44,0)],a=[(26,-178),(6,-196)],o=[(6,-172),(-2,-190)],ln=3,w=-52),
'bow':dict(l=[(24,-52),(32,0)],r=[(-20,-50),(-32,0)],a=[(32,-142),(58,-146)],o=[(-26,-146),(2,-146)],ln=-2,w=0),
'cast':dict(l=[(16,-50),(22,0)],r=[(-16,-50),(-24,0)],a=[(30,-138),(54,-158)],o=[(-28,-124),(-40,-146)],ln=2,w=12),
'run':dict(l=[(38,-62),(28,-8)],r=[(-20,-44),(-58,-16)],a=[(30,-126),(48,-136)],o=[(-28,-122),(-40,-104)],ln=12,w=55),
'kneel':dict(l=[(30,-34),(24,0)],r=[(-10,-8),(-40,0)],a=[(26,-88),(40,-70)],o=[(-22,-88),(-4,-66)],ln=8,w=175,dy=34),
'point':dict(l=[(12,-50),(16,0)],r=[(-12,-50),(-16,0)],a=[(32,-140),(62,-148)],o=[(-24,-118),(-22,-92)],ln=3,w=80),
'hold':dict(l=[(10,-50),(13,0)],r=[(-10,-50),(-13,0)],a=[(24,-122),(10,-112)],o=[(-22,-120),(-4,-110)],ln=0,w=0),
'sit':dict(l=[(40,-16),(8,-4)],r=[(-38,-16),(-6,-2)],a=[(28,-82),(30,-54)],o=[(-28,-82),(-28,-54)],ln=0,w=0,dy=66),
}
def figure(c,x,y,h,sp,pose='stand',f=1,view='q',rot=0,wpn=True):
    """발끝 (x,y), 키 h"""
    s=h/196;tf(c,x,y,s,f,rot);c.scale(1.16,.70);g=sp.get;L=max(2.1,1.5/s);p=POSE[pose];ln=p['ln'];dy=p.get('dy',0);k=g('robe',JJ);u=g('under',WHT);t=g('trou','#d9cfb8');bk=view=='back';arm=g('armor');fat=g('fat',1)
    sh=lambda q,i=0:(q[0]*fat+ln*.9,q[1]+(0))
    hip=(0,-96+dy);nk=(ln,-158+dy)
    if view!='none':c.drawPath(circ(4,0,46*fat,9),P('#000000',.35,0,4))
    if g('cape') and not bk:ink(c,blob([(ln-20,-154+dy),(ln+18,-154+dy),(30,-90+dy),(20,-22),(-30,-14),(-62,-24),(-46,-80+dy)]),g('cape'),L,tex=folds('#000000',7,.45,3))
    if g('quiver'):
        ink(c,limb([(ln-28,-160+dy),(-12,-104+dy)],[8,8]),'#6a3a22',L*.8);[brush(c,[(ln-26-i*4,-164+dy),(ln-34-i*4,-184+dy)],4,1.5,q) for i,q in enumerate((RED,WHT,JJ))]
    # 뒷팔
    def arm_(q,front):
        S0=(ln+(18 if front else -18)*fat,-148+dy);E0=sh(q[0]);W=sh(q[1]);
        slk=k if not g('sleeve') else g('sleeve');wd=g('slv',13)
        if g('bare'):ink(c,limb([S0,E0,W],[9,8,6]),g('skin',SKN),L*.9)
        else:
            vx,vy=W[0]-E0[0],W[1]-E0[1];l=math.hypot(vx,vy) or 1
            if wd>10:
                ink(c,poly(spl([(S0[0]-7,S0[1]-8),((S0[0]+E0[0])/2+2,(S0[1]+E0[1])/2-9),(E0[0]+vx/l*3,E0[1]-8),(W[0]-vx/l*4,W[1]-7)],6)+spl([(W[0]-vx/l*2,W[1]+wd*1.25),(E0[0],E0[1]+wd*1.5),(S0[0]-3,S0[1]+15)],6)),slk,L,tex=folds(dk(slk,.6),4,.55,2))
                line(c,[(W[0]-vx/l*4,W[1]-7),(W[0]-vx/l*2,W[1]+wd*1.25)],4,u)
            else:
                ink(c,limb([S0,E0,W],[10,9,7]),slk,L,tex=folds(dk(slk,.6),4,.5,1.8));ink(c,limb([((E0[0]*2+W[0])/3,(E0[1]*2+W[1])/3),W],[8.4,7]),g('guardc','#3a2a22'),L*.8,tex=stripes('#c9973f',3,1.3))
        return W
    def hand(W):ink(c,circ(W[0],W[1],6.2),g('glove',g('skin',SKN)),L*.8,.3,.3)
    W2=arm_(p['o'],0);
    if sp.get('off') and wpn:weapon(c,sp['off'],W2[0],W2[1],g('offrot',-30),g('offs',1),L*.9)
    hand(W2)
    # 다리
    for q,cc in((p['r'],dk(t,.18)),(p['l'],t)):
        K=(q[0][0]*fat,q[0][1]+(dy*.3 if pose!='kneel' else 0));F=(q[1][0]*fat,q[1][1])
        ink(c,limb([(hip[0]+(6 if q is p['l'] else -6),hip[1]),K,(F[0],F[1]-14)],[15,13,8]),cc,L,tex=folds(dk(t,.5),4,.5,2));ink(c,limb([((K[0]+F[0]*2)/3,(K[1]+F[1]*2)/3-4),(F[0],F[1]-7)],[9,7.5]),g('wrap',WHT),L*.8,tex=stripes('#7a6a4a',2,1.2))
        ink(c,blob([(F[0]-8,F[1]-11),(F[0]+6,F[1]-11),(F[0]+17,F[1]-5),(F[0]+18,F[1]),(F[0]-9,F[1])]),g('shoe','#2b2322'),L*.8)
    # 치마폭(도포 자락)
    hem=g('hem',-30);wd=g('wide',30)*fat;sw=(p['l'][1][0]+p['r'][1][0])*.2
    if hem is not None and pose not in('sit',):
        yh=hem if pose!='kneel' else -6;a=min(p['r'][1][0],-wd)*1;b=max(p['l'][1][0],wd)
        sk=poly(spl([(-15*fat,-104+dy),(-22*fat,-80+dy),(a*.98-4,yh)],6)+spl([(a*.98-4,yh),(sw-8,yh+9),(b*.98+4,yh-1)],6)+spl([(b*.98+4,yh-1),(22*fat,-80+dy),(15*fat,-104+dy)],6))
        ink(c,sk,k,L,tex=folds(dk(k,.65),9,.6,2.4,1.5));c.save();c.clipPath(sk,skia.ClipOp.kIntersect,True);c.drawPath(curve([(a*.98-4,yh),(sw-8,yh+9),(b*.98+4,yh-1)]),P(g('trim',u),1,9));c.restore()
        if not bk and g('slit',1):brush(c,[(6,-98+dy),(9,-66+dy),(14,yh+4)],3,1,dk(k,.75))
    elif pose=='sit':ink(c,blob([(-14,-44),(14,-44),(46,-20),(44,-2),(0,4),(-44,-2),(-46,-20)]),t,L,tex=folds(dk(t,.5),6,.5,2,.4))
    # 윗몸
    bd=poly(spl([(-22*fat+ln,-150+dy),(-23*fat+ln*.7,-126+dy),(-16*fat,-98+dy)],6)+spl([(16*fat,-98+dy),(23*fat+ln*.7,-126+dy),(21*fat+ln,-150+dy),(ln,-158+dy)],6));ink(c,bd,k,L,tex=folds(dk(k,.6),5,.5,2))
    if arm:
        ink(c,poly(spl([(-22*fat+ln,-148+dy),(-22*fat,-112+dy),(-25*fat,-76+dy)],5)+spl([(25*fat,-76+dy),(22*fat,-112+dy),(21*fat+ln,-148+dy),(ln,-140+dy)],5)),arm,L,tex=studs(g('stud',GLD),9,1.6));
        for d in(-1,1):ink(c,blob([(d*17*fat+ln,-156+dy),(d*32*fat+ln,-150+dy),(d*34*fat+ln,-134+dy),(d*20*fat+ln,-134+dy)]),g('pauld',GLD),L*.9,.4,.4)
    elif not bk:
        # 깃과 동정
        c.drawPath(curve([(ln-9,-158+dy),(ln+2,-138+dy),(ln+12,-120+dy)]),P(INK,1,10));c.drawPath(curve([(ln-9,-158+dy),(ln+2,-138+dy),(ln+12,-120+dy)]),P(g('collar',u),1,7));c.drawPath(curve([(ln+11,-158+dy),(ln+4,-142+dy)]),P(INK,1,9));c.drawPath(curve([(ln+11,-158+dy),(ln+4,-142+dy)]),P(g('collar',u),1,6))
    if g('vest') and not arm:
        for d in(-1,1):ink(c,poly([(d*8+ln,-156+dy),(d*22*fat+ln,-150+dy),(d*17*fat,-100+dy),(d*21*fat,-58+dy),(d*6,-58+dy),(d*5,-100+dy)]),g('vest'),L*.9,tex=folds(dk(g('vest'),.6),4,.5,2))
        if bk:ink(c,poly([(-20*fat+ln,-152+dy),(20*fat+ln,-152+dy),(24*fat,-46+dy),(-24*fat,-46+dy)]),g('vest'),L*.9,tex=folds(dk(g('vest'),.6),5,.5,2.4))
    if g('fur'):ink(c,blob([(-34*fat+ln,-148+dy),(-16+ln,-164+dy),(16+ln,-164+dy),(34*fat+ln,-148+dy),(26*fat+ln,-132+dy),(ln,-140+dy),(-26*fat+ln,-132+dy)]),g('fur'),L,tex=fur(dk(g('fur'),.5),70,11))
    if bk and g('emb'):bellmark(c,0,-120+dy if not g('vest') else -112+dy,11,g('emb'))
    be=g('belt',RED);ink(c,limb([(-17*fat,-100+dy),(0,-96+dy),(17*fat,-100+dy)],[4.6,4.6,4.6]),be,L*.8)
    if not bk:brush(c,[(3,-97+dy),(10,-78+dy),(6,-58+dy)],5,1.6,be);brush(c,[(3,-97+dy),(1,-80+dy),(-5,-66+dy)],4.6,1.6,be)
    # 머리
    if g('cape') and bk:ink(c,blob([(-18,-154+dy),(18,-154+dy),(38,-90+dy),(50,-22),(0,-12),(-50,-22),(-38,-90+dy)]),g('cape'),L,tex=folds('#000000',8,.45,3.4));bk and g('emb') and bellmark(c,0,-96+dy,15,g('emb'))
    c.save();c.scale(1/1.16,1/.70);head(c,ln*1.35*1.16,(-158+dy)*.70-25,g('hr',17)*2.0,{**sp},1,view,ln*.25);c.restore()
    # 앞팔과 무기
    W=sh(p['a'][1]);w=g('wpn') if wpn else None
    if w and pose=='bow' or w=='bow' and pose!='bow':
        pass
    W=arm_(p['a'],1)
    if w:
        if w=='bow':
            c.save();c.translate(*W);c.scale(1.05,1.05);bowd(c,L*.9,46 if pose=='bow' else 0);c.restore()
            if pose=='bow':line(c,[(ln-2,-146+dy),(W[0]+14,W[1])],2.4,'#d8c9a0',1,1);ink(c,poly([(W[0]+12,W[1]-4),(W[0]+24,W[1]),(W[0]+12,W[1]+4)]),'#c9d2d6',L*.6)
        else:weapon(c,w,W[0],W[1],g('wrot',p['w']),g('ws',1),L*.9,g('wglow'))
    hand(W)
    if g('shield'):
        sx,sy=(W2[0]-4,W2[1]-4);ink(c,circ(sx,sy,g('shr',27)),g('shield'),L,tex=None)
        for q in(.78,.5):c.drawPath(circ(sx,sy,g('shr',27)*q),P(dk(g('shield'),.5),.8,2))
        ghostface(c,sx,sy,g('shr',27)*.46,L*.8)
    c.restore()
def ghostface(c,x,y,r,L=2,col=RED):
    """귀면 무늬(직접 지은 단순한 얼굴)"""
    ink(c,blob([(x-r,y-r*.5),(x,y-r),(x+r,y-r*.5),(x+r*.9,y+r*.5),(x,y+r),(x-r*.9,y+r*.5)]),col,L)
    for d in(-1,1):c.drawCircle(x+d*r*.42,y-r*.12,r*.25,P('#f6e7b8'));c.drawCircle(x+d*r*.42,y-r*.1,r*.11,P(INK));brush(c,[(x+d*r*.14,y-r*.3),(x+d*r*.5,y-r*.55),(x+d*r*.85,y-r*.4)],r*.2,r*.04,GLD)
    c.drawRect(skia.Rect.MakeXYWH(x-r*.45,y+r*.35,r*.9,r*.22),P('#f8efd8'));[line(c,[(x-r*.45+r*.9*i/5,y+r*.35),(x-r*.45+r*.9*i/5,y+r*.57)],max(1,r*.05)) for i in range(6)]
def bellmark(c,x,y,r,col=GLD,lw=None):
    """우리 문장: 그믐달을 품은 방울"""
    q=circ(x,y+r*.1,r*.8);m=skia.Op(q,circ(x+r*.28,y-r*.1,r*.66),skia.PathOp.kDifference_PathOp);c.drawPath(m,P(col));c.drawCircle(x+r*.2,y+r*.02,r*.33,P(col));c.drawPath(circ(x,y-r*.86,r*.2),P(col,1,r*.12));c.drawRect(skia.Rect.MakeXYWH(x+r*.2-r*.2,y+r*.02,r*.4,r*.07),P(INK,.85))
