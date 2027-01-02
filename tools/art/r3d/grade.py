# 안개, 빛줄기, 번짐, 색 보정, 먹 번짐 질감
import sys,numpy as np,cv2,OpenEXR
f,out=sys.argv[1],sys.argv[2]
with OpenEXR.File(f) as e:
    ch={}
    for p in e.parts: ch.update(p.channels)
    k=list(ch);col=next(ch[x].pixels for x in k if 'ombined' in x);z=next(ch[x].pixels for x in k if 'epth' in x or x.endswith('.Z'))
c=col[:,:,:3].astype(np.float32);z=(z[:,:,0] if z.ndim==3 else z).astype(np.float32);h,w=z.shape;K=h/1598
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);sx,sy=w*.64,h*.30
d=np.hypot((xx-sx)/w,(yy-sy)/h*1.5);sunk=np.exp(-(d/.34)**2)
far=np.clip(z,0,400);hz=1-np.exp(-np.clip(far-7,0,None)/92);gy=np.clip((yy/h-.34)/.30,0,1);hz=np.clip(hz*(.45+.62*np.exp(-((yy/h-.60)/.16)**2)+.15*sunk),0,.94);hz[z>1e4]*=np.clip((yy[z>1e4]/h-.16)/.35,0,1)
rng=np.random.default_rng(4);n=sum(cv2.resize(rng.random((3*2**o,2*2**o)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.5**o for o in range(6));n=(n-n.min())/(n.max()-n.min());hz=np.clip(hz*(.72+.56*n),0,.95)[:,:,None]
fog=np.array([.30,.15,.095])*(1-sunk[:,:,None])*.62+np.array([1.15,.55,.22])*sunk[:,:,None]
c=c*(1-hz)+fog*hz
# 해와 빛줄기
c+=np.exp(-(d/.10)**2)[:,:,None]*np.array([1.5,.85,.40])*(z>120)[:,:,None]*.9
br=np.clip(c-.75,0,3);br[z<8]=0;ray=br.copy();acc=np.zeros_like(c)
for i in range(28):
    s=1+i*.028;M=np.float32([[s,0,sx*(1-s)],[0,s,sy*(1-s)]]);acc+=cv2.warpAffine(ray,M,(w,h))*(.93**i)
c+=cv2.GaussianBlur(acc,(0,0),3*K)*.0085*np.array([1,.72,.48])
b0=np.clip(c-.9,0,9)
for r,a in((6,.22),(22,.16),(70,.13)): c+=cv2.GaussianBlur(b0,(0,0),r*K)*a*np.array([1,.68,.42])
# 불티
for i in range(70):
    x,y=rng.random()*w,h*(.35+.62*rng.random());r=(.7+2.4*rng.random()**3)*K;q=np.zeros((h,w),np.float32);cv2.ellipse(q,(int(x),int(y)),(max(1,int(r)),max(1,int(r*1.7))),float(rng.integers(0,180)),0,360,1,-1);c+=cv2.GaussianBlur(q,(0,0),max(.8,1.5*K))[:,:,None]*np.array([3.2,1.25,.28])*(.4+.6*rng.random())
# 필름 느낌 톤
c=np.clip(c*1.22,0,None);a,b,cc,dd,e_=2.51,.03,2.43,.59,.14;c=np.clip(c*(a*c+b)/(c*(cc*c+dd)+e_),0,1)**(1/2.2)
l=c.mean(2,keepdims=True);c=l+(c-l)*1.06;c=c+(np.array([-.012,.006,.022])*(1-l)*1.2)+np.array([.018,.004,-.014])*l;c=np.clip(c,0,1);c=c*c*(3-2*c)*.45+c*.55
c*=(1-.55*np.clip(np.hypot((xx/w-.5)*1.0,(yy/h-.52)*.95)-.28,0,1)**1.25*1.9)[:,:,None]
g=rng.normal(0,.007,(h,w,1));c=np.clip(c+g,0,1);u=cv2.GaussianBlur(c,(0,0),1.1*K);c=np.clip(c+(c-u)*.4,0,1)
cv2.imwrite(out,(c[:,:,::-1]*255).astype(np.uint8))
