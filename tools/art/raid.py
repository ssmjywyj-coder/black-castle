import sys,os,io,base64,json
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../assets/'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.set_content('<body></body>');g.evaluate('j=>{window.ENJ0=j}',json.load(open(H+'/rig_base.json')))
    for f in('paint.js','foes.js','people.js','raid.js'):g.add_script_tag(content=open(H+'/'+f).read())
    L=g.evaluate('raid()');b.close()
r=1.55;W=1024;comp=Image.new('RGBA',(1280,1280));parts=[];J={}
for k,u in L:
    im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');comp.alpha_composite(im)
    al=np.array(im)[:,:,3];ys,xs=np.where(al>10);bb=[max(0,xs.min()/2-21),max(0,ys.min()/2-21),min(600,xs.max()/2-19),min(618,ys.max()/2-19)];bb=[round(float(v),1) for v in bb]
    def cells(st):
        o=[]
        for j in range(int(np.ceil((bb[3]-bb[1])/st))):
            for i in range(int(np.ceil((bb[2]-bb[0])/st))):
                X,Y=bb[0]+i*st,bb[1]+j*st;s=al[int((Y+20)*2):int((min(Y+st,bb[3])+20)*2)+1,int((X+20)*2):int((min(X+st,bb[2])+20)*2)+1]
                if s.size and s.max()>10:o+=[i,j]
        return o
    hi=cells(10 if k=='body' else 16);lo=cells(dict(body=30,leg=46,tail=34).get(k,52))
    cr=im.crop(tuple(int((v+20)*2) for v in bb)).resize((round((bb[2]-bb[0])*r),round((bb[3]-bb[1])*r)),Image.LANCZOS);parts.append((k,bb,cr,hi,lo))
x=y=2;rh=0
for k,bb,cr,hi,lo in sorted(parts,key=lambda q:-q[2].height):
    if x+cr.width+2>W:x=2;y+=rh+4;rh=0
    J[k]=dict(b=bb,o=[x,y],hi=hi,lo=lo,im=cr);x+=cr.width+4;rh=max(rh,cr.height)
h=(y+rh+5)//4*4;s=Image.new('RGBA',(W,h))
for k in J:s.paste(J[k].pop('im'),tuple(J[k]['o']))
s.save(A+'drgrig.webp',quality=88,method=6,exact=True);json.dump(dict(w=W,h=h,r=r,p=J),open(H+'/raid.json','w'),separators=(',',':'))
t=comp.crop((40,40,1240,1240));bg=Image.new('RGBA',(128,128),(24,32,28,255));bg.alpha_composite(t.resize((124,124),Image.LANCZOS),(2,2));bg.convert('RGB').save(A+'en/p_dragon.webp',quality=88)
q=Image.new('RGB',(900,900),(96,92,100));t=t.resize((900,900));q.paste(t,(0,0),t);q.save('/tmp/claude-0/-home-claude/7c4a8727-862f-5635-b545-05be9d8f1070/scratchpad/raid.png')
