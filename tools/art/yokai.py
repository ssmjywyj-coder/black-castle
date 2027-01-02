# 옛이야기 요괴 그리기. 관절 자리(rig/poses.json)는 바탕 게임의 동작 코드와 맞추고, 모양은 모두 새로 그려요.
from people import *
import json
POS=json.load(open('rig/poses.json'))
def pts(b):return[(b[1][i],b[1][i+1]) for i in range(0,len(b[1]),2)]
def claws(c,x,y,a,s,col='#efe6d0',n=3,L=3):
    for i in range(n):
        t=a+(i-(n-1)/2)*.42;ink(c,poly([(x+math.cos(t+1.57)*s*.16,y+math.sin(t+1.57)*s*.16),(x-math.cos(t+1.57)*s*.16,y-math.sin(t+1.57)*s*.16),(x+math.cos(t)*s*.75,y+math.sin(t)*s*.75)]),col,L*.7,.2,.3)
def eye(c,x,y,r,col='#f2c637',ang=0,mad=1):
    c.drawCircle(x,y,r*1.25,P(INK));c.drawCircle(x,y,r,P(col));c.drawCircle(x+r*.2,y,r*.42,P(INK));c.drawCircle(x-r*.1,y-r*.35,r*.2,P('#ffffff'))
    if mad:brush(c,[(x-r*1.7,y-r*(1.5+ang)),(x,y-r*1.25),(x+r*1.6,y-r*(1.2-ang))],r*.75,r*.15)
def teeth(c,x0,y0,x1,y1,n,h,up=1,col='#f4ecd6'):
    for i in range(n):
        a,b=i/n,(i+1)/n;ink(c,poly([(x0+(x1-x0)*a,y0+(y1-y0)*a),(x0+(x1-x0)*b,y0+(y1-y0)*b),(x0+(x1-x0)*(a+b)/2,y0+(y1-y0)*(a+b)/2+h*up)]),col,1.6,0,.2)
# ---- 머리: 원점은 머리 중심, 오른쪽(+x)을 봐요. r = 반지름 크기
def h_boar(c,r,k,g):
    ink(c,blob([(-r,-r*.5),(-r*.2,-r*.9),(r*.7,-r*.45),(r*1.35,-r*.1),(r*1.4,r*.45),(r*.7,r*.75),(-r*.3,r*.9),(-r,r*.5)]),k,3.5,tex=fur(dk(k,.5),60,16,.3))
    ink(c,circ(r*1.32,r*.18,r*.24,r*.34),'#d99a86',3);[c.drawCircle(r*1.36,r*(.18+d),r*.07,P(INK)) for d in(-.13,.13)]
    for d in(0,1):brush(c,[(r*(.75+d*.28),r*.55),(r*(1.0+d*.3),r*.5),(r*(1.1+d*.3),r*.02)],r*.17,r*.04);brush(c,[(r*(.75+d*.28),r*.54),(r*(1.0+d*.3),r*.48),(r*(1.1+d*.3),r*.06)],r*.11,r*.03,'#f6ecd2')
    ink(c,blob([(-r*.55,-r*.6),(-r*.75,-r*1.3),(-r*.1,-r*.8)]),dk(k,.2),3);eye(c,r*.42,-r*.2,r*.13,g.get('eye','#ffdf5a'),.3)
def h_dog(c,r,k,g):
    """여우·개·곰. snout 길이, ear 모양"""
    s=g.get('snout',1);e=g.get('ear',1)
    for d in(-.25,.2):ink(c,poly([(-r*.5+d*r,-r*.45),(-r*.42+d*r*1.3,-r*(1.0+.55*e)),(r*.12+d*r,-r*.62)]) if e>.4 else circ(-r*.3+d*r*2,-r*.8,r*.3),k if d>0 else dk(k,.25),3)
    op=g.get('open',.3)
    ink(c,blob([(r*.2,r*.3),(r*(.9+.3*s),r*(.35+op)),(r*.8,r*(.62+op)),(0,r*.85)]),dk(k,.15),3);c.drawPath(blob([(r*.25,r*.25),(r*(1+.3*s),r*.3),(r*(.85+.25*s),r*(.42+op)),(r*.3,r*.5)]),P('#7c1f18'))
    ink(c,blob([(-r,-r*.2),(-r*.5,-r*.85),(r*.25,-r*.72),(r*.75,-r*.25),(r*(1+.45*s),0),(r*(1+.42*s),r*.3),(r*.6,r*.42),(-r*.1,r*.8),(-r*.8,r*.7)]),k,3.5,tex=fur(dk(k,.45) if k<'#c' else '#8a8272',50,14,2.9))
    c.drawPath(blob([(r*.35,r*.02),(r*(1+.38*s),r*.05),(r*(1+.35*s),r*.26),(r*.5,r*.36),(0,r*.55)]),P(g.get('muz',lt(k,.55)),.75));ink(c,circ(r*(1+.42*s),r*.06,r*.15,r*.12),INK,1,0,.5);teeth(c,r*.5,r*.36,r*(.95+.4*s),r*.3,4,r*.2)
    eye(c,r*.3,-r*.18,r*.14,g.get('eye','#f6b53a'),.4)
    if g.get('mark'):flame(c,-r*.05,-r*.45,r*.14,('#a8371f','#e0662c','#ffd27a'))
