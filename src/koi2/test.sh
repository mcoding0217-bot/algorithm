# 정보올림피아드 2차 화면 점검: bash src/koi2/test.sh. 답 검산은 py src/koi2/code_test.py
H=src/jb/test/head.py; n=0; go(){ n=$((n+1)); (echo "$1"; cat src/koi2/test.js) > "$TEMP/ks$n.js"; S="$TEMP" py $H koisecond1 "$TEMP/ks$n.js" 887$n > "$TEMP/kso$n" & }
go 'const WIDE=1200,LANG="cpp",EX=[1,2,3];'; go 'const WIDE=360,LANG="cpp",EX=[4,5];'; wait; go 'const WIDE=360,LANG="py",EX=[1,2];'; go 'const WIDE=1200,LANG="py",EX=[3,4];'; go 'const WIDE=360,LANG="py",EX=[5];'
wait; cat "$TEMP"/kso[1-5]
