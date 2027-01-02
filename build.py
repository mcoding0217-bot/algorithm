"""src/를 고친 뒤 py build.py 로 index.html과 문제별 <번호>/index.html을 다시 만든다."""
import hashlib, html, json, pathlib, re, struct, sys
sys.dont_write_bytecode = True; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "src" / "pz"))
from load import programs
import importlib.util
_s = importlib.util.spec_from_file_location("sortload", pathlib.Path(__file__).resolve().parent / "src" / "sort" / "load.py"); SL = importlib.util.module_from_spec(_s); _s.loader.exec_module(SL)
_s = importlib.util.spec_from_file_location("dsload", pathlib.Path(__file__).resolve().parent / "src" / "ds" / "load.py"); DL = importlib.util.module_from_spec(_s); _s.loader.exec_module(DL)
_s = importlib.util.spec_from_file_location("advload", pathlib.Path(__file__).resolve().parent / "src" / "adv" / "load.py"); AV = importlib.util.module_from_spec(_s); _s.loader.exec_module(AV)
R = pathlib.Path(__file__).resolve().parent; S = R / "src"
esc = lambda s: html.escape(s, quote=False)
rd = lambda f: (S / f).read_text(encoding="utf-8")
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=swap" rel="stylesheet">\n'
# 모든 페이지 위쪽의 메뉴. up은 첫 화면까지의 길, on은 지금 있는 메뉴
TOP = (("path", "코딩 길잡이"), ("c", "C언어"), ("cpp", "C++언어"), ("python", "파이썬"), ("pyadv", "파이썬(고급)"), ("pgzero", "파이게임 제로"), ("javascript", "자바스크립트"), ("jsgame", "자바스크립트 게임"), ("data", "자료구조"), ("stl", "STL"), ("method", "알고리즘"), ("contest", "대회준비반"), ("adv1", AV.NAME[1]), ("adv2", AV.NAME[2]), ("math", "이산수학"), ("think", "컴퓨터 사고력"), ("koi", "정보올림피아드 1차"), ("koi2", "정보올림피아드 2차"), ("itc", "청소년 IT경시대회"), ("cospro3", "COS Pro 3급(C++)"), ("cospro", "COS Pro 2급(C++)"), ("cospro3py", "COS Pro 3급(파이썬)"), ("cospro2py", "COS Pro 2급(파이썬)"), ("aice2class", "에이스 퓨처 2급 수업"), ("aice2", "에이스 퓨처 2급 모의고사"), ("sql", "SQL"), ("ip", "정보처리기능사(필기)"), ("ipw", "정보처리기능사(실기)"), ("algo", "대회문제(KOI)"))
# 확인문제의 번호를 메뉴 차례대로 붙인다. 주소의 번호(check10)는 만든 차례라서 이름의 번호와 다를 수 있다
def nums(M):
    n = 0; out = []
    for k, v in M: n += v == "확인문제"; out.append((k, f"확인문제 {n}" if v == "확인문제" else v))
    return tuple(out)
# C++언어 안의 메뉴. C++ 페이지에서는 위쪽 메뉴 아래에 한 번 더 보여 준다
MENU = nums((("cout", "cout"), ("notepad", "메모장으로 실행"), ("cin", "cin"), ("if", "if"), ("for", "for"), ("while", "while"), ("check1", "확인문제"), ("type", "변수와 자료형"), ("check10", "확인문제"), ("skip", "continue와 switch"), ("check11", "확인문제"),
        ("for2", "다중 for"), ("check2", "확인문제"), ("array", "1차원 배열"), ("check3", "확인문제"), ("array2", "2차원 배열"), ("check4", "확인문제"),
        ("string", "string"), ("check5", "확인문제"), ("function", "함수"), ("check6", "확인문제"), ("recursion", "재귀함수"), ("check7", "확인문제"),
        ("struct", "구조체"), ("check8", "확인문제"), ("pointer", "포인터"), ("check9", "확인문제")))
# 파이썬 안의 메뉴. 주소는 C++와 겹치지 않게 py로 시작한다
PYMENU = nums((("pyprint", "print"), ("pynotepad", "메모장으로 실행"), ("pyinput", "input"), ("pyif", "if"), ("pyfor", "for"), ("pywhile", "while"), ("pycheck1", "확인문제"), ("pyfloat", "실수와 계산"), ("pycheck10", "확인문제"), ("pyskip", "break와 continue"), ("pycheck11", "확인문제"),
          ("pyfor2", "다중 for"), ("pycheck2", "확인문제"), ("pylist", "리스트"), ("pycheck3", "확인문제"), ("pylist2", "2차원 리스트"), ("pycheck4", "확인문제"),
          ("pystring", "문자열"), ("pycheck5", "확인문제"), ("pyfunction", "함수"), ("pycheck6", "확인문제"), ("pyrecursion", "재귀함수"), ("pycheck7", "확인문제"),
          ("pydict", "딕셔너리"), ("pycheck8", "확인문제"), ("pytuple", "튜플과 집합"), ("pycheck12", "확인문제"), ("pyimport", "import와 빠른 입력"), ("pycheck13", "확인문제"), ("pyclass", "클래스"), ("pycheck9", "확인문제")))
# C언어 안의 메뉴. C++와 순서가 같고, 주소는 c로 시작한다
CMENU = tuple(("c" + {"cout": "printf", "cin": "scanf"}.get(k, k), {"cout": "printf", "cin": "scanf", "string": "문자열"}.get(k, n)) for k, n in MENU)
# 파이게임 제로 안의 메뉴. 주소는 pz로 시작한다. 게임 코드는 src/pz/<이름>.txt, 실행기는 src/pz/engine.*
PZMENU = (("pzstart", "게임 창"), ("pznotepad", "메모장으로 실행"), ("pzdraw", "도형 그리기"), ("pzactor", "캐릭터"), ("pzupdate", "움직이기"), ("pzcheck1", "확인문제 1"),
          ("pzkey", "키보드"), ("pzmouse", "마우스"), ("pzhit", "부딪히기"), ("pzcheck2", "확인문제 2"),
          ("pzclock", "시간"), ("pzlist", "여러 개"), ("pzanim", "꾸미기와 소리"), ("pzstate", "시작과 끝"), ("pzcheck3", "확인문제 3"),
          ("pzgame1", "과일 받기"), ("pzgame2", "두더지 잡기"), ("pzgame3", "공룡 점프"), ("pzgame4", "벽돌 깨기"), ("pzgame5", "우주 전투"), ("pzgame6", "미로 탈출"), ("pzcheck4", "확인문제 4"),
          ("pzmake", "나만의 게임"))
# 자바스크립트 게임 안의 메뉴. 주소는 js로 시작한다. 게임 코드는 src/js/<이름>.txt, 게임 도구는 src/js/core.js
JSMENU = (("jsstart", "게임 창"), ("jsvar", "변수"), ("jsif", "if"), ("jsfor", "for와 while"), ("jscheck1", "확인문제 1"),
          ("jsfunc", "함수"), ("jsarray", "배열"), ("jsdraw", "도형 그리기"), ("jscheck2", "확인문제 2"),
          ("jsactor", "캐릭터"), ("jsmove", "움직이기"), ("jskey", "키보드"), ("jsmouse", "마우스"), ("jshit", "부딪히기"), ("jscheck3", "확인문제 3"),
          ("jsclock", "시간"), ("jsmany", "여러 개"), ("jsanim", "꾸미기와 소리"), ("jsstate", "시작과 끝"), ("jscheck4", "확인문제 4"),
          ("jsgame1", "과일 받기"), ("jsgame2", "두더지 잡기"), ("jsgame3", "공룡 점프"), ("jsgame4", "벽돌 깨기"), ("jsgame5", "우주 전투"), ("jsgame6", "미로 탈출"), ("jscheck5", "확인문제 5"),
          ("jsmake", "나만의 게임"), ("jsdict", "명령어 사전"))
# 자바스크립트 기초 문법 안의 메뉴. 파이썬과 순서가 같고, 주소는 jb로 시작한다. 예제는 src/jb/<이름>.txt, 단계 보기와 실행 칸은 src/jb/auto.js, coder.js
JBMENU = (("jblog", "console.log"), ("jbnotepad", "메모장으로 실행"), ("jbvar", "변수"), ("jbprompt", "prompt"), ("jbif", "if"), ("jbfor", "for"), ("jbwhile", "while"), ("jbcheck1", "확인문제 1"),
          ("jbfor2", "다중 for"), ("jbcheck2", "확인문제 2"), ("jbarray", "배열"), ("jbcheck3", "확인문제 3"), ("jbarray2", "2차원 배열"), ("jbcheck4", "확인문제 4"),
          ("jbstring", "문자열"), ("jbcheck5", "확인문제 5"), ("jbfunction", "함수"), ("jbcheck6", "확인문제 6"), ("jbrecursion", "재귀함수"), ("jbcheck7", "확인문제 7"),
          ("jbobject", "객체"), ("jbcheck8", "확인문제 8"), ("jbclass", "클래스"), ("jbcheck9", "확인문제 9"))
# 자료구조 안에 스택, 큐, 트리, 그래프, 정렬이 있다. 정렬이 아닌 것의 프로그램은 src/ds/<이름>.txt. 정렬 안에 정렬 방법들이 있다. 내용은 src/sort/<이름>.txt, 그림 도구는 src/sort/viz.js
SORTS = {k: SL.load(k) for k in SL.ORDER}
DATAMENU = (("stack", "스택"), ("queue", "큐"), ("datacheck1", "확인문제 1"), ("tree", "트리"), ("graph", "그래프"), ("datacheck2", "확인문제 2"), ("pq", "우선순위 큐"), ("linked", "연결 리스트"), ("datacheck3", "확인문제 3"),
            ("sort", "정렬"), ("bsearch", "이진 탐색"), ("mapset", "맵과 셋"), ("datacheck4", "확인문제 4"))
SORTMENU = (*(("sort" + k, s["NAME"]) for k, s in SORTS.items()), ("sortuse", "sort 명령어"), ("sortcheck1", "확인문제"))
# 그림 단계(src/ds)를 쓰는 다른 메뉴들: 주소 -> (메뉴, 이름). 배울 것마다 한 줄 소개는 아래의 ABOUT
STLMENU = (("stlvector", "vector"), ("stlpair", "pair"), ("stliter", "반복자"), ("stlcheck1", "확인문제 1"), ("stlstack", "stack과 queue"), ("stldeque", "deque"), ("stlpq", "priority_queue"), ("stlcheck2", "확인문제 2"),
           ("stlset", "set"), ("stlmap", "map"), ("stlsort", "sort"), ("stlalgo", "algorithm"), ("stlcheck3", "확인문제 3"))
METHODMENU = nums((("bigo", "시간 복잡도"), ("methodcheck4", "확인문제"), ("brute", "완전 탐색"), ("greedy", "그리디"), ("methodcheck1", "확인문제"), ("backtrack", "백트래킹"), ("divide", "분할 정복"), ("methodcheck2", "확인문제"),
              ("dp", "동적 계획법"), ("prefix", "누적 합"), ("twoptr", "투 포인터"), ("methodcheck3", "확인문제"), ("dp2", "동적 계획법 2"), ("methodcheck5", "확인문제")))
CONTESTMENU = nums((("dq", "덱"), ("unionfind", "유니온 파인드"), ("contestcheck1", "확인문제"), ("mst", "최소 신장 트리"), ("contestcheck2", "확인문제"), ("topo", "위상 정렬"), ("contestcheck3", "확인문제"), ("dijkstra", "다익스트라"), ("segtree", "세그먼트 트리"), ("trie", "트라이"), ("contestcheck4", "확인문제"), ("floyd", "플로이드 워셜"), ("bellman", "벨만 포드"),
               ("contestcheck5", "확인문제"), ("flood", "격자 탐색"), ("param", "매개 변수 탐색"), ("mono", "모노톤 스택"),
               ("contestcheck6", "확인문제"), ("number", "소수와 약수"), ("compress", "좌표 압축"), ("sweep", "스위핑"),
               ("contestcheck7", "확인문제"), ("fenwick", "펜윅 트리"), ("lazy", "느린 세그먼트 트리"), ("lca", "최소 공통 조상"),
               ("contestcheck8", "확인문제"), ("bit", "비트 연산"), ("contestcheck11", "확인문제"), ("bitdp", "비트마스크 DP"), ("rangedp", "구간 DP"), ("treedp", "트리 DP"),
               ("contestcheck9", "확인문제"), ("matching", "이분 매칭"), ("contestcheck12", "확인문제"), ("kmp", "KMP"), ("ccw", "기하"),
               ("contestcheck10", "확인문제")))
# 이산수학: 코드 없이 놀이와 한 걸음씩 풀이로 배운다. 놀이와 풀이는 src/math/<이름>.js
MATHMENU = (("mathpattern", "규칙과 수열"), ("mathlogic", "논리와 추리"), ("mathset", "집합"), ("mathcheck1", "확인문제 1"),
            ("mathcount", "경우의 수"), ("mathperm", "순열과 조합"), ("mathpigeon", "비둘기집 원리"), ("mathcheck2", "확인문제 2"),
            ("mathmod", "약수와 나머지"), ("mathbase", "이진수와 진법"), ("mathxor", "XOR"), ("mathcheck3", "확인문제 3"),
            ("mathrec", "점화식"), ("mathprob", "확률"), ("mathcheck4", "확인문제 4"),
            ("mathgraph", "점과 선"), ("mathtree", "트리와 순회"), ("mathpath", "길 찾기"), ("mathcheck5", "확인문제 5"),
            ("mathgame", "게임에서 이기기"), ("mathpuzzle", "생각하는 전략"), ("mathcode", "암호와 약속"), ("mathflow", "명령 따라가기"), ("mathcheck6", "확인문제 6"),
            ("mathcheck7", "영재원 모의고사 1"), ("mathcheck9", "영재원 모의고사 2"), ("mathcheck11", "영재원 모의고사 3"),
            ("mathcheck8", "정보올림피아드 1차 모의고사 1"), ("mathcheck10", "정보올림피아드 1차 모의고사 2"), ("mathcheck12", "정보올림피아드 1차 모의고사 3"))
MATHS = [k for k, _ in MATHMENU if "check" not in k]
# 컴퓨터 사고력: 모의고사 10회. 문제는 src/think/<회>.js, 그림 도구는 draw.js, 화면은 think.html과 play.js
THINKMIN = 30      # 시험 시간(분)
def timer(m):
    return {k: "\n" + rd("math/" + f).replace("MIN", str(m)) if m else "" for k, f in (("TIMER", "timer.html"), ("TIMERJS", "timer.js"))}
