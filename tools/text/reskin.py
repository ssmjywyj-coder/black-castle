# 바탕 게임(혈맹 게임 rank-game 7283e24)의 index.html·story.html·번역을 그믐방울로 바꿔요.
# 쓰는 법: python3 reskin.py 바탕폴더   (base_index.html, base_story.html, base_en/ja/zh.json)
import sys,os,json,re,colorsys
import komap,words,over,story
BD=sys.argv[1] if len(sys.argv)>1 else '/tmp';OUT='../../'
rd=lambda f:open(f'{BD}/{f}',encoding='utf8').read()
IX=rd('base_index.html');ST=rd('base_story.html');D={l:json.loads(rd(f'base_{l}.json')) for l in('en','ja','zh')};LN=('en','ja','zh')
NEW=story.load();W=words.GLO
# ---- 바탕 이야기 자리 찾기
def arr(s,i):
    """[ 로 시작하는 배열의 끝"""
    d=0;q=0;k=i
    while 1:
        ch=s[k]
        if q:
            if ch=='\\':k+=1
            elif ch=='"':q=0
        elif ch=='"':q=1
        elif ch=='[':d+=1
        elif ch==']':
            d-=1
            if not d:return k+1
        k+=1
def grab(s,key):
    i=s.index(key)+len(key);j=arr(s,i);return i,j,json.loads(s[i:j])
_,_,OC=grab(IX,'CHT=');_,_,OS=grab(IX,'STORY=');_,_,CAP=(lambda m:(0,0,json.loads('['+m.group(1).replace("'",'"')+']')))(re.search(r"CAP=\[([^\]]*그날, 마지막[^\]]*)\]",IX))
old_story=set(OC)|set(CAP)
for t,n,d,g in OS:old_story|={t,n,g}|{x for q in d for x in q}
# ---- 이야기 새 글
nS=[[q['t'][0],q['n'][0],[[story.SPK[k][0],v[0]] for k,v in q['d']],q['g'][0]] for q in NEW];nC=[c[0] for c in story.CH];nCap=[c[4] for c in story.CH]
J=lambda o:json.dumps(o,ensure_ascii=False)
LOCK={}
def lock(t):
    k=f'\ue800{len(LOCK)}\ue801';LOCK[k]=t;return k
def unlock(s):
    for _ in range(3):s=re.sub('\ue800\\d+\ue801',lambda m:LOCK[m[0]],s)
    return s
SPF="{막내:16,문주:16,대문주:16,꼬마방패:12,묵은활:11,노란초롱:13,'흰갓 스승':26,'스승의 목소리':26,한설:21,'붉은인 대감':27,'구해 낸 제자':28,피난민:29,'새 막내':30,수장:25,대장장이:5}"
def text(s,st=0):
    # 이야기 묶음
    if st:i=s.index('],S=[[')+4;j=arr(s,i);s=s[:i]+lock(J(nS))+s[j:]
    for key,v in(('STORY=',nS),('CHT=',nC)):
        if key in s and s[s.index(key)+len(key)]=='[':
            i=s.index(key)+len(key);j=arr(s,i);s=s[:i]+lock(J(v))+s[j:]
    s=re.sub(r"CAP=\[[^\]]*그날, 마지막[^\]]*\]",lambda m:'CAP='+lock(J(nCap)),s)
    s=re.sub(r"SPF=\{[^}]*\}",lambda m:'SPF='+lock(SPF),s)
    # 통째로 바꾼 글 (긴 것부터, 따옴표·꺾쇠로 둘러싸인 것만)
    for a in sorted(over.OVD,key=len,reverse=True):
        q=over.OVD[a]
        if q[0]=='-' or '{s}' in a or '#' in a:continue
        s=re.sub(r"(?<=['\"`>])"+re.escape(a)+r"(?=['\"`<])",lambda m:lock(q[0]),s)
    s=s.replace('/신입$|혈맹주|성주/','/막내$|문주/')
    s=s.replace('성문을 여는 중 $',lock('솟대를 세우는 중 ')+'$').replace('성문을 여는 중',lock('솟대를 세우는 중'))
    for a,b in(('<title>혈맹주 이야기</title>','<title>그믐방울 이야기</title>'),('<title>혈맹주</title>','<title>그믐방울</title>'),('content="혈맹주"','content="그믐방울"'),('<h1>혈맹주</h1>','<h1>그믐방울</h1>'),('<h1>혈맹주 이야기</h1>','<h1>그믐방울 이야기</h1>'),("T('혈맹주')","T('그믐방울')"),('<small>혈맹주 $','<small>그믐방울 $'),('혈맹주: 오늘 밤, 성을 친다. 깃발을 뺏고 성을 지키는 중세 방치형 게임 시안이에요.','그믐방울: 그믐밤, 솟대를 세워라. 조선 퇴마사가 되어 요괴를 물리치고 산성을 지키는 방치형 게임 시안이에요.')):s=s.replace(a,lock(b))
    return unlock(komap.ko(s))
