# -*- coding: utf-8 -*-
# 바탕 말 → 삼국깃발 말. 조사(을/를, 이/가…)는 convert.py가 맞춰요.
# 순서가 중요해요: 긴 말, 특별한 말부터.
# (한국어 바탕, 한국어 새말, 영어 [(바탕,새말)], 일본어, 중국어)
SUB=[
('혈맹주 이야기','삼국깃발 이야기','The Tale of Three Realms','三国旌旗の物語','三国旌旗的故事'),
('혈맹주: 오늘 밤, 성을 친다. 깃발을 뺏고 성을 지키는 중세 방치형 게임 시안이에요.','삼국깃발: 오늘 밤, 성을 친다. 깃발을 뺏고 성을 지키는 삼국지 방치형 게임 시안이에요.'),
('<title>혈맹주','<title>삼국깃발'),('content="혈맹주"','content="삼국깃발"'),("T('혈맹주')","T('삼국깃발')"),('<small>혈맹주 ${N','<small>삼국깃발 ${N'),
('{s} 변신할까요?','{s} 등용할까요?','Switch to {s}?','{s}に交代しますか？','换成{s}吗？'),
('변신하면 쓸 수 있어요','등용하면 쓸 수 있어요','Usable after switching generals','武将を交代すると使えます','更换武将后可用'),
('토벌 가기','토벌 가기'),
# 통째로 바꾸는 글: 바탕 → (한, 영, 일, 중)
('이름 없는 기사에서 성주까지','이름 없는 신병에서 천하의 제후까지','From Nameless Recruit to Lord of the Realm','名もなき新兵から天下の諸侯へ','从无名新兵到一方诸侯'),
('신입에서 성주까지, 그리고 다시 혈맹의 집결','신병에서 제후까지, 그리고 다시 의군의 집결','From recruit to marquis, and the host gathers once more','新兵から諸侯へ、そして再び義軍の集結','从新兵到诸侯，义军再次集结'),
('해 질 녘 마을 광장에 늘어선 새벽기사단','해 질 녘 성 앞에 늘어선 새벽의용군','The Dawn Volunteers lined up before the city at dusk','夕暮れの城の前に並ぶ暁の義勇軍','黄昏时列队于城前的黎明义勇军'),
('마을 어귀의 시체들을 물리쳐요!','마을 어귀의 황건적을 물리쳐요!','Drive the Yellow Turbans from the village gate!','村はずれの黄巾賊を追い払おう！','击退村口的黄巾贼！'),
('“{s}, 오늘부터 우리 신입이다. 여섯 문장이 성 여덟 곳을 두고 싸우지. 언젠가 저 성에 네 깃발을 걸어라.”','“{s}, 오늘부터 우리 신병이다. 여섯 세력이 성 여덟 곳을 두고 다투지. 언젠가 저 성에 네 깃발을 걸어라.”','“{s}, from today you are one of us. Six powers fight over eight cities. One day, raise your banner over that wall.”','「{s}、今日からお前は我らの新兵だ。六つの勢力が八つの城を争っている。いつかあの城にお前の旗を掲げろ。」','“{s}，从今天起你就是我们的新兵。六方势力争夺八座城池。总有一天，把你的旗帜插上那座城。”'),
('오늘부터 우리 신입이다. 여섯 문장이 성 여덟 곳을 두고 싸우지','오늘부터 우리 신병이다. 여섯 세력이 성 여덟 곳을 두고 다투지'),
('"강타", 1','"청강일섬", 1'),
('다음 등용: {s}','다음 등용: {s}','Next general: {s}','次の武将：{s}','下一位武将：{s}'),
# 직업 다섯 → 장수 (설명)
('체력이 많고 단단해요. 검으로 한 명씩 베요','체력이 많고 단단해요. 청강검으로 한 명씩 베요','Tough and steady. Cuts foes down one at a time with the Azure Blade','体力が高く頑丈。青釭の剣で一人ずつ斬ります','体力高又坚韧，用青釭剑逐一斩敌'),
('앞장서는 방패','상산에서 온 방패','The shield from Changshan','常山から来た盾','来自常山的坚盾'),
('휩쓰는 대검','휩쓰는 청룡도','The sweeping Green Dragon blade','薙ぎ払う青龍刀','横扫千军的青龙刀'),
('불과 번개의 주인','바람과 불을 부르는 책사','The strategist who calls wind and fire','風と火を呼ぶ軍師','呼风唤火的军师'),
('빠른 두 자루','방울 소리와 쌍비도','Twin blades and a ringing bell','鈴の音と双飛刀','铃声与双飞刀'),
('앞에 서서 모두를 지켜요','앞에 서서 모두를 지켜요'),
('큰 검으로 한꺼번에 쓸어요','청룡도로 한꺼번에 쓸어요','Sweeps many foes with the Green Dragon blade','青龍刀でまとめて薙ぎ払います','用青龙刀横扫一片'),
('대검으로 세 명까지 한꺼번에 베요','청룡도로 세 명까지 한꺼번에 베요','The Green Dragon blade cuts up to three at once','青龍刀で一度に三人まで斬ります','青龙刀一次最多斩三人'),
('불꽃으로 무리를 태워요','화공으로 무리를 태워요','Burns crowds with fire attacks','火計で群れを焼きます','用火攻烧退敌群'),
# 기술
('"내려찍기", 1','"청룡 내려베기", 1'),('눈앞의 적을 온 힘으로 내리쳐요','눈앞의 적을 온 힘으로 내리쳐요'),
('회전 폭풍','청룡 회오리','Dragon Whirl','青龍旋風','青龙旋风'),('회전 베기','용담 회전베기','Dauntless Spin','竜胆旋回斬り','龙胆回旋斩'),('방패 의지','장판파의 의지','Will of Changban','長坂の意志','长坂之志'),
('하늘에서 빛의 검이 떨어져요','하늘에서 창 같은 빛이 떨어져요','A spear of light falls from the sky','天から槍のような光が落ちます','天降如枪的光芒'),
('심판의 검','천상의 창','Heaven\'s Spear','天の槍','天降神枪'),('피의 분노','무성의 기세','Spirit of the War Saint','武聖の気迫','武圣之势'),('대지 가르기','언월 가르기','Crescent Cleave','偃月割り','偃月斩'),
('연속 사격','오연사','Five-Shot Volley','五連射','五连射'),('꿰뚫는 화살','관통시','Piercing Arrow','貫通の矢','贯通箭'),('매의 눈','신궁의 눈','Eye of the Divine Archer','神弓の眼','神射之眼'),
('얼음 고리','팔진도','Eight Gates Array','八陣図','八阵图'),('둘레를 얼려 적을 멈춰요','진을 펼쳐 둘레의 적을 묶어요','Sets an array that holds nearby foes in place','陣を敷いて周りの敵を縛ります','布阵困住周围的敌人'),('번개 심판','칠성 벼락','Seven-Star Thunder','七星の雷','七星落雷'),('마력 폭주','신기묘산','Divine Stratagem','神機妙算','神机妙算'),('유성 낙하','동남풍 화공','East Wind Fire','東南の風・火計','东风火攻'),
('그림자 찌르기','방울 기습','Bell Ambush','鈴の奇襲','铃铛奇袭'),('칼날 부채','비도 난무','Flying Knives','飛刀乱舞','飞刀乱舞'),('"은신", 20','"수로 잠행", 20'),('독 안개','독연기','Poison Smoke','毒煙','毒烟'),
('심판의 대검','상산 용신창','Dragon Spear of Changshan','常山竜神槍','常山龙神枪'),('피의 휠윈드','언월 대회전','Great Crescent Whirl','偃月大旋回','偃月大回旋'),('천 개의 화살','강동 만시우','Ten Thousand Arrows of Jiangdong','江東万矢雨','江东万箭雨'),('그림자 난무','백기 야습','Hundred Riders\' Night Raid','百騎夜襲','百骑劫营'),('새벽의 종소리','새벽의 북소리','Drums of Dawn','暁の太鼓','黎明战鼓'),('전투 함성','출정의 함성','Battle Cry','出陣の雄叫び','出征战吼'),
# 무기 이름
("n:'장검'","n:'청강검'"),("n:'대검'","n:'청룡도'"),("n:'장궁'","n:'철태궁'"),("n:'쌍단검'","n:'쌍비도'"),("n:'마법 지팡이'","n:'깃털 부채'"),
# 여포 토벌
('용이 목을 뒤로 젖히면 불이 나와요. 옆으로 피해요','적토마가 목을 뒤로 젖히면 불바람이 나와요. 옆으로 피해요','When Red Hare rears its head back, a fire gale follows. Dodge to the side','赤兎馬が首を引いたら炎の風が来ます。横に避けて','赤兔马仰头时会喷出火风，快往旁边躲'),
('불의 숨결','적토 불바람','Red Hare Fire Gale','赤兎の炎風','赤兔火风'),('발톱 내려치기','방천극 내려치기','Halberd Slam','方天戟の叩きつけ','方天戟重劈'),('"불비"','"불화살 비"'),("'불비'","'불화살 비'"),('날개 폭풍','불꽃 돌풍','Flame Gust','炎の突風','烈焰狂风'),
('깃발 아래 모여 용 토벌','깃발 아래 모여 여포 토벌','Gather under the banner and face Lü Bu','旗の下に集い呂布を討つ','齐聚旗下讨伐吕布'),
('혈맹 모두가 용의 둥지에 모였어요','의군 모두가 호로관에 모였어요','The whole host has gathered at Hulao Pass','義軍の全員が虎牢関に集まりました','义军全员集结于虎牢关'),
('붉은용','여포','Lü Bu','呂布','吕布'),
# 적 이름
('떠도는 시체','황건 잔당','Yellow Turban Remnant','黄巾の残党','黄巾余党'),('숲 오크 대장','황건 역사 대장','Yellow Turban Brute Captain','黄巾力士の隊長','黄巾力士队长'),('숲 오크 격퇴','황건 거한 격퇴','Drive off the giant','黄巾の巨漢を撃退','击退黄巾巨汉'),('숲 오크','황건 역사','Yellow Turban Brute','黄巾力士','黄巾力士'),('얼어붙은 해골','강족 창병','Qiang Spearman','羌族の槍兵','羌族枪兵'),('늪의 시체','남만 병사','Nanman Warrior','南蛮兵','南蛮兵'),('성터 악귀','상국부 친위병','Chancellor\'s Guard','相国の親衛兵','相国亲卫'),
]
def N(ko,new,en,ja,zh): SUB.append((ko,new,en,ja,zh))
for r in '''가시갈기|흰이마범|Pale-Brow Tiger|白額虎|白额虎
설원파수곰|설산흑곰|Snow Mountain Bear|雪山の黒熊|雪山黑熊
늪등불할멈|늪무당할멈|Marsh Shaman|沼の巫女婆|沼泽巫婆
잿빛가고일|검은독수리|Black Eagle|黒鷲|黑鹰
붉은집행관|맹장화웅|Hua Xiong|猛将華雄|猛将华雄
곡창쥐왕|남만흑표범|Nanman Panther|南蛮の黒豹|南蛮黑豹
강비늘|장강교룡|Yangtze Serpent|長江の蛟竜|长江蛟龙
청동종병|거인올돌골|Wutugu the Giant|巨人兀突骨|巨人兀突骨
망령창기병|토용창기병|Clay Lancer|兵馬俑の槍騎兵|陶俑枪骑兵
일식의사도|부적날개사자|Talisman Herald|符の翼の使者|符翼使者
녹각수호목|지공장군장보|Zhang Bao, Lord of Earth|地公将軍張宝|地公将军张宝
빙정거인|강족맹장월길|Yue Ji of the Qiang|羌の猛将越吉|羌族猛将越吉
심연의포식자|늪의타사대왕|King Duosi|沼の朶思大王|沼泽朵思大王
봉인의재상|상국동탁|Chancellor Dong Zhuo|相国董卓|相国董卓
황금포식충|남만전투코끼리|Nanman War Elephant|南蛮の戦象|南蛮战象
세갈래강신|삼두교룡|Three-Headed Serpent|三頭の蛟竜|三头蛟龙
종탑거미|움직이는정란|Walking Siege Tower|歩く井闌|行走井阑
망령대장|토용대장군|Clay Warlord|兵馬俑の大将軍|陶俑大将军
검은태양|천공장군장각|Zhang Jue, Lord of Heaven|天公将軍張角|天公将军张角
숲멧돼지|성난멧돼지|Raging Boar|怒れる猪|狂怒野猪
산적궁수|황건활잡이|Yellow Turban Bowman|黄巾の弓兵|黄巾弓手
숲오크|황건역사|Yellow Turban Brute|黄巾力士|黄巾力士
눈늑대|서량늑대|Xiliang Wolf|西涼の狼|西凉狼
서리박쥐|설산매|Snow Hawk|雪山の鷹|雪山鹰
빙창병|강족창병|Qiang Spearman|羌族の槍兵|羌族枪兵
늪두꺼비|늪악어|Marsh Crocodile|沼のワニ|沼泽鳄鱼
흡혈거머리|남만독사|Nanman Viper|南蛮の毒蛇|南蛮毒蛇
진흙게|가시목우|Spiked Wooden Ox|棘の木牛|尖刺木牛
잿빛사냥개|서량사냥개|Xiliang Hound|西涼の猟犬|西凉猎犬
넝마시체|떠돌이도적|Wandering Bandit|流れの賊|流浪盗贼
폐허도깨비|횃불산적|Torch Raider|松明の山賊|火把山贼
왕궁근위|황궁금군|Palace Guard|皇宮の禁軍|皇宫禁军
석궁병|연노병|Repeater Crossbowman|連弩兵|连弩兵
화염연금술사|화공술사|Fire Adept|火計の術士|火攻术士
하수쥐|들승냥이|Wild Jackal|野の山犬|野豺
곡물딱정벌레|거북충차|Turtle Ram|亀甲の衝車|龟甲冲车
복면도적|복면수적|Masked River Pirate|覆面の水賊|蒙面水贼
강철등거북|등갑들소|Rattan-Armored Ox|藤甲の野牛|藤甲野牛
전기뱀장어|강이무기|River Wyrm|川の大蛇|江中大蟒
물정령|수군술사|Naval Adept|水軍の術士|水军术士
청동인형|청동역사|Bronze Guardian|青銅の力士|青铜力士
해골병사|토용병사|Clay Soldier|兵馬俑の兵士|陶俑士兵
동굴박쥐|먹박쥐|Ink Bat|墨コウモリ|墨蝠
광산난쟁이|땅굴병|Tunneler|坑道兵|地道兵
빈갑옷|토용중장병|Clay Heavy Guard|兵馬俑の重装兵|陶俑重装兵
유령궁수|토용활병|Clay Archer|兵馬俑の弓兵|陶俑弓兵
흑요사제|흑천도사|Black Sky Priest|黒天の道士|黑天道士
불씨비룡|불꽃매|Flame Hawk|炎の鷹|烈焰鹰
가시돌진|맹수돌진|Savage Charge|猛獣突進|猛兽冲锋
늪불저주|늪불주술|Marsh Fire Hex|沼火の呪術|沼火咒术
모루강타|패왕강타|Overlord Strike|覇王の一撃|霸王重击
빙하붕괴|설산붕괴|Avalanche|雪崩|雪山崩塌
뿌리쇄도|땅가시쇄도|Earth Spikes|地の棘|地刺涌动
사슬포획|표범도약|Panther Leap|豹の跳躍|黑豹飞扑
서리폭풍|북풍폭풍|North Wind Storm|北風の嵐|北风风暴
시간역류|도원결의|Peach Garden Oath|桃園の誓い|桃园结义
심연촉수|독사무리|Nest of Vipers|毒蛇の群れ|毒蛇群
얼음발톱|흑곰발톱|Bear Claw|黒熊の爪|黑熊利爪
왕실낙인|상국낙인|Chancellor's Brand|相国の烙印|相国烙印
유령쇄도|기병쇄도|Cavalry Rush|騎兵突撃|骑兵突击
종루공명|쇠뇌일제사|Ballista Volley|弩の一斉射|连弩齐射
종추강타|철퇴강타|Mace Crush|鉄槌の一撃|铁锤重击
참나무회전|강동회전베기|Jiangdong Whirl|江東旋回斬り|江东回旋斩
처형도끼|사수관참격|Sishui Slash|汜水関の斬撃|汜水关斩击
역화염숨결|역불바람|Backdraft|逆巻く炎風|逆火风
화염숨결|불바람|Fire Gale|炎の風|火风
흑일강림|흑천강림|Black Sky Descends|黒天降臨|黑天降临
뿌리 휘두르기|석장 휘두르기|Staff Sweep|錫杖なぎ払い|锡杖横扫
가시 뿌리|땅가시|Earth Spikes|地の棘|地刺
덩굴 채찍|노란 회오리|Yellow Whirlwind|黄色い旋風|黄色旋风
서리 곤봉|쇠몽치 내려치기|Iron Mace|鉄槌の叩きつけ|铁锤下砸
빙벽 후리기|쇠몽치 후리기|Mace Sweep|鉄槌なぎ払い|铁锤横扫
촉수 후리기|독사 후리기|Viper Sweep|毒蛇なぎ払い|毒蛇横扫
왕홀 찍기|옥장 찍기|Jade Staff Slam|玉杖の一撃|玉杖重击
핏빛 광선|붉은 섬광|Crimson Flash|赤い閃光|赤红闪光
왕의 장막|상국의 장막|Chancellor's Veil|相国の帳|相国帷幕
앞다리 찍기|코끼리 발 찍기|Elephant Stomp|象の踏みつけ|巨象践踏
날개 돌풍|군기 돌풍|Banner Gust|軍旗の突風|军旗狂风
곡식 폭풍|흙먼지 폭풍|Dust Storm|砂塵の嵐|沙尘暴
다리 찌르기|쇠뇌 찌르기|Bolt Thrust|弩の突き|弩枪突刺
거미줄 덫|갈고리 그물|Hook Net|鉤の網|钩网
창날 베기|방천극 베기|Halberd Slash|方天戟の斬撃|方天戟斩
유령 창 던지기|창 던지기|Spear Throw|槍投げ|投枪
망령 돌진|철기 돌진|Iron Cavalry Charge|鉄騎突撃|铁骑冲锋
그림자 손|부적 손|Talisman Hand|符の手|符咒之手
가시관|부적 고리|Talisman Ring|符の輪|符环
얼음검 내려치기|의천검 내려치기|Yitian Blade Slam|倚天の剣の一撃|倚天剑重劈
서리 베기|의천검 베기|Yitian Slash|倚天の斬撃|倚天斩
빙창|북풍 창격|North Wind Lance|北風の槍撃|北风枪击
서리 고리|북풍 고리|North Wind Ring|北風の輪|北风环
철퇴 내려치기|언월도 내려치기|Glaive Slam|偃月刀の一撃|偃月刀重劈
망치 후리기|언월도 후리기|Glaive Sweep|偃月刀なぎ払い|偃月刀横扫
쇳물 불씨|맹주의 불씨|Warlord's Embers|盟主の火種|盟主火种
도끼 베기|고정도 베기|Blade Cut|古錠刀の斬撃|古锭刀斩
지팡이 섬광|비도 섬광|Knife Flash|飛刀の閃光|飞刀闪光
깃털 부채|깃털 부채|Feather Fan|羽扇|羽扇
왕검 찌르기|쌍고검 찌르기|Twin Sword Thrust|双股剣の突き|双股剑突刺
시간 고리|복사꽃 고리|Peach Blossom Ring|桃の花の輪|桃花环
뿌리|땅가시|Earth|地|地'''.split('\n')[:-1]:
    N(*r.split('|'))
