from scenery import *
from cast import *
import sys,os
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
W,HH=760,1140
S_=STORY;hero=S_['recruit'];boss_=S_['hero'];men=S_['mentor'];boy=S_['boy']
def F(c,sp,x,y,h,pose='stand',f=1,view='q',**k):figure(c,x,y,h,dict(sp,**k),pose,f,view)
def base(c,sk,gy=640,gk='dirt',gc='#6d5f4a',mt=(('#4d5f62',520,210),('#3a4a4a',610,170)),seed=1,moon_=None,fogc=None):
    sky(c,W,HH,sk)
    if moon_:themoon(c,*moon_)
    for i,(k,y,h) in enumerate(mt):mount(c,W,y,h,k,4+i,seed+i,fogc)
    ground(c,W,gy,HH-gy,gc,gk,seed)
B_,L_2,Sh=MEM[11],MEM[13],MEM[12]
def s01(c):
    base(c,'night',650,moon_=(590,150,52));wall(c,-20,250,660,70);wall(c,510,790,660,70);gate(c,380,670,330,420,1);sotdae(c,130,800,520);[lantern(c,x,y,17,3) for x,y in((262,330),(500,330))];F(c,men,470,900,350,'stand',-1);F(c,hero,250,930,320,'hold',1,armor=None,wpn=None);F(c,Sh,640,880,270,'stand',-1);pine(c,720,820,420,f=-1)
def s02(c):
    base(c,'dusk',560,'dirt','#74614a');hanok(c,160,610,320,250);hanok(c,600,600,340,260);stall(c,120,760,1.7);stall(c,660,750,1.6,GRN)
    yk(c,'m9',420,640,.62,-1);[ink(c,circ(x,y,40,14),'#3a3a40',3) for x,y in((300,380),(470,330),(560,420))];F(c,hero,330,930,360,'guard',1,shield='#8c5a2a');F(c,S_['woman'],130,960,300,'hold',1);F(c,Sh,210,1000,280,'run',1);petals(c,W,HH)
def s03(c):
    base(c,'fog',640,'dirt','#4f5a44',mt=(('#5f7468',520,160),),moon_=(600,140,40));[pine(c,x,y,h) for x,y,h in((70,760,640),(690,740,700),(250,660,430),(520,650,420))];pine(c,400,830,620)
    for i,k in enumerate((RED,YEL,JJ,WHT,GRN)):brush(c,[(408,520),(452+i*9,560+i*6),(440+i*16,640+i*12)],10,2,k)
    F(c,B_,210,950,330,'point',1,wpn=None);F(c,hero,570,980,320,'hold',-1,wpn='lamp');mist(c,W,700)
def s04(c):
    base(c,'night',640,mt=(('#33474e',520,190),));hanok(c,380,700,640,470,lit=0,broken=1);fire(c,0,-300);jars(c,660,780,1.7);wall(c,-20,120,760,80);ink(c,poly([(330,900),(430,890),(440,960),(340,970)]),'#e5d6b0',3);ink(c,poly([(362,912),(402,908),(406,944),(366,948)]),RED,2.5);F(c,L_2,180,980,330,'hold',1,wpn='lamp');F(c,hero,590,990,330,'kneel',-1,wpn=None);mist(c,W,760,3)
def s05(c):
    base(c,'dusk',620,'dirt','#5a5a40');[pine(c,x,y,h) for x,y,h in((60,720,600),(710,720,640))];rocks(c,620,760,2.2);yk(c,'orc',450,870,1.05,1);F(c,hero,240,930,350,'run',1,wpn=None);F(c,B_,90,960,300,'bow',1,wpn='bow');petals(c,W,HH)
def s06(c):
    base(c,'snow',640,'snow','#c9d3d6',mt=(('#8fa6b2',500,260),('#6f8894',620,200)));[pine(c,x,y,h,'#4a6a5c',1,1) for x,y,h in((90,760,520),(680,740,560))];[c.drawPath(circ(300+i*22,1060-i*52,11-i*.7,6),P('#6f8590')) for i in range(9)];F(c,men,300,830,330,'stand',1,'back');F(c,hero,500,960,340,'hold',-1);snowfall(c,W,HH)