def h_rat(c,r,k,g):
    for d in(-.35,.15):ink(c,circ(-r*.3+d*r,-r*.75,r*.42),dk(k,.1),3);c.drawCircle(-r*.3+d*r,-r*.72,r*.24,P('#d79a8c'))
    ink(c,blob([(-r,-r*.1),(-r*.3,-r*.75),(r*.5,-r*.4),(r*1.55,r*.12),(r*1.45,r*.36),(r*.5,r*.55),(-r*.5,r*.75)]),k,3.5,tex=fur(dk(k,.5),50,12,2.9));ink(c,circ(r*1.52,r*.18,r*.15),'#e09a8e',2.5);ink(c,poly([(r*1.05,r*.42),(r*1.3,r*.38),(r*1.22,r*.8),(r*1.1,r*.8)]),'#f6ecd2',2)
    eye(c,r*.45,-r*.08,r*.15,'#e8392a',.2);[line(c,[(r*1.2,r*.25),(r*1.3+i*4,r*(.0+i*.35)),(r*.95+i*8,r*(-.25+i*.55))],1.5) for i in range(3)]
def h_toad(c,r,k,g):
    ink(c,blob([(-r,-r*.2),(-r*.3,-r*.8),(r*.5,-r*.75),(r*1.25,-r*.1),(r*1.2,r*.4),(r*.3,r*.9),(-r*.8,r*.7)]),k,3.5,tex=spots(dk(k,.45),26,r*.12));c.drawPath(blob([(r*.05,r*.15),(r*1.2,r*.0),(r*1.1,r*.45),(r*.2,r*.62)]),P('#8c2a22'));brush(c,[(-r*.1,r*.1),(r*.6,r*.16),(r*1.24,-r*.04)],5,2);brush(c,[(r*.5,r*.35),(r*1.1,r*.3),(r*1.5,r*.7),(r*1.3,r*1.1)],r*.2,r*.08,'#d8655a')
    for d in(-.1,.5):ink(c,circ(r*d,-r*.78,r*.3),k,3);eye(c,r*d+r*.05,-r*.8,r*.18,'#f4cf3e',0,0)
def h_turtle(c,r,k,g):
    ink(c,limb([(-r*1.1,r*.3),(-r*.3,0),(r*.4,-r*.1)],[r*.55,r*.6,r*.55]),k,3.5,tex=scales(dk(k,.5),r*.28));ink(c,blob([(-r*.3,-r*.5),(r*.4,-r*.65),(r*1.15,-r*.1),(r*1.2,r*.3),(r*.4,r*.5),(-r*.3,r*.4)]),lt(k,.12),3.5);brush(c,[(r*.2,r*.24),(r*.8,r*.16),(r*1.2,r*.28)],4,1);eye(c,r*.5,-r*.2,r*.14,'#9ff0df',.3);ink(c,poly([(r*.1,-r*.55),(r*.25,-r*1.0),(r*.45,-r*.6)]),GLD,2.5)
def h_dragon(c,r,k,g):
    """이무기·강철이: 사슴뿔 대신 짧은 혹뿔, 긴 수염"""
    m=g.get('mane',RED)
    for i in range(6):brush(c,[(-r*.3,-r*.5+i*r*.2),(-r*1.1,-r*.8+i*r*.3),(-r*(1.7+.2*(i%2)),-r*.7+i*r*.42)],r*.3,r*.03,m)
    op=g.get('open',.5)
    ink(c,blob([(-r*.1,r*.35),(r*.9,r*(.3+op)),(r*1.35,r*(.3+op)),(r*1.2,r*(.55+op)),(r*.2,r*.95),(-r*.5,r*.7)]),dk(k,.1),3.5);c.drawPath(blob([(r*.1,r*.2),(r*1.4,r*.15),(r*1.25,r*(.28+op)),(r*.3,r*.6)]),P('#8a2018'));brush(c,[(r*.3,r*.45),(r*.9,r*.35),(r*1.55,r*.42)],r*.16,r*.04,'#e0705c')
    ink(c,blob([(-r*.85,0),(-r*.6,-r*.65),(r*.05,-r*.78),(r*.6,-r*.45),(r*1.3,-r*.38),(r*1.62,-r*.1),(r*1.5,r*.2),(r*.7,r*.22),(-r*.1,r*.5),(-r*.7,r*.5)]),k,3.5,tex=scales(dk(k,.5),r*.26))
    ink(c,circ(r*1.42,-r*.2,r*.2,r*.15),lt(k,.2),2.5);c.drawCircle(r*1.5,-r*.18,r*.06,P(INK));teeth(c,r*.55,r*.2,r*1.5,r*.18,6,r*.24);teeth(c,r*.5,r*(.42+op*.7),r*1.2,r*(.4+op),4,r*.18,-1)
    for d in(-.1,.3) if g.get('horn',1) else():brush(c,[(-r*.3+d*r,-r*.6),(-r*.55+d*r,-r*1.15),(-r*.95+d*r,-r*1.4)],r*.26,r*.05);brush(c,[(-r*.3+d*r,-r*.62),(-r*.55+d*r,-r*1.12),(-r*.9+d*r,-r*1.34)],r*.17,r*.03,g.get('hornc','#e5cf9a'))
    eye(c,r*.35,-r*.3,r*.16,g.get('eye','#ffe05a'),.4)
    for d in(0,1):line(c,[(r*1.4,-r*.05),(r*1.95,-r*.5+d*r*.9),(r*1.6,-r*1.0+d*r*2.1),(r*2.0,-r*1.2+d*r*2.9)],r*.07,m)
