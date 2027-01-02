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
# ---- 픽셀 아트: 목표 점 하나를 SS배로 그린 뒤 줄여요
SS=6
def upx(c):
    M=c.getTotalMatrix();k=math.sqrt(abs(M.getScaleX()*M.getScaleY()-M.getSkewX()*M.getSkewY())) or 1;return SS/k
def ink(c,path,col,lw=3,sh=.45,hi=.28,tex=None,ln=None,g=None):
    """평평한 세 단계 색 + 한 점 테두리"""
    b=path.getBounds();w=max(.01,min(b.width(),b.height()));u=upx(c)
    if w<u*.35:return
    c.save();c.clipPath(path,skia.ClipOp.kIntersect,True)
    if w>u*3.2 and(sh or hi):
        d=max(u*1.0,min(w*.16,u*5));c.drawRect(b,P(mix(dk(col,.42),'#2a1440',.18)))
        c.save();c.translate(-d*.9,-d);c.drawPath(path,P(col));c.restore()
        if w>u*6:
            c.save();c.clipPath(path,skia.ClipOp.kIntersect,True);c.translate(-d*.9,-d);c.clipPath(path,skia.ClipOp.kIntersect,True);c.translate(d*1.9,d*2.0);c.clipPath(path,skia.ClipOp.kDifference,True);c.drawRect(b.makeOutset(d*4,d*4),P(lt(col,.30)));c.restore()
    else:c.drawRect(b,P(col))
    if tex and w>u*11:tex(c,b)
    c.restore()
    if lw and w>u*1.6:c.drawPath(path,P(ln or mix(col,'#140a14',.84),1,u*.95))
_NS={}
def grain(fx,fy,seed=3):
    k=(fx,fy,seed)
    if k not in _NS:
        sh=skia.PerlinNoiseShader.MakeFractalNoise(fx,fy,4,seed)
        # 색 잡티를 회색 결로
        m=[.6,.6,.6,0,-.40]*3+[0,0,0,0,1];_NS[k]=sh.makeWithColorFilter(skia.ColorFilters.Matrix(m))
    return _NS[k]
def lit(c,path,w,kd=1,spec=0,soft=1):
    """빛: 늘 화면 왼쪽 위에서. 도형을 둥근 덩어리처럼 비춰요"""
    M=c.getTotalMatrix();k=math.sqrt(abs(M.getScaleX()*M.getScaleY()-M.getSkewX()*M.getSkewY())) or 1;q=skia.Path(path);q.transform(M);w=w*k
    if w<5:return
    c.save();c.resetMatrix();bd=q.getBounds().makeOutset(w*.5+4,w*.5+4)
    for sg,ss,al in((max(1.2,w*.17*soft),w*.42,.62),(max(.8,w*.05),w*.12,.42)):
        f=skia.ImageFilters.DistantLitDiffuse(skia.Point3(-.50,-.64,.66),skia.Color(255,247,230),ss,.82*kd,skia.ImageFilters.Blur(sg,sg))
        c.saveLayer(bd,skia.Paint(ImageFilter=f,BlendMode=skia.BlendMode.kHardLight,Alphaf=al));c.drawPath(q,P('#ffffff'));c.restore()
    if spec:
        f=skia.ImageFilters.DistantLitSpecular(skia.Point3(-.5,-.7,.55),skia.Color(255,244,214),w*.4,spec,16,skia.ImageFilters.Blur(max(1,w*.10),max(1,w*.10)))
        c.saveLayer(bd,skia.Paint(ImageFilter=f,BlendMode=skia.BlendMode.kScreen));c.drawPath(q,P('#ffffff'));c.restore()
    c.restore()
_M={'#c9973f','#d9dfe2','#c4cacd','#ecd08a','#a9e2ee','#d3d9db','#a9afb3','#565a63','#8d939a','#ccd3d6','#d2d8da','#b8862f','#8a8f98'}
def line(c,pts,lw=2,col=INK,a=1,n=8):
    u=upx(c)
    if a<.3 or lw<u*.22:return
    c.drawPath(curve(pts,n),P(col,min(1,a*1.3),max(lw,u*1.05)))
def _lum(k):r,g,b=(int(k.lstrip('#')[i:i+2],16) for i in(0,2,4));return .3*r+.59*g+.11*b
def brush(c,pts,w0,w1=.3,col=INK,a=1,n=8):
    u=upx(c)
    if a<.3 or w0<u*.2:return
    w0=max(w0,u*.62);q=limb(pts,[max(w1,u*.45),w0,w0*.9,max(w1,u*.4)],n,False)
    if w0>u*1.5 and col!=INK and _lum(col)>38:ink(c,q,col,1,.4,.25)
    else:c.drawPath(q,P(col,min(1,a*1.3)))
