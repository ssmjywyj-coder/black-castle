# 배경 그리기: 먹 산수 + 단청
from yokai_list import *
def grad(c,w,h,cols,pos=None):
    p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([(0,0),(0,h)],[H(x) for x in cols],pos));c.drawRect(skia.Rect.MakeWH(w,h),p)
SKYS=dict(dusk=('#1c2b3c','#4c5560','#c98a55','#e0b06a'),night=('#0c1420','#17283a','#2c4452','#4a6264'),snow=('#33475a','#7d93a0','#c3ced0','#dfe3de'),fog=('#22332f','#4a5f56','#8a9a84','#a9b397'),dawn=('#2c3a52','#8a7a86','#e09a6a','#f4d490'),red=('#1e1218','#4a1c20','#a03a24','#d98a4a'),violet=('#140f22','#2c2246','#5a4070','#8a6a86'),inside=('#1a1514','#2c2220','#3c2e26','#4a382c'),day=('#3c6478','#8fb0ac','#d8d2ac','#ecdcae'))
def sky(c,w,h,k):grad(c,w,h,SKYS[k])
def mount(c,w,y,hh,col,n=5,seed=1,fogc=None):
    r=random.Random(seed);pts_=[(-40,y+40)]
    for i in range(n*2+1):pts_.append((w*i/(n*2),y-(hh*r.uniform(.55,1) if i%2 else hh*r.uniform(.1,.35))))
    pts_+=[(w+40,y+40)];s=spl(pts_,8);q=poly([(-40,y+400)]+s+[(w+40,y+400)])
    p=P(col);p.setShader(skia.GradientShader.MakeLinear([(0,y-hh),(0,y+hh*.5)],[H(dk(col,.25)),H(fogc or lt(col,.35))]));c.drawPath(q,p);c.drawPath(poly(s,False),P(INK,.55,3))
    for i in range(len(s)):
        if r.random()<.4:
            x,yy=s[i];brush(c,[(x,yy+4),(x+r.uniform(-14,14),yy+hh*.2),(x+r.uniform(-24,24),yy+hh*.42)],5,1,INK,.28)
def pine(c,x,y,h,col='#35593f',f=1,snow=0,L=2.6):
    w=h*.5;ink(c,limb([(x,y),(x+f*h*.1,y-h*.35),(x-f*h*.05,y-h*.65),(x+f*h*.06,y-h*.9)],[h*.055,h*.045,h*.032,h*.015]),'#6a4030',L,tex=scales('#2c1812',h*.05))
    for dx,dy,s in((-.3,-.5,.7),(.36,-.58,.75),(-.26,-.74,.62),(.26,-.82,.55),(.02,-.95,.6)):
        X=x+f*dx*h*.75;Y=y+dy*h;line(c,[(x,Y+h*.06),(X,Y)],h*.018);W=w*s*.62
        q=blob([(X-W,Y+W*.18),(X-W*.72,Y-W*.2),(X-W*.25,Y-W*.42),(X+W*.3,Y-W*.4),(X+W*.75,Y-W*.16),(X+W,Y+W*.2),(X,Y+W*.3)]);ink(c,q,col,L,tex=fur(lt(col,.35),26,W*.22,-1.57,1.6,.7,.9))
        if snow:c.drawPath(blob([(X-W*.8,Y-W*.1),(X-W*.25,Y-W*.45),(X+W*.3,Y-W*.43),(X+W*.8,Y-W*.08),(X,Y-W*.14)]),P('#f4f4ec',.95))
def maple(c,x,y,h,cols=('#a8432a','#c9702c','#8c2f22'),L=2.4):
    ink(c,limb([(x,y),(x+h*.03,y-h*.4),(x-h*.04,y-h*.6)],[h*.05,h*.035,h*.02]),'#4a3026',L)
    for dx,dy,s in((-.22,-.5,.24),(.24,-.52,.25),(-.12,-.72,.26),(.14,-.76,.24),(0,-.6,.3)):line(c,[(x,y-h*.4),(x+dx*h,y+dy*h)],h*.018);ink(c,blob([(x+dx*h+math.cos(a)*s*h*rnd.uniform(.8,1.1),y+dy*h+math.sin(a)*s*h*.7*rnd.uniform(.8,1.1)) for a in [i*.785 for i in range(8)]]),rnd.choice(cols),L,tex=spots(rnd.choice(cols)+'',26,h*.02))