# 사람 이름 (의군 무장 열여섯)
for r in '''별지기|샛별궁수|Morning Star|明星の弓手|启明弓手
회색늑대|잿빛범|Ash Tiger|灰の虎|灰虎
은빛창|백은창|Silver Lance|白銀の槍|白银枪
숲지기|대숲지기|Bamboo Warden|竹林の番人|竹林守望
불씨노인|화로노인|Old Brazier|火鉢の老人|火炉老人
망치든손|쇠메든손|Ironmallet|大槌の手|铁锤手
흰까마귀|흰제비|White Swallow|白燕|白燕
새벽종지기|새벽북지기|Dawn Drummer|暁の太鼓番|黎明鼓手
북쪽바람|북방서생|Northern Scholar|北の書生|北方书生
굽은칼|휜칼|Crooked Blade|曲がり刀|弯刀客
촛불수녀|약초낭자|Herb Maiden|薬草の娘|药草姑娘
낡은활|늙은활|Old Bow|古い弓|老弓
작은방패|작은등패|Little Shield|小さな藤牌|小藤牌
노란등불|노란등롱|Yellow Lantern|黄色い灯籠|黄灯笼
신입기사|신병철이|Recruit Tie|新兵の鉄|新兵阿铁
견습마법사|견습책사|Novice Strategist|見習い軍師|见习谋士'''.split('\n'): N(*r.split('|'))
# 여섯 세력과 군주
for r in '''얼음군주 발토르|위왕 조조|Cao Cao, King of Wei|魏王曹操|魏王曹操
흰늑대 이르사|호위 허저|Xu Chu the Guard|護衛許褚|护卫许褚
빙벽 하켄|철벽 조인|Cao Ren the Wall|鉄壁曹仁|铁壁曹仁
철혈공 드라간|맹주 원소|Yuan Shao, League Chief|盟主袁紹|盟主袁绍
쇠망치 오르덴|선봉 안량|Yan Liang|先鋒顔良|先锋颜良
방패장 벨타|맹장 문추|Wen Chou|猛将文醜|猛将文丑
참나무왕 고드릭|오왕 손권|Sun Quan, King of Wu|呉王孫権|吴王孙权
붉은도끼 마론|불꽃 황개|Huang Gai|烈火の黄蓋|烈火黄盖
사냥꾼 셀라|활잡이 손상향|Sun Shangxiang|弓腰姫孫尚香|弓腰姬孙尚香
밤의 여백작 네라|남만여걸 축융|Lady Zhurong|南蛮の女傑祝融|南蛮女杰祝融
그림자 코르보|남만왕 맹획|Meng Huo|南蛮王孟獲|南蛮王孟获
독깃 시빌|대래동주|Chief Dailai|帯来洞主|带来洞主
노군주 에델바르|한중왕 유비|Liu Bei, King of Hanzhong|漢中王劉備|汉中王刘备
맹세지기 루펜|호걸 장익덕|Zhang Yide|豪傑張翼徳|豪杰张翼德
늙은창 토마|노장 황충|Huang Zhong|老将黄忠|老将黄忠
서리송곳니|위나라|Wei|魏|魏国
강철서약|하북군|Hebei|河北軍|河北军
붉은참나무|오나라|Wu|呉|吴国
밤까마귀단|남만군|Nanman|南蛮軍|南蛮军
오래된맹세|촉나라|Shu|蜀|蜀国
새벽기사단|새벽의용군|Dawn Volunteers|暁の義勇軍|黎明义勇军
백발늑대|백발장군|White-Haired General|白髪将軍|白发将军
발토르|조조|Cao Cao|曹操|曹操
드라간|원소|Yuan Shao|袁紹|袁绍
고드릭|손권|Sun Quan|孫権|孙权
네라|축융|Zhurong|祝融|祝融
에델바르|유비|Liu Bei|劉備|刘备
왕의 성문|낙양 성문|Luoyang Gate|洛陽の城門|洛阳城门
왕의 성|낙양성|Luoyang|洛陽城|洛阳城
용머리 성|사수관|Sishui Pass|汜水関|汜水关
달그늘 성|하비성|Xiapi|下邳城|下邳城
서리 관문|동관|Tong Pass|潼関|潼关
강가 초소|적벽 수채|Red Cliffs Camp|赤壁の水寨|赤壁水寨
언덕 요새|정군산 요새|Mt. Dingjun Fort|定軍山の砦|定军山寨
숲지기 성|형주성|Jingzhou|荊州城|荆州城
철벽 성|합비성|Hefei|合肥城|合肥城
용의 둥지|호로관|Hulao Pass|虎牢関|虎牢关
마을 광장|탁현 장터|Zhuo Market|涿県の市場|涿县集市
검은 숲|황건 숲|Yellow Turban Woods|黄巾の森|黄巾密林
서리 고개|기산 고개|Qishan Pass|祁山の峠|祁山山口
썩은 늪|남만 늪|Nanman Marsh|南蛮の沼|南蛮沼泽
그림자 성터|장안 옛터|Ruins of Chang'an|長安の跡|长安旧址'''.split('\n'): N(*r.split('|'))
LIST={ # 따옴표 안의 이름만 바꿔요
'마법 지팡이':('깃털 부채','Feather Fan','羽扇','羽扇'),'장검':('청강검','Azure Blade','青釭の剣','青釭剑'),'대검':('청룡도','Green Dragon Blade','青龍刀','青龙刀'),'쌍단검':('쌍비도','Twin Blades','双飛刀','双飞刀'),'장궁':('철태궁','Iron Bow','鉄胎弓','铁胎弓'),
'눈발':('청주병','Qingzhou Foot','青州兵','青州兵'),'서릿발':('호표기','Tiger Rider','虎豹騎','虎豹骑'),'고드름':('허도창','Xudu Spear','許都の槍','许都枪'),'흰숨':('업성궁','Ye Bow','鄴の弓','邺城弓'),'얼음장':('중원순','Central Shield','中原の盾','中原盾'),
'무쇠':('기주병','Jizhou Foot','冀州兵','冀州兵'),'대장간':('병주창','Bingzhou Spear','并州の槍','并州枪'),'쇠사슬':('유주궁','Youzhou Bow','幽州の弓','幽州弓'),'징박이':('청하검','Qinghe Blade','清河の剣','清河剑'),'모루':('업군방','Ye Shield','鄴郡の盾','邺郡盾'),
'도토리':('건업병','Jianye Foot','建業兵','建业兵'),'붉은잎':('시상창','Chaisang Spear','柴桑の槍','柴桑枪'),'껍질':('단양검','Danyang Blade','丹陽の剣','丹阳剑'),'그루터기':('회계궁','Kuaiji Bow','会稽の弓','会稽弓'),'가지':('여강방','Lujiang Shield','廬江の盾','庐江盾'),
'깃털':('등갑병','Rattan Foot','藤甲兵','藤甲兵'),'한밤':('독화살','Poison Dart','毒矢','毒箭手'),'까만눈':('표범탈','Panther Mask','豹の面','豹面'),'둥지':('코끼리몰이','Elephant Driver','象使い','驯象人'),'달그림자':('북소리','Drumbeat','太鼓の音','鼓声'),
'서약':('백이병','White Feather','白毦兵','白毦兵'),'유언':('무당비','Flying Guard','無当飛軍','无当飞军'),'낡은방패':('성도창','Chengdu Spear','成都の槍','成都枪'),'묵은빚':('한중궁','Hanzhong Bow','漢中の弓','汉中弓'),'회색수염':('강주방','Jiangzhou Shield','江州の盾','江州盾'),
'깃발지기':('기수','Standard Bearer','旗手','旗手'),'불사조':('봉황','Phoenix','鳳凰','凤凰'),
}
# 이야기 50편
ST='''혈맹의 집결|의군의 집결|The Host Gathers|義軍の集結|义军集结
새벽기사단의 마지막 모집 날, 해가 질 무렵에야 한 사람이 왔다.|새벽의용군의 마지막 모집 날, 해가 질 무렵에야 한 사람이 왔다.|On the last day of recruiting for the Dawn Volunteers, only one person came, just before sunset.|暁の義勇軍が兵を募る最後の日、日暮れ間際にようやく一人がやって来た。|黎明义勇军募兵的最后一天，直到日落时分才来了一个人。
성문이 닫히기도 전에 시장에서 비명이 터졌다. 신입은 검보다 방패를 먼저 들었다.|성문이 닫히기도 전에 장터에서 비명이 터졌다. 황건적이었다. 신병은 검보다 방패를 먼저 들었다.|Before the gate had even closed, screams rose from the market. Yellow Turbans. The recruit raised a shield before a sword.|城門が閉まる前に市場から悲鳴が上がった。黄巾賊だ。新兵は剣より先に盾を取った。|城门还没关上，集市就传来惨叫。是黄巾贼。新兵先举起了盾，而不是剑。
사라진 정찰대가 남긴 건 가시나무에 걸린 망토 한 조각이었다.|사라진 척후가 남긴 건 대나무에 걸린 전포 한 조각이었다.|All the lost scouts left was a scrap of war cloak caught on the bamboo.|消えた斥候が残したのは、竹に引っかかった戦袍の切れ端だけだった。|失踪的斥候只留下挂在竹枝上的一片战袍。
정찰대 추적|척후 추적|Track the scouts|斥候を追う|追踪斥候
천막은 안쪽에서 찢어졌다. 식은 잿더미에 왕실의 붉은 밀랍이 남아 있었다.|천막은 안쪽에서 찢어졌다. 식은 잿더미에 상국부의 붉은 봉랍이 남아 있었다.|The tent had been torn from the inside. Red sealing wax of the chancellor's office lay in the cold ashes.|天幕は内側から裂かれていた。冷えた灰の中に相国府の赤い封蝋が残っていた。|帐篷是从里面撕开的。冷透的灰烬里留着相国府的红色封蜡。
왕실에서 철수 명령을 내렸을까요?|조정에서 철수 명령을 내렸을까요?|Did the court order a retreat?|朝廷が撤退を命じたのでしょうか？|是朝廷下的撤退令吗？
밀랍 회수|봉랍 회수|Recover the seal wax|封蝋を回収|取回封蜡
숲의 포식자|숲의 거한|The Giant in the Woods|森の巨漢|林中巨汉
바위처럼 보이던 것이 일어섰다. 신입이 방패를 두드리자 오크가 고개를 돌렸다.|바위처럼 보이던 것이 일어섰다. 신병이 방패를 두드리자 누런 두건의 거한이 고개를 돌렸다.|What had looked like a boulder stood up. The recruit beat a shield, and the giant in the yellow turban turned his head.|岩に見えたものが立ち上がった。新兵が盾を叩くと、黄色い頭巾の巨漢が振り向いた。|看似岩石的东西站了起来。新兵敲响盾牌，头裹黄巾的巨汉转过头来。
다리 끝에서 손 하나가 올라왔다. 손목엔 적군의 푸른 끈이 감겨 있었다.|다리 끝에서 손 하나가 올라왔다. 손목엔 위나라 군의 푸른 끈이 감겨 있었다.|A hand reached up at the end of the bridge. Around the wrist was the blue cord of the Wei army.|橋の端から手が一つ伸びてきた。手首には魏軍の青い紐が巻かれていた。|桥头伸上来一只手，手腕上缠着魏军的蓝绳。
서리송곳니 병사야.|위나라 병사야.|He's a Wei soldier.|魏の兵士だ。|是魏国的士兵。
성벽에 새벽의 깃발이 올랐다. 패배한 발토르가 붉은 봉인의 반쪽을 내밀었다.|성벽에 새벽의 깃발이 올랐다. 물러나던 조조가 붉은 봉인의 반쪽을 내밀었다.|The dawn banner rose over the wall. Withdrawing, Cao Cao held out half of a red seal.|城壁に暁の旗が上がった。退く曹操が赤い封印の半分を差し出した。|城墙上升起黎明之旗。撤退的曹操递出半块红色封印。
저 투구들, 안이 비었어요.|저 투구들, 안이 비었어요. 흙으로 빚은 병사예요.|Those helmets are empty. They're soldiers shaped from clay.|あの兜、中が空です。土で作られた兵士です。|那些头盔里是空的，是泥塑的士兵。
종탑 안에서 수문 열쇠가 나왔다. 이 마을은 왕실이 수문을 닫던 날 잠겼다.|종루 안에서 수문 열쇠가 나왔다. 이 마을은 상국이 수문을 닫던 날 잠겼다.|The sluice key turned up inside the bell tower. This village drowned the day the chancellor shut the gates.|鐘楼の中から水門の鍵が出てきた。この村は相国が水門を閉じた日に沈んだ。|钟楼里找到了水闸的钥匙。这个村子在相国关闭水闸那天被淹没。
저주받은 기사단|흙으로 빚은 군대|The Army of Clay|土の軍勢|泥塑大军
먼저 떠난 선배들이 길을 막았다. 방패 한복판에 낯익은 성탑이 새겨져 있었다.|먼저 떠난 선배들의 얼굴을 한 토용이 길을 막았다. 방패 한복판에 낯익은 깃발이 새겨져 있었다.|Clay figures bearing the faces of fallen elders blocked the road. A familiar banner was carved on their shields.|先に逝った先輩たちの顔をした兵馬俑が道を塞いだ。盾の真ん中には見慣れた旗が刻まれていた。|长着已故前辈面孔的陶俑挡住去路，盾牌正中刻着熟悉的旗帜。
재상이 붉은 봉인을 쪼갤 때마다 갑옷들이 일어섰다. 왕실의 철수 명령도 그의 손을 거쳤다.|동탁이 붉은 봉인을 쪼갤 때마다 토용들이 일어섰다. 조정의 철수 명령도 그의 손을 거쳤다.|Each time Dong Zhuo split a red seal, more clay soldiers rose. The court's retreat order had passed through his hands too.|董卓が赤い封印を割るたびに兵馬俑が立ち上がった。朝廷の撤退命令も彼の手を経ていた。|董卓每掰开一块红色封印，就有陶俑站起。朝廷的撤退令也经过了他的手。
죽은 병사는 다시는 명령을 거역하지 않지.|흙으로 빚은 병사는 명령을 거역하지 않지.|Soldiers of clay never disobey.|土の兵士は命令に背かぬ。|泥塑的士兵从不违抗命令。
재상 추적|동탁 추적|Pursue Dong Zhuo|董卓を追う|追击董卓
죽은 자들의 땅|흙 병사의 늪|Marsh of Clay Soldiers|土の兵の沼|泥兵之沼
둑이 갈라졌다. 백발늑대는 도끼를 돌 틈에 박고 제자에게 등을 보였다.|둑이 갈라졌다. 백발장군은 도끼를 돌 틈에 박고 제자에게 등을 보였다.|The dike split. The White-Haired General wedged his axe between the stones and turned his back to his pupil.|堤が割れた。白髪将軍は斧を石の隙間に打ち込み、弟子に背を向けた。|堤坝裂开。白发将军把斧头楔进石缝，背对着弟子。
허물어진 성벽 위에 기운 깃발이 올랐다. 새벽기사단에 처음으로 주소가 생겼다.|허물어진 성벽 위에 기운 깃발이 올랐다. 새벽의용군에 처음으로 제 집이 생겼다.|A patched banner rose over the broken wall. For the first time the Dawn Volunteers had a home.|崩れた城壁に継ぎだらけの旗が上がった。暁の義勇軍に初めて我が家ができた。|残破的城墙上升起补丁旗帜，黎明义勇军第一次有了自己的家。
붉은 용|적토마|Red Hare|赤兎馬|赤兔马
망치 소리에 지붕 아래 산이 움직였다. 용의 발목에는 왕실의 쇠사슬이 박혀 있었다.|망치 소리에 지붕 아래 그림자가 움직였다. 불빛 갈기의 말, 적토마의 발목에는 상국부의 쇠사슬이 박혀 있었다.|At the sound of hammers a shadow stirred beneath the roof. It was Red Hare, the flame-maned horse, its ankle chained by the chancellor.|槌の音に屋根の下の影が動いた。炎のたてがみの馬、赤兎馬の足首には相国府の鎖が食い込んでいた。|锤声惊动了屋檐下的影子。那是鬃毛如火的赤兔马，脚踝上锁着相国府的铁链。
용의 속박 해제|적토마의 사슬 풀기|Free Red Hare|赤兎馬の鎖を解く|解开赤兔马的锁链
용의 심장|적토마의 편자|Red Hare's Horseshoe|赤兎馬の蹄鉄|赤兔马的蹄铁
풀려난 용이 남긴 비늘 한 장. 대장장이는 그 불씨를 검 속에 가뒀다.|풀려난 적토마가 남긴 편자 하나. 대장장이는 그 불씨를 칠성검 속에 가뒀다.|Freed, Red Hare left one horseshoe behind. The smith sealed its ember inside the Seven-Star Sword.|解き放たれた赤兎馬が残した蹄鉄一つ。鍛冶屋はその火種を七星剣に封じた。|获得自由的赤兔马留下一只蹄铁。铁匠把它的火种封进了七星剑。
심장검 제작|칠성검 제작|Forge the Seven-Star Sword|七星剣を鍛える|铸造七星剑
다섯 군주의 연합|다섯 군주의 연합|League of Five Lords|五人の君主の連合|五路诸侯联盟
재상은 다섯 군주에게 각기 다른 약속을 했다. 약속의 대가는 모두 새벽기사단의 깃발이었다.|동탁은 다섯 군주에게 각기 다른 약속을 했다. 약속의 대가는 모두 새벽의용군의 깃발이었다.|Dong Zhuo made each of the five lords a different promise. The price was always the banner of the Dawn Volunteers.|董卓は五人の君主にそれぞれ違う約束をした。その代価はどれも暁の義勇軍の旗だった。|董卓对五位君主许下不同的诺言，代价全是黎明义勇军的旗帜。
왕도로 오르는 길마다 옛 피난민들이 등불을 걸었다.|낙양으로 오르는 길마다 옛 피난민들이 등롱을 걸었다.|On every road up to Luoyang, the old refugees hung lanterns.|洛陽へ上る道ごとに、かつての避難民たちが灯籠を掛けた。|通往洛阳的每条路上，昔日的难民都挂起了灯笼。
왕도 진입|낙양 진입|Enter Luoyang|洛陽へ入る|进入洛阳
무너지는 왕좌|무너지는 옥좌|The Falling Throne|崩れる玉座|崩塌的宝座
왕좌 뒤에 거대한 붉은 봉인이 있었다. 검이 닿자 재상의 명령이 끊겼다.|옥좌 뒤에 거대한 붉은 봉인이 있었다. 칠성검이 닿자 동탁의 명령이 끊겼다.|Behind the throne was a huge red seal. At the touch of the Seven-Star Sword, Dong Zhuo's command broke.|玉座の後ろに巨大な赤い封印があった。七星剣が触れると董卓の命令が途切れた。|宝座后有一枚巨大的红色封印。七星剑一碰，董卓的命令便断了。
왕좌의 봉인 파괴|옥좌의 봉인 파괴|Break the throne's seal|玉座の封印を壊す|破坏宝座的封印
신입에서 성주까지|신병에서 제후까지|From Recruit to Marquis|新兵から諸侯へ|从新兵到诸侯
빵은 구울 줄 압니다.|만두는 빚을 줄 압니다.|I know how to make dumplings.|饅頭なら作れます。|我会包馒头。
성주 즉위|제후 즉위|Become marquis|諸侯となる|受封诸侯
왕의 성|낙양성|Luoyang|洛陽城|洛阳城
빈 곡간|빈 곳간|The Empty Granary|空の米蔵|空粮仓
대관식 음식이 마지막 식량이었다. 곡간 구석에 밀알 일곱 톨이 남았다.|즉위 잔치가 마지막 식량이었다. 곳간 구석에 밀알 일곱 톨이 남았다.|The feast of the investiture was the last of the food. Seven grains of wheat remained in a corner of the granary.|即位の宴が最後の食糧だった。米蔵の隅に麦が七粒残っていた。|受封宴用掉了最后的粮食。粮仓角落只剩七粒麦子。
왕실 창고 조사|황실 창고 조사|Search the imperial stores|皇室の倉を調べる|调查皇室仓库
동굴 안의 도둑들은 굳은 빵을 물에 불려 아이들에게 나눠 주고 있었다.|동굴 안의 도둑들은 굳은 만두를 물에 불려 아이들에게 나눠 주고 있었다.|The thieves in the cave were softening stale buns in water for the children.|洞窟の盗賊たちは、固くなった饅頭を水でふやかして子どもたちに分けていた。|洞里的盗贼正把发硬的馒头泡软，分给孩子们。
성문을 열고 식탁을 길게 이었다. 새 신입이 첫 빵을 반으로 갈랐다.|성문을 열고 식탁을 길게 이었다. 새 신병이 첫 만두를 반으로 갈랐다.|They opened the gate and joined the tables in one long line. The new recruit split the first bun in half.|城門を開き、食卓を長くつなげた。新しい新兵が最初の饅頭を半分に割った。|城门大开，长桌相连。新来的新兵把第一个馒头掰成两半。
어느 쪽이 성주님 몫입니까?|어느 쪽이 주공 몫입니까?|Which half is yours, my lord?|どちらが主公の分ですか？|哪一半是主公的？
기도당 벽의 오래된 물자국이 지금 수면보다 한 뼘 높았다.|사당 벽의 오래된 물자국이 지금 수면보다 한 뼘 높았다.|The old waterline on the shrine wall was a hand above today's water.|祠の壁の古い水跡は、今の水面より一尺高かった。|祠堂墙上的旧水痕比现在的水面高出一掌。
수문을 열면 북쪽 땅이 잠긴다. 발토르는 지도 위에 제삼의 물길을 그었다.|수문을 열면 북쪽 땅이 잠긴다. 조조는 지도 위에 셋째 물길을 그었다.|Opening the gate would flood the north. Cao Cao drew a third channel on the map.|水門を開けば北の地が沈む。曹操は地図に第三の水路を引いた。|打开水闸会淹没北方。曹操在地图上画出第三条水道。
심장검이 사슬을 끊었다. 마른 계곡으로 강물이 쏟아지면서 오래된 계단이 드러났다.|칠성검이 사슬을 끊었다. 마른 계곡으로 강물이 쏟아지면서 오래된 계단이 드러났다.|The Seven-Star Sword cut the chain. As the river poured into the dry valley, ancient stairs appeared.|七星剣が鎖を断った。涸れ谷に川の水が流れ込み、古い階段が現れた。|七星剑斩断锁链。江水涌入干涸的山谷，露出古老的石阶。
물에 잠겨 있던 계단은 왕실 기록고로 이어졌다. 바닥에 도끼가 끌린 흔적이 있었다.|물에 잠겨 있던 계단은 황실 서고로 이어졌다. 바닥에 도끼가 끌린 흔적이 있었다.|The drowned stairs led to the imperial archive. Drag marks of an axe ran along the floor.|水没していた階段は皇室の書庫へ続いていた。床には斧を引きずった跡があった。|水下的石阶通向皇室书库。地上有斧头拖过的痕迹。
기록고 진입|서고 진입|Enter the archive|書庫へ入る|进入书库
벽화 속 용은 성 아래 묶여 있었다. 용이 지키던 종을 왕실이 빼앗은 날부터 죽은 자들이 길을 잃었다.|벽화 속 붉은 말은 성 아래 묶여 있었다. 말이 지키던 종을 상국이 빼앗은 날부터 토용들이 길을 잃었다.|In the mural a red horse was chained beneath the city. Since the day the chancellor took the bell it guarded, the clay soldiers had lost their way.|壁画の赤い馬は城の下に繋がれていた。馬が守っていた鐘を相国が奪った日から、兵馬俑は道を失った。|壁画中的红马被锁在城下。自从相国夺走它守护的钟，陶俑们便迷失了方向。
대장장이가 심장검을 모루 위에 놓았다. 용의 불씨가 청동 틈을 따라 흘렀다.|대장장이가 칠성검을 모루 위에 놓았다. 적토마의 불씨가 청동 틈을 따라 흘렀다.|The smith laid the Seven-Star Sword on the anvil. Red Hare's ember ran along the crack in the bronze.|鍛冶屋が七星剣を金床に置いた。赤兎馬の火種が青銅の割れ目を伝って流れた。|铁匠把七星剑放上铁砧。赤兔马的火种沿着青铜裂缝流淌。
빈 갑옷의 행렬|토용의 행렬|March of the Clay Army|兵馬俑の行列|陶俑的行列
종이 제 모습을 찾자 빈 갑옷들이 왕도로 몰려들었다. 종 안에는 소리를 낼 추가 없었다.|종이 제 모습을 찾자 토용들이 낙양으로 몰려들었다. 종을 울릴 당목이 없었다.|As the bell was made whole, the clay army closed on Luoyang. But there was no striker to ring it.|鐘が元の姿に戻ると、兵馬俑が洛陽へ押し寄せた。だが鐘を鳴らす撞木がなかった。|钟恢复原貌后，陶俑大军涌向洛阳。却没有能敲响它的钟槌。
발토르가 먼저 오른손 장갑을 벗었다. 네 개의 장갑이 뒤따랐다.|조조가 먼저 오른손 장갑을 벗었다. 네 개의 장갑이 뒤따랐다.|Cao Cao took off his right glove first. Four more followed.|曹操がまず右の籠手を外した。四つの籠手が続いた。|曹操率先摘下右手的手套，另外四只随之放下。
낡은활은 마지막 화살을 적의 머리 위로 보냈다. 길을 밝힐 불씨가 소나무 사이에 걸렸다.|늙은활은 마지막 화살을 적의 머리 위로 보냈다. 길을 밝힐 불씨가 소나무 사이에 걸렸다.|Old Bow sent the last arrow over the enemy's heads. An ember to light the way caught among the pines.|古い弓は最後の矢を敵の頭上へ放った。道を照らす火種が松の間に掛かった。|老弓把最后一箭射过敌人头顶，照路的火种挂在松林之间。
왕성을 비워라|황성을 비워라|Empty the Palace|皇城を空けよ|撤空皇城
갑옷들이 성벽을 넘었다. 성주는 궁전의 마지막 문까지 열어 두었다.|토용들이 성벽을 넘었다. 제후는 궁궐의 마지막 문까지 열어 두었다.|The clay soldiers came over the wall. The marquis left even the last palace door open.|兵馬俑が城壁を越えた。諸侯は宮殿の最後の扉まで開け放った。|陶俑越过城墙。诸侯连宫殿的最后一扇门都敞开了。
왕좌를 내주실 겁니까?|옥좌를 내주실 겁니까?|Will you give up the throne?|玉座を明け渡すのですか？|您要让出宝座吗？
왕관의 무게|금관의 무게|Weight of the Crown|金冠の重さ|金冠之重
새 신입이 저울에 왕관을 올렸다. 종추에 모자라던 무게와 꼭 같았다.|새 신병이 저울에 금관을 올렸다. 당목 쇠머리에 모자라던 무게와 꼭 같았다.|The new recruit set the golden crown on the scale. It matched exactly the weight the striker's head was missing.|新しい新兵が金冠を秤に載せた。撞木の頭に足りない重さとぴたり同じだった。|新来的新兵把金冠放上秤，正好是钟槌所缺的重量。
이걸 녹이면 어떻게 성주님을 알아보죠?|이걸 녹이면 어떻게 주공을 알아보죠?|If we melt it, how will we know our lord?|これを溶かしたら、どうやって主公を見分けるのですか？|熔了它，我们怎么认出主公呢？
내일도 빵 줄 맨 뒤에 서 있는 사람을 찾아라.|내일도 만두 줄 맨 뒤에 서 있는 사람을 찾아라.|Look for the one at the end of the bun line tomorrow too.|明日も饅頭の列の一番後ろに立っている者を探せ。|明天也去找站在馒头队伍最后面的那个人。
종추 주조|당목 쇠머리 주조|Cast the striker|撞木の頭を鋳る|铸造钟槌
첫 울림에 갑옷들이 멈췄다. 두 번째에 낡은 투구들이 별빛처럼 흩어졌다.|첫 울림에 토용들이 멈췄다. 두 번째에 흙 투구들이 별빛처럼 흩어졌다.|At the first toll the clay soldiers stopped. At the second, their helmets scattered like starlight.|一つ目の響きに兵馬俑が止まった。二つ目に土の兜が星の光のように散った。|第一声钟响，陶俑停下脚步。第二声，泥盔如星光般散去。
처음의 광장에 낡은 깃발이 섰다. 성주는 나무 검을 내밀었다.|처음의 장터에 낡은 깃발이 섰다. 제후는 나무 검을 내밀었다.|The old banner stood in the square where it all began. The marquis held out a wooden sword.|始まりの広場に古い旗が立った。諸侯は木剣を差し出した。|最初的集市上立起旧旗。诸侯递出一把木剑。
새로운 혈맹주|새로운 태수|The New Governor|新たな太守|新任太守
혈맹주 취임|태수 취임|Take command|太守に就く|就任太守
잠든 종지기|잠든 종|The Sleeping Bell|眠る鐘|沉睡的钟
왕관을 쓴 첫날, 밀알 일곱 톨이 남았다.|금관을 쓴 첫날, 밀알 일곱 톨이 남았다.|On the first day of the crown, seven grains of wheat remained.|金冠をかぶった初日、麦は七粒残っていた。|戴上金冠的第一天，只剩七粒麦子。
텅 빈 갑옷들이 성을 향해 걸어왔다.|흙으로 빚은 군대가 성을 향해 걸어왔다.|An army of clay marched on the city.|土の軍勢が城へ向かって歩いてきた。|泥塑大军向着城池走来。
성문을 열어라. 모두 광장으로 간다.|성문을 열어라. 모두 광장으로 간다.|Open the gates. Everyone, to the square.|城門を開けよ。皆、広場へ向かう。|打开城门，所有人去广场。
지휘봉 끝이 지도를 지나 신입의 손에 닿았다.|지휘채 끝이 지도를 지나 신병의 손에 닿았다.|The tip of the commander's baton crossed the map and touched the recruit's hand.|采配の先が地図を越え、新兵の手に触れた。|令旗的尖端越过地图，触到新兵的手。
떠났던 이들이 하나씩 돌아와 지휘봉에 자기 몫의 끈을 묶었다.|떠났던 이들이 하나씩 돌아와 지휘채에 자기 몫의 끈을 묶었다.|One by one, those who had left returned and tied their own cord to the baton.|去った者たちが一人ずつ戻り、采配に自分の紐を結んだ。|离去的人陆续归来，在令旗上系上自己的绳结。'''
EXACT={} # 짧은 제목은 따옴표째 같은 것만 바꿔요
for r in ST.split('\n'):
    r=r.split('|')
    if len(r[0])<=9 and r[0][-1] not in '.?!': EXACT[r[0]]=r[1:]
    else: N(*r)
