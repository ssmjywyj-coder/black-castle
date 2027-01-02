# -*- coding: utf-8 -*-
# 바탕(rank-game 7283e24)에서 삼국깃발 화면을 만들어요: python3 tools/text/build.py
import re,json,colorsys,os
from convert import git,ko,i18n,R,H
def one(t,a,b,n=1):
    c=t.count(a);assert c>=1 and(n is None or c==n),(c,a[:90]);return t.replace(a,b)
# ---- 색: 남색 → 옻칠 밤색, 붉은 단추 → 비취색, 금색은 더 환하게
KEEP={'#16294a','#8f1410','#c0392b','#e0483a','#d8432f','#c23a2c','#a3281a','#1c3f7c','#2f56a0','#3b78d8','#173a9c','#6aa8ff','#5a9aff','#4a86ff','#3b6fd1'}
def hx(h):
    h0=h.lower()
    if h0 in KEEP: return h
    r,g,b=[int(h[i:i+2],16)/255 for i in(1,3,5)];H_,L,S=colorsys.rgb_to_hls(r,g,b);d=H_*360
    if S>.08 and 185<d<262 and L<.34 : H_,S,L=(9/360,min(.42,max(.24,S*.8)),L*1.05+.004)
    elif S<.16 and b>r+.004 and L<.62: H_,S=(28/360,max(.10,S))
    elif S>.42 and (d<16 or d>348) and .09<L<.46 and not(h0.startswith('#0')): H_,S,L=(163/360,S*.62,L*.96)
    elif 30<d<52 and S>.3 and .3<L<.8: H_=(d+3)/360;S=min(1,S*1.08)
    else: return h
    return '#'+''.join('%02x'%round(max(0,min(1,v))*255) for v in colorsys.hls_to_rgb(H_,L,S))
def css(t): return re.sub(r'#[0-9a-fA-F]{6}(?![0-9a-zA-Z;]*&)(?=[0-9a-fA-F]{2}(?![0-9a-fA-F])|(?![0-9a-fA-F]))',lambda m:hx(m.group(0)),t)
def paint(t): # 꾸밈 글(<style>)과 style="" 안만
    t=re.sub(r'(<style>)(.*?)(</style>)',lambda m:m[1]+css(m[2])+m[3],t,flags=re.S)
    return t