THINKMENU = tuple((f"thinkcheck{i}", f"모의고사 {i}회") for i in range(1, 11))
# COS Pro 2급(C++): 모의고사 10회. 문제는 src/cospro/<회>.txt(형식은 load.py), 화면은 page.html과 play.js, 실행기는 engine.js(cpp-editor와 같은 것)
COSMIN = 50        # 시험 시간(분)
COSMENU = tuple((f"coscheck{i}", f"모의고사 {i}회") for i in range(1, 11))
# COS Pro 3급(C++): 문제는 src/cospro3/<회>.txt, 화면과 실행기는 2급과 같이 쓴다
COS3MENU = tuple((f"cos3check{i}", f"모의고사 {i}회") for i in range(1, 11))
# COS Pro 파이썬: 문제는 src/cospy/3/<회>.txt와 src/cospy/2/<회>.txt, 화면은 C++와 같이 쓰고 실행기는 py.js(Pyodide)와 src/cospy/run.py
COS3PYMENU, COS2PYMENU = (tuple((f"cos{g}pycheck{i}", f"모의고사 {i}회") for i in range(1, 11)) for g in (3, 2))
# 정보처리기능사(필기): 수업은 src/ip/ip*.txt, 단원 문제는 q1~q7, 집중 문제는 q8~q10, 모의고사는 m1~m8(형식은 src/ip/load.py). 주소의 번호 8~10은 모의고사 1~3회, 11~13은 집중 문제, 14~18은 모의고사 4~8회(쉬운 개념 문제)
_s = importlib.util.spec_from_file_location("ipload", S / "ip" / "load.py"); IL = importlib.util.module_from_spec(_s); _s.loader.exec_module(IL)
IPUNITS = (("ipbasic", "ipflow", "ipcread", "ipoop", "ipjava"), ("ipnet", "ipdb", "ipkey", "ipds"), ("ipui", "ipweb"), ("ipselect", "ipjoin", "ipsql"), ("iptest", "ipdevops"), ("ipos", "ipenv"), ("ipbackup",))
IPFOCUS = {11: ("집중 문제: C·파이썬", 8, ("ipflow", "ipcread")), 12: ("집중 문제: 자바", 9, ("ipoop", "ipjava")), 13: ("집중 문제: SQL", 10, ("ipselect", "ipjoin", "ipsql"))}
IPMOCK = {8: 1, 9: 2, 10: 3, 14: 4, 15: 5, 16: 6, 17: 7, 18: 8}
IPDATA = {k: IL.lesson(k) for u in IPUNITS for k in u}
IPMENU = sum((tuple((k, IPDATA[k][0]) for k in u) + ((f"ipcheck{i}", f"단원 문제 {i}"),) for i, u in enumerate(IPUNITS, 1)), ()) + tuple((f"ipcheck{i}", x[0]) for i, x in IPFOCUS.items()) + tuple((f"ipcheck{i}", f"모의고사 {n}회") for i, n in IPMOCK.items())
# 정보처리기능사(실기): 답을 직접 쓰는 필답형 모의고사 5회. 문제는 src/ipw/<회>.txt(형식은 src/ipw/load.py)
_s = importlib.util.spec_from_file_location("ipwload", S / "ipw" / "load.py"); IW = importlib.util.module_from_spec(_s); _s.loader.exec_module(IW)
IPWMENU = tuple((f"ipwcheck{i}", f"모의고사 {i}회") for i in range(1, 6))
# SQL: 수업과 바로 실행하는 실습, 정보처리기능사 필기(a1·a2)와 실기(p1·p2) 대비. 형식은 src/sql/load.py, 실행기는 run.js(sql.js)
_s = importlib.util.spec_from_file_location("sqlload", S / "sql" / "load.py"); SL = importlib.util.module_from_spec(_s); _s.loader.exec_module(SL)
SQLDATA = {k: SL.lesson(k) for k in SL.NAMES}
SQLMENU = tuple((k, SQLDATA[k][0]) for k in SL.NAMES) + (("sqlcheck1", "필기 대비 1"), ("sqlcheck2", "필기 대비 2"), ("sqlcheck3", "실기 대비 1"), ("sqlcheck4", "실기 대비 2"))
# 정보올림피아드 1차 모의고사: 1교시(koifirst)는 src/koi/<회>.js와 widgets.js, 2교시(koicode)는 src/koi/code.py
KOIMENU = sum(((((f"koifirst{i}", f"{i}회 1교시"), (f"koicode{i}", f"{i}회 2교시"))) for i in range(1, 6)), ())
# 정보올림피아드 2차 모의고사: 문제는 src/koi2/code.py, 화면은 1차 2교시와 같이 쓴다
# 청소년 IT경시대회 모의고사: 부문(algo, py, c)과 부(e, m, h)마다 3회. 문제는 src/itc/
ITCPART, ITCLV = {"algo": "알고리즘", "py": "Python", "c": "C언어"}, {"e": "초등부", "m": "중등부", "h": "고등부"}
ITCMENU = tuple((f"itc{p}{v}{i}", f"{a} {b} {i}회") for p, a in ITCPART.items() for v, b in ITCLV.items() for i in (1, 2, 3))
KOI2MENU = tuple((f"koisecond{i}", f"모의고사 {i}회") for i in range(1, 11))
# 파이썬(고급): C++를 배운 학생의 18차시 수업. 내용은 src/pyadv/<차시>.txt, 확인문제는 src/pyadv/check/<번호>.txt → py src/pyadv/fill.py → src/checks/pyadv<번호>.txt
_s = importlib.util.spec_from_file_location("pyadvload", S / "pyadv" / "load.py"); PA = importlib.util.module_from_spec(_s); _s.loader.exec_module(PA)
PYADV = {n: PA.load(n) for n in range(1, PA.COUNT + 1)}
PYADVCHECK = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 12), (13, 14), (15,), (16, 17))      # 확인문제마다 묻는 차시
PYADVMENU = sum(((((f"pyadv{n}", f"{n}. {L['NAME']}"),) + tuple((f"pyadvcheck{i}", f"확인문제 {i}") for i, c in enumerate(PYADVCHECK, 1) if c[-1] == n)) for n, L in PYADV.items()), ())
DSC = {"pyadv": (PYADVMENU, "파이썬(고급)"), "koi": (KOIMENU, "정보올림피아드 1차"), "koi2": (KOI2MENU, "정보올림피아드 2차"), "itc": (ITCMENU, "청소년 IT경시대회"), "sql": (SQLMENU, "SQL"), "ip": (IPMENU, "정보처리기능사(필기)"), "ipw": (IPWMENU, "정보처리기능사(실기)"), "stl": (STLMENU, "STL"), "method": (METHODMENU, "알고리즘"), "contest": (CONTESTMENU, "대회준비반"), "adv1": (AV.menu(1), AV.NAME[1]), "adv2": (AV.menu(2), AV.NAME[2]), "math": (MATHMENU, "이산수학"), "think": (THINKMENU, "컴퓨터 사고력"), "cospro3": (COS3MENU, "COS Pro 3급(C++)"), "cospro": (COSMENU, "COS Pro 2급(C++)"), "cospro3py": (COS3PYMENU, "COS Pro 3급(파이썬)"), "cospro2py": (COS2PYMENU, "COS Pro 2급(파이썬)")}
_at = [k for k, _ in DATAMENU].index("sort") + 1      # 정렬 다음에는 정렬 안의 메뉴가 이어진다
COURSE = {**DSC, "data": (DATAMENU[:_at] + SORTMENU + DATAMENU[_at:], "자료구조"), "javascript": (JBMENU, "자바스크립트"), "c": (CMENU, "C언어"), "cpp": (MENU, "C++언어"), "python": (PYMENU, "파이썬"), "pgzero": (PZMENU, "파이게임 제로"), "jsgame": (JSMENU, "자바스크립트 게임")}
def course(name): return next((c for c, (m, _) in COURSE.items() if name in dict(m)), None)
def links(items, up, on):
    return "".join(f'<a href="{up}{k}/"{" class=ck" if "check" in k else ""}{" aria-current=" + chr(34) + "true" + chr(34) if k == on else ""}>{n}</a>' for k, n in items)
def menu(up, on):
    if course(on) == "data":      # 정렬 안에서는 메뉴가 세 줄: 전체, 자료구조, 정렬
        short = [(k, n.replace(" 정렬", "")) for k, n in SORTMENU]
        return (f'<nav class="menu" aria-label="메뉴">{links(TOP, up, "data")}</nav><nav class="menu sub" aria-label="자료구조 메뉴">{links(DATAMENU, up, "sort" if on in dict(SORTMENU) else on)}</nav>'
                + (f'<nav class="menu sub s3" aria-label="정렬 메뉴">{links(short, up, on)}</nav>' if on == "sort" or on in dict(SORTMENU) else ""))
    top = course(on) or on; sub, label = (COURSE[top][0], COURSE[top][1] + " 메뉴") if top != on else (None, "")
    return f'<nav class="menu" aria-label="메뉴">{links(TOP, up, top)}</nav>' + (f'<nav class="menu sub" aria-label="{label}">{links(sub, up, on)}</nav>' if sub else "")
# 대회문제의 소스코드 칸: <번호>.cpp와 <번호>.py를 나란히 넣고 단추로 고른다
# .py 끝의 "#! 이름 :: 뜻" 줄은 코드 읽기, "::"가 없는 "#! " 줄은 안내 상자가 된다
SLOW = (12493, 8597, 12491, 8609, 8607, 21030, 8569, 8571, 12492, 8598, 21028, 21031)   # 가장 큰 데이터에서 파이썬이 1초 넘게 걸리는 문제
def paint(code, mark):
    return re.sub(f"({mark}.*)", r'<span class="c">\1</span>', html.escape(code, quote=False)).rstrip()
def code8(no, notes):
    read, rest = re.fullmatch(r"\s*<h3>코드 읽기</h3>\s*(<ul>.*?</ul>)(.*)", notes, re.S).groups()
    # 수가 넘치는 실수는 C++에서만 생긴다
    rest = re.sub(r"<li>((?:(?!</li>).)*?(?:<code>int</code>|long long|<code>FAR</code>|음수의 나머지).*?)</li>", r'<li class="cpp">\1</li>', rest, flags=re.S)
    code, memo = re.split(r"^(?=#! )", rd(f"{no}.py"), maxsplit=1, flags=re.M)
    memo = [l[3:] for l in memo.strip().split("\n")]
    items = [l.split(" :: ", 1) for l in memo if " :: " in l]; more = [l for l in memo if " :: " not in l]
    if no in SLOW: more.append("가장 큰 데이터에서는 시간이 오래 걸려요. 정올에 낼 때 언어를 <b>PyPy 3</b>로 고르면 같은 코드가 보통 훨씬 빨리 돌아요. 그래도 시간 초과가 나면 C++로 제출해요.")
    py = "<ul>" + "".join(f"<li><code>{esc(k)}</code>: {v}</li>" for k, v in items) + "</ul>" + "".join(f'<div class="note">{l}</div>' for l in more)
    v = {"CPP": paint(rd(f"{no}.cpp"), "//"), "PYCODE": paint(code, "#"), "CPPREAD": read, "PYREAD": py, "REST": rest}
    return re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("code.html")).rstrip()
def make(src, out, no=0, nav=menu("../", "algo")):
    t = rd(src)
    if no: t = re.sub(r"\{\{S8:(.*?):S8\}\}", lambda m: code8(no, m[1]), t, flags=re.S).replace("{{CODEJS}}", rd("code.js").rstrip())
    for k, v in {"FONT": FONT, "CSS": rd("style.css"), "LESSON": rd("lesson.css").rstrip(), "WHEEL": rd("wheel.js"), "MENU": nav, "COUNT": str(rd("algo.html").count("<li><a href="))}.items():
        t = t.replace("{{" + k + "}}", v)
    out.parent.mkdir(exist_ok=True); out.write_text(t, encoding="utf-8", newline="\n")
make("algo.html", R / "algo" / "index.html")
make("index.html", R / "index.html")
make("array.html", R / "array" / "index.html", nav=menu("../", "array"))
make("array2.html", R / "array2" / "index.html", nav=menu("../", "array2"))
make("carray.html", R / "carray" / "index.html", nav=menu("../", "carray"))
make("carray2.html", R / "carray2" / "index.html", nav=menu("../", "carray2"))
make("2725.html", R / "2725" / "index.html", 2725)
make("1664.html", R / "1664" / "index.html", 1664)

# 1116부터는 공통 틀 page.html에 내용을 끼워 넣는다. 내용 파일: 첫 3줄 TITLE/DESC/LEAD, 본문, <!--notes-->, <!--js-->
# 본문의 <!--play 안내--> 자리에는 단계 보기와 내 입력 칸이 들어간다
PLAY = """<div class="two"><div><div class="say" id="say" aria-live="polite"></div><div class="btns"><button class="btn" id="prev">이전</button><button class="btn" id="next">다음</button><button class="btn" id="first">처음부터</button></div></div><div id="map"></div></div>
<h3>내 숫자로 해 보기</h3><p>%s</p><form id="f"><textarea id="t" aria-label="내 입력" spellcheck="false"></textarea><p id="err" class="ccw" role="alert"></p><div class="btns"><button class="btn">이 입력으로 과정 보기</button><button class="btn b" type="button" id="ex">문제 예제로</button></div></form>"""
def page(no):
    head = rd(f"{no}.html").split("\n", 3)
    body, rest = head[3].split("<!--notes-->"); notes, js = rest.split("<!--js-->")
    if "<!--play " in body: js = rd("play.js") + js.lstrip("\n")   # 새 형식 페이지만 도우미를 쓴다
    body = re.sub(r"<!--play (.*?)-->", lambda m: PLAY % m[1], body)
    v = {"NO": str(no), "FONT": FONT, "CSS": rd("style.css"), "BODY": body, "S8": code8(no, notes), "CODEJS": rd("code.js").rstrip(), "JS": js, "MENU": menu("../", "algo")}
    v.update(dict(l.split(": ", 1) for l in head[:3]))
    t = re.sub(r"\{\{([A-Z0-9]+)\}\}", lambda m: v[m[1]], rd("page.html"))
    (R / str(no)).mkdir(exist_ok=True); (R / str(no) / "index.html").write_text(t, encoding="utf-8", newline="\n")
for no in (1116, 1124, 1869, 1694, 1635, 1671, 1257, 1075, 1118, 1330, 1479, 1512, 1977, 1219, 1729, 1813, 1662,
           12498, 12499, 12494, 12491, 12492, 12493, 21025, 21026, 21027, 21028, 21029, 21030, 21031, 21032,
           8565, 8566, 8567, 8568, 8569, 8570, 8571, 8604, 8605, 8606, 8607, 8608, 8609, 8595, 8596, 8597, 8598): page(no)

# 문법 학습 페이지: src/lessons/<이름>.html. 첫 3줄 TITLE/DESC/LEAD, 그림, <!--body-->, 본문(section마다 h2), <!--js-->
NAMES = dict(sum((m for m, _ in DSC.values()), ()) + DATAMENU + SORTMENU + MENU + PYMENU + CMENU + PZMENU + JSMENU + JBMENU)
def nextlink(name):
    M = COURSE[course(name)][0]
    at = [k for k, _ in M].index(name); k, n = (M[at + 1:] or ([("jsgame", "자바스크립트 게임")] if name[:2] == "jb" else TOP[[k for k, _ in TOP].index(course(name)) + 1:] if course(name) in ("data", *DSC) else TOP[-1:]))[0]
    return f'<a class="btn" style="text-decoration:none;display:inline-flex;align-items:center" href="../{k}/">{n}{" 풀러 가기" if k == "algo" else " 풀기" if "check" in k or k[:4] == "koif" or k[:4] in ("koic", "kois") or k[:3] == "itc" or k == "aice2" else " 시작하기" if k == "aice2class" else " 만들러 가기" if k == "jsgame" else " 만들기" if k[:6] in ("pzgame", "jsgame") or k in ("pzmake", "jsmake") else " 보기" if k == "jsdict" else " 배우기"}</a>'
