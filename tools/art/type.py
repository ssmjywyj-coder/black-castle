# 글꼴 추리기와 로고. 글꼴은 모두 SIL OFL 1.1 (npm @fontsource 꾸러미에서 받음)
import glob,re,os,sys,io,json,base64
from fontTools import subset
from fontTools.merge import Merger
from fontTools.ttLib import TTFont
F=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../'
def merged(pkg,w,out,chars,sets='korean|latin'):
    fs=[f for f in glob.glob(f'{F}/fontsource-{pkg}*/package/files/*-{w}-normal*.woff2') if re.search(r'-('+sets+r')-',f)]
    T=[];tmp=[]
    left=set(map(ord,chars))
    for i,f in enumerate(fs):
        t=TTFont(f);c=set(t.getBestCmap())&left
        if not c: continue
        left-=c;o=subset.Options();o.layout_features=[];o.hinting=False;o.drop_tables+=['GSUB','GPOS','GDEF','vhea','vmtx','VORG','BASE','DSIG'];s=subset.Subsetter(o);s.populate(unicodes=c);s.subset(t);t.flavor=None;p=f'/tmp/mf{i}.ttf';t.save(p);tmp.append(p)
    m=Merger().merge(tmp)
    for n in m['name'].names:
        if n.nameID in(1,4,16): n.string='MedKR'
        if n.nameID==6: n.string='MedKR-Regular'
    m.flavor='woff2';m.save(out);print(pkg,len(tmp),os.path.getsize(out),'없는 글자',len(left),''.join(map(chr,sorted(left)))[:80])
tx=''
for f in ['index.html','story.html','assets/cine.js','privacy.html','terms.html','support.html']: tx+=open(R+f).read()
ks=set(c for c in tx if '가'<=c<='힣' or 0x20<=ord(c)<0x7f or c in '·…“”‘’→←↑↓▲▼▸▾★☆＋✓°×÷—–△▽●○■□üÜéŌōūū')
# 이름 칸에 쓰는 흔한 한글 2350자
for a in range(0xB0,0xC9):
    for b in range(0xA1,0xFF):
        try: ks.add(bytes([a,b]).decode('euc-kr'))
        except Exception: pass
merged('gowun-batang',700,R+'assets/serif.woff2',ks)
from playwright.sync_api import sync_playwright
def b64(pkg,w,pat,chars):
    o='/tmp/lg.woff2';merged(pkg,w,o,set(chars),pat);return base64.b64encode(open(o,'rb').read()).decode()
L=dict(ko=('삼국깃발','east-sea-dokdo',400,'korean|latin',600),en=('BANNERSofThreeRealms ','ma-shan-zheng',400,'latin|chinese-simplified',0),ja=('三国旌旗','yuji-boku',400,'japanese|latin',330),zh=('三国旌旗','ma-shan-zheng',400,'chinese-simplified|latin',340))
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for k,(t,pk,w,pat,sz) in L.items():
        d=b64(pk,w,pat,t)
        u=g.evaluate('''async([t,d,sz,k])=>{const f=new FontFace('L'+k,`url(data:font/woff2;base64,${d})`);await f.load();document.fonts.add(f);const c=document.createElement('canvas');c.width=1407;c.height=618;const x=c.getContext('2d');x.textAlign='center';x.textBaseline='middle';
 const S=sz||250,ls=k==='en'?[['BANNERS',300,210],['of Three Realms',170,420]]:[[t,sz,320]];
 const put=(fn)=>{for(const[q,s,y]of ls){let z=s;x.font=`${z}px L${k}`;const w=x.measureText(q).width;if(w>1290){z*=1290/w;x.font=`${z}px L${k}`}fn(q,703,y)}};
 x.lineJoin='round';x.shadowColor='#000c';x.shadowBlur=26;x.shadowOffsetY=10;x.strokeStyle='#1c0c0a';x.lineWidth=40;put((q,X,Y)=>x.strokeText(q,X,Y));x.shadowColor='#0000';x.strokeStyle='#c8902e';x.lineWidth=24;put((q,X,Y)=>x.strokeText(q,X,Y));x.strokeStyle='#4a120c';x.lineWidth=14;put((q,X,Y)=>x.strokeText(q,X,Y));const g=x.createLinearGradient(0,120,0,520);g.addColorStop(0,'#fff6dc');g.addColorStop(.5,'#f4cf7e');g.addColorStop(1,'#d8902a');x.fillStyle=g;put((q,X,Y)=>x.fillText(q,X,Y));
 if(k!=='en'){x.save();x.translate(1290,488);x.rotate(-.06);x.fillStyle='#b5271d';x.beginPath();x.roundRect(-44,-44,88,88,12);x.fill();x.strokeStyle='#ffe9c0';x.lineWidth=4;x.strokeRect(-34,-34,68,68);x.fillStyle='#ffe9c0';x.fillRect(-20,-24,5,50);x.beginPath();x.moveTo(-15,-24);x.quadraticCurveTo(4,-32,24,-22);x.lineTo(18,-10);x.lineTo(24,4);x.quadraticCurveTo(4,-4,-15,4);x.fill();x.restore()}
 return c.toDataURL()}''',[t,d,sz,k])
        l=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');l=l.crop(l.getbbox());l.resize((l.width*2//3,l.height*2//3),Image.LANCZOS).save(R+f'assets/logo_{k}.webp',quality=90)
    b.close()
bg=Image.new('RGB',(1407,1240),(90,60,60))
for i,k in enumerate(L):
    l=Image.open(R+f'assets/logo_{k}.webp').resize((703,309));bg.paste(l,(i%2*703,i//2*400),l)
bg.save('/tmp/claude-0/-home-claude/7c4a8727-862f-5635-b545-05be9d8f1070/scratchpad/logo.png')
