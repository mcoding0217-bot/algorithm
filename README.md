# 명문코딩컴퓨터학원 알고리즘 교실

알고리즘 문제를 그림으로 설명하는 사이트예요.

위쪽 메뉴는 C언어(`c/`), C++언어(`cpp/`), 파이썬(`python/`), 파이게임 제로(`pgzero/`), 자바스크립트(`javascript/`), 자바스크립트 게임(`jsgame/`), 자료구조(`data/`), STL(`stl/`), 알고리즘(`method/`), 대회준비반(`contest/`), 알고리즘경시대회(고급)1(`adv1/`), 알고리즘경시대회(고급)2(`adv2/`), 이산수학(`math/`), 컴퓨터 사고력(`think/`), 정보올림피아드 1차(`koi/`), 정보올림피아드 2차(`koi2/`), 청소년 IT경시대회(`itc/`), COS Pro 3급(`cospro3/`), COS Pro 2급(`cospro/`), COS Pro 3급 파이썬(`cospro3py/`), COS Pro 2급 파이썬(`cospro2py/`), 에이스 퓨처 2급 수업(`aice2class/`), 에이스 퓨처 2급(`aice2/`), SQL(`sql/`), 정보처리기능사 필기(`ip/`), 정보처리기능사 실기(`ipw/`), 대회문제(KOI)(`algo/`, 문제 목록)예요.

- `notepad/` `cnotepad/`: 메모장으로 C++와 C언어를 실행하는 방법(두 쪽의 글이 거의 같으니 함께 고친다)
- `data/`: 자료구조 메뉴. 그 안에 스택(`stack/`), 큐(`queue/`), 트리(`tree/`), 그래프(`graph/`), 우선순위 큐(`pq/`), 연결 리스트(`linked/`), 정렬(`sort/`), 이진 탐색(`bsearch/`), 맵과 셋(`mapset/`), 확인문제(`datacheck1/`~`datacheck4/`)가 있다
  - 스택, 큐, 트리, 그래프: 글은 `src/lessons/<이름>.html`, 프로그램은 `src/ds/<이름>.txt`, 그림 도구는 `src/ds/viz.js`와 `net.js`(트리, 그래프), `more.js`(우선순위 큐부터). 고친 뒤 `py src/ds/test.py`로 점검한다
- `stl/`: STL 메뉴(C++만). `stlvector/`~`stlalgo/` 10개와 `stlcheck1~3/`. 자료구조와 같은 틀이라 글은 `src/lessons/stl*.html`, 프로그램은 `src/ds/*.txt`(묶음은 `load.py`의 `PAGES`). 파이썬 코드는 화면에 안 나오고 점검할 때만 쓴다
- `method/`: 알고리즘 메뉴. `brute/ greedy/ backtrack/ divide/ dp/ prefix/ twoptr/`와 `methodcheck1~3/`. 자료구조와 같은 틀
- `contest/`: 대회준비반 메뉴. `dq/`부터 차례는 `build.py`의 `CONTESTMENU`, 확인문제는 `contestcheck<번호>/`. 자료구조와 같은 틀
- `adv1/` `adv2/`: 알고리즘경시대회(고급) 메뉴(C++만). 단원은 `adv1u1/`~`adv1u15/`, `adv2u1/`~`adv2u4/`, 문제는 `adv1u1p1/`처럼 단원 뒤에 p번호, 모의고사는 `adv2m1~3/`
  - 내용은 교재 원고(클로드/contest-textbook)에서 `py src/adv/export.py`로 꺼낸 `src/adv/vol1.json`, `vol2.json`과 그림 `adv1/img`, `adv2/img`. 문제마다 "사용한 알고리즘, 알아채는 방법, 왜, 적용, 정올 번호"는 `src/adv/notes1.txt`, `notes2.txt`에 직접 쓴다
  - 화면은 `src/adv/load.py`(내용), `page.html`, `adv.css`, `adv.js`. 단원 소개와 미리 보면 좋은 수업은 `load.py`의 `UNITS`. 점검은 `py src/adv/test.py`