def s07(c):
    base(c,'snow',900,'snow','#aebec4',mt=(('#8299a5',480,250),));c.drawRect(skia.Rect.MakeXYWH(0,760,W,400),P('#22343c'));ink(c,poly([(-10,760),(330,740),(350,800),(300,1150),(-10,1150)]),'#7f8a8c',4,tex=folds('#2c3a40',10,.5,5));ink(c,poly([(560,770),(790,750),(790,1150),(600,1150)]),'#7f8a8c',4,tex=folds('#2c3a40',8,.5,5))
    line(c,[(-10,700),(200,690),(340,720)],9,'#5a3a24');[line(c,[(30+i*70,756),(30+i*70,696)],7,'#5a3a24') for i in range(5)];F(c,S_['soldier'],440,990,300,'over',-1,wpn=None,hat='none');line(c,[(290,760),(360,800),(430,800)],6,'#e9dcc0');F(c,hero,250,762,300,'kneel',1,wpn=None);F(c,Sh,110,758,270,'run',1);snowfall(c,W,HH);mist(c,W,1060,6)
def s08(c):
    base(c,'snow',640,'snow','#bccace',mt=(('#7f97a4',500,230),));yk(c,'m2',470,650,1.0,1);F(c,LORDS['valtor'],600,960,370,'guard',-1);F(c,hero,190,960,340,'guard',1);snowfall(c,W,HH,220)
def s09(c):
    base(c,'inside',650,'wood','#6a4a30',mt=());[ink(c,poly([(60+i*220,120),(240+i*220,120),(240+i*220,520),(60+i*220,520)]),'#e9cf94',4) for i in range(3)];[line(c,[(60+i*36,120),(60+i*36,520)],4,'#4a2c1a') for i in range(19)];[line(c,[(40,120+i*50),(720,120+i*50)],4,'#4a2c1a') for i in range(9)];F(c,men,530,860,400,'point',-1,wpn=None);F(c,hero,210,870,370,'hold',1,wpn=None);table(c,380,930,420,0);ink(c,poly([(220,905),(540,905),(560,880),(210,880)]),'#e8d9ae',3);line(c,[(470,690),(340,890)],9,'#4a2c1a');lantern(c,380,230,34,4)
def s10(c):
    base(c,'snow',700,'snow','#c2ced1',mt=(('#8fa6b2',480,240),));wall(c,-20,780,760,150,snow=1);sotdae(c,210,640,470);F(c,LORDS['valtor'],540,980,380,'kneel',-1,wpn=None);ink(c,poly([(400,800),(450,792),(456,850),(408,856)]),'#eadcb4',3);c.drawRect(skia.Rect.MakeXYWH(416,812,24,24),P(RED));F(c,hero,260,980,360,'stand',1);snowfall(c,W,HH)
def s11(c):
    base(c,'fog',560,'water','#4a6a60',mt=(('#6a8478',500,140),));[reeds(c,x,y,1.5) for x,y in((40,700),(720,690),(120,1060),(660,1080))]
    for x,y in((180,640),(560,620),(640,780),(110,820),(420,600),(300,1010),(560,1020)):c.save();c.translate(x,y);c.scale(.5,.5);drawhat(c,'gat',None,5,0,lambda *a:None);c.restore();c.drawPath(circ(x,y-10,50,7),P('#cfe0d0',.35,3))
    boat(c,390,880,1.7);F(c,L_2,290,860,300,'hold',1,wpn='lamp');F(c,hero,480,860,320,'guard',1,wpn='bell');mist(c,W,620,6)
def s12(c):
    base(c,'night',520,'water','#2f5660',mt=(('#3a5560',480,150),),moon_=(130,130,44));giwa(c,130,640,300,110);giwa(c,640,700,340,120);bellhouse(c,420,800,300,430);boat(c,240,950,1.3);F(c,B_,160,930,290,'point',1,wpn=None);F(c,hero,300,930,300,'hold',1,wpn=None);line(c,[(330,800),(352,770)],6,GLD);mist(c,W,700,4)
def s13(c):
    base(c,'fog',640,'stone','#5d665c',mt=(('#6a8478',520,150),));[figure(c,90+i*118,790-(i%2)*30,300,dict(S_['ghost']),'stand',1 if i<3 else -1) for i in range(6)];glow(c,380,600,420,'#a8e0d4',.35);F(c,men,250,1000,370,'stand',1,'back');F(c,hero,500,1010,350,'hold',-1,'back');mist(c,W,820,5,'#bfe0d6')