# 명령어 카드: <!--k 다음 줄마다 "쓰는 모양 :: 하는 일 :: 괄호 안(| 로 나눔) :: 예 :: 결과 :: 도구나 js"
# 한 줄로 쓴 예를 여러 줄로 펴 준다. 괄호와 따옴표 안의 쌍반점, 객체의 중괄호는 그대로 둔다
def spread(s):
    out, block, paren, quote, i = "", [], 0, "", 0
    nl = lambda: "\n" + "  " * sum(block)
    while i < len(s):
        c = s[i]
        if quote: quote = "" if c == quote else quote; out += c
        elif c in "\"'`": quote = c; out += c
        elif c == "{":
            b = not paren and bool(re.search(r"(\)|class \w+|else) $", out)) and s[i:i + 3] != "{ }"; block.append(b); out += c
            if b: i += s[i + 1:i + 2] == " "; out += nl()
        elif c == "}":
            b = block.pop(); out = out.rstrip() + nl() + c if b else out + c
            if b and s[i + 1:i + 2] == " " and not s[i + 2:].startswith("else"): i += 1; out += nl()
        elif c == ";" and not paren and s[i + 1:i + 2] == " " and s[i + 2:i + 4] != "//": out += c + nl(); i += 1
        else: paren += (c in "([") - (c in ")]"); out += c
        i += 1
    return re.sub(r"\n +(?=\n)", "", out)
def cards(text, wide=False):
    out = ""
    for l in text.split("\n"):
        use, does, args, ex, res, kind = l.split(" :: ")
        if ": " in args: args = "<ul>" + "".join("<li><b>%s</b> %s</li>" % tuple(a.split(": ", 1)) if ": " in a else f"<li>{a}</li>" for a in args.split(" | ")) + "</ul>"
        else: args = f"<p>{args}</p>"
        tag = '<span class="kd b">게임 도구</span>' if kind == "도구" else '<span class="kd a">자바스크립트</span>'
        if wide: ex = spread(ex)
        else: ex = re.sub(r" \{ (.*) \}$", r" {\n  \1\n}", ex) if re.match(r"(function|if|for|while|else)\b", ex) and re.search(r"\{ \S.* \}$", ex) else ex
        out += f'<div class="cmd"><h3><code>{esc(use)}</code>{tag}</h3><p>{does}</p><dl><dt>괄호 안</dt><dd>{args}</dd><dt>예</dt><dd><pre>{esc(ex)}</pre></dd><dt>결과</dt><dd>{res}</dd></dl></div>'
    return f'<div class="cmds">{out}</div>'
# 자바스크립트 기초의 예제: "=== 이름" 아래에 "> inp/ask/check/rows/tab" 줄과 코드(설명 줄이 섞여 있음), "=== run"은 직접 실행하는 칸
JBTAB = ("ask:'첫 줄에 행과 열의 수(1부터 4까지), 다음 줄부터 -99부터 99까지의 정수를 표 모양으로',rows:t=>['2',...Array(+t[0]).fill(t[1])].join(),"
         "check:t=>t.length>2&&/^[1-4]$/.test(t[0])&&/^[1-4]$/.test(t[1])&&t.length===2+t[0]*t[1]&&t.every(v=>/^-?\\d{1,2}$/.test(v))?'':'첫 줄에 행과 열의 수(1부터 4까지)를 쓰고, 그 크기에 맞게 -99부터 99까지의 정수를 써 주세요.'")
def jbprogs(name):
    dump = lambda s: json.dumps(s, ensure_ascii=False).replace("</", "<\\/"); progs = []; run = ""
    for part in re.split(r"^=== ", rd(f"jb/{name}.txt"), flags=re.M)[1:]:
        title, body = part.rstrip().split("\n", 1); ls = body.split("\n"); o = []; tries = []
        while ls[0].startswith("> "):
            k, _, x = ls.pop(0)[2:].partition(": ")
            if k == "try": tries.append(x)
            elif k == "tab": o.append(JBTAB)
            else: o.append(f"{'inp' if k == 'in' else k}:" + (x if k in ("check", "rows") else dump(x.replace("\\n", "\n"))))
        src = "\n".join(ls)
        if title == "run": run = "coder('r1',{" + ",".join([*o, "code:" + dump(src), "try:" + dump(tries)]) + "});\n"
        else: progs.append("{" + ",".join(["name:" + dump(title), *(["fn:true"] if re.search(r"^(function|class) ", src, re.M) else []), *o, "src:" + dump(src)]) + "}")
    if not progs: return run
    return "tracer('t1',[\n" + ",\n".join(progs) + "].map(auto));\n" + run
def sortlesson(k):
    """정렬 한 가지의 글을 lesson 틀에 맞는 모양으로 만든다"""
    s = SORTS[k]; row = lambda l: "".join('<span style="flex:0 0 10px"></span>' if c == "|" else f'<div{" class=now" if c[0] == "*" else " class=has" if c[0] == "+" else ""}><b>{c.lstrip("*+")}</b></div>' for c in l.split())
    hero = "".join(f'<div class="hr"><p>{a}</p><div class="bx">{row(b)}</div></div>' for a, b in (l.split(" :: ") for l in s["hero"].split("\n")))
    two = lambda a, b: f'<span class="onlycpp"><code>{esc(a)}</code></span><span class="onlypy"><code>{esc(b)}</code></span>'
    read = "".join(f"<tr><td class=l>{two(a, b)}</td><td class=l>{c}</td></tr>" for a, b, c in (l.split(" :: ") for l in s["read"].split("\n")))
    fact = "".join(f"<tr><th>{a}</th><td class=l>{b}</td></tr>" for a, b in (l.split(" :: ") for l in s["facts"].split("\n")))
    code = {l: {"html": "".join(f'<span class="ln">{x}</span>' for x in paint(s[l], "//" if l == "cpp" else "#").split("\n")), "at": s[l + "at"]} for l in ("cpp", "py")}
    quiz = []
    for l in s["quiz"].split("\n"):
        q, c, o, r, w = l.split(" :: "); o = o.split(" | "); assert len(o) == 3 and int(r) < 3, l; quiz.append([q, c, o, int(r), w, None])
    dump = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    return (f'TITLE: {s["NAME"]}\nDESC: {s["NAME"]}을 움직이는 그림과 C++, 파이썬 소스코드로 쉽게 배워요. {s["CARD"]}.\nLEAD: {s["LEAD"]}\n{hero}<!--body-->'
        f'<section><h2>어떤 방법이에요?</h2>{s["story"]}<h3>차례대로 해 봐요</h3><ol class="step">' + "".join(f"<li>{l}</li>" for l in s["how"].split("\n")) + "</ol></section>"
        '<section><h2>움직이는 그림과 소스코드</h2><p>"다음"을 누르면 한 단계씩 움직여요. 지금 하는 일이 <b>코드의 노란 줄</b>에 보여요.</p><div id="t1"></div></section>'
        f'<section><h2>코드 읽기</h2><div class="btns lang" role="group" aria-label="언어 고르기"><button class="btn b" type="button" data-l="cpp">C++</button><button class="btn b" type="button" data-l="py">파이썬</button></div><div class="scroll"><table><tr><th class="l">쓴 것</th><th class="l">뜻</th></tr>{read}</table></div></section>'
        f'<section><h2>이런 점이 달라요</h2><div class="scroll"><table class="fact">{fact}</table></div><p style="margin-top:12px"><a href="../sort/">O(n²)의 뜻과 다른 정렬 보기</a></p></section>'
        '<section><h2>퀴즈로 확인해요</h2><p id="score" aria-live="polite"></p><div id="quiz"></div></section><!--js-->\n'
        f'const CODE={dump(code)};\n{rd("sort/viz.js")}sorter("t1",(s,n,v)=>{{\n{s["js"]}\n}},{{{s["opt"]}}});\nquiz({dump(quiz)},"그림을 다시 보고 골라 보세요.");')
# 수업 끝의 "문제 풀어 보기": src/ds/problems.txt에 적힌 정올과 백준 문제로 가는 링크
PROBLEMS = {l.split(" = ")[0]: [x.split(" ", 2) for x in l.split(" = ")[1].split(" / ")] for l in rd("ds/problems.txt").strip().split("\n") if l[0] != "#"}
def problems(name):
    out = '<section><h2>문제 풀어 보기</h2><p>배운 것으로 진짜 문제를 풀어 봐요. 사이트마다 <b>앞에 있는 것부터</b> 풀면 좋아요.</p>'
    for s, site, url in (("J", "정올", "https://jungol.co.kr/problem/"), ("B", "백준", "https://www.acmicpc.net/problem/")):
        L = [(n, t) for k, n, t in PROBLEMS[name] if k == s]
        if L: out += f'<h3>{site}</h3><ul class="pb">' + "".join(f'<li><a href="{url}{n}" target="_blank" rel="noopener"><b>{n}</b> {html.escape(t)}</a></li>' for n, t in L) + "</ul>"
    return out + '<p style="margin:14px 0 0">새 창으로 열려요. 답을 제출하려면 그 사이트에 로그인해요.</p></section>'
# 대회문제와 수업 잇기: src/algo_lessons.txt. 문제 쪽에는 필요한 수업, 수업 쪽에는 풀 수 있는 대회문제를 보여 준다 (파이썬 수업에는 넣지 않는다)
NEED = {int(l.split(" = ")[0]): l.split(" = ")[1].split() for l in rd("algo_lessons.txt").strip().split("\n") if l[0] != "#"}
for no in NEED:
    if "long long" in rd(f"{no}.cpp"): NEED[no].insert(sum(k in ("if", "for") for k in NEED[no]), "type")
KOI = {int(n): (a, b) for n, a, b in re.findall(r'<li><a href="\.\./(\d+)/"><div><h2>(.*?)</h2><p>(.*?)</p>', rd("algo.html"))}
assert set(NEED) == set(KOI), set(NEED) ^ set(KOI)
def lessonname(k): return NAMES[k] + (" (C++)" if course(k) == "cpp" else " (파이썬)" if course(k) == "python" else "")
def needbox(no):
    chip = lambda k: f'<a href="../{k}/">{lessonname(k)}</a>'
    return ('<style>.need ul{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.need a{display:inline-block;padding:10px 16px;border-radius:12px;background:var(--cwbg);color:#0d4d98;text-decoration:none}</style><section class="need"><h2>이 문제에 필요한 수업</h2><p>아직 안 배운 것이 있으면 <b>앞에 있는 것부터</b> 배우고 와요.</p><ul>'
            + "".join(f"<li>{chip(k)}{' ' + chip('py' + k) if course(k) == 'cpp' and 'py' + k in NAMES else ''}</li>" for k in NEED[no]) + "</ul></section>\n")
def koi(name, body):
    k = name[2:] if course(name) == "python" else name[1:] if course(name) == "c" else name
    L = sorted((len(v), i, no) for i, no in enumerate(KOI) for v in [[x for x in NEED[no] if x != "type" or course(name) != "python"]] if k in v)
    if not L or course(name) not in ("c", "cpp", "data", "method", "contest") or re.search(r'href="\.\./\d+/"', body): return ""
    out = '<section><h2>이제 풀 수 있는 대회문제</h2><p>정보올림피아드에 나온 진짜 문제예요. 그림으로 된 풀이가 있으니 막혀도 괜찮아요. <b>쉽게 닿는 것부터</b> 놓았어요.</p><ul style="padding-left:22px">'
    for _, _, no in L[:8]:
        more = [NAMES[x] for x in NEED[no] if x != k and (x != "type" or course(name) != "python")]
        out += f'<li style="margin-bottom:8px"><a href="../{no}/"><b>{KOI[no][0]}</b> {KOI[no][1].split(". ", 1)[1]}</a><br><small>{"함께 필요한 수업: " + ", ".join(more) if more else "이 수업만 배우면 풀 수 있어요."}</small></li>'
    return out + "</ul>" + (f'<p>모두 {len(L)}문제 가운데 8문제예요. <a href="../algo/">대회문제 모두 보기</a></p>' if len(L) > 8 else "") + "</section>"
def lesson(name, text=None):
    head = (text or rd(f"lessons/{name}.html")).split("\n", 3)
    hero, rest = head[3].split("<!--body-->"); body, js = rest.split("<!--js-->")
    if name in PROBLEMS: body = body.rstrip() + "\n" + problems(name) + "\n"
    body = body.rstrip() + "\n" + koi(name, body) + "\n"
    # <!--t 다음 줄부터 "코드 :: 뜻"을 쓰면 표가 된다
    tr = lambda l: "<tr><td class=l><code>%s</code></td><td class=l>%s</td></tr>" % tuple(l.split(" :: "))
    body = re.sub(r"<!--t\n(.*?)\n-->", lambda m: '<div class="scroll"><table style="margin-top:10px"><tr><th class="l">쓴 것</th><th class="l">뜻</th></tr>' + "".join(map(tr, m[1].split("\n"))) + "</table></div>", body, flags=re.S)
    body = re.sub(r"<!--k\n(.*?)\n-->", lambda m: cards(m[1], course(name) == "javascript"), body, flags=re.S)
    if name in MATHS: body = body.replace('<th class="l">쓴 것</th>', '<th class="l">이름</th>', 1).replace('<th class="l">쓴 것</th><th class="l">뜻</th>', '<th class="l">이럴 때</th><th class="l">이렇게</th>').replace("<td class=l><code>", "<td class=l><b>").replace("</code></td><td", "</b></td><td")
    parts = re.split(r"<section><h2>(.*?)</h2>", body); toc = ""; out = parts[0]
    for i in range(1, len(parts), 2):
        n = i // 2 + 1; toc += f'<a href="#s{n}">{n} {parts[i]}</a>'; out += f'<section id="s{n}"><h2>{n}. {parts[i]}</h2>{parts[i + 1]}'
    v = {"FONT": FONT, "CSS": rd("style.css"), "LESSON": rd("lesson.css").rstrip(), "MENU": menu("../", name), "ENGINE": rd("lesson.js").rstrip(), "JS": js.strip(),
         "HERO": hero.strip(), "BODY": out.strip(), "TOC": toc, "NEXT": nextlink(name), "PY": "'js'" if course(name) == "javascript" else "true" if course(name) in ("python", "pgzero", "jsgame") else "false", "CL": "true" if course(name) == "c" else "false"}
    if course(name) == "javascript":
        v["LESSON"] += "\n" + rd("js/js.css").rstrip() + "\n" + rd("jb/jb.css").rstrip()
        v["ENGINE"] += "\n" + rd("js/find.js").rstrip() + "\n" + rd("js/easy.js").rstrip() + rd("jb/auto.js").rstrip() + rd("jb/coder.js").rstrip()
        v["JS"] = jbprogs(name) + v["JS"]
    if course(name) in ("data", *DSC): v["LESSON"] += "\n" + rd("sort/sort.css").rstrip() + ("\n" + rd("ds/ds.css").rstrip() if name in DL.PAGES or name in MATHS else "") + ("\n" + rd("math/math.css").rstrip() if name in MATHS else "") + ("\n" + rd("ip/ip.css").rstrip() if name in IPDATA or name in SQLDATA else "") + ("\n" + rd("sql/sql.css").rstrip() if name in SQLDATA else "")
    if course(name) in ("pgzero", "jsgame") and "notepad" not in name:      # 게임을 바로 실행하는 칸
        v["LESSON"] += "\n" + rd("pz/pz.css").rstrip() + ("\n" + rd("js/js.css").rstrip() if course(name) == "jsgame" else "")
        v["ENGINE"] += '\n</script><script src="../%s/engine.js?v={{VER}}"></script><script>' % course(name)
        v["JS"] = "runner('t1'," + json.dumps(programs(name), ensure_ascii=False).replace("</", "<\\/") + ");\n" + v["JS"]
    v.update(dict(l.split(": ", 1) for l in head[:3]))
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("lesson.html")), encoding="utf-8", newline="\n")
for name in ("cout", "notepad", "cin", "if", "for", "while", "for2", "string", "function", "recursion", "struct", "pointer", "type", "skip", "ctype", "cskip", "pyfloat", "pyskip", "pytuple", "pyimport",
             "pyprint", "pynotepad", "pyinput", "pyif", "pyfor", "pywhile", "pyfor2", "pylist", "pylist2", "pystring", "pyfunction", "pyrecursion", "pydict", "pyclass",
             "cprintf", "cnotepad", "cscanf", "cif", "cfor", "cwhile", "cfor2", "cstring", "cfunction", "crecursion", "cstruct", "cpointer", *(k for k, _ in PZMENU + JSMENU + JBMENU if "check" not in k and k != "jsdict")): lesson(name)

