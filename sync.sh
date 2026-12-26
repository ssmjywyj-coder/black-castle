#!/bin/bash
# 게임(main 가지)을 앱 안에 담아요: bash sync.sh <게임 폴더>
set -e; G=${1:-../black-castle}; mkdir -p www; cp -r "$G"/{index.html,story.html,assets,lib,manifest.webmanifest,CREDITS.txt,icon180.png,icon192.png,icon512.png} www/; npx cap sync