def giwa(c,x,y,w,h,col='#39424a',L=3,snow=0,ov=.14,dan=1):
    """기와지붕. (x,y)=처마 가운데, w 처마 폭, h 지붕 높이"""
    a=w*.5*(1+ov);t=w*.34
    q=poly(spl([(x-a,y-h*.16),(x-w*.3,y+h*.06),(x,y+h*.1),(x+w*.3,y+h*.06),(x+a,y-h*.16)],6)+spl([(x+a,y-h*.16),(x+w*.4,y-h*.42),(x+t,y-h)],6)+spl([(x+t,y-h),(x,y-h*.9),(x-t,y-h)],6)+spl([(x-t,y-h),(x-w*.4,y-h*.42),(x-a,y-h*.16)],6))
    ink(c,q,col,L,.4,.25);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);n=max(4,int(min(w/17,w/(upx(c)*3.4))))
    for i in range(n+1):
        u=i/n*2-1;n>6 and line(c,[(x+u*t,y-h*.95),(x+u*(t+a)*.53,y-h*.45),(x+u*a,y+h*.1)],max(2,w/n*.2),dk(col,.6),.8);line(c,[(x+u*t-2,y-h*.95),(x+u*(t+a)*.53-2,y-h*.45),(x+u*a-2,y+h*.1)],max(1,w/n*.07),lt(col,.4),.6)
    if snow:c.drawPath(blob([(x-a,y-h*.3),(x-t,y-h*1.1),(x+t,y-h*1.1),(x+a,y-h*.3),(x+w*.3,y-h*.34),(x,y-h*.22),(x-w*.3,y-h*.38)]),P('#eef1ee',.93))
    c.restore();ink(c,limb(spl([(x-t*1.04,y-h*1.04),(x,y-h*.92),(x+t*1.04,y-h*1.04)],6),[h*.07,h*.06,h*.07],2),dk(col,.15),L)
    for d in(-1,1):ink(c,limb([(x+d*t,y-h),(x+d*w*.41,y-h*.42),(x+d*a,y-h*.18)],[h*.05,h*.045,h*.05]),dk(col,.1),L*.9);ink(c,circ(x+d*t*1.06,y-h*1.08,h*.1),dk(col,.05),L*.9)
    for i in range(n):
        u=(i+.5)/n*2-1;yy=y+h*.1-(u*u)*h*.26+2;ink(c,circ(x+u*a*.97,yy,w/n*.27),lt(col,.18),max(1,L*.5),.2,.3)
def hanok(c,x,y,w,h,col='#39424a',L=3,lit=1,snow=0,dan=0,broken=0):
    """한옥. (x,y)=바닥 가운데"""
    b=h*.42;ink(c,poly([(x-w*.5,y),(x+w*.5,y),(x+w*.5,y-h*.08),(x-w*.5,y-h*.08)]),'#8a8272',L,tex=stripes(INK,int(w/24)+1,2,.5));yb=y-h*.08
    ink(c,poly([(x-w*.44,yb),(x+w*.44,yb),(x+w*.44,yb-b),(x-w*.44,yb-b)]),'#d9cba8' if not dan else '#8c3424',L);n=max(3,int(w/62))
    for i in range(n):
        X=x-w*.44+w*.88*i/n;W=w*.88/n;q=poly([(X+W*.14,yb-b*.1),(X+W*.86,yb-b*.1),(X+W*.86,yb-b*.82),(X+W*.14,yb-b*.82)]);op=broken and i%3==1
        ink(c,q,('#f6cf7a' if lit else '#b8ab8a') if not op else '#1a1614',L*.8,.2,.3)
        if not op:
            for k in range(1,4):line(c,[(X+W*(.14+.18*k),yb-b*.1),(X+W*(.14+.18*k),yb-b*.82)],1.6,'#4a2c1c',.9)
            for k in range(1,5):line(c,[(X+W*.14,yb-b*(.1+.145*k)),(X+W*.86,yb-b*(.1+.145*k))],1.6,'#4a2c1c',.9)
        if lit and not op:glow(c,X+W/2,yb-b*.45,W*.9,'#ffb850',.3)
    for i in range(n+1):X=x-w*.44+w*.88*i/n;ink(c,poly([(X-w*.014,yb),(X+w*.014,yb),(X+w*.014,yb-b),(X-w*.014,yb-b)]),'#6a3524' if not dan else '#a8371f',L*.8)
    if dan:
        for i in range(n*3):X=x-w*.46+w*.92*(i+.5)/(n*3);ink(c,poly([(X-w*.014,yb-b-4),(X+w*.014,yb-b-4),(X+w*.014,yb-b+h*.055),(X-w*.014,yb-b+h*.055)]),['#3f7a63','#a8371f','#2f5c86'][i%3],L*.5,.1,.3)
    giwa(c,x,yb-b+h*.01,w*.98,h*.5,col,L,snow)