def dslesson(name):
    """스택, 큐, 트리, 그래프와 그 뒤의 수업들: 프로그램 여러 개를 한 쪽에 넣는다"""
    P = []
    for s in map(DL.load, DL.PAGES[name]):
        code = {l: {"html": "".join(f'<span class="ln">{x}</span>' for x in paint(s[l], "//" if l == "cpp" else "#").split("\n")), "at": s[l + "at"]} for l in (("cpp",) if name in DL.ONLY else ("cpp", "py"))}
        P.append("{" + json.dumps({"name": s["NAME"], "view": s["VIEW"], "inp": s.get("INP", ""), "ask": s.get("ASK", ""), "check": s.get("CHECK", ""), "ok": s.get("OK", ""), "code": code}, ensure_ascii=False).replace("</", "<\\/")[1:-1] + ",run:(s,inp)=>{\n" + s["js"] + "\n}}")
    return rd(f"lessons/{name}.html").replace("<!--js-->", "<!--js-->\nconst ONLY=" + ("true" if name in DL.ONLY else "false") + ";\n" + rd("ds/viz.js") + (rd("ds/net.js") + (rd("ds/more.js") if name in DL.MORE else "") + f"if(typeof {name}play==='function')" + f"{name}play('p1');" if name in ("tree", "graph", *DL.MORE) else f"dsplay('p1','{name}');") + f"\ndssteps('t1',[" + ",\n".join(P) + "]);\ndslang.start();\n")
for k in DL.PAGES: lesson(k, dslesson(k))
for k in MATHS: lesson(k, rd(f"lessons/{k}.html").replace("<!--js-->", "<!--js-->\nconst ONLY=false;\n" + "".join(rd(f) for f in ("ds/viz.js", "ds/net.js", "ds/more.js", "math/math.js", f"math/{k}.js")) + f"{k}play('p1');\n"))
def iplesson(k):
    title, lead, hero, body, words, quiz = IPDATA[k]; js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    lesson(k, f"TITLE: {title}\nDESC: 정보처리기능사(프로그래밍기능사) 필기 {title}. 초등학생도 알 수 있는 쉬운 비유와 그림, 낱말 카드, 문제로 배워요.\nLEAD: {lead}\n{hero}<!--body-->\n{body}<section><h2>낱말 카드로 외우기</h2><div id=\"cards\"></div></section>\n<section><h2>문제로 확인해요</h2><p id=\"is\" aria-live=\"polite\"></p><div id=\"iq\"></div></section>\n<!--js-->\n"
           + rd("ip/ip.js") + f"cards({js(words)});lessonquiz({js(IL.public(quiz))});")
for k in IPDATA: iplesson(k)
for k in SORTS: lesson("sort" + k, sortlesson(k))
lesson("sortuse")
GROUPS = (("처음 배우는 정렬", "쉽지만 숫자가 많으면 느려요.", "select bubble insert"), ("조금 바꾼 정렬", "버블 정렬과 삽입 정렬을 더 좋게, 또는 재미있게 바꿨어요.", "cocktail gnome oddeven comb shell"),
          ("빠른 정렬", "숫자가 많아도 빨라요.", "merge quick heap tree"), ("비교하지 않고 나눠 담는 정렬", "세거나 상자에 나눠 담아요.", "count radix bucket"),
          ("별난 정렬", "특별한 때에 쓰거나 재미로 만든 정렬이에요.", "cycle pancake bitonic bogo"), ("컴퓨터가 진짜로 쓰는 정렬", "여러 정렬의 좋은 점을 모았어요.", "tim intro"))
assert sorted(" ".join(g[2] for g in GROUPS).split()) == sorted(SORTS)
card = lambda k, n, d: f'<li><a href="../{k}/"><b>{n}</b><span>{d}</span></a></li>'
more = card("sortuse", "sort 명령어", "한 줄로 정렬을 끝내요") + card("sortcheck1", "확인문제", "배운 것을 30문제로 확인해요")
lesson("sort", rd("lessons/sort.html").replace("{{GROUPS}}", "".join(f'<h3>{a}</h3><p style="margin:0">{b}</p><ul class="sl">' + "".join(card("sort" + k, SORTS[k]["NAME"], SORTS[k]["CARD"]) for k in ks.split()) + (more if "tim" in ks else "") + "</ul>" for a, b, ks in GROUPS)))

# 명령어 사전: 자바스크립트 게임의 명령어 카드를 모두 모아 찾아볼 수 있게 한다
groups = "".join(f'<section data-g><h2>{n}</h2><p><a href="../{k}/">{n} 배우러 가기</a></p>' + "".join(cards(m) for m in re.findall(r"<!--k\n(.*?)\n-->", rd(f"lessons/{k}.html"), re.S)) + "</section>"
                 for k, n in JSMENU if "check" not in k and k not in ("jsdict", "jsmake") and "<!--k" in rd(f"lessons/{k}.html"))
v = {"FONT": FONT, "CSS": rd("style.css"), "LESSON": rd("lesson.css").rstrip() + "\n" + rd("js/js.css").rstrip(), "MENU": menu("../", "jsdict"), "GROUPS": groups}
(R / "jsdict").mkdir(exist_ok=True); (R / "jsdict" / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("js/dict.html")), encoding="utf-8", newline="\n")

# 확인문제: src/checks/<번호>.txt. 문제는 --- 로 나누고, 첫 줄은 종류(f 빈칸, o 결과, e 틀린 줄, c 고르기)와 질문, 그다음은 코드,
# "> in/out/ans/opt/why: "는 입력, 결과, 정답(;;로 여러 개), 보기, 설명. e의 정답은 "줄 번호 ;; 고친 줄"
def check(no, *topics):
    data, pics = [], []      # pics: 이산수학 문제의 그림. "> pic:" 줄에 src/math/math.js나 net.js의 그림 함수를 쓴다
    for block in rd(f"checks/{no}.txt").strip().split("\n---\n"):
        ls = block.split("\n"); t, _, q = ls[0].partition(" ")
        m = dict(l[2:].split(": ", 1) for l in ls[1:] if l.startswith("> "))
        d = {"t": t, "q": q or "화면에 무엇이 나올까요?", "c": "\n".join(l for l in ls[1:] if not l.startswith("> ")), "why": m["why"]}
        multi = lambda s: s.replace("\\n", "\n")
        for k in ("in", "out"):
            if k in m: d[k] = multi(m[k])
        a = m["ans"].split(" ;; ")
        if t == "f": d["ans"] = a
        elif t == "o": d["ans"] = [multi(m["ans"])]
        elif t == "e": d["ans"] = int(a[0]); d["fix"] = a[1]
        else: d["ans"] = int(a[0]); d["opt"] = m["opt"].split(" ;; ")
        if "pic" in m: pics.append(f"{len(data)}:()=>{m['pic']}")
        data.append(d)
    assert len(data) == 30, (no, len(data))
    lang, num = re.fullmatch(r"([a-z]*)(\d+)", str(no)).groups(); py = lang in ("py", "pyadv", "pz", "js", "jb"); name = f"{lang}check{num}"
    mock = "모의고사" in NAMES[name]      # 모의고사에는 80분 타이머를 넣는다
    v = {**timer(80 if mock else 0), "PY": "true" if py else "false", "TITLE": {"py": "파이썬 ", "c": "C언어 ", "pz": "파이게임 제로 ", "js": "자바스크립트 게임 ", "jb": "자바스크립트 ", "sort": "정렬 ", "data": "자료구조 ", **{k: n + " " for k, (_, n) in DSC.items()}, "": ""}[lang] + NAMES[name], "TOPIC": "이산수학 전체" if len(topics) == len(MATHS) else ", ".join(NAMES[t] for t in topics), "NAME": name, "FONT": FONT, "CSS": rd("style.css") + ("".join("\n" + rd(f).rstrip() for f in ("sort/sort.css", "ds/ds.css", "math/math.css")) if lang == "math" else ""), "MENU": menu("../", name), "NEXT": nextlink(name),
         "PICS": (rd("ds/net.js").split("function netdraw")[0] + rd("math/math.js") if pics else "") + "const PICS={" + ",".join(pics) + "};", "INTRO": "30문제로 확인해요. 그림이나 표를 그리며 천천히 풀어요. 답에는 숫자만 써도 돼요." if lang == "math" else "30문제로 확인해요. 빈칸을 채우고, 결과를 알아맞히고, 틀린 줄을 찾아봐요.",
         "DATA": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"),
         "BACK": "".join(f'<a class="btn b" style="text-decoration:none;display:inline-flex;align-items:center" href="../{t}/">{NAMES[t]}</a>' for t in topics)}
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("check.html")), encoding="utf-8", newline="\n")
for a in ((1, "cout", "cin", "if", "for", "while"), (2, "for2"), (3, "array"), (4, "array2"), (5, "string"), (6, "function"), (7, "recursion"), (8, "struct"), (9, "pointer"), (10, "type"), (11, "skip"),
          ("py1", "pyprint", "pyinput", "pyif", "pyfor", "pywhile"), ("py2", "pyfor2"), ("py3", "pylist"), ("py4", "pylist2"), ("py5", "pystring"), ("py6", "pyfunction"), ("py7", "pyrecursion"), ("py8", "pydict"), ("py9", "pyclass"), ("py10", "pyfloat"), ("py11", "pyskip"), ("py12", "pytuple"), ("py13", "pyimport"),
          ("c1", "cprintf", "cscanf", "cif", "cfor", "cwhile"), ("c2", "cfor2"), ("c3", "carray"), ("c4", "carray2"), ("c5", "cstring"), ("c6", "cfunction"), ("c7", "crecursion"), ("c8", "cstruct"), ("c9", "cpointer"), ("c10", "ctype"), ("c11", "cskip"),
          ("pz1", "pzstart", "pzdraw", "pzactor", "pzupdate"), ("pz2", "pzkey", "pzmouse", "pzhit"), ("pz3", "pzclock", "pzlist", "pzanim", "pzstate"),
          ("pz4", "pzgame1", "pzgame2", "pzgame3", "pzgame4", "pzgame5", "pzgame6"),
          ("js1", "jsstart", "jsvar", "jsif", "jsfor"), ("js2", "jsfunc", "jsarray", "jsdraw"), ("js3", "jsactor", "jsmove", "jskey", "jsmouse", "jshit"), ("js4", "jsclock", "jsmany", "jsanim", "jsstate"),
          ("jb1", "jblog", "jbvar", "jbprompt", "jbif", "jbfor", "jbwhile"), ("jb2", "jbfor2"), ("jb3", "jbarray"), ("jb4", "jbarray2"), ("jb5", "jbstring"), ("jb6", "jbfunction"), ("jb7", "jbrecursion"), ("jb8", "jbobject"), ("jb9", "jbclass"),
          ("js5", "jsgame1", "jsgame2", "jsgame3", "jsgame4", "jsgame5", "jsgame6"), ("sort1", "sort"), ("data1", "stack", "queue"), ("data2", "tree", "graph"), ("data3", "pq", "linked"), ("data4", "bsearch", "mapset"),
          ("stl1", "stlvector", "stlpair", "stliter"), ("stl2", "stlstack", "stldeque", "stlpq"), ("stl3", "stlset", "stlmap", "stlsort", "stlalgo"),
          ("method1", "brute", "greedy"), ("method2", "backtrack", "divide"), ("method3", "dp", "prefix", "twoptr"), ("method4", "bigo"), ("method5", "dp2"), ("contest11", "bit"), ("contest12", "matching"), ("contest1", "dq", "unionfind"), ("contest2", "mst"), ("contest3", "topo"), ("contest4", "dijkstra", "segtree", "trie"), ("contest9", "bitdp", "rangedp", "treedp"), ("contest10", "kmp", "ccw"), ("contest7", "number", "compress", "sweep"), ("contest8", "fenwick", "lazy", "lca"), ("contest5", "floyd", "bellman"), ("contest6", "flood", "param", "mono"),
          ("math1", "mathpattern", "mathlogic", "mathset"), ("math2", "mathcount", "mathperm", "mathpigeon"), ("math3", "mathmod", "mathbase", "mathxor"), ("math4", "mathrec", "mathprob"), ("math5", "mathgraph", "mathtree", "mathpath"), ("math6", "mathgame", "mathpuzzle", "mathcode", "mathflow"), *((f"pyadv{i}", *(f"pyadv{n}" for n in c)) for i, c in enumerate(PYADVCHECK, 1)), ("math7", *MATHS), *((f"math{i}", *MATHS) for i in range(8, 13))): check(*a)

