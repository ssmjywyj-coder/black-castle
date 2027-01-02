# 3D 사람 몸에 갓·전립·투구·호피 쓰개·정자관을 새로 만들어 붙여요 (기본 몸: MakeHuman CC0)
import json,base64,numpy as np,math,sys
SRC=sys.argv[1] if len(sys.argv)>1 else '/tmp/people0.json'
d=json.load(open(SRC));B=base64.b64decode(d['bin'])
def rd(h):
    o=h['off'];n=h['nv'];g=lambda t,c,k:np.frombuffer(B,t,c,o[k]).copy()
    return dict(P=g('<f4',n*3,0).reshape(-1,3),N=g('i1',n*3,1).reshape(-1,3),R=g('u1',n,2),I=g('u1',n*4,3).reshape(-1,4),W=g('u1',n*4,4).reshape(-1,4),X=g('<u2',h['ni'],5).reshape(-1,3),V=g('u1',n,6))
def mesh(P,X,reg,bone=2):
    P=np.array(P,float);X=np.array(X,int);N=np.zeros_like(P);a,b,c=P[X[:,0]],P[X[:,1]],P[X[:,2]];f=np.cross(b-a,c-a)
    for k in range(3):np.add.at(N,X[:,k],f)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;n=len(P);I=np.zeros((n,4),int);I[:,0]=bone;W=np.zeros((n,4),int);W[:,0]=255
    return dict(P=P,N=(N*127).astype(int),R=np.full(n,reg),I=I,W=W,X=X)
def rev(pr,reg,cz=.035,zs=1.12,n=20,f=None,arc=(0,2*math.pi)):
    P=[];X=[];cl=arc[1]-arc[0]>6.2
    for i in range(n+1):
        a=arc[0]+(arc[1]-arc[0])*i/n
        for j,(r,y) in enumerate(pr):
            rr,yy=(r,y) if f is None else f(a,j,r,y);P.append((math.sin(a)*rr,yy,cz+math.cos(a)*rr*zs))
    m=len(pr)
    for i in range(n):
        for j in range(m-1):a,b=i*m+j,(i+1)*m+j;X+=[(a,b,a+1),(b,b+1,a+1)]
    return mesh(P,X,reg)
def ball(c,r,reg,bone=2,n=8):return_=[];P=[(c[0]+r*math.sin(t)*math.sin(a),c[1]+r*math.cos(t),c[2]+r*math.sin(t)*math.cos(a)) for t in np.linspace(0,math.pi,n) for a in np.linspace(0,2*math.pi,n+1)];X=[q for i in range(n-1) for j in range(n) for k in [i*(n+1)+j] for q in((k,k+1,k+n+1),(k+1,k+n+2,k+n+1))];return mesh(P,X,reg,bone)
def strand(pts,r,reg):
    P=[];X=[]
    for i,(x,y,z) in enumerate(pts):
        q=r*(1-.75*i/(len(pts)-1));P+=[(x+q*math.cos(a),y,z+q*math.sin(a)) for a in(0,2.1,4.2)]
    for i in range(len(pts)-1):
        for k in range(3):a=i*3+k;b=i*3+(k+1)%3;X+=[(a,b,a+3),(b,b+3,a+3)]
    return mesh(P,X,reg)
def join(L):
    o=0;r={k:[] for k in'PNRIWX'}
    for m in L:
        for k in'PNRIW':r[k].append(m[k])
        r['X'].append(m['X']+o);o+=len(m['P'])
    return {k:np.concatenate(v) for k,v in r.items()}
gat=join([rev([(.345,1.795),(.25,1.812),(.118,1.805)],11,n=28),rev([(.345,1.795),(.346,1.785),(.25,1.80),(.11,1.795)],11,n=28),rev([(.118,1.80),(.108,1.90),(.10,2.00),(.085,2.012),(0.001,2.014)],11,n=20),rev([(.121,1.806),(.119,1.836)],8,n=20)]+[strand([(s*.145,1.79,.06),(s*.13,1.66,.14),(s*.05,1.52,.20),(0,1.49,.21)],.008,3) for s in(-1,1)])
jeon=join([rev([(.30,1.80),(.20,1.785),(.135,1.79)],10,n=24),rev([(.140,1.785),(.137,1.86),(.11,1.935),(.05,1.965),(.001,1.97)],10,n=20),rev([(.144,1.792),(.143,1.822)],8,n=20),ball((0,1.985,.035),.022,3)]+[strand([(0,1.985,.03),(.10,2.03,-.02),(.20,1.99,-.10)],.022,8),strand([(0,1.985,.03),(.07,2.07,-.03),(.16,2.09,-.14)],.02,8)])
helm=join([rev([(.158,1.735),(.155,1.80),(.125,1.885),(.06,1.95),(.018,1.975),(.001,1.98)],4,n=22),rev([(.163,1.728),(.163,1.758)],3,n=22),ball((0,1.995,.035),.024,3),strand([(0,1.99,.035),(0,2.09,.035)],.011,3)]+[rev([(.160,1.745),(.172,1.66),(.178,1.56)],1,n=8,arc=(a,b)) for a,b in((1.05,2.3),(2.35,3.93),(3.98,5.23))]+[rev([(.176,1.575),(.181,1.55)],3,n=8,arc=(a,b)) for a,b in((1.05,2.3),(2.35,3.93),(3.98,5.23))])
tass=join([strand([(0,2.08,.035),(math.sin(a)*.07,2.10,.035+math.cos(a)*.07),(math.sin(a)*.105,2.02,.035+math.cos(a)*.105)],.016,8) for a in np.linspace(0,2*math.pi,11)[:-1]])
def stp(a,j,r,y):return r,y
tig=join([rev([(.165,1.70),(.166,1.78),(.145,1.87),(.08,1.93),(.001,1.945)],3,n=22),ball((.115,1.915,.03),.045,3),ball((-.115,1.915,.03),.045,3),ball((.115,1.918,.055),.025,9),ball((-.115,1.918,.055),.025,9),ball((0,1.845,.205),.045,9),ball((0,1.86,.245),.016,11),ball((.06,1.885,.17),.014,11),ball((-.06,1.885,.17),.014,11),rev([(.165,1.72),(.178,1.62),(.172,1.53)],3,n=12,arc=(1.25,5.03))]+[rev([(r1,y1),(r2,y2)],11,n=16,arc=(.7,5.58)) for r1,y1,r2,y2 in((.1685,1.745,.169,1.768),(.1625,1.815,.157,1.84),(.127,1.89,.112,1.908))])
def tier(r,y0,y1):return rev([(r,y0),(r*1.12,y1)],11,n=32,f=lambda a,j,rr,y:(rr,y-(.05*(.5-.5*math.cos(4*a)) if j else 0)))
jeongja=join([tier(.158,1.775,1.90),tier(.135,1.80,1.985),tier(.108,1.82,2.06),rev([(.160,1.772),(.161,1.796)],3,n=22)])
NEW={'helmK':helm,'plume':tass,'helmPot':jeon,'hatP':gat,'horns':tig,'crown':jeongja}
man=d['h'][0];M=rd(man);pn=man['parts'];ids={n:i for i,n in enumerate(pn) if n}
# 서양 판금을 두정갑(천 갑옷) 색 자리로
for p,mp in(('plate',{4:1,11:3}),('limbs',{4:10}),('pauldB',{11:3}),('kite',{8:7})):
    for a,b in mp.items():M['R'][(M['V']==ids[p])&(M['R']==a)]=b