def wall(c,x0,x1,y,h,L=2.6,col='#8f8672',snow=0,broken=0):
    """기와 얹은 돌담"""
    q=poly([(x0,y),(x1,y),(x1,y-h),(x0,y-h)]);ink(c,q,'#b9a67e',L);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);yy=y;k=0
    while yy>y-h:
        x=x0-(k%2)*12
        while x<x1:W=rnd.uniform(18,32);ink(c,blob([(x+3,yy-2),(x+W-2,yy-3),(x+W-3,yy-h*.24),(x+4,yy-h*.25)]),mix(col,'#5f5a50',rnd.random()*.6),1.5,.3,.3);x+=W
        yy-=h*.27;k+=1
    c.restore()
    if x1-x0>10:
        ink(c,poly([(x0-5,y-h+3),(x1+5,y-h+3),(x1,y-h*1.28),(x0,y-h*1.28)]),'#3c444b',L);[line(c,[(X,y-h*1.27),(X-2,y-h+3)],2.4) for X in range(int(x0)+6,int(x1),11)]
        if snow:c.drawPath(poly([(x0-4,y-h*1.14),(x1+4,y-h*1.14),(x1,y-h*1.34),(x0,y-h*1.34)]),P('#eef1ee'))
def sotdae(c,x,y,h,col=JJ,L=2.6,n=1,rib=1):
    """솟대: 장대 위의 나무새"""
    ink(c,limb([(x,y),(x+2,y-h)],[h*.02+1.6,h*.012+1.2]),'#7a4a2c',L);ink(c,limb([(x-h*.13,y-h*.985),(x+h*.15,y-h)],[2+h*.007,2+h*.007]),'#6a3c22',L*.8)
    def bird(X,Y,s,f=1):ink(c,blob([(X-f*s*1.1,Y-s*.12),(X-f*s*.2,Y-s*.32),(X+f*s*.5,Y-s*.22),(X+f*s*.66,Y-s*.72),(X+f*s*.92,Y-s*.84),(X+f*s*1.3,Y-s*.62),(X+f*s*.92,Y-s*.52),(X+f*s*.78,Y),(X,Y+s*.26),(X-f*s*.7,Y+s*.16)]),'#8a5a34',L*.9,tex=stripes('#4a2a16',6,2,.6));c.drawCircle(X+f*s*.93,Y-s*.68,s*.06+1,P(INK))
    bird(x+h*.02,y-h-h*.03,h*.12)
    if rib:
        for d,cc in((-1,RED),(1,YEL)):brush(c,[(x,y-h*.94),(x+d*h*.06,y-h*.8),(x+d*h*.03,y-h*.66)],h*.022+2,1,cc)
        q=poly(spl([(x+3,y-h*.9),(x+h*.1,y-h*.88),(x+h*.2,y-h*.9)],5)+spl([(x+h*.19,y-h*.5),(x+h*.1,y-h*.44),(x+3,y-h*.5)],5));ink(c,q,col,L,tex=folds('#000000',4,.35,3));bellmark(c,x+h*.105,y-h*.69,h*.055,GLD)