def skinny(k):r,g,b=(int(k.lstrip('#')[i:i+2],16) for i in(0,2,4));return r>150 and 12<r-g<75 and 15<g-b<75
# ---- 무늬
def fur(col,n=120,L=14,ang=1.2,lw=1.6,a=.55,sp=.5):
    def f(c,b):
        u=upx(c);n_=int(min(n*.5,b.width()*b.height()/(u*u*26)));lw_=u*.9;L_=max(L,u*3)
        for k in range(n_):
            x,y=rnd.uniform(b.left(),b.right()),rnd.uniform(b.top(),b.bottom());t=ang+rnd.uniform(-sp,sp);l=L_*rnd.uniform(.6,1.2);q=rnd.random()
            brush(c,[(x,y),(x+math.cos(t)*l*.5+1,y+math.sin(t)*l*.5),(x+math.cos(t+.3)*l,y+math.sin(t+.3)*l)],lw_,u*.7,col if q<.6 else lt(col,.45),.9,3)
    return f
def scales(col,s=14,a=.6,lw=1.4):
    s0=s
    def f(c,b):
        u=upx(c);s=max(s0,u*5);lw=u*.95
        y=b.top();k=0
        while y<b.bottom()+s:
            x=b.left()-(s/2 if k%2 else 0)
            while x<b.right()+s:
                c.drawArc(skia.Rect.MakeXYWH(x,y-s*.6,s,s*1.1),10,160,False,P(col,.85,lw))
                x+=s
            y+=s*.55;k+=1
    return f
def folds(col,n=7,a=.5,lw=2,ang=1.45):
    def f(c,b):
        u=upx(c);m=max(1,int(min(n,b.width()/(u*5))))
        for i in range(m):
            x=b.left()+b.width()*(i+rnd.uniform(.2,.8))/m;y=b.top()+b.height()*rnd.uniform(-.05,.35);l=b.height()*rnd.uniform(.45,.85)
            c.drawPath(curve([(x,y),(x+math.cos(ang)*l*.5+rnd.uniform(-1,1)*u,y+math.sin(ang)*l*.5),(x+math.cos(ang)*l,y+math.sin(ang)*l)],5),P(col,min(.9,a*1.1),u*1.0))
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
    s0,r0=s,r
    def f(c,b):
        u=upx(c);s=max(s0,u*3.2);r=max(r0,u*.62)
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
NOG=False
def glow(c,x,y,r,col,a=.8):
    if NOG:return
    if r<upx(c)*3:return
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
    im=s.makeImageSnapshot();from PIL import Image
    return Image.fromarray(im.toarray(colorType=skia.kRGBA_8888_ColorType),'RGBA')
BAY=None
def dot(c,x,y,w,h,col):
    """눈처럼 또렷해야 하는 것: 점 자리에 딱 맞춰 w×h 점"""
    p=c.getTotalMatrix().mapXY(x,y);X=round(p.x()/SS-w/2)*SS;Y=round(p.y()/SS-h/2)*SS;c.save();c.resetMatrix();c.drawRect(skia.Rect.MakeXYWH(X,Y,w*SS,h*SS),P(col));c.restore()
def pixel(im,colors=32,edge=1,solid=0,sat=1.12,dith=0):
    """큰 그림 → 점 그림. im 은 목표의 SS배"""
    import numpy as np;from PIL import Image
    w,h=im.width//SS,im.height//SS;A=np.asarray(im.convert('RGBA'),np.float32)[:h*SS,:w*SS]/255;a=A[...,3:];C=A[...,:3]*a
    f=lambda X:X.reshape(h,SS,w,SS,-1).mean((1,3));al=f(a);rgb=f(C)/np.maximum(al,1e-4);l=rgb@np.array([.3,.59,.11],np.float32);rgb=l[...,None]+(rgb-l[...,None])*sat;rgb=rgb.clip(0,1)
    op=al[...,0]>(.46 if not solid else -1)
    if dith:
        B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.47;rgb=(rgb+np.tile(B,(h//4+1,w//4+1))[:h,:w,None]*dith).clip(0,1)
    I=Image.fromarray((rgb*255).astype('uint8'));px_=np.asarray(I)[op]
    if len(px_):
        pal=Image.fromarray(px_[None]).quantize(colors,method=Image.Quantize.MEDIANCUT,kmeans=2);I=I.quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB')
    o=np.zeros((h,w,4),np.uint8);o[...,:3]=np.asarray(I);o[...,3]=op*255
    if edge:
        q=np.pad(op,1);n=(q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:])&~op;o[n]=(24,14,22,255)
    o[o[...,3]==0]=0;return Image.fromarray(o,'RGBA')
