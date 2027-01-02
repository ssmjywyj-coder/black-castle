# 먹선·바림(민화식 그라데이션) 그리기 도구. skia-python 만 써요. 모든 그림을 이 코드로 직접 그려요.
import skia, math, random
def H(c,a=1.0):
    if isinstance(c,int): return c
    c=c.lstrip('#'); r,g,b=(int(c[i:i+2],16) for i in(0,2,4)); return skia.Color(r,g,b,int(255*a))
def mix(a,b,t):
    A=[int(a.lstrip('#')[i:i+2],16) for i in(0,2,4)];B=[int(b.lstrip('#')[i:i+2],16) for i in(0,2,4)]
    return '#%02x%02x%02x'%tuple(max(0,min(255,int(x+(y-x)*t))) for x,y in zip(A,B))
dk=lambda c,t=.35:mix(c,'#120e10',t)
lt=lambda c,t=.3:mix(c,'#fff6df',t)
INK='#171215'
JJ='#1f4a63';RED='#a8371f';GRN='#3f7a63';YEL='#d39a35';WHT='#ece2cc';PUR='#5d2f52';SKN='#dcae86';BLK='#25212a';GLD='#c9973f';SKY='#7fa9ac'
rnd=random.Random(7)
def P(fill=None,a=1,st=0,blur=0,mode=None):
    p=skia.Paint(AntiAlias=True)
    if fill is not None:p.setColor(H(fill,a))
    if st:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if mode:p.setBlendMode(mode)
    return p
def poly(pts,close=True):
    q=skia.Path();q.moveTo(*pts[0])
    for a in pts[1:]:q.lineTo(*a)
    if close:q.close()
    return q