def jars(c,x,y,s=1,n=3):
    for i in range(n):
        X=x+i*26*s-(n-1)*13*s;r=(17-(i%2)*4)*s;ink(c,blob([(X-r*.6,y),(X-r,y-r*.9),(X-r*.6,y-r*1.8),(X+r*.6,y-r*1.8),(X+r,y-r*.9),(X+r*.6,y)]),'#5a3626',2.4,.5,.5);ink(c,circ(X,y-r*1.85,r*.72,r*.2),'#4a2c20',2)
def stall(c,x,y,s=1,col=RED):
    for d in(-1,1):line(c,[(x+d*50*s,y),(x+d*48*s,y-92*s)],5*s,'#5a3826')
    ink(c,poly([(x-50*s,y-22*s),(x+50*s,y-22*s),(x+54*s,y),(x-54*s,y)]),'#7a4f30',2.4);
    for i in range(7):ink(c,circ(x-40*s+i*13*s,y-28*s,8*s),['#c9502c','#d9a23a','#7a9a4a'][i%3],2)
    for i in range(6):ink(c,poly([(x-62*s+i*20.6*s,y-74*s+4),(x-41*s+i*20.6*s,y-74*s+4),(x-36*s+i*14*s,y-108*s),(x-44*s+i*14.6*s,y-108*s)]),[WHT,col][i%2],2)
def well(c,x,y,s=1):
    ink(c,circ(x,y-8*s,34*s,15*s),'#8a8474',2.6);c.drawPath(circ(x,y-12*s,24*s,9*s),P('#14202a'));
    for i in range(9):ink(c,circ(x-30*s+i*7.6*s,y+3*s-abs(i-4)*1.6*s,5*s,6*s),'#9a927e',1.8)
def rocks(c,x,y,s=1,n=3,col='#6a6c68',snow=0):
    for i in range(n):
        X=x+(i-(n-1)/2)*44*s;r=s*rnd.uniform(24,40);q=blob([(X-r,y),(X-r*.8,y-r*.7),(X-r*.1,y-r*1.1),(X+r*.7,y-r*.7),(X+r,y),(X,y+r*.15)]);ink(c,q,col,2.8,tex=folds(dk(col,.6),6,.5,2.6,1.2))
        if snow:c.drawPath(blob([(X-r*.8,y-r*.66),(X-r*.1,y-r*1.14),(X+r*.7,y-r*.7),(X,y-r*.62)]),P('#f2f3ee'))
def reeds(c,x,y,s=1,n=12,col='#7d7a46'):
    for i in range(n):X=x+rnd.uniform(-40,40)*s;h=rnd.uniform(40,90)*s;k=rnd.uniform(-14,14)*s;brush(c,[(X,y),(X+k*.3,y-h*.6),(X+k,y-h)],3*s,1,dk(col,.2));(i%3==0) and ink(c,limb([(X+k*.8,y-h*.86),(X+k*1.1,y-h*1.1)],[4*s,3*s]),'#6a4226',1.5)
def ground(c,w,y,h,col,kind='dirt',seed=3):
    r=random.Random(seed);p=P(col);p.setShader(skia.GradientShader.MakeLinear([(0,y),(0,y+h)],[H(lt(col,.1)),H(dk(col,.45))]));c.drawRect(skia.Rect.MakeXYWH(0,y,w,h),p)
    for i in range(int(w*h/2600)):
        X,Y_=r.uniform(0,w),y+r.uniform(0,1)**.8*h;s=(Y_-y)/h*.9+.35
        if kind=='stone':ink(c,blob([(X-22*s,Y_),(X-14*s,Y_-7*s),(X+13*s,Y_-8*s),(X+23*s,Y_-1),(X+12*s,Y_+7*s),(X-15*s,Y_+7*s)]),mix(col,r.choice(['#8a8472','#4c4a46','#6c6a62']),.5),1.4,.25,.25)
        elif kind=='snow':brush(c,[(X-26*s,Y_),(X,Y_-5*s),(X+28*s,Y_+1)],5*s,1,'#8fa3b0',.35)
        elif kind=='water':line(c,[(X-28*s,Y_),(X,Y_-5*s),(X+28*s,Y_)],2,lt(col,.45),.5)
        elif kind=='wood':pass
        else:brush(c,[(X-14*s,Y_),(X,Y_-3*s),(X+15*s,Y_)],3.5*s,1,dk(col,.5) if i%2 else lt(col,.3),.4)
    if kind=='wood':
        for i in range(9):Y_=y+h*(i/9)**1.5;line(c,[(0,Y_),(w,Y_)],3,INK,.7)
        for i in range(14):X=w*(i/13);line(c,[(w/2+(X-w/2)*.6,y),(X+(X-w/2)*.8,y+h)],2,INK,.35)
