# COS Pro 3급 점검: bash src/cospro3/test.sh (정답 코드 g++를 먼저, 그다음 화면을 넓은 크기와 휴대폰 크기, 앞뒤 5회씩 나누어 동시에)
py src/cospro3/test.py; n=0
for w in 1200 360; do for x in 1,2,3,4,5 6,7,8,9,10; do n=$((n+1)); (echo "const WIDE=$w,EX=[$x];"; cat src/cospro3/test.js) > "$TEMP/c3$n.js"; S="$TEMP" py src/jb/test/head.py cos3check1 "$TEMP/c3$n.js" 882$n > "$TEMP/c3o$n" & done; done; wait; cat "$TEMP"/c3o[1-4]