- `math/`: 이산수학 메뉴(코드 없음). 차례는 `build.py`의 `MATHMENU`: 수업 18개(`mathpattern/`~`mathflow/`), 확인문제 `mathcheck1~6/`, 모의고사 `mathcheck7/ 9/ 11/`(영재원 1~3), `mathcheck8/ 10/ 12/`(정보올림피아드 1차 1~3). 모의고사에는 80분 타이머(`src/math/timer.html`, `timer.js`)가 저절로 붙는다
  - 글은 `src/lessons/math*.html`, 놀이(`<이름>play`)와 한 걸음씩 풀이(`solve`)는 `src/math/<이름>.js`, 함께 쓰는 그림 도구는 `src/math/math.js`. 풀이의 `chk`는 답을 따로 세어 보는 점검용 함수이고 `src/sort/page.js`가 답과 비교한다
  - 문제는 `src/checks/math*.txt`. `> v:`는 정답을 계산하는 파이썬 식(`py src/tools/check_math.py`로 점검), `> pic:`은 그림. 기출문제를 베끼지 않고 새로 만든다
- 자료구조와 같은 틀인 메뉴를 더 만들 때: `build.py`의 `DSC`, `TOP`, `ABOUT`, `INTROS`, 확인문제 목록과 `src/ds/load.py`의 `PAGES`에 적는다. 점검은 `py src/ds/test.py [수업 이름...]`
- `sortselect/`~`sortintro/`: 정렬 21가지, `sortuse/`: sort 명령어, `sortcheck1/`: 확인문제 30개
  - 정렬마다 글, C++, 파이썬, 그림의 단계가 `src/sort/<이름>.txt` 한 파일에 있다(형식은 `src/sort/load.py`). 그림 도구는 `src/sort/viz.js`, 묶음과 순서는 `build.py`의 `GROUPS`와 `load.py`의 `ORDER`
  - 고친 뒤에는 `py src/sort/test.py`로 점검한다: 두 코드가 바르게 정렬하는지, 그림의 단계가 코드가 실제로 지나간 모습과 같은지 본다. 화면 점검은 `src/sort/page.js`
- `cout/` `cin/` `if/` `for/` `while/` `for2/` `string/` `function/` `recursion/` `struct/` `pointer/`: C++ 문법 배우기 (C++언어 메뉴)
- `type/` `skip/`(C는 `ctype/` `cskip/`), `pyfloat/` `pyskip/` `pytuple/` `pyimport/`: 자료형, continue와 switch, 파이썬 실수·튜플·집합·import
- `check1/`~`check11/`: 확인문제 30개씩 (내용은 `src/checks/`). 이름의 번호는 `build.py`의 `nums`가 메뉴 차례대로 붙여서 주소의 번호와 다를 수 있다
  - 점검: `py src/tools/check_code.py 10 c10 py10 ...`(문제를 진짜로 실행), `py src/tools/check_steps.py 9101 type pyfloat ...`(그림과 실행 결과 견주기), `bash src/tools/shot.sh 1000 2600 type`(화면 사진)
- 첫 화면 검색: `src/find.js`(찾는 방법), `src/find.txt`(이름 말고도 찾게 해 주는 낱말). 수업과 대회문제 목록은 `build.py`의 `findlist`가 메뉴에서 저절로 모은다
- `src/algo_lessons.txt`: 대회문제마다 필요한 수업. 문제 쪽의 "이 문제에 필요한 수업"과 수업 쪽의 "이제 풀 수 있는 대회문제"를 여기에서 만든다. 대회문제를 새로 넣으면 여기에도 한 줄 적는다
- `cprintf/` `cscanf/` `cif/`…`cpointer/`, `ccheck1/`~`ccheck11/`: C언어 배우기 15개와 확인문제 11개 (내용은 `src/lessons/c*.html`, `src/carray*.html`, `src/checks/c*.txt`)
- `pyprint/`~`pyclass/`, `pycheck1/`~`pycheck13/`: 파이썬 배우기 17개, 메모장으로 실행하는 방법(`pynotepad/`), 확인문제 13개 (내용은 `src/lessons/py*.html`, `src/checks/py*.txt`)
- `pzstart/`~`pzstate/`, `pzgame1/`~`pzgame6/`, `pzmake/`, `pzcheck1/`~`pzcheck4/`: 파이게임 제로 명령어 11개, 게임 6개, 나만의 게임, 확인문제 4개
- `pznotepad/`: 메모장으로 파이게임 제로 게임을 실행하는 방법(파이썬 3.12 기준, 3.14부터는 pygame이 설치되지 않음)
  - 설명은 `src/lessons/pz*.html`, 실행되는 코드는 `src/pz/pz*.txt`(게임의 ` #@3`은 3단계부터 나오는 줄), 문제는 `src/checks/pz*.txt`
  - 브라우저 실행기는 `src/pz/engine.py`와 `src/pz/engine.js` → `pgzero/engine.js`. 그림과 소리는 `src/pz/art.py`가 `pgzero/images`, `pgzero/sounds`에 만들어요.
  - 점검(진짜 pgzero 1.2.1이 있어야 해요): `py src/pz/test.py`(실행기와 진짜를 프레임마다 비교), `test_checks.py`(확인문제 답), `test_play.py`(게임 이기기, 지기, 다시 하기), `test_maze.py`(미로)
