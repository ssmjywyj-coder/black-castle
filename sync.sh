#!/bin/bash
# 게임을 앱 안에 담아요: bash sync.sh <게임 폴더>. 시험판 폴더를 주면 앱용 이름으로 되돌려 담아요
set -e; G=${1:-../black-castle}; rm -rf www; mkdir -p www
cp -r "$G"/{index.html,assets,lib,manifest.webmanifest,icon180.png,icon192.png,icon512.png} www/
for f in story.html CREDITS.txt privacy.html terms.html support.html; do if [ -f "$G/$f" ]; then cp "$G/$f" www/; fi; done
sed -i.bak 's/castletest_/castle_/g;s#<title>[^<]*</title>#<title>혈맹주</title>#;s#<meta name="robots"[^>]*>##' www/index.html
if [ -f www/assets/cine.js ]; then sed -i.bak 's/castletest_/castle_/g' www/assets/cine.js; fi
cp node_modules/@capacitor/core/dist/capacitor.js www/capacitor.js; cp native/native.js www/native.js
python3 - <<'P'
s=open('www/index.html').read();a='<head>';assert s.count(a)==1 and 'native.js' not in s
open('www/index.html','w').write(s.replace(a,a+'<script src="capacitor.js"></script><script src="native.js"></script>'))
P
find www -name '*.bak' -delete; grep -q 'native.js' www/index.html; ! grep -q castletest_ www/index.html; npx cap sync
