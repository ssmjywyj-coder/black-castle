# 바탕과 그믐방울의 코드에서 글·색·그림을 뺀 숫자와 논리가 같은지 견줘요: python3 compare.py 바탕index.html 새index.html
import re,sys,difflib
def norm(f):
    s=open(f,encoding='utf8').read();i=s.index('<script type="module">');s=s[i:];s=re.sub(r'^\s*//.*$','',s,flags=re.M);s=re.sub(r'#[0-9a-fA-F]{3,8}\b|0x[0-9a-fA-F]{6}\b','C',s)
    s=re.sub(r'[가-힣]+(?:[ ,.!?·“”]*[가-힣]+)*','K',s);s=re.sub(r'K(?:[ ,.!?·“”\']*K)*','K',s);return re.findall(r'[A-Za-z_$][\w$]*|\d*\.?\d+(?:e\d+)?|[^\s\w]',s)
a,b=norm(sys.argv[1]),norm(sys.argv[2]);print('토막 수',len(a),len(b));n=0
L=lambda t:[' '.join(t[i:i+1]) for i in range(len(t))]
# 줄 단위로 먼저 줄여요
def lines(f):
    s=open(f,encoding='utf8').read();return s[s.index('<script type="module">'):].split('\n')
A,B=lines(sys.argv[1]),lines(sys.argv[2])
def nl(l):
    l=re.sub(r'^\s*//.*','',l);l=re.sub(r'#[0-9a-fA-F]{3,8}\b|0x[0-9a-fA-F]{1,6}\b','C',l);l=re.sub(r'(?:style|d|fill|stroke|stroke-width|opacity)=\\?"[^"]*"','',l);l=re.sub(r'[가-힣]+','K',l);l=re.sub(r'K(?:[ ,.!?·“”‘’]*K)*','K',l);return re.sub(r'<(?:path|circle|svg)[^>]*>','',l)
for op,i,j,k,m in difflib.SequenceMatcher(None,[nl(x) for x in A],[nl(x) for x in B],autojunk=False).get_opcodes():
    if op=='equal':continue
    x,y=nl('\n'.join(A[i:j])),nl('\n'.join(B[k:m]));p=re.findall(r'[A-Za-z_$][\w$]*|\d*\.?\d+(?:e\d+)?|[^\s\w]',x);q=re.findall(r'[A-Za-z_$][\w$]*|\d*\.?\d+(?:e\d+)?|[^\s\w]',y)
    for o,a1,a2,b1,b2 in difflib.SequenceMatcher(None,p,q,autojunk=False).get_opcodes():
        if o!='equal':n+=1;print(f'{i+1}줄',' '.join(p[a1:a2])[:150],'→',' '.join(q[b1:b2])[:150])
print('다른 곳',n)