pv=M['V'][M['X'][:,0]];keep=~np.isin(pv,[ids[k] for k in NEW])
def take(mask_v):
    X=M['X'][keep&np.isin(pv,mask_v)];u,inv=np.unique(X,return_inverse=True);return {**{k:M[k][u] for k in'PNRIW'},'X':inv.reshape(-1,3)}
L=[];Vs=[]
for i in range(len(pn)):
    m=NEW[pn[i]] if pn[i] in NEW else take([i]);L.append(m);Vs.append(np.full(len(m['P']),i))
PT=dict(enumerate(L));full=join(L);full['V']=np.concatenate(Vs)
def hero(ps,regs={}):
    a=join([PT[0]]+[PT[ids[p]] for p in ps]);a['V']=np.zeros(len(a['P']),int)
    for k,v in regs.items():a['R'][a['R']==k]=v
    return a
HN={'hk':hero(['helmK','plume','plate','pauldB','skirtS','belt','limbs','shieldS']),'hm':hero(['hatP','beardS','robe','belt']),'ha':hero(['helmPot','hairS','skirtS','belt','limbs','quiver']),'hd':hero(['hood','skirtS','belt','limbs']),'hb':hero(['horns','beardS','furM','skirtS','belt','limbs'])}
out=bytearray();H=[]
def put(a,t):
    while len(out)%4:out.append(0)
    o=len(out);out.extend(np.asarray(a).astype(t).tobytes());return o
for h in d['h']:
    g=full if h['name']=='man' else HN.get(h['name']) or rd(h);n=len(g['P']);assert n<65536
    q={k:v for k,v in h.items()}
    if h['name'] in HN:q['J']=man['J'];q['wrist']=man['wrist']
    q['nv']=n;q['ni']=int(g['X'].size);q['off']=[put(g['P'],'<f4'),put(g['N'],'i1'),put(g['R'],'u1'),put(g['I'],'u1'),put(g['W'],'u1'),put(g['X'],'<u2'),put(g['V'],'u1')];H.append(q)
while len(out)%4:out.append(0)
json.dump({'license':d['license']+'; 갓·전립·투구 등 쓰개는 직접 만듦','h':H,'bin':base64.b64encode(out).decode()},open('../../assets/people.json','w'),separators=(',',':'),ensure_ascii=False);print(len(out),[ (h['name'],h['nv']) for h in H])
# ---- 옷감 무늬판 16칸: 접힌 주름과 단청 무늬 (밝기만 쓰여요)
from ink import *
from PIL import Image
s,c=surf(2048,2048)
for i in range(16):
    x,y=i%4*512,i//4*512;c.save();c.translate(x,y);c.clipRect(skia.Rect.MakeWH(512,512));base=['#6a7078','#5c646c','#7a5c40','#5f7058','#7a7088','#46444c','#9a8a62','#54565e','#6a4c78','#8a5840','#8aa0a8','#8a7650','#6c6e60','#6a6a50','#70757a','#7a705c'][i];c.clear(H(base)) if 0 else c.drawRect(skia.Rect.MakeWH(512,512),P(base));b=skia.Rect.MakeWH(512,512)
    folds(dk(base,.7),34,.5,13,1.56)(c,b);folds(lt(base,.5),26,.35,8,1.56)(c,b)
    if i in(0,1,7,15):studs(lt(base,.7),30,5)(c,b)
    for yy in(300,470):line(c,[(0,yy),(512,yy)],9,lt(base,.5),.6)
    c.restore()
save(s,0).convert('RGB').resize((1024,1024)).save('../../assets/skin.webp',quality=80)