def h_dok(c,r,k,g):
    """도깨비 머리: 뿔(0,1,2), 외눈, 큰 입, 더벅머리. 우리 도깨비답게 익살스러워요"""
    hc=g.get('hairc','#2a1e1c')
    ink(c,blob([(-r*1.05,r*.3),(-r*1.25,-r*.4),(-r*.9,-r*1.0),(-r*.35,-r*1.35),(r*.4,-r*1.3),(r*1.0,-r*.85),(r*1.2,-r*.2),(r*1.0,r*.4),(0,r*.3)]),hc,3.2,tex=folds('#000000',12,.6,4,1.2))
    for i in range(9):a=-2.9+i*.33;brush(c,[(math.cos(a)*r*.9,math.sin(a)*r),(math.cos(a)*r*1.2,math.sin(a)*r*1.3),(math.cos(a+.2)*r*1.45,math.sin(a+.1)*r*1.55)],r*.22,r*.03,hc)
    for d in(-1,1):ink(c,poly([(d*r*.8,-r*.15),(d*r*1.35,-r*.3),(d*r*.88,r*.3)]),k,2.8)
    ink(c,blob([(-r*.85,-r*.35),(0,-r*.8),(r*.85,-r*.35),(r*.95,r*.35),(r*.45,r*.95),(-r*.45,r*.95),(-r*.95,r*.35)]),k,3.5,.35,.35)
    n=g.get('horn',1)
    for X in({1:[0],2:[-.42,.42],0:[]}[n]):ink(c,poly(spl([(X*r-r*.2,-r*.62),(X*r*1.1-r*.08,-r*1.15),(X*r*1.35+r*.05,-r*1.5)],5)+spl([(X*r*1.35+r*.05,-r*1.5),(X*r*1.1+r*.16,-r*1.05),(X*r+r*.2,-r*.62)],5)),g.get('hornc','#e8d6a8'),3,tex=lambda c,b:[line(c,[(b.left(),y),(b.right(),y-4)],2,'#8a6a3a',.6) for y in range(int(b.top()),int(b.bottom()),max(4,int(r*.16)))])
    if g.get('one'):eye(c,r*.05,-r*.15,r*.34,g.get('eye','#f8e7a6'),0,1)
    else:[eye(c,d*r*.38+r*.06,-r*.15,r*.19,g.get('eye','#f8e7a6'),-.3*d) for d in(-1,1)]
    ink(c,blob([(-r*.2,r*.05),(r*.1,-r*.02),(r*.35,r*.1),(r*.3,r*.32),(-r*.15,r*.32)]),dk(k,.12),2.6)
    ink(c,blob([(-r*.6,r*.42),(0,r*.5),(r*.66,r*.38),(r*.4,r*.78),(-r*.35,r*.78)]),'#6e1a14',2.8,0,0);teeth(c,-r*.45,r*.46,r*.55,r*.44,5,r*.14)
    for X in(-.42,.44):ink(c,poly([(X*r-r*.1,r*.7),(X*r+r*.1,r*.7),(X*r,r*.3)]),'#f6ecd2',2)
    if g.get('beard'):[brush(c,[(d*r*.2,r*.9),(d*r*.45,r*1.15),(d*r*.25,r*1.45)],r*.28,r*.04,hc) for d in(-1,0,1)]
    if g.get('hat'):c.save();c.scale(r/100,r/100);c.translate(0,-18);drawhat(c,g['hat'],g.get('hatc'),300/r,0,g.get);c.restore()
def h_skull(c,r,k,g):
    ink(c,blob([(-r*.8,-r*.3),(-r*.45,-r*.9),(r*.3,-r*.95),(r*.85,-r*.35),(r*.72,r*.25),(r*.4,r*.45),(r*.38,r*.95),(-r*.3,r*.95),(-r*.38,r*.45),(-r*.75,r*.25)]),k,3.5,.35,.35)
    for d in(-1,1):ink(c,circ(d*r*.36+r*.06,-r*.08,r*.24,r*.27),'#1a1418',2.5,0,0);glow(c,d*r*.36+r*.06,-r*.06,r*.3,g.get('eye','#58d6d0'),.95);c.drawCircle(d*r*.36+r*.06,-r*.06,r*.07,P('#ffffff'))
    c.drawPath(poly([(r*.06,r*.16),(-r*.06,r*.38),(r*.18,r*.38)]),P('#1a1418'));[line(c,[(-r*.28+i*r*.13,r*.56),(-r*.28+i*r*.13,r*.86)],2.2) for i in range(6)];line(c,[(-r*.32,r*.7),(r*.4,r*.7)],2.2)
    if g.get('hat'):c.save();c.scale(r/100,r/100);drawhat(c,g['hat'],g.get('hatc'),320/r,0,g.get);c.restore()
def h_ghost(c,r,k,g):
    """원귀: 긴 머리, 창백한 얼굴"""
    c.save();c.scale(r/100,r/100);head(c,0,0,100,dict(skin=k,hairc=g.get('hairc','#1b1a20'),long=g.get('long',1),hat=g.get('hat','none'),hatc=g.get('hatc'),fem=g.get('fem',1),frown=1,brow=-.8,eye=g.get('eye','#b02a20'),beard=g.get('beard'),beardc=g.get('beardc'),mask=g.get('mask'),mad=g.get('mad'),old=g.get('old'),closed=g.get('closed'),flap=g.get('flap'),plume=g.get('plume'),trim=g.get('trim'),grin=g.get('grin'),jjok=g.get('jjok'),browc=g.get('browc')),1,'q');c.restore()
def h_egg(c,r,k,g):
    ink(c,blob([(0,-r*1.1),(r*.7,-r*.6),(r*.85,r*.15),(r*.5,r*.9),(-r*.4,r*.9),(-r*.8,r*.15),(-r*.65,-r*.6)]),k,3.5,.35,.5);glow(c,r*.1,0,r*.6,'#b9c9bd',.5)
    c.save();c.scale(r/100,r/100);drawhat(c,g.get('hat','gat'),g.get('hatc'),320/r,0,g.get);c.restore()
def h_bird(c,r,k,g):
    """인면조: 사람 얼굴의 새"""
    h_ghost(c,r,g.get('face','#ead2b4'),dict(g,hat='gwan',long=0,hatc=g.get('hatc',GLD),eye='#3a2018'))
