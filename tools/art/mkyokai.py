import sys,os,json,numpy as np
from PIL import Image
from yokai_list import *
OUT='../../assets/en/';M=90
RS=lambda k:.26 if k[0]=='b' and k!='bolt' else .2 if k[0]=='e' and k!='edelbar' else .25 if k in LORDS_ else .165
def drawk(k,canvas_for):
    """canvas_for(층) → 그릴 캔버스(600×600 좌표)"""
    J=POS['dragan_old' if k=='dragan' else k];sp=Y[k];f=J['f'];rnd.seed(hash(k)%999 if 0 else sum(map(ord,k)));order=[];res={}
    for p in J['p']:
        if p[0] not in order:order.append(p[0])
    J=dict(J,r=RS(k));rank={'g':0,'t':1,'c':2,'r':3,'l':4,'b':5,'n':6,'s':6,'o':7,'w':8,'W':8.5,'h':9,'a':9.5}
    H=sp['hum']
    for L in order:
        c=canvas_for(L);ids=[i for i in range(len(J['c'])) if J['l'][i]==L]
        if L==0 and sp.get('pre0'):sp['pre0'](c)
        rk=lambda i:(8.6 if J['c'][i][0]=='h' and H and any(J['c'][z][0]=='W' for z in range(len(J['c']))) and 0 else rank[J['c'][i][0]])
        for i in sorted(ids,key=rk):
            b=J['c'][i];q=sp
            if b[0]=='r':bone(c,k,dict(J,c=[['b' if z is b else z[0]]+z[1:] for z in J['c']]),i,{**sp,'body':None,'spine':None,**(dict(hum=1,robe='#3f6a6a',arm='#33565a',stud='#bfeee0',hem=0,pauld='#5f9a94') if k=='b7' else dict(robe='#7fb8bc',body=None,hem=0) if k=='m18' else dict(hum=1,robe='#4f8f8a',hem=50,under='#dff6ec',slv=1,trou='#3a6a6a'))},f);continue
            if k=='e8' and b[0]=='W':
                bone(c,k,J,i,dict(sp,hum=1,robe='#4f8f8a',wpn='spear',wglow='#9fe8d8',grip=.15),f);x,y=pts(J['c'][1])[-1];hd(c,x,y-44,46,f,0);h_ghost(c,46,'#bfe6da',dict(hat='gat',long=1,fem=0,eye='#1c4a44',hairc='#2c5a54'));c.restore();continue
            if k=='b7' and b[0] in'aow':q=dict(sp,hum=1,robe='#3f6a6a',arm='#33565a',stud='#bfeee0')
            if k in('b0','b1') and b[0]=='w':q=dict(sp,wpn=sp['wpn'])
            if k=='m7' and b[0]in'aow':
                p=pts(b);k_=sp['col']
                if b[0]!='w':ink(c,limb(p,[b[2]*.5,b[2]*.6,b[2]*.5]),k_,4);
                if b[0]!='a':
                    x,y=p[-1] if b[0]=='o' else p[0];a=math.atan2(p[-1][1]-p[0][1],p[-1][0]-p[0][0]);c.save();c.translate(x,y);c.rotate(math.degrees(a));z=b[2]*(1 if b[0]=='o' else 1.3);ink(c,blob([(-10,-z*.5),(z,-z*1.0),(z*2.5,-z*.5),(z*1.4,-z*.25),(z*.7,0)]),k_,4,tex=spots('#6a2a14',8,6));ink(c,blob([(-10,0),(z*.7,0),(z*2.2,z*.1),(z*1.3,z*.7),(0,z*.6)]),dk(k_,.12),4);c.restore()
                continue
            if b[0]=='h' and sp.get('prehead'):
                x,y=pts(b)[0];sp['prehead'](c,300,y+30)
            if sp.get('skinh') and b[0]=='h':q=dict(sp,headc=sp['skinh'])
            if k=='b6' and b[0]=='h':
                x,y=pts(b)[0];hd(c,x,y+10,66,f,0);h_ghost(c,62,sp['skinh'],sp);c.restore();continue
            if k=='b7' and b[0]=='h':q=dict(q,hum=1)
            if k=='b7' and b[0]=='c':q=dict(q)
            if k=='m24' and b[0]=='c':
                x,y=pts(b)[0];
                for z in range(4):X,Y_=x+rnd.uniform(-40,40),y+rnd.uniform(-36,36);brush(c,[(X-20,Y_-9),(X,Y_+4),(X+20,Y_-10)],9,1.5)
                continue
            if k=='e7' and b[0]=='h':
                x,y=pts(b)[0];bell_(c,x,y-120,150,150);hd(c,x,y+44,52,f,0);h_dok(c,46,sp['col'],dict(horn=0,hairc='#2a1e1c',beard=1));c.restore();continue
            if k=='e7' and b[0]=='c':
                x,y=pts(b)[0];X,Y_=pts(b)[-1];line(c,[(x,y),(X,Y_)],5,'#a8371f');bell_(c,X,Y_-6,46,46,L=3);continue
            if k=='m19' and b[0]=='h':
                x,y=pts(b)[0];[line(c,[(x+d*40,-40),(x+d*26,y-30)],2,'#3a2c20',.7) for d in(-1,1)]
            bone(c,k,J,i,q,f)
        if L==order[-1] and 0:pass
        if L==0 and sp.get('post'):sp['post'](c)
    return J,order