- `jblog/`~`jbclass/`, `jbcheck1/`~`jbcheck9/`: 자바스크립트 기초 문법 수업 14개, 메모장으로 실행하는 방법(`jbnotepad/`),와 확인문제 9개. 글은 `src/lessons/jb*.html`, 예제와 설명 줄은 `src/jb/jb*.txt`, 문제는 `src/checks/jb1~9.txt`. 점검은 `S=임시폴더 py src/jb/test/head.py jblog src/jb/test/k1.js 8851` (k1 예제, k2 확인문제, k3 카드, k4 화면, k5 오류 안내)
- `jsstart/`~`jsstate/`, `jsgame1/`~`jsgame6/`, `jsmake/`, `jscheck1/`~`jscheck5/`, `jsdict/`: 자바스크립트 게임 명령어 16개, 게임 6개, 나만의 게임, 확인문제 5개, 명령어 사전
  - 설명은 `src/lessons/js*.html`(`<!--k`가 명령어 카드이고, 사전은 카드를 모아 저절로 만들어져요), 실행되는 코드는 `src/js/js*.txt`, 문제는 `src/checks/js*.txt`
  - 게임 도구는 `src/js/core.js`, 실행기는 파이게임 제로와 함께 쓰는 `src/pz/engine.js` → `jsgame/engine.js`. 내려받는 꾸러미는 `jsgame/tool.js`, `jsgame/start.html`
  - 점검: 게임 칸이 있는 페이지에서 `src/js/test.js`를 불러와 `JT.programs()`(예제 모두 실행), `JT.checks()`(확인문제 답), `JT.play(걸음)`(게임 이기기, 지기, 다시 하기), `JT.sweep()`(진짜 단추로 그려 보기)
- `array/`: 1차원 배열 배우기 (C++언어 메뉴)
- `array2/`: 2차원 배열 배우기 (C++언어 메뉴)
- `2725/`: 정올 2725 복불복
- `1664/`: 확률게임 (정올 1664 복불복)
- `1116/`: 정올 1116 최댓값
- `1124/`: 정올 1124 색종이(고)
- `1869/`: 정올 1869 보드게임
- `1694/`: 정올 1694 정사각형 자르기
- `1635/`: 정올 1635 Palindrome
- `1671/`: 정올 1671 색종이(중)
- `1257/`: 정올 1257 전깃줄(중)
- `1075/`: 정올 1075 짐정리
- `1118/`: 정올 1118 비숍2(bishop)
- `1330/`: 정올 1330 점
- `1479/`: 정올 1479 초고속철도
- `1512/`: 정올 1512 격자판
- `1977/`: 정올 1977 계란
- `1219/`: 정올 1219 모자이크
- `1729/`: 정올 1729 모눈종이 자르기
- `1813/`: 정올 1813 양팔저울
- `1662/`: 정올 1662 비숍
- `12498/`: 정올 12498 이웃 (2026 KOI)
- `12499/`: 정올 12499 가위바위보 (2026 KOI)
- `12494/`: 정올 12494 수열 정렬하기 (2026 KOI)
- `12491/`: 정올 12491 친구 (2026 KOI)
- `12492/`: 정올 12492 산책로 (2026 KOI)
- `12493/`: 정올 12493 점프 (2026 KOI)
- `21025/`: 정올 21025 거리두기 (2026 KOI)
- `21026/`: 정올 21026 주사위 탑 쌓기 (2026 KOI)
- `21027/`: 정올 21027 간식 분배 (2026 KOI)
- `21028/`: 정올 21028 게임 (2026 KOI)
- `21029/`: 정올 21029 수열 연산 (2026 KOI)
- `21030/`: 정올 21030 극솟값 제거 (2026 KOI)
- `21031/`: 정올 21031 곡예 (2026 KOI)
- `21032/`: 정올 21032 공장 (2026 KOI)
- `8565/`: 정올 8565 먼 카드 (2025 KOI)
- `8566/`: 정올 8566 허수아비 (2025 KOI)
- `8567/`: 정올 8567 직각이등변삼각형 (2025 KOI)
- `8568/`: 정올 8568 부산 관광 (2025 KOI)
- `8569/`: 정올 8569 건초 더미 (2025 KOI)
- `8570/`: 정올 8570 무궁화 꽃이 피었습니다 (2025 KOI)
- `8571/`: 정올 8571 택배 운송 (2025 KOI)
- `8604/`: 정올 8604 장애물 (2025 KOI)
- `8605/`: 정올 8605 거울 (2025 KOI)
- `8606/`: 정올 8606 통행료 (2025 KOI)
- `8607/`: 정올 8607 상자 보관 (2025 KOI)
- `8608/`: 정올 8608 가방 (2025 KOI)
- `8609/`: 정올 8609 로봇 (2025 KOI)
- `8595/`: 정올 8595 점프 (2025 KOI)
- `8596/`: 정올 8596 새로운 인연 (2025 KOI)
- `8597/`: 정올 8597 수열과 쿼리 (2025 KOI)
- `8598/`: 정올 8598 축제 (2025 KOI)

