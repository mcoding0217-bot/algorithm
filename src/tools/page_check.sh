# pg.sh 페이지1,페이지2 ... : 넓은 화면과 휴대폰 크기를 동시에 점검
L=$(echo "$1" | sed "s/,/','/g"); i=0
for w in 1200 360; do i=$((i+1)); (echo "const WIDE=$w;"; sed "s/,P=\[''.*'sortselect'\];/,P=['$L'];/" src/sort/page.js) > "$TEMP/p$2$w.js"; S="$TEMP" py src/jb/test/head.py stack "$TEMP/p$2$w.js" 88$2$i > "$TEMP/o$2$w" & done; wait; cat "$TEMP/o${2}1200" "$TEMP/o${2}360" | tr -d "\n"; echo