def s14(c):
    base(c,'red',660,'stone','#4a3a36',mt=());bellhouse(c,380,720,560,560,bell=0);glow(c,400,520,300,'#e0402c',.5);yk(c,'b3',430,830,.95,-1);[F(c,S_['ghost'],x,y,240,'stand',f) for x,y,f in((90,860,1),(680,850,-1))];F(c,men,190,1020,360,'guard',1)
def s15(c):
    base(c,'night',820,'water','#33606a',mt=(('#2c424a',480,200),));ink(c,poly([(-10,620),(300,600),(330,660),(300,1150),(-10,1150)]),'#6d6a5c',4,tex=folds('#25221c',10,.5,5));ink(c,poly([(500,640),(790,600),(790,1150),(540,1150)]),'#6d6a5c',4,tex=folds('#25221c',10,.5,5));
    for i in range(6):brush(c,[(330+i*34,500),(340+i*32,760),(320+i*40,1140)],44,20,['#4f8a94','#8fc0c4','#dcecea'][i%3])
    F(c,men,420,820,430,'over',1,'back',wpn='axe');F(c,hero,130,980,290,'run',-1);F(c,Sh,650,960,260,'run',1);water(c,420,1080,700)
def s16(c):
    base(c,'dawn',660,'dirt','#6a5c48',mt=(('#5a6068',520,170),));pine(c,90,780,520);rocks(c,640,800,1.6);[ink(c,limb([(300+d*50,900),(300-d*30,880)],[8,7]),'#3a2a22',3) for d in(-1,1)];brush(c,[(300,860),(310,780),(290,700)],20,3,'#d8d2c4',.5);ink(c,circ(470,900,30,14),WHT,3);ink(c,circ(470,888,23,12),'#f6f0e0',2);c.save();c.translate(560,870);c.scale(.55,.55);drawhat(c,'gat',None,5,0,lambda *a:None);c.restore();F(c,hero,400,1010,370,'kneel',1,wpn=None);F(c,Sh,150,980,300,'stand',1)
def s17(c):
    base(c,'dawn',640,'dirt','#74664e',mt=(('#6a6a70',520,160),));sotdae(c,660,740,480);[F(c,m,x,y,h,'hold',f,wpn=None) for m,x,y,h,f in((MEM[0],90,850,290,1),(B_,210,820,290,1),(MEM[5],620,850,310,-1),(Sh,520,800,260,-1))];F(c,hero,380,960,400,'hold',1,wpn='bell',hat='gat');F(c,L_2,590,1000,330,'hold',-1,wpn=None);[brush(c,[(408,690),(430+i*10,740+i*8),(424+i*14,800)],7,2,k) for i,k in enumerate((RED,YEL,JJ,WHT,GRN))]
def s18(c):
    base(c,'dusk',640,'dirt','#675a48');hanok(c,400,760,660,520,broken=1);wall(c,-20,150,800,90);sotdae(c,160,860,560);F(c,B_,270,980,310,'point',1,wpn=None);F(c,boss_,520,1000,370,'stand',-1);maple(c,710,860,420);petals(c,W,HH)
def s19(c):
    base(c,'red',680,'stone','#54403a',mt=(('#3c2428',520,220),));c.save();c.translate(60,250);c.scale(1.05,1.05);c.drawImage(skia.Image.open('/tmp/dragon.png'),0,0);c.restore();[c.drawPath(circ(60+i*24,905+i*5,14,8),P('#9aa0a6',1,6)) for i in range(8)];F(c,boss_,560,1030,350,'guard',-1);F(c,Sh,690,1000,270,'stand',-1);petals(c,W,HH,50,('#ffb03a','#e0502a'))
def s20(c):
    base(c,'inside',680,'dirt','#4a382c',mt=());hearth(c,560,700);F(c,S_['smith'],480,960,390,'over',-1,wpn='hammer');F(c,boss_,160,980,380,'stand',1,wpn=None);anvil(c,330,960);c.save();c.translate(330,880);weapon(c,'sain',-90,0,90,2,2,'#ffb03a');c.restore();petals(c,W,HH,40,('#ffb03a','#ff7a2a'))