`src/`를 고친 뒤 `py build.py`를 실행하세요.

## 대회문제의 소스코드
- 문제마다 `src/<번호>.cpp`와 `src/<번호>.py`가 있고, 화면(`src/code.html`)에서 단추로 골라요.
- `.py` 끝의 `#! 이름 :: 뜻` 줄은 "코드 읽기"가 되고, `::`가 없는 `#! ` 줄은 안내 상자가 돼요.

수업 끝의 "문제 풀어 보기"(정올·백준 링크)는 `src/ds/problems.txt`에 적는다. 한 줄에 수업 하나이고 `build.py`가 자료구조·STL·알고리즘·대회준비반 수업 끝에 넣는다. 번호와 제목은 사이트에서 열어 보고 적을 것.

## 복사 막기
- 모든 페이지에 `src/guard.html`이 들어가요(`build.py` 마지막 단계). 입력 칸, 복사 단추, 직접 만든 영상은 그대로 쓸 수 있어요. 글을 직접 선택하게 하려면 그 칸에 `data-copy`를 붙여요.

## 컴퓨터 사고력
- `think/`, `thinkcheck1`~`thinkcheck10`: 모의고사 10회(10문제씩). 문제는 `src/think/<회>.js`, 그림 도구는 `draw.js`, 화면은 `think.html`, `play.js`, `think.css`.
- 모의고사 시간은 `build.py`의 `THINKMIN`(30분). 타이머는 이산수학과 같은 `src/math/timer.*`라서 고치면 두 메뉴를 함께 점검해요(`src/math/timertest.js`).
- 문제마다 `c`에 답을 다시 계산하는 함수가 있어요. 고친 뒤 `py build.py`와 `bash src/think/test.sh`를 실행하면 답과 화면을 점검해요.
- 비버챌린지는 어떤 생각을 묻는지만 참고하고, 이야기와 그림과 숫자는 모두 새로 만들어요. 원래 문제를 옮겨 적지 않아요.

## 정보올림피아드 1차
- `koi/`: 모의고사 5회. `koifirst1`~`koifirst5`는 1교시(20문제, 80분, 200점: 고르거나 쓰기 12, 직접 조작 8), `koicode1`~`koicode5`는 2교시(코딩 3문제, 100분, 400점, 부분문제 점수). 형식은 2026년 응시자 안내사항을 따라요. 메뉴 안내는 `src/koi/about.html`.
- 1교시 문제는 `src/koi/<회>.js`, 조작 문제의 도구는 `widgets.js`, 화면은 `exam.html`, `play.js`. 문제를 고치면 `py src/koi/solve.py`로 답과 가장 좋은 답(`sol.json`)을 다시 계산해요.
- 2교시 문제와 채점 자료는 `src/koi/code.py`, 화면은 `code.html`, `code.js`. 고치면 `py src/koi/code_test.py`로 C++와 파이썬 정답을 실제로 돌려 확인해요. 실행기는 `src/cospro/`의 `engine.js`, `py.js`를 같이 써요.
- 끝낸 뒤의 "틀린 문제만 다시 풀기"는 `end.js`의 `REDO`(1차와 2차만)예요. 다시 푸는 문제 번호는 `RE`에 담고, 총점은 처음 점수 그대로 두어요.
- 그다음 `py build.py`와 `bash src/koi/test.sh`로 화면을 점검해요. 기출문제는 유형과 난이도만 참고하고 모두 새로 만들어요.

