# 그믐방울 이야기 50편 (한국어|영어|일본어|중국어 간체). 줄: 제목 / 이야기 / 말1 / 말2 (/ 말3) / 목표
SPK={'T':('흰갓 스승','White-Hat Master','白笠の師匠','白笠师父'),'N':('막내','Rookie','末っ子','小师弟'),'S':('꼬마방패','Little Shield','ちび盾','小盾牌'),'B':('묵은활','Old Bow','古弓','老弓'),'L':('노란초롱','Yellow Lantern','黄灯籠','黄灯笼'),'H':('한설','Hanseol','ハンソル','寒雪'),'R':('붉은인 대감','Lord Red Seal','赤印の大監','红印大监'),'J':('대장장이','Blacksmith','鍛冶屋','铁匠'),'M':('문주','Order Master','門主','门主'),'G':('대문주','Grand Master','大門主','大门主'),'n':('새 막내','New Rookie','新しい末っ子','新来的小师弟'),'F':('피난민','Refugee','避難民','难民'),'W':('구해 낸 제자','Rescued Disciple','救われた弟子','获救的弟子'),'P':('새 지원자','New Applicant','新しい志願者','新来的报名者'),'C':('수장','Chief','首長','首领'),'V':('스승의 목소리','Master\'s Voice','師匠の声','师父的声音')}
CH=[('솟대 아래 모인 사람들','Those Beneath the Sotdae','ソッテの下に集う者たち','立竿之下的人们','그믐밤, 마지막 지원자가 문을 두드렸다.','On a moonless night, the last applicant knocked.','月のない夜、最後の志願者が戸を叩いた。','无月之夜，最后一位报名者敲响了门。'),
('눈꽃 고개의 약속','Promise at Snowflower Pass','雪花峠の約束','雪花岭之约','눈 위의 발자국이 하나 모자랐다.','One set of footprints was missing in the snow.','雪の上の足跡が、ひとつ足りなかった。','雪地上少了一行脚印。'),
('안개 늪의 부름','The Call of Misty Marsh','霧沼の呼び声','雾沼的呼唤','물 밑에서 누군가 이름을 불렀다.','From beneath the water, someone called a name.','水の底で、誰かが名を呼んだ。','水底下，有人在呼唤名字。'),
('새로운 문주','The New Order Master','新しい門主','新任门主','스승의 자리에 낡은 갓 하나만 남았다.','Only an old hat remained in the master\'s seat.','師匠の席には、古い笠だけが残った。','师父的座位上，只剩一顶旧笠。'),
('도성의 그믐','Dark Moon over the Capital','都の晦','都城的晦夜','다섯 문파가 한자리에 모였다.','Five orders gathered in one place.','五つの門派がひとところに集まった。','五大门派齐聚一堂。'),
('텅 빈 곳간','The Empty Storehouse','空っぽの蔵','空空的粮仓','잔칫날, 쌀 일곱 톨이 남았다.','On the day of the feast, seven grains of rice were left.','祝いの日、米は七粒だけ残った。','庆宴之日，只剩七粒米。'),
('물이 기억하는 길','The Road Water Remembers','水が覚えている道','水所记得的路','물이 빠지자 옛길이 드러났다.','As the water fell, an old road appeared.','水が引くと、昔の道が現れた。','水退之后，旧路显现。'),
('잠든 종지기','The Sleeping Bell Keeper','眠れる鐘守','沉睡的守钟人','강바닥 계단은 어둠 속으로 이어졌다.','The riverbed stairs led into darkness.','川底の階段は、闇の中へ続いていた。','河床的石阶通向黑暗。'),
('다섯 솟대의 밤','Night of Five Sotdae','五つのソッテの夜','五竿之夜','백 마리 도깨비불이 성을 향해 왔다.','A hundred goblin fires drifted toward the fortress.','百の鬼火が、城へ向かってきた。','上百团鬼火向城池涌来。'),
('새벽을 여는 사람들','Those Who Open the Dawn','夜明けを開く人々','开启黎明的人们','대문을 열어라. 모두 마당으로 간다.','Open the gate. We all go to the courtyard.','門を開けよ。みな庭へ向かう。','打开大门，大家都去院子。')]
S='''
그믐밤의 모집|Recruiting on a Moonless Night|晦の夜の募集|晦夜招人
새벽방울문이 마지막 제자를 뽑는 밤, 달도 없는 길을 한 사람이 걸어왔다.|On the last night Dawn Bell took disciples, one person came walking the moonless road.|暁鈴門が最後の弟子を取る夜、月のない道を一人が歩いてきた。|晓铃门收最后一名弟子的那晚，有人独自走过无月的小路。
T요괴를 본 적 있느냐?|Have you ever seen a yogoe?|妖怪を見たことはあるか？|你见过妖怪吗？
N무서워서 눈을 감았습니다.|I was scared. I shut my eyes.|怖くて目を閉じました。|我害怕，闭上了眼。
T좋다. 그럼 눈 뜨는 법부터 배우거라.|Good. Then first learn to keep them open.|よし。ならば目を開けることから学べ。|好。那就先学会睁着眼。
솟대 아래 모이기|Gather beneath the sotdae|ソッテの下に集まる|在立竿下集合
=
장터의 첫 도깨비|First Goblin at the Market|市場の最初のトケビ|集市上的第一只独脚鬼
파장 무렵 장터에서 솥뚜껑이 저절로 춤을 추었다. 막내는 칼보다 방패를 먼저 들었다.|At closing time, pot lids began dancing on their own. The rookie raised a shield before a sword.|店じまいの市場で、釜のふたがひとりでに踊り出した。末っ子は刀より先に盾を構えた。|散集时分，锅盖竟自己跳起舞来。小师弟先举起了盾，而不是刀。
S뒤에 아직 한 분 계셔!|Someone is still back there!|後ろにまだ一人いる！|后面还有一个人！
N제가 막을게요. 모셔 오세요!|I'll hold them. Bring her out!|私が防ぎます。お連れして！|我来挡住，快把人带出来！
장꾼 지키기|Protect the merchants|商人を守る|保护商贩
=
검은 솔숲|Black Pine Forest|黒松の森|黑松林
사라진 길잡이가 남긴 것은 소나무에 묶인 오색 끈 한 가닥뿐이었다.|All the missing guide left behind was one five-colored cord tied to a pine.|消えた案内人が残したのは、松に結ばれた五色の紐一本だけだった。|失踪的向导只留下一根系在松树上的五色绳。
B우리 매듭이야. 길을 알려 준 거지.|That's our knot. It marks the way.|うちの結び目だ。道を教えてくれたのさ。|是我们的绳结，在给我们指路。
N다음 매듭까지 초롱을 낮출게요.|I'll keep the lantern low until the next one.|次の結び目まで灯籠を低くします。|到下一个绳结前，我把灯笼压低。
길잡이 찾기|Track the guide|案内人を追う|寻找向导
=
불 꺼진 주막|The Dark Tavern|灯の消えた酒場|熄灯的酒馆
주막 방문은 안에서 잠겨 있었다. 식은 아궁이에 붉은 도장이 찍힌 종이가 타다 남았다.|The tavern was locked from inside. In the cold hearth lay a half-burnt paper with a red seal.|酒場は内側から鍵がかかっていた。冷えたかまどに、赤い印の紙が燃え残っていた。|酒馆从里面反锁着。冷灶里留着一张没烧完的纸，上面盖着红印。
L대궐에서 물러나라고 했을까요?|Did the palace order them to leave?|宮から退けと命じたのでしょうか？|是宫里让他们撤走的吗？
N그럼 왜 도장을 태웠을까요?|Then why burn the seal?|ではなぜ印を燃やしたのでしょう？|那为什么要烧掉印章呢？
붉은 도장 챙기기|Recover the red seal|赤い印を回収する|收好红印
=
씨름하는 도깨비|The Wrestling Goblin|相撲を取るトケビ|爱摔跤的独脚鬼
바위인 줄 알았던 것이 일어나 씨름을 청했다. 막내는 도깨비의 왼다리를 눈여겨보았다.|What looked like a rock stood up and asked to wrestle. The rookie watched its left leg.|岩だと思ったものが立ち上がり、相撲を挑んできた。末っ子はその左足をじっと見た。|原以为是块岩石，它却站起来要比摔跤。小师弟紧盯着它的左腿。
N왼쪽으로 밀겠습니다!|I'm pushing left!|左へ押します！|我往左边推！
B옳지, 도깨비는 왼쪽이 약하지.|That's it. Goblins are weak on the left.|そうだ、トケビは左が弱い。|对，独脚鬼左边弱。
뿔도깨비 이기기|Beat the horned goblin|角トケビに勝つ|战胜角鬼
=
눈꽃 고개|Snowflower Pass|雪花峠|雪花岭
고개를 넘은 발자국보다 돌아온 발자국이 훨씬 적었다.|Far fewer footprints came back over the pass than had gone up.|峠を越えた足跡より、戻った足跡のほうがずっと少なかった。|翻过山岭的脚印很多，回来的却少得多。
T해 지기 전에 내려가도 된다.|You may go down before sunset.|日が暮れる前に下りてもよい。|天黑前下山也行。
N마지막 한 분까지 세고 갈게요.|I'll count until the very last one.|最後の一人まで数えてから行きます。|我要数到最后一个人再走。
고개 넘기|Cross the pass|峠を越える|翻越山岭
=
끊어진 다리|The Broken Bridge|切れた橋|断桥
다리 끝에서 손 하나가 올라왔다. 손목에 흰범골의 푸른 끈이 묶여 있었다.|A hand reached up from the bridge's edge. On its wrist was the blue cord of White Tiger Vale.|橋の端から手が一本伸びた。手首には白虎谷の青い紐があった。|断桥边伸出一只手，手腕上系着白虎谷的蓝绳。
S다른 문파 제자잖아.|That's another order's disciple.|よその門派の弟子だ。|那是别派的弟子啊。
N줄부터 당겨요!|Pull the rope first!|まず綱を引いて！|先拉绳子！
매달린 제자 구하기|Save the hanging disciple|ぶら下がる弟子を救う|救下悬着的弟子
=
눈보라 속의 여우|Fox in the Blizzard|吹雪の中の狐|暴风雪中的狐狸
구해 낸 제자가 입을 떼기도 전에, 아홉 꼬리 그림자가 길을 막았다.|Before the rescued disciple could speak, a nine-tailed shadow blocked the road.|救われた弟子が口を開く前に、九つの尾の影が道をふさいだ。|获救的弟子还没开口，九尾的影子就挡住了去路。
H내 제자를 놓아라.|Release my disciple.|わが弟子を放せ。|放开我的弟子。
N저희가 잡은 게 아니에요. 같이 막아요!|We didn't take him. Fight with us!|捕らえたのではありません。一緒に防ぎましょう！|不是我们抓的，一起挡住它！
구미호 물리치기|Drive off the nine-tailed fox|九尾狐を退ける|击退九尾狐
=
스승의 지팡이|The Master's Staff|師匠の杖|师父的手杖
지팡이 끝이 지도를 지나 막내의 손 앞에서 멈췄다.|The staff slid across the map and stopped before the rookie's hand.|杖の先が地図をすべり、末っ子の手の前で止まった。|手杖划过地图，停在小师弟的手前。
T남의 제자까지 세는 녀석이면 우리 식구도 안 잃겠지.|One who counts even others' disciples won't lose ours.|よその弟子まで数える子なら、うちの者も失うまい。|连别派弟子都数的人，不会丢下自家人。
N모두 돌아올 길부터 그릴게요.|I'll draw the road home first.|みんなが帰る道から描きます。|我先画好大家回来的路。
첫 집합 명령|First rally order|初めての集合命令|第一道集合令
=
눈보라 한설|Hanseol of the Blizzard|吹雪のハンソル|暴雪寒雪
성벽에 새벽방울 솟대가 섰다. 진 쪽의 한설이 붉은 도장이 찍힌 편지를 내밀었다.|The Dawn Bell sotdae rose on the wall. Hanseol, defeated, held out a letter with a red seal.|城壁に暁鈴のソッテが立った。敗れたハンソルは赤い印の手紙を差し出した。|城墙上立起晓铃的立竿。落败的寒雪递来一封盖着红印的信。
H우리도 같은 편지를 받았다. 너희를 늪으로 몰라더군.|We got the same letter. It told us to drive you into the marsh.|我らも同じ手紙を受けた。お前たちを沼へ追えとな。|我们也收到同样的信，要把你们赶进沼泽。
N누가 두 문파를 싸우게 한 걸까요?|Who wanted our orders to fight?|誰が二つの門派を争わせたのでしょう？|是谁让两派相斗？
눈꽃 고개 지키기|Secure Snowflower Pass|雪花峠を守る|守住雪花岭
=
안개 늪|Misty Marsh|霧沼|雾沼
배 밑을 두드리던 소리가 뚝 그쳤다. 물 위로 갓 수십 개가 떠올랐다.|The knocking beneath the boat stopped. Dozens of hats floated up.|船底を叩く音がぴたりとやんだ。水面に笠が何十も浮かんできた。|敲打船底的声音戛然而止，水面浮起几十顶笠帽。
L갓 밑에 아무도 없어요.|There's no one under them.|笠の下に誰もいません。|笠帽下面没有人。
N노를 놓고 방울을 드세요.|Drop the oars. Take up the bells.|櫓を置いて鈴を持って。|放下桨，拿起铃铛。
뗏목 지키기|Defend the raft|いかだを守る|守住木筏
=
물에 잠긴 마을|The Drowned Village|水に沈んだ村|沉没的村庄
종각 안에서 수문 열쇠가 나왔다. 대궐이 수문을 닫던 날, 마을이 통째로 잠겼다.|A floodgate key lay in the bell house. The day the palace shut the gate, the whole village sank.|鐘楼から水門の鍵が見つかった。宮が水門を閉じた日、村は丸ごと沈んだ。|钟楼里找到了水闸钥匙。宫里关闸那天，整个村子都沉了。
B그날 밤 종을 친 사람이 있었지.|Someone rang the bell that night.|あの夜、鐘を鳴らした者がいた。|那一夜，有人敲过钟。
N그 소리를 들으셨어요?|Did you hear it?|その音を聞いたのですか？|您听见了吗？
수문 열쇠 찾기|Find the gate key|水門の鍵を探す|找到水闸钥匙
=
돌아오지 못한 선배들|Seniors Who Never Returned|帰れなかった先輩たち|未归的师兄们
먼저 떠난 선배들의 넋이 길을 막았다. 옷깃마다 낯익은 방울 무늬가 있었다.|The spirits of lost seniors stood in the way, familiar bell marks on every collar.|先に逝った先輩たちの魂が道をふさいだ。襟には見慣れた鈴の紋があった。|先走一步的师兄们的魂魄拦住去路，衣领上都有熟悉的铃纹。
T내가 데리러 오겠다고 약속한 아이들이다.|I promised I'd come back for them.|迎えに来ると約束した子らだ。|我答应过会来接他们。
N어디로 모셔 가면 될까요?|Where should we take them?|どこへお連れすれば？|该把他们送去哪里？
선배들의 넋 달래기|Soothe the lost seniors|先輩たちの魂をなだめる|安抚师兄们的魂魄
=
붉은 도장의 주인|Owner of the Red Seal|赤い印の主|红印的主人
대감이 붉은 도장을 찍을 때마다 넋들이 일어섰다. 수문을 닫은 것도 그 도장이었다.|Each time the lord pressed his red seal, spirits rose. That same seal had shut the floodgate.|大監が赤い印を押すたび、魂が立ち上がった。水門を閉じたのもその印だった。|大监每盖一次红印，亡魂便站起来。关上水闸的也是这枚印。
R넋은 시키는 일을 거스르지 않지.|Spirits never disobey.|魂は命令に逆らわぬ。|魂魄从不违抗命令。
T그래서 마을을 잠기게 했나.|So you drowned a village for that.|それで村を沈めたのか。|所以你就淹了村子。
붉은인 대감 쫓기|Chase Lord Red Seal|赤印の大監を追う|追赶红印大监
=
스승의 마지막 셈|The Master's Last Count|師匠の最後の点呼|师父最后的点数
둑이 갈라졌다. 스승은 지팡이를 돌 틈에 박고 제자들에게 등을 보였다.|The dike split. The master drove his staff between the stones and turned his back to shield them.|堤が割れた。師匠は杖を石のすき間に突き立て、弟子たちに背を向けた。|堤坝裂开。师父把手杖插进石缝，用背影护住弟子们。
T막내야, 몇 명이냐.|Rookie. How many?|末っ子よ、何人だ。|小师弟，几个人？
N한 분이… 아직 안 오셨어요.|One… has not come yet.|お一人…まだ来ていません。|还有一位……没有来。
모두 피하기|Get everyone to safety|全員を避難させる|全员撤离
=
빈 밥그릇|The Empty Bowl|空の茶碗|空饭碗
모닥불이 식었다. 막내는 빈자리 앞에 밥 한 그릇을 더 놓았다.|The campfire went cold. The rookie set one more bowl before the empty seat.|焚き火が消えた。末っ子は空いた席にもう一膳置いた。|篝火熄了。小师弟在空位前多摆了一碗饭。
S다들 떠난대. 넌 어쩔 거야?|Everyone's leaving. What about you?|みんな去るって。お前はどうする？|大家都要走了。你怎么办？
N아침밥은 먹여 보내야죠.|They should at least have breakfast.|朝ごはんは食べさせてから送ります。|至少要让他们吃了早饭再走。
흩어진 식구 모으기|Bring everyone back|散った仲間を集める|找回离散的同伴
=
물려받은 방울|The Inherited Bell|受け継いだ鈴|传承的铃铛
떠났던 이들이 하나씩 돌아와 방울 자루에 저마다의 끈을 묶었다.|One by one they returned, each tying a cord to the bell's handle.|去った者たちが一人ずつ戻り、鈴の柄にそれぞれの紐を結んだ。|离开的人一个个回来，在铃柄上系上各自的绳子。
L풀리지 않게 잡아 주세요.|Hold it so it won't come loose.|ほどけないように持っていてください。|请握紧，别让它松开。
N제가 먼저 놓는 일은 없을 거예요.|I will never be the first to let go.|私から手を放すことはありません。|我绝不会先放手。
문주 되기|Become Order Master|門主になる|成为门主
=
그림자 폐가|Shadow Ruins|影の廃屋|影子废宅
기운 대문 위로 솟대가 섰다. 새벽방울문에 처음으로 돌아갈 집이 생겼다.|A sotdae rose over the leaning gate. At last Dawn Bell had a home to return to.|傾いた門の上にソッテが立った。暁鈴門に初めて帰る家ができた。|歪斜的大门上立起立竿。晓铃门第一次有了可以回去的家。
B현판부터 다실 텐가?|Shall we hang the signboard first?|まず看板をかけるかね？|先挂上匾额吗？
M비 새는 지붕부터 고쳐요.|Let's fix the leaking roof first.|雨漏りの屋根から直しましょう。|先修漏雨的屋顶吧。
폐가를 집으로|Turn the ruins into a home|廃屋を家にする|把废宅变成家
=
붉은 강철이|The Red Gangcheori|赤いカンチョリ|红色强铁
망치 소리에 마당 아래가 꿈틀했다. 강철이의 발목에 대궐 쇠사슬이 박혀 있었다.|At the hammer's sound, the yard stirred. A palace chain was locked to the gangcheori's ankle.|槌の音に庭の下がうごめいた。カンチョリの足首には宮の鎖が食い込んでいた。|锤声一响，院子底下动了起来。强铁的脚踝上锁着宫里的铁链。
S어디를 노려요?|Where do we aim?|どこを狙います？|瞄准哪里？
M발목의 자물쇠요!|The lock on its ankle!|足首の錠です！|脚踝上的锁！
강철이의 사슬 끊기|Break the gangcheori's chain|カンチョリの鎖を断つ|斩断强铁的锁链
=
강철이의 불씨|The Gangcheori's Ember|カンチョリの火種|强铁的火种
풀려난 강철이가 비늘 한 장을 남겼다. 대장장이는 그 불씨를 사인검에 담았다.|Freed, the gangcheori left one scale. The smith sealed its ember in the Four Tiger Sword.|解き放たれたカンチョリは鱗を一枚残した。鍛冶屋はその火種を四寅剣に込めた。|获释的强铁留下一片鳞。铁匠把火种封进了四寅剑。
J무엇이든 딱 한 번은 녹일 수 있소.|It can melt anything, just once.|何でも一度だけ溶かせますぞ。|它能熔化任何东西，但只有一次。
M그 한 번을 아껴 둘게요.|I'll save that one time.|その一度を大切に取っておきます。|这一次，我会好好留着。
불씨 담은 사인검 만들기|Forge the ember sword|火種の四寅剣を作る|锻造火种四寅剑
=
다섯 통의 편지|Five Letters|五通の手紙|五封信
대감은 다섯 문파에 저마다 다른 약속을 했다. 약속의 값은 모두 새벽방울의 솟대였다.|The lord promised each of five orders something different. The price was always Dawn Bell's sotdae.|大監は五つの門派にそれぞれ違う約束をした。代価はどれも暁鈴のソッテだった。|大监对五个门派许下不同的诺言，代价却都是晓铃的立竿。
H저 붉은 도장을 잘 봐라.|Look closely at that red seal.|あの赤い印をよく見ろ。|好好看看那枚红印。
C자네도 저들과 한편인가?|Are you on their side too?|そなたも奴らの味方か？|你也和他们一伙？
포위 뚫기|Break the blockade|包囲を破る|突破包围
=
초롱이 걸린 길|The Lantern Road|灯籠の並ぶ道|挂满灯笼的路
도성으로 오르는 길마다 옛 마을 사람들이 초롱을 걸었다.|Along every road to the capital, villagers hung lanterns.|都へ上る道ごとに、村人たちが灯籠をかけた。|通往都城的每条路上，村民们都挂起了灯笼。
L돌아올 때까지 켜 두겠대요.|They'll keep them lit until we return.|戻るまで灯しておくそうです。|他们说会一直点到我们回来。
M그럼 길 잃을 일은 없겠네요.|Then we won't lose our way.|それなら道に迷いませんね。|那就不会迷路了。
도성으로 들어가기|Enter the capital|都に入る|进入都城
=
세 개의 솟대|Three Sotdae|三つのソッテ|三根立竿
세 마당에 솟대가 모두 서야 궁궐 대문의 결계가 풀린다.|The palace gate's ward opens only when sotdae stand in all three yards.|三つの庭にソッテが立ってはじめて、宮の門の結界が解ける。|三处院落都立起立竿，宫门的结界才会解开。
S어느 솟대로 모여요?|Which one do we rally to?|どのソッテに集まります？|在哪根立竿集合？
M손이 가장 모자란 곳으로요!|Wherever they need hands most!|一番手が足りない所へ！|去最缺人手的地方！
세 마당에 솟대 세우기|Raise three sotdae|三つの庭にソッテを立てる|立起三根立竿
=
무너지는 옥좌|The Falling Throne|崩れる玉座|崩塌的玉座
옥좌 뒤에 커다란 붉은 도장이 있었다. 칼끝이 닿자 대감의 주문이 끊겼다.|Behind the throne stood a giant red seal. When the blade touched it, the lord's spell broke.|玉座の後ろに巨大な赤い印があった。刃が触れると、大監の呪文は途切れた。|玉座后有一枚巨大的红印。剑尖一触，大监的咒语便断了。
R넋들이 또 일어서면 어쩔 셈이냐?|What if the spirits rise again?|魂がまた立ち上がったらどうする？|若魂魄再站起来，你怎么办？
M그땐 먼저 이야기를 들어 줄 거예요.|Then I'll listen to them first.|その時は、まず話を聞きます。|那我会先听他们说话。
붉은 도장 깨기|Break the red seal|赤い印を砕く|击碎红印
=
막내에서 대문주까지|From Rookie to Grand Master|末っ子から大門主へ|从小师弟到大门主
누각 위에 처음으로 그 솟대가 섰다. 새로 온 아이가 칼을 거꾸로 쥐고 기다렸다.|For the first time, the sotdae stood atop the gatehouse. A new child waited, holding a sword upside down.|楼閣の上に初めてあのソッテが立った。新しく来た子が刀を逆さに握って待っていた。|城楼上第一次立起那根立竿。新来的孩子倒握着刀在等候。
G요괴를 본 적 있니?|Have you ever seen a yogoe?|妖怪を見たことはある？|你见过妖怪吗？
n떡은 구울 줄 알아요.|I can toast rice cakes.|お餅なら焼けます。|我会烤年糕。
대문주 되기|Become Grand Master|大門主になる|成为大门主
=
첫 번째 부탁|The First Request|最初の頼みごと|第一个请求
잔치 음식이 마지막 양식이었다. 곳간 구석에 쌀 일곱 톨이 남았다.|The feast had used the last of the food. Seven grains of rice lay in a corner of the storehouse.|祝いの料理が最後の食糧だった。蔵の隅に米が七粒残った。|宴席用尽了最后的粮食。粮仓角落只剩七粒米。
n이걸로는 한 숟갈도 안 돼요.|That's not even one spoonful.|これじゃ一さじにもなりません。|这还不够一勺呢。
G내일부터 나도 같은 줄에 설게.|From tomorrow I'll stand in the same line.|明日から私も同じ列に並ぶよ。|从明天起，我也排同一条队。
대궐 곳간 살피기|Search the palace stores|宮の蔵を調べる|查看宫中粮仓
=
하얀 발자국|White Footprints|白い足跡|白色脚印
눈 녹은 고갯길에 쌀가루가 이어졌다. 빈 수레가 돌아온 길이었다.|Rice flour trailed along the thawed pass, the way the empty carts had come.|雪解けの峠道に米の粉が続いていた。空の荷車が戻った道だった。|融雪的山路上撒着米粉，正是空车回来的路。
B무거운 자루를 어깨에 멨군.|They carried heavy sacks.|重い袋を肩に担いだな。|是扛着重袋子走的。
G걸어서 갈 만한 곳이겠어요.|Then it must be within walking distance.|歩いて行ける所でしょう。|应该是走得到的地方。
쌀가루 따라가기|Follow the rice flour|米の粉をたどる|跟着米粉走
=
굴속의 밥상|Table in the Cave|洞穴の食卓|洞中的饭桌
굴속 도둑들은 굳은 떡을 물에 불려 아이들에게 나눠 주고 있었다.|The thieves in the cave were softening stale rice cakes for children.|洞穴の盗人たちは、固い餅を水でふやかし子どもたちに分けていた。|洞里的盗贼正把硬年糕泡软，分给孩子们。
F대문 앞에서 세 번 쫓겨났어요.|They turned us away at the gate three times.|門前で三度も追い返されました。|我们在大门前被赶走了三次。
G오늘은 제가 앞장설게요.|Today I'll lead the way.|今日は私が先に立ちます。|今天由我来带路。
피난길 열기|Open a safe road|避難路を開く|打开避难之路
=
푸른 끈|The Blue Cord|青い紐|蓝绳
가장 무거운 자루를 진 사내가 손목을 내밀었다. 끊어진 다리에서 잡았던 그 손이었다.|The man with the heaviest sack held out his wrist. It was the hand from the broken bridge.|一番重い袋を背負った男が手首を見せた。切れた橋でつかんだあの手だった。|扛着最重袋子的人伸出手腕，正是断桥边拉住的那只手。
W이번엔 제가 줄을 당길게요.|This time I'll pull the rope.|今度は私が綱を引きます。|这次换我来拉绳子。
G그쪽 마을에도 자루를 보내 줘요.|Send some sacks to your village too.|そちらの村にも袋を送って。|也给你们村送几袋吧。
양식 나르기|Carry the food|食糧を運ぶ|运送粮食
=
대문 아래 밥상|Table beneath the Gate|門の下の食卓|大门下的饭桌
대문을 열고 밥상을 길게 이었다. 새 막내가 첫 떡을 반으로 갈랐다.|They opened the gate and joined tables end to end. The new rookie split the first rice cake.|門を開け、食卓を長くつないだ。新しい末っ子が最初の餅を半分に割った。|打开大门，把饭桌长长地拼起来。新来的小师弟把第一块年糕掰成两半。
n어느 쪽이 대문주님 거예요?|Which half is yours?|どっちが大門主さまの？|哪一半是大门主的？
G작은 쪽. 나는 끄트머리를 좋아해.|The small one. I like the ends.|小さいほう。端っこが好きなんだ。|小的那半。我喜欢边角。
함께 밥 먹기|Share a meal|みんなで食べる|一起吃饭
=
봄 큰물|The Spring Flood|春の大水|春天的大水
밤새 녹은 눈이 밥상을 들어 올렸다. 새벽에는 지붕만 징검다리처럼 이어졌다.|Overnight the thaw lifted the tables. By dawn only roofs remained, like stepping stones.|一晩で解けた雪が食卓を持ち上げた。夜明けには屋根だけが飛び石のように続いた。|一夜融雪漂起了饭桌。黎明时只剩屋顶像踏脚石一样相连。
S우물가에 아이가 있어요!|There's a child by the well!|井戸のそばに子どもが！|井边有个孩子！
G내 허리에 줄을 묶어요!|Tie the rope around my waist!|私の腰に綱を結んで！|把绳子系在我腰上！
마을 사람 구하기|Rescue the villagers|村人を救う|救出村民
=
물금|The Waterline|水の跡|水痕
사당 벽의 오래된 물자국이 지금 물보다 한 뼘 높았다.|The old waterline on the shrine wall was a hand higher than today's flood.|祠の壁の古い水跡は、今の水より一尺ほど高かった。|祠堂墙上的旧水痕比现在的水面高一掌。
L지난번에도 여기서 물이 멈췄대요.|They say it stopped here last time too.|前もここで水が止まったそうです。|听说上次水也停在这里。
G아래에 옛 물길이 있겠네요.|There must be an old channel below.|下に昔の水路があるはず。|下面应该有旧水道。
옛 물길 찾기|Find the old channel|昔の水路を探す|寻找旧水道
=
두 강의 약속|Pact of Two Rivers|二つの川の約束|两河之约
수문을 열면 북쪽 논이 잠긴다. 한설은 지도에 셋째 물길을 그었다.|Opening the gate would drown the northern paddies. Hanseol drew a third channel.|水門を開ければ北の田が沈む。ハンソルは地図に三本目の水路を引いた。|开闸会淹掉北边的稻田。寒雪在地图上画出第三条水道。
H같이 파면 오늘 안에 끝난다.|Dig together and we finish today.|共に掘れば今日中に終わる。|一起挖，今天就能完工。
G첫 삽은 제가 뜰게요.|I'll dig the first spadeful.|最初の一掘りは私が。|第一锹我来。
새 물길 파기|Dig a new channel|新しい水路を掘る|挖新水道
=
녹슨 물레|The Rusted Wheel|錆びた水車|生锈的水车
잠긴 마을의 열쇠가 돌아갔다. 수문은 손가락 하나만큼만 열렸다.|The drowned village's key turned. The gate opened only a finger's width.|沈んだ村の鍵が回った。水門は指一本分しか開かなかった。|沉没村庄的钥匙转动了，水闸却只开了一指宽。
B건너편 쇠사슬이 버티고 있어.|A chain on the far side is holding it.|向こうの鎖が踏ん張っている。|对面的铁链还撑着。
G모두 줄을 꽉 잡아요!|Everyone, hold the rope tight!|みんな綱をしっかり！|大家抓紧绳子！
수문 들어 올리기|Raise the floodgate|水門を上げる|拉起水闸
=
갈라진 강|The Parted River|割れた川|分开的河
사인검이 쇠사슬을 끊었다. 물길이 바뀌자 강바닥에 오래된 계단이 드러났다.|The Four Tiger Sword cut the chain. As the river turned, old stairs appeared on its bed.|四寅剣が鎖を断った。流れが変わると、川底に古い階段が現れた。|四寅剑斩断铁链。水道一改，河床上露出古老的石阶。
H강 밑에 집이 있었나?|There was a house under the river?|川の底に家があったのか？|河底下有房子？
G저 계단에 우리 방울 무늬가 있어요.|Our bell mark is on those stairs.|あの階段に私たちの鈴の紋が。|石阶上有我们的铃纹。
물길 돌리기|Turn the river|流れを変える|改变水道
=
강바닥의 문|Door in the Riverbed|川底の扉|河床之门
계단은 잊힌 종각으로 이어졌다. 바닥에 지팡이를 끌고 간 자국이 있었다.|The stairs led to a forgotten bell house. A staff had been dragged across the floor.|階段は忘れられた鐘楼へ続いていた。床に杖を引きずった跡があった。|石阶通向被遗忘的钟阁。地上有拖着手杖走过的痕迹。
G이 자국, 기억나요.|I remember this mark.|この跡、覚えています。|这个痕迹，我记得。
B나도 그래. 늘 내가 깎아 드렸으니까.|So do I. I always carved it for him.|わしもだ。いつも私が削って差し上げた。|我也记得，那手杖一直是我削的。
옛 종각 들어가기|Enter the old bell house|古い鐘楼に入る|进入旧钟阁
=
일곱 개의 방울|Seven Bells|七つの鈴|七只铃铛
지팡이 곁에 작은 방울 일곱 개가 놓여 있었다. 손잡이마다 제자들의 끈이 남아 있었다.|Beside the staff lay seven small bells, each handle still tied with a disciple's cord.|杖のそばに小さな鈴が七つ。柄には弟子たちの紐が残っていた。|手杖旁放着七只小铃铛，柄上还系着弟子们的绳子。
G여기까지 혼자 오셨군요.|You came this far alone.|ここまでお一人で来られたのですね。|您一个人走到了这里。
L끝까지 길을 남겨 주셨어요.|He left us a path to the very end.|最後まで道を残してくださいました。|他到最后都为我们留着路。
스승의 방울 모으기|Gather the master's bells|師匠の鈴を集める|收好师父的铃铛
=
벽에 그린 약속|Promise on the Wall|壁に描かれた約束|画在墙上的约定
벽 그림 속 강철이는 큰 방울을 지키고 있었다. 그 방울을 빼앗긴 날부터 넋들이 길을 잃었다.|In the mural, a gangcheori guarded a great bell. The day it was stolen, the spirits lost their way.|壁画の中でカンチョリは大きな鈴を守っていた。それが奪われた日から、魂は道に迷った。|壁画中，强铁守护着一只大铃。铃被夺走那天起，魂魄便迷了路。
B그 소리가 집으로 오라는 신호였어.|Its sound meant "come home".|あの音は「家へ帰れ」の合図だった。|那声音是“回家”的信号。
G선배들이 기다리던 소리네요.|The sound our seniors waited for.|先輩たちが待っていた音ですね。|那是师兄们等待的声音。
벽 그림 살피기|Study the mural|壁画を調べる|查看壁画
=
금이 간 그믐방울|The Cracked Moonless Bell|ひび割れた晦の鈴|有裂纹的晦夜铃
노란초롱이 큰 방울에 귀를 댔다. 갈라진 틈으로 이름들이 새어 나왔다.|Yellow Lantern put an ear to the great bell. Names whispered out through the crack.|黄灯籠が大きな鈴に耳を当てた。割れ目から名前が漏れ聞こえた。|黄灯笼把耳朵贴近大铃，名字从裂缝里传出来。
L아직도 저희를 세고 계세요.|He is still counting us.|まだ私たちを数えていらっしゃいます。|他还在数着我们。
G이번엔 우리가 대답할 차례예요.|Now it's our turn to answer.|今度は私たちが答える番です。|这次轮到我们回答了。
금 간 곳 찾기|Find the crack|ひびを探す|找到裂纹
=
마지막 불씨|The Last Ember|最後の火種|最后的火种
대장장이가 사인검을 모루에 올렸다. 강철이의 불씨가 방울의 금을 따라 흘렀다.|The smith laid the sword on the anvil. The ember ran along the bell's crack.|鍛冶屋が四寅剣を金床に置いた。カンチョリの火種が鈴のひびを流れた。|铁匠把四寅剑放上铁砧。强铁的火种顺着铃的裂纹流淌。
J다시는 칼로 못 돌리오.|It can never be a sword again.|二度と剣には戻せませんぞ。|再也变不回剑了。
G처음부터 이 한 번을 위해 아꼈어요.|I saved it for this one time.|最初からこの一度のために取っておいたんです。|我一直就是为这一次留着的。
그믐방울 고치기|Mend the Moonless Bell|晦の鈴を直す|修好晦夜铃
=
도깨비불 행렬|The Goblin-Fire Procession|鬼火の行列|鬼火的队列
방울이 제 모습을 찾자 길 잃은 넋들이 도성으로 몰려왔다. 방울 속에는 소리를 낼 추가 없었다.|As the bell was made whole, lost spirits flocked to the capital. But it had no clapper to ring.|鈴が元の姿に戻ると、迷える魂が都へ押し寄せた。だが鈴には鳴らす舌がなかった。|铃铛恢复原样，迷途的魂魄涌向都城。可铃中没有能发声的铃舌。
S저렇게 많은데 어떻게 막아요?|There are so many. How do we stop them?|あんなに多いのにどう防ぐんです？|那么多，怎么挡得住？
G다치게 하지 말고 시간을 벌어요.|Don't hurt them. Just buy time.|傷つけず、時間を稼いで。|别伤害他们，争取时间就好。
바깥 성 지키기|Hold the outer wall|外の城を守る|守住外城
=
새 막내의 북|The New Rookie's Drum|新しい末っ子の太鼓|新来小师弟的鼓
새 막내가 누각에서 북을 다섯 번 쳤다. 다섯 문파에 보내는 부름이었다.|The new rookie struck the drum five times, a call to the five orders.|新しい末っ子が楼閣で太鼓を五度打った。五つの門派への呼びかけだった。|新来的小师弟在城楼上击鼓五下，呼唤五大门派。
n아무도 안 오면 어떡해요?|What if no one comes?|誰も来なかったら？|要是没人来怎么办？
G한 번 더 쳐. 내가 들을게.|Strike it again. I'll hear it.|もう一度打って。私が聞くよ。|再敲一次，我会听见。
봉화 올리기|Light the beacon|のろしを上げる|点燃烽火
=
다섯 손|Five Hands|五つの手|五只手
한설이 먼저 상 위에 손을 얹었다. 네 개의 손이 뒤따랐다.|Hanseol laid his hand on the table first. Four more followed.|ハンソルがまず卓に手を置いた。四つの手が続いた。|寒雪先把手放在桌上，另外四只手也跟了上来。
H오늘은 누구의 솟대도 뽑지 않는다.|Today no one's sotdae shall fall.|今日は誰のソッテも抜かぬ。|今天，谁的立竿都不拔。
G새벽까지 모두의 길을 지켜 주세요.|Guard everyone's road until dawn.|夜明けまでみんなの道を守ってください。|请守护大家的路直到黎明。
다섯 문파 손잡기|Unite the five orders|五つの門派が手を組む|五派联手
=
마지막 화살|The Last Arrow|最後の矢|最后一箭
묵은활은 마지막 화살을 하늘로 쏘았다. 길을 밝힐 불씨가 소나무 가지에 걸렸다.|Old Bow shot his last arrow into the sky. An ember to light the way caught on a pine bough.|古弓は最後の矢を空へ放った。道を照らす火種が松の枝にかかった。|老弓把最后一支箭射向天空，照路的火种挂在松枝上。
B얘들아, 불빛만 보고 가라.|Children, just follow the light.|みんな、明かりだけを見て行け。|孩子们，只管跟着光走。
L마지막 수레도 지났어요!|The last cart is through!|最後の荷車も通りました！|最后一辆车也过去了！
뒤쪽 지키기|Guard the rear|後ろを守る|守住后方
=
다리 위의 두 솟대|Two Sotdae on the Bridge|橋の上の二つのソッテ|桥上的两根立竿
언젠가 한 사람을 끌어 올렸던 그 다리에서 두 문파가 나란히 버텼다.|On the bridge where they once pulled up one man, two orders stood side by side.|かつて一人を引き上げたあの橋で、二つの門派が並んで踏みとどまった。|在曾经拉起一个人的那座桥上，两个门派并肩坚守。
H이번에도 줄부터 당길까?|Shall we start with the rope again?|今度も綱から引くか？|这次也先拉绳子？
G이번엔 같이 잡아요.|This time, let's hold it together.|今度は一緒に持ちましょう。|这次一起拉。
다리 지키기|Hold the bridge|橋を守る|守住桥
=
궁궐을 비워라|Empty the Palace|宮を空けよ|腾空宫殿
넋들이 담을 넘었다. 대문주는 궁궐의 마지막 문까지 열어 두었다.|The spirits crossed the walls. The grand master opened even the palace's last door.|魂たちが塀を越えた。大門主は宮の最後の扉まで開けておいた。|魂魄越过了宫墙。大门主把宫里最后一道门也打开了。
S옥좌를 내주시는 거예요?|You're giving up the throne?|玉座を明け渡すんですか？|要让出玉座吗？
G지킬 사람들은 마당에 있어요.|The people to protect are in the courtyard.|守るべき人たちは庭にいます。|要守护的人在院子里。
모두 물러나기|Withdraw everyone|全員退く|全员撤出
=
금관의 무게|Weight of the Gold Crown|金冠の重さ|金冠的重量
새 막내가 저울에 금관을 올렸다. 방울추에 모자라던 무게와 꼭 같았다.|The new rookie put the gold crown on the scale. It matched exactly what the clapper lacked.|新しい末っ子が金冠を秤に載せた。鈴の舌に足りない重さとぴったり同じだった。|新来的小师弟把金冠放上秤，正好是铃舌缺少的重量。
n이걸 녹이면 대문주님을 어떻게 알아봐요?|If we melt it, how will we know you?|溶かしたら、どうやって大門主さまを見分けるの？|熔了它，怎么认出大门主呢？
G밥 줄 맨 뒤에 선 사람을 찾으렴.|Look for the one at the end of the meal line.|ごはんの列の一番後ろを探してごらん。|去找排在饭队最后面的人吧。
방울추 만들기|Cast the clapper|鈴の舌を作る|铸造铃舌
=
모두의 수레|Everyone's Cart|みんなの荷車|大家的车
궁궐로 오르던 길을 거꾸로 내려왔다. 골목마다 줄을 잡는 손이 늘었다.|They went back down the road to the palace. At every alley more hands took the rope.|宮へ上った道を逆に下りた。路地ごとに綱を握る手が増えた。|沿着上宫的路往回走，每条巷子都有更多的手来拉绳。
W앞에 몇 명이나 더 필요해요?|How many more do you need up front?|前にあと何人要りますか？|前面还需要几个人？
G뒤에 올 사람 자리만 남겨 줘요.|Just leave room for those behind.|後から来る人の場所だけ空けておいて。|给后面来的人留个位置就好。
마당까지 옮기기|Bring it to the courtyard|庭まで運ぶ|运到院子
=
그믐방울이 울리다|The Moonless Bell Rings|晦の鈴が鳴る|晦夜铃响
첫 울림에 넋들이 멈췄다. 두 번째 울림에 모두 별빛처럼 하늘로 돌아갔다.|At the first ring the spirits stopped. At the second they rose home like starlight.|最初の響きに魂たちが止まった。二度目に、みな星明かりのように空へ帰った。|第一声，魂魄停下脚步。第二声，都如星光般回到天上。
V막내야, 몇 명이냐.|Rookie. How many?|末っ子よ、何人だ。|小师弟，几个人？
G이제 모두 돌아왔어요.|Everyone is home now.|もう、みんな帰りました。|现在，大家都回来了。
그믐방울 울리기|Ring the Moonless Bell|晦の鈴を鳴らす|敲响晦夜铃
=
다시, 그믐밤의 모집|Recruiting Again on a Moonless Night|再び、晦の夜の募集|再一次，晦夜招人
처음 그 마당에 낡은 솟대가 섰다. 대문주는 작은 나무칼을 내밀었다.|The old sotdae stood in the first courtyard. The grand master held out a small wooden sword.|初めのあの庭に古いソッテが立った。大門主は小さな木刀を差し出した。|最初的院子里立着旧立竿。大门主递出一把小木刀。
G요괴를 본 적 있니?|Have you ever seen a yogoe?|妖怪を見たことはある？|你见过妖怪吗？
P무서워서 눈을 감았어요.|I was scared. I shut my eyes.|怖くて目を閉じました。|我害怕，闭上了眼。
G좋아. 그럼 눈 뜨는 법부터 배우자.|Good. Then let's first learn to keep them open.|よし。じゃあ目を開けることから学ぼう。|好。那就先学会睁着眼吧。
새 제자 맞이하기|Welcome a new disciple|新しい弟子を迎える|迎接新弟子
'''
def load():
    out=[]
    for blk in S.strip().split('\n=\n'):
        L=blk.split('\n');q=[x.split('|') for x in L];assert all(len(x)==4 for x in q),blk
        out.append(dict(t=q[0],n=q[1],d=[(x[0][0],[x[0][1:]]+x[1:]) for x in q[2:-1]],g=q[-1]))
    assert len(out)==50,len(out);return out
if __name__=='__main__':print(len(load()))
