"""청소년 IT경시대회 모의고사의 Python·C언어 문제: src/itc/py1~3.txt, c1~3.txt (한 파일이 한 회의 초·중·고)
# <낼 곳> | <갈래> | <주제>     낼 곳은 e(초) m(중) h(고)를 붙여 쓴다. 실제 대회처럼 한 문제를 여러 부에 함께 낸다
? 질문 (없으면 "실행 결과"를 묻는다)
< 입력 (줄바꿈은 \\n)
> 목표 출력. 이 줄이 있으면 코드의 □에 보기를 하나씩 넣었을 때 이 출력이 나오는 것이 답
코드 (C언어에서 -- 줄 뒤는 main 안에 들어간다. -- 가 없으면 모두 main 안)
= 보기 다섯 개를 " | "로 나눔. 이 줄이 없으면 단답형. *로 시작하는 보기가 있으면 그것이 답(실행하지 않는 문제)
~ 풀이
답은 check.py가 코드를 실제로 돌려 ans.json에 적는다"""
import hashlib, json, pathlib, random, re
D = pathlib.Path(__file__).resolve().parent
KIND = {"py": {"B": "값과 연산자", "L": "조건과 반복", "A": "리스트와 문자열", "F": "함수와 재귀", "P": "클래스와 여러 문법"},
        "c": {"B": "값과 연산자", "L": "조건과 반복", "A": "배열과 문자열", "F": "함수와 재귀", "P": "포인터와 구조체"}}
LANG = {"py": "Python", "c": "C언어"}
PTS = [10] * 10 + [13] * 10 + [15] * 10 + [20, 20, 25, 25, 30]; assert sum(PTS) == 500
ORDER = {"e": ("e", "em", "emh"), "m": ("em", "emh", "m", "mh"), "h": ("emh", "mh", "h")}
NEED = {"e": 12, "em": 10, "emh": 8, "m": 2, "mh": 10, "h": 12, "e!": 2, "em!": 3, "mh!": 2, "h!": 3}
def wrap(code):      # C언어 코드에 머리와 main을 붙인다
    top, _, body = code.partition("\n--\n") if "\n--\n" in code else ("", "", code)
    s = "#include <stdio.h>\n"
    if re.search(r"\b(malloc|calloc|free|abs|qsort|atoi)\(", code): s += "#include <stdlib.h>\n"
    if re.search(r"\b(str\w+|mem\w+)\(", code): s += "#include <string.h>\n"
    return s + "\n" + (top.strip("\n") + "\n\n" if top else "") + "int main() {\n" + "\n".join("    " + l if l.strip() else "" for l in body.strip("\n").split("\n")) + "\n    return 0;\n}"
def load(lang, r):
    out = []
    for no, part in enumerate(re.split(r"^# ", (D / f"{lang}{r}.txt").read_text(encoding="utf-8"), flags=re.M)[1:], 1):
        head, *ls = part.rstrip().split("\n"); lv, c, t = head.split(" | "); q = {"no": no, "lv": lv, "c": c, "t": t, "q": "", "in": "", "goal": "", "o": [], "w": ""}; code = []
        assert c in "BLAFP", head
        for l in ls:
            if l[:2] in ("? ", "< ", "> ", "= ", "~ "):
                k = {"?": "q", "<": "in", ">": "goal", "=": "o", "~": "w"}[l[0]]; v = l[2:]; q[k] = v.split(" | ") if k == "o" else v.replace("\\n", "\n") if k in ("in", "goal") else v
            else: code.append(l)
        q["star"] = [o[1:] for o in q["o"] if o[0] == "*" and o != "*"] if not code or q["q"] and not q["goal"] and any(o[0] == "*" for o in q["o"]) else []
        if q["star"]: q["o"] = [o[1:] if o[1:] in q["star"] else o for o in q["o"]]
        code = "\n".join(code).strip("\n"); q["code"] = wrap(code) if lang == "c" and code else code; assert q["w"], head
        assert not q["o"] or len(q["o"]) == 5 == len(set(q["o"])), (lang, r, no, q["o"])
        q["key"] = hashlib.sha1("\0".join([q["code"], q["in"], q["goal"], *q["o"]]).encode()).hexdigest()[:14]; out.append(q)
    return out
num = lambda s: re.fullmatch(r"-?\d+(\.\d+)?", s)
def exam(lang, lv, r, ans=None):
    ans = ans or json.loads((D / "ans.json").read_text(encoding="utf-8")); qs = load(lang, r); n = {}
    for q in qs: k = q["lv"] + ("" if q["o"] else "!"); n[k] = n.get(k, 0) + 1
    assert n == NEED, (lang, r, n)
    at = lambda q: ORDER[lv].index(q["lv"]); L = sorted((q for q in qs if lv in q["lv"]), key=lambda q: (not q["o"], at(q), q["no"])); assert len(L) == 35; out = []
    for i, q in enumerate(L):
        a = ans[q["key"]]; o = list(q["o"])
        if o:
            last = [x for x in o if x == "에러 발생"]; o = [x for x in o if x not in last]
            if all(map(num, o)): o.sort(key=float)
            else: random.Random(q["key"]).shuffle(o)
            o += last
        ask = q["q"] or ("다음 프로그램의 □에 넣었을 때 실행 결과가 <code>" + q["goal"] + "</code>인 것은 무엇인가요?" if q["goal"] else "다음 프로그램에 아래 값을 입력했을 때 실행 결과는 무엇인가요?" if q["in"] else "다음 프로그램의 실행 결과는 무엇인가요?")
        tick = lambda s: re.sub("`(.*?)`", lambda m: "<code>" + m[1].replace("&", "&amp;").replace("<", "&lt;") + "</code>", s)
        out.append({"n": q["t"], "p": PTS[i], "c": q["c"], "q": tick(ask), "s": q["code"], "i": q["in"], "x": o, "r": a, "w": tick(q["w"].replace("{ans}", a))})
    return out