## 청소년 IT경시대회
- `itc/`: 부문(알고리즘 `itcalgo`, Python `itcpy`, C언어 `itcc`)과 부(초 `e`, 중 `m`, 고 `h`)마다 모의고사 3회, 모두 27회(예: `itcpym2`). 형식은 제7회 대회를 따르고, 문항마다의 점수는 여기서 정한 것이에요. 메뉴 안내는 `src/itc/about.html`.
- 실제 대회처럼 한 문제를 여러 부에 함께 내요. Python과 C언어는 회마다 64문제(`src/itc/py1.txt`, `c1.txt` 등, 쓰는 법은 `load.py` 맨 위), 알고리즘은 회마다 7문제(`src/itc/code.py`)예요.
- Python·C언어 문제를 고치면 `py src/itc/check.py`로 코드를 실제로 돌려 답(`ans.json`)을 다시 구해요. 알고리즘은 `py src/itc/code_test.py`.
- 화면은 `src/koi/`의 `head.html`, `code.html`, `code.js`, `end.js`를 같이 쓰고, 고르는 화면만 `src/itc/`의 `exam.html`, `play.js`, `itc.css`예요. 그다음 `py build.py`, `bash src/itc/test.sh`로 점검해요.

## 정보올림피아드 2차
- `koi2/`, `koisecond1`~`koisecond10`: 모의고사 10회(코딩 4문제씩, 270분, 문제마다 100점, 부분문제 점수). 문항 수와 시간은 2026년 2차 대회 응시자 안내사항을 따르고, 문제마다 100점은 여기서 정한 것이에요. 메뉴 안내는 `src/koi2/about.html`.
- 문제와 채점 자료는 `src/koi2/code.py`. 화면은 1차 2교시와 같은 `src/koi/`의 `head.html`, `code.html`, `code.js`, `end.js`라서 고치면 두 메뉴를 함께 점검해요.
- 고친 뒤 `py src/koi2/code_test.py`(제약 조건, 느린 풀이와 견주기, C++와 파이썬 정답), `py build.py`, `bash src/koi2/test.sh`를 실행해요. 기출문제는 유형과 난이도만 참고하고 모두 새로 만들어요.

## SQL
- `sql/`: 수업 13개(`sqlwhat`~`sqldcl`, 바로 실행하는 칸과 채점되는 미션), 자유 연습장 `sqlpad`, 필기 대비 `sqlcheck1`·`sqlcheck2`(20문제씩), 실기 대비 `sqlcheck3`·`sqlcheck4`(필답형 20문제, 45분).
- 글은 `src/sql/`, 형식과 실습에 쓰는 표는 `load.py`, 실행과 채점은 `run.js`. 실행기는 브라우저용 SQLite인 sql.js(1.13.0)를 인터넷에서 받아 와요. GRANT·REVOKE, INFORMATION_SCHEMA, TRUNCATE, DESC는 SQLite에 없어서 `run.js`가 흉내 내요. 시험 화면은 `src/ip/`, `src/ipw/` 것을 같이 써요.
- 고친 뒤 `py src/sql/test.py`, `py src/ipw/test.py sql`, `py build.py`, `bash src/sql/test.sh`(인터넷 필요)를 실행해요.

## 정보처리기능사(실기)
- `ipw/`: 2027년부터 바뀐 필답형 모의고사 5회 `ipwcheck1`~`ipwcheck5`(20문제, 5점씩, 90분). 큐넷의 2027.1.1~2029.12.31 실기 출제기준(과목 "기초프로그래밍 실무", 필답형 1시간 30분)을 따랐고, 문제 수와 배점은 출제기준에 없어서 우리가 정했어요.
- 문제는 `src/ipw/<회>.txt`(형식은 `load.py` 맨 위), 화면은 `page.html`, `play.js`(답 견주기는 `norm()`), 메뉴 안내는 `about.html`.
- 고친 뒤 `py src/ipw/test.py`(코드와 SQL을 돌려 다른 답까지 확인), `py build.py`, `bash src/ipw/test.sh`(화면)를 실행해요. test.py가 "손으로 볼 문제"라고 알려 주는 낱말·권한 문제는 직접 읽어 봐요.