def hearth(c,x,y):
    ink(c,blob([(x-170,y),(x-150,y-210),(x-60,y-300),(x+80,y-300),(x+190,y-200),(x+200,y)]),'#6a5a50',4,tex=rock_);ink(c,blob([(x-80,y),(x-80,y-110),(x,y-160),(x+80,y-110),(x+80,y)]),'#e8702a',4);flame(c,x,y-50,60,('#c8401c','#f0942c','#ffeaa0'));glow(c,x,y-80,360,'#ff8a2a',.5)
def rock_(c,b):
    for i in range(30):X,Y_=rnd.uniform(b.left(),b.right()),rnd.uniform(b.top(),b.bottom());c.drawPath(circ(X,Y_,24,13),P(INK,.5,2.4))
def anvil(c,x,y):ink(c,poly([(x-46,y),(x+46,y),(x+34,y-40),(x-34,y-40)]),'#6a4a30',3.4);ink(c,poly([(x-96,y-78),(x+60,y-78),(x+60,y-58),(x+28,y-40),(x-30,y-40),(x-44,y-58)]),'#565c64',3.4,.4,.5)
def s21(c):
    base(c,'inside',640,'wood','#64452e',mt=());[lantern(c,x,170,30,4) for x in(130,380,630)];ls=[LORDS[k] for k in('valtor','dragan','godric','nera','edelbar')];[F(c,q,90+i*146,760+(abs(i-2)*-24),330,'hold',1 if i<2 else -1,wpn=None) for i,q in enumerate(ls)];table(c,380,900,600,0);[(ink(c,poly([(140+i*110,884),(200+i*110,884),(206+i*110,862),(146+i*110,862)]),'#eadcb4',2.6),c.drawRect(skia.Rect.MakeXYWH(166+i*110,866,14,14),P(RED))) for i in range(5)];F(c,boss_,380,1090,300,'stand',1,'back',wpn=None)
def s22(c):
    base(c,'dusk',560,'dirt','#6a5a46',mt=(('#4d5f62',480,200),));palace(c,400,520,420,330);q=blob([(330,1140),(300,900),(420,760),(330,640),(380,560),(430,560),(420,640),(540,760),(480,900),(600,1140)]);c.drawPath(q,P('#a08a66',.8));[(line(c,[(x,y),(x,y-h)],5,'#4a2c1c'),lantern(c,x+h*.16,y-h*.86,h*.13,3)) for x,y,h in((270,1000,230),(640,1010,240),(290,800,160),(570,800,160),(300,680,100),(470,670,100))];F(c,boss_,430,1010,330,'stand',1,'back');F(c,L_2,560,1060,300,'stand',-1,'back')
def s23(c):
    base(c,'dusk',640,'stone','#645c50',mt=());gate(c,390,670,560,560);[sotdae(c,x,y,h) for x,y,h in((130,820,390),(600,800,370),(400,960,430))];F(c,Sh,210,1010,290,'run',1);F(c,boss_,580,1040,350,'point',-1,wpn=None)
def s24(c):
    base(c,'red',720,'wood','#4a3026',mt=());throne(c,400,700,1.35);glow(c,400,380,330,'#ff3a2a',.55);ink(c,poly([(300,300),(500,300),(500,470),(300,470)]),RED,5);c.drawRect(skia.Rect.MakeXYWH(322,322,156,126),P('#f2c9a0',.9,7));[line(c,[(350+i*50,336),(350+i*50,434)],9,'#f2c9a0') for i in range(3)];brush(c,[(500,300),(410,380),(440,430),(330,470)],12,2,'#fff0c0');F(c,S_['minister'],610,1000,350,'cast',-1);F(c,boss_,230,1010,380,'slash',1)
def s25(c):
    base(c,'dawn',700,'stone','#8a7a62',mt=(('#7a7480',500,180),),moon_=None);hanok(c,520,720,560,440,dan=1);sotdae(c,130,830,600);F(c,dict(boss_,hat='gat',robe='#8c2f24',vest='#1f4a63'),340,1000,390,'stand',1,wpn=None);F(c,boy,560,1010,260,'over',-1,wpn='sain');petals(c,W,HH,30)
