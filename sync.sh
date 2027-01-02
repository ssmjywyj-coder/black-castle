#!/bin/bash
# 게임을 앱 안에 담아요: bash sync.sh <게임 폴더>. 시험판 폴더를 주면 앱용 이름으로 되돌려 담아요
set -e; G=${1:-../black-castle}; rm -rf www; mkdir -p www
cp -r "$G"/{index.html,assets,lib,manifest.webmanifest,icon180.png,icon192.png,icon512.png} www/
for f in story.html CREDITS.txt privacy.html terms.html support.html; do if [ -f "$G/$f" ]; then cp "$G/$f" www/; fi; done
sed -i.bak 's/castletest_/castle_/g;s#<title>[^<]*</title>#<title>혈맹주</title>#;s#<meta name="robots"[^>]*>##' www/index.html
if [ -f www/assets/cine.js ]; then sed -i.bak 's/castletest_/castle_/g' www/assets/cine.js; fi
cp node_modules/@capacitor/core/dist/capacitor.js www/capacitor.js; cp native/native.js www/native.js
# Play 게임즈 순위판 번호(비밀값 아님). 비어 있으면 안드로이드에서는 순위 단추가 안 나와요
sed -i.bak "s#__PG_POWER__#${PG_POWER:-}#;s#__PG_WEEKLY__#${PG_WEEKLY:-}#" www/native.js
# 광고: ADS=off(기본) | test(구글 시험용) | real(대표님 광고 번호, AD_UNIT_IOS·AD_UNIT_ANDROID)
ADS=${ADS:-off}; case "$ADS" in off|test) ;; real) for u in "$AD_UNIT_IOS" "$AD_UNIT_ANDROID"; do echo "$u" | grep -qE '^ca-app-pub-[0-9]{16}/[0-9]+$' && ! echo "$u" | grep -q 3940256099942544 || { echo "진짜 광고 번호가 필요해요"; exit 1; }; done ;; *) echo "ADS는 off, test, real 중 하나"; exit 1 ;; esac
sed "s#__ADS__#$ADS#;s#__AD_IOS__#${AD_UNIT_IOS:-}#;s#__AD_ANDROID__#${AD_UNIT_ANDROID:-}#" native/ads.js > www/ads.js
python3 - <<'P'
s=open('www/index.html').read();a='<head>';assert s.count(a)==1 and 'native.js' not in s
open('www/index.html','w').write(s.replace(a,a+'<script src="capacitor.js"></script><script src="native.js"></script><script src="ads.js"></script>'))
P
find www -name '*.bak' -delete; grep -q 'native.js' www/index.html; ! grep -q castletest_ www/index.html; npx cap sync
