# 나오는 사람들
from ink import *
K=dict(robe='#23506b',under=WHT,armor='#2c4f63',stud=GLD,pauld='#b8862f',hat='helm',hatc='#4b5560',flap='#2c4f63',wpn='sain',shield='#8c5a2a',belt=RED,slv=9,hem=-44,cape='#173a4e',emb=GLD,trim=GLD,brow=.6)
B=dict(robe='#7a2f1e',under='#d8c39a',hat='hopi',fur='#c98236',wpn='woldo',belt='#2b2322',slv=8,bare=1,hem=-52,beard='m',mad=1,fat=1.18,trou='#4a3a34',vest='#3c2a26',skin='#cf9468',wrot=4,ws=.82,trim='#d8a24a',cape='#5a2016',emb='#e8b45a')
A=dict(robe='#4c7a58',under=WHT,hat='jeonrip',hatc='#2c3a30',wpn='bow',quiver=1,belt='#6a3a22',slv=9,hem=-46,vest='#2f4f3c',fem=1,braid=1,cape='#24402f',emb='#d9c27a')
M=dict(robe='#ece2cc',under='#2b2a38',collar='#1d1c26',hat='gat',wpn='bell',off='talis',offrot=-20,belt='#5d2f52',slv=17,hem=-16,wide=34,trim='#1d1c26',beard='s',vest='#4d3b66',cape='#3a2c50',emb='#e0c060',trou='#cfc4ae')
D=dict(robe='#2a2634',under='#8f2f22',collar='#8f2f22',hat='bok',hatc='#1b1822',mask='#1b1822',wpn='dagger',off='dagger',offrot=-120,belt='#8f2f22',slv=8,hem=-56,trou='#1f1c28',wrap='#6b6474',mad=1,cape='#1a1722',emb='#b94a34',trim='#8f2f22')
H_=dict(robe='#e3b64e',under=WHT,hat='none',jjok=1,fem=1,wpn='lamp',belt='#b5473a',slv=14,hem=-14,wide=34,trou='#e8dcc4',trim='#b5473a',smile=1)
HERO=dict(knight=K,berserker=B,archer=A,mage=M,assassin=D,healer=H_)
# 문파원 16명
MEM=[
 dict(A,robe='#3f5f86',vest='#26405f',hatc='#26334a',look=8),                                  # 별바라기
 dict(robe='#5c5f66',fur='#a9aaa8',hat='hopi',hatc='#a3a5a4',beard='m',old=1,hairc='#6e6c6c',beardc='#8a8886',frown=1,scar=1), # 잿빛범
 dict(K,hat='helm',plume='#e9e4d6',beard='s'),                                                # 달빛창
 dict(robe='#58724a',hat='satgat',beard='m',smile=1,under='#d8ceb0'),                       # 솔지기
 dict(robe='#b9552c',hat='bun',hatc=RED,old=1,beard='l',beardc='#ddd6c6',hairc='#cfc8b8',browc='#ddd6c6',grin=1), # 불씨영감
 dict(robe='#7c5632',hat='bun',hatc='#3c3a44',beard='m',grin=1,fat=1.2,skin='#c98b60',bare=1),     # 메잡이
 dict(robe='#e9e4d8',vest='#23232e',hat='paer',smile=1,fem=0,look=10),                            # 흰까치
 dict(H_,robe='#d98a5a',hat='none',braid=1,jjok=0,smile=1),                                    # 새벽북지기
 dict(robe='#6f9db0',hat='gomo',hatc='#2c4257',fem=1,long=0,closed=1,collar='#f0ede4'),       # 북녘바람
 dict(robe='#934634',hat='sangtu',grin=1,brow=.8,hairc='#1e1818',scar=1),                     # 휜칼날
 dict(robe='#f0e8d6',hat='hood',hatc='#e6d4a8',fem=1,trim=RED,look=-4),                        # 촛불아씨
 dict(robe='#7e7460',hat='paer',old=1,beard='l',beardc='#cbc6ba',hairc='#b8b2a6',browc='#cbc6ba',smile=1), # 묵은활
 dict(robe='#4b7a8a',hat='none',hairc='#2c201c',skin='#e6ba92',braid=1,look=-6),                # 꼬마방패
 dict(robe='#e2b23e',hat='hood',hatc='#e2b23e',fem=1,trim='#7a3020',smile=1),                   # 노란초롱
 dict(robe='#23506b',hat='jeonrip',hatc='#24384a',grin=1,plume='#e9e4d6'),                     # 새내기
 dict(robe='#7a6aa0',hat='bok',hatc='#2e2a48',look=8,skin='#e6ba92'),                           # 애기도사
]
LORDS=dict(
 valtor=dict(robe='#cfe0e4',vest='#4f8aa0',fur='#f0ece2',hat='gwan',hatc='#9fd6e4',gem='#2c6f8c',old=1,beard='l',beardc='#eef0ee',hairc='#dfe3e2',browc='#eef0ee',long=1,wpn='ice',mad=1,slv=15,hem=-16,cape='#3c6f86',trim='#4f8aa0',belt='#2c4f63',wide=36,skin='#dcb698'),
 dragan=dict(robe='#3c3c46',armor='#4c4e58',stud='#c9ccd0',pauld='#8a8f98',hat='helm',hatc='#5a5d68',flap='#3a3a44',plume='#23232a',beard='m',mad=1,wpn='hammer',fat=1.25,slv=9,hem=-36,cape='#24242c',belt='#a8371f',trim='#9aa0a8'),
 godric=dict(robe='#9c3a1e',vest='#5a2414',fur='#8c5a30',hat='gwan',hatc='#c0762c',gem=GRN,hairc='#7a3218',browc='#7a3218',beard='l',beardc='#9a4320',wpn='axe',fat=1.15,mad=1,slv=12,hem=-22,cape='#6e2412',belt='#2f5a40',trim='#d8a24a',long=1),
 nera=dict(robe='#4c2a58',under='#d9c3d6',vest='#2c1a38',fem=1,hat='jokduri',long=1,wpn='fan',slv=18,hem=-8,wide=40,belt='#c4974a',trim='#b06a9a',skin='#efd2bc',eye='#6a2c7a',cape='#22142c',closed=0,look=-2),
 edelbar=dict(robe='#b08a46',under='#efe6cf',vest='#6a5426',hat='jeongja',old=1,beard='l',beardc='#efe9da',hairc='#d9d2c2',browc='#efe9da',wpn='gold',slv=17,hem=-12,wide=36,belt='#5a3a1c',trim='#5a3a1c',cape='#7a5c28'))