def pyadvpage(n, L):
    js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"); code = lambda s: f"<pre><code>{esc(s)}</code></pre>"; name = f"pyadv{n}"
    notes = [(t, b) for t, b in L["note"]]; end = [(t, b) for t, b in L["free"]]
    parts = [("오늘의 명령어" if n < 18 else "작품을 만드는 네 걸음", '<ul class="cds">' + "".join(f'<li{" class=wide" if max(map(len, c["e"].split(chr(10)))) > 36 else ""}><span class="nm1">{esc(c["c"]).replace("  ", "<br>")}</span><p>{c["d"]}</p>{code(c["e"])}<pre class="res">{esc(c["r"])}</pre></li>' for c in L["card"]) + '</ul><div class="btns" style="margin-bottom:0"><button class="btn" id="hide">결과 가리고 맞혀 보기</button></div>'), *notes]
    parts += [(s["t"], f'<p>{s["d"]}</p><div class="scroll"><table class="stp"><tr><th class="l">코드</th><th class="l">무엇이 될까요?</th></tr>' + "".join(f"<tr><td class=l><code>{esc(a)}</code></td><td class=l>{PA.md(b)}</td></tr>" for a, b in s["r"]) + "</table></div>") for s in L["step"]]
    if L["cmp"]: parts.append(("C++와 비교하기", "".join(f'<div class="cell"><h3 style="margin-top:0">{c["t"]}</h3><div class="pair"><div><h4>C++</h4>{code(c["cpp"])}</div><div class="p"><h4>파이썬</h4>{code(c["py"])}</div></div><p>{c["d"]}</p></div>' for c in L["cmp"])))
    parts.append(("예제 실행하기", "".join(f'<div class="cell"><h3 style="margin-top:0">{x["t"]}</h3><p style="margin:0">{x["say"]}</p><div id="ex{i}"></div>' + ('<div class="box"><p><b>바꿔 보기</b></p><ul class="tries">' + "".join(f"<li>{t}</li>" for t in x["try"]) + "</ul></div>" if x["try"] else "") + "</div>" for i, x in enumerate(L["ex"]))))
    parts.append(("틀리기 쉬운 곳", "".join(f"<h3>{a}</h3><p>{b}</p>" for a, b in L["trap"])))
    parts.append(("문제 풀기", '<p style="margin:0"><b id="sc" aria-live="polite"></b> 초록은 해낸 것, 주황은 정답을 본 것이에요.<br>1번부터 차례로 어려워져요. 시간이 모자라면 <b>1번부터 5번까지만</b> 풀어도 좋아요.</p><div class="nums" id="ns" role="group" aria-label="문제 번호"></div><div id="qs"><h3 class="qt" id="qn"></h3><p class="ask" id="qq"></p><div class="io" id="qi"></div><div id="qr"></div><div class="btns"><button class="btn" id="mark">채점하기</button><button class="btn b" id="hint">힌트 보기</button><button class="btn b" id="mix">줄 맞추기</button><button class="btn b" id="ans" title="힌트를 먼저 봐요">정답 보기</button><button class="btn b" id="keep">코드 저장하기</button></div><div id="fb" aria-live="polite" hidden></div><div class="box" id="hb" hidden></div><div class="box pz" id="pb" hidden></div><div class="box" id="ab" hidden></div><div class="btns" style="margin-bottom:0"><button class="btn b" id="pv">이전 문제</button><button class="btn b" id="nx">다음 문제</button></div></div>'))
    parts += end
    v = {"NAME": name, "NO": str(n), "TITLE": L["TITLE"], "DESC": L["ABOUT"], "LEAD": L["LEAD"], "STORY": L["STORY"], "FONT": FONT, "CSS": rd("style.css"), "PAGECSS": rd("pyadv/page.css").rstrip(), "MENU": menu("../", name), "NEXT": nextlink(name),
         "TOC": "".join(f'<a href="#s{i}">{i} {t}</a>' for i, (t, _) in enumerate(parts, 1)), "BODY": "\n".join(f'<section id="s{i}"><h2>{i}. {t}</h2>{b}</section>' for i, (t, b) in enumerate(parts, 1)), "EX": js([{"c": x["c"], "i": x["i"]} for x in L["ex"]]), "QS": js(L["q"]), "PLAY": rd("pyadv/play.js").rstrip()}
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v.get(m[1], m[0]), rd("pyadv/page.html")), encoding="utf-8", newline="\n")
for n, L in PYADV.items(): pyadvpage(n, L)
# 실행기: COS Pro 파이썬과 같은 py.js에 연습용 파일 상자(box.py)를 더한 것
(R / "pyadv").mkdir(exist_ok=True)
for f in (S / "pyadv" / "img").glob("*.png"): (R / "pyadv" / f.name).write_bytes(f.read_bytes())
(R / "pyadv" / "py.js").write_text(rd("cospro/py.js").replace("{{RUN}}", json.dumps(PA.RUN, ensure_ascii=False)), encoding="utf-8", newline="\n")

THINKABOUT = {}
for i, (name, title) in enumerate(THINKMENU, 1):
    data = rd(f"think/{i}.js").strip(); names = re.findall(r"^\{n:'(.*?)'", data, re.M); assert len(names) == 10, (i, len(names))
    THINKABOUT[name] = ", ".join(names[:3]) + "처럼 그림을 보고 푸는 10문제"
    v = {**timer(THINKMIN), "FONT": FONT, "CSS": rd("style.css"), "THINK": rd("think/think.css").rstrip(), "MENU": menu("../", name), "TITLE": title, "NEXT": nextlink(name), "DRAW": rd("think/draw.js").rstrip(), "DATA": data, "PLAY": rd("think/play.js").rstrip().replace("{{NAME}}", name)}
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("think/think.html")), encoding="utf-8", newline="\n")

def cosload(d):
    s = importlib.util.spec_from_file_location("load_" + d, S / d / "load.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
CL, CL3 = cosload("cospro"), cosload("cospro3"); COSABOUT = {}
def cospage(name, title, level, L, data, py=False):      # 2급은 solution 함수, 3급은 입력과 출력이 있는 프로그램
    io = level == "3급"; js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    lang, kind, head = ("파이썬", L.KIND[int(level[0])], "") if py else ("C++", L.KIND, L.HEAD)
    fill = lambda s: s.replace("{{NAME}}", name).replace("{{KIND}}", js(kind)).replace("{{IO}}", js(io)).replace("{{PY}}", js(py)).replace("{{LANG}}", lang).replace("{{HEAD}}", js(head)).replace("{{LEVEL}}", level)
    v = {**timer(COSMIN), "FONT": FONT, "CSS": rd("style.css"), "THINK": rd("think/think.css").rstrip(), "COS": rd("cospro/cos.css").rstrip(), "MENU": menu("../", name), "TITLE": title, "NEXT": nextlink(name),
         "LEVEL": level, "LANG": lang, "INPUT": "입력" if io else "매개변수", "OUTPUT": "출력" if io else "return 값", "DATA": js(data), "PLAY": fill(rd("cospro/play.js").rstrip()), "RESULT": fill(rd("cospro/result.js").rstrip()).replace("LIMIT", str(COSMIN * 60000))}
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("cospro/page.html")), encoding="utf-8", newline="\n")
for i, (name, title) in enumerate(COSMENU, 1):
    qs = CL.exam(i); COSABOUT[name] = ("기출문제와 비슷한 난이도예요. " if i in (1, 2, 3, 6, 7, 8) else "기출문제보다 조금 어려워요. ") + ", ".join(q["n"] for q in qs[:2]) + " 등 10문제"
    cospage(name, title, "2급", CL, [{**{k: q[k] for k in ("n", "k", "t", "q", "ps", "lim", "ret", "ex", "s", "m", "main", "d")}, "v": CL.want(q), "h": q["hint"], "w": q["sol"], "show": CL.show(q["rt"], q["call"])} for q in qs])
for i, (name, title) in enumerate(COS3MENU, 1):
    qs = CL3.exam(i); COSABOUT[name] = ", ".join(q["n"] for q in qs[:3]) + " 등 10문제"
    cospage(name, title, "3급", CL3, [{**{k: q[k] for k in ("n", "k", "t", "q", "ps", "ex", "s", "m", "d")}, "ret": q["out"], "main": "", "v": CL3.want(q), "h": q["hint"], "w": q["sol"]} for q in qs])
IPABOUT = dict(ipbasic="변수, 자료형, 연산자와 통역사 컴파일러", ipflow="차례대로, 골라서, 되풀이하는 코드 읽기", ipcread="값 따라가기, 함수와 포인터", ipjava="C와 다른 점, 객체와 상속 코드 읽기", ipjoin="짝꿍 찾기 조인과 괄호 속 심부름", ipoop="붕어빵 틀로 배우는 클래스와 상속", ipnet="편지로 배우는 OSI 7계층, IP, TCP와 UDP", ipdb="도서관으로 배우는 DB와 E-R 그림", ipkey="기본키와 외래키, 세 가지 무결성", ipds="스택, 큐, 트리, 그래프와 찾기", ipui="좋은 화면의 원칙과 살펴보는 방법", ipweb="뼈대, 옷, 움직임으로 배우는 웹",
               ipselect="원하는 자료를 찾는 주문서 쓰기", ipsql="만들기, 넣기, 권한 주기와 되돌리기", iptest="단위부터 인수까지, 블랙박스와 화이트박스", ipdevops="함께 만들고 저절로 내보내기", ipos="하는 일, 스케줄링, 유닉스 명령어", ipenv="서버와 개발 도구 차리기", ipbackup="전체·차등·증분 백업과 Git")
for i in range(1, 19):
    name, mock, focus = f"ipcheck{i}", IPMOCK.get(i, 0), IPFOCUS.get(i); back = focus[2] if focus else [k for u in (IPUNITS if mock else (IPUNITS[i - 1],)) for k in u]
    qs = IL.questions(rd(f"ip/m{mock}.txt" if mock else f"ip/q{focus[1] if focus else i}.txt")); assert len(qs) == (60 if mock else 20), (i, len(qs))
    IPABOUT[name] = ("쉬운 비유와 생활 이야기로 개념을 묻는 60문제" if mock > 3 else "실제 시험처럼 60분 동안 60문제, 끝나면 결과표") if mock else {11: "코드를 따라가며 값을 찾는 20문제", 12: "생성자, 상속, 배열 코드 읽기 20문제", 13: "조인, 서브쿼리, 묶기 20문제"}[i] if focus else ", ".join(IPDATA[k][0] for k in back) + " 20문제"
    js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    v = {"FONT": FONT, "CSS": rd("style.css"), "IP": rd("ip/ip.css").rstrip(), "MENU": menu("../", name), "TITLE": NAMES[name], "RANGE": "전체 범위" if mock else ", ".join(IPDATA[k][0] for k in back), "COUNT": str(len(qs)), "INTRO": ("문제예요. 쉬운 비유와 생활 이야기로 개념을 잘 이해했는지 확인해요." if mock > 3 else "문제를 실제 시험처럼 풀어요.") if mock else "기출 유형 20문제예요. 답을 고르면 바로 풀이가 나와요.", "NEXT": nextlink(name), "DATA": js(IL.public(qs)), "NAME": name, "EXAM": js(bool(mock)), "UNITS": js(IL.UNITS),
         "BACK": "".join(f'<a class="btn b" style="text-decoration:none;display:inline-flex;align-items:center" href="../{k}/">{IPDATA[k][0]}</a>' for k in back), "PLAY": rd("ip/play.js").rstrip().replace("{{", "{ {")}
    v["IPJS"] = "// 문제" + rd("ip/ip.js").split("// 문제")[1].split("function one(")[0]
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("ip/page.html")), encoding="utf-8", newline="\n")
for i, (name, title) in enumerate(IPWMENU, 1):
    IPABOUT[name] = "답을 직접 쓰는 20문제, 90분. 끝나면 결과표"
    js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    v = {"FONT": FONT, "CSS": rd("style.css"), "IP": rd("ip/ip.css").rstrip(), "MENU": menu("../", name), "TITLE": title, "NEXT": nextlink(name), "DATA": js(IW.public(IW.exam(i))), "NAME": name, "UNITS": js(IW.UNITS), "PLAY": rd("ipw/play.js").rstrip(),
         "BACK": "".join(f'<a class="btn b" style="text-decoration:none;display:inline-flex;align-items:center" href="../{k}/">{t}</a>' for k, t in (("ipcread", "C 코드 읽기"), ("ipjava", "자바 기초"), ("python", "파이썬"), ("ipselect", IPDATA["ipselect"][0]), ("ipjoin", IPDATA["ipjoin"][0]), ("ipsql", IPDATA["ipsql"][0]), ("ipcheck11", "집중 문제: C·파이썬"), ("ipcheck12", "집중 문제: 자바"), ("ipcheck13", "집중 문제: SQL")))}
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("ipw/page.html")), encoding="utf-8", newline="\n")
def sqlpages():
    js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    IPABOUT.update(sqlwhat="표, 가로줄, 세로줄과 첫 SQL", sqlselect="보고 싶은 것만 골라 보기", sqlwhere="조건, LIKE, NULL로 걸러 내기", sqlorder="작은 것부터, 큰 것부터", sqlfunc="COUNT, SUM, AVG, MAX, MIN", sqlgroup="모둠마다 세고 HAVING으로 거르기", sqljoin="두 표의 짝꿍 찾기", sqlsub="먼저 다녀오는 작은 SQL", sqlset="UNION, INTERSECT, EXCEPT", sqldml="INSERT, UPDATE, DELETE",
                   sqlddl="표와 약속(제약 조건) 만들기", sqlview="창문, 찾아보기, 안내판", sqldcl="GRANT, REVOKE, COMMIT, ROLLBACK", sqlpad="배운 SQL을 마음대로 써 보는 곳", sqlcheck1="보기에서 고르는 20문제, 바로 풀이", sqlcheck2="조금 더 어려운 20문제, 바로 풀이", sqlcheck3="답을 직접 쓰는 20문제, 45분", sqlcheck4="새로운 필답형 20문제, 45분")
    for k, (title, lead, hero, body, words, quiz, M) in SQLDATA.items():
        end = '<section><h2>낱말 카드로 외우기</h2><div id="cards"></div></section>\n<section><h2>문제로 확인해요</h2><p id="is" aria-live="polite"></p><div id="iq"></div></section>\n' if quiz else ""
        run = "const SEED=" + js(SL.SEED) + ";\n" + rd("sql/run.js") + (f"missions({js(M)});\n" if M else "") + (rd("ip/ip.js") + f"cards({js(words)});lessonquiz({js(IL.public(quiz))});" if quiz else "")
        lesson(k, f"TITLE: {title}\nDESC: SQL {title}. 초등학생도 알 수 있는 쉬운 그림과 설명으로 배우고 바로 실행해 봐요. 정보처리기능사 필기와 실기 준비.\nLEAD: {lead}\n{hero}<!--body-->\n{body}{end}<!--js-->\n" + run)
    for i in range(1, 5):
        name = f"sqlcheck{i}"; mc = i < 3; ks = [k for k in SL.NAMES if k != "sqlwhat"]
        v = {"FONT": FONT, "CSS": rd("style.css"), "IP": rd("ip/ip.css").rstrip(), "MENU": menu("../", name), "TITLE": "SQL " + NAMES[name], "RANGE": "SQL 전체", "COUNT": "20", "INTRO": "기출 유형 20문제예요. 답을 고르면 바로 풀이가 나와요.", "NEXT": nextlink(name), "NAME": name, "EXAM": "false",
             "BACK": "".join(f'<a class="btn b" style="text-decoration:none;display:inline-flex;align-items:center" href="../{k}/">{NAMES[k]}</a>' for k in ks)}
        if mc:
            qs = IL.questions(rd(f"sql/a{i}.txt")); assert len(qs) == 20
            v.update(DATA=js(IL.public(qs)), UNITS=js(IL.UNITS), PLAY=rd("ip/play.js").rstrip().replace("{{", "{ {"), IPJS="// 문제" + rd("ip/ip.js").split("// 문제")[1].split("function one(")[0]); t = rd("ip/page.html")
        else:
            v.update(DATA=js(SL.IW.public(SL.IW.exam(f"p{i - 2}"))), UNITS=js(SL.IW.UNITS), PLAY=rd("ipw/play.js").rstrip().replace("ALL=90*6e4", "ALL=45*6e4")); t = rd("ipw/page.html").replace("20문제를 <b>90분</b>", "SQL 20문제를 <b>45분</b>").replace("<b>2027년부터 바뀐 필답형</b> 실기 시험이에요.", "<b>SQL만 모은 필답형</b> 20문제예요.").replace("종이에 변수의 값을 적으며 풀면 좋아요.", "표를 보며 한 줄씩 따져 봐요.")
            assert "90" not in v["PLAY"].split("EACH")[0] and "45분" in t
        (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], t), encoding="utf-8", newline="\n")
