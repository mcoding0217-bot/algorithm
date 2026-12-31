# 정보올림피아드 1차 화면 점검: bash src/koi/test.sh (서로 상관없는 묶음을 동시에). 답 검산은 py src/koi/solve.py, py src/koi/code_test.py
T=$(mktemp -d); H=src/jb/test/head.py; n=0; go(){ n=$((n+1)); (echo "$1"; cat src/koi/$2) > "$T/ko$n.js"; S="$T" py $H $3 "$T/ko$n.js" 4731$n > "$T/koo$n" & }
go 'const WIDE=1200,EX=[1,2,3,4,5];' test.js koifirst1; go 'const WIDE=360,EX=[1,2,3,4,5];' test.js koifirst1
go 'const WIDE=1200,LANG="cpp",EX=[1,2,3,4,5];' testcode.js koicode1; go 'const WIDE=360,LANG="py",EX=[1,2,3];' testcode.js koicode1; go 'const WIDE=1200,LANG="py",EX=[4,5];' testcode.js koicode1
wait; cat "$T"/koo[1-5]