def layers(k):
    S_={};J0=POS['dragan_old' if k=='dragan' else k];r=RS(k);n=int(round(600+2*M)*r)*SS
    def cf(L):
        s=skia.Surface(n,n);c=s.getCanvas();c.scale(r*SS,r*SS);c.translate(M,M);S_[L]=s;return c
    J,order=drawk(k,cf);return J,order,{L:pixel(save(S_[L],0),30,1) for L in order}
def cells(al,b,r,st,o):
    nx=min(32,math.ceil((b[2]-b[0])/st));ny=math.ceil((b[3]-b[1])/st);out=[]
    for j in range(ny):
        run=None
        for i in range(nx):
            x0=int(i*st*r)-1;y0=int(j*st*r)-1;ok=(al[max(0,y0):int((j+1)*st*r)+2,max(0,x0):int((i+1)*st*r)+2]>6).any()
            if ok:
                if run is None:run=[j*32+i,0]
                run[1]+=1
            elif run:out+=run;run=None
        if run:out+=run
    return out
def build(k,test=None):
    J,order,res=layers(k);r=J['r'];items=[]
    for L in order:
        im=res[L];a=np.array(im)[...,3];ys,xs=np.where(a>6)
        if not len(xs):print('빈 층',k,L);continue
        x0,x1,y0,y1=max(0,xs.min()-1),xs.max()+2,max(0,ys.min()-1),ys.max()+2;items.append((L,im.crop((x0,y0,x1,y1)),[x0/r-M,y0/r-M,x1/r-M,y1/r-M]))
    W=max(260,max(t[1].width for t in items)+6);x=y=2;h=0;pl={}
    for it in sorted(items,key=lambda t:-t[1].height):
        w,hh=it[1].size
        if x+w+2>W:x=2;y+=h+4;h=0
        pl[it[0]]=(x,y);x+=w+4;h=max(h,hh)
    Hh=(y+h+2+3)//4*4;at=Image.new('RGBA',(W,Hh));P_=[]
    for L,im,b in items:
        o=pl[L];at.paste(im,o);al=np.array(im)[...,3];P_.append([L,[round(v,1) for v in b],list(o),cells(al,b,r,J['st'][0],o),cells(al,b,r,J['st'][1],o)])
    at.save(OUT+k+'.webp',lossless=True,method=6);N={**{a:b for a,b in J.items() if a!='two'},'r':r,'w':W,'h':Hh,'p':P_};comp=Image.new('RGBA',res[order[0]].size)
    for L in order:comp.alpha_composite(res[L])
    return N,comp
if __name__=='__main__':
    ks=sys.argv[1:] or list(Y);E=json.load(open('../../assets/en.json'));E.pop('dragan_old',None);cs=[]
    for k in ks:
        N,comp=build(k);J_=N;E[k]=N;cs.append((k,comp))
        comp.save(f'/tmp/comp_{k}.png')
        if k in('b0','b1','b2','b3','b4','b5','b6','b7','b8'):
            bg=Image.new('RGBA',comp.size,(28,34,33,255));bg.alpha_composite(comp);m=int(M*J_['r']);bg.crop((m,m,comp.width-m,comp.height-m)).convert('RGB').resize((128,128),0).save(OUT+f'p_{k}.webp',lossless=True)
    json.dump(E,open('../../assets/en.json','w'),separators=(',',':'),ensure_ascii=False)
    S=260;sh=Image.new('RGB',(S*8,S*((len(cs)+7)//8)),(178,168,140))
    for i,(k,c) in enumerate(cs):z=max(1,S//c.width);t=c.resize((c.width*z,c.height*z),0);sh.paste(t,(i%8*S,i//8*S),t)
    sh.save('/tmp/yk.png')