sqlpages()
CLPY = cosload("cospy")
for lv, M in ((3, COS3PYMENU), (2, COS2PYMENU)):
    for i, (name, title) in enumerate(M, 1):
        qs = CLPY.exam(lv, i); COSABOUT[name] = ", ".join(q["n"] for q in qs[:3 if lv == 3 else 2]) + " 등 10문제"
        cospage(name, title, f"{lv}급", CLPY, [{**{k: q[k] for k in ("n", "k", "t", "q", "ps", "lim", "ret", "ex", "s", "m", "main", "d")}, "v": CLPY.want(q), "h": q["hint"], "w": q["sol"]} for q in qs], True)
(R / "cospro").mkdir(exist_ok=True); (R / "cospro" / "py.js").write_text(rd("cospro/py.js").replace("{{RUN}}", json.dumps(rd("cospy/run.py"), ensure_ascii=False)), encoding="utf-8", newline="\n"); (R / "cospro" / "engine.js").write_text(rd("cospro/engine.js") + rd("cospro/worker.js"), encoding="utf-8", newline="\n")

# 정보올림피아드 1차: 두 교시가 head.html, koi.css, end.js를 같이 쓴다
_s = importlib.util.spec_from_file_location("koicode", S / "koi" / "code.py"); KC = importlib.util.module_from_spec(_s); _s.loader.exec_module(KC)
# 알고리즘경시대회(고급) 1·2: 내용은 src/adv/(교재에서 꺼낸 vol*.json, 쉬운 설명 notes*.txt), 쪽 만들기는 src/adv/load.py
# 문제 쪽(adv1u1p1)은 단원(adv1u1)의 메뉴 아래에 세 번째 줄로 보여 준다
ADVABOUT, ADVPAGES = {}, []
for v in (1, 2):
    P = AV.pages(v, lambda k: lessonname(k)); assert [p["name"] for p in P if "unit" not in p] == [k for k, _ in AV.menu(v)]; ADVPAGES += P
    for i, p in enumerate(P):
        u = p.get("unit", p["name"]); L = [(x["name"], f"{j}. {x['title']}") for j, x in enumerate([x for x in P if x.get("unit") == u], 1)]
        nav = menu("../", u) + (f'<nav class="menu sub s3" aria-label="{NAMES[u]} 문제">{links([(u, "배우기")] + L, "../", p["name"])}</nav>' if L else "")
        k, n = (P[i + 1]["name"], P[i + 1]["title"]) if i + 1 < len(P) else {1: ("adv2", AV.NAME[2]), 2: ("itc", "청소년 IT경시대회")}[v]
        nxt = f'<a class="btn" href="../{k}/">{n} {"풀기" if "p" in k[4:] or "m" in k[4:] else "보기" if k[-3:] == "end" else "가기" if k == "itc" else "배우기"}</a>' + (f'<a class="btn b" href="../{u}/">{NAMES[u]} 다시 배우기</a>' if "unit" in p else "")
        w = {"FONT": FONT, "CSS": rd("style.css"), "ADVCSS": rd("adv/adv.css").rstrip(), "ADVJS": rd("adv/adv.js").rstrip(), "MENU": nav, "TITLE": html.escape(p["title"]), "PART": AV.NAME[v], "DESC": html.escape(p["desc"]), "CHIP": p["chip"], "LEAD": p["lead"], "TOC": p["toc"], "BODY": p["body"], "NEXT": nxt}
        (R / p["name"]).mkdir(exist_ok=True); (R / p["name"] / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: w[m[1]], rd("adv/page.html")), encoding="utf-8", newline="\n")
        if "unit" not in p: ADVABOUT[p["name"]] = ", ".join(html.escape(x) for x in p["probs"]) + (f' · {p["mins"]}분 · {p["tot"]}점' if "mins" in p else "") if "probs" in p else p["lead"].split(". ")[0].rstrip(".") + "."