STORY=dict(
 mentor=dict(wrot=3,ws=.95,robe='#56616b',vest='#2c3138',fur='#e9e2d2',hat='gat',old=1,beard='l',beardc='#eae4d6',hairc='#cfc9bd',browc='#eae4d6',wpn='axe',slv=12,hem=-26,cape='#2c3138',wide=32,belt='#a8371f'),
 smith=dict(robe='#6b4428',hat='bun',hatc='#2f2c34',beard='m',hairc='#3c2c24',skin='#b87a50',bare=1,fat=1.25,vest='#33241c',wpn=None,hem=-50,grin=0),
 minister=dict(robe='#9c2a24',under='#1d1a22',hat='gat',hatc='#6a1c18',beard='m',wpn=None,slv=18,hem=-8,wide=36,belt='#1d1a22',frown=1,brow=1,look=-6,trim='#c9973f',skin='#d8b296'),
 soldier=dict(robe='#4f7f96',hat='jeonrip',hatc='#2a3f4c',wpn='spear',slv=9,hem=-46,belt='#dfe6e4',beard='s'),
 refugee=dict(robe='#cfc2a2',hat='bun',hatc='#b8a985',fem=1,slv=12,hem=-14,belt='#9a8a66',old=1,hairc='#4a3c34',frown=1),
 boy=dict(robe='#e0d3b4',hat='none',braid=1,hairc='#241a18',skin='#e8bd96',slv=11,hem=-50,belt='#3f7a63',vest='#4f8a72',hr=21),
 recruit=dict(K,hat='none',hairc='#221a1a',cape=None,armor=None,robe='#2f6079',vest='#1b3a4c',shield=None,slv=11,hem=-40,wpn='sain',hr=18),
 hero=dict(K,hat='gat',armor=None,vest='#173a4e',shield=None,slv=13,hem=-24,wide=33,wpn='sain',hr=18),
 guard=dict(robe='#7c2f22',hat='jeonrip',hatc='#2b2322',wpn='spear',slv=9,hem=-44,belt='#2b2322',mad=1),
 villager=dict(robe='#e6dcc2',hat='paer',slv=12,hem=-44,belt='#8a7a56',smile=1),
 woman=dict(robe='#7fa08a',hat='none',jjok=1,fem=1,slv=12,hem=-8,wide=38,trim='#c9755a',belt='#c9755a',under='#f0e6d0'),
 ghost=dict(robe='#9fc4c0',under='#e2f0ea',hat='gat',skin='#b9d2c8',hairc='#4a6a66',closed=1,slv=16,hem=-10,belt='#6f9a96',wpn=None))
