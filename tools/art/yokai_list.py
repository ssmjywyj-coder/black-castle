from yokai import *
def shellT(col):
    def f(c,p,r,sp):
        (x0,y0),(x1,y1)=p[0],p[-1];x,y=(x0+x1)/2,(y0+y1)/2;q=blob([(x-r*1.5,y+r*.55),(x-r*1.35,y-r*.35),(x-r*.5,y-r*1.1),(x+r*.5,y-r*1.1),(x+r*1.35,y-r*.3),(x+r*1.45,y+r*.5),(x,y+r*.8)])
        ink(c,q,col,5,.5,.35);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True)
        for j in range(-1,3):
            for i in range(-3,4):
                X,Y=x+i*r*.62+(j%2)*r*.31,y+j*r*.5-r*.35;c.drawPath(poly([(X+math.cos(a*math.pi/3)*r*.35,Y+math.sin(a*math.pi/3)*r*.32) for a in range(6)]),P(INK,.75,4));c.drawPath(poly([(X+math.cos(a*math.pi/3)*r*.2,Y+math.sin(a*math.pi/3)*r*.18) for a in range(6)]),P(GLD,.8,3))
        c.restore()
    return f
def crabB(c,p,r,sp):
    (x0,y0),(x1,y1)=p[0],p[-1];x,y=(x0+x1)/2,(y0+y1)/2;k=sp['col'];ink(c,blob([(x-r*1.5,y),(x-r*.9,y-r*.8),(x,y-r),(x+r*.9,y-r*.8),(x+r*1.5,y),(x+r,y+r*.7),(x,y+r*.9),(x-r,y+r*.7)]),k,4.5,tex=spots(dk(k,.45),30,9))
    for d in(-1,1):line(c,[(x+d*r*.35,y-r*.7),(x+d*r*.45,y-r*1.25)],7);eye(c,x+d*r*.45,y-r*1.3,13,'#f2c637',0,0)
    ghostface(c,x,y+4,r*.42,3,'#8c2a1e')
def bugB(c,p,r,sp):
    (x0,y0),(x1,y1)=p[0],p[-1];x,y=(x0+x1)/2,(y0+y1)/2;k=sp['col']
    if sp.get('round'):
        ink(c,blob([(x-r*1.5,y+r*.4),(x-r*1.2,y-r*.6),(x,y-r*1.15),(x+r*1.2,y-r*.6),(x+r*1.5,y+r*.4),(x,y+r*.8)]),k,5,tex=stripes('#000000',7,5,.35));line(c,[(x,y-r*1.1),(x+4,y+r*.7)],5)
        for i in range(7):a=-2.5+i*.32;X,Y=x+math.cos(a)*r*.5,y-r*1.0+math.sin(a)*r*.3;brush(c,[(X,Y),(X+math.cos(a)*34,Y-44),(X+math.cos(a)*60,Y-70)],11,2,YEL)
    else:
        ink(c,limb(p,[r*.5,r*.95,r*.7]),k,4.5,tex=stripes('#3a2a10',9,8,.8));
def spiderB(c,p,r,sp):
    (x0,y0),(x1,y1)=p[0],p[-1];x=(x0+x1)/2;y=min(y0,y1)
    ink(c,circ(x,max(y0,y1)+6,r*.9,r*.6),dk(sp['col'],.35),4.5,tex=fur('#000000',50,15))
def bell_(c,x,y,w,h,col='#8f7a3e',L=4.5):
    q=poly(spl([(x-w*.5,y+h),(x-w*.46,y+h*.35),(x-w*.3,y+h*.05),(x,y)],6)+spl([(x,y),(x+w*.3,y+h*.05),(x+w*.46,y+h*.35),(x+w*.5,y+h)],6));ink(c,q,col,L,.5,.45);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True)
    for u in(.3,.82):line(c,[(x-w*.6,y+h*u),(x+w*.6,y+h*u)],h*.07,dk(col,.4));line(c,[(x-w*.6,y+h*u),(x+w*.6,y+h*u)],h*.03,GLD)
    for d in(-1,0,1):
        for a in(0,1,2):c.drawCircle(x+d*w*.28+(a-1)*w*.06,y+h*.42,w*.02,P(GLD))
        cloud(c,x+d*w*.3,y+h*.6,w*.26,lt(col,.3),.9,INK,2)
    c.restore();ink(c,blob([(x-w*.12,y+4),(x-w*.1,y-h*.14),(x+w*.1,y-h*.14),(x+w*.12,y+4)]),GLD,L*.8)
