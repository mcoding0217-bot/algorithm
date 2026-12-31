"""SQL 메뉴: 수업 src/sql/sql*.txt는 src/ip/load.py의 형식에 두 가지를 더했다
  "▶ SQL"은 바로 실행해 보는 칸(\\n은 줄 바꿈)
  "== 실습"의 미션: "? 할 일" / "> 정답 ;; 다른 정답" / "& 꼭 쓸 말, 꼭 쓸 말" / "% 확인 SELECT"(자료나 표를 바꾸는 미션) / "~ 힌트"
필기 대비는 a1·a2.txt(형식은 src/ip/load.py), 실기 대비는 p1·p2.txt(형식은 src/ipw/load.py). 실습에 쓰는 표는 아래 TABLES"""
import html, importlib.util, pathlib, re
D = pathlib.Path(__file__).resolve().parent
def mod(name, f): s = importlib.util.spec_from_file_location(name, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
IL = mod("ipload_s", D.parent / "ip" / "load.py"); IW = mod("ipwload_s", D.parent / "ipw" / "load.py")
IW.D = D; IW.UNITS = ["SELECT와 조건", "세고 묶기", "조인과 서브쿼리", "집합 연산과 자료 고치기", "테이블·뷰·인덱스", "권한과 트랜잭션"]
TABLES = {"학생": ("번호 INT PRIMARY KEY, 이름 VARCHAR(10), 반 INT, 키 INT, 취미 VARCHAR(10)", [(1, "민지", 1, 142, "독서"), (2, "서연", 2, 138, "축구"), (3, "도윤", 2, 151, "게임"), (4, "하준", 1, 145, None), (5, "지우", 3, 138, "독서"), (6, "김하늘", 3, 149, "축구"), (7, "김별", 1, 135, "그림"), (8, "유나", 3, 155, None)]),
          "책": ("번호 INT PRIMARY KEY, 제목 VARCHAR(20), 종류 VARCHAR(10), 값 INT", [(1, "별나라 여행", "동화", 9000), (2, "공룡 대백과", "과학", 15000), (3, "김치의 비밀", "요리", 12000), (4, "로봇 친구", "동화", 11000), (5, "우주 탐험", "과학", 18000), (6, "수학 놀이", "학습", 8000)]),
          "대출": ("번호 INT PRIMARY KEY, 학생번호 INT, 책번호 INT, 날수 INT", [(1, 1, 2, 3), (2, 1, 4, 7), (3, 2, 2, 5), (4, 3, 5, 10), (5, 5, 1, 2), (6, 6, 2, 4), (7, 3, 4, 1)])}
lit = lambda v: "NULL" if v is None else f"'{v}'" if isinstance(v, str) else str(v)
SEED = "".join(f"CREATE TABLE {t} ({c});INSERT INTO {t} VALUES {','.join('(' + ','.join(map(lit, r)) + ')' for r in R)};" for t, (c, R) in TABLES.items())
VIEW = '<details class="dbv"><summary>실습에 쓰는 표 보기 (학생, 책, 대출)</summary><div class="dbt">' + "".join(f'<div><p class="tn">&lt;{t}&gt; 테이블</p>' + IL.table(["|" + "|".join(x.split()[0] for x in c.split(", ")) + "|"] + ["|" + "|".join("NULL" if v is None else str(v) for v in r) + "|" for r in R]) + "</div>" for t, (c, R) in TABLES.items()) + "</div></details>"
NAMES = "sqlwhat sqlselect sqlwhere sqlorder sqlfunc sqlgroup sqljoin sqlsub sqlset sqldml sqlddl sqlview sqldcl sqlpad".split()
class Text:      # 바꾼 글을 IL.lesson에 파일처럼 건네준다
    def __init__(s, t): s.t = t
    def __truediv__(s, _): return s
    def read_text(s, encoding=None): return s.t
def lesson(name):
    """(제목, 소개, 머리 그림, 본문, 낱말, 퀴즈, 미션)"""
    t = (D / f"{name}.txt").read_text(encoding="utf-8").replace("\r\n", "\n").strip(); M = []
    m = re.search(r"(?ms)^== 실습\n(.*?)(?=^== )", t)
    if m:
        for ch in re.split(r"(?m)^\? ", m[1])[1:]:
            q, *ls = ch.strip().split("\n"); d = {"q": IL.rich(q), "need": []}
            for l in ls:
                k, x = l[0], l[2:]
                if k == ">": d["a"] = x.split(" ;; ")
                elif k == "&": d["need"] = x.split(", ")
                elif k == "%": d["c"] = x
                elif k == "~": d["h"] = x
                else: raise SystemExit(name + ": " + l)
            assert {"a", "h"} <= set(d), (name, q); M.append(d)
        t = t[:m.start()] + f'== 실습: 직접 써 봐요\nSQL을 쓰고 <b>실행하기</b>를 누르면 바로 채점해 줘요. 답이 여러 가지일 수 있어요. 결과가 같으면 맞아요!\n{VIEW.replace("<details", "<div><details", 1)}</div>\n<div id="ms"></div>\n' + t[m.end():]
    n = 0
    def box(m):
        nonlocal n; n += 1; s = m[1].replace("\\n", "\n")
        return f'<div class="try" data-s="{html.escape(s).replace(chr(10), "&#10;")}"></div>' + (f"\n<div>{VIEW}</div>" if n == 1 and name != "sqlwhat" else "")
    t = re.sub(r"(?m)^▶ (.*)$", box, t); pad = "== 퀴즈" not in t
    if pad: t += "\n== 퀴즈\n" + "".join(f"? {i}\n> a ;; b ;; c ;; d\n= x\n" for i in range(4))
    IL.D = Text(t); r = IL.lesson(name); return (*r[:5], [] if pad else r[5], M)
