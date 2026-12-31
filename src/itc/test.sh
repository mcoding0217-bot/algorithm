# 청소년 IT경시대회 화면 점검: bash src/itc/test.sh [read|algo]. 답 검산은 py src/itc/check.py, py src/itc/code_test.py
H=src/jb/test/head.py; n=0; go(){ n=$((n+1)); (echo "$1"; cat src/itc/$2) > "$TEMP/ic$n.js"; S="$TEMP" py $H itc $TEMP/ic$n.js 892$n > "$TEMP/ico$n" & }; rm -f "$TEMP"/ico[1-9]
r(){ go "const WIDE=$1,EX='$2'.split(' ');" test_read.js; }; a(){ go "const WIDE=$1,LANG='$2',EX='$3'.split(' ');" test_algo.js; }
if [ "$1" != algo ]; then r 1200 "itcpye1 itcpye2 itcpye3 itcpym1"; r 360 "itcpym2 itcpym3 itcpyh1 itcpyh2 itcpyh3"; r 360 "itcce1 itcce2 itcce3 itccm1 itccm2"; r 1200 "itccm3 itcch1 itcch2 itcch3"; wait; fi
if [ "$1" != read ]; then a 1200 cpp "e1 e2 e3"; a 360 cpp "h1 h2 h3"; a 360 cpp "m1 m2 m3"; wait; a 360 py "e1 e3 e2"; a 360 py "h2 h3"; a 1200 py "h1"; wait; fi
cat "$TEMP"/ico[1-9]