def h_crow(c,r,k,g):
    ink(c,blob([(-r,0),(-r*.4,-r*.75),(r*.5,-r*.6),(r*.8,0),(r*.3,r*.6),(-r*.7,r*.6)]),k,3.2,tex=fur('#000000',30,12,2.8));ink(c,poly(spl([(r*.55,-r*.35),(r*1.3,-r*.15),(r*1.85,r*.25)],6)+spl([(r*1.85,r*.25),(r*1.1,r*.3),(r*.6,r*.25)],6)),'#4a4450',3);eye(c,r*.3,-r*.15,r*.16,'#e8392a',.3)
def h_bug(c,r,k,g):
    ink(c,blob([(-r*.8,-r*.4),(0,-r*.85),(r*.8,-r*.3),(r*.9,r*.5),(r*.2,r),(-r*.7,r*.6)]),k,3.5);
    for d in(-.1,.5):ink(c,circ(r*d,-r*.25,r*.32,r*.4),g.get('eye','#b4302a'),2.8,.3,.6)
    for d in(0,1):line(c,[(r*.1+d*r*.3,-r*.75),(r*(.6+d*.4),-r*1.7),(r*(1.5+d*.4),-r*(1.9-d*.3))],3.4);ink(c,poly([(r*(.3+d*.3),r*.75),(r*(.6+d*.3),r*.65),(r*(.55+d*.15),r*1.25)]),dk(k,.3),2.4)
def h_worm(c,r,k,g):
    ink(c,circ(0,0,r,r*1.05),k,3.5);ink(c,circ(r*.25,0,r*.68,r*.78),'#5c1c22',3,.5,0)
    for i in range(12):a=i*math.pi/6;X,Y=r*.25+math.cos(a)*r*.66,math.sin(a)*r*.76;ink(c,poly([(X+math.sin(a)*r*.13,Y-math.cos(a)*r*.13),(X-math.sin(a)*r*.13,Y+math.cos(a)*r*.13),(r*.25+math.cos(a)*r*.3,math.sin(a)*r*.36)]),'#f4ead0',1.8,0,.2)
def h_bulga(c,r,k,g):
    """불가사리: 쇠를 먹는 짐승. 코끼리 코, 쇠못 털"""
    for i in range(7):a=-2.7+i*.3;ink(c,poly([(math.cos(a)*r*.7,math.sin(a)*r*.7),(math.cos(a+.2)*r*.7,math.sin(a+.2)*r*.7),(math.cos(a+.1)*r*1.4,math.sin(a+.1)*r*1.4)]),'#8d939a',2.4)
    ink(c,blob([(-r*.9,0),(-r*.5,-r*.8),(r*.4,-r*.8),(r*.9,-r*.2),(r*.8,r*.5),(0,r*.85),(-r*.8,r*.6)]),k,3.5,tex=scales(dk(k,.5),r*.3));ink(c,limb([(r*.7,0),(r*1.25,r*.35),(r*1.3,r*.95),(r*1.7,r*1.05)],[r*.3,r*.24,r*.18,r*.13]),k,3.2,tex=stripes('#000000',6,2.5,.4))
    for d in(0,.25):brush(c,[(r*(.55-d),r*.45),(r*(.95-d),r*.9),(r*(1.25-d),r*.75)],r*.2,r*.05);brush(c,[(r*(.55-d),r*.45),(r*(.95-d),r*.88),(r*(1.2-d),r*.76)],r*.13,r*.04,'#f6ecd2')
    eye(c,r*.3,-r*.2,r*.17,'#ffb52e',.4);ink(c,blob([(-r*.7,-r*.5),(-r*1.1,-r*.9),(-r*.2,-r*.75)]),dk(k,.2),3)
def h_shade(c,r,k,g):
    """그슨대: 어둠이 뭉친 얼굴"""
    glow(c,0,0,r*2.6,'#3a1c4a',.8);ink(c,blob([(0,-r*1.5),(r*.8,-r*.8),(r*.9,r*.3),(r*.4,r*1.0),(-r*.4,r*1.0),(-r*.9,r*.3),(-r*.8,-r*.8)]),k,3.5,.5,.15)
    for d in(-1,1):glow(c,d*r*.38,-r*.15,r*.42,'#ffcf6a',1);c.drawPath(blob([(d*r*.62,-r*.35),(d*r*.38,-r*.02),(d*r*.15,-r*.12)]),P('#fff4c8'))
    brush(c,[(-r*.4,r*.45),(0,r*.62),(r*.42,r*.42)],r*.14,r*.03,'#ffcf6a')
def h_fish(c,r,k,g):
    """번개가물치"""
    ink(c,blob([(-r*.9,0),(-r*.2,-r*.7),(r*.9,-r*.4),(r*1.4,0),(r*1.3,r*.25),(r*.5,r*.6),(-r*.6,r*.6)]),k,3.5,tex=spots(dk(k,.5),20,r*.16));c.drawPath(blob([(r*.4,r*.1),(r*1.38,-r*.02),(r*1.2,r*.3),(r*.6,r*.35)]),P('#7c1f18'));teeth(c,r*.55,r*.1,r*1.3,r*.02,6,r*.16);eye(c,r*.5,-r*.25,r*.16,'#c9f6ff',.2);[line(c,[(r*1.2,r*.2),(r*1.5,r*.6+d*r*.2),(r*(1.2+d*.4),r*1.1)],r*.07) for d in(0,1)]
def h_puppet(c,r,k,g):
    """꼭두각시"""
    ink(c,blob([(-r*.8,-r*.5),(0,-r*.95),(r*.8,-r*.5),(r*.75,r*.5),(0,r*.95),(-r*.75,r*.5)]),k,3.5,tex=folds(dk(k,.4),6,.4,2.4))
    for d in(-1,1):c.drawCircle(d*r*.36,-r*.1,r*.17,P(INK));c.drawCircle(d*r*.36+2,-r*.14,r*.06,P('#ffffff'));c.drawCircle(d*r*.5,r*.28,r*.15,P('#c8432c',.8));line(c,[(d*r*.3,r*.45),(d*r*.3,r*.85)],3)
    c.drawRect(skia.Rect.MakeXYWH(-r*.3,r*.45,r*.6,r*.14),P('#a82a1c'));c.save();c.scale(r/100,r/100);drawhat(c,g.get('hat','bun'),g.get('hatc',RED),320/r,0,g.get);c.restore()
