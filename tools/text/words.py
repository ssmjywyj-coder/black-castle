# 번역 낱말 바꾸기(영어·일본어·중국어 간체)와 새로 쓴 문장
import re
# 이름과 낱말: 한국어 새 말 | 영어 | 일본어 | 중국어
GL='''그믐방울|Moonless Bell|晦の鈴|晦夜铃
새벽방울문|Dawn Bell|暁鈴門|晓铃门
흰범골|White Tiger Vale|白虎谷|白虎谷
무쇠고리|Iron Ring|鉄の輪|铁环门
붉은솔|Red Pine|赤松門|赤松门
밤부엉이|Night Owl|夜梟門|夜枭门
옛약속|Old Promise|古約門|旧约门
눈보라 한설|Hanseol of the Blizzard|吹雪のハンソル|暴雪寒雪
한설|Hanseol|ハンソル|寒雪
흰범 설아|Seola the White Tiger|白虎のソラ|白虎雪儿
얼음벽 동지|Dongji Icewall|氷壁のトンジ|冰壁冬至
철갑장군 마철|General Macheol|鉄甲将軍マチョル|铁甲将军马铁
마철|Macheol|マチョル|马铁
쇠망치 만석|Manseok Ironhammer|鉄槌のマンソク|铁锤万石
방패장 곰쇠|Gomsoe the Shield|盾長コムセ|盾长熊铁
솔숲왕 송겸|Song Gyeom, Pine King|松林王ソンギョム|松林王宋谦
송겸|Song Gyeom|ソンギョム|宋谦
붉은도끼 막동|Makdong Redaxe|赤斧のマクトン|赤斧莫同
사냥꾼 솔이|Sori the Hunter|狩人ソリ|猎人小松
밤의 아씨 묘월|Myowol, Lady of Night|夜の姫ミョウォル|夜姬妙月
묘월|Myowol|ミョウォル|妙月
그림자 까막이|Shadow Kkamagi|影のカマギ|影子小乌
독깃 연지|Yeonji Venomplume|毒羽のヨンジ|毒羽胭脂
노스승 백운|Old Master Baekun|老師匠ペグン|老师父白云
노스승|Old Master|老師匠|老师父
백운|Baekun|ペグン|白云
약속지기 여묵|Yeomuk Oathkeeper|約束番ヨムク|守约者如墨
늙은창 칠복|Chilbok Oldspear|老槍のチルボク|老枪七福
별바라기|Stargazer|星見|望星
잿빛범|Ash Tiger|灰虎|灰虎
달빛창|Moonlance|月光槍|月光枪
솔지기|Pinekeeper|松守|守松人
불씨영감|Old Ember|火種の翁|火种老头
메잡이|Hammerhand|槌の手|大锤手
흰까치|White Magpie|白カササギ|白喜鹊
새벽북지기|Dawn Drum|暁の太鼓番|晨鼓手
북녘바람|Northwind|北の風|北国风
휜칼날|Bentblade|反り刃|弯刃
촛불아씨|Lady Candle|灯火の姫|烛火小姐
묵은활|Old Bow|古弓|老弓
꼬마방패|Little Shield|ちび盾|小盾牌
노란초롱|Yellow Lantern|黄灯籠|黄灯笼
새내기|Newcomer|新米|新人
애기도사|Little Sage|ちび道士|小道士
새벽칼|Dawnblade|暁の刀|晓刀
도성 대결계전|Great Ward Battle|都の大結界戦|都城大结界战
대결계전|Great Ward Battle|大結界戦|大结界战
도성|Capital|都|都城
궁궐 대문|Palace Gate|宮の大門|宫城大门
도성 궁궐|Royal Palace|都の宮|都城宫殿
용머리 산성|Dragonhead Fort|竜頭山城|龙头山城
달그늘 산성|Moonshade Fort|月影山城|月影山城
눈꽃재 관문|Snowflower Gate|雪花の関|雪花关
나루터 봉수대|Ferry Beacon|渡し場ののろし台|渡口烽火台
언덕 돈대|Hill Redoubt|丘の墩台|山丘墩台
솔숲 산성|Pinewood Fort|松林山城|松林山城
무쇠 산성|Iron Fort|鉄山城|铁山城
강철이 못|Gangcheori's Pool|カンチョリの淵|强铁之渊
검은 솔숲|Black Pine Forest|黒松の森|黑松林
눈꽃 고개|Snowflower Pass|雪花峠|雪花岭
안개 늪|Misty Marsh|霧沼|雾沼
그림자 폐가|Shadow Ruins|影の廃屋|影子废宅
장터 마당|Market Yard|市の庭|集市广场
결계전|Ward Battle|結界戦|结界战
문주의 길|My Path|門主の道|门主之路
대문주의 잔치|Master's Feast|大門主の宴|大门主盛宴
대문주|Grand Master|大門主|大门主
고을의 공물|Village Tribute|里の貢ぎ物|乡里贡品
부문주|Vice Master|副門主|副门主
문주|Order Master|門主|门主
문파원|Members|門派員|成员
문파|Order|門派|门派
수장|Chief|首長|首领
선봉대장|Vanguard|先鋒隊長|先锋队长
새 막내|New Rookie|新しい末っ子|新来的小师弟
막내|Rookie|末っ子|小师弟
으뜸|Ace|筆頭|精锐
솟대지기|Sotdae Keeper|ソッテ守り|守竿人
솟대|Sotdae|ソッテ|立竿
화차|Fire Carts|火矢車|火箭车
장대|Command Post|将台|将台
약방 막사|Healer's Tent|薬房の幕舎|药房帐篷
착호갑사|Tiger Hunter|捉虎甲士|捉虎甲士
환도무사|Blade Guard|環刀武士|环刀武士
각궁수|Hornbow Archer|角弓手|角弓手
부적술사|Talisman Caster|護符術師|符咒师
야행무사|Night Walker|夜行武士|夜行武士
의원|Healer|医員|医员
사인검|Four Tiger Sword|四寅剣|四寅剑
언월도|Crescent Glaive|偃月刀|偃月刀
각궁|Hornbow|角弓|角弓
쌍비수|Twin Daggers|双匕首|双匕首
방울 지팡이|Bell Staff|鈴の杖|铃杖
도력 폭주|Spirit Surge|道力暴走|道力暴走
기운 탕약|Vigor Tonic|気力の湯薬|元气汤药
도력 탕약|Spirit Tonic|道力の湯薬|道力汤药
도력|Spirit|道力|道力
술법책|Art Book|術法書|术法书
강화 비방서|Forge Recipe|強化秘伝書|强化秘方
지킴 부적|Ward Talisman|守りの護符|守护符
복 부적|Luck Talisman|福の護符|福运符
장비 보따리|Gear Bundle|装備の包み|装备包袱
보따리|Bundles|包み|包袱
구슬|Beads|珠|灵珠
엽전|Coins|銭|铜钱
붉은 강철이|The Red Gangcheori|赤いカンチョリ|红色强铁
붉은강철이|Red Gangcheori|赤いカンチョリ|红色强铁
대요괴|Great Yogoe|大妖怪|大妖怪
수호 도깨비|Guardian Goblin|守護トケビ|守护独脚鬼
쪽빛 쾌자|Indigo Vest|藍の快子|靛蓝快子
은빛 쾌자|Silver Vest|銀の快子|银色快子
황금 쾌자|Golden Vest|黄金の快子|金色快子
쾌자|Vest|快子|快子
쓰개|Headgear|かぶり物|头冠
두정갑|Studded Armor|頭釘甲|布面甲
가락지|Ring|指輪|指环
떠도는 몽달귀신|Wandering Bachelor Ghost|さまようモンダル鬼|游荡的光棍鬼
솔숲 뿔도깨비|Pinewood Horned Goblin|松林の角トケビ|松林角鬼
뿔도깨비 대장|Horned Goblin Chief|角トケビの隊長|角鬼首领
얼어붙은 백골|Frozen Bones|凍てついた白骨|冰封白骨
늪의 물귀신|Marsh Water Ghost|沼の水鬼|沼泽水鬼
폐가 어둑시니|Ruin Gloom|廃屋のオドゥクシニ|废宅夜影鬼
불가사리|Bulgasari|プルガサリ|不可杀
눈산 곰요괴|Snow Mountain Bear|雪山の熊妖怪|雪山熊妖
늪초롱할멈|Marsh Lantern Granny|沼灯籠の婆|沼灯婆婆
잿빛인면조|Ashen Human-Faced Bird|灰色の人面鳥|灰色人面鸟
붉은두억시니|Red Duoksini|赤いトゥオクシニ|红色头抑鬼
둔갑쥐대감|Lord Shifter Rat|化け鼠の大監|幻鼠大监
강비늘이무기|River-Scale Imugi|川鱗のイムギ|河鳞螭龙
쇠북도깨비|Bell Goblin|鐘トケビ|铜钟独脚鬼
창귀기병|Tiger-Ghost Rider|倀鬼の騎兵|伥鬼骑兵
그믐날개|Dark Moon Wings|晦の翼|晦夜之翼
천년고목귀|Thousand-Year Tree|千年古木の精|千年古木精
얼음거구귀|Ice Bigmouth|氷の巨口鬼|冰巨口鬼
깊은물수귀왕|Deepwater Ghost King|深水の水鬼王|深水鬼王
붉은인대감|Lord Red Seal|赤印の大監|红印大监
붉은인 대감|Lord Red Seal|赤印の大監|红印大监
황충대왕|Locust King|蝗の大王|蝗虫大王
세머리이무기|Three-Headed Imugi|三つ首のイムギ|三头螭龙
종각거미|Bell House Spider|鐘楼の蜘蛛|钟阁蜘蛛
원귀장군|Vengeful General|怨霊将軍|怨鬼将军
그슨대|Geuseundae|クスンデ|影魔
금돼지|Golden Boar|金の猪|金猪
화적활잡이|Bandit Bowman|火賊の弓使い|火贼弓手
뿔도깨비|Horned Goblin|角トケビ|角鬼
구미호|Nine-Tailed Fox|九尾狐|九尾狐
눈박쥐|Snow Bat|雪コウモリ|雪蝙蝠
얼음창귀|Ice Spear Ghost|氷槍鬼|冰枪鬼
독두꺼비|Poison Toad|毒ヒキガエル|毒蟾蜍
천년지렁이|Thousand-Year Worm|千年ミミズ|千年蚯蚓
뻘집게|Mudflat Claw|干潟のハサミ|滩涂巨钳
불개|Fire Dog|火の犬|火犬
몽달귀신|Bachelor Ghost|モンダル鬼|光棍鬼
외눈도깨비|One-Eyed Goblin|一つ目トケビ|独眼鬼
홀린금군|Bewitched Guard|憑かれた禁軍|着魔禁军
홀린쇠뇌꾼|Bewitched Crossbow|憑かれた弩使い|着魔弩手
도깨비불술사|Goblin-Fire Sage|鬼火の術師|鬼火术士
둔갑쥐|Shifter Rat|化け鼠|幻鼠
황충|Locust|蝗|蝗虫
야광귀|Yagwanggwi|夜光鬼|夜光鬼
무쇠등거북|Ironback Turtle|鉄甲亀|铁背龟
번개가물치|Thunder Snakehead|稲妻ライギョ|闪电黑鱼
물귀신|Water Ghost|水鬼|水鬼
꼭두각시|Puppet|操り人形|木偶
백골귀|Bone Ghost|白骨鬼|白骨鬼
굴박쥐|Cave Bat|洞穴コウモリ|洞穴蝙蝠
금굴도깨비|Gold Mine Goblin|金鉱トケビ|金矿鬼
빈두정갑|Hollow Armor|空の頭釘甲|空布面甲
달걀귀신|Egg Ghost|卵鬼|鸡蛋鬼
저승까마귀|Underworld Crow|冥土のカラス|冥界乌鸦
흑포도사|Black-Robed Sage|黒衣の道士|黑袍道士
새끼강철이|Young Gangcheori|子カンチョリ|幼年强铁
술법|Arts|術法|术法
둔갑|Shift|変化|幻化
명인|Master|名人|名人
명궁|Master Bow|名弓|名弓
장 대문|Chapter cover|章の扉|章节封面
흰갓 스승|White-Hat Master|白笠の師匠|白笠师父
스승의 목소리|Master's Voice|師匠の声|师父的声音
이동 WASD, 공격 마우스 왼쪽 또는 J, 구르기 스페이스|Move WASD, attack left click or J, roll Space|移動 WASD、攻撃 左クリックまたはJ、回避 スペース|移动 WASD，攻击 鼠标左键或J，翻滚 空格
하나를 고르세요|Choose one|一つ選んでください|请选择一项
연속 최대|Best streak|最大連続|最高连击
버틴 시간|Time held|耐えた時間|坚持时间
구한 사람|People saved|助けた人|救出的人
순위에 올리기|Add to ranking|ランキングに載せる|登上排行
순위는 이 기기에만 저장돼요. 실명이나 전화번호는 적지 마세요.|The ranking is saved only on this device. Do not enter your real name or phone number.|ランキングはこの端末だけに保存されます。本名や電話番号は書かないでください。|排行只保存在本设备。请勿填写真实姓名或电话号码。
구슬 받고 돌아가기|Take beads and return|珠を受け取って戻る|领取灵珠并返回
문파에 할 말|Message to the order|門派へのひとこと|对门派说的话
움직임 비교 (시험판)|Compare motion (test)|動きの比較(テスト版)|动作对比(测试版)
새 동작|New motion|新しい動き|新动作
이전 동작|Old motion|以前の動き|旧动作
누르면 바뀌어요|Tap to switch|押すと切り替わります|点按切换
천천히 보기|Slow view|ゆっくり見る|慢速观看
고운 도트|Fine dots|細かいドット|细腻像素
굵은 도트|Bold dots|大きいドット|粗像素
기본|Default|標準|默认
연속 처치!|Streak!|連続撃破！|连续击破！
#위예요!|No.#!|#位です！|第#名！'''
GLO={a:(b,c,d) for a,b,c,d in(l.split('|') for l in GL.split('\n'))}
EN=[(r'\bhealth [Pp]otion','vigor tonic'),(r'\bHealth potion','Vigor tonic'),(r'\bmana [Pp]otion','spirit tonic'),(r'\bMana potion','Spirit tonic'),(r'\bGuard charm','Ward talisman'),(r'\bguard charm','ward talisman'),(r'\bluck charm','luck talisman'),(r'\bHero or better','Master or better'),(r'\b1 enhance scrolls\b','1 forge recipe'),(r"Siege of the Capital",'Great Ward Battle'),(r'Grand [Ss]ieges?|Great [Ss]ieges?|Capital [Ss]ieges?','Great Ward Battle'),(r'\bSieges\b','Ward Battles'),(r'\bsieges\b','ward battles'),(r'\bSiege\b','Ward Battle'),(r'\bsiege\b','ward battle'),
(r'Castle Lords?\b','Grand Master'),(r'castle lords?\b','grand master'),(r"Lord's Path",'Master\'s Path'),(r"Lord's Feast","Master's Feast"),(r"Lord's Tax","Village Tribute"),(r'Vice Lord','Vice Master'),(r'(?i)bloodlord','Order Master'),
(r'\bClan Lord\b|\bclan lord\b|\bClan leader\b|\bclan leader\b','Order Master'),(r'\bclan members?\b',lambda m:'order members' if m[0][-1]=='s' else 'order member'),(r'\bClans\b','Orders'),(r'\bclans\b','orders'),(r'\bClan\b','Order'),(r'\bclan\b','order'),
(r'\ba castle\b','a fort'),(r'\bCastles\b','Forts'),(r'\bcastles\b','forts'),(r'\bCastle\b','Fort'),(r'\bcastle\b','fort'),
(r'\bFlagpoles?\b','Sotdae pole'),(r'\bflagpoles?\b','sotdae pole'),(r'\b[Ff]lag(s?)\b',lambda m:('Sotdae' if m[0][0]=='F' else 'sotdae')),(r'\b[Bb]anners?\b',lambda m:('Sotdae' if m[0][0]=='B' else 'sotdae')),(r'\bFlag Rally','Sotdae Rally'),
(r'\bGems\b','Beads'),(r'\bgems\b','beads'),(r'\bGem\b','Bead'),(r'\bgem\b','bead'),(r'\bGold\b','Coins'),(r'\bgold\b','coins'),
(r'\b[Gg]ear [Cc]hests\b',lambda m:'Gear Bundles' if m[0][0]=='G' else 'gear bundles'),(r'\b[Gg]ear [Cc]hest\b',lambda m:'Gear Bundle' if m[0][0]=='G' else 'gear bundle'),(r'\bChests\b','Bundles'),(r'\bchests\b','bundles'),(r'\bChest\b','Bundle'),(r'\bchest\b','bundle'),
(r'\bEnhance(ment)? [Ss]crolls?\b',lambda m:'Forge Recipes' if m[0][-1]=='s' else 'Forge Recipe'),(r'\benhance(ment)? scrolls?\b',lambda m:'forge recipes' if m[0][-1]=='s' else 'forge recipe'),(r'\bScrolls\b','Recipes'),(r'\bscrolls\b','recipes'),(r'\bScroll\b','Recipe'),(r'\bscroll\b','recipe'),
(r'\bGuard Charms?\b',lambda m:'Ward Talisman'+('s' if m[0][-1]=='s' else '')),(r'\bLuck Charms?\b',lambda m:'Luck Talisman'+('s' if m[0][-1]=='s' else '')),(r'\bCharms\b','Talismans'),(r'\bcharms\b','talismans'),(r'\bCharm\b','Talisman'),(r'\bcharm\b','talisman'),
(r'\bHealth Potion','Vigor Tonic'),(r'\bMana Potion','Spirit Tonic'),(r'\bPotion','Tonic'),(r'\bpotion','tonic'),(r'\bMana\b','Spirit'),(r'\bmana\b','spirit'),
(r'\bSkill Books?\b',lambda m:'Art Book'+('s' if m[0][-1]=='s' else '')),(r'\bskill books?\b',lambda m:'art book'+('s' if m[0][-1]=='s' else '')),(r'\bSkills\b','Arts'),(r'\bskills\b','arts'),(r'\bSkill\b','Art'),(r'\bskill\b','art'),
(r'\bThe Red Dragon\b','The Red Gangcheori'),(r'\bthe red dragon\b','the red gangcheori'),(r'\bRed Dragon\b','Red Gangcheori'),(r'\bred dragon\b','red gangcheori'),(r'\bDragon\b','Gangcheori'),(r'\bdragon\b','gangcheori'),
(r'\bBosses\b','Great Yogoe'),(r'\bbosses\b','great yogoe'),(r'\bBoss\b','Great Yogoe'),(r'\bboss\b','great yogoe'),(r'\bMonsters?\b','Yogoe'),(r'\bmonsters?\b','yogoe'),(r'\bFoes\b','Foes'),
(r'\bTransformations?\b','Shifts'),(r'\btransformations?\b','shift'),(r'\bTransform(ed)?\b','Shift'),(r'\btransform(ed)?\b','shift'),
(r'\bTaxes\b|\bTax\b','Tribute'),(r'\btaxes\b|\btax\b','tribute'),(r'\bCatapults\b','Fire Carts'),(r'\bcatapults\b','fire carts'),(r'\bCatapult\b','Fire Cart'),(r'\bcatapult\b','fire cart'),
(r"\bKing's Castle|King's Fort",'Royal Palace'),(r"King's Gate",'Palace Gate'),(r'\bEpic\b','Master'),(r'\bepic\b','Master'),(r'\bElite\b','Ace'),(r'\bRecruits\b','Recruits'),(r'\bKnights\b','Dawn Bell'),
(r'\brival lords?\b','rival chief'),(r'\benemy lords?\b','enemy chief'),(r'\bLords\b','Chiefs'),(r'\blords\b','chiefs'),(r'\bMy lord\b','Master'),(r'\bmy lord\b','Master'),(r'\bLord\b','Chief'),(r'\blord\b','chief'),(r'\bCrown\b','Gold Crown'),(r'\bCapes\b','Vests'),(r'\bcapes\b','vests'),(r'\bCape\b','Vest'),(r'\bcape\b','vest'),(r'\bSpirits\b(?= )','Goblins') ]
JA=[('城主の道','門主の道'),('血盟主','門主'),('血盟員','門派員'),('血盟','門派'),('副盟主','副門主'),('盟主','門主'),('王都大攻城','都の大結界戦'),('大攻城戦','大結界戦'),('大攻城','大結界戦'),('攻城戦','結界戦'),('攻城','結界戦'),('王都','都'),('城主','大門主'),('領主の税','里の貢ぎ物'),('領主','門主'),('君主','首長'),('税金','貢ぎ物'),('税','貢ぎ物'),('旗竿','ソッテの竿'),('旗印','ソッテ'),('旗','ソッテ'),('宝石','珠'),('金貨','銭'),('ゴールド','銭'),('装備箱','装備の包み'),('宝箱','包み'),('強化の書','強化秘伝書'),('強化書','強化秘伝書'),('幸運の護符','福の護符'),('回復薬','気力の湯薬'),('マナ薬','道力の湯薬'),('マナ','道力'),('ポーション','湯薬'),('技の書','術法書'),('スキル','術法'),('必殺技','奥義'),('技','術法'),('赤竜','赤いカンチョリ'),('赤い竜','赤いカンチョリ'),('竜頭','龙头'),('竜','カンチョリ'),('龙头','竜頭'),('ボス','大妖怪'),('魔物','妖怪'),('変身','変化'),('守護精霊','守護トケビ'),('精霊','トケビ'),('投石機','火矢車'),('マント','快子'),('英雄','名人'),('精鋭','筆頭'),('王座','玉座'),('王冠','金冠'),('騎士','武士'),('新入り','末っ子'),('新兵','末っ子'),('箱','包み'),('エンディング','結びの物語'),('チャプター','章')]
ZH=[('城主之路','门主之路'),('血盟主','门主'),('血盟成员','门派成员'),('血盟','门派'),('副盟主','副门主'),('盟主','门主'),('王都大攻城','都城大结界战'),('大攻城战','大结界战'),('大攻城','大结界战'),('攻城战','结界战'),('攻城','结界战'),('王都','都城'),('城主','大门主'),('领主税金','乡里贡品'),('头目','大妖怪'),('首领','大妖怪'),('君主','首领'),('领主','首领'),('税金','贡品'),('税收','贡品'),('税','贡品'),('旗手','执竿人'),('旗杆','竿柱'),('旗帜','立竿'),('夺旗','夺竿'),('旗子','立竿'),('战旗','立竿'),('旗','立竿'),('宝石','灵珠'),('金币','铜钱'),('装备箱','装备包袱'),('宝箱','包袱'),('箱子','包袱'),('强化卷轴','强化秘方'),('卷轴','秘方'),('幸运符','福运符'),('回复药水','元气汤药'),('恢复药水','元气汤药'),('魔力药水','道力汤药'),('药水','汤药'),('魔力','道力'),('法力','道力'),('技能书','术法书'),('技能','术法'),('红龙','红色强铁'),('巨龙','强铁'),('龙','强铁'),('魔物','妖怪'),('怪物','妖怪'),('变身','幻化'),('守护精灵','守护独脚鬼'),('精灵','独脚鬼'),('投石机','火箭车'),('披风','快子'),('史诗','名人'),('精英','精锐'),('王座','玉座'),('王冠','金冠'),('骑士','武士'),('新兵','小师弟'),('箱','包袱'),('结局','终章')]
def tr(l,s):
    if l=='en':
        for a,b in EN:s=re.sub(a,b,s)
        s=re.sub(r'\b([Aa]) (order|ace|art)\b',lambda m:m[1]+'n '+m[2],s);s=re.sub(r'\b([Aa])n (fort|sotdae|talisman|shift|spirit)\b',lambda m:m[1]+' '+m[2],s);return s
    L={'ja':JA,'zh':ZH}[l];t={}
    for i,(a,b) in enumerate(sorted(L,key=lambda q:-len(q[0])) if l=='ja' else L):
        if a in s:s=s.replace(a,chr(0xe100+i));t[chr(0xe100+i)]=b
    for c,b in t.items():s=s.replace(c,b)
    return s