def mist(c,w,y,n=5,col='#e8e6d4',a=.35,seed=2):
    r=random.Random(seed)
    for i in range(n):
        X,Y_=r.uniform(0,w),y+r.uniform(-50,50);c.drawPath(circ(X,Y_,r.uniform(160,300),r.uniform(14,34)),P(col,a*r.uniform(.5,1),0,22))
def snowfall(c,w,h,n=130,seed=5):
    r=random.Random(seed);[c.drawCircle(r.uniform(0,w),r.uniform(0,h),r.uniform(1.2,4.2),P('#ffffff',r.uniform(.5,.95))) for _ in range(n)]
def petals(c,w,h,n=40,cols=('#c9502c','#d98a3a'),seed=5):
    r=random.Random(seed)
    for _ in range(n):X,Y_=r.uniform(0,w),r.uniform(0,h);s=r.uniform(3,7);c.save();c.translate(X,Y_);c.rotate(r.uniform(0,360));c.drawPath(blob([(-s,0),(0,-s*.5),(s,0),(0,s*.5)]),P(r.choice(cols),.9));c.restore()
def themoon(c,x,y,r,thin=1):
    glow(c,x,y,r*2.6,'#f4e2a8',.35);c.drawCircle(x,y,r,P('#f6e9be'))
    if thin:c.drawPath(skia.Op(circ(x,y,r+1),skia.Op(circ(x,y,r+1),circ(x-r*.34,y-r*.14,r*.95),skia.PathOp.kDifference_PathOp),skia.PathOp.kDifference_PathOp),P('#2a3644',.96))
def fire(c,x,y,s=1):
    [ink(c,limb([(x-d*26*s,y+4),(x+d*20*s,y-10*s)],[5*s,4*s]),'#5a3422',2) for d in(-1,1)];flame(c,x,y-20*s,22*s,('#a8371f','#e8842c','#ffe29a'));glow(c,x,y-20*s,150*s,'#ff9a3a',.45)
def gate(c,x,y,w,h,op=0,dan=1,L=3.2,lit=1,snow=0):
    """성문: 돌 홍예 위의 누각"""
    b=h*.5;q=poly([(x-w*.5,y),(x+w*.5,y),(x+w*.46,y-b),(x-w*.46,y-b)]);ink(c,q,'#8c8676',L);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True)
    for j in range(9):
        Y_=y-b*j/9;line(c,[(x-w*.5,Y_),(x+w*.5,Y_)],2,INK,.6)
        for i in range(12):X=x-w*.5+w*(i+(j%2)*.5)/11;line(c,[(X,Y_),(X,Y_-b/9)],2,INK,.5)
    c.restore();a=w*.15;arch=poly([(x-a,y)]+spl([(x-a,y-b*.45),(x-a*.7,y-b*.74),(x,y-b*.84),(x+a*.7,y-b*.74),(x+a,y-b*.45)],6)+[(x+a,y)]);ink(c,arch,'#f2c069' if op else '#3c241a',L,.2,.2)
    if op:glow(c,x,y-b*.35,a*2.4,'#ffc45a',.6)
    else:line(c,[(x,y),(x,y-b*.84)],3);[c.drawCircle(x+d*a*.3,y-b*(.12+.13*k),3.4,P(GLD)) for d in(-2,-1,1,2) for k in range(5)]
    hanok(c,x,y-b+4,w*.74,h*.62,'#3a444c',L,lit,snow,dan)