def s26(c):
    base(c,'inside',680,'wood','#5a3f2a',mt=());[ink(c,poly([(60+i*170,660),(210+i*170,660),(210+i*170,300+j*0),(60+i*170,300)]),'#6a4a30',4) for i in range(4) for j in(0,)];[line(c,[(50,300+k*120),(730,300+k*120)],10,'#3a2418') for k in range(4)];glow(c,560,300,320,'#ffe2a0',.5);ink(c,poly([(330,940),(450,930),(470,970),(320,980)]),'#cdb98a',3);[c.drawPath(circ(350+i*16,962-(i%2)*8,6,3.6),P('#fffbe8')) for i in range(7)];F(c,boy,530,1000,270,'kneel',-1,wpn=None);F(c,boss_,200,1000,390,'stand',1,wpn=None)
def s27(c):
    base(c,'day',560,'dirt','#8a7a5c',mt=(('#7f9492',480,200),('#62786e',560,140)));[pine(c,x,y,h) for x,y,h in((80,720,500),(690,690,520))];[c.drawPath(circ(360+math.sin(i)*40,1100-i*50,20-i*1.3,8-i*.4),P('#f6f2e4',.95)) for i in range(12)];cart(c,500,640,.7);F(c,B_,210,960,320,'kneel',1,wpn=None);F(c,boss_,560,1000,360,'point',-1,wpn=None)
def s28(c):
    sky(c,W,HH,'inside');ground(c,W,620,520,'#5a4634','dirt');glow(c,380,700,520,'#ffb04a',.5);fire(c,390,830,1.5);[F(c,boy,x,y,h,'sit',f,wpn=None,robe=k) for x,y,h,f,k in((210,860,210,1,'#c9a878'),(300,930,220,1,'#8fa08a'),(520,920,210,-1,'#b88a6a'))];F(c,S_['refugee'],610,930,330,'hold',-1,wpn=None);table(c,390,1010,260);cave(c,W,HH);F(c,boss_,120,1060,350,'hold',1,wpn=None)
def s29(c):
    base(c,'day',600,'dirt','#87785a',mt=(('#7f9492',500,200),));cart(c,560,760,1.4);F(c,S_['soldier'],430,970,370,'point',-1,wpn=None,hat='bun',hatc='#5f8fa6');brush(c,[(332,712),(318,740),(330,770)],10,3,'#2f6fa8');F(c,boss_,170,980,380,'point',1,wpn=None);maple(c,690,720,420)
def s30(c):
    base(c,'dusk',640,'dirt','#7a6a50',mt=());gate(c,390,680,560,540,1);table(c,380,900,680);[F(c,m,x,830,260,'hold',f,wpn=None) for m,x,f in((S_['villager'],90,1),(S_['woman'],210,1),(S_['refugee'],540,-1),(S_['villager'],670,-1))];F(c,boy,310,1040,280,'hold',1,wpn=None);F(c,boss_,490,1060,360,'hold',-1,wpn=None);[lantern(c,x,360,18,3) for x in(180,300,480,600)]
def s31(c):
    base(c,'dawn',520,'water','#5f8f94',mt=(('#7a8890',480,180),));[giwa(c,x,y,w,w*.36) for x,y,w in((130,640,300),(420,600,260),(660,700,320))];F(c,boss_,360,960,380,'point',1,wpn=None);line(c,[(320,800),(180,700),(120,640)],8,'#e9dcc0');F(c,Sh,110,590,210,'point',1,wpn=None);well(c,600,860,1.3);F(c,boy,600,850,200,'over',-1,wpn=None);water(c,380,960,760,'#4f8a94',12);water(c,380,1060,800,'#3f7680',10)
def s32(c):
    base(c,'inside',700,'water','#3f6a70',mt=());ink(c,poly([(60,140),(700,140),(700,720),(60,720)]),'#c9b48a',4,tex=folds('#8a744a',16,.3,4));[pine(c,x,640,300,'#5a7a5a') for x in(200,560)];themoon(c,380,260,40,0);c.drawRect(skia.Rect.MakeXYWH(60,480,640,10),P('#4a6a6a',.9));c.drawRect(skia.Rect.MakeXYWH(60,490,640,230),P('#4a6a6a',.25));F(c,L_2,530,980,350,'point',-1,wpn=None);F(c,boss_,230,1000,380,'hold',1,wpn='lamp')
