# 틀린 곳·힌트 보기 점검(1차 2교시와 2차): bash src/koi/why.test.sh
H=src/jb/test/head.py; n=0; go(){ n=$((n+1)); (echo "const WIDE=$1,LANG=\"$2\",EX=[$3];"; cat src/koi/why.test.js) > "$TEMP/wh$n.js"; S="$TEMP" py $H koisecond1 "$TEMP/wh$n.js" 878$n > "$TEMP/who$n" & }
l(){ for i in $2; do printf '"%s%s",' $1 $i; done; }
go 360 cpp "$(l koicode '1 2 3 4 5')$(l koisecond '1 2 3 4 5 6 7 8 9 10')"; go 1200 py "$(l koicode '1 2 3 4 5')$(l koisecond '1 2 3')"; go 360 py "$(l koisecond '4 5 6 7 8 9 10')"
wait; cat "$TEMP"/who[1-3]
rm -f "$TEMP"/who[1-9]; go 360 cpp "$(l itcalgo 'e1 e2 e3 m1 m2 m3 h1 h2 h3')"; go 1200 py "$(l itcalgo 'e1 e2 e3 h1 h2 h3')"; wait; cat "$TEMP"/who[45]