HD={k[2:]:v for k,v in list(globals().items()) if k.startswith('h_')}
# ---- 마디 그리기
def shaggy(pt,rs,w=6):return limb(pt,rs,14,True,w)
def cloth(c,pt,r,k,L=3.4,tatter=1,tex=None):
    s=spl(pt,12);x0,y0=s[0];x1,y1=s[-1];dx,dy=x1-x0,y1-y0;l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l;A=[];B=[]
    for i,(x,y) in enumerate(s):
        u=i/(len(s)-1);w=r*(.45+.75*u);A.append((x+nx*w,y+ny*w));B.append((x-nx*w,y-ny*w))
    end=[]
    n=5 if tatter else 2
    for i in range(1,n):
        u=i/n;X=A[-1][0]+(B[-1][0]-A[-1][0])*u;Y=A[-1][1]+(B[-1][1]-A[-1][1])*u;e=(r*.35 if i%2 else -r*.15)*(1 if tatter else .2);end.append((X+dx/l*e,Y+dy/l*e))
    ink(c,poly(A+end+B[::-1]),k,L,tex=tex or folds('#000000',5,.45,3.4,math.atan2(dy,dx)))
def wing(c,pt,r,k,kind,L=3.4,f=1):
    s=pts2=pt
    a,b=pt[0],pt[-1];m=pt[len(pt)//2] if len(pt)>2 else ((a[0]+b[0])/2,(a[1]+b[1])/2-20)
    if kind=='bat':
        # 뼈 세 가닥과 막
        tips=[b,((b[0]*.6+a[0]*.4)+(b[1]-a[1])*.12*0,max(a[1],b[1])+r*.5),((b[0]*.25+a[0]*.75),max(a[1],b[1])+r*.35)]
        ink(c,poly(spl([a,m,b],8)+[((tips[0][0]+tips[1][0])/2,(tips[0][1]+tips[1][1])/2-r*.5),tips[1],((tips[1][0]+tips[2][0])/2,(tips[1][1]+tips[2][1])/2-r*.45),tips[2]]),k,L,tex=folds(dk(k,.6),5,.4,2.4));
        for t in tips:brush(c,[m,((m[0]+t[0])/2+4,(m[1]+t[1])/2),t],r*.16,2,dk(k,.55))
        brush(c,[a,((a[0]+m[0])/2,(a[1]+m[1])/2),m],r*.3,r*.15,dk(k,.4));claws(c,m[0],m[1],-1.3,r*.5,n=1)
    elif kind=='bug':
        ink(c,limb([a,m,b],[r*.25,r*.9,r*.5]),k,L*.8,.2,.5);[line(c,[a,((a[0]+b[0])/2+d*r*.3,(a[1]+b[1])/2+d*r*.3),b],1.8,dk(k,.6)) for d in(-1,0,1)]
    else:
        # 깃털
        q=spl([a,m,b],12);n=len(q)
        for row,(ln,cc) in enumerate(((1.0,dk(k,.3)),(.68,k),(.4,lt(k,.25)))):
            for i in range(n-1,-1,-2):
                u=i/(n-1);x,y=q[i];l=r*(1.5+1.9*u)*ln;an=1.45+.15*(1-u)+(0.55*(1 if b[0]<a[0] else -1))*u;ex,ey=x+math.cos(an)*l,y+math.sin(an)*l
                ink(c,limb([(x,y),((x+ex)/2+3,(y+ey)/2),(ex,ey)],[r*.16,r*.24,r*.1]),cc,L*.7,.25,.3)
        brush(c,[a,m,b],r*.5,r*.15,INK);brush(c,[a,m,b],r*.36,r*.1,lt(k,.1))
def hand(c,x,y,r,k,a=0,clawed=1,L=3):
    ink(c,circ(x,y,r),k,L)
    if clawed:claws(c,x+math.cos(a)*r*.6,y+math.sin(a)*r*.6,a,r*1.5,n=4,L=L)
def bone(c,k,J,i,sp,f):
    """뼈 하나를 그려요"""
    b=J['c'][i];t=b[0];p=pts(b);r=b[2];g=sp.get;h=sp['hum'];kc=g('col');pa=math.atan2(p[-1][1]-p[-2][1],p[-1][0]-p[-2][0]) if len(p)>1 else 0;L=3.4;tx=g('tex')
    if t=='b':
        if g('body'):return g('body')(c,p,r,sp)
        if h:
            (x0,y0),(x1,y1)=p[0],p[-1];
            if y0<y1:x0,y0,x1,y1=x1,y1,x0,y0
            # (x0,y0)=엉덩이, (x1,y1)=가슴
            w=r*.72*g('fat',1);k_=g('robe',kc);hem=g('hem',90)
            if hem:ink(c,poly(spl([(x0-w*.7,y0-30),(x0-w*1.1,y0+hem*.5),(x0-w*1.45,y0+hem)],6)+spl([(x0-w*1.45,y0+hem),(x0-w*.5,y0+hem+16),(x0+w*.3,y0+hem-2),(x0+w*1.5,y0+hem+4)],6)+spl([(x0+w*1.5,y0+hem),(x0+w*1.1,y0+hem*.5),(x0+w*.7,y0-30)],6)),k_,L,tex=tx or folds(dk(k_,.65),9,.6,4,1.5))
            ink(c,poly(spl([(x1-w*.95,y1+6),(x1-w*1.02,y1+45),(x0-w*.72,y0)],6)+spl([(x0+w*.72,y0),(x1+w*1.02,y1+45),(x1+w*.95,y1+6),(x1,y1-14)],6)),g('arm') or k_,L,tex=studs(g('stud',GLD),17,3) if g('arm') else tx or folds(dk(k_,.6),6,.55,3.4))
            if g('bare'):ink(c,blob([(x1-w*.5,y1+10),(x1+w*.5,y1+10),(x0+w*.35,y0-12),(x0-w*.35,y0-12)]),kc,L*.9,.3,.3);brush(c,[(x1,y1+20),(x0,y0-20)],3,1,dk(kc,.6))
            elif not g('arm') and g('collar',1):
                for d in(-1,1):brush(c,[(x1+d*w*.35,y1-10),(x1+d*w*.1,y1+28),(x1-d*w*.25*(d>0),y1+66)],11,4,INK);brush(c,[(x1+d*w*.35,y1-10),(x1+d*w*.1,y1+28),(x1-d*w*.25*(d>0),y1+66)],7,3,g('under',WHT))
            ink(c,limb([(x0-w*.78,y0-8),(x0,y0),(x0+w*.78,y0-8)],[9,10,9]),g('belt',RED),L*.9);brush(c,[(x0+6,y0),(x0+18,y0+34),(x0+8,y0+66)],11,3,g('belt',RED))
            if g('fur'):ink(c,shaggy([(x1-w*1.3,y1+18),(x1,y1-4),(x1+w*1.3,y1+18)],[20,26,20],5),g('fur'),L,tex=fur(dk(g('fur'),.5),90,16))
            for d in((-1,1) if g('pauld') else()):ink(c,circ(x1+d*w*1.05,y1+12,w*.42,w*.36),g('pauld'),L,.4,.4);c.drawCircle(x1+d*w*1.05,y1+12,w*.1,P(GLD))
        else:
            ink(c,shaggy(p,[r*.82,r*.98,r*.86] if len(p)>2 else [r*.85,r*.9],g('wob',5)),kc,L+.4,tex=tx or fur(dk(kc,.5),150,20,.5))
            if g('spine'):
                s=spl(p,8)
                for X,Y in s[::1]:ink(c,poly([(X-9,Y-r*.72),(X+9,Y-r*.72),(X-4*f,Y-r*1.22)]),g('spine'),2.4)
            if g('shell'):g('shell')(c,p,r,sp)
    elif t=='l':
        if h:
            K=p[1] if len(p)>2 else((p[0][0]+p[-1][0])/2,(p[0][1]+p[-1][1])/2);e=p[-1];q=g('trou',dk(g('robe',kc),.3));w=r*.62*g('fat',1)
            if g('bareleg'):
                ink(c,limb([p[0],K,(e[0],e[1]-10)],[w,w*.8,w*.55]),kc,L,tex=tx);ink(c,blob([(e[0]-20,e[1]-16),(e[0]+10*f,e[1]-18),(e[0]+34*f,e[1]),(e[0]-16*f,e[1]+4)]),kc,L);claws(c,e[0]+22*f,e[1]-4,0 if f>0 else 3.14,20)
            else:
                ink(c,limb([p[0],K,(e[0],e[1]-14)],[w*1.05,w*.95,w*.55]),q,L,tex=folds(dk(q,.5),5,.5,3));ink(c,limb([((K[0]+e[0])/2,(K[1]+e[1])/2),(e[0],e[1]-12)],[w*.62,w*.52]),g('wrap','#d9ceb2'),L*.9,tex=stripes('#7a6a4a',3,2.4));ink(c,blob([(e[0]-15,e[1]-20),(e[0]+12*f,e[1]-20),(e[0]+38*f,e[1]-4),(e[0]+34*f,e[1]+5),(e[0]-16*f,e[1]+5)]),g('shoe','#241c1c'),L*.9)
        elif g('leg')=='bug':
            ink(c,limb(p,[r*.34,r*.26,r*.07]),g('legc',dk(kc,.2)),L*.9,tex=stripes('#000000',5,2.4,.5))
            for X,Y in p[1:-1]:ink(c,circ(X,Y,r*.3),g('legc',dk(kc,.2)),L*.8)
        elif g('leg')=='talon':
            ink(c,limb(p,[r*.5,r*.3,r*.22]),g('legc',YEL),L*.9);claws(c,p[-1][0],p[-1][1],pa,r*1.0,'#2a2226',3)
        else:
            e=p[-1];ink(c,shaggy(p,[r*1.05,r*.72,r*.5],g('wob',5)*.5),g('legc',kc),L,tex=tx or fur(dk(kc,.5),50,15,1.5));ink(c,blob([(e[0]-r*.5,e[1]-r*.5),(e[0]+f*r*.4,e[1]-r*.55),(e[0]+f*r*.95,e[1]),(e[0]-f*r*.5,e[1]+r*.12)]),g('paw',g('legc',kc)),L);claws(c,e[0]+f*r*.62,e[1]-r*.12,.5 if f>0 else 2.64,r*.7);join(c,p[0][0],p[0][1]-r*.1,r*1.0,mix(kc,g('legc',kc),.5),tx or fur(dk(kc,.5),16,15))
    elif t in'ao':
        if not h:ink(c,shaggy(p,[r*.9,r*.8,r*.6],4),kc,L,tex=tx or fur(dk(kc,.5),50,15));hand(c,p[-1][0],p[-1][1],r*.55,kc,pa);join(c,p[0][0],p[0][1],r*.85,kc,tx or fur(dk(kc,.5),12,15));return
        q=g('sleeve',g('robe',kc));S0=p[0];W=p[-1];E0=p[1] if len(p)>2 else((S0[0]+W[0])/2,(S0[1]+W[1])/2)
        if g('bare') or g('barearm'):ink(c,limb([S0,E0,W],[r*.55,r*.5,r*.38]),kc,L,tex=tx)
        elif g('arm'):ink(c,limb([S0,E0,W],[r*.6,r*.52,r*.42]),q,L,tex=folds(dk(q,.5),5,.5,3));ink(c,limb([((E0[0]+W[0])/2,(E0[1]+W[1])/2),W],[r*.46,r*.4]),g('arm'),L*.9,tex=studs(g('stud',GLD),12,2.2))
        else:
            vx,vy=W[0]-E0[0],W[1]-E0[1];l=math.hypot(vx,vy) or 1;wd=r*g('slv',1.1)
            ink(c,poly(spl([(S0[0]-6,S0[1]-r*.5),((S0[0]+E0[0])/2,(S0[1]+E0[1])/2-r*.55),(E0[0],E0[1]-r*.45),(W[0]-vx/l*6,W[1]-r*.4)],6)+spl([(W[0]-vx/l*2,W[1]+wd),(E0[0],E0[1]+wd*1.15),(S0[0]-4,S0[1]+r*.7)],6)),q,L,tex=tx or folds(dk(q,.6),6,.55,3.2));line(c,[(W[0]-vx/l*6,W[1]-r*.4),(W[0]-vx/l*2,W[1]+wd)],6,g('under',WHT))
        hand(c,W[0],W[1],r*.34,kc,pa,g('clawed',1))
        if t=='o' and g('off'):weapon(c,g('off'),W[0],W[1],g('offrot',0),g('offs',2.2),L*.55,g('wglow'))
        if t=='o' and g('fire'):flame(c,W[0]+8*f,W[1]-26,r*.9,*([g('fire')] if g('fire')!=1 else[]))
        if t=='a' and g('aw') :weapon(c,g('aw'),W[0],W[1],g('awrot',0),g('offs',2.2),L*.55)
        if t=='o' and g('shield'):ink(c,circ(W[0],W[1],r*1.9,r*2.1),g('shield'),L+.4);c.drawPath(circ(W[0],W[1],r*1.55,r*1.72),P(dk(g('shield'),.5),.8,4));ghostface(c,W[0],W[1],r*1.0,L)
    elif t in'wW':
        (x0,y0),(x1,y1)=p[0],p[-1];l=math.hypot(x1-x0,y1-y0) or 1;rot=math.degrees(math.atan2(x1-x0,-(y1-y0)));w=g('wpn','sword');ln={'sain':118,'sword':118,'ice':118,'gold':118,'woldo':150,'axe':96,'club':82,'hammer':98,'spear':126,'trident':126,'bell':112,'dagger':50,'lamp':36}.get(w,100)
        if t=='W' and len(J['c']) and g('grip',.35):
            gx,gy=x0+(x1-x0)*g('grip',0),y0+(y1-y0)*g('grip',0);s=l*(1-g('grip',0))/ln
        else:gx,gy=x0,y0;s=l/ln
        if w=='bow':c.save();c.translate((x0+x1)/2,(y0+y1)/2);c.rotate(rot-90);c.scale(1.9,1.9);bowd(c,2,30);c.restore();return
        if w=='lamp':c.save();line(c,[(x0,y0),(x0,y0+(y1-y0)*.4)],5,'#5d3a20');lantern(c,x0,y0+(y1-y0)*.62,42,3.4,GRN);c.restore();return
        weapon(c,w,gx,gy,rot,max(1.2,s),3.4/max(1.2,s),g('wglow'))
        if t=='W':
            q=g('sleeve',g('robe',kc));b0=[pts(z) for z in J['c'] if z[0]=='b'][0];top=min(b0,key=lambda z:z[1])
            for d,u in((-1,.0),(1,.22)):
                hx,hy=gx+(x1-gx)*u*.8-(x1-gx)*.05,gy+(y1-gy)*u*.8-(y1-gy)*.05;S0=(top[0]+d*48*g('fat',1),top[1]+14);m=((S0[0]+hx)/2+d*34,(S0[1]+hy)/2+16)
                ink(c,limb([S0,m,(hx,hy)],[24*g('fat',1),21,15]),q if not g('bare') else kc,L,tex=folds(dk(q,.5),5,.5,3) if not g('bare') else None)
                if g('arm'):ink(c,limb([((m[0]+hx)/2,(m[1]+hy)/2),(hx,hy)],[19,16]),g('arm'),L*.9,tex=studs(g('stud',GLD),12,2.2))
                hand(c,hx,hy,13,kc,0,0)
    elif t=='c':
        q=g('cloth',dk(g('robe',kc),.25));
        if h and q:
            z=[pts(w) for w in J['c'] if w[0]=='b'];
            if z:
                (ax,ay),(bx,by)=z[0][0],z[0][-1];l2=(bx-ax)**2+(by-ay)**2 or 1;u_=max(0,min(1,((p[0][0]-ax)*(bx-ax)+(p[0][1]-ay)*(by-ay))/l2));N_=(ax+(bx-ax)*u_,ay+(by-ay)*u_)
                if math.hypot(N_[0]-p[0][0],N_[1]-p[0][1])>18:p=[((N_[0]*.8+p[0][0]*.2),(N_[1]*.8+p[0][1]*.2))]+p
        if q and r>0:cloth(c,p,r*g('cw',1),q,L,g('tat',1))
    elif t=='g':wing(c,p,r*g('gw',1),g('wing',kc),g('wk','bird'),L,f)
    elif t=='t':
        if g('tail')=='nine':
            (ax,ay),(ex,ey)=p[0],p[-1];l=sum(math.hypot(p[j+1][0]-p[j][0],p[j+1][1]-p[j][1]) for j in range(len(p)-1));a0=math.atan2(ey-ay,ex-ax)
            for j in(8,0,7,1,6,2,5,3,4):
                a=a0+(j-4)*.2;B=(ax+math.cos(a)*l*.55+math.cos(a+1.57)*14*(j-4)/4,ay+math.sin(a)*l*.55);E=(ax+math.cos(a-.25)*l*1.15,ay+math.sin(a-.25)*l*1.15);ink(c,shaggy([(ax,ay),B,E],[9,27,5],2),kc,L*.8,tex=fur('#8a8272',20,14));c.drawPath(limb([((B[0]+E[0]*2)/3,(B[1]+E[1]*2)/3),E],[15,4]),P(g('tip','#c9643a'),.75))
        elif g('tail')=='tent':ink(c,limb(p,[r*.95,r*.6,r*.14]),kc,L,tex=spots(lt(kc,.5),14,r*.35))
        elif g('tail')=='rat':ink(c,limb(p,[r*.6,r*.4,r*.1]),'#cf9386',L*.9,tex=stripes('#7a463e',12,1.6))
        elif g('tail')=='plume':[brush(c,[p[0],(p[len(p)//2][0]+d*12,p[len(p)//2][1]+d*14),(p[-1][0]+d*22,p[-1][1]+d*10)],r*.8,3,g('wing',kc) if d%2 else dk(g('wing',kc),.3)) for d in(-2,2,-1,1,0)]
        elif g('tail')=='scale':ink(c,limb(p,[r*.95,r*.55,r*.1]),kc,L,tex=scales(dk(kc,.5),15));flame(c,p[-1][0],p[-1][1]-10,r*.5,('#a8371f','#e0662c','#ffd27a')) if g('ember') else 0
        else:ink(c,shaggy(p,[r*.6,r*.95,r*.2],4),kc,L,tex=fur(dk(kc,.5),40,16))
    elif t in'sn':
        if t=='n' and len([1 for z in J['c'] if z[0]=='n'])<1:return
        rr=r;ink(c,limb(p,[rr*.9,rr*1.0,rr*.95,rr*.78] if t=='s' else[rr*1.1,rr*.9,rr*.75]),kc,L+.4,tex=tx or scales(dk(kc,.5),24))
        s=spl(p,10);
        for j in range(2,len(s)-4,2):
            (x,y),(X,Y)=s[j],s[j+1];l=math.hypot(X-x,Y-y) or 1;nx,ny=(Y-y)/l,-(X-x)/l
            if ny>.1 and t=='n' or t=='s' and sp.get('finside',1)*(nx*f)>0.0:nx,ny=-nx,-ny
            if g('fin'):ink(c,poly([(x+nx*rr*.8,y+ny*rr*.8),(X+nx*rr*.8,Y+ny*rr*.8),(x+nx*rr*1.35,y+ny*rr*1.35)]),g('fin'),2.4)
        bl=[(x*.0+x,y) for x,y in s]
        if g('belly'):
            q=[]
            for j,(x,y) in enumerate(s[:-3]):
                a,b2=s[max(0,j-1)],s[min(len(s)-1,j+1)];l=math.hypot(b2[0]-a[0],b2[1]-a[1]) or 1;nx,ny=-(b2[1]-a[1])/l,(b2[0]-a[0])/l
                if nx*f<0:nx,ny=-nx,-ny
                q.append((x+nx*rr*.5,y+ny*rr*.5))
            c.drawPath(curve(q,1),P(g('belly'),.85,rr*.5));[line(c,[(x-5,y-3),(x+rr*.28*f,y+2)],2.2,dk(g('belly'),.5),.7,1) for x,y in q[::2]]
        hx,hy=p[-1];HD[sp['head']](*hd(c,hx,hy,rr*g('hs',1.0),f,g('hrot',0)),rr*g('hs',1.0),g('headc',kc),sp);c.restore()
    elif t=='h':
        (x0,y0),(x1,y1)=p[0],p[-1]
        if h:hx,hy=(x0+x1)/2,(y0+y1)/2+2;R_=g('hs',1)*max(40,min(62,math.hypot(x1-x0,y1-y0)*.72))
        else:
            hx,hy=x0+(x1-x0)*.62,y0+(y1-y0)*.62;R_=r*g('hs',.8)
            if g('neck'):ink(c,limb(p[:-1]+[(hx,hy)] if len(p)>2 else p,[r*1.1,r*.85,r*.7]),kc,L,tex=tx or fur(dk(kc,.5),40,16))
        hd(c,hx,hy,R_,f if not h else f,g('hrot',0));HD[sp['head']](c,R_,g('headc',kc),sp);c.restore()
def join(c,x,y,r,k,tex=None):
    """다리와 몸이 만나는 곳의 먹선을 지워 자연스럽게 이어요"""
    c.drawCircle(x,y,r*.98,P(k,1,0,r*.16));c.drawCircle(x,y,r*.8,P(k))
    if tex:
        c.save();c.clipPath(circ(x,y,r*.95),skia.ClipOp.kIntersect,True);tex(c,circ(x,y,r).getBounds());c.restore()
def hd(c,x,y,r,f,rot):
    c.save();c.translate(x,y);c.scale(f,1);c.rotate(rot);return(c,)
def water(c,cx,cy,w,col='#3f7f8c',n=9):
    for k,(dy,cc) in enumerate(((-14,dk(col,.25)),(4,col),(20,lt(col,.3)))):
        for i in range(n):
            x=cx-w/2+w*(i+.5)/n+(k%2)*w/n/2;ink(c,blob([(x-w/n*.8,cy+dy+20),(x-w/n*.5,cy+dy-6),(x,cy+dy-22),(x+w/n*.45,cy+dy-8),(x+w/n*.2,cy+dy-2),(x+w/n*.8,cy+dy+20)]),cc,2.6,.2,.4);c.drawArc(skia.Rect.MakeXYWH(x-12,cy+dy-12,24,20),180,230,False,P('#eef4ea',.9,3))
