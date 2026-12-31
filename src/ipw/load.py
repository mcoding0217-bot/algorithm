"""정보처리기능사(실기) 모의고사: 답을 직접 써 넣는 필답형. 문제는 src/ipw/<회>.txt(회마다 20문제, 5점씩)
  "# 1"은 그 아래가 1단원 / "? 문제" / "- 설명" 여러 줄 / "@표이름"과 "|a|b|" / "`언어" 다음 줄부터 코드(①②는 빈칸)
  언어 뒤의 #: 잘못된 줄 찾기(줄 번호를 보여 줌), !: 답이 나온 줄의 수, -: 표 없이 돌리기
  "& 실행 결과"(화면에도 보여 줌, \\n은 줄 바꿈) / "> 종류 이름: 답 ;; 이것도 맞는 답" 한 칸에 한 줄 / "= 풀이"
  종류: o 출력, w 낱말, n 줄 번호, c C·자바 코드, p 파이썬 코드, q SQL. "% 확인 SELECT => 결과"는 test.py만 쓰고, "% -"는 돌려 볼 수 없다는 표시"""
import importlib.util, pathlib, re
D = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("ipload_w", D.parent / "ip" / "load.py"); IL = importlib.util.module_from_spec(_s); _s.loader.exec_module(IL)
UNITS = ["C언어(구조적 프로그래밍)", "자바(객체지향)", "파이썬(스크립트)", "언어 특성과 라이브러리", "SQL 활용", "SQL 작성"]
KIND = {"o": "출력 결과", "w": "답", "q": "SQL 문", "c": "답", "p": "답", "n": "답"}
nl = lambda s: s.replace("\\n", "\n")
def exam(n):
    Q, unit = [], 0
    for ch in re.split(r"(?m)^(?=\? |# \d)", (D / f"{n}.txt").read_text(encoding="utf-8").strip() + "\n"):
        ls = ch.rstrip("\n").split("\n")
        if not ch.strip(): continue
        if ls[0].startswith("# ") and re.fullmatch(r"# \d", ls[0]): unit = int(ls[0][2:]); continue
        q = {"q": ls[0][2:], "u": unit, "lang": "", "flag": "", "src": "", "tabs": {}, "out": None, "a": [], "check": None}; notes, i = [], 1
        while i < len(ls):
            l = ls[i]; i += 1
            if l[0] == "-": notes.append(l[2:])
            elif l[0] == "@":
                rows = []
                while i < len(ls) and ls[i].startswith("|"): rows.append(ls[i]); i += 1
                q["tabs"][l[1:]] = rows
            elif l[0] == "`":
                m = re.fullmatch(r"`(\w+)([#!-]?)", l); q["lang"], q["flag"] = m[1], m[2]; src = []
                while not re.match(r"& |> [a-z]", ls[i]): src.append(ls[i]); i += 1
                q["src"] = "\n".join(src)
            elif l[:2] == "& ": q["out"] = nl(l[2:])
            elif l[:2] == "> ":
                m = re.fullmatch(r"> ([owncpq]) ?([^:]*): (.*)", l); assert m, l
                q["a"].append({"k": m[1], "n": m[2] or KIND[m[1]], "a": [nl(x) for x in m[3].split(" ;; ")]})
            elif l[:2] == "% ": q["check"] = None if l == "% -" else [nl(x) for x in l[2:].split(" => ")]; q["hand"] = l == "% -"
            elif l[:2] == "= ": q["w"] = l[2:]
            else: raise SystemExit(f"{n}회: 모르는 줄 {l}")
        assert q["a"] and len(q["a"]) in (1, 2) and "w" in q, ch
        b = "<ul>" + "".join(f"<li>{IL.rich(x)}</li>" for x in notes) + "</ul>" if notes else ""
        b += "".join(f'<p class="tn">&lt;{t}&gt; 테이블</p>' + IL.table(r) for t, r in q["tabs"].items())
        if q["src"]:
            c = [IL.esc(x) for x in q["src"].split("\n")]
            if q["flag"] == "#": c = [f'<i class="ln">{k}</i>{x}' for k, x in enumerate(c, 1)]
            b += f'<p class="tn">{IL.LANG[q["lang"]]}</p><pre tabindex="0"><code>' + re.sub("([①②])", r'<b class="bk">\1</b>', "\n".join(c)) + "</code></pre>"
        if q["out"] is not None: b += f'<p class="tn">{"바른 " if q["flag"] == "#" else ""}실행 결과</p><pre class="rs"><code>{IL.esc(q["out"])}</code></pre>'
        q["b"] = b; Q.append(q)
    assert len(Q) == 20 and [q["u"] for q in Q] == sorted(q["u"] for q in Q), n
    return Q
def public(Q): return [{"q": q["q"].replace("&lt;", "‹").replace("&gt;", "›"), "b": q["b"], "u": q["u"], "w": IL.rich(q["w"]), "a": q["a"]} for q in Q]
