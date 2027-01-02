/* 보상 광고(AdMob). ADS=off 이면 아예 만들지 않음. test는 구글이 공개한 시험용 광고, real은 대표님이 넣은 광고 번호를 씀.
   청소년도 하는 게임이라 맞춤 광고 없이(npa), 12세(Teen) 이하 등급 광고만 요청함. 강제 광고는 없음 */
(()=>{const C=window.Capacitor,M='__ADS__',U={ios:'__AD_IOS__',android:'__AD_ANDROID__'},T={ios:'ca-app-pub-3940256099942544/1712485313',android:'ca-app-pub-3940256099942544/5224354917'};
if(!C||!C.isNativePlatform||!C.isNativePlatform()||M==='off')return;const id=(M==='test'?T:U)[C.getPlatform()];if(!id)return;
const A=C.registerPlugin('AdMob');let rd=null,ld=null;
const load=()=>ld||(ld=(async()=>{await(rd||(rd=A.initialize({initializeForTesting:M==='test',maxAdContentRating:'Teen'})));await A.prepareRewardVideoAd({adId:id,isTesting:M==='test',npa:true})})().catch(e=>{ld=null;throw e}));
// 끝까지 보면 true, 중간에 닫으면 false, 불러오지 못하면 오류
window.BLAD={async show(){if(window.BLAGE&&(await BLAGE.ready).kid)return true;await load();ld=null;let won=false;const hs=[];try{return await new Promise(async(ok,no)=>{hs.push(await A.addListener('onRewardedVideoAdReward',()=>{won=true}));hs.push(await A.addListener('onRewardedVideoAdDismissed',()=>setTimeout(()=>ok(won),250)));hs.push(await A.addListener('onRewardedVideoAdFailedToShow',no));A.showRewardVideoAd().then(()=>{won=true},()=>{})})}finally{hs.forEach(h=>h&&h.remove());load().catch(()=>{})}}}})();