# ---- 문장(직접 그린 선그림)
EM={0:'<path d="M7 3h2.500v26H7zM10.500 4c5-3 9 3 15 0v13c-6 3-10-3-15 0z"/>',
6:'<path d="M5 6l5 3c3-2 9-2 12 0l5-3 1 9c0 7-5 12-12 14C9 27 4 22 4 15zM9 15l5 3v-2zM23 15l-5 3v-2zM13 22l1 3 2-2 2 2 1-3z" fill-rule="evenodd"/>',
7:'<path d="M3 22l3-13 6 6 4-10 4 10 6-6 3 13zM5 24h22v4H5z"/>',
8:'<path d="M15 3h2v6l9 7H17v6h12l-4 7H7l-4-7h12z"/>',
9:'<path d="M16 29c-2-9-9-13-10-24 7 3 9 9 10 15 1-6 3-12 10-15-1 11-8 15-10 24zM16 2c2 4 2 8 0 12-2-4-2-8 0-12z"/>',
10:'<path d="M16 4a5 5 0 0 1 4.700 6.600A5 5 0 1 1 22 20a5 5 0 1 1-6 5.500A5 5 0 1 1 10 20a5 5 0 1 1 1.300-9.400A5 5 0 0 1 16 4zM16 13a4 4 0 1 0 .1 0z" fill-rule="evenodd"/>'}
TOWER='<path d="M16 2l3 4h-2v1c3 1 6 2 10 2l-3 4h-2v3c3 1 5 2 9 2l-3 4h-2v8h-7v-5a3 3 0 0 0-6 0v5H6v-8H4l-3-4c4 0 6-1 9-2v-3H8L5 9c4 0 7-1 10-2V6h-2z"/>'
def index():
    t=git('index.html')
    for a,b in(('"n": "기사"','"n": "조운"'),('"n": "광전사"','"n": "관우"'),('"n": "궁수"','"n": "태사자"'),('"n": "마법사"','"n": "제갈량"'),('"n": "암살자"','"n": "감녕"')): t=one(t,a,b)
    t=re.sub(r'<!-- 출처\(복사해서.*?-->','''<!-- 출처(복사해서 고침, 코드 공유 아님)
  · 바탕: 같은 저장소 rank-game 가지 7283e24 (기능, 확률, 밸런스 그대로)
  · 인물 몸: MakeHuman 기본 인체 (CC0 1.0, github.com/makehumancommunity/makehuman a8bc2d5). 옷·장비·동작은 직접 만듦
  · 글꼴: Gowun Batang (SIL OFL 1.1)에서 쓰는 글자만 추림, 이름을 MedKR로 바꿈
  · 그림: tools/art 의 코드로 모두 새로 그림 (다른 게임·만화·드라마의 그림·이름·화면을 쓰지 않음) -->''',t,flags=re.S)
    t=t.replace('오크 대장: 어깨로','역사 대장: 어깨로').replace('(출처: BLOODLORD_ALL_IN_ONE.zip','(출처: 대표님 제공 원고')
    t=ko(t)
    t=t.replace('castle_','samguk_').replace('icon180.png?v=4','icon180.png?v=s1').replace('icon192.png?v=4','icon192.png?v=s1').replace("'b89474'","'s1'")
    # 문장
    m=re.search(r"EMS=\[(.*?)\];",t,re.S);L=re.findall(r"'(<path.*?/>)'",m[1]);assert len(L)==11
    for k,v in EM.items(): L[k]=v
    t=t[:m.start(1)]+','.join("'"+x+"'" for x in L)+t[m.end(1):]
    old='<path d="M3 5h4v3h3V5h4v3h4V5h4v3h3V5h4v9l-2 2v13h-8v-7a3 3 0 0 0-6 0v7H5V16l-2-2z"/>';t=one(t,old,TOWER,None)
    t=one(t,'<path d="M5 3h22v13c0 7-5 11-11 13.500C10 27 5 23 5 16zM14 7v5H9v4h5v8h4v-8h5v-4h-5V7z" fill-rule="evenodd"/>','<path d="M6 2h3v28H6zM10 4c6-3 10 3 17 0v14c-7 3-11-3-17 0zM18 8l-4 4 4 4 4-4z" fill-rule="evenodd"/>')
    # 지도 위의 성 → 누각
    a=t.index('<path d="M-26 16V-6h4v-4h4v4h4v-4h4v4h4V-24');b=t.index('<path d="M0-36v-26" stroke="#c9a45a"');t=t[:a]+'<path d="M-24 16v-8h48v8z" fill="#8a7d6c"/><path d="M-17 8V-6h34V8z" fill="#d8c49a"/><path d="M-12 8V-6M-4 8V-6M4 8V-6M12 8V-6" stroke="#a5342a" stroke-width="2"/><path d="M-30-3c8-1 13-5 16-10h28c3 5 8 9 16 10l-3 4h-54z" fill="#3a5a5c"/><path d="M-10-13v-9h20v9z" fill="#d8c49a"/><path d="M-20-20c6-1 9-4 11-9H9c2 5 5 8 11 9l-2 3h-36z" fill="#2f4c50"/><path d="M-2-29h4v-7h-4z" fill="#dba53e"/>'+t[b:]
    t=one(t,'<path d="M-6 16V4a6 6 0 0 1 12 0v12z" fill="#120c08"/>','',None) if '<path d="M-6 16V4a6 6 0 0 1 12 0v12z" fill="#120c08"/>' in t else t
    # 토벌 대장 그림판과 탄 사람
    D=json.load(open(R+'tools/art/raid.json'));t=re.sub(r'const DGJ=\{.*?\};\n','const DGJ='+json.dumps(D,separators=(',',':'))+';\n',t,count=1,flags=re.S)
    t=one(t,"for(const k of['tail','wr','wl','body','leg']){const p=DGJ.p[k]","for(const k of['tail','wr','wl','rid','body','leg']){const p=DGJ.p[k]")
    t=one(t,"else if(k==='leg')w.l=ssm(338,384,y),w.f=ssm(462,488,y);","else if(k==='leg')w.l=ssm(338,384,y),w.f=ssm(462,488,y);\n   else if(k==='rid'){w.n=[0,0,0,0];w.j=w.b=w.g=0}")
    t=one(t,"if(w.f)rot(p,248,468,w.f*S.ft)","if(w.f)rot(p,240,480,w.f*S.ft*.5)");t=one(t,"if(w.l)rot(p,276,352,w.l*S.lg)","if(w.l)rot(p,262,400,w.l*S.lg*.45)")
    t=one(t,"else{if(w.j)rot(p,343,155,w.j*S.jw);","else{if(k==='rid')rot(p,240,330,S.nk*.10+S.hd*.10);if(w.j)rot(p,343,155,w.j*S.jw*.25);")
    # 안 쓰는 옛 그림판 부르기 끄기, 해골 몸 → 사람 몸
    t=one(t,"function puTex(k){let t=PUT[k];","function puTex(k){return{};let t=PUT[k];")
    t=one(t,"new Crowd(CH[6],50),new Crowd(CH[7],44)]","new Crowd(CH[6],50),new Crowd(CH[6],44)]")
    # 손에 드는 무기: 청룡도와 깃털 부채
    m=re.search(r" mk\('shotgun',\(\)=>\{.*?\n",t);t=t[:m.start()]+" mk('shotgun',()=>{C(wd,0,0,.18,.030,1.75,8);for(const z of[-.62,-.2,.5,.86])C(gd,0,0,z,.040,.03,8);GRD(.34,1.02);BL(.74,.150,.030,1.04,bs);b(EDG,.05,.022,1.38,.028,.010,.5);b(EDG,.05,-.022,1.38,.028,.010,.5);b(bs,-.13,0,1.22,.12,.024,.12);b(Std({color:0xb5271d,roughness:.9}),0,-.07,.94,.07,.13,.07)});\n"+t[m.end():]
    m=re.search(r" mk\('boom',\(\)=>\{.*?\}\)\}\n",t);t=t[:m.start()]+" mk('boom',()=>{const wf=Std({color:0xf1ece0,roughness:.9}),w2=Std({color:0xcfc8b8,roughness:.9});C(wd,0,0,.06,.022,.40);B2(gd,0,0,.27,.05);for(let i=-4;i<=4;i++){const o=new THREE.Mesh(boxG,i&1?w2:wf),a=i*.20;o.position.set(Math.sin(a)*.34,0,.27+Math.cos(a)*.36);o.rotation.y=a;o.scale.set(.085,.016,.56-Math.abs(i)*.02);o.castShadow=true;o.layers.enable(1);SW.add(o)}b(Std({color:0xb5271d,roughness:.9}),0,-.03,-.20,.05,.05,.16)})}\n"+t[m.end():]
    # 로고
    t=one(t,'assets/logo_red.webp','assets/logo_ko.webp',None)
    t=re.sub(r"<style>html:not\(:lang\(ko\)\) \.over\.ti h1\{.*?</style></body>","<style>html:lang(en) .over.ti h1{background-image:url(assets/logo_en.webp)!important}html:lang(ja) .over.ti h1{background-image:url(assets/logo_ja.webp)!important}html:lang(zh-Hans) .over.ti h1{background-image:url(assets/logo_zh.webp)!important}</style></body>",t,flags=re.S)
    # 순위 서버·Game Center는 이 판에서 꺼요
    t=one(t,'self.BLN&&self.BLN.rank)','0&&self.BLN&&self.BLN.rank)')
    # 비취 그림(다이아 → 곡옥)
    t=one(t,'<path d="M6 3h12l5 7-11 12L1 10z" fill="#5fd8f5"/><path d="M6 3l6 7 6-7M1 10h22M12 10v12" fill="none" stroke="#d9f8ff" stroke-width="1.4"/>','<path d="M12 1.500a10.500 10.500 0 1 0 .1 0zM12 8a4 4 0 1 1-.1 0z" fill="#3fb08a" fill-rule="evenodd"/><path d="M12 3.500a8.500 8.500 0 0 0-8 6" fill="none" stroke="#d8fbe8" stroke-width="1.600" stroke-linecap="round"/>',None)
    t=one(t,'<path d="M8 14.5V9l2 1.8L12 7l2 3.8L16 9v5.5z" fill="#7a4c12"/>','<path d="M9 8.400h6v6H9z" fill="#5a3410"/>',None)
    t=paint(t)
    t=t.replace('#1c3340','#2c5a60').replace('#2c4c5c','#4a8a8c')
    i=t.rindex('</body>');t=t[:i]+open(H+'/skin.css.html').read()+t[i:]
    return t