# 무장들의 말 가운데 바탕 세계 말이 들어간 것
for r in '''수염을 세 번 태워 먹은 불의 마법사예요.|수염을 세 번 태워 먹은 화공의 달인이에요.|A master of fire attacks who has burned his beard three times.|ひげを三度焦がした火計の達人です。|把胡子烧掉三次的火攻高手。
성벽째로 구워 주지!|성벽째로 구워 주지!|I'll roast the whole wall!|城壁ごと焼いてやる！|连城墙一起烤了！
새벽마다 종을 치며 모두의 이름을 불러요.|새벽마다 북을 치며 모두의 이름을 불러요.|Beats the drum at dawn and calls everyone by name.|夜明けに太鼓を打ち、皆の名を呼びます。|每天黎明击鼓，呼唤大家的名字。
모두 제 종소리를 따라오세요.|모두 제 북소리를 따라오세요.|Follow the sound of my drum, everyone.|皆さん、私の太鼓についてきてください。|大家跟着我的鼓声走。
추운 곳에서 온 마법사. 뜨거운 차를 좋아해요.|추운 곳에서 온 책사. 뜨거운 차를 좋아해요.|A strategist from the cold north. Loves hot tea.|寒い土地から来た軍師。熱いお茶が好きです。|来自寒冷之地的谋士，喜欢热茶。
얼려 둘 테니 잡아요.|묶어 둘 테니 잡아요.|I'll pin them down. You finish them.|縛っておくから仕留めて。|我来困住他们，你来解决。
뜨거운 놈이네요. 식혀 볼까요.|뜨거운 놈이네요. 식혀 볼까요.|A hot one. Shall we cool it down?|熱い奴ですね。冷ましましょうか。|火气真大，让它冷静冷静吧。
얼음 벽 뒤로요, 어서.|진법 안으로요, 어서.|Into the array, quickly.|陣の中へ、早く。|快进阵里来。
이 칼로 용을 벴지.|이 칼로 이무기를 벴지.|I cut down a river wyrm with this.|この刀で大蛇を斬ったのさ。|我用这把刀斩过大蟒。
촛불을 켜 두고 돌아올 사람 수를 세요.|약탕을 달이며 돌아올 사람 수를 세요.|Brews medicine and counts those yet to return.|薬湯を煎じながら、戻る人の数を数えます。|一边煎药，一边数着归来的人数。
안 돼요, 촛불이 꺼지면 안 돼요!|안 돼요, 쓰러지면 안 돼요!|No, you mustn't fall!|だめです、倒れてはだめ！|不行，你不能倒下！
당신이 온 뒤로 촛불이 모자란 날이 없어요.|당신이 온 뒤로 약탕이 식은 날이 없어요.|Since you came, the medicine has never gone cold.|あなたが来てから、薬湯が冷めた日はありません。|自从你来了，药汤就没凉过。
주문을 자주 틀리지만 가끔 대박이 나요.|병법을 자주 틀리지만 가끔 대박이 나요.|Often gets the stratagem wrong, but now and then it's brilliant.|兵法をよく間違えるけど、たまに大当たりします。|常常用错兵法，偶尔却大获成功。
어, 이 주문 아닌데.|어, 이 계책이 아닌데.|Uh, wrong stratagem.|あれ、この策じゃない。|呃，不是这个计策。
이번엔 맞는 주문이에요!|이번엔 맞는 계책이에요!|This time it's the right stratagem!|今度は正しい策です！|这次是对的计策！
방패 주문이 뭐였지... 이거다!|방어 진법이 뭐였지... 이거다!|What was the defensive formation... this one!|守りの陣は何だっけ…これだ！|防御阵法是哪个来着……是这个！
당신한테 쓴 주문은 한 번도 안 틀렸어요.|당신을 위한 계책은 한 번도 안 틀렸어요.|The plans I made for you never once went wrong.|あなたのための策は一度も間違えていません。|为你定下的计策，从没出过错。
불꽃이라니, 줄 맞춰 피할게요!|화공이라니, 줄 맞춰 피할게요!|Fire attacks! We'll step aside in formation!|火計ですか、列をそろえて避けます！|火攻啊，我们会列队避开！
너희 깃발은 내 눈밭에 꽂아 두마.|너희 깃발은 허도 성문에 꽂아 두마.|Your banner will stand at the gates of Xudu.|お前たちの旗は許都の門に立ててやろう。|你们的旗，我会插在许都城门上。
얼음은 깨져도 다시 언다. 기다려라.|한 번 진 것은 병가의 상사다. 기다려라.|One defeat is the way of war. Wait for me.|一敗は兵家の常。待っておれ。|胜败乃兵家常事，等着吧。
오늘, 눈 위에서 네 이름을 지우겠다.|오늘, 이 들판에서 네 이름을 지우겠다.|Today I erase your name from this field.|今日、この野でお前の名を消す。|今日，我要在这片原野抹去你的名字。
깃발을 녹여 못으로 쓰겠다.|그 깃발, 기주 곳간에 걸레로 쓰겠다.|That banner will be a rag in my Jizhou stores.|その旗、冀州の倉の雑巾にしてくれる。|那面旗，拿去冀州粮仓当抹布吧。
망치를 다시 달군다. 다음은 네 성문이다.|군사를 다시 모은다. 다음은 네 성문이다.|I gather my army again. Your gate is next.|兵を再び集める。次はお前の城門だ。|我会重整兵马，下一个就是你的城门。
두드려라. 먼저 부서지는 쪽이 진다.|북을 울려라. 먼저 물러서는 쪽이 진다.|Sound the drums. First to step back loses.|太鼓を鳴らせ。先に退いた方が負けだ。|擂鼓！先退的一方输。
좋은 깃발이군. 내 나무에 걸어 두지.|좋은 깃발이군. 강동 돛대에 걸어 두지.|A fine banner. I'll fly it from a Jiangdong mast.|良い旗だ。江東の帆柱に掛けておこう。|好旗。挂在江东的桅杆上吧。
네 깃발, 까마귀 둥지로 딱이야.|네 깃발, 코끼리 등에 깔기 딱이야.|Your banner makes a fine saddlecloth for my elephant.|あんたの旗、象の背に敷くのにぴったりね。|你的旗，正好垫在我的大象背上。
달이 뜨면 시작하자. 도망칠 시간은 줄게.|북이 울리면 시작하자. 도망칠 시간은 줄게.|We start at the drum. I'll give you time to run.|太鼓が鳴ったら始めましょう。逃げる時間はあげる。|鼓声一响就开始，给你逃跑的时间。
젊은 혈맹의 깃발이라. 서랍에 넣어 두겠네.|젊은 의군의 깃발이라. 소중히 맡아 두겠네.|The banner of a young host. I shall keep it with care.|若き義軍の旗か。大切に預かろう。|年轻义军的旗帜，我会好好保管。
늙은 맹세는 잊지 않는 법이네.|도원의 맹세는 잊지 않는 법이네.|The oath of the peach garden is never forgotten.|桃園の誓いは忘れぬものだ。|桃园之誓，永不相忘。
이 늙은이가 왕좌를 지키러 왔네.|이 유비가 옥좌를 지키러 왔네.|I, Liu Bei, have come to guard the throne.|この劉備、玉座を守りに参った。|我刘备，前来守护宝座。
전 세계 영주들과 전투력과 이번 주 사냥 점수를 겨뤄요.|전 세계 군주들과 전투력과 이번 주 사냥 점수를 겨뤄요.|Compare your power and this week's hunting score with lords around the world.|世界中の君主と戦力と今週の狩りの点数を競います。|与世界各地的领主比拼战力和本周狩猎分数。
서리송곳니의 군주|위나라의 군주|Lord of Wei|魏の君主|魏国之主
모두 여기 있어요!|모두 여기 있어요!|We're all here!|全員ここにいます！|大家都在这里！'''.split('\n'): N(*r.split('|'))
# 말 하나씩
TERM=[
('붉은 용','여포',[('The Red Dragon','Lü Bu'),('the Red Dragon','Lü Bu'),('The red dragon','Lü Bu'),('the red dragon','Lü Bu'),('Red Dragon','Lü Bu'),('Red dragon','Lü Bu'),('red dragon','Lü Bu')],[('赤竜','呂布'),('赤い竜','呂布')],[('红龙','吕布')]),
('용 토벌','여포 토벌',[('Dragon','Lü Bu'),('dragon','Lü Bu')],[('竜','呂布')],[('巨龙','吕布'),('龙','吕布')]),
('용을','여포를',[('the dragon','Lü Bu'),('The dragon','Lü Bu'),('dragon','Lü Bu')],[('竜','呂布')],[('巨龙','吕布'),('龙','吕布')]),
('새 신입','새 신병',['New recruit','new recruit'],[],[]),
('신입','신병',[],[('新入り','新兵')],[]),
('돌격대장','백부장',[('Vanguard','Captain')],[('突撃隊長','百人隊長')],[('突击队长','百夫长')]),
('부군주','부태수',[('Vice Lord','Vice Governor'),('vice lord','vice governor')],[('副盟主','副太守')],[('副盟主','副太守')]),
('혈맹원','무장',[('clan members','officers'),('clan member','officer'),('Clan members','Officers'),('Clan member','Officer'),('Clanmates','Officers'),('clanmates','officers'),('Clanmate','Officer'),('clanmate','officer'),('Members','Officers'),('members','officers'),('Member','Officer'),('member','officer')],[('血盟員','武将'),('血盟のメンバー','武将'),('メンバー','武将')],[('血盟成员','武将'),('成员','武将'),('盟员','武将')]),
('혈맹주','태수',[('BLOODLORD','Governor'),('Clan Lord','Governor'),('clan lord','governor'),('Bloodlord','Governor'),('Clan Leader','Governor'),('clan leader','governor')],[('血盟主','太守'),('盟主','太守')],[('血盟主','太守'),('盟主','太守')]),
('혈맹','의군',[('Clans','Hosts'),('clans','hosts'),('Clan','Host'),('clan','host')],[('血盟','義軍')],[('血盟','义军')]),
('성주님','주공',[],[('城主様','主公'),('城主さま','主公')],[('城主大人','主公')]),
('성주','제후',[('Castle Lord','Marquis'),('castle lord','marquis'),("Lord's Path","Marquis's Path"),('Lord','Marquis')],[('城主','諸侯')],[('城主','诸侯')]),
('군주님','주공',[],[('君主様','主公')],[('领主大人','主公'),('领主','主公')]),
('영주의 세금','고을 세금',[("Lord's Tax",'County Tax')],[('領主の税','県の税')],[('领主税金','郡县税金')]),
('광전사','관우',[('Berserker','Guan Yu')],[('狂戦士','関羽')],[('狂战士','关羽')]),
('궁수','활병',[],[],[]),('마법사','책사',[('Mage','Strategist'),('mage','strategist')],[('魔術師','軍師'),('魔法使い','軍師')],[('法师','谋士')]),
('암살자','감녕',[('Assassin','Gan Ning')],[('暗殺者','甘寧')],[('刺客','甘宁')]),('사제','의원',[('Priest','Healer')],[('司祭','医師')],[('牧师','医师')]),
('기사','방패병',[('Knight','Shieldbearer'),('knight','shieldbearer')],[('騎士','盾兵')],[('骑士','盾兵')]),
('변신','등용',[('Transformations','Generals'),('Transformation','General'),('transformation','general'),('Transform','Generals'),('transform','switch'),('forms','generals'),('Forms','Generals'),('form','general'),('Form','General')],[('変身','登用')],[('变身','登用')]),
('왕도','낙양',[('the Capital','Luoyang'),('the capital','Luoyang'),('Capital','Luoyang'),('capital','Luoyang')],[('王都','洛陽')],[('王都','洛阳')]),
('왕좌','옥좌',[],[('王座','玉座')],[('王座','宝座')]),('왕관','금관',[('Crown','Golden Crown')],[('王冠','金冠')],[('王冠','金冠')]),('왕실','황실',[('Royal','Imperial'),('royal','imperial')],[('王室','皇室')],[('王室','皇室')]),('왕의 금고','황제의 금고',[],[],[]),
('회복 물약','금창약',[('Health Potions','Wound Salves'),('Health Potion','Wound Salve'),('health potions','wound salves'),('health potion','wound salve')],[('回復薬','金創薬')],[('回复药水','金疮药')]),
('마나 물약','청심환',[('Mana Potions','Clarity Pills'),('Mana Potion','Clarity Pill'),('mana potions','clarity pills'),('mana potion','clarity pill')],[('マナ薬','清心丸')],[('魔力药水','清心丸')]),
('물약','약',[('Potions','Medicine'),('Potion','Medicine'),('potions','medicine'),('potion','medicine')],[('ポーション','薬')],[('药水','药')]),
('마나','기력',[('Mana','Spirit'),('mana','spirit')],[('マナ','気力')],[('魔力','气力'),('法力','气力')]),
('기술책','병법서',[('Skill Books','War Manuals'),('Skill Book','War Manual'),('skill books','war manuals'),('skill book','war manual'),('Books','Manuals'),('books','manuals'),('Book','Manual'),('book','manual')],[('技の書','兵法書'),('技能書','兵法書')],[('技能书','兵法书')]),
('장비 상자','보급 상자',[('Gear Chests','Supply Chests'),('Gear Chest','Supply Chest'),('gear chests','supply chests'),('gear chest','supply chest')],[('装備箱','補給箱')],[('装备箱','补给箱')]),
('강화 주문서','단련 비급',[('Enhance Scrolls','Forging Scrolls'),('Enhance Scroll','Forging Scroll'),('enhance scrolls','forging scrolls'),('enhance scroll','forging scroll'),('Upgrade Scroll','Forging Scroll'),('upgrade scroll','forging scroll')],[('強化書','鍛錬秘伝')],[('强化卷轴','锻造秘笈'),('强化券','锻造秘笈')]),
('주문서','비급',[],[('強化書','鍛錬秘伝'),('巻物','秘伝')],[('强化卷轴','锻造秘笈'),('卷轴','秘笈')]),
('강화','단련',[('Enhancement','Forging'),('enhancement','forging'),('Enhancing','Forging'),('enhancing','forging'),('Enhanced','Forged'),('enhanced','forged'),('Enhance','Forge'),('enhance','forge'),('Upgrading','Forging'),('upgrading','forging'),('Upgrades','Forgings'),('upgrades','forgings'),('Upgraded','Forged'),('upgraded','forged'),('Upgrade','Forge'),('upgrade','forge')],[('強化','鍛錬')],[('强化','锻造')]),
('보호 부적','호신부',[('Guard Charms','Warding Talismans'),('Guard Charm','Warding Talisman'),('guard charms','warding talismans'),('guard charm','warding talisman')],[('守りの護符','護身符')],[('守护符','护身符')]),
('행운 부적','길상부',[('Luck Charms','Fortune Talismans'),('Luck Charm','Fortune Talisman'),('luck charms','fortune talismans'),('luck charm','fortune talisman')],[('幸運の護符','吉祥符')],[('幸运符','吉祥符')]),
('보석','비취',[('Gems','Jade'),('gems','jade'),('Gem','Jade'),('gem','jade')],[('宝石','翡翠')],[('宝石','翡翠')]),
('금화','금전',[],[('金貨','金銭')],[('金币','金钱')]),
('보스','적장',[('Boss','Warlord'),('boss','warlord')],[('ボス','敵将')],[('首领','敌将'),('Boss','敌将')]),
('마물','적병',[('Monsters','Foes'),('monsters','foes'),('Monster','Foe'),('monster','foe')],[('魔物','敵兵'),('モンスター','敵兵')],[('魔物','敌兵'),('怪物','敌兵')]),
('우두머리','적장',[('Bosses','Warlords'),('bosses','warlords'),('Boss','Warlord'),('boss','warlord')],[('ボス','敵将'),('首領','敵将')],[('首领','敌将'),('头目','敌将')]),
('투석기','발석거',[('Catapults','Stone-Throwers'),('catapults','stone-throwers'),('Catapult','Stone-Thrower'),('catapult','stone-thrower')],[('投石機','発石車')],[('投石机','发石车')]),
('사다리','운제',[('Ladders','Cloud Ladders'),('ladders','cloud ladders')],[('はしご','雲梯')],[]),
('망토','전포',[('Cape','Cloak'),('cape','cloak'),('Cloak','Cloak')],[('マント','戦袍')],[('披风','战袍')]),
('반지','옥가락지',[('Ring','Jade Ring')],[('指輪','玉の指輪')],[('戒指','玉戒')]),
('입단','입군',[],[('入団','入軍')],[]),
('라이벌','맞수',[],[('ライバル','好敵手')],[('对手','劲敌')]),
('스킬','무예',[('Skills','Arts'),('Skill','Art')],[('スキル','武芸')],[('技能','武艺')]),
('대장장이','대장장이',[],[],[]),
('재상','동탁',[('The Chancellor','Dong Zhuo'),('the chancellor','Dong Zhuo'),('Chancellor','Dong Zhuo')],[('宰相','董卓')],[('宰相','董卓')]),
('중세 방치형','삼국지 방치형',[],[],[]),('중세','삼국지',[],[],[]),
('마리','명',[],[('#体','#人')],[('#只','#名')]),
]