def s33(c):
    base(c,'day',600,'dirt','#7f7a54',mt=(('#7f9492',500,190),));[brush(c,[(380+d*20,600),(380+d*130,800),(380+d*330,1130)],50,16,'#5f9aa4') for d in(-1,1)];brush(c,[(380,600),(400,820),(380,1100)],30,6,'#8fc0c4',.7);F(c,LORDS['valtor'],560,940,360,'point',-1,wpn=None);F(c,boss_,220,960,370,'hold',1,wpn=None);line(c,[(250,980),(240,760)],9,'#7a4a2c');ink(c,poly([(214,980),(276,980),(262,1040),(228,1040)]),'#8a8f94',3)
def s34(c):
    base(c,'fog',640,'water','#4a6a6c',mt=(('#62786e',500,180),));X,Y_=500,560;c.drawPath(circ(X,Y_,210),P(INK,1,40));c.drawPath(circ(X,Y_,210),P('#7a4a2c',1,30));[ink(c,limb([(X,Y_),(X+math.cos(a)*230,Y_+math.sin(a)*230)],[10,13]),'#8a4a2a',3.4) for a in [i*.785+.2 for i in range(8)]];ink(c,circ(X,Y_,38),'#a0522c',4);line(c,[(300,900),(420,720),(500,560)],9,'#e9dcc0');[F(c,m,x,y,h,'point',1,wpn=None) for m,x,y,h in((B_,90,970,300),(Sh,190,990,270),(boss_,300,1020,360))]
def s35(c):
    base(c,'dusk',680,'water','#3f7680',mt=(('#4d5f62',480,210),));[ink(c,poly([(240-i*16,720+i*46),(560+i*16,720+i*46),(570+i*18,766+i*46),(230-i*18,766+i*46)]),mix('#9a927e','#5a564a',i/9),3) for i in range(8)];[brush(c,[(x,500),(x+d*10,760),(x+d*30,1130)],60,30,k) for x,d,k in((110,-1,'#5f9aa4'),(50,-1,'#9fcacc'),(660,1,'#5f9aa4'),(720,1,'#9fcacc'))];F(c,boss_,400,860,380,'slash',1,wglow='#ffb03a');[c.drawPath(circ(x,y,20,12),P('#8a8f94',1,8)) for x,y in((560,560),(600,520),(520,600),(300,640),(260,600))]
def s36(c):
    sky(c,W,HH,'night');mount(c,W,300,160,'#33474e');[ink(c,poly([(150+i*14,1100-i*70),(620-i*14,1100-i*70),(606-i*14,1030-i*70),(164+i*14,1030-i*70)]),mix('#4a4a44','#8a8474',i/8),3.4) for i in range(7)];ink(c,poly(spl([(230,620),(240,420),(380,300),(520,420),(530,620)],8)),'#f0c46a',5);glow(c,380,480,340,'#ffc45a',.5);bellmark(c,380,450,54,RED);F(c,boss_,300,930,350,'stand',1,'back');F(c,B_,490,960,320,'stand',-1,'back');cave(c,W,HH)
def s37(c):
    base(c,'inside',700,'stone','#4f4a42',mt=());glow(c,400,500,460,'#ffc45a',.35);ink(c,poly([(160,820),(600,820),(570,740),(190,740)]),'#7a756a',4);line(c,[(610,760),(540,360)],16,'#5d3a20');[bell_(c,220+i*50,680,38,46,L=3) for i in range(7)];[brush(c,[(220+i*50,672),(230+i*50,640),(214+i*50,620)],6,1,[RED,YEL,JJ,WHT,GRN,PUR,RED][i]) for i in range(7)];F(c,boss_,240,1040,380,'kneel',1,wpn=None,hat='none');F(c,L_2,560,1040,340,'hold',-1,wpn='lamp')
def s38(c):
    base(c,'inside',760,'stone','#4f4a42',mt=());ink(c,poly([(40,110),(720,110),(720,780),(40,780)]),'#cdb07a',5,tex=folds('#8a6a3a',18,.35,4));c.save();c.translate(70,160);c.scale(.85,.85);c.drawImage(skia.Image.open('/tmp/dragon.png'),0,0,skia.SamplingOptions(),skia.Paint(Alphaf=.85));c.restore();bigbell(c,590,400,170,200);F(c,B_,180,1030,320,'hold',1,wpn='lamp');F(c,boss_,500,1050,370,'stand',-1,'back')
