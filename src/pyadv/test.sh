# 파이썬(고급) 점검: bash src/pyadv/test.sh [차시...] (빌드한 뒤에, 인터넷이 있어야 한다). 한 번에 4개씩 동시에 연다
export S="${S:-$TEMP}"; printf '%s\n' ${@:-$(seq 1 18)} | xargs -P 4 -I{} py src/jb/test/head.py pyadv{} src/pyadv/test.js 97{}
