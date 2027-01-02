from people import *;from cast import *
s,c=surf(1500,1250);c.clear(H('#b9ab8b'))
for i,(n,q) in enumerate(HERO.items()):figure(c,130+i*240,420,390,q,dict(knight='guard',berserker='stand',archer='bow',mage='cast',assassin='guard',healer='hold').get(n))
for i,(n,q) in enumerate(list(LORDS.items())):figure(c,120+i*150,690,250,q,'guard')
for i,(n,q) in enumerate(list(STORY.items())):figure(c,830+i*56,690 if i%2 else 600,170,q,['stand','slash','run','point','kneel','hold','over','sit'][i%8],1,'back' if i==7 else 'q')
for i,q in enumerate(MEM):head(c,70+i%8*185,800+i//8*190,50,q)
for i,q in enumerate(list(LORDS.values())+[STORY['mentor'],STORY['boy'],STORY['minister']]):head(c,70+i*185,1180,50,q,1,'front')
save(s,0).convert('RGB').save('/tmp/t1.png')