def s39(c):
    base(c,'night',720,'stone','#4a4a48',mt=());bigbell(c,470,140,480,620,1,'#7fd6c8');F(c,L_2,200,960,390,'hold',1,wpn=None,closed=1);F(c,boss_,620,1020,360,'stand',-1,wpn=None);[brush(c,[(500+i*20,560+i*18),(430-i*30,520-i*40),(330-i*20,500-i*50)],5,1,'#dff6ee',.7) for i in range(4)]
def s40(c):
    base(c,'inside',740,'dirt','#4a382c',mt=());bigbell(c,500,130,400,520,2,'#ff9a3a');hearth(c,120,760) if 0 else 0;anvil(c,330,960);c.save();c.translate(330,880);weapon(c,'sain',-90,0,90,2,2,'#ffb03a');c.restore();F(c,S_['smith'],180,980,390,'over',1,wpn='hammer');F(c,boss_,600,1020,370,'hold',-1,wpn=None);petals(c,W,HH,70,('#ffb03a','#ff7a2a'))
def s41(c):
    base(c,'violet',560,'dirt','#3a3446',mt=(('#3a3052',480,210),),moon_=(600,130,46));[flame(c,x,y,r) for x,y,r in [(60+i*52+(j%2)*26,520+j*46,10+j*3.6) for j in range(5) for i in range(14)]];wall(c,-20,780,980,190);F(c,boss_,300,890,360,'stand',1,'back');F(c,Sh,520,880,280,'point',-1,'back',wpn=None)
def s42(c):
    base(c,'dusk',760,'stone','#5a5046',mt=(('#4d5f62',520,220),));ink(c,circ(470,520,190),'#8c2f22',6);ink(c,circ(470,520,160),'#ecdcb4',5,.2,.3);c.drawPath(skia.Op(circ(470,520,76),skia.Path(),skia.PathOp.kUnion_PathOp),P(RED));c.drawPath(poly(spl([(394,520),(432,486),(470,520),(508,554),(546,520)],8)+spl([(546,520),(520,574),(470,596),(420,574),(394,520)],8)),P(JJ));[c.drawCircle(470+math.cos(a)*175,520+math.sin(a)*175,7,P(GLD)) for a in [i*.35 for i in range(18)]];[line(c,[(470+d*150,660),(470+d*190,900)],16,'#6a3c24') for d in(-1,1)];F(c,boy,230,980,310,'over',1,wpn='club',ws=.7);giwa(c,400,150,760,200)
def s43(c):
    base(c,'inside',640,'wood','#64452e',mt=());[F(c,LORDS[k],90+i*148,790,350,'hold',1 if i<2 else -1,wpn=None) for i,k in enumerate(('valtor','dragan','godric','nera','edelbar'))];table(c,380,920,640,0);cols=('#cfe0e4','#4c4e58','#9c3a1e','#4c2a58','#b08a46')
    for i,k in enumerate(cols):
        x=260+i*60;ink(c,limb([(x-(2-i)*-60-((i-2)*0),800 if i!=2 else 790),(x,880)],[20,15]),k,3.4);ink(c,circ(380+(i-2)*20,888-abs(i-2)*4,15,12),SKN,3)
    lantern(c,380,200,40,4)
def s44(c):
    base(c,'night',700,'dirt','#3c4438',mt=(('#2c424a',480,210),),moon_=(150,140,40));[pine(c,x,y,h) for x,y,h in((650,800,720),(60,760,520))];F(c,B_,300,980,390,'bow',1,wpn='bow');flame(c,560,380,30,('#a8371f','#e8842c','#ffe29a'));glow(c,560,380,260,'#ffb04a',.5);brush(c,[(400,640),(480,500),(548,400)],5,1,'#ffe0a0',.8);cart(c,580,900,.8);F(c,L_2,690,980,260,'run',1)
def s45(c):
    base(c,'snow',820,'water','#3f6270',mt=(('#7f97a4',480,250),));ink(c,poly(spl([(-10,820),(380,740),(770,820)],8)+[(770,880)]+spl([(770,880),(380,800),(-10,880)],8)),'#8a8f8c',4,tex=folds('#3a4244',20,.5,4));sotdae(c,220,790,440);sotdae(c,540,790,440,'#4f8aa0');F(c,boss_,310,800,340,'guard',-1);F(c,LORDS['valtor'],460,800,350,'guard',1);[flame(c,x,y,16) for x,y in((60,700),(110,640),(700,690),(660,630),(40,600),(730,590))];snowfall(c,W,HH)
