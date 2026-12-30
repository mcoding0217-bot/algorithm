# COS Pro 2급 점검: bash src/cospro/test.sh (정답 코드 g++를 먼저, 그다음 화면을 넓은 크기와 휴대폰 크기, 앞뒤 5회씩 나누어 동시에)
py src/cospro/test.py; n=0
for w in 1200 360; do for x in 1,2,3,4,5 6,7,8,9,10; do n=$((n+1)); (echo "const WIDE=$w,EX=[$x];"; cat src/cospro/test.js) > "$TEMP/cs$n.js"; S="$TEMP" py src/jb/test/head.py coscheck1 "$TEMP/cs$n.js" 881$n > "$TEMP/cso$n" & done; done; wait; cat "$TEMP"/cso[1-4]
