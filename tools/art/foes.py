import json,base64,io,sys,os
from PIL import Image,ImageDraw
import numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../assets/';BASE=json.load(open(H+'/rig_base.json'))
def b64(u): return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
def cells(al,b,st):
    out=[];w,h=b[2]-b[0],b[3]-b[1];nx=int(np.ceil(w/st));ny=int(np.ceil(h/st))
    for j in range(ny):
        run=None
        for i in range(nx):
            X,Y=b[0]+i*st,b[1]+j*st
            s=al[max(0,int((Y+20)*2)):int((min(Y+st,b[3])+20)*2)+1,max(0,int((X+20)*2)):int((min(X+st,b[2])+20)*2)+1]
            on=s.size and s.max()>10
            if on:
                if run is None: run=[i|(j<<5),0]
                run[1]+=1
            elif run: out+=run;run=None
        if run: out+=run
    return out
def main(ids,save):
    res={}
    with sync_playwright() as p:
        br=p.chromium.launch();pg=br.new_page();pg.set_content('<body></body>')
        pg.evaluate('j=>{window.ENJ0=j}',BASE)
        for f in('paint.js','foes.js'): pg.add_script_tag(content=open(H+'/'+f).read())
        for k in ids or list(BASE):
            try: r=pg.evaluate('k=>foe(k)',k)
            except Exception as e: print('ERR',k,str(e)[:400]);continue
            res[k]=r
        br.close()
    n=300;c=7;sh=Image.new('RGB',(c*n,(len(res)+c-1)//c*n),(96,92,100))
    out=dict(json.load(open(A+'en.json'))) if save else {}
    for q,(k,r) in enumerate(res.items()):
        B=BASE[k];comp=Image.new('RGBA',(1280,1280));e=dict(B);rt=B['r'];parts=[]
        big=B['w']>=1024;stp=[24,46] if big else [40,64]
        for l,u in r['layers']:
            im=b64(u);comp.alpha_composite(im);al=np.array(im)[:,:,3];ys,xs=np.where(al>10)
            if not len(xs): continue
            bb=[max(0,round(xs.min()/2-20-1,1)),max(0,round(ys.min()/2-20-1,1)),min(618,round(xs.max()/2-20+1,1)),min(618,round(ys.max()/2-20+1,1))]
            st=list(stp)
            while (bb[2]-bb[0])/st[0]>31: st[0]+=2
            cr=im.crop((int((bb[0]+20)*2),int((bb[1]+20)*2),int((bb[2]+20)*2),int((bb[3]+20)*2)))
            cr=cr.resize((max(1,round((bb[2]-bb[0])*rt)),max(1,round((bb[3]-bb[1])*rt))),Image.LANCZOS);parts.append([l,bb,cr,cells(al,bb,st[0]),cells(al,bb,st[1]),st])
        if save:
            # 칸칸이 쌓기
            W=B['w'];x=y=2;rowh=0;pos=[None]*len(parts)
            for i in sorted(range(len(parts)),key=lambda i:-parts[i][2].height):
                im=parts[i][2]
                if x+im.width+2>W: x=2;y+=rowh+4;rowh=0
                pos[i]=(x,y);x+=im.width+4;rowh=max(rowh,im.height)
            Ht=(y+rowh+2+3)//4*4;s=Image.new('RGBA',(W,Ht))
            # 투명한 곳에도 둘레 색을 번지게 해서 가장자리가 검게 뜨지 않게
            for i,pt in enumerate(parts): s.paste(pt[2],pos[i])
            a=np.array(s);rgb=a[:,:,:3].astype(float);m=(a[:,:,3]>40).astype(float)
            s.save(A+f'en/{k}.webp',quality=88,method=6,exact=True)
            e.update(h=Ht,c=[[c[0],[float(v) for v in c[1]],c[2],(c[3] if len(c)>3 else ''),(c[4] if len(c)>4 else [])] for c in r['c']],l=r['l'],f=r['f'],st=stp)
            e['p']=[[l,bb,list(pos[i]),hi,lo]+([None,st] if st!=stp else []) for i,(l,bb,im,hi,lo,st) in enumerate(parts)];e.pop('two',None) if k!='dragan' else None
            out[k]=e
            if k[0]=='b': 
                bg=Image.new('RGBA',(128,128),(24,32,28,255));t=comp.crop((40,40,1240,1240)).resize((122,122),Image.LANCZOS);bg.alpha_composite(t,(3,3));bg.convert('RGB').save(A+f'en/p_{k}.webp',quality=88)
        t=comp.resize((n,n),Image.LANCZOS);sh.paste(t,(q%c*n,q//c*n),t);ImageDraw.Draw(sh).text((q%c*n+4,q//c*n+4),k,fill='white')
    sh.save('/tmp/claude-0/-home-claude/7c4a8727-862f-5635-b545-05be9d8f1070/scratchpad/foes.png')
    if save: json.dump(out,open(A+'en.json','w'),separators=(',',':'),ensure_ascii=False)
if __name__=='__main__': main([a for a in sys.argv[1:] if a!='save'],'save' in sys.argv)