## 정보처리기능사(필기)
- `ip/`: 수업 19개(`ipbasic/`~`ipbackup/`, 목록은 build.py의 IPUNITS), 단원 문제 `ipcheck1`~`ipcheck7`(20문제씩), 집중 문제 `ipcheck11`~`ipcheck13`(C·파이썬, 자바, SQL 20문제씩), 모의고사 1~3회 `ipcheck8`~`ipcheck10`, 쉬운 개념 문제로 된 4~8회 `ipcheck14`~`ipcheck18`(60문제, 60분). 2026년부터 시험 이름이 프로그래밍기능사이고, 차례는 큐넷의 2027.1.1~2029.12.31 필기 출제기준 7개 항목을 따라요.
- 수업은 `src/ip/ip*.txt`, 단원 문제는 `q1~q7.txt`, 집중 문제는 `q8~q10.txt`, 모의고사는 `m1~m8.txt`. 쓰는 형식은 `src/ip/load.py` 맨 위. 화면은 `page.html`, `play.js`, `ip.js`, `ip.css`, 메뉴 안내는 `about.html`.
- 기출문제는 유형만 참고하고 모두 새로 만들어요. 고친 뒤 `py build.py`, `py src/ip/test.py`(C, 파이썬, SQL 답을 실제로 돌려 확인), `bash src/ip/test.sh`(화면과 자바스크립트 답)를 실행해요. 자바는 test.py가 같은 뜻의 C#으로 옮겨 돌려요.

## COS Pro 3급(C++)
- `cospro3/`, `cos3check1`~`cos3check10`: 모의고사 10회(10문제씩: 완성형 5, 부분형 5), 50분. 문제는 `src/cospro3/<회>.txt`(형식은 `load.py` 맨 위), 메뉴 안내는 `src/cospro3/about.html`.
- 3급은 `solution` 함수가 아니라 입력을 받아 출력하는 프로그램을 써요. 화면, 실행기, 결과표는 2급의 `src/cospro/` 파일을 같이 써요(`play.js`의 `IO`가 3급이라는 뜻). 이 파일들을 고치면 두 급을 모두 점검해요.
- 고친 뒤 `py build.py`와 `bash src/cospro3/test.sh`로 점검해요.

## COS Pro 3급·2급(파이썬)
- `cospro3py/`와 `cos3pycheck1`~`cos3pycheck10`은 3급(완성형 5, 부분형 5), `cospro2py/`와 `cos2pycheck1`~`cos2pycheck10`은 2급(함수 작성 2, 빈칸 4, 한 줄 고치기 4), 각 50분. 문제는 `src/cospy/3/<회>.txt`, `src/cospy/2/<회>.txt`(형식은 `src/cospy/load.py` 맨 위), 메뉴 안내는 각 폴더의 `about.html`.
- 화면과 결과표는 C++판의 `src/cospro/` 파일을 같이 써요(`play.js`의 `PY`가 파이썬이라는 뜻). 코드는 브라우저의 Pyodide로 돌려요: 워커와 오류 풀이는 `src/cospro/py.js`, 파이썬 쪽은 `src/cospy/run.py`.
- 고친 뒤 `py build.py`와 `bash src/cospy/test.sh`로 점검해요. 화면 파일을 고치면 C++판 점검도 함께 해요.

## 에이스(AICE) 퓨처 2급

모의고사 3회, 24문제. 원본은 클로드/aice-future2/src에서 고치고 `check.py`로 점검한 뒤 src/aice/에 복사해요.

준비 수업(`aice2class/`) 10번의 원본은 클로드/aice-lesson/src예요. 같은 방법으로 점검한 뒤 data.js, ui.js, lesson.css를 src/aicelesson/에 복사해요.