def skirtghost(col):
    def f(c,p,r,sp):
        (x0,y0),(x1,y1)=p[0],p[-1]
        if y0<y1:x0,y0,x1,y1=x1,y1,x0,y0
        ink(c,blob([(x1-r*.7,y1),(x1+r*.7,y1),(x0+r*.6,(y0+y1)/2),(x0+r*1.2,y0-40),(x0+r*1.9,y0+10),(x0+r*.5,y0-8),(x0,y0+24),(x0-r*.7,y0-6),(x0-r*1.7,y0+18),(x0-r*1.1,y0-50),(x0-r*.6,(y0+y1)/2)]),col,4.5,tex=folds(dk(col,.6),12,.5,4))
    return f
H1=dict(hum=1);N=dict(hum=0)
def wt(col='#3f7f8c',cx=300,cy=560,w=460):return lambda c:water(c,cx,cy,w,col)
def aura(col,x=300,y=300,r=290,a=.35):return lambda c:glow(c,x,y,r,col,a)
Y={
'e0':dict(N,col='#6c737a',head='bulga',spine='#aab0b5',legc='#5d646b',tail='scale',hs=.85,tex=scales('#3b4046',26)),
'e1':dict(N,col='#d9dcd8',head='dog',ear=.1,snout=.6,tail='',hs=.95,eye='#58c7d8',muz='#8fa7b0',open=.45,cloth='#3c6f86',mark=1,wob=7),
'e2':dict(H1,col='#a9b58c',robe='#4f6a3c',head='ghost',fem=1,old=1,hairc='#c9ccb8',browc='#c9ccb8',hat='hood',hatc='#3f5a34',trim='#8fa860',grin=1,eye='#3f6a2a',wpn='lamp',cloth='#3c5230',hem=170,under='#c9c29a',belt='#7a5a2c',slv=1.2),
'e3':dict(N,col='#7c7f8a',head='bird',wing='#8d8f9c',leg='talon',tail='plume',hs=.9,tex=scales('#4c4f5a',22),hatc='#b08a3a',neck=1,hairc='#3a3c48'),
'e4':dict(H1,col='#b34a34',robe='#2c2024',bare=1,head='dok',horn=2,wpn='axe',grip=.25,trou='#3a2a2c',belt='#d19a3a',cloth='#7a2018',fur='#4a2a22',hairc='#1a1214',hem=70,beard=1),
'e5':dict(H1,col='#8c7a68',robe='#5d2f52',head='rat',hat='gat',tail='rat',bareleg=1,hem=40,fat=1.5,slv=1,under='#e8dcc0',belt=GLD,hs=1.2),
'e6':dict(N,col='#4b8a86',head='dragon',fin='#c9a03e',belly='#dfe0b8',mane='#d9e4d8',horn=0,hs=1.1,post=wt()),
'e7':dict(H1,col='#a77a3c',robe='#4a3a52',head='dok',horn=1,bare=1,cloth=0,trou='#5a4460',fat=1.15,hem=60,offs=2.6,hs=.01,belt=RED),
'e8':dict(N,col='#6fb0a4',head='dog',ear=.8,snout=1.1,wob=8,cloth='#2f6a66',tail='',eye='#eafff4',legc='#5a9a92',neck=1),
'e9':dict(H1,col='#d9c9a8',robe='#2a2436',head='ghost',hat='gwan',hatc=GLD,long=1,fem=1,mad=1,wing='#c9973f',wk='bird',wpn='gold',cloth='#4a3a5e',under='#c9973f',hem=150,slv=1.3,pre0=lambda c:moon(c,300,110,78)),
'b0':dict(N,col='#6b4c34',head='dok',horn=0,hairc='#3f6a3c',hs=1.15,tex=folds('#2c1c12',16,.7,4,1.5),tail='',wpn='lamp',wob=9,cloth='#4f7a3c',pre0=lambda c:leaves(c),legc='#5a3f2c',eye='#ffcf4a'),
'b1':dict(N,col='#a9cfd8',head='dok',horn=2,hornc='#e6fbff',hairc='#e9f4f4',wpn='club',spine='#dff6fb',hs=1.2,eye='#3fb8d8',wob=6,cloth='#4f8aa0',tail='',beard=1,tex=folds('#5a93a6',14,.5,4,1.2)),
'b2':dict(H1,col='#7fb0a0',robe='#23505a',head='ghost',fem=0,long=1,hairc='#1c3a3a',hat='gwan',hatc='#c9a24a',mad=1,eye='#ffdf5a',beard='m',tail='tent',wpn='trident',hem=130,under='#9ad0c0',belt='#c9a24a',slv=1.4,post=wt('#2f6f7c')),
'b3':dict(H1,col='#d8b296',robe='#a32a22',head='ghost',long=0,fem=0,hat='gat',hatc='#6a1c18',beard='l',mad=1,hairc='#1c1416',eye='#a8201a',wpn='bell',hem=190,fat=1.15,under='#1d1a22',cloth='#7a1a18',belt=GLD,slv=1.8,fire=('#7a1410','#e0402c','#ffd0a0'),cw=1.1),
'b4':dict(N,col='#d0a032',head='bug',body=bugB,leg='bug',wing='#e6dfa8',wk='bug',cloth='#a8882c',hs=1.0,legc='#8a6420'),
'b5':dict(N,col='#3f7f78',head='dragon',fin='#a8371f',belly='#e0d8a8',horn=1,hs=1.15,mane='#c9532c',body=lambda c,p,r,sp:ink(c,blob([(70,560),(110,470),(220,440),(300,470),(400,440),(500,480),(540,560),(300,590)]),'#37706a',5,tex=scales('#1c3f3c',30)),post=wt('#2f7080',300,566,520)),
'b6':dict(N,col='#4c3a34',head='ghost',hat='none',long=1,hs=.9,leg='bug',legc='#3a2a2c',body=spiderB,prehead=lambda c,x,y:bell_(c,x,y-215,210,190),skinh='#d9c9b0',mad=1),
'b7':dict(N,col='#4f8f8a',head='ghost',hat='helm',hatc='#33565a',flap='#2c4a4e',plume='#9fe0d4',beard='m',mad=1,long=1,hs=1.15,wpn='woldo',tail='plume',wing='#bfeee0',cloth='#2c5f62',eye='#eafff4',skinh='#a9cfc4',wob=8,rider=1,fem=0),
'b8':dict(H1,col='#3a2a4a',robe='#1c1626',head='shade',hs=1.1,hem=200,cloth='#2a1e3a',under='#6a4a7a',belt='#ffb84a',slv=1.9,fire=('#4a1c5a','#c97a2c','#ffe9a0'),pre0=lambda c:moon(c,300,95,92,'#120c18')),
'm0':dict(N,col='#d3a23a',head='boar',spine='#f0cf6a',hs=.85,cloth=RED,tail='',legc='#a87a28'),
'm1':dict(H1,col=SKN,robe='#7c3a22',head='ghost',long=0,fem=0,hat='bun',hatc='#a8371f',beard='s',grin=1,mad=1,hairc='#231a18',off='bow',cloth='#4a2a1e',hem=60,slv=.8,under='#d9c79a'),
'm2':dict(N,col='#ece6da',head='dog',ear=1.1,snout=1.0,tail='nine',hs=.9,eye='#e0662c',mark=1,legc='#d8cfc0',paw='#4a3a3a',wob=4),
'm3':dict(N,col='#7f9fb8',head='rat',wing='#56768f',wk='bat',leg='talon',legc='#3c4a5a',hs=1.5),
'm4':dict(H1,col='#b9d8dc',robe='#4f8296',head='ghost',long=1,fem=0,hat='bok',hatc='#2c5264',wpn='spear',grip=.2,cloth='#3a677a',hem=90,eye='#dffcff',hairc='#dfeaea',fur='#e9e6dc',under='#dfeef0'),
'm5':dict(N,col='#7f8a3a',head='toad',hs=.95,leg='',tex=spots('#3f4a1c',40,16),pre0=None,tail='',paw='#a8a04a'),
'm6':dict(N,col='#b06a62',head='worm',tex=stripes('#5a2a2c',16,6,.55),finside=0,hs=1.0),
'm7':dict(N,col='#b8532c',body=crabB,leg='bug',claw=1,wpn=None,legc='#8c3a1e'),
'm8':dict(N,col='#3a2624',head='dog',ear=.9,snout=1.05,tail='',spine='#e0662c',eye='#ffd24a',legc='#33201f',open=.5,mark=1,muz='#6a2a1c',ember=1,neck=1,tex=fur('#d8552a',110,20,.5)),
'm9':dict(H1,col='#7a9a5a',robe='#3a4a5c',bare=1,head='dok',one=1,horn=1,wing='#3c4f62',wk='bat',tail='rat',hem=30,fire=1,trou='#4a3f5a',fat=1.0,hs=1.25,belt=YEL,bareleg=1),
'm10':dict(H1,col='#b8c0a0',robe='#8c2f24',arm='#6a2a22',pauld='#b8862f',head='ghost',long=0,fem=0,hat='helm',hatc='#5a4a3c',flap='#6a2a22',plume=RED,eye='#8fffe0',mad=1,beard='s',wpn='woldo',shield='#7a4a28',cloth='#3a1c1c',hem=70),
'm11':dict(H1,col='#b8c0a0',robe='#3d5a48',head='ghost',long=0,fem=0,hat='jeonrip',hatc='#2c3a30',eye='#8fffe0',beard='m',wpn='bow',cloth='#2c4234',hem=60,belt='#6a3a22'),
'm12':dict(H1,col='#d09a70',robe='#3a3350',head='ghost',long=0,fem=0,old=1,hat='satgat',beard='l',beardc='#d8d0c0',hairc='#b8b0a4',browc='#d8d0c0',grin=1,eye='#1f6f86',fire=1,aw='lamp',awrot=90,cloth='#2a2440',hem=110,slv=1.5,belt='#4fc3c8'),
'm13':dict(N,col='#7a6a5c',head='rat',tail='rat',hs=.9,legc='#6a5a4e',paw='#d79a8c',wob=6),
'm14':dict(N,col='#8a5a26',head='bug',body=bugB,round=1,leg='bug',legc='#5a3a1a',cloth=0,hs=.85),
'm15':dict(H1,col='#8a8fb0',robe='#2c2844',head='ghost',long=1,fem=0,hat='paer',hatc='#6a5a8a',mask='#1c1830',eye='#f8e36a',mad=1,wpn='sword',off='dagger',offrot=-80,cloth='#4a3a72',hem=50,slv=.8,belt='#f2c637'),
'm16':dict(N,col='#6f7f72',head='turtle',hs=.85,shell=shellT('#4a525a'),legc='#64746a',tex=scales('#39463e',26),post=wt('#4a8088',300,566,520)),
'm17':dict(N,col='#4a5a8c',head='fish',fin='#8fc8f0',belly='#c9d4e8',hs=1.1,tex=spots('#1c2444',40,12),post=lambda c:(wt('#3a5a90')(c),bolts(c))),
'm18':dict(H1,col='#bfe0dc',robe='#7fb8bc',head='ghost',long=1,hat='none',eye='#1c4a5a',body=skirtghost('#6aa8b0'),cloth='#16343e',slv=1.4,under='#e6f6f0',hs=1.15,post=wt('#4a8fa0')),
'm19':dict(H1,col='#d9a868',robe='#3f7a63',head='puppet',hat='bun',wpn='sword',cloth=RED,hem=60,slv=1.1,sleeve='#d39a35',under='#e9dcc0',belt=RED,clawed=0,strings=1),
'm20':dict(N,col='#5a3f4a',head='rat',wing='#7a4a5c',wk='bat',leg='talon',legc='#2c2226',hs=1.5),
'm21':dict(H1,col='#c98b4a',robe='#4a3a2c',bare=1,head='dok',horn=1,hat=None,beard=1,fat=1.5,wpn='hammer',hem=40,trou='#3a4a5c',hs=1.25,hairc='#3a2014',belt=GLD),
'm22':dict(H1,col='#1a1a22',robe='#2c3a5a',arm='#33456a',stud='#c9ccd0',pauld='#5a6a8a',head='ghost',skinh='#15141c',long=0,hat='helm',hatc='#3a4660',flap='#2c3a5a',plume='#1a1a22',eye='#6ad8ff',mad=1,wpn='sain',shield='#3a3f4c',cloth='#1e2840',hem=80,hollow=1,fem=0),
'm23':dict(H1,col='#e9e6da',robe='#8fb0a0',head='egg',hat='gat',off='bow',cloth='#5f8a7c',hem=120,slv=1.2,under='#f2f4e8',belt='#4f7a6c',trou='#cfd8cc'),
'm24':dict(N,col='#26222e',head='crow',wing='#2c2838',tail='plume',cloth='#1a1722',tat=1,hs=1.35,tex=fur('#000000',90,18,2.5),crows=1),
'm25':dict(H1,col='#cbb5a0',robe='#1e1c26',head='ghost',long=0,fem=0,hat='jeongja',beard='m',mad=1,eye='#c8302a',wpn='bell',fire=('#5a0f18','#d8302c','#ffc9a0'),cloth='#14121a',hem=180,slv=1.7,under='#a8301f',belt='#a8301f'),
'm26':dict(N,col='#b8502a',head='dragon',wing='#d88a3a',wk='bat',tail='scale',ember=1,hs=.95,tex=scales('#5a1c10',22),neck=1,horn=1,mane='#f0b04a',legc='#a04424',gw=1.0),
'orc':dict(H1,col='#5f8a9a',robe='#7a4a2c',bare=1,head='dok',horn=1,wpn='club',hem=50,fur='#c98236',trou='#4a3528',fat=1.25,belt='#2b2322',hs=1.2,cloth='#5a3a24'),
'skeleton':dict(H1,col='#e6dcc4',robe='#6a5a4a',head='skull',hat='jeonrip',hatc='#4a2a26',wpn='sword',shield='#6a4a30',hem=70,cloth='#4a3c34',slv=.9,arm='#5a4438',trou='#8a7c66',under='#b8a88a'),
'undead':dict(H1,col='#b3bfa8',robe='#8a8a7c',head='ghost',long=1,fem=0,hat='sangtu',beard='s',eye='#c03a2c',wpn='sword',grip=.15,hem=120,cloth='#6a6a60',under='#c9c8b4',belt='#5a5648',hairc='#2a2826'),
}
L_=lambda q,**k:dict({a:b for a,b in q.items() if a not in('skin','wpn')},hum=1,col=q.get('skin',SKN),head='ghost',**k)
def lord(n,w,**k):
    q=LORDS_[n];d=dict(hum=1,col=q.get('skin',SKN),head='ghost',wpn=w,cloth=q.get('cape'),hem=180,tat=0);d.update({a:b for a,b in q.items() if a not in('skin','wpn','hem','slv','fat','cape','belt')});d['belt']=q['belt'];d['fem']=q.get('fem',0);d['long']=q.get('long',0);d['arm']=q.get('armor');d.pop('armor',None);d.update(k);return d
