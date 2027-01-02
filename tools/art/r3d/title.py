import sys;sys.path.insert(0,''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'')
from lib import *
W,H,SP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);OUT=sys.argv[4]
s=reset();s.render.resolution_x=W;s.render.resolution_y=H;s.cycles.samples=SP
# 재질
stone=mat('stone',(.2,.18,.16),nodes=weather((.055,.048,.042),(.17,.15,.13),1.3,st=.5,d=.06))
def paveN(t,b):
    c=coord(t,(1,1,1));br=N(t,'ShaderNodeTexBrick');br.inputs['Scale'].default_value=.62;br.inputs['Mortar Size'].default_value=.014;br.inputs['Color1'].default_value=(.085,.075,.066,1);br.inputs['Color2'].default_value=(.15,.13,.115,1);br.inputs['Mortar'].default_value=(.018,.015,.013,1);t.links.new(c,br.inputs['Vector']);n=N(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=8;t.links.new(c,n.inputs['Vector']);t.links.new(br.outputs[0],b.inputs['Base Color']);q=N(t,'ShaderNodeMapRange');q.inputs[1].default_value=.42;q.inputs[2].default_value=.62;q.inputs[3].default_value=.10;q.inputs[4].default_value=.62;t.links.new(n.outputs[0],q.inputs[0]);t.links.new(q.outputs[0],b.inputs['Roughness']);n2=N(t,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=7;n2.inputs['Detail'].default_value=8;t.links.new(c,n2.inputs['Vector']);bump(t,b,n2.outputs[0],.25,.03);bump(t,b,br.outputs['Fac'],-.6,.03)
pave=mat('pave',(.1,.1,.1),nodes=paveN)
def brickN(t,b):
    c=coord(t,(1,1,1));m=N(t,'ShaderNodeCombineXYZ');sp=N(t,'ShaderNodeSeparateXYZ');t.links.new(c,sp.inputs[0]);ad=N(t,'ShaderNodeMath');t.links.new(sp.outputs[0],ad.inputs[0]);t.links.new(sp.outputs[1],ad.inputs[1]);t.links.new(ad.outputs[0],m.inputs[0]);t.links.new(sp.outputs[2],m.inputs[1]);br=N(t,'ShaderNodeTexBrick');br.inputs['Scale'].default_value=.55;br.inputs['Mortar Size'].default_value=.012;br.inputs['Color1'].default_value=(.06,.055,.052,1);br.inputs['Color2'].default_value=(.11,.10,.092,1);br.inputs['Mortar'].default_value=(.02,.018,.017,1);t.links.new(m.outputs[0],br.inputs['Vector']);t.links.new(br.outputs[0],b.inputs['Base Color']);bump(t,b,br.outputs['Fac'],-.7,.06);b.inputs['Roughness'].default_value=.85
wallM=mat('wall',(.1,.1,.1),nodes=brickN)
tileM=mat('tile',(.05,.06,.065),nodes=weather((.018,.024,.027),(.055,.066,.07),4,st=.3,d=.03,rr=(.28,.6)))
redw=mat('redw',(.2,.03,.02),nodes=weather((.10,.012,.008),(.22,.035,.022),5,st=.2,rr=(.35,.65)));dwood=mat('dwood',(.03,.02,.015),nodes=weather((.012,.008,.006),(.05,.03,.02),6))
gold=mat('gold',(.72,.43,.14),.3,1,nodes=lambda t,b:bump(t,b,N(t,'ShaderNodeTexNoise',Scale=40).outputs[0],.15,.01));iron=mat('iron',(.2,.2,.21),.34,1,nodes=weather((.05,.05,.055),(.30,.29,.28),9,st=.25,d=.004,rr=(.22,.55)))
leather=mat('leather',(.05,.025,.015),nodes=weather((.02,.01,.007),(.07,.035,.02),12,st=.4,d=.004,rr=(.4,.7)));win=mat('win',(1,.5,.15),emit=(1,.42,.12),es=1.7);flameM=mat('flame',(1,.4,.1),emit=(1,.30,.05),es=9);flame2=mat('flame2',(1,.7,.3),emit=(1,.62,.22),es=17)
def clothN(c1,c2,sc=18):
    def f(t,b):
        weather(c1,c2,2.2,st=.0)(t,b);w=N(t,'ShaderNodeTexWave');w.inputs['Scale'].default_value=sc*4;c=coord(t);t.links.new(c,w.inputs['Vector']);bump(t,b,w.outputs[0],.06,.002);b.inputs['Sheen Weight'].default_value=.35;b.inputs['Roughness'].default_value=.8
    return f
red=mat('red',(.2,.01,.01),nodes=clothN((.10,.006,.006),(.26,.018,.014)));navy=mat('navy',(.02,.05,.07),nodes=clothN((.008,.022,.03),(.022,.055,.07)))
# 하늘
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];tc=N(t,'ShaderNodeTexCoord');sp=N(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0]);r=N(t,'ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.55,.21,.07,1);e[1].position=.62;e[1].color=(.012,.018,.03,1);x=e.new(.13);x.color=(.42,.15,.07,1);x=e.new(.30);x.color=(.085,.055,.065,1);t.links.new(sp.outputs[2],r.inputs[0])
n=N(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=9;mp=N(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,4.2);t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector']);cr=N(t,'ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.40;cr.color_ramp.elements[0].color=(.35,.35,.4,1);cr.color_ramp.elements[1].position=.66;cr.color_ramp.elements[1].color=(1.9,1.5,1.3,1);t.links.new(n.outputs[0],cr.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;t.links.new(r.outputs[0],mx.inputs[6]);t.links.new(cr.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=1.0
# 땅
V,F,U=grid(lambda u,v:(u*160-80,v*110-14,0),2,2);mesh('ground',V,F,pave)
# 기와지붕: 처마가 휘어 올라가요
def roof(cx,cy,z,w,d,h,ov=1.0):
    hw,hd=w/2,d/2;rl=hw*.52
    def sec(v): return h*(1-v)**1.9
    def up(u,v): return h*.42*abs(u)**4*v**2
    for sgn in(1,-1):
        V,F,U=grid(lambda u,v:(cx+(u*2-1)*(rl+(hw-rl)*v),cy+sgn*hd*v,z+sec(v)+up(u*2-1,v)),26,12);mesh('r',V,F,tileM,smooth=True)
        V,F,U=grid(lambda u,v:(cx+sgn*(rl+(hw-rl)*v),cy+(u*2-1)*hd*v,z+sec(v)+up(u*2-1,v)),14,12);mesh('r',V,F,tileM,smooth=True)
    b=B();n=int(w/.62)
    for i in range(n+1):
        u=i/n*2-1;b.tube([(cx+u*(rl+(hw-rl)*v),cy-hd*v-.02,z+sec(v)+up(u,v)+.06) for v in[k/9 for k in range(10)]],.125,5)
    b.done('ribs',tileM,smooth=True);g=B();g.box(cx,cy,z+h+.16,rl*2+.5,.45,.55)
    for q in(-1,1):
        g.tube([(cx+q*(rl+.1),cy,z+h+.3),(cx+q*(rl+.5),cy,z+h+1.0),(cx+q*(rl+.15),cy,z+h+1.45)],lambda k:.26*(1-k*.6),8)
        for q2 in(-1,1): g.tube([(cx+q*(rl+(hw-rl)*v),cy+q2*hd*v,z+sec(v)+up(1,v)+.12) for v in[k/8 for k in range(9)]],.2,6)
    g.done('ridge',tileM,smooth=True);f=B()
    for sgn in(1,-1): f.tube([(cx+(k/16*2-1)*hw*.99,cy+sgn*hd*.985,z-.16+up(k/16*2-1,1)) for k in range(17)],.15,5)
    f.done('eave',redw);br=B();m=int(w/1.1)
    for i in range(m):
        xx=cx-w*.40+w*.8*i/(m-1)
        for k in range(3): br.box(xx,cy-hd*(.55+.13*k),z-.75+.24*k,.34+.16*k,.5,.2)
    br.done('bracket',redw)
def tower(cx,cy,z,w,d,tiers,h=3.6,k=.8):
    for i in range(tiers):
        q=k**i;a,bb=w*q,d*q;c=B();c.box(cx,cy,z+h/2,a*.82,bb*.72,h);c.done('core',dwood);p=B();m=max(4,int(a/2.3))
        for j in range(m+1):
            xx=cx-a*.46+a*.92*j/m;p.cyl(xx,cy-bb*.44,z,.21,h,12)
        p.box(cx,cy-bb*.44,z+h-.25,a*.96,.3,.42);p.box(cx,cy-bb*.44,z+.5,a*.96,.16,.16);p.box(cx,cy-bb*.44,z+.95,a*.96,.12,.12);p.done('post',redw);g=B();lt=B()
        for j in range(m):
            xx=cx-a*.46+a*.92*(j+.5)/m;ww=a*.92/m*.62;g.box(xx,cy-bb*.365,z+h*.52,ww,.05,h*.5)
            for u in range(5): lt.box(xx-ww/2+ww*u/4,cy-bb*.375,z+h*.52,.05,.05,h*.5)
            for u in range(5): lt.box(xx,cy-bb*.375,z+h*.27+h*.5*u/4,ww,.05,.05)
        g.done('win',win);lt.done('lat',dwood);roof(cx,cy,z+h,a*1.34,bb*1.5,h*.62);z+=h+h*.62*.66
    return z
GY=46
b=B();b.box(-34,GY,6,54,7,12,);b.box(34,GY,6,54,7,12);b.box(0,GY,10,16,7,4.2)
b.done('wall',wallM);c=B()
for i in range(-60,61):
    if i%2: c.box(i*.95,GY-3.2,12.5,.95,.6,1.2)
c.done('merl',stone);g=B();g.box(0,GY-1.5,4.2,13,.4,8.5);g.done('door',redw);g=B()
for i in range(-5,6):
    for j in range(6): 
        if i: g.cyl(i*1.02,GY-1.8,.9+j*1.25,.12,.01,8)
studs=B()
for i in range(-5,6):
    for j in range(6):
        if i: studs.box(i*1.02,GY-1.78,.9+j*1.25,.24,.22,.24)
studs.box(0,GY-1.72,4.2,.12,.1,8.5);studs.done('stud',gold)
tower(0,GY+1,12,27,13,3,4.2,.76);tower(-31,GY+2,12,13,9,2,3.2,.78);tower(31,GY+2,12,13,9,2,3.2,.78)
for q in(-1,1):
    b=B();b.box(q*11,GY-8,6,7,10,12);b.done('wing',wallM);tower(q*11,GY-8,12,10,9,1,3.0)
# 산
mt=mat('mt',(.02,.022,.03),.95)
for k,(y,hh,sd) in enumerate([(150,46,3),(210,70,8)]):
    rn=random.Random(sd);ph=[rn.uniform(0,6.28) for _ in range(8)];pk=[(rn.uniform(-130,130),rn.uniform(9,20),rn.uniform(.45,1)) for _ in range(13)]
    f=lambda u,v:(u*340-170,y,v*(hh*(.22+max(a*math.exp(-abs((u*340-170-p)/w2)**1.5) for p,w2,a in pk)+.03*sum(math.sin(u*(17+9*i)+ph[i])/(i+1) for i in range(8)))));V,F,U=grid(f,300,1);mesh('mt',V,F,mt)
# 깃발
def banner(x,y,h,m,wd=1.5,ln=4.4,sd=0):
    b=B();b.cyl(x,y,0,.06,h,8);b.box(x+wd*.42,y,h-.35,wd*1.12,.06,.06);b.done('pole',dwood);b=B();b.cyl(x,y,h,.09,.5,8,0);b.done('tip',gold)
    f=lambda u,v:(x+.05+u*wd*(1-.05*math.sin(v*5+sd)),y+.16*math.sin(u*4.6+v*3.2+sd)*(.2+v)+.10*math.sin(v*7+sd*2)*v,h-.4-v*ln+(-.5*abs(u-.5)*2*(-1)+.0 if v>.999 else 0));V,F,U=grid(f,18,46);o=mesh('ban',V,F,[m,gold],smooth=True)
    mi=[1 if (u<1 or u>16 or v<1 or v>43) and not(u==0 or u==17 or v==45) else 0 for v in range(46) for u in range(18)];o.data.polygons.foreach_set('material_index',mi)
for i in range(6):
    for q in(-1,1): banner(q*(4.6+i*.55)+(-1.5 if q<0 else 0),4.5+i*5.6,7.6,red if i%2==0 else navy,sd=i*2.1+q)
# 병사 (뒤에서 본 모습): 투구, 비늘갑옷, 전포, 창
def soldier():
    O=[];a=B();a.cyl(0,0,.95,.20,.52,14,.27);a.cyl(0,0,.55,.33,.42,14,.21);O.append((a,leather));a=B()
    for r in range(7):
        n=13
        for i in range(n):
            an=math.pi+math.pi*(i+.5*(r%2))/n
            R=.235+.03*math.sin(r/6*3.1);a.box(math.cos(an)*R,math.sin(an)*R*.8,.98+r*.068,.062,.018,.085,rz=an+1.57)
    for q in(-1,1):
        for r in range(4):
            for i in range(5): a.box(q*(.29+.012*r),-.11+.055*i,1.42-r*.062,.02,.055,.08,ry=q*.25)
    O.append((a,iron));h=B();h.cyl(0,0,1.58,.125,.10,16,.118);h.cyl(0,0,1.68,.118,.085,16,.03);h.cyl(0,0,1.765,.02,.12,6,.008);h.cyl(0,-.02,1.50,.155,.09,16,.128);O.append((h,iron));l=B()
    for q in(-1,1): l.cyl(q*.12,0,0,.075,.62,10,.10);l.tube([(q*.28,0,1.40),(q*.36,.02,1.16),(q*.26,.20,1.08)],.065,8)
    O.append((l,leather));p=B();p.cyl(.27,.24,.0,.018,2.9,6);O.append((p,dwood));p=B();p.cyl(.27,.24,2.9,.035,.28,6,0);O.append((p,iron));p=B();p.cyl(.27,.24,2.72,.055,.17,8,.02);O.append((p,red));return O
pro=[x.done('s',m,smooth=(m in(leather,))).data for x,m in soldier()]
for o in list(s.collection.objects):
    if o.name.startswith('s') and o.data in pro: bpy.data.objects.remove(o)
V,F,U=grid(lambda u,v:((u-.5)*(.46+.34*v),-.17-.10*v+.035*math.sin(u*19)*(.3+v),1.44-v*1.0),16,8);cp=mesh('scape',V,F,red,smooth=True);cpd=cp.data;bpy.data.objects.remove(cp)
for j in range(17):
    for i in range(7):
        for q in(-1,1):
            x=q*(2.6+i*1.02)+rnd.uniform(-.07,.07);y=3.6+j*1.75+rnd.uniform(-.1,.1);rz=rnd.uniform(-.06,.06);k=rnd.uniform(.96,1.05)
            for d in pro+[cpd]: o=bpy.data.objects.new('S',d);s.collection.objects.link(o);o.location=(x,y,0);o.rotation_euler=(0,0,rz);o.scale=(k,k,k)
# 화로
for i in range(4):
    for q in(-1,1):
        x,y=q*1.95,2.2+i*8.5;b=B();b.cyl(x,y,0,.26,.08,12);b.cyl(x,y,.08,.05,.95,8);b.cyl(x,y,1.02,.14,.24,16,.33);b.done('br',iron)
        for k in range(8): 
            f=B();a=rnd.uniform(0,6.28);r=rnd.uniform(0,.17);h=rnd.uniform(.35,.75)*(1.2-r*3);f.tube([(x+math.cos(a)*r,y+math.sin(a)*r,1.2),(x+math.cos(a)*r*.9+rnd.uniform(-.05,.05),y+math.sin(a)*r,1.2+h*.5),(x+rnd.uniform(-.08,.08),y,1.2+h)],lambda t:.085*(1-t)**.8+.004,8);f.done('fl',flameM if k%3 else flame2,smooth=True)
        l=bpy.data.lights.new('f','POINT');l.energy=170;l.color=(1,.42,.14);l.shadow_soft_size=.22;o=bpy.data.objects.new('f',l);s.collection.objects.link(o);o.location=(x,y-.05,1.75)
# 주인공 (뒷모습)
def hero(X,Y,K):
    P=[];ch=lambda o:P.append(o)
    b=B() # 어깨 비늘갑옷
    for q in(-1,1):
        for r in range(8):
            for i in range(9):
                u=i/8-.5;a=u*2.5;rr_=.155+.012*r;cx=q*(.235+.016*r);z=1.56-r*.048
                b.box(cx+q*math.cos(a)*rr_*.62,math.sin(a)*rr_,z,.014,.050,.066,rz=(a if q>0 else 3.1416-a),ry=q*.42)
    for r in range(13): # 허리·치마 비늘
        n=24
        for i in range(n):
            an=6.2832*(i+.5*(r%2))/n;R=.215+(.10*((r-4)/9) if r>4 else 0);b.box(math.cos(an)*R,math.sin(an)*R*.78,1.16-r*.05,.052,.012,.066,rz=an+1.57)
    ch(b.done('scale',iron));t=B()
    for q in(-1,1):
        for r in(7,): 
            t.tube([(q*(.235+.016*r)+q*math.cos((i/12-.5)*2.5)*.245*.62,math.sin((i/12-.5)*2.5)*.245,1.20) for i in range(13)],.014,6)
        t.tube([(q*.10,-.06,1.60),(q*.22,-.02,1.60),(q*.33,0,1.55)],.022,8)
    t.tube([(math.cos(a*.2618)*.225,math.sin(a*.2618)*.18,1.02) for a in range(25)],.026,8);ch(t.done('trim',gold,smooth=True))
    b=B();b.cyl(0,0,1.0,.19,.55,18,.235);b.cyl(0,0,1.5,.085,.16,14,.075)
    for q in(-1,1): b.tube([(q*.14,0,.92),(q*.17,.0,.50),(q*.18,.0,.08)],lambda k:.115-.045*k,12);b.box(q*.185,.05,.05,.13,.31,.10)
    b.tube([(.31,0,1.50),(.43,.02,1.22),(.48,.16,1.0)],lambda k:.085-.03*k,12);b.tube([(-.31,0,1.50),(-.42,.0,1.22),(-.36,.10,1.0)],lambda k:.085-.03*k,12);ch(b.done('body',leather,smooth=True))
    b=B();b.tube([(.465,.11,1.06),(.48,.16,1.0)],.066,12);b.tube([(-.38,.07,1.08),(-.365,.10,1.0)],.066,12)
    for q in(-1,1): b.tube([(q*.172,.0,.47),(q*.182,.0,.12)],lambda k:.088-.02*k,14)
    ch(b.done('guard',iron,smooth=True))
    # 투구
    V,F,U=grid(lambda u,v:(math.cos(u*6.2832)*.128*math.sin(min(1.57,v*1.57)),math.sin(u*6.2832)*.142*math.sin(min(1.57,v*1.57)),1.74+.155*math.cos(v*1.57)),40,14);ch(mesh('dome',V,F,iron,smooth=True))
    b=B()
    for r in range(4):
        for i in range(15):
            a=math.pi+.25+(math.pi-.5)*i/14;R=.136+.014*r;b.box(math.cos(a)*R,math.sin(a)*R*1.06,1.735-r*.042,.034,.010,.055,rz=a+1.57)
    ch(b.done('neckg',iron));b=B();b.tube([(math.cos(a*.2618)*.134,math.sin(a*.2618)*.148,1.752) for a in range(25)],.013,8);b.tube([(0,math.sin(a)*.146,1.745+math.cos(a)*.158) for a in[-1.5+k*.25 for k in range(13)]],.010,6);b.cyl(0,0,1.885,.026,.05,12,.014);b.cyl(0,0,1.93,.012,.07,8,.008);ch(b.done('helmt',gold,smooth=True))
    b=B()
    for i in range(300): # 말총 장식
        a=rnd.uniform(-.35,.35);l=rnd.uniform(.30,.52);sd=rnd.uniform(-.05,.05);b.tube([(0,0,1.99),(a*.06,-.05,2.06+sd),(a*.20+.03,-.17,2.03+sd),(a*.30+.03,-.20-l*.28,1.90-l*.30+sd),(a*.34+.04,-.20-l*.33,1.86-l*.75)],lambda k:.0034*(1-k*.75),3)
    ch(b.done('plume',red))
    # 전포: 접힌 주름
    import mathutils
    def cf(u,v):
        a=(u-.5)*2;wd=.285+.34*v**.75;fold=sum(math.sin(a*f+p+v*g)*m for f,p,g,m in((9,.3,1.1,.042),(17,1.2,-1.6,.020),(5,2.,2.2,.036)))*(.15+v**.7*1.25);return(a*wd+.05*v*v+.03*math.sin(v*4),-.165-.11*v-.07*v*v-.06*(1-a*a)+fold,1.555-v*1.42-.03*abs(a)+.03*math.sin(a*7)*v**4)
    V,F,U=grid(cf,150,110);o=mesh('cape',V,F,[red,gold],smooth=True,uv=U);mi=[]
    for v in range(110):
        for u in range(150):
            e=min(u,149-u,109-v);c=((u-74.5)/150*1.0)**2+((v-42)/110*1.42)**2;ed=3<=e<=6 or e==9;rg=.0165<c<.0200 or .0230<c<.0242
            x_,y_=(u-74.5)/150,(v-42)/110*1.42;fl=(abs(x_+.045)<.006 and abs(y_)<.085) or(-.045<x_<.07 and -.075+.012*math.sin(x_*55)<y_<.005+.012*math.sin(x_*55));mi.append(1 if ed or rg or fl else 0)
    o.data.polygons.foreach_set('material_index',mi);ch(o);m=o.modifiers.new('so','SOLIDIFY');m.thickness=.006
    b=B();b.tube([(-.27,-.10,1.585),(-.13,-.15,1.60),(0,-.155,1.615),(.13,-.15,1.60),(.27,-.10,1.585)],lambda k:.042+.018*math.sin(k*3.14),12);ch(b.done('scarf',red,smooth=True))
    # 창
    b=B();b.cyl(.50,.18,0,.019,2.35,12);ch(b.done('shaft',dwood,smooth=True));b=B();b.cyl(.50,.18,2.30,.030,.14,12,.022);ch(b.done('sock',gold,smooth=True));V=[(.50,.18,2.44),(.452,.18,2.56),(.50,.195,2.56),(.548,.18,2.56),(.50,.165,2.56),(.50,.18,2.95)];ch(mesh('blade',V,[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)],iron));b=B()
    for i in range(160): a=rnd.uniform(0,6.28);l=rnd.uniform(.16,.27);r=rnd.uniform(.03,.07);b.tube([(.50,.18,2.33),(.50+math.cos(a)*r,.18+math.sin(a)*r,2.30-l*.3),(.50+math.cos(a)*r*1.1+.02,.18+math.sin(a)*r*1.1,2.30-l)],.0028,3)
    ch(b.done('tassel',red))
    for o in P: o.scale=(K,K,K);o.location=(X,Y,0);o.rotation_euler=(0,0,.10)
hero(-.10,-1.6,1.06)
# 빛
def sun(e,c,rx,rz,a): l=bpy.data.lights.new('sun','SUN');l.energy=e;l.color=c;l.angle=a;o=bpy.data.objects.new('sun',l);s.collection.objects.link(o);o.rotation_euler=(rx,0,rz)
sun(3.4,(1,.55,.25),math.radians(-74),math.radians(14),.03)
def area(x,y,z,tx,ty,tz,e,c,sz):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sz;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
area(-4.5,-6,4.2,0,-1.6,1.2,300,(.50,.66,1),2.4);area(3.2,.8,2.8,0,-1.6,1.4,330,(1,.45,.18),.8);area(0,6,26,0,30,9,2600,(1,.55,.28),12)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co;c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=30;co.location=(.16,-5.35,1.62);co.rotation_euler=(Vector((0,30,12.6))-co.location).to_track_quat('-Z','Y').to_euler();c.dof.use_dof=True;c.dof.focus_distance=3.8;c.dof.aperture_fstop=3.2
vl=s.view_layers[0];vl.use_pass_z=True
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(s.render.image_settings,'media_type') else 'IMAGE';s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='16';s.render.filepath=OUT
import time;t0=time.time();bpy.ops.render.render(write_still=True);print('렌더',round(time.time()-t0),'초')
