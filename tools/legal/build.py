# 개인정보처리방침, 이용약관, 고객지원 만들기 (python3 tools/legal/build.py · opencc 필요)
# 출처: 대표님 공통 약관 도구에서 복사해 고침. 변호사 검토를 받은 글이 아니에요.
import os,re,opencc
from text import T
R=os.path.dirname(os.path.abspath(__file__))+'/../../'
OP='락스타개러지';MAIL='<a href="mailto:ssmjywyj@gmail.com">ssmjywyj@gmail.com</a>';EFF='2027-01-15'
LN={'ko':'한국어','en':'English','ja':'日本語','zh-Hans':'简体中文','zh-Hant':'繁體中文'}
cc=opencc.OpenCC('s2twp')
def conv(o):
    if isinstance(o,str):
        s=cc.convert(o)
        for a,b in [('個人資訊','個人資料'),('隱私政策','隱私權政策'),('使用條款','服務條款'),('應用商店','應用程式商店'),('監護人','法定代理人'),('賬號','帳號'),('購買專案','購買項目'),('為物件','為對象'),('無響應','無回應'),('訪問日誌','存取紀錄'),('記錄','紀錄'),('臺灣','台灣'),('郵箱','電子郵件'),('丟失','遺失')]: s=s.replace(a,b)
        return s
    if isinstance(o,dict): return {k:conv(v) for k,v in o.items()}
    return type(o)(conv(v) for v in o)
T['zh-Hant']=conv(T['zh-Hans'])
CSS='body{margin:0;background:#1a0d0a;color:#eee3d0;font:16px/1.75 system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR","Hiragino Sans","PingFang TC","Microsoft YaHei",sans-serif}html[lang=ko] main{word-break:keep-all}main{max-width:680px;margin:auto;padding:22px 20px 70px;border-top:4px double #dba84a}h1{font-size:24px;line-height:1.35;color:#f6dc94}h2{font-size:18px;margin:28px 0 4px;color:#e0b45c;border-left:4px solid #2f7a62;padding-left:9px}h3{font-size:16px;margin:14px 0 0}p{margin:6px 0}a{color:#8fd8b8}nav{display:flex;flex-wrap:wrap;gap:6px 16px}nav a{padding:8px 0}nav.l{border-bottom:1px solid #5a3a2a;padding-bottom:8px;margin-bottom:8px}a[aria-current]{color:#f6dc94;font-weight:700;text-decoration:none}table{width:100%;border-collapse:collapse;font-size:14.5px;margin:10px 0}td,th{border:1px solid #5a3a2a;padding:8px 9px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#2a1610}section[hidden]{display:none}'
JS='(()=>{const L=["ko","en","ja","zh-Hans","zh-Hant"],q=new URLSearchParams(location.search).get("lang")||location.hash.slice(1),n=(navigator.language||"").toLowerCase();let c=L.find(l=>l===q)||(q==="zh"?"zh-Hans":"")||(/^zh/.test(n)?(/tw|hk|mo|hant/.test(n)?"zh-Hant":"zh-Hans"):L.find(l=>n.startsWith(l)))||"en";const s=l=>{c=l;document.documentElement.lang=l;for(const e of document.querySelectorAll("section[data-l]"))e.hidden=e.dataset.l!==l;for(const a of document.querySelectorAll("nav.l a"))a.hash==="#"+l?a.setAttribute("aria-current","true"):a.removeAttribute("aria-current");document.title=document.querySelector("section[data-l=\\""+l+"\\"] h1").textContent};s(c);addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(L.includes(h)){s(h);scrollTo(0,0)}})})()'
tab=lambda h,r:'<table><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</table>'
p=lambda s:f'<p>{s}</p>' if s else ''
K=('privacy','terms','support')
def page(kind):
    out=[]
    for l in LN:
        d=T[l];P=d['p'];X=d['x'];n=d['name']
        b=['<nav>'+''.join(f'<a href="{f}.html#{l}"'+(' aria-current="page"' if f==kind else '')+f'>{t}</a>' for f,t in zip(K,d['nav']))+'</nav>',f'<h1>{n} {d["nav"][K.index(kind)]}</h1>'+('' if kind=='support' else p(f'{d["eff"]}: {EFF}'))]
        if kind=='privacy':
            S=[p(P['sum']),tab(P['th'],P['rows']),p(P['none'])+p(P['web']),p(P['ad']),p(P['iap']),p(P['keep']),p(P['kid']),p(P['right']),p(P['safe']),''.join(f'<h3>{a}</h3>'+p(c) for a,c in P['reg'])+p(P['other']),p(P['contact']),p(P['chg'])]
            assert len(S)==len(P['h']);b+=[f'<h2>{h}</h2>{s}' for h,s in zip(P['h'],S)]
        elif kind=='support':
            z=d['sup'];b+=[f'<h2>{q}</h2>'+p({'*save':X['save'],'*del':d['dele']}.get(a,a)) for q,a in z['q'][:3]]+[f'<h2>{d["t"][-1][0]}</h2>'+p(z['m']+': {MAIL}')+p(z['note'])]
        else: b+=[f'<h2>{i}. {h}</h2>'+p(X[s[1:]] if s[0]=='*' else s) for i,(h,s) in enumerate(d['t'],1)]
        out.append(f'<section data-l="{l}" lang="{l}">'+''.join(b).replace('{N}',n).replace('{OP}',OP).replace('{MAIL}',MAIL)+'</section>')
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T["ko"]["name"]}</title><style>{CSS}</style></head><body><main><nav class="l">'+''.join(f'<a href="#{l}" lang="{l}">{t}</a>' for l,t in LN.items())+'</nav>'+'\n'.join(out)+f'</main><script>{JS}</script></body></html>\n'
for k in K:
    h=page(k);assert not re.search(r'\{[A-Z]+\}|<p>\*',h);open(R+k+'.html','w',encoding='utf8').write(h);print(k,len(h))
