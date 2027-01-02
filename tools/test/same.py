# 바탕과 숫자·코드가 같은지: 글자와 색을 빼고 남는 코드를 줄마다 견줘요
import re,subprocess,sys
R=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../../'
a=subprocess.check_output(['git','-C',R,'show','7283e24:index.html']).decode();b=open(R+'index.html').read()
def norm(t):
    t=re.sub(r'(<style>).*?(</style>)','',t,flags=re.S);t=re.sub(r'<!--.*?-->','',t,flags=re.S);t=re.sub(r'(?m)^\s*//.*$','',t);t=re.sub(r'/\*.*?\*/','',t)
    t=re.sub(r'#[0-9a-fA-F]{6}','#C',t);t=re.sub(r'[가-힣]+','ㅎ',t);t=t.replace('castle_','S_').replace('samguk_','S_');t=re.sub(r'ㅎ([ ·,]*ㅎ)*','ㅎ',t)
    return [l for l in t.split('\n') if l.strip()]
A,B=norm(a),norm(b);print('줄 수',len(A),len(B));import difflib
n=0
for o in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if o[0]=='equal': continue
    for x,y in zip(A[o[1]:o[2]]+['']*9,B[o[3]:o[4]]+['']*9):
        if not x and not y: break
        m=difflib.SequenceMatcher(None,x,y,autojunk=False) if len(x)<9000 and len(y)<9000 else None
        d=[(x[i1:i2][:90],y[j1:j2][:90]) for t,i1,i2,j1,j2 in m.get_opcodes() if t!='equal'][:6] if m else '긴 줄'
        n+=1;print('-',x[:50].replace('\n',' '),'…',d)
print('다른 줄',n)
