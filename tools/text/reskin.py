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
    s=s.replace('castle_','geumeum_').replace('MedKR','GeumKR').replace('assets/logo_red.webp','assets/logo.webp').replace('#16294a','#1f4a63').replace("?v='+'b89474'","?v='+'g1'").replace('.png?v=4','.png?v=g2')
    s=re.sub(r'@font-face\{font-family:GeumKR;[^}]*\}','@font-face{font-family:GeumKR;src:url(assets/dot.woff2) format("woff2");font-weight:400;font-display:swap}@font-face{font-family:GeumKR;src:url(assets/dotb.woff2) format("woff2");font-weight:600 900;font-display:swap}@font-face{font-family:GeumJA;src:url(assets/dot.woff2) format("woff2");font-weight:400 900;font-display:swap}',s);s=s.replace('html:lang(ja) input{font-family:','html:lang(ja) input{font-family:GeumJA,');s=re.sub(r':root\{--ph:url\(data:[^)]*\)\}',':root{--ph:none}',s);return s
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
BELL='<path d="M15.5 3.5A13 13 0 1 0 26.9 20.5A10.600 10.600 0 1 1 15.5 3.5z"/><path d="M16 12a4 4 0 0 1 8 0v4l2 3H14l2-3zM19 20h2v2.500h-2zM19 5.500h2v3h-2z"/>'
CAS='<path d="M3 5h4v3h3V5h4v3h4V5h4v3h3V5h4v9l-2 2v13h-8v-7a3 3 0 0 0-6 0v7H5V16l-2-2z"/>'
IX=sub(IX,CAS,GATE,0);IX=sub(IX,'<path d="M4 6h5v3h4V6h6v3h4V6h5v9l-3 2v11h-6v-6a3 3 0 0 0-6 0v6H7V17l-3-2z"/>',BELL)
IX=re.sub(r"(const NI=\{캐릭터:)'[^']*'",lambda m:m[1]+"'"+GAT+"'",IX,count=1);IX=re.sub(r"(문파:)'<path d=\"M5 3h22v13c0 7[^']*'",lambda m:m[1]+"'"+SOT+"'",IX,count=1)
IX=sub(IX,'<path d="M13 3h6v8h8v6h-8v12h-6V17H5v-6h8z"/>','<path d="M6 12h20c0 8-4 13-10 13S6 20 6 12zM10 27h12v2H10zM11 2c2 3-2 4 0 8h2c-2-4 2-5 0-8zM18 2c2 3-2 4 0 8h2c-2-4 2-5 0-8z"/>')
IX=sub(IX,'<path d="M5 3h22v13','<path d="M5 3h22v13') if '<path d="M5 3h22v13' in IX else IX
# 작은 그림: 성탑 → 누각, 보석 → 여우구슬, 금화 → 엽전, 궤짝 → 보따리, 물약 → 탕약
IX=sub(IX,'<path d="M3 23V10H1V5h3v2h2V5h3v2h2V5h3v2h2V5h3v5h-2v13z" fill="#7a746a" stroke="#0b0c0e"/><path d="M8 23v-6a2 2 0 0 1 4 0v6z" fill="#0c0806"/>','<path d="M2 23v-8h16v8z" fill="#8a8272" stroke="#0b0c0e"/><path d="M8 23v-4a2 2 0 0 1 4 0v4z" fill="#f2c069"/><path d="M5 15v-4h10v4z" fill="#a8371f"/><path d="M0 11.500c2.500-.5 4-2 5-4.500h10c1 2.500 2.500 4 5 4.500l-1 1H1z" fill="#39424a" stroke="#0b0c0e" stroke-width=".7"/>')
BEAD='<circle cx="12" cy="12" r="10" fill="#1d6a5c"/><circle cx="12" cy="12" r="8.800" fill="#46b8a4"/><circle cx="8.800" cy="8.500" r="2.600" fill="#eafff6"/>'
IX=sub(IX,'<path d="M6 3h12l5 7-11 12L1 10z" fill="#5fd8f5"/><path d="M6 3l6 7 6-7M1 10h22M12 10v12" fill="none" stroke="#d9f8ff" stroke-width="1.4"/>',BEAD);IX=sub(IX,'<path d="M6 3h12l5 7-11 12L1 10z" fill="#5fd8f5"/>',BEAD,0)
IX=re.sub(r'<path d="M8 14\.5V9l2 1\.8L12 7l2 3\.8L16 9v5\.5z" fill="[^"]*"/>','<path d="M9 8.500h6v6H9z" fill="#3a2410"/>',IX)
IX=sub(IX,'<path d="M4 13c0-5 3-7 7-7h10c4 0 7 2 7 7v13H4z" fill="#6b3f1c"/><path d="M4 14h24v3H4zM14 13h4v7h-4z" fill="#d9a441"/>','<path d="M4 20c0-6 5-9 12-9s12 3 12 9c0 5-3 9-6 9H10c-3 0-6-4-6-9z" fill="#a8371f"/><path d="M16 12C11 2 6 5 7 9c1 2 5 3 9 3zM16 12c5-10 10-7 9-3-1 2-5 3-9 3z" fill="#d39a35"/>')
IX=sub(IX,'<path d="M13 3h6v7l6 9c3 6-1 10-5 10h-8c-4 0-8-4-5-10l6-9z" fill="#cfd6de" opacity=".35"/><path d="M9 18h14l2 3c1 4-1 7-5 7h-8c-4 0-6-3-5-7z"','<path d="M4 13h24c0 9-4 15-12 15S4 22 4 13z" fill="#dfe6da"/><path d="M6 13h20c-2 4-18 4-20 0z"')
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
  · 글꼴: 갈무리(Galmuri), 연성체(로고) (SIL OFL 1.1), 쓰는 글자만 추림
  · 그림·무늬·요괴: 직접 만듦 (tools/art) -->''',IX,flags=re.S)
# 망가진 저장이 있어도 켜지게: 숫자 자리에 숫자가 아니거나 비어 있는 칸은 새 값으로 (바탕에도 있는 오류)
IX=sub(IX,"if(o&&o.v===1){Object.assign(I,o)","if(o&&o.v===1){{const f=fresh();for(const k in f)if(k in o&&(typeof f[k]==='number'&&!Number.isFinite(o[k])||f[k]&&typeof f[k]==='object'&&(!o[k]||typeof o[k]!=='object'||Array.isArray(f[k])!==Array.isArray(o[k]))))delete o[k];for(const k of['s','max'])if(k in o)o[k]=Math.max(1,Math.floor(+o[k]||1));if('lv' in o)o.lv=Math.max(1,Math.floor(+o.lv||1))}Object.assign(I,o)")
# 강화하는 동안 다른 창이 뜨면 결과가 사라지던 오류 (바탕에도 있는 오류)
i=IX.index("  add(`강화하기<small>비용");j=IX.index('\n',i);IX=IX[:i]+IX[i:j].replace("$('env')","(D.querySelector('#env')||{})").replace("D.querySelector('.stg').replaceWith(u)","D.querySelector('.stg')?.replaceWith(u)")+IX[j:]
# 도트 화면: 늘 2D로 그리고, 낮은 해상도로 그려 또렷하게 키워요
IX=sub(IX,"if(GFX.pref==='lite')GFX.why='pref'","if(1)GFX.why='pref'")
IX=sub(IX,"D=Math.min(devicePixelRatio||1,1.5),c=LT.c,g=LT.g","D=GFX.pref==='lite'?.4:.5,c=LT.c,g=LT.g")
IX=sub(IX,"LT.f++;camera.updateMatrixWorld();","g.imageSmoothingEnabled=false;LT.f++;camera.updateMatrixWorld();")
IX=sub(IX,"position:fixed;left:0;top:0;pointer-events:none';cv.after(c)","position:fixed;left:0;top:0;pointer-events:none;image-rendering:pixelated';cv.after(c)")
IX=sub(IX,"o.L==='hi'||a.sc>=1.4?t.im:t.sm","t.im")
IX=sub(IX,"const kd=e=>e.kind==='ally'?(e.cls==='k'?'k':e.cls):e.hu?'foe'","const kd=e=>e.kind==='ally'?(e.mid?'a'+e.mid:e.cls):e.hu?(e.of?'foeo':e.cls==='a'?'foea':e.cls==='m'?'foem':'foek')")
IX=sub(IX,"if(h<4||X<-h||X>W+h)continue;g.globalAlpha=a.al;","if(h<4||X<-h||X>W+h)continue;{const c0=i?i.naturalWidth/9:80,z=h/c0;a.h=z>.72&&z<1.38?c0:Math.round(h)}g.globalAlpha=a.al;")
IX=sub(IX,"else g.drawImage(i,a.f*cs,a.d*cs,cs,cs,X-h/2,Y-h*LT.ay,h,h)","else g.drawImage(i,a.f*cs,a.d*cs,cs,cs,Math.round(X-a.h/2),Math.round(Y-a.h*LT.ay),a.h,a.h)")
IX=sub(IX,"['','선명하게','자동 조절']","['','고운 도트','기본']");IX=sub(IX,"['lite','간단 그림','오래된 폰']","['lite','굵은 도트','오래된 폰']")
# 결계전 깃대 → 솟대(나무새)
IX=sub(IX,'k.position.y=5.65;',"k.position.y=5.78;k.scale.set(2.3,.95,.95);k.material.color.set(0x7a5230);k.material.metalness=0;k.material.roughness=.9;{const q=(G,x,y,sx,sy,sz)=>{const m=new THREE.Mesh(G,k.material);m.position.set(x,y,0);m.scale.set(sx,sy,sz);k.add(m)};const S0=new THREE.SphereGeometry(.1,9,7);q(S0,.13,.17,.42,1.5,.9);q(S0,.17,.31,.62,.95,1);q(new THREE.ConeGeometry(.045,.16,6).rotateZ(-Math.PI/2),.27,.3,.6,1,1);q(new THREE.ConeGeometry(.09,.3,6).rotateZ(Math.PI/2),-.22,.03,.7,.6,1);q(new THREE.BoxGeometry(.5,.05,.05),0,-.19,1,1,1)}")
# 바탕에서도 나던 그림 못 찾음 오류(강철이는 따로 그려요)
IX=sub(IX,"a.sz=5;a.itr=a.it0=2;enTex(a.en);","a.sz=5;a.itr=a.it0=2;a.en!=='dragon'&&enTex(a.en);")
# 영어·일본어·중국어 첫 화면에 글자로 얹던 원래 게임 이름 (로고 그림이 대신해요)
IX,n=re.subn(r"content:'(?:血盟主|BLOODLORD)'","content:none",IX);assert n==2,n
IX=re.sub(r'BLOODLORD\w*(?:\.zip)?','그믐방울',IX)
open(OUT+'index.html','w',encoding='utf8').write(IX);open(OUT+'story.html','w',encoding='utf8').write(ST)
print(len(IX),len(ST),{l:len(TR[l]) for l in LN})