def other(p):
    t=ko(git(p)).replace('castle_','samguk_')
    return paint(t) if p.endswith('.html') else css(t)
EXTRA={'삼국깃발':('Banners of Three Realms','三国旌旗','三国旌旗'),'삼국깃발 #':('Banners of Three Realms #','三国旌旗 #','三国旌旗 #'),'조운':('Zhao Yun','趙雲','赵云'),'관우':('Guan Yu','関羽','关羽'),'태사자':('Taishi Ci','太史慈','太史慈'),'제갈량':('Zhuge Liang','諸葛亮','诸葛亮'),'감녕':('Gan Ning','甘寧','甘宁'),
'조운으로 정하기':('Choose Zhao Yun','趙雲に決める','选择赵云'),'태사자로 정하기':('Choose Taishi Ci','太史慈に決める','选择太史慈'),'제갈량으로 정하기':('Choose Zhuge Liang','諸葛亮に決める','选择诸葛亮'),
'등용하기':('Switch','登用する','登用'),'등용 고르기':('Choose a general','武将を選ぶ','选择武将'),'{s} 등용':('{s}','{s}登用','登用{s}'),'{s} 등용!':('{s} joins!','{s}を登用！','登用{s}！'),'첫 등용!':('First new general!','初めての登用！','首次登用！'),'등용 도감':('General codex','武将図鑑','武将图鉴'),
'여포 토벌 가기':('Go face Lü Bu','呂布討伐へ','前往讨伐吕布'),'의군 → 여포 토벌':('Host → Lü Bu raid','義軍 → 呂布討伐','义军 → 讨伐吕布'),'구멍난전포':('TornCloak','穴あき戦袍','破洞战袍'),'세력':('Power','勢力','势力')}
if __name__=='__main__':
    o,c=i18n(EXTRA)
    for n in o: json.dump(o[n],open(R+f'assets/i18n/{n}.json','w'),ensure_ascii=False,separators=(',',':'))
    open(R+'index.html','w').write(index());open(R+'assets/cine.js','w').write(other('assets/cine.js'));open(R+'story.html','w').write(other('story.html'))
    json.dump({"name":"삼국깃발","short_name":"삼국깃발","description":"이름 없는 신병에서 천하의 제후까지, 삼국지 방치형 게임 시안","lang":"ko","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#120a08","theme_color":"#1a0d0a","icons":[{"src":"icon192.png?v=s1","sizes":"192x192","type":"image/png"},{"src":"icon512.png?v=s1","sizes":"512x512","type":"image/png"}]},open(R+'manifest.webmanifest','w'),ensure_ascii=False,separators=(',',':'))
    bad=re.compile('혈맹|기사단|오크|발토르|드라간|고드릭|에델바르|서리송곳니|강철서약|붉은참나무|밤까마귀|castle_|광전사|암살자|BLOODLORD|마나')
    for f in['index.html','assets/cine.js','story.html','assets/i18n/en.json','assets/i18n/ja.json','assets/i18n/zh.json']:
        t=open(R+f).read();print(f,len(t),[t[max(0,m.start()-25):m.end()+15] for m in bad.finditer(t)][:12])
