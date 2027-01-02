// 혈맹주 앱 껍데기: 저장 지키기, 알림, 진동, 화면 켜짐. 게임 본체보다 먼저 불러요. 밖으로 보내는 것은 없어요
(()=>{const C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
const P=n=>{try{return C.registerPlugin(n)}catch(e){return null}},App=P('App'),Pref=P('Preferences'),LN=P('LocalNotifications'),Hap=P('Haptics'),KA=P('KeepAwake');P('SplashScreen');P('StatusBar');
const KEY='bl_save_v1',OPT='bl_opt_v1',keys=()=>Object.keys(localStorage).filter(k=>k.startsWith('castle_')),has=()=>keys().some(k=>/^castle_idle_v4/.test(k));
const N=window.BLN={ver:'',noti:false,vib:true,asked:0,t:0,dirty:0,wiping:0,
 async opt(){await Pref.set({key:OPT,value:JSON.stringify({noti:this.noti,vib:this.vib,asked:this.asked})})},
 // 저장: 휴대폰이 웹 저장을 비워도 잃지 않게 앱 저장 칸에 한 벌 더 둬요
 saved(){this.dirty=1;this.rank&&this.rank.tick();if(!this.t)this.t=setTimeout(()=>{this.t=0;this.flush()},8000)},
 async flush(){if(!this.dirty||this.wiping||!has())return;this.dirty=0;const o={};for(const k of keys())o[k]=localStorage.getItem(k);try{await Pref.set({key:KEY,value:JSON.stringify(o)})}catch(e){this.dirty=1}},
 async wipe(){this.wiping=1;clearTimeout(this.t);await Pref.remove({key:KEY});try{await cancel()}catch(e){}},
 async set(k,v){if(k==='noti'&&v){let r={display:'denied'};try{r=await LN.checkPermissions();if(r.display!=='granted')r=await LN.requestPermissions()}catch(e){}v=r.display==='granted';if(!v)say({ko:'휴대폰 설정에서 혈맹주 알림을 켜 주세요',en:'Turn on notifications for BLOODLORD in your phone settings',ja:'端末の設定で通知をオンにしてください',zh:'请在手机设置中开启通知'})}this[k]=!!v;if(k==='noti'){this.asked=1;if(!v)cancel()}if(k==='vib'&&v)this.buzz(1);await this.opt()},
 buzz(n){if(!this.vib||!Hap)return;try{n>1?Hap.notification({type:'SUCCESS'}):Hap.impact({style:'MEDIUM'})}catch(e){}}};
// 나이대: 법으로 필요한 지역에서만 Apple·Google이 알려 주는 값을 켤 때마다 받아요. 저장하거나 밖으로 보내지 않고, 16세 미만이면 광고 없이 보상을 줘요
const AR=P('AgeRange');window.BLAGE={kid:false,ready:(async()=>{let kid=false;try{const r=await Promise.race([AR.requestAgeRange({ageGates:[13,16,18],androidAgeSignalsAccess:'whenMandatory'}),new Promise((_,n)=>setTimeout(()=>n(Error('late')),6e4))]);kid=r.status==='SHARING'&&r.ageUpper!=null&&r.ageUpper<16}catch(e){}window.BLAGE.kid=kid;return{kid}})()};
// 진짜 순위: 아이폰 Game Center, 안드로이드 Play 게임즈. 버튼을 눌러 로그인한 사람만 점수를 보내요
const RK=P('Ranks'),RKB=C.getPlatform()==='ios'?{pw:'bloodlord.power',wk:'bloodlord.weekly'}:{pw:'__PG_POWER__',wk:'__PG_WEEKLY__'};
if(RK&&RKB.pw&&RKB.wk){const wk=()=>Math.floor((Date.now()/864e5+3+9/24)/7);let on=false,at=0,bs=false;
 const week=()=>{const I=window.BLG&&BLG.I;if(!I||typeof I.sc!=='number')return 0;const w=wk();if(!I.gw||I.gw.w!==w)I.gw={w,l:I.sc,p:0};if(I.sc>I.gw.l)I.gw.p+=I.sc-I.gw.l;I.gw.l=I.sc;return Math.floor(I.gw.p)};
 const send=async f=>{const p=week();if(!on||bs||!f&&Date.now()-at<6e4||!window.BLG||!BLG.on)return;bs=true;at=Date.now();try{await RK.submit({board:RKB.pw,score:Math.floor(BLG.pw||0)});if(p>0)await RK.submit({board:RKB.wk,score:p})}catch(e){}bs=false};
 N.rank={tick:()=>{send()},async open(k){try{if(!on)on=(await RK.signIn({ask:true})).ok;if(!on)return false;await Pref.set({key:'bl_rank_v1',value:'1'});await send(1);return(await RK.show({board:RKB[k]})).ok}catch(e){return false}}};
 (async()=>{try{if((await Pref.get({key:'bl_rank_v1'})).value==='1')on=(await RK.signIn({ask:false})).ok}catch(e){}})()}
const L=()=>(window.BLG&&BLG.lang)||'ko',say=o=>alert(o[L()]||o.ko);
// 알림: 낮 12시·저녁 8시 대공성 이틀치, 사냥 보상이 가득 찬 때(밤 9시~아침 8시 사이면 아침 8시 30분으로 미뤄요)
const TX={ko:['왕도 대공성이 열렸어요','혈맹이 깃발 아래 모였어요. 왕좌를 되찾아요!','사냥 보상이 가득 찼어요','상자와 금화를 거두러 오세요'],en:['The Capital siege has begun','Your clan is gathered under the banner. Take the throne!','Hunting rewards are full','Come and collect your boxes and gold'],ja:['王都大攻城が始まりました','血盟が旗の下に集まりました。王座を取り戻そう！','狩りの報酬が満タンです','箱と金貨を受け取りに来てください'],zh:['王都大攻城开始了','血盟已集结在旗下。夺回王座！','狩猎奖励已满','来领取箱子和金币吧']};
const IDS=[1,2,3,4,9].map(id=>({id})),cancel=()=>LN.cancel({notifications:IDS});
async function plan(){const G=window.BLG;if(!G||!G.I||!G.I.tot)return;try{await cancel();if(!N.noti)return;const t=TX[L()]||TX.ko,A=[],now=Date.now();if(G.gsOpen()){let id=G.gsId(now);for(let i=1;i<=4;i++)A.push({id:i,title:t[0],body:t[1],schedule:{at:new Date(G.gsAt(id+i)),allowWhileIdle:false}})}
 const f=new Date(now+G.capH()*36e5),h=f.getHours();if(h>=21||h<8){if(h>=21)f.setDate(f.getDate()+1);f.setHours(8,30,0,0)}A.push({id:9,title:t[2],body:t[3],schedule:{at:f,allowWhileIdle:false}});await LN.schedule({notifications:A.filter(x=>x.schedule.at.getTime()>now+6e4)})}catch(e){}}
// 화면 켜짐: 웹뷰마다 달라서 늘 앱 기능을 써요
if(KA)Object.defineProperty(navigator,'wakeLock',{configurable:true,value:{request:async()=>{await KA.keepAwake();const s={release:async()=>{await KA.allowSleep()},addEventListener(){}};return s}}});
App&&App.addListener('appStateChange',async s=>{if(s.isActive){try{await cancel()}catch(e){}}else{try{window.BLG&&BLG.on&&BLG.save()}catch(e){}N.dirty=1;await N.flush();await plan()}});
(async()=>{try{const o=JSON.parse((await Pref.get({key:OPT})).value||'{}');Object.assign(N,o)}catch(e){}try{const i=await App.getInfo();N.ver=i.version}catch(e){}
 // 웹 저장이 비었는데 앱 저장이 남아 있으면 되살려요 (한 번만)
 if(!has()&&!sessionStorage.bl_r){try{const v=(await Pref.get({key:KEY})).value;if(v){const o=JSON.parse(v);sessionStorage.bl_r='1';for(const k in o)if(k.startsWith('castle_'))localStorage.setItem(k,o[k]);if(has())location.reload()}}catch(e){}}})()})();
