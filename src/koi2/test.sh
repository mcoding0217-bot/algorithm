# 정보올림피아드 2차 화면 점검: bash src/koi2/test.sh (파이썬은 시간을 재므로 두세 묶음씩만 함께). 답 검산은 py src/koi2/code_test.py
T=$(mktemp -d); H=src/jb/test/head.py; n=0; go(){ n=$((n+1)); (echo "const WIDE=$1,LANG=\"$2\",EX=[$3];"; cat src/koi2/test.js) > "$T/ks$n.js"; S="$T" py $H koisecond1 "$T/ks$n.js" $((47409+n)) > "$T/kso$(printf %x $n)" & }
go 1200 cpp 1,2; go 360 cpp 3,4; go 1200 cpp 5,6; go 360 cpp 7,8; wait; go 1200 cpp 9,10; go 360 py 1; go 1200 py 2; wait
go 360 py 3,4; go 1200 py 5,6; wait; go 360 py 7,8; go 1200 py 9,10; wait; cat "$T"/kso?