import cast;LORDS_=cast.LORDS
Y['valtor']=lord('valtor','ice',slv=1.4,cw=1.1);Y['dragan']=lord('dragan','hammer',fat=1.3,hem=110,grip=.05);Y['godric']=lord('godric','axe',fat=1.15,hem=130,grip=.1)
Y['nera']=lord('nera','bell',fem=1,slv=1.7,hem=210,grip=.5);Y['edelbar']=lord('edelbar','gold',hem=190,grip=0.0)
def moon(c,x,y,r,col='#1a1422'):
    glow(c,x,y,r*1.9,'#f2b84a',.7);c.drawCircle(x,y,r,P('#f4cf6a'));c.drawCircle(x+r*.12,y+r*.04,r*.86,P(col));c.drawPath(circ(x,y,r),P(INK,1,4))
def leaves(c):
    for x0,x1,y1 in((300,120,40),(300,210,10),(300,400,10),(300,490,50)):ink(c,limb([(300,170),((x0+x1)/2,90),(x1,y1)],[17,11,5]),'#5a3f2c',4)
    for X,Y_ in((110,46),(180,24),(250,30),(350,24),(420,26),(500,60),(150,80),(460,90)):ink(c,blob([(X-46,Y_+12),(X-26,Y_-22),(X+12,Y_-28),(X+46,Y_),(X+24,Y_+24),(X-20,Y_+26)]),rnd.choice(['#4f7a3c','#3f6a3c','#6a8a3c']),3.4,tex=spots('#2c4a24',16,8))
    for X in(170,300,420):brush(c,[(X,60),(X+6,100),(X-4,140)],8,2,rnd.choice([RED,JJ,YEL]))
def bolts(c):
    for x,y in((90,120),(500,200),(120,400)):c.drawPath(poly([(x,y),(x+26,y+34),(x+8,y+38),(x+40,y+84)],False),P('#dff6ff',1,7));c.drawPath(poly([(x,y),(x+26,y+34),(x+8,y+38),(x+40,y+84)],False),P('#6ab8ff',.8,3))
