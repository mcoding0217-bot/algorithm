"""COS Pro 3급·2급(파이썬) 모의고사 문제를 읽는다. 문제 파일은 3/<회>.txt와 2/<회>.txt, 회마다 10문제.
3급은 완성형(w) 5와 부분형(b) 5, 2급은 함수 작성(w) 2, 빈칸(b) 4, 한 줄 고치기(f) 4
== 제목 | 종류 | 무엇을 묻는지      다음 줄부터 @ 앞까지가 이야기. 마지막 문장(END)은 저절로 붙는다
3급: @in 입력 설명(줄마다 한 항목) / @out 출력 설명 / @ex 입력 => 출력 :: 설명 / @test 입력 ; 입력 ...(화면에 안 보이는 채점용). 값 안의 " / "는 줄 바꿈
2급: @param 이름: 설명 / @lim 더 알릴 조건 / @ret 돌려줄 값 / @ex 값 => 답 :: 설명 / @test 값 ; 값 ... 값과 답은 파이썬 모양으로 쓴다
@code 정답 코드. 빈칸은 ⟦정답⟧, 고칠 줄은 `틀린 줄 #~ 바른 줄`
@hint 힌트 / @sol 풀이(|로 문단). `코드`는 코드 글꼴이 된다
@py 답을 따로 구해 보는 파이썬 식. 3급은 입력을 공백으로 나눈 값(수는 정수로)을 받고, raw가 앞에 있으면 입력을 글자 그대로 받는다. 2급은 매개변수를 받는다"""
import html, pathlib, re
D = pathlib.Path(__file__).resolve().parent
KIND = {3: {"w": "완성형", "b": "부분형"}, 2: {"w": "함수 작성", "b": "빈칸 채우기", "f": "한 줄 고치기"}}
END = {(3, "w"): "이렇게 동작하는 프로그램을 작성해 주세요.", (2, "w"): "이렇게 동작하는 <code>solution</code> 함수를 작성해 주세요.", "b": "프로그램이 올바르게 동작하도록 빈칸을 채워 주세요.", "f": "<b>한 줄만</b> 고쳐서 코드가 바르게 동작하도록 해 주세요."}
TAIL = "# 예제를 실행해 보는 코드예요. 고쳐도 채점에는 상관없어요."
e = lambda s: html.escape(s, quote=False)
nl = lambda s: s.strip().replace(" / ", "\n")
def text(s): return re.sub("`(.*?)`", lambda m: "<code>" + e(m[1]).replace("|", "&#124;") + "</code>", s)
def codes(src, kind, lv, ans):      # (처음 코드, 정답 코드, 정답을 칠한 HTML)
    if kind == "b": return re.sub("⟦.*?⟧", "@@@", src), re.sub("[⟦⟧]", "", src), e(src).replace("⟦", "<mark>").replace("⟧", "</mark>")
    if kind == "f":
        assert src.count(" #~ ") == 1; m = re.search(r"^( *)(.*?) #~ (.*)$", src, re.M)
        return src.replace(m[0], m[1] + m[2]), src.replace(m[0], m[1] + m[3]), e(src).replace(e(m[0]), f"{m[1]}<mark>{e(m[3])}</mark>")
    if lv == 3: return "# 여기에 코드를 작성해 주세요.\n", src, e(src)
    head = re.search(r"^def solution\(.*\):$", src, re.M)[0]
    return f"{head}\n    answer = {type(ans)()!r}\n    # 여기에 코드를 작성해 주세요.\n\n    return answer\n".replace("''", '""'), src, e(src)
def exam(lv, i):
    out = []
    for b in re.split(r"^== ", (D / str(lv) / f"{i}.txt").read_text(encoding="utf-8"), flags=re.M)[1:]:
        head, b = b.split("\n", 1); name, kind, tag = head.split(" | "); f = re.split(r"^@(in|out|param|lim|ret|ex|test|code|hint|sol|py)\b[ \n]", b, flags=re.M)
        q = {"n": name, "k": kind, "t": tag, "q": f[0].strip(), "ps": [], "ex": [], "lim": "", "lv": lv}; tests = []
        q["q"] += ("\n" if q["q"].endswith(">") else " ") + END.get((lv, kind), END.get(kind))
        for key, v in zip(f[1::2], f[2::2]):
            v = v.strip()
            if key == "in": q["ps"] = v.split("\n")
            elif key == "param": q["ps"].append(v.split(": ", 1))
            elif key == "ex": a, r = v.split(" => ", 1); r, w = r.split(" :: ", 1); q["ex"].append([nl(a), nl(r), w] if lv == 3 else [a, r, w])
            elif key == "test": tests += [nl(x) if lv == 3 else x.strip() for x in v.split(" ; ")]
            else: q[key] = v
        q["s"], q["a"], q["m"] = codes(q.pop("code") + "\n", kind, lv, None if lv == 3 else eval(q["ex"][0][1])); q["ret"] = q.get("ret") or q.pop("out")
        q["main"] = "" if lv == 3 else f"\n{TAIL}\n" + "".join(f'print("예제 {j}의 결과:", solution({a}))\n' for j, (a, *_) in enumerate(q["ex"], 1))
        q["d"] = [x[0] for x in q["ex"]] + tests; q["hint"], q["sol"] = text(q["hint"]), text(q["sol"]); out.append(q)
    assert "".join(q["k"] for q in out) == {3: "wwwwwbbbbb", 2: "wwbbbbffff"}[lv], (lv, i)
    return out
def want(q):      # 채점할 답. 파이썬 식으로 따로 구한다(test.py가 정답 코드와 견준다)
    if q["lv"] == 2: f = eval(q["py"]); return [repr(f(*eval(f"({x},)"))) for x in q["d"]]
    raw = q["py"].startswith("raw "); f = eval(q["py"][4 * raw:])
    return [str(f(x) if raw else f(*(int(t) if re.fullmatch(r"-?\d+", t) else t for t in x.split()))) for x in q["d"]]
