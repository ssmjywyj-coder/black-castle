# 3D 몸에 입히는 그림판(skin.webp)과 모자 모양 바꾸기(people.json)
import json,base64,re,os,io,sys
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../assets/'
src=json.load(open(H+'/people_base.json'));B=bytearray(base64.b64decode(src['bin']))
for h in src['h']:
    o=h['off'];nv=h['nv'];P=np.frombuffer(B,'<f4',nv*3,o[0]).reshape(-1,3).copy();R=np.frombuffer(B,'u1',nv,o[2]);V=np.frombuffer(B,'u1',nv,o[6])
    hat=((h['name']=='hm')&((R==1)|(R==9)|(R==8))&(P[:,1]>1.66))|((h['name']=='man')&(V==5))
    if hat.any():
        r=np.hypot(P[hat,0],P[hat,2])+1e-6;k=np.minimum(1,np.where(P[hat,1]<1.80,.128,.105)/r);P[hat,0]*=k;P[hat,2]*=k;P[hat,1]=1.70+(P[hat,1]-1.70)*.72
    hn=((h['name']=='hb')&(R==9)&(P[:,1]>1.78))|((h['name']=='man')&(V==15))
    if hn.any():
        c=np.array([0,1.93 if h['name']=='hb' else 1.84,-.01]);P[hn]=c+(P[hn]-np.array([0,2.0,0]))*np.array([.16,.22,.3])
    B[o[0]:o[0]+nv*12]=P.astype('<f4').tobytes()
src['bin']=base64.b64encode(bytes(B)).decode();json.dump(src,open(A+'people.json','w'),separators=(',',':'))
t=open(H+'/../../index.html').read();m=np.array(eval(re.search(r'new THREE\.DataTexture\(new Float32Array\((\[.*?\])\)',t).group(1))).reshape(16,13,8)
J=np.array(src['h'][0]['J']);W=np.array(src['h'][0]['wrist'])
def uv(L,b,p): a=m[L,b];return [float(600*(a[0]*p[0]+a[1]*p[1]+a[2])),float(600*(a[3]*p[0]+a[4]*p[1]+a[5]))]
Q=[]
for L in range(16):
    lx=lambda p:[-p[0],p[1],p[2]]
    d=dict(hip=uv(L,0,[0,.95,0]),neck=uv(L,1,[0,1.44,0]),h0=uv(L,2,[0,1.60,0]),h1=uv(L,2,[0,1.78,0]),hw=uv(L,2,[.1,1.68,0]),sw=uv(L,1,[.24,1.40,0]))
    for s,n in((1,'a'),(-1,'b')):
        f=(lambda p:list(p)) if s==1 else lx
        d['arm'+n]=[uv(L,3 if s==1 else 4,f([.25,1.37,0])),uv(L,5 if s==1 else 6,f(J[5])),uv(L,5 if s==1 else 6,f(W))]
        d['leg'+n]=[uv(L,7 if s==1 else 8,f([.11,.86,0])),uv(L,9 if s==1 else 10,f(J[9])),uv(L,11 if s==1 else 12,f([.195,.03,0]))]
    Q.append(d)
JS='''Q=>{const c=document.createElement('canvas');c.width=c.height=2048;const X=c.getContext('2d');
const S=['k','k','b','a','m','d','p',{...SP.dragan,t:0},{...SP.nera,t:0,arms:0},{...W3.wu,head:SP.godric.head},{...W3.wei,head:SP.valtor.head},{...W3.shu,head:SP.edelbar.head},{...W3.law,plain:1,head:SP.undead.head},{...SP.orc,t:0},{...FACES[1]},{...W3.clay,head:SP.skeleton.head}];
Q.forEach((q,L)=>{seed(L*9+4);let s=S[L];s=typeof s==='string'?{...HERO[s]}:{...s};s={...s,wp:0,off:0,bow:0,t:0,arms:0,pad:s.robe?0:s.pad};const d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),R=Math.max(64,d(q.sw,q.neck)*1.02),hr=d(q.h0,q.h1)*.78;
 const J={f:1,y:590,g:'s',l:Array(9).fill(0),c:[['b',[...q.hip,...q.neck],R],['h',[...q.h0,...q.h1],hr],['a',q.arma.flat(),34],['o',q.armb.flat(),34],['l',q.lega.flat(),46],['l',q.legb.flat(),46]]};
 if(s.robe)J.c.push(['c',[q.legb[0][0],q.legb[0][1]+20,q.legb[2][0]-26,q.legb[2][1]-10],60],['c',[q.lega[0][0],q.lega[0][1]+20,q.lega[2][0]+26,q.lega[2][1]-10],60]);
 if(L===1){s.head={...s.head,back:1};J.c.push(['c',[q.hip[0],q.neck[1]+8,q.hip[0],560],90])}
 X.save();X.beginPath();X.rect(L%4*512,(L>>2)*512,512,512);X.clip();X.translate(L%4*512,(L>>2)*512);X.scale(512/600,512/600);
 const Z=[];man('sk'+L,s,J,(l,z,f)=>Z.push([z,Z.length,f]),{hk:hr<36?hr/36:hr>58?hr/58:1});Z.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);for(const z of Z)z[2](X);if(L===1)cape(X,[[q.hip[0],q.neck[1]+10],[q.hip[0],330],[q.hip[0],540]],96,s),crest(X,0,q.hip[0],300,50);X.restore()});return c.toDataURL()}'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.set_content('<body></body>');g.evaluate('j=>{window.ENJ0=j}',json.load(open(H+'/rig_base.json')))
    for f in('paint.js','foes.js','people.js'):g.add_script_tag(content=open(H+'/'+f).read())
    u=g.evaluate(JS,Q);b.close()
im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');im.save('/tmp/skin_raw.png')
# 빈 곳은 가장 가까운 색으로 번지게
a=np.array(im).astype(np.float32);out=np.zeros((2048,2048,3),np.uint8)
from scipy.ndimage import distance_transform_edt as E,binary_erosion
for j in range(4):
    for i in range(4):
        c=a[j*512:j*512+512,i*512:i*512+512];mk=binary_erosion(c[:,:,3]>200,iterations=6);ix=E(~mk,return_distances=False,return_indices=True);out[j*512:j*512+512,i*512:i*512+512]=c[:,:,:3][ix[0],ix[1]]
Image.fromarray(out).save(A+'skin.webp',quality=90,method=6);Image.fromarray(out).resize((1100,1100)).save('/tmp/claude-0/-home-claude/7c4a8727-862f-5635-b545-05be9d8f1070/scratchpad/skin.png')
