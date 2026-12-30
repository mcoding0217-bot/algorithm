# COS Pro 2급 점검: bash src/cospro/test.sh (정답 코드 g++, 넓은 화면, 휴대폰 크기를 동시에)
py src/cospro/test.py > "$TEMP/cso" & for w in 1200 360; do (echo "const WIDE=$w;"; cat src/cospro/test.js) > "$TEMP/cs$w.js"; S="$TEMP" py src/jb/test/head.py coscheck1 "$TEMP/cs$w.js" 88${w:0:2} > "$TEMP/cso$w" & done; wait; cat "$TEMP/cso" "$TEMP/cso1200" "$TEMP/cso360"