IX=text(IX);ST=text(ST,1)
# ---- 번역
TR={l:{} for l in LN}
def put(k,v):
    for l,x in zip(LN,v):TR[l][k]=x
for i,k in enumerate(D['en']):
    if k in old_story and k not in komap.__dict__.get('KEEP',()):continue
    o=over.OVD.get(k);nk=komap.ko(k) if not o or o[0]=='-' else o[0]
    if o:put(nk,o[1:])
    elif nk in W:put(nk,W[nk])
    else:put(nk,[words.tr(l,D[l][k]) for l in LN])
for a,v in W.items():
    if a not in TR['en']:put(a,v)
for q in NEW:
    for x in(q['t'],q['n'],q['g'],*[v for _,v in q['d']]):put(x[0],x[1:])
for a,*v in story.SPK.values():put(a,v)
for c in story.CH:put(c[0],c[1:4]);put(c[4],c[5:8])
for a in over.OVD:
    q=over.OVD[a]
    if q[0]!='-' and '{s}' not in a and '#' not in a:put(q[0],q[1:])
# 묶음 이름 사이에 들어가는 이름들
for l in LN:json.dump(TR[l],open(OUT+f'assets/i18n/{l}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
# ---- 색: 남색·금빛·핏빛 → 뇌록·한지·주홍
def col(h):
    r,g,b=(int(h[i:i+2],16)/255 for i in(0,2,4));H,L,S=colorsys.rgb_to_hls(r,g,b);H*=360
    if S>.45 and(H<22 or H>345) and .1<L<.75:H=11;S=min(S,.66);L*=1.02                       # 붉은색 → 석간주·주홍
    elif 22<=H<=58 and S>.25 and .28<L<.68:H=154;S=S*.52;L=L*.97+.03                           # 금테 → 뇌록
    elif 22<=H<=62 and L>=.68:H=43;S*=.62                                                     # 밝은 금 → 한지·치자
    elif 85<H<150 and S>.2 and L>.3:H=168;S*=.8                                               # 초록 글자 → 옥색
    elif L<.24:H=168;S=max(.20,min(.42,S*.55+.14));L=L*1.12+.006                              # 어두운 판 → 먹빛 뇌록
    elif 195<H<260 and S>.25:H=186;S*=.7                                                      # 파랑 → 쪽빛
    elif S<.2:H=160;S=max(S,.10)
    r,g,b=colorsys.hls_to_rgb(H/360,min(1,L),min(1,S));return '%02x%02x%02x'%tuple(round(x*255) for x in(r,g,b))
def css(s):return re.sub(r'#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?(?![0-9a-zA-Z])',lambda m:'#'+col(m[1].lower())+(m[2] or ''),s)
def recolor(s):
    s=re.sub(r'<style>.*?</style>',lambda m:css(m[0]),s,flags=re.S);s=re.sub(r'(st|cs)\.textContent=`[^`]*`',lambda m:css(m[0]),s)
    return re.sub(r"style=\\?\"[^\"`]*\"",lambda m:css(m[0]),s)
IX=recolor(IX);ST=recolor(ST)
EXTRA=open('skin.css',encoding='utf8').read()
# ---- 코드 안의 이름·저장 이름·그림 파일
def code(s):
    s=s.replace('castle_','geumeum_').replace('MedKR','GeumKR').replace('assets/serif.woff2','assets/batang.woff2').replace('assets/logo_red.webp','assets/logo.webp').replace('#16294a','#1f4a63').replace("?v='+'b89474'","?v='+'g1'").replace('.png?v=4','.png?v=g1')
    s=re.sub(r':root\{--ph:url\(data:[^)]*\)\}',':root{--ph:none}',s);return s
IX=code(IX);ST=code(ST)
def sub(s,a,b,n=1):
    assert s.count(a)>=1,('못 찾음',a[:80]);return s.replace(a,b) if n==0 else s.replace(a,b,n)
IX=sub(IX,'<script type="module">','<style>'+EXTRA+'</style>\n<script type="module">')
ST=sub(ST,'</style></head>',EXTRA+'</style></head>')
IX=sub(IX,"{en:'Opening the gate',ja:'城門を開いています',zh:'正在开启城门'}","{en:'Raising the sotdae',ja:'ソッテを立てています',zh:'正在立起立竿'}")
# 순위 서버·다른 게임 알림: 쓰지 않아요
i=IX.index('  if(self.BLN&&self.BLN.rank){');j=IX.index('\n',i);ln=IX[i:j]
d=0
for k,ch in enumerate(ln):
    if ch=='{':d+=1
    elif ch=='}':
        d-=1
        if d==0:break
IX=IX[:i]+ln[k+1:]+IX[j:]
# 아이콘: 성탑·투구·십자 방패 → 기와 대문·갓·솟대·그믐방울
GATE='<path d="M2 12c4-1 7-3 8-7h12c1 4 4 6 8 7l-1 3H3zM6 16h20v3H6zM6 20h6v10H6zM20 20h6v10h-6zM13 20h6v10h-6z"/>'
SOT='<path d="M15 13h2v17h-2zM6 11h20v2H6zM5 7c4-2 9-2 13-1l3-4c2-1 5 0 6 2l-4 1-2 4c-5 1-12 1-16-2zM18 15h8v9l-4-2-4 2z"/>'
GAT='<path d="M11 4h10l1.500 10c5 .6 8.500 1.700 8.500 3.200 0 2-6.700 3.600-15 3.600S1 19.200 1 17.200c0-1.500 3.500-2.600 8.500-3.200zM10 22l1 5 5 3 5-3 1-5c-4 .6-8 .6-12 0z" fill-rule="evenodd"/>'
BELL='<path d="M19 3a13 13 0 1 0 10 20A11.500 11.500 0 0 1 19 3zM17 13a4 4 0 0 1 8 0v5l2 3H15l2-3zM20 22h2v2h-2z"/>'
CAS='<path d="M3 5h4v3h3V5h4v3h4V5h4v3h3V5h4v9l-2 2v13h-8v-7a3 3 0 0 0-6 0v7H5V16l-2-2z"/>'
IX=sub(IX,CAS,GATE,0);IX=sub(IX,'<path d="M4 6h5v3h4V6h6v3h4V6h5v9l-3 2v11h-6v-6a3 3 0 0 0-6 0v6H7V17l-3-2z"/>',BELL)
IX=re.sub(r"(const NI=\{캐릭터:)'[^']*'",lambda m:m[1]+"'"+GAT+"'",IX,count=1);IX=re.sub(r"(문파:)'<path d=\"M5 3h22v13c0 7[^']*'",lambda m:m[1]+"'"+SOT+"'",IX,count=1)
IX=sub(IX,'<path d="M13 3h6v8h8v6h-8v12h-6V17H5v-6h8z"/>','<path d="M6 12h20c0 8-4 13-10 13S6 20 6 12zM10 27h12v2H10zM11 2c2 3-2 4 0 8h2c-2-4 2-5 0-8zM18 2c2 3-2 4 0 8h2c-2-4 2-5 0-8z"/>')
IX=sub(IX,'<path d="M5 3h22v13','<path d="M5 3h22v13') if '<path d="M5 3h22v13' in IX else IX
# 얼굴·옷: 서양 판금 대신 도포와 두정갑
IX=re.sub(r"(m\d+:\{p:\[)([^\]]*)(\])",lambda m:m[1]+m[2].replace("'kite'","'shieldS'")+m[3],IX)
IX=IX.replace("k2:['helmPot','skirtS','belt','spear','kite']","k2:['helmPot','skirtS','belt','spear','shieldS']").replace("'belt','sword','kite']","'belt','sword','shieldS']")
LOOK='''m1:{p:['helmPot','skirtS','belt','bow','quiver','capeS'],t:0x3f5f86,b:0x2a2a34,h:0x1a1614,s:0xd8a888,a:0xc9973f,l:[1.2,2.4,3.6]},
m2:{p:['horns','beard','wolf','robe','belt','axe2'],t:0x5c5f66,b:0x2a2826,h:0x8a8886,s:0xb8805c,m:0x7a7f86},
m3:{p:['helmK','plume','plate','skirtS','belt','spear','shieldS'],t:0x2c5068,b:0x2a3440,h:0x1a1614,s:0xc99470,a:0xe8e4da,m:0xc4ccd6},
m4:{p:['hatP','skirtS','belt','bow','quiver','beardS'],t:0x58724a,b:0x4a3a22,h:0x1e1814,s:0xb8805c,a:0xb8321e},
m5:{p:['bandana','beard','hairS','robe','belt','staffO'],t:0xb9552c,b:0x3a1a14,h:0xe0dcd2,s:0xb8805c,a:0xa8371f,l:[4.2,1.3,.2]},
m6:{p:['bandana','beardS','hairS','skirtS','belt','hammer'],t:0x7c5632,b:0x2e241c,h:0x1a1412,s:0xa8704c,m:0x7a7f86,a:0x3c3a44},
m7:{p:['helmPot','robe','belt','bow','quiver'],t:0xe9e4d8,b:0x16171c,h:0x1a1614,s:0xc99470,m:0x2c3038,a:0xe9e4d8},
m8:{p:['hairL','robe','belt','staffL'],t:0xd98a5a,b:0x5a4a32,h:0x1a1614,s:0xc08a66,l:[3.6,2.6,1.1]},
m9:{p:['hood','furM','robe','belt','staffO'],t:0x6f9db0,b:0x243a4c,h:0x1a1614,s:0xe0b494,l:[.6,2.2,4.2]},
m10:{p:['hairS','beardS','skirtS','belt','limbs','curved'],t:0x934634,b:0x2a201a,h:0x1a1210,s:0xa86c48,a:0xb02a1c},
m11:{p:['hood','robe','belt','staffL'],t:0xd8c8a0,b:0x6a5a40,h:0x1a1614,s:0xe0b494,l:[4,2.2,.5]},
m12:{p:['hatP','robe','belt','bow','bowW','quiver','beard'],t:0x7e7460,b:0x3a3224,h:0xb8b2a6,s:0xb07c58},
m13:{p:['hairS','skirtS','belt','sword','shieldB'],t:0x4b7a8a,b:0x2a2c34,h:0x1e1612,s:0xc99470,m:0x8d959e},
m14:{p:['hood','robe','belt','lampL','hairS'],t:0xe2b23e,b:0x6a4c1a,h:0x1a1614,s:0xe0b494,l:[5,3,.7]},
m15:{p:['helmPot','hairS','skirtS','belt','sword','shieldS'],t:0x23506b,b:0x2a2422,h:0x1a1614,s:0xd8a888,a:0xe8e4da,m:0xa8b0ba},
m16:{p:['hatP','hairS','robe','belt','staffO'],t:0x7a6aa0,b:0x2a1e3a,h:0x1a1614,s:0xd8a888,l:[2.4,1.2,4.2]}};'''
i=IX.index('const LOOK={')+12;j=IX.index('};',i)+2;IX=IX[:i]+'\n'+LOOK+IX[j:]
IX=IX.replace("['m2','m3','m13','m15','m6'].includes(k)","['m3','m15'].includes(k)")
# 주인공 다섯 유형의 옷 색 (살, 윗옷, 바지, 머리, 빛)
HC={'k':[[.55,.33,.21],[.035,.11,.17],[.10,.09,.07],[.02,.016,.014],[3.4,1.9,.5]],'b':[[.50,.29,.19],[.20,.045,.025],[.05,.035,.026],[.02,.015,.012],[5.5,.35,.12]],'a':[[.58,.36,.24],[.06,.17,.085],[.10,.085,.06],[.02,.015,.012],[1,.8,.3]],'m':[[.52,.33,.22],[.62,.56,.44],[.10,.06,.14],[.02,.015,.014],[1.4,3.2,8]],'d':[[.48,.3,.2],[.03,.026,.045],[.02,.018,.026],[.02,.018,.018],[1,7,3.6]]}
jb=IX.index('const JB={');je=IX.index('},SKJ=',jb);seg=IX[jb:je]
for k,v in HC.items():
    a=seg.index(f'"{k}": {{');b=seg.index('"c": [[',a)+5;c=b;d=0
    while 1:
        if seg[c]=='[':d+=1
        elif seg[c]==']':
            d-=1
            if d==0:break
        c+=1
    seg=seg[:b]+json.dumps(v)+seg[c+1:]
IX=IX[:jb]+seg+IX[je:]
# 주석의 출처 줄
IX=re.sub(r'<!-- 출처\(복사해서 고침.*?-->','''<!-- 출처
  · 게임 코드: 같은 대표의 방치형 게임(저장소 black-castle, rank-game 가지 7283e24)을 복사해서 고침. 저장 이름은 따로 써요
  · 인물 몸: MakeHuman 기본 인체 (CC0 1.0). 갓·전립·투구·옷·동작은 직접 만듦
  · 글꼴: 고운바탕, 연성체(로고) (SIL OFL 1.1), 쓰는 글자만 추림
  · 그림·무늬·요괴: 직접 만듦 (tools/art) -->''',IX,flags=re.S)
if 'self.Capacitor' in IX:pass
open(OUT+'index.html','w',encoding='utf8').write(IX);open(OUT+'story.html','w',encoding='utf8').write(ST)
print(len(IX),len(ST),{l:len(TR[l]) for l in LN})
