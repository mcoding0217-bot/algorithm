"""COS Pro 3급(C++) 모의고사 문제를 읽는다. 문제 파일은 <회>.txt, 회마다 10문제(완성형 5, 부분형 5).
== 제목 | 종류(w 완성형, b 부분형) | 무엇을 묻는지      다음 줄부터 @in 앞까지가 이야기
@in 입력 설명(줄마다 한 항목) / @out 출력 설명 / @ex 입력 => 출력 :: 설명 / @test 입력 ; 입력 ...(화면에 안 보이는 채점용). 값 안의 " / "는 줄 바꿈
@code main 함수 안쪽의 정답 코드. 부분형의 빈칸은 ⟦정답⟧
@hint 힌트 / @sol 풀이(|로 문단). `코드`는 코드 글꼴이 된다
@py 답을 따로 구해 보는 파이썬 식. 입력을 공백으로 나눈 값(수는 정수로)을 받고, raw가 앞에 있으면 입력을 글자 그대로 받는다"""
import html, pathlib, re
D = pathlib.Path(__file__).resolve().parent
KIND = {"w": "완성형", "b": "부분형"}
HEAD = "#include <iostream>\n#include <iomanip>\n#include <string>\n#include <cstdio>\n#include <cstdlib>\nusing namespace std;\n\n"
e = lambda s: html.escape(s, quote=False)
nl = lambda s: s.strip().replace(" / ", "\n")
wrap = lambda s: "int main() {\n" + "".join("    " + l + "\n" if l else "\n" for l in s.split("\n")) + "    return 0;\n}\n"
def text(s): return re.sub("`(.*?)`", lambda m: "<code>" + e(m[1]).replace("|", "&#124;") + "</code>", s)
def exam(i):
    out = []
    for b in re.split(r"^== ", (D / f"{i}.txt").read_text(encoding="utf-8"), flags=re.M)[1:]:
        head, b = b.split("\n", 1); name, kind, tag = head.split(" | "); f = re.split(r"^@(in|out|ex|test|code|hint|sol|py)\b[ \n]", b, flags=re.M)
        q = {"n": name, "k": kind, "t": tag, "q": f[0].strip(), "ps": [], "ex": [], "d": []}; tests = []
        for key, v in zip(f[1::2], f[2::2]):
            v = v.strip()
            if key == "in": q["ps"] = v.split("\n")
            elif key == "ex": a, r = v.split(" => ", 1); r, w = r.split(" :: ", 1); q["ex"].append([nl(a), nl(r), w])
            elif key == "test": tests += [nl(x) for x in v.split(" ; ")]
            else: q[key] = v
        assert ("⟦" in q["code"]) == (kind == "b"), name
        src = wrap(q["code"]); q["a"] = re.sub("[⟦⟧]", "", src); q["m"] = e(src).replace("⟦", "<mark>").replace("⟧", "</mark>")
        q["s"] = re.sub("⟦.*?⟧", "@@@", src) if kind == "b" else wrap("// 여기에 코드를 작성해 주세요.\n")
        q["d"] = [x[0] for x in q["ex"]] + tests; q["hint"], q["sol"] = text(q["hint"]), text(q["sol"]); out.append(q)
    assert "".join(q["k"] for q in out) == "wwwwwbbbbb", i
    return out
def want(q):      # 채점할 답. 파이썬 식으로 구한다(test.py가 g++로 돌린 정답 코드와 견준다)
    raw = q["py"].startswith("raw "); f = eval(q["py"][4 * raw:])
    return [str(f(x) if raw else f(*(int(t) if re.fullmatch(r"-?\d+", t) else t for t in x.split()))) for x in q["d"]]
