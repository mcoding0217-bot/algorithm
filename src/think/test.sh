# 컴퓨터 사고력 점검: bash src/think/test.sh (넓은 화면과 휴대폰 크기를 동시에)
for w in 1200 360; do (echo "const WIDE=$w;"; cat src/think/test.js) > "$TEMP/tk$w.js"; S="$TEMP" py src/jb/test/head.py thinkcheck1 "$TEMP/tk$w.js" 87${w:0:2} > "$TEMP/tko$w" & done; wait; cat "$TEMP/tko1200" "$TEMP/tko360"