KOIABOUT = {}; _cos = rd("cospro/play.js"); _cut = lambda a, b: _cos[_cos.index(a):_cos.index(b)].rstrip()
KOIEXEC, KOIKEYS = _cut("// 파이썬 실행기", "// 주석과 글자를"), _cut("const ta=$('ta')", "$('hb').onclick=")
def koipage(name, title, mins, desc, intro, body, script, rnd="1차", css=""):
    old, new = "정보올림피아드 {{ROUND}}", "정보올림피아드 " + rnd if rnd[-1] == "차" else rnd      # 청소년 IT경시대회는 이름을 통째로 바꾼다
    f = lambda s: s.replace(old, new).replace("{{NAME}}", name).replace("{{TITLE}}", title).replace("{{ROUND}}", rnd).replace("LIMIT", str(mins * 60000))
    v = {**timer(mins), "FONT": FONT, "CSS": rd("style.css"), "THINK": rd("think/think.css").rstrip(), "COS": rd("cospro/cos.css").rstrip(), "KOI": rd("koi/koi.css").rstrip() + css, "MENU": menu("../", name), "TITLE": title, "ROUND": rnd, "NEXT": nextlink(name), "DESC": desc, "INTRO": intro, "BODY": body.rstrip(), "SCRIPT": f(script.rstrip()), "END": f(rd("koi/end.js").rstrip())}
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]] if m[1] in v else m[0], rd("koi/head.html").replace(old, new)), encoding="utf-8", newline="\n")
KOISOL = json.loads(rd("koi/sol.json"))
for i in range(1, 6):
    data = rd(f"koi/{i}.js").strip(); names = re.findall(r"^\{n:'(.*?)'", data, re.M); assert len(names) == 20, (i, len(names)); one = {k: x for k, x in KOISOL.items() if k[0] == str(i)}; assert len(one) == 8
    KOIABOUT[f"koifirst{i}"] = f"{names[3]}, {names[8]}, {names[13]} 등 20문제 · 80분 · 200점"
    koipage(f"koifirst{i}", f"{i}회 1교시", 80, "정보올림피아드 1차 대회 1교시처럼 80분 동안 20문제를 풀어요. 화면을 직접 조작하는 문제 8개도 있어요.", "80분 동안 20문제를 풀어요. 앞의 12문제는 답을 고르거나 쓰고, 뒤의 8문제는 화면을 눌러 직접 만들어요. 종이와 연필을 준비하고 <b>시작하기</b>를 눌러요.",
            rd("koi/exam.html"), f"const NO={i},SOL={json.dumps(one, separators=(',', ':'))};\n" + rd("koi/widgets.js") + data + "\n" + rd("koi/play.js"))
    qs = KC.exam(i); KOIABOUT[f"koicode{i}"] = ", ".join(q["n"] for q in qs) + " · 100분 · 400점"
    koipage(f"koicode{i}", f"{i}회 2교시", 100, "정보올림피아드 1차 대회 2교시처럼 100분 동안 코딩 3문제를 C++나 파이썬으로 풀어요. 부분점수가 있어요.", "100분 동안 코딩 3문제를 풀어요. C++와 파이썬 가운데 골라 쓰고, <b>부분문제</b>를 통과할 때마다 점수를 받아요. 여러 번 제출해도 점수가 깎이지 않아요.",
            rd("koi/code.html"), "const Q=" + json.dumps(qs, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ",HEAD=" + json.dumps(KC.HEAD) + ";\n" + rd("koi/code.js").replace("{{WHY}}", rd("koi/why.js").rstrip()).replace("{{EXEC}}", KOIEXEC).replace("{{KEYS}}", KOIKEYS))

_s = importlib.util.spec_from_file_location("koi2code", S / "koi2" / "code.py"); KC2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(KC2)
for i in range(1, 11):
    qs = KC2.exam(i); KOIABOUT[f"koisecond{i}"] = ", ".join(q["n"] for q in qs) + " · 270분 · 400점"
    koipage(f"koisecond{i}", f"모의고사 {i}회", 270, "정보올림피아드 2차 대회처럼 270분 동안 코딩 4문제를 C++나 파이썬으로 풀어요. 부분점수가 있어요.", "270분 동안 코딩 4문제를 풀어요. C++와 파이썬 가운데 골라 쓰고, <b>부분문제</b>를 통과할 때마다 점수를 받아요. 여러 번 제출해도 점수가 깎이지 않아요. 네 문제를 모두 읽어 보고 시작해요.",
            rd("koi/code.html"), "const Q=" + json.dumps(qs, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ",HEAD=" + json.dumps(KC2.HEAD) + ";\n" + rd("koi/code.js").replace("{{WHY}}", rd("koi/why.js").rstrip()).replace("{{EXEC}}", KOIEXEC).replace("{{KEYS}}", KOIKEYS), "2차")
_s = importlib.util.spec_from_file_location("itccode", S / "itc" / "code.py"); IC = importlib.util.module_from_spec(_s); _s.loader.exec_module(IC)
_s = importlib.util.spec_from_file_location("itcload", S / "itc" / "load.py"); IL = importlib.util.module_from_spec(_s); _s.loader.exec_module(IL)
ITC = "청소년 IT경시대회"; _js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
for name, title in ITCMENU:
    p, v, i = name[3:-2], name[-2], int(name[-1])
    if p == "algo":
        qs = IC.exam(v, i); KOIABOUT[name] = ", ".join(q["n"] for q in qs) + " · 210분 · 400점"
        koipage(name, title, 210, f"{ITC} 알고리즘 부문 {ITCLV[v]}처럼 210분 동안 코딩 4문제를 C++나 파이썬으로 풀어요. 부분점수가 있어요.", "210분 동안 코딩 4문제를 풀어요. C++와 파이썬 가운데 골라 쓰고, <b>부분문제</b>를 통과할 때마다 점수를 받아요. 여러 번 제출해도 점수가 깎이지 않아요. 네 문제를 모두 읽어 보고 시작해요.",
                rd("koi/code.html"), "const Q=" + _js(qs) + ",HEAD=" + json.dumps(IC.HEAD) + ";\n" + rd("koi/code.js").replace("{{WHY}}", rd("koi/why.js").rstrip()).replace("{{EXEC}}", KOIEXEC).replace("{{KEYS}}", KOIKEYS), ITC)
    else:
        qs = IL.exam(p, v, i); KOIABOUT[name] = "고르기 30문제와 답 쓰기 5문제 · 90분 · 500점"
        koipage(name, title, 90, f"{ITC} {ITCPART[p]} 부문 {ITCLV[v]}처럼 90분 동안 코드를 읽고 푸는 35문제예요.", "90분 동안 35문제를 풀어요. 30번까지는 다섯 개 가운데 고르고, 31번부터는 답을 직접 써요. 종이에 변수의 값을 적으며 풀어요." + (" 64비트 컴퓨터에서 gcc로 실행했을 때의 결과를 물어요." if p == "c" else " 파이썬 3으로 실행했을 때의 결과를 물어요."),
                rd("itc/exam.html"), "const Q=" + _js(qs) + ",KD=" + _js(IL.KIND[p]) + ";\n" + rd("itc/play.js"), ITC, "\n" + rd("itc/itc.css").rstrip())

# C++언어 화면: 배울 것을 차례대로 카드로 보여 준다
INTRO = {"cout": "화면에 출력하기", "notepad": "내 컴퓨터에서 실행 파일 만들기", "cin": "숫자와 글자 입력받기", "if": "조건에 따라 다르게 하기", "for": "정해진 만큼 반복하기", "while": "조건이 맞는 동안 반복하기",
         "for2": "반복 안에서 또 반복하기", "array": "한 줄로 놓인 상자에 저장하기", "array2": "표 모양 상자에 저장하기", "string": "단어와 문장 다루기", "function": "일을 맡아 하는 기계 만들기",
         "recursion": "자기를 다시 부르는 함수", "struct": "여러 값을 카드 한 장에 묶기", "pointer": "주소를 적어 두고 찾아가기", "type": "담을 것에 맞는 상자 고르기", "skip": "건너뛰기와 여러 갈래에서 고르기"}
INTRO.update({p + k: v for k, v in INTRO.items() for p in ("py", "c")})
INTRO.update(cprintf="화면에 출력하기", cscanf="숫자와 글자 입력받기", cstring="글자를 이어 단어와 문장 만들기")
INTRO.update(pyfloat="소수점이 있는 수 다루기", pyskip="반복을 끝내기와 건너뛰기", pytuple="묶기와 같은 것 없애기", pyimport="도구를 가져와 쓰기")
INTRO.update(pyprint="화면에 출력하기", pyinput="글자와 숫자 입력받기", pylist="여러 값을 한 줄로 저장하기", pylist2="표 모양으로 저장하기", pystring="단어와 문장 다루기", pydict="이름표를 붙여 저장하기", pyclass="값과 할 일을 하나로 묶기")
INTRO.update(pzstart="창을 띄우고 위치 읽기", pzdraw="네모, 동그라미, 글자 그리기", pzactor="그림 캐릭터 세우기", pzupdate="저절로 움직이고 튕기기", pzkey="키를 눌러 움직이기", pzmouse="누르고 따라다니기",
             pzhit="닿으면 점수 얻기", pzclock="1초마다, 3초 뒤에 부르기", pzlist="리스트로 한꺼번에 다루기", pzanim="부드러운 움직임과 소리", pzstate="시작 화면과 다시 하기", pzgame1="떨어지는 사과 받기", pzgame2="마우스로 재빨리 잡기",
             pzgame3="중력을 만들어 점프하기", pzgame4="그림 없이 도형으로 만들기", pzgame5="레이저로 외계인 막기", pzgame6="글자 지도로 미로 만들기", pzmake="틀을 골라 내 게임 만들기")
INTRO.update({k: INTRO["pz" + k[2:]] for k, _ in JSMENU if "pz" + k[2:] in INTRO})
INTRO.update(jsstart="창을 띄우고 기호 읽기", jsvar="상자에 넣고 바꾸고 계산하기", jsif="조건에 따라 다르게 하기", jsfor="여러 번 되풀이하기", jsfunc="일을 맡아 하는 기계 만들기", jsarray="여러 값을 한 줄로 담기", jsdraw="네모, 동그라미, 선 그리기",
             jsmove="저절로 움직이고 튕기기", jsmany="배열로 한꺼번에 다루기", jsdict="모든 명령어를 찾아보기")
INTRO.update({"jb" + k: INTRO[k] for k in ("if", "for", "while", "for2", "string", "function", "recursion")})
INTRO.update(pznotepad="내 컴퓨터에서 게임 창 열기", pynotepad="내 컴퓨터에서 py 파일 실행하기", jbnotepad="내 컴퓨터에서 html 파일로 열기", jblog="화면에 출력하고 계산하기", jbvar="상자에 넣고 바꾸기", jbprompt="글자와 숫자 입력받기", jbarray="여러 값을 한 줄로 저장하기", jbarray2="표 모양으로 저장하기", jbobject="이름표를 붙여 저장하기", jbclass="값과 할 일을 하나로 묶기")
for name, items, rng in (("javascript", JBMENU, "자바스크립트를 console.log부터 클래스까지"), ("c", CMENU, "C언어를 printf부터 포인터까지"), ("cpp", MENU, "C++언어를 cout부터 포인터까지"), ("python", PYMENU, "파이썬을 print부터 클래스까지"), ("pgzero", PZMENU, "파이게임 제로로 게임 만들기를 게임 창부터 완성 게임 6개까지"), ("jsgame", JSMENU, "자바스크립트로 게임 만들기를 변수부터 완성 게임 6개까지")):
    cards, since = "", []
    for k, n in items:
        if "check" in k: d = ", ".join(since) + " 30문제"; since = []
        else: d = INTRO[k]; since += [n] if "notepad" not in k else []
        cards += f'<li><a href="../{k}/"{" class=ck" if "check" in k else ""}><h2>{n}</h2><p>{d}</p></a></li>'
    f = R / name / "index.html"; make("course.html", f, nav=menu("../", name)); t = f.read_text(encoding="utf-8")
    for a, b in (("TITLE", dict(TOP)[name]), ("RANGE", rng), ("CARDS", cards)): t = t.replace("{{" + a + "}}", b)
    f.write_text(t, encoding="utf-8", newline="\n")

ABOUT = {"mathpattern": "되풀이되는 것과 커지는 것을 찾아요.", "mathlogic": "참과 거짓을 따져 범인을 찾아요.", "mathset": "동그라미를 겹쳐 그려 둘 다인 것을 세요.", "mathcount": "빠짐없이, 겹치지 않게 세요.", "mathperm": "줄 세우기와 뽑기의 차이를 알아요.", "mathpigeon": "가장 운이 나쁜 때를 생각해요.",
         "mathmod": "남은 수로 요일과 시각을 맞혀요.", "mathbase": "0과 1만으로 수를 써요.", "mathxor": "다르면 1, 같으면 0이에요.", "mathrec": "작은 답으로 큰 답을 만들어요.", "mathprob": "얼마나 잘 일어나는지 분수로 나타내요.", "mathgraph": "악수와 한붓그리기를 점과 선으로 풀어요.",
         "mathtree": "가지를 따라 차례대로 방문해요.", "mathpath": "가장 빠른 길과 가장 싼 길을 찾아요.", "mathgame": "끝에서부터 생각해 꼭 이겨요.", "mathpuzzle": "저울, 다리, 물통 퍼즐을 풀어요.", "mathcode": "암호를 풀고 틀린 칸을 찾아요.", "mathflow": "컴퓨터가 되어 한 줄씩 따라가요.",
         "mathcheck7": "영재원처럼 깊이 생각하는 30문제", "mathcheck8": "정보올림피아드 1차 대회처럼 섞인 30문제", "mathcheck9": "도형, 나이, 논리까지 새로운 30문제", "mathcheck10": "길 찾기와 이진수가 많은 새로운 30문제", "mathcheck11": "차근차근 따져 보는 새로운 30문제", "mathcheck12": "그래프와 전략이 많은 새로운 30문제", "stack": "위로 쌓고, 나중에 넣은 것부터 꺼내요.", "queue": "줄을 서고, 먼저 온 것부터 꺼내요.", "tree": "나무처럼 가지를 치고, 빠짐없이 방문해요.", "graph": "점과 선을 잇고, 길을 찾아가요.",
         "pq": "급한 것부터, 가장 작은 것부터 꺼내요.", "linked": "화살표로 이어서 쉽게 끼우고 빼요.", "bsearch": "업다운 게임처럼 반씩 줄여 찾아요.", "mapset": "이름표로 찾고, 같은 것은 하나만 담아요.",
         "stlvector": "크기가 저절로 늘어나는 배열", "stlpair": "두 값을 한 묶음으로 만들기", "stliter": "칸을 하나씩 가리키는 화살표", "stlstack": "쌓고 꺼내기, 줄 서고 나가기", "stldeque": "앞과 뒤, 양쪽으로 넣고 빼기",
         "stlpq": "큰 수부터 저절로 꺼내기", "stlset": "같은 것 없이 차례대로 담기", "stlmap": "이름표를 붙여 담기", "stlsort": "한 줄로 정렬하고 규칙 정하기", "stlalgo": "가장 큰 것, 개수, 뒤집기를 한 줄로",
         "brute": "될 수 있는 것을 모두 해 봐요.", "greedy": "지금 가장 좋은 것을 골라요.", "backtrack": "막히면 되돌아가서 다른 길로 가요.", "divide": "반으로 나누어 풀고 답을 모아요.",
         "dp": "푼 답을 공책에 적어 두고 다시 써요.", "prefix": "뺄셈 한 번으로 구간의 합을 구해요.", "twoptr": "두 손가락으로 구간을 늘리고 줄여요.",
         "dq": "앞뒤로 넣고 빼며 창문 안의 가장 큰 수를 찾아요.", "unionfind": "대장을 찾아 같은 편인지 알아봐요.", "mst": "모든 마을을 가장 적은 돈으로 이어요.", "topo": "먼저 할 일과 나중에 할 일의 차례를 정해요.", "dijkstra": "가장 짧은 길을 찾아요.", "segtree": "숫자가 바뀌어도 구간의 합을 금방 구해요.", "trie": "글자를 따라가며 단어를 찾아요.",
         "floyd": "모든 곳에서 모든 곳까지의 거리표를 만들어요.", "bellman": "0보다 작은 길이 있어도 가장 짧은 길을 찾아요.", "flood": "지도에서 이어진 땅을 세고 미로를 빠져나와요.", "param": "답을 정해 보고 되는지 확인하며 줄여 가요.", "mono": "나보다 큰 첫 번째 수를 빠르게 찾아요.",
         "number": "소수를 한꺼번에 찾고 최대공약수를 구해요.", "compress": "큰 숫자를 작은 번호로 바꿔요.", "sweep": "정렬하고 왼쪽부터 한 번만 훑어요.", "fenwick": "짧은 코드로 구간의 합을 구해요.", "lazy": "쪽지를 붙여 구간에 한꺼번에 더해요.", "lca": "나무에서 두 칸이 처음 만나는 곳을 찾아요.",
         "bitdp": "켜고 끈 모습을 숫자 하나로 적어요.", "rangedp": "짧은 구간부터 답을 늘려 가요.", "treedp": "나무의 아래에서 위로 답을 올려요.", "kmp": "긴 글에서 말을 빨리 찾아요.", "ccw": "꺾이는 방향으로 점과 선 문제를 풀어요.",
         "sort": f"차례대로 줄을 세우는 방법 {len(SORTS)}가지를 움직이는 그림과 C++, 파이썬 코드로 배워요."}
ABOUT.update(THINKABOUT); ABOUT.update(COSABOUT); ABOUT.update(KOIABOUT); ABOUT.update(ADVABOUT); ABOUT.update(IPABOUT)
ABOUT.update({f"pyadv{n}": L["ABOUT"] for n, L in PYADV.items()}); ABOUT.update({f"pyadvcheck{i}": ", ".join(PYADV[n]["NAME"] for n in c) + " 30문제" for i, c in enumerate(PYADVCHECK, 1)})
ABOUT.update(bigo="1초 안에 끝나는지 미리 어림해요.", dp2="배낭 문제와 점점 커지는 수를 더 빨리 풀어요.", bit="0과 1을 자리마다 한꺼번에 계산해요.", matching="사람과 일을 가장 많이 짝지어요.")
def dscards(items):
    out, since = "", []
    for k, n in items:
        ck = "check" in k; d = ABOUT[k] if k in ABOUT else ", ".join(since) + " 30문제"
        since = [] if ck else since + [n] * (k != "sort"); out += f'<li><a href="../{k}/"{" class=ck" if ck else ""}><h2>{n}</h2><p>{d}</p></a></li>'
    return out
f = R / "data" / "index.html"; make("course.html", f, nav=menu("../", "data")); t = f.read_text(encoding="utf-8")
for a, b in (("TITLE", "자료구조"), ("RANGE", "자료구조와 정렬을"), ("왼쪽 위부터 차례대로 배워요. 노란색은 배운 것을 확인하는 문제예요.", "자료구조는 <b>자료를 담고 정리하는 방법</b>이에요. 무엇을 먼저 꺼낼지 정해 두면 문제를 쉽게 풀 수 있어요."),
             ("CARDS", dscards(DATAMENU))):
    assert a in t, a; t = t.replace("{{" + a + "}}" if a.isupper() else a, b)
f.write_text(t, encoding="utf-8", newline="\n")
INTROS = {"stl": ("STL의 vector, set, map을", "STL은 C++에 <b>미리 만들어져 있는 도구 상자</b>예요. 직접 만들지 않아도 한 줄로 쓸 수 있어서 문제를 빨리 풀 수 있어요."),
          "method": ("완전 탐색, 그리디, 동적 계획법을", "알고리즘은 <b>문제를 푸는 방법</b>이에요. 어떤 문제에 어떤 방법을 쓰면 좋을지 하나씩 알아봐요."),
          "adv1": ("누적 합부터 SCC까지 대회에 나오는 알고리즘 15가지를", "알고리즘 대회에서 상을 받고 싶은 친구를 위한 메뉴예요. <b>시작하기 전에</b>부터 차례대로 배워요. 문제마다 <b>사용한 알고리즘, 이유, 적용하는 방법, 빈칸 코드, 정답</b>이 있고 백준과 정올로 바로 갈 수 있어요."),
          "adv2": ("알고리즘이 둘씩 섞인 문제와 모의고사 3회를", "<b>고급 1</b>에서 배운 알고리즘을 섞어서 풀어요. 만점이 안 떠올라도 <b>부분 점수</b>부터 차례로 모으는 방법을 배우고, 마지막에는 시간을 재며 모의고사를 풀어요."),
          "math": ("규칙 찾기, 경우의 수, 이진수, 점과 선, 게임 전략을", "이산수학은 <b>셀 수 있는 것을 다루는 수학</b>이에요. 코딩을 몰라도 배울 수 있어요. 차례대로 배우고 모의고사까지 풀면 <b>영재원</b>과 <b>정보올림피아드 1차 대회</b>를 준비할 수 있어요."),
          "think": ("그림으로 푸는 컴퓨터 사고력 모의고사 10회를", "컴퓨터 사고력은 <b>컴퓨터처럼 차근차근 생각하는 힘</b>이에요. 코딩을 몰라도 그림을 보고 풀 수 있어요. 모의고사마다 30분 동안 푸는 10문제가 있고, 문제마다 <b>힌트 보기</b>와 <b>정답 보기</b>가 있어요."),
          "koi": ("정보올림피아드 1차 대회처럼 푸는 모의고사 5회를", "1차 대회는 <b>생각해서 푸는 1교시</b>와 <b>코딩으로 푸는 2교시</b>로 되어 있어요. 회마다 두 교시를 모두 풀어 볼 수 있어요. 코딩을 아직 배우지 않았으면 1교시부터 도전해요."),
          "koi2": ("정보올림피아드 2차 대회처럼 푸는 모의고사 10회를", "2차 대회는 <b>코딩 문제만 4개</b> 나와요. 1차보다 오래 생각해야 하지만, <b>부분문제</b>마다 점수가 있어서 조금씩 점수를 모을 수 있어요. 1차 모의고사의 2교시를 먼저 풀어 보고 오면 좋아요."),
          "sql": ("그림으로 배우고 바로 실행해 보는 SQL을", "SQL은 <b>자료 창고(데이터베이스)에게 부탁하는 말</b>이에요. 처음부터 쉽게 배우고 직접 실행해 보면서 <b>정보처리기능사 필기와 실기</b>까지 준비해요."),
          "itc": ("청소년 IT경시대회처럼 푸는 모의고사 27회를", "해마다 3월과 9월에 열리는 대회예요. <b>알고리즘</b>, <b>Python</b>, <b>C언어</b> 가운데 나갈 부문을 고르고, <b>초등부</b>, <b>중등부</b>, <b>고등부</b>마다 3회씩 풀어 봐요."),
          "ipw": ("2027년부터 바뀐 정보처리기능사(프로그래밍기능사) 실기를", "2027년부터 실기는 <b>답을 직접 써 넣는 필답형</b>이에요. C언어, 자바, 파이썬 코드 읽기와 SQL 쓰기를 <b>실제 시험처럼 90분</b> 동안 풀어 봐요."),
          "ip": ("정보처리기능사(프로그래밍기능사) 필기를 쉬운 말과", "정보처리기능사는 <b>프로그램을 만드는 기초를 아는지</b> 보는 나라 자격증이에요. 어려운 말도 붕어빵, 도서관, 편지 같은 <b>쉬운 비유</b>로 배우고 문제로 확인해요."),
          "cospro3": ("COS Pro 3급 C++ 시험처럼 푸는 모의고사 10회를", "COS Pro 3급은 <b>C++로 짧은 프로그램을 쓸 수 있는지</b> 보는 자격증 시험이에요. 모의고사마다 50분 동안 10문제를 풀어요. 코드를 바로 실행하고 채점할 수 있고, 끝나면 결과표가 나와요."),
          "cospro": ("COS Pro 2급 C++ 시험처럼 푸는 모의고사 10회를", "COS Pro 2급은 <b>C++의 기초로 간단한 문제를 푸는 힘</b>을 보는 자격증 시험이에요. 모의고사마다 50분 동안 10문제를 풀어요. 코드를 바로 실행하고 채점할 수 있어요."),
          "cospro3py": ("COS Pro 3급 파이썬 시험처럼 푸는 모의고사 10회를", "COS Pro 3급은 <b>파이썬으로 짧은 프로그램을 쓸 수 있는지</b> 보는 자격증 시험이에요. 모의고사마다 50분 동안 10문제를 풀어요. 코드를 바로 실행하고 채점할 수 있고, 끝나면 결과표가 나와요."),
          "cospro2py": ("COS Pro 2급 파이썬 시험처럼 푸는 모의고사 10회를", "COS Pro 2급은 <b>파이썬의 기초로 간단한 문제를 푸는 힘</b>을 보는 자격증 시험이에요. 모의고사마다 50분 동안 10문제를 풀어요. 코드를 바로 실행하고 채점할 수 있고, 끝나면 결과표가 나와요."),
          "pyadv": ("C++를 배운 학생을 위한 파이썬(고급) 18차시를", "C++의 기초를 배운 학생을 위한 수업이에요. 이미 아는 것은 빼고 <b>파이썬에서 새로 배울 것만</b> 차례대로 담았어요. 코드를 바로 실행하고 채점할 수 있어요. 노란색은 배운 것을 확인하는 문제예요."),
          "contest": ("덱, 다익스트라, 세그먼트 트리를", "대회에 나오는 <b>조금 어려운 도구</b>들이에요. 자료구조와 알고리즘을 먼저 배우고 오면 훨씬 쉬워요.")}
for k, (m, n) in DSC.items():
    f = R / k / "index.html"; make("course.html", f, nav=menu("../", k)); t = f.read_text(encoding="utf-8")
    for a, b in (("{{TITLE}}", n), ("{{RANGE}}", INTROS[k][0]), ("왼쪽 위부터 차례대로 배워요. 노란색은 배운 것을 확인하는 문제예요.", INTROS[k][1]), ("{{CARDS}}", dscards(m))): assert a in t, a; t = t.replace(a, b)
    if k.startswith("cospro"): a = "</ul>\n</div></body>"; assert a in t; t = t.replace(a, "</ul>\n" + rd({"cospro3py": "cospy/3", "cospro2py": "cospy/2"}.get(k, k) + "/about.html") + "</div></body>")
    if k == "pyadv":      # 별 모으기
        plan = ",".join(f"{x}:{30 if 'check' in x else 9}" for x, _ in m); a = '<ul class="cards">'; assert a in t
        t = t.replace(a, '<style>.stars{display:flex;gap:18px;align-items:center;background:#fff9e0;border-radius:22px;padding:14px 22px;margin:18px 0 0}.stars p{margin:0}.stars>div{flex:1}.bar{height:16px;border-radius:99px;background:#fff;box-shadow:inset 0 0 0 2px #f3dc8c;overflow:hidden;margin:6px 0}.bar i{display:block;height:100%;background:#ffc21a}.cards .st1{color:#8a5a00;font-weight:700}</style><div class="stars" id="star"></div>\n' + a).replace("</body>", "<script>" + rd("pyadv/course.js").replace("{{PLAN}}", plan) + "</script></body>")
    if k == "koi2": a = "</ul>\n</div></body>"; assert a in t; t = t.replace(a, "</ul>\n" + rd("koi2/about.html") + "</div></body>")
    if k == "itc": a = "</ul>\n</div></body>"; assert a in t; t = t.replace(a, "</ul>\n" + rd("itc/about.html") + "</div></body>")
    if k == "koi": a = "</ul>\n</div></body>"; assert a in t; t = t.replace(a, "</ul>\n" + rd("koi/about.html") + "</div></body>")
    if k in ("ip", "ipw", "sql"): a = "</ul>\n</div></body>"; assert a in t; t = t.replace(a, "</ul>\n" + rd(k + "/about.html") + "</div></body>")
    f.write_text(t, encoding="utf-8", newline="\n")

for no in NEED:
    f = R / str(no) / "index.html"; t = f.read_text(encoding="utf-8"); assert t.count('<section id="s1">') == 1, no
    f.write_text(t.replace('<section id="s1">', needbox(no) + '<section id="s1">'), encoding="utf-8", newline="\n")

# 첫 화면의 검색: 메뉴, 수업, 확인문제, 대회문제를 [주소, 이름, 메뉴, 소개, 다른 낱말, 확인문제인지]로 모은다. 다른 낱말은 src/find.txt
WORDS = {}
for l in rd("find.txt").strip().split("\n"):
    if l[0] == "#": continue
    k, v = l.split(" = "); own = k.lstrip("*")
    ks = [x for x in ([own, "c" + own, "py" + own, "jb" + own] if k[0] == "*" else [own]) if x in NAMES or x in dict(TOP)]; assert ks, own
    for x in ks: WORDS[x] = (WORDS.get(x, "") + " " + v).strip()
strip = lambda s: html.unescape(re.sub(r"<.*?>", "", s))
def findlist():
    out = [(k, n, "메뉴", "", WORDS.get(k, ""), 0) for k, n in TOP]
    for c, (M, label) in sorted(COURSE.items(), key=lambda x: [k for k, _ in TOP].index(x[0])):
        since = []
        for k, n in M:
            if "check" in k and k not in ABOUT: d = ", ".join(since) + " 30문제"; since = []
            else: d = ABOUT.get(k) or INTRO.get(k) or (SORTS[k[4:]]["CARD"] if k[4:] in SORTS and k[:4] == "sort" else "명령어 한 줄로 정렬하기" if k == "sortuse" else ""); since += [n] if "notepad" not in k and k != "sort" else []
            out.append((k, n, label, strip(d), WORDS.get(k, ""), int("check" in k)))
    out += [(p["name"], f'{p["title"]} ({p["site"]})', AV.NAME[int(p["name"][3])], p["algo"] + " · " + p["first"], p["site"].split()[1], 0) for p in ADVPAGES if "unit" in p]
    return out + [(str(no), a, "대회문제", strip(b) + " (" + ", ".join(NAMES[x] for x in NEED[no]) + ")", str(no), 0) for no, (a, b) in KOI.items()]
# 에이스(AICE) 퓨처 2급 모의고사: 블록을 끼우고 실행하는 한 쪽짜리. 원본은 클로드/aice-future2/src, 여기는 복사본(src/aice/)
AICECSS = """.top{max-width:1180px;margin:0 auto;padding:22px 16px 0}.brand{font:400 19px/1.75 Jua,"Malgun Gothic",sans-serif;color:var(--ink);text-decoration:none;display:inline-block;padding:6px 0}
.menu{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0 0}.menu a{font:400 20px/1.3 Jua,"Malgun Gothic",sans-serif;background:#fff;color:var(--ink);text-decoration:none;border-radius:14px;padding:11px 22px}.menu a:hover{background:#ffd84d}.menu a[aria-current]{background:#1668c7;color:#fff}
@media(max-width:520px){.menu{gap:6px}.menu a{font-size:18px;padding:12px}}
"""
(R / "aice2").mkdir(exist_ok=True)
(R / "aice2" / "index.html").write_text('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n<title>에이스 퓨처 2급 모의고사 - 명문코딩컴퓨터학원</title>\n<meta name="description" content="초등학생을 위한 에이스(AICE) 퓨처 2급 연습 모의고사 3회, 24문제. 블록을 끼우고 바로 실행해 봐요.">\n'
    + FONT + "<style>" + rd("aice/style.css") + AICECSS + '</style></head><body><header class="top"><a class="brand" href="../">명문코딩컴퓨터학원 알고리즘 교실</a>\n' + menu("../", "aice2") + '</header>\n<main id="app"></main><div id="toast" role="status"></div>\n<script>' + rd("aice/engine.js") + rd("aice/data.js") + rd("aice/real.js") + rd("aice/ui.js") + "</script></body></html>\n", encoding="utf-8", newline="\n")
# 에이스 퓨처 2급 준비 수업: 코디니가 처음인 초등학생용. 원본은 클로드/aice-lesson/src, 여기는 복사본(src/aicelesson/)
(R / "aice2class").mkdir(exist_ok=True)
(R / "aice2class" / "index.html").write_text('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n<title>에이스 퓨처 2급 준비 수업 - 명문코딩컴퓨터학원</title>\n<meta name="description" content="코디니를 처음 하는 초등학생을 위한 에이스(AICE) 퓨처 2급 준비 수업 10번. 반짝이는 곳을 따라 블록을 끼워 봐요.">\n'
    + FONT + "<style>" + rd("aice/style.css") + rd("aicelesson/lesson.css") + AICECSS + '</style></head><body><header class="top"><a class="brand" href="../">명문코딩컴퓨터학원 알고리즘 교실</a>\n' + menu("../", "aice2class") + '</header>\n<main id="app"></main><div id="toast" role="status"></div>\n<script>const MOCK="../aice2/";' + rd("aice/engine.js") + rd("aicelesson/data.js") + rd("aice/real.js") + rd("aicelesson/ui.js") + "</script></body></html>\n", encoding="utf-8", newline="\n")
# 코딩 길잡이(회원가입, 단계 안내, 선생님 화면). 원본은 클로드/나의학습길, 여기는 복사본(src/path/)
(R / "path").mkdir(exist_ok=True)
# 모든 쪽의 맨 윗줄: 학원 이름, "홈으로", 오른쪽에 회원가입과 로그인(로그인하면 숨는다). 모양은 src/home.html
BRAND = '<a class="brand" href="../">명문코딩컴퓨터학원 알고리즘 교실</a>'
HOMEBTN = '<a class="mc-btn tohome" href="../"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11.500 12 4l9 7.500M6 10v10h12V10" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>홈으로</a>'
AUTH = lambda up: f'<span class="mc-auth"><a class="mc-btn mc-new" href="{up}path/?join">회원가입</a><a class="mc-btn mc-in" href="{up}path/?login">로그인</a></span>'
def bar(*parts): return rd("home.html").strip() + '<div class="mc-bar">' + "".join(parts) + "</div>"
# 모든 쪽의 맨 아래 학원 안내(로고, 전화). 모양과 내용은 src/foot.html
def foot(t, up, seen=""):
    a, b, c = t.rpartition("</body>"); return a + seen + rd("foot.html").strip().replace("{{UP}}", up) + b + c if b else t
# 수업과 확인문제 끝의 "다 봤어요" 버튼: 코딩 길잡이(path/)로 가서 이어서 안내한다. 로그인한 학생에게만 보인다
GUIDE = json.loads(re.search(r"DATA\s*=\s*(\{.*\})", rd("path/data.js"), re.S)[1])["paths"]
STEP = {k: kind for p in GUIDE.values() for v in p for kind in ("lesson", "check") for k, _ in v[kind] if k not in dict(TOP)}
def seen(k): return f'<div class="mc-seen"><a class="mc-btn" href="../path/?seen={k}">{"다 풀었어요!" if STEP[k] == "check" or "check" in k else "다 봤어요!"} 코딩 길잡이로 →</a></div>' if k in STEP else ""
# 큰 메뉴는 단추 하나로 접어 둔다. 첫 화면과 코딩 길잡이는 그대로
def fold(t):
    m = re.search(r'<nav class="menu" aria-label="메뉴">.*?</nav>', t, re.S); now = m and re.search(r'aria-current[^>]*>([^<]+)<', m[0])
    return t[:m.start()] + f'<details class="mc-menu"><summary class="mc-btn">전체 메뉴{f" <small>지금: {now[1]}</small>" if now else ""}</summary>{m[0]}</details>' + t[m.end():] if m else t
for p in sorted((S / "path").iterdir()):
    t = p.read_text(encoding="utf-8").replace("<!--MENU-->", menu("../", "path"))      # index.html의 윗줄과 아랫줄은 맨 끝에서 다른 쪽과 함께 넣는다
    if p.suffix == ".html" and p.name != "index.html": t = foot(t.replace(BRAND, bar(BRAND, HOMEBTN)), "../")
    (R / "path" / p.name).write_text(t, encoding="utf-8", newline="\n")
f = R / "index.html"; t = f.read_text(encoding="utf-8")
f.write_text(t.replace("{{FINDLIST}}", json.dumps(findlist(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")).replace("{{FINDJS}}", rd("find.js")), encoding="utf-8", newline="\n")

# 브라우저가 예전 페이지를 10분쯤 기억해서 메뉴가 옛날 모습으로 보이는 일을 막는다.
# 사이트 안의 링크마다 판 번호를 붙이면, 내용을 고칠 때마다 번호가 바뀌어 새 페이지를 받아 온다.
VER = hashlib.md5(b"".join(p.read_bytes() for p in sorted([*(p for p in S.rglob("*.*") if "__pycache__" not in p.parts), *R.glob("pgzero/*/*.*"), R / "build.py"]))).hexdigest()[:8]
# 파이게임 제로 실행기: 그림 크기, 색 이름, 소리 이름을 앞에 붙여 한 파일로 만든다
size = lambda f: struct.unpack(">II", f.read_bytes()[16:24])
IMGS = {f.stem: size(f) for f in sorted((R / "pgzero/images").glob("*.png"))}; SNDS = [f.stem for f in sorted((R / "pgzero/sounds").glob("*.wav"))]
def fillin(s, **v): return re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]] if m[1] in v else m[0], s)
def engine(out, prelude, mode, easy, pack):
    t = fillin(rd("pz/engine.js"), PAINT=rd("pz/paint.js").rstrip(), FIND=rd("js/find.js").rstrip(), EASY=rd(easy).rstrip(), PACK=rd(pack).rstrip())
    (R / out).mkdir(exist_ok=True); (R / out / "engine.js").write_text(fillin(t, PRELUDE=json.dumps(prelude, ensure_ascii=False), JSMODE=mode, IMGS=json.dumps(IMGS), SNDS=json.dumps(SNDS), VER=VER), encoding="utf-8", newline="\n")
engine("pgzero", f"IMAGES={IMGS}\nCOLORS={json.loads(rd('pz/colors.json'))}\nSOUNDS={SNDS}\n" + rd("pz/engine.py"), "false", "pz/easy.js", "pz/pack.js")
# 자바스크립트 게임 도구: 사이트의 실행기에도 들어가고, 내려받는 꾸러미에는 tool.js로 들어간다
core = fillin(rd("js/core.js"), IMGS=json.dumps(IMGS), SNDS=json.dumps(SNDS), COLS=rd("js/colors.txt").strip())
engine("jsgame", core, "true", "js/easy.js", "js/pack.js")
esc_js = "const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');\n"
(R / "jsgame" / "tool.js").write_text(core + f"(()=>{{\nconst IMGS={json.dumps(IMGS)},SNDS={json.dumps(SNDS)};\n" + esc_js + rd("pz/paint.js") + rd("js/easy.js") + rd("js/play.js") + "})();\n", encoding="utf-8", newline="\n")
(R / "jsgame" / "start.html").write_text(rd("js/start.html"), encoding="utf-8", newline="\n")
GUARD = '<meta charset="utf-8">' + rd("guard.html").strip()      # 복사 막기. 원본은 클로드/site-guard/guard.html
# 로그인(코딩 길잡이)한 학생만 메뉴와 수업 링크를 누를 수 있다. 표시는 쿠키 lp-in (src/path/core.js의 pass)
GATE = lambda f: "<script>" + rd("gate.js").strip().replace("{{ROOT}}", "./" if f.parent == R else "../") + "</script>"
for f in [R / "index.html", *(p for p in R.glob("*/index.html") if p.parent != S)]:
    f.write_text(re.sub(r'href="((?:\.\.?/)(?:\w+/)?|\w+/)"', rf'href="\1?v={VER}"', foot((lambda t: t if f.parent == R or f.parent.name == "path" else fold(t))(f.read_text(encoding="utf-8")), "./" if f.parent == R else "../", seen(f.parent.name)).replace("{{VER}}", VER).replace('<meta charset="utf-8">', GUARD + GATE(f), 1).replace(BRAND, bar(BRAND, HOMEBTN, AUTH("../")), 1).replace("<!--TOPBAR-->", bar(AUTH("./")), 1)), encoding="utf-8", newline="\n")
