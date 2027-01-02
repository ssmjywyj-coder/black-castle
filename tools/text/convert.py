# -*- coding: utf-8 -*-
import re,json,os,subprocess,sys
from words import SUB,TERM,LIST,EXACT
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../';BASE='7283e2450a1424fe820ccff33346884bc5deb606'
git=lambda p:subprocess.check_output(['git','-C',R,'show',BASE+':'+p]).decode()
def fin(c):
    o=ord(c)-0xAC00
    return None if not 0<=o<11172 else o%28
PAIR=[('이에요','예요'),('이었','였'),('이라','라'),('이면','면'),('이죠','죠'),('으로','로'),('을','를'),('은','는'),('과','와'),('이','가')]
JT=[(a,b) for a,b in PAIR]
def josa(new,tail,old):
    f=fin(new[-1]);fo=fin(old[-1])
    if f is None or fo is None: return tail
    for a,b in JT:
        for w in(a,b):
            if tail.startswith(w):
                nx=tail[len(w):len(w)+1]
                # 조사 뒤에 다른 한글이 붙으면(가지, 이야기…) 건드리지 않아요
                if nx and '가'<=nx<='힣' and w not in('이에요','예요','이었','였','이라','라','이면','면','이죠','죠','으로','로') and not(nx in '도만의'and len(w)==1 and w!='이' and w!='가'): continue
                if w in('로','으로') and nx and '가'<=nx<='힣' and nx not in '도만부서는': continue
                has=(w==a)
                if (fo>0)!=has and not(w in('로','으로') and fo==8): continue
                if a=='으로': t=b if f in(0,8) else a
                else: t=a if f>0 else b
                return t+tail[len(w):]
    return tail
def rep(t,old,new):
    if old==new or old not in t: return t
    o=[];i=0
    while True:
        j=t.find(old,i)
        if j<0: o.append(t[i:]);break
        o.append(t[i:j]);o.append(new);tail=t[j+len(old):]
        if '가'<=new[-1]<='힣' and '가'<=old[-1]<='힣':
            t2=josa(new,tail[:8],old);
            tail=t2+tail[8:]
        t=''.join(o)+tail;i=len(''.join(o));o=[t[:i]]
    return ''.join(o)
def ko(t):
    for a,b in EXACT.items(): t=t.replace('"'+a+'"','"'+b[0]+'"').replace("'"+a+"'","'"+b[0]+"'")
    for a,b in LIST.items(): t=t.replace("'"+a+"'","'"+b[0]+"'")
    t=t.replace('얼마나','얼마~나')
    for r in SUB: t=rep(t,r[0],r[1])
    for r in TERM: t=rep(t,r[0],r[1])
    return t.replace('얼마~나','얼마나')
TR={}
for r in SUB:
    if len(r)>4: TR[ko(r[0])]=r[2:5]
for k,v in LIST.items(): TR.setdefault(v[0],v[1:])
def subs(v,L):
    for q in L:
        if isinstance(q,tuple): v=v.replace(*q)
    return v
def trans(k,vals):
    """바탕 열쇠말 k 와 번역 셋 → 새 번역 셋"""
    nk=ko(k)
    if nk in TR: return nk,list(TR[nk])
    if k in LIST: return LIST[k][0],list(LIST[k][1:])
    v=list(vals);t=k
    for r in SUB:
        if r[0] in t:
            if len(r)>4 and r[0]!=r[1]:
                o=OLD.get(r[0])
                if o: v=[a.replace(x,y) if x and x!=y else a for a,x,y in zip(v,o,r[2:5])]
            t=rep(t,r[0],r[1])
    for r in TERM:
        if r[0] in t: v=[subs(a,L) for a,L in zip(v,r[2:5])];t=rep(t,r[0],r[1])
    return nk,v
OLD={}
def load(): 
    L={n:json.loads(git(f'assets/i18n/{n}.json')) for n in('en','ja','zh')}
    for k in L['en']: OLD[k]=[L[n].get(k,'') for n in('en','ja','zh')]
    return L
import unicodedata
FIX={'en':[(r'\bClan\b','Host'),(r'\bclan\b','host'),(r'(?i)health potion x#','Wound salve x#'),(r'(?i)healing potions','Wound salves'),(r'(?i)mana potions?','Clarity pills'),(r'Gear (box|chest)','Supply chest'),(r'gear (box|chest)','supply chest'),(r'Skill manual','War manual'),(r'[Ee]nhance scroll','Forging scroll'),(r'Guard charm','Warding talisman'),(r'Luck charm','Fortune talisman'),(r'\bCharms','Talismans'),(r'\bcharms','talismans'),(r'\bcharm','talisman'),(r'\bCharm\b','Talisman'),(r'Royal vault','Imperial vault'),(r'[Tt]he Red Dragon','Lü Bu'),(r'Red Dragon','Lü Bu'),(r'\b([Aa]) (?=[aeioAEIO]f?[a-z])',r'\1n '),(r'\b([Aa])n (uni|one)',r'\1 \2'),(r'switch generaling','switching generals'),(r'Torncloak|TornCloak','TornCloak'),(r'Capital siege','Luoyang siege'),(r'forge success','forging success'),(r'Forge failed','Forging failed'),(r'First forge success','First forging success')],
 'ja':[('技術書','兵法書'),('保護の護符|守りの護符|保護のお守り|保護札','護身符'),('首領','敵将'),('赤い竜','呂布'),('王の金庫','皇帝の金庫'),('新しい新入り','新しい新兵'),('盟主、見ました','主公、見ました'),('騎士','盾兵')],
 'zh':[('恢复药水','金疮药'),('法力药水','清心丸'),('保护符','护身符'),('幸运护符','吉祥符'),('形态','武将'),('王之宝库','皇帝宝库'),('卷轴','秘笈'),('强化','锻造'),('屠吕布讨伐','讨伐吕布'),('盟主，','主公，'),('骑士','盾兵')]}
def fix(v): return [__import__('functools').reduce(lambda a,q:re.sub(q[0],q[1],a),FIX[n],x) for n,x in zip(('en','ja','zh'),v)]
def i18n(extra):
    L=load();out={n:{} for n in L};chg=[]
    for k,v in OLD.items():
        if k in EXACT:
            for n,a in zip(('en','ja','zh'),EXACT[k][1:]): out[n][EXACT[k][0]]=a
            if ko(k)==k or k=='왕의 성': continue
        nk,nv=trans(k,v)
        nv=fix(nv)
        if nk!=k or nv!=v: chg.append((k,nk,nv))
        for n,a in zip(('en','ja','zh'),nv): out[n][nk]=a
    for k,v in extra.items():
        for n,a in zip(('en','ja','zh'),v): out[n][k]=a
    return out,chg
if __name__=='__main__':
    o,c=i18n({})
    open('/tmp/chg.txt','w').write('\n'.join(f'{b} | {" | ".join(v)}' for a,b,v in c));print(len(c),sum(len(x[1]) for x in c))
