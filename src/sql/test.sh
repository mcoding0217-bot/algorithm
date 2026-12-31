# SQL 화면 점검: bash src/sql/test.sh (sql.js를 받아 와야 해서 인터넷이 필요하다)
S="$TEMP" py src/jb/test/head.py sql src/sql/page.test.js 8797