def palace(c,x,y,w,h,L=3.2,lit=1):
    for i in(0,1,2):ink(c,poly([(x-w*(.56-.04*i),y-i*h*.05),(x+w*(.56-.04*i),y-i*h*.05),(x+w*(.56-.04*i),y-(i+1)*h*.05),(x-w*(.56-.04*i),y-(i+1)*h*.05)]),'#a59c86',L*.8)
    hanok(c,x,y-h*.15,w,h*.66,'#33414a',L,lit,0,1);ink(c,poly([(x-w*.3,y-h*.6),(x+w*.3,y-h*.6),(x+w*.3,y-h*.74),(x-w*.3,y-h*.74)]),'#8c3424',L);giwa(c,x,y-h*.72,w*.74,h*.27,'#33414a',L)
def throne(c,x,y,s=1):
    ink(c,poly([(x-150*s,y-20*s),(x+150*s,y-20*s),(x+150*s,y-330*s),(x-150*s,y-330*s)]),JJ,3.4)
    c.drawCircle(x-80*s,y-270*s,26*s,P('#e0452c'));c.drawCircle(x+80*s,y-270*s,26*s,P('#f2e8cf'))
    for i,(X,h_) in enumerate(((-100,120),(-50,160),(0,200),(50,160),(100,120))):ink(c,poly(spl([(x+(X-44)*s,y-40*s),(x+(X-16)*s,y-(h_*.8)*s),(x+X*s,y-(h_+30)*s),(x+(X+16)*s,y-h_*.8*s),(x+(X+44)*s,y-40*s)],6)),'#3f7a63' if i%2 else '#3a6a86',2.6)
    ink(c,poly([(x-70*s,y),(x+70*s,y),(x+70*s,y-44*s),(x-70*s,y-44*s)]),'#9c2a24',3);ink(c,poly([(x-62*s,y-44*s),(x+62*s,y-44*s),(x+54*s,y-150*s),(x,y-178*s),(x-54*s,y-150*s)]),'#a8371f',3);ink(c,circ(x,y-120*s,20*s),GLD,2.4);ink(c,poly([(x-96*s,y+18*s),(x+96*s,y+18*s),(x+90*s,y),(x-90*s,y)]),GLD,2.6)
def bigbell(c,x,y,w,h,crack=0,glowc=None):
    if glowc:glow(c,x,y+h*.5,w*1.7,glowc,.7)
    bell_(c,x,y,w,h)
    if crack:
        q=[(x+w*.1,y+h),(x+w*.03,y+h*.75),(x+w*.13,y+h*.58),(x+w*.05,y+h*.36)];brush(c,q,9,2,'#1a1210');crack==2 and (brush(c,q,6,2,'#ffb03a'),glow(c,x+w*.08,y+h*.7,w*.5,'#ff8a2a',.6))
def bellhouse(c,x,y,w,h,bell=1,**k):
    for d in(-1,1):ink(c,poly([(x+d*w*.4-8,y),(x+d*w*.4+8,y),(x+d*w*.38+7,y-h*.66),(x+d*w*.38-7,y-h*.66)]),'#a8371f',3)
    if bell:line(c,[(x,y-h*.66),(x,y-h*.52)],7);bigbell(c,x,y-h*.53,w*.46,h*.42,**k)
    ink(c,poly([(x-w*.46,y-h*.62),(x+w*.46,y-h*.62),(x+w*.46,y-h*.7),(x-w*.46,y-h*.7)]),GRN,3,tex=studs(GLD,16,2.4));giwa(c,x,y-h*.68,w*1.1,h*.32)
def boat(c,x,y,s=1):ink(c,poly(spl([(x-150*s,y-34*s),(x-90*s,y+10*s),(x+90*s,y+10*s),(x+160*s,y-40*s)],6)+[(x+120*s,y-22*s),(x-120*s,y-20*s)]),'#6a4630',3,tex=folds('#2c1a10',6,.6,3,0))
def cart(c,x,y,s=1,bell=0):
    bell and bigbell(c,x,y-190*s,120*s,130*s);ink(c,poly([(x-100*s,y-58*s),(x+130*s,y-58*s),(x+120*s,y-36*s),(x-100*s,y-36*s)]),'#7a5030',3)
    if not bell:
        for i in range(5):ink(c,blob([(x-80*s+i*36*s-20*s,y-58*s),(x-80*s+i*36*s-18*s,y-92*s),(x-80*s+i*36*s+12*s,y-94*s),(x-80*s+i*36*s+18*s,y-58*s)]),'#cdb98a',2.6)
    for d in(-50,64):ink(c,circ(x+d*s,y-22*s,34*s),'#6a4228',3);c.drawPath(circ(x+d*s,y-22*s,24*s),P('#2a1c16'));[line(c,[(x+d*s,y-22*s),(x+d*s+math.cos(a)*30*s,y-22*s+math.sin(a)*30*s)],4*s,'#8a5c38') for a in [k*.785 for k in range(8)]]