def spl(pts,n=10,close=False):
    """캣멀롬 곡선 점"""
    if len(pts)<3 and not close:
        (a,b),(c,d)=pts[0],pts[-1];return[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n+1)]
    L=len(pts);o=[]
    g=(lambda i:pts[i%L]) if close else (lambda i:pts[max(0,min(L-1,i))])
    for i in range(L if close else L-1):
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*p1[j]+(p2[j]-p0[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(3*p1[j]-p0[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    if not close:o.append(tuple(pts[-1]))
    return o
def blob(pts,n=10):return poly(spl(pts,n,True))
def curve(pts,n=10):return poly(spl(pts,n),False)
def limb(pts,rs,n=10,cap=True,wob=0):
    """굵기가 변하는 팔다리"""
    s=spl(pts,n);m=len(s);R=[]
    for i in range(m):
        u=i/(m-1)*(len(rs)-1);k=min(len(rs)-2,int(u)) if len(rs)>1 else 0;R.append(rs[k]+(rs[k+1]-rs[k])*(u-k) if len(rs)>1 else rs[0])
    A=[];B=[]
    for i,(x,y) in enumerate(s):
        a=s[max(0,i-1)];b=s[min(m-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;r=R[i]+(rnd.uniform(-wob,wob) if wob else 0)
        A.append((x-dy/l*r,y+dx/l*r));B.append((x+dy/l*r,y-dx/l*r))
    q=poly(A+B[::-1])
    if cap:
        for (x,y),r in((s[0],R[0]),(s[-1],R[-1])):
            if r>1:
                e=skia.Path();e.addCircle(x,y,r);q=U(q,e)
    return q
def U(*ps):
    b=skia.OpBuilder()
    for p in ps:b.add(p,skia.PathOp.kUnion_PathOp)
    return b.resolve()
def circ(x,y,r,ry=None):
    q=skia.Path();q.addOval(skia.Rect.MakeLTRB(x-r,y-(ry or r),x+r,y+(ry or r)));return q
def ink(c,path,col,lw=3,sh=.45,hi=.28,tex=None,ln=INK,g=None):
    """바탕색 → 위쪽 밝게, 아래쪽 바림 → 무늬 → 먹선"""
    b=path.getBounds();w=max(4,min(b.width(),b.height()))
    c.save();c.clipPath(path,skia.ClipOp.kIntersect,True)
    p=P(col);cs=[H(lt(col,hi)),H(col),H(dk(col,sh*.7))] if g is None else [H(x) for x in g]
    p.setShader(skia.GradientShader.MakeLinear([(b.left(),b.top()),(b.left()+b.width()*.25,b.bottom())],cs));c.drawRect(b.makeOutset(3,3),p)
    if sh:
        c.save();c.translate(-w*.05,-w*.06);c.drawPath(path,P(dk(col,.75),sh,w*.24,w*.09+.5));c.restore()
    if hi:
        c.save();c.translate(w*.05,w*.06);c.drawPath(path,P('#fff3d6',hi*.5,w*.07,w*.05+.5));c.restore()
    if tex:tex(c,b)
    c.restore()
    if lw:
        c.drawPath(path,P(ln,1,lw));c.save();c.translate(lw*.22,lw*.3);c.drawPath(path,P(ln,.55,lw*.75));c.restore()
def line(c,pts,lw=2,col=INK,a=1,n=8):c.drawPath(curve(pts,n),P(col,a,lw))
def brush(c,pts,w0,w1=.3,col=INK,a=1,n=8):
    """붓 획: 가운데가 굵고 끝이 가늘어요"""
    c.drawPath(limb(pts,[w1,w0,w0*.8,w1],n,False),P(col,a))
# ---- 무늬
def fur(col,n=120,L=14,ang=1.2,lw=1.6,a=.55,sp=.5):
    def f(c,b):
        for _ in range(n):
            x,y=rnd.uniform(b.left(),b.right()),rnd.uniform(b.top(),b.bottom());t=ang+rnd.uniform(-sp,sp);l=L*rnd.uniform(.6,1.3)
            brush(c,[(x,y),(x+math.cos(t)*l*.5+1,y+math.sin(t)*l*.5),(x+math.cos(t+.25)*l,y+math.sin(t+.25)*l)],lw,.2,col,a,3)
    return f
def scales(col,s=14,a=.6,lw=1.4):
    def f(c,b):
        y=b.top();k=0
        while y<b.bottom()+s:
            x=b.left()-(s/2 if k%2 else 0)
            while x<b.right()+s:
                c.drawArc(skia.Rect.MakeXYWH(x,y-s*.6,s,s*1.1),10,160,False,P(col,a,lw));x+=s
            y+=s*.55;k+=1
    return f
def folds(col,n=7,a=.5,lw=2,ang=1.45):
    def f(c,b):
        for i in range(n):
            x=b.left()+b.width()*(i+rnd.uniform(.1,.9))/n;y=b.top()+b.height()*rnd.uniform(0,.4);l=b.height()*rnd.uniform(.4,.8)
            brush(c,[(x,y),(x+math.cos(ang)*l*.5+rnd.uniform(-4,4),y+l*.5),(x+math.cos(ang)*l,y+l)],lw,.3,col,a,5)
    return f
def spots(col,n=18,r=6,a=.7):
    def f(c,b):
        for _ in range(n):
            q=r*rnd.uniform(.5,1.3);c.drawOval(skia.Rect.MakeXYWH(rnd.uniform(b.left(),b.right()),rnd.uniform(b.top(),b.bottom()),q*1.3,q),P(col,a))
    return f
def stripes(col,n=8,w=5,a=.85):
    def f(c,b):
        for i in range(n):
            x=b.left()+b.width()*(i+.5)/n+rnd.uniform(-4,4);brush(c,[(x,b.top()-4),(x+rnd.uniform(-8,8),b.top()+b.height()*.25),(x+6,b.top()+b.height()*.55)],w,.3,col,a)
    return f
def studs(col,s=15,r=2.2):
    def f(c,b):
        y=b.top()+s/2;k=0
        while y<b.bottom():
            x=b.left()+(s/2 if k%2 else 0)
            while x<b.right():
                c.drawCircle(x,y,r,P(col));c.drawCircle(x-r*.3,y-r*.3,r*.4,P('#fff3c8'));x+=s
            y+=s*.8;k+=1
    return f
def many(*fs):
    def f(c,b):
        for g in fs:g(c,b)
    return f
def glow(c,x,y,r,col,a=.8):
    p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeRadial((x,y),r,[H(col,a),H(col,a*.35),H(col,0)],[0,.4,1]));c.drawCircle(x,y,r,p)
def flame(c,x,y,r,cols=('#1f6f86','#4fc3c8','#e9fff2'),a=.95):
    """도깨비불"""
    glow(c,x,y,r*2.3,cols[1],.45)
    for k,(col,s) in enumerate(zip(cols,(1,.66,.34))):
        R=r*s;q=blob([(x,y+R),(x-R*.85,y+R*.3),(x-R*.5,y-R*.5),(x-R*.25,y-R*1.1),(x+R*.1,y-R*1.9),(x+R*.25,y-R*.8),(x+R*.75,y-R*.9),(x+R*.85,y+R*.2)])
        c.drawPath(q,P(col,a))
def cloud(c,x,y,w,col='#e8dfca',a=1,ln=INK,lw=2):
    """단청 구름: 소용돌이 덩어리"""
    q=U(*[circ(x+dx*w,y+dy*w,r*w) for dx,dy,r in((-.34,.04,.13),(-.14,-.05,.18),(.1,-.08,.2),(.32,.02,.14),(0,.07,.16))]);
    c.drawPath(q,P(col,a))
    if lw:
        c.drawPath(q,P(ln,a*.8,lw))
        for dx,dy,r in((-.14,-.05,.1),(.1,-.08,.11),(.32,.02,.07)):c.drawArc(skia.Rect.MakeXYWH(x+dx*w-r*w,y+dy*w-r*w,2*r*w,2*r*w),150,260,False,P(ln,a*.6,lw*.8))
def surf(w,h):
    s=skia.Surface(w,h);return s,s.getCanvas()
def save(s,f,q=86):
    im=s.makeImageSnapshot();import numpy as np;from PIL import Image
    a=im.toarray(colorType=skia.kRGBA_8888_ColorType);I=Image.fromarray(a,'RGBA')
    return I