def s46(c):
    base(c,'violet',680,'stone','#4a4654',mt=());palace(c,380,690,680,560);[F(c,S_['ghost'],x,y,h,'stand',f) for x,y,h,f in((100,860,240,1),(210,830,220,1),(560,830,220,-1),(670,860,240,-1))];mist(c,W,820,5,'#bfe0d6');F(c,boss_,390,1020,370,'stand',1,'back',wpn=None)
def s47(c):
    base(c,'inside',680,'dirt','#4a382c',mt=());hearth(c,580,680);line(c,[(330,860),(330,560)],12,'#6a4226');line(c,[(170,590),(490,590)],12,'#8a5632');[(line(c,[(330+d*150,590),(330+d*190,720)],3),line(c,[(330+d*150,590),(330+d*110,720)],3),ink(c,circ(330+d*150,724,62,14),GLD,3)) for d in(-1,1)];c.save();c.translate(180,716);c.scale(.75,.75);c.translate(0,104);drawhat(c,'gwan',GLD,5,0,lambda *a:None);c.restore();bell_(c,480,660,50,50,L=3);F(c,boy,200,1000,290,'point',1,wpn=None);F(c,boss_,560,1020,360,'hold',-1,wpn=None)
def s48(c):
    base(c,'dusk',640,'dirt','#74664e',mt=());hanok(c,90,680,300,250);hanok(c,690,680,300,250);cart(c,520,900,1.55,1);line(c,[(390,820),(200,800),(40,830)],9,'#e9dcc0');[F(c,m,x,y,h,'run',-1,wpn=None) for m,x,y,h in((S_['soldier'],320,950,320),(S_['villager'],210,930,290),(S_['woman'],100,960,290))];F(c,boss_,680,1040,350,'point',-1,wpn=None)
def s49(c):
    base(c,'dawn',700,'stone','#7a6a5c',mt=(('#6a6a78',520,190),));bellhouse(c,400,830,520,640,glowc='#ffe2a0');[c.drawPath(circ(400,560,r),P('#fff2c8',.5-r/1000,6)) for r in(190,270,360,460)];[flame(c,80+i*47+(i%3)*12,560-(i%5)*100,9+i%4*3,('#7fd6c8','#dff6ee','#ffffff')) for i in range(14)];F(c,boss_,170,1000,370,'point',1,wpn=None);line(c,[(240,720),(520,700)],20,'#6a4226');F(c,boy,620,1010,270,'hold',-1,wpn=None)
def s50(c):
    base(c,'night',650,moon_=(150,150,52));gate(c,420,680,360,440,1);wall(c,-20,240,670,70);wall(c,600,790,670,70);sotdae(c,640,820,540);F(c,dict(boss_,robe='#8c2f24',vest='#1f4a63'),230,960,380,'hold',1,wpn='dagger',wrot=70);F(c,boy,480,970,280,'hold',-1,wpn=None,robe='#c9b88a',vest='#7a5a8a');F(c,L_2,700,930,280,'hold',-1,wpn='lamp');pine(c,60,830,440)
def one(i):
    rnd.seed(i);s,c=sheet(W,HH,.25);globals()[f's{i:02d}'](c);vign(c,W,HH,.35);im=pixel(save(s,0),72,0,1,1.15,.045).convert('RGB');im.save(f'../../assets/st/{i:02d}.webp',lossless=True,method=6);return i
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1:]] or range(1,51)
    with ProcessPoolExecutor(2) as ex:list(ex.map(one,ids))
    t=Image.new('RGB',(600,450))
    for i in range(50):t.paste(Image.open(f'../../assets/st/{i+1:02d}.webp').resize((60,90),Image.LANCZOS),(i%10*60,i//10*90))
    t.save('../../assets/st/thumbs.webp',lossless=True)
    sh=Image.new('RGB',(200*10,300*5))
    for i in range(50):sh.paste(Image.open(f'../../assets/st/{i+1:02d}.webp').resize((200,300),0),(i%10*200,i//10*300))
    sh.save('/tmp/st.png')