## 코딩 길잡이
- `path/`: 학생 화면, `path/teacher.html`: 선생님 화면, `path/privacy.html`: 개인정보 안내. 원본은 클로드/나의학습길이에요. 그곳에서 고치고 `py build.py`와 시험(tests/)을 한 뒤 html, js, css 파일을 `src/path/`에 복사해요. 모든 쪽의 윗줄은 `src/home.html`, 맨 아래 학원 안내는 `src/foot.html`이에요. 큰 메뉴는 접어 두고(build.py의 fold), 길잡이에 나오는 수업과 확인문제 끝에는 "다 봤어요" 버튼이 있어요(seen, `path/?seen=수업`).
- 회원과 기록은 Supabase의 `lp_` 표에 있어요. 만드는 SQL은 원본 폴더의 `supabase.sql`이에요. 비밀 키는 어디에도 적지 않아요.
- 로그인해야 메뉴와 수업 링크가 열려요(`src/gate.js`, 쿠키 `lp-in`). 주소를 직접 넣으면 수업 쪽은 열려요.

## COS Pro 2급(C++)
- `cospro/`, `coscheck1`~`coscheck10`: 모의고사 10회(10문제씩: 함수 작성 2, 빈칸 4, 한 줄 고치기 4), 50분. 문제는 `src/cospro/<회>.txt`(형식은 `load.py` 맨 위), 화면은 `page.html`, `play.js`, `cos.css`, 결과표와 그림 저장은 `result.js`, 메뉴 안내는 `about.html`.
- 코드 실행과 채점은 브라우저 안에서 해요. `src/cospro/engine.js`는 cpp-editor의 `src/engine.js`를 복사한 것이라, 그쪽 실행기를 고치면 다시 복사해요.
- 기출문제는 유형과 난이도만 참고하고 문제는 새로 만들어요. 고친 뒤 `py build.py`와 `bash src/cospro/test.sh`로 점검해요.

## 파이썬(고급) (`pyadv`)

C++의 기초(1·2권)를 배운 학생의 18차시 수업. C++와 겹치는 것은 빼고 파이썬에서 새로 배울 것만 담는다.

- 수업은 `src/pyadv/<차시>.txt`. 맨 앞 네 줄은 TITLE/NAME(메뉴 이름)/ABOUT/LEAD, 그다음은 `## 종류 제목`으로 나눈다.
  - `card` 쓰는 모양 :: 뜻 :: 예(` ⏎ `는 줄 바꿈) — 결과는 저절로 구한다. 입력이 필요한 예만 네 번째 칸에 결과를 쓴다
  - `cmp` C++ 코드 `===` 파이썬 코드 `===` 설명, `ex` 실행 예제(`> say`, `> in`, `> try`, 일부러 오류를 내면 `> err: 1`), `trap` 제목 :: 설명, `note`·`free`는 HTML
  - `q` 문제 8개와 `m` 미션 1개: `> ask`, `> hint`, `> use`(꼭 쓸 것, ` ;; `로 나눔), `> in`(입력, ` || `로 여러 개). 처음 코드가 있으면 `===` 앞에 쓴다. 뒤는 정답
- 확인문제는 `src/pyadv/check/<번호>.txt`에 짧게 쓰고 `py src/pyadv/fill.py` → `src/checks/pyadv<번호>.txt`(직접 고치지 않는다). 묻는 차시는 build.py의 PYADVCHECK.
- 실행기 `pyadv/py.js`는 COS Pro 파이썬의 py.js + run.py에 연습용 파일을 넣어 주는 `box.py`를 더한 것.
- 점검: `py build.py` 뒤에 `bash src/pyadv/test.sh [차시...]` (정답은 맞고 처음 코드는 틀리는지, 예제가 도는지).
- `STORY:`는 차시 맨 위 아기 뱀 파이의 말, `step`은 코드가 한 겹씩 바뀌는 표. 그림은 `src/pyadv/img/`.
- 예제는 결과를 가려 두고 먼저 맞혀 보게 한다. 문제의 줄 맞추기(정답 줄을 섞음)와 틀린 곳 알려 주기는 `play.js`, 메뉴 첫 화면의 별 모으기·등급은 `course.js`(기록은 그 컴퓨터에만 남음).
- 같은 글로 교재 두 권을 만든다: 저장소 밖 `python-adv-textbook`에서 `bash build.sh [1|2]`. 수업 글을 고치면 교재도 다시 만든다. 교재 파일은 여기에 올리지 않는다.
- 정올·백준 링크는 넣지 않는다.
