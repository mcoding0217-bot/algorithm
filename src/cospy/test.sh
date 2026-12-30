# COS Pro 파이썬 점검: bash src/cospy/test.sh [급...] (정답 코드는 test.py, 화면은 넓은 크기와 휴대폰 크기, 앞뒤 5회씩 나누어 동시에 4개까지). 인터넷이 있어야 한다
py src/cospy/test.py & n=0
for g in ${@:-3 2}; do for w in 1200 360; do for x in 1,2,3,4,5 6,7,8,9,10; do n=$((n+1)); (echo "const LV=$g,WIDE=$w,EX=[$x];"; cat src/cospy/test.js) > "$TEMP/cp$g$n.js"; (S="$TEMP" py src/jb/test/head.py cos${g}pycheck1 "$TEMP/cp$g$n.js" 88$g$n > "$TEMP/cpo$g$n"; cat "$TEMP/cpo$g$n") & done; done; wait; done