def table(c,x,y,w,food=1,L=3):
    ink(c,poly([(x-w*.5,y),(x+w*.5,y),(x+w*.44,y-34),(x-w*.44,y-34)]),'#8a5632',L);[line(c,[(x+d*w*.42,y),(x+d*w*.4,y+36)],9,'#5a3420') for d in(-1,1)]
    for i in range(food and int(w/46)):X=x-w*.38+i*46;ink(c,circ(X,y-22,15,7),WHT,2);ink(c,circ(X,y-27,10,5),['#f4eedd','#a8b86a','#c9703c'][i%3],1.6)
def cave(c,w,h):
    q=skia.Path();q.addRect(skia.Rect.MakeWH(w,h));r=random.Random(4);hole=blob([(w*.5+math.cos(a)*w*(.43+r.uniform(-.04,.04)),h*.46+math.sin(a)*h*(.34+r.uniform(-.02,.02))) for a in [i*math.pi/7 for i in range(14)]]);ink(c,skia.Op(q,hole,skia.PathOp.kDifference_PathOp),'#3a322e',5,.3,.1,folds('#120e0c',60,.5,6,1.2))
def yk(c,k,x,y,s,f=1,a=1):
    """요괴를 이 그림 크기에 맞춰 바로 그려요. y=발"""
    import mkyokai;c.save();c.translate(x,y);c.scale(f*s,s);c.translate(-300,-590);mkyokai.drawk(k,lambda L:c);c.restore()
def vign(c,w,h,a=.6):
    p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial((w/2,h*.45),h*.68,[H('#000000',0),H('#000000',0),H('#0a0808',a)],[0,.55,1]));c.drawRect(skia.Rect.MakeWH(w,h),p)
_G=None
def paper(im,a=.10):
    return im
def paper_old(im,a=.10):
    """붓질 느낌, 빛 번짐, 색 정리, 한지 결"""
    global _G;import numpy as np,cv2;from PIL import Image
    A=np.array(im.convert('RGB'));h,w=A.shape[:2];O=cv2.xphoto.oilPainting(A,2,1);A=cv2.addWeighted(A,.52,O,.48,0).astype(np.float32)/255
    L=A@np.array([.3,.59,.11],np.float32);B=cv2.GaussianBlur(A*np.clip((L[...,None]-.52)*2.4,0,1),(0,0),w*.016)+.6*cv2.GaussianBlur(A*np.clip((L[...,None]-.6)*2.4,0,1),(0,0),w*.05);A=1-(1-A)*(1-np.clip(B*.55,0,.8))
    D=A-cv2.GaussianBlur(A,(0,0),w*.012);A=A+D*.26
    L=(A@np.array([.3,.59,.11],np.float32))[...,None];A=A*(1+.10*(L-.5))+np.array([-.012,.0,.016],np.float32)*(1-L)+np.array([.022,.010,-.016],np.float32)*L
    rs=np.random.RandomState(3);n=rs.normal(0,1,(h,w)).astype(np.float32);n2=cv2.resize(rs.rand(h//3+1,w//9+1).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)-.5
    A=A*(1+a*.7*n2[...,None]+a*.16*n[...,None]);return Image.fromarray((A.clip(0,1)*255).astype('uint8'))

def sheet(W,H,z):
    """W×H 좌표를 z배 점 수로 그리는 캔버스"""
    s=skia.Surface(int(W*z)*SS,int(H*z)*SS);c=s.getCanvas();c.scale(z*SS,z*SS);return s,c
