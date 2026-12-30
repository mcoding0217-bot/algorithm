"""COS Pro 2급(C++) 모의고사 문제를 읽는다. 문제 파일은 <회>.txt, 회마다 10문제.
== 제목 | 종류(w 함수 작성, b 빈칸, f 한 줄 수정) | 무엇을 묻는지      다음 줄부터 @param 앞까지가 이야기
@param 이름: 설명 / @lim 더 알릴 조건 / @ret 돌려줄 값 / @ex 값 => 답 :: 설명 / @test 값(화면에 안 보이는 채점용)
@code 정답 코드. 빈칸은 ⟦정답⟧, 고칠 줄은 `틀린 줄 //~ 바른 줄`, 직접 쓸 곳은 `//<처음 줄`부터 `//>`까지
@hint 힌트 / @sol 풀이(|로 문단) / @py 답을 따로 구해 보는 파이썬 식(점검용, 화면에 안 나옴)"""
import html, pathlib, re
D = pathlib.Path(__file__).resolve().parent
KIND = {"w": "함수 작성", "b": "빈칸 채우기", "f": "한 줄 고치기"}
HEAD = "#include <iostream>\n#include <string>\n#include <vector>\n#include <algorithm>\nusing namespace std;\n\n"
def split(s):      # 괄호, 따옴표, <> 밖의 쉼표에서 나눈다
    out, d, q = [""], 0, False
    for c in s:
        if c == '"': q = not q
        if not q: d += (c in "{<(") - (c in "}>)")
        if c == "," and not d and not q: out.append("")
        else: out[-1] += c
    return [x.strip() for x in out]
def codes(src, kind):      # (처음 코드, 정답 코드, 정답을 칠한 HTML)
    e = lambda s: html.escape(s, quote=False)
    if kind == "b":
        return re.sub("⟦.*?⟧", "@@@", src), re.sub("[⟦⟧]", "", src), e(src).replace("⟦", "<mark>").replace("⟧", "</mark>")
    if kind == "f":
        assert src.count(" //~ ") == 1
        m = re.search(r"^( *)(.*?) //~ (.*)$", src, re.M)
        return src.replace(m[0], m[1] + m[2]), src.replace(m[0], m[1] + m[3]), e(src).replace(e(m[0]), f"{m[1]}<mark>{e(m[3])}</mark>")
    m = re.search(r"^    //<(.*)\n([\s\S]*?)^    //>\n", src, re.M); ans = src.replace(m[0], m[2])
    return src.replace(m[0], f"    {m[1]}\n    // 여기에 코드를 작성해 주세요.\n\n    return answer;\n"), ans, e(ans)
def exam(i):
    out = []
    for b in re.split(r"^== ", (D / f"{i}.txt").read_text(encoding="utf-8"), flags=re.M)[1:]:
        head, b = b.split("\n", 1); name, kind, tag = head.split(" | "); f = re.split(r"^@(param|lim|ret|ex|test|code|hint|sol|py)\b[ \n]", b, flags=re.M)
        q = {"n": name, "k": kind, "t": tag, "q": f[0].strip(), "ps": [], "ex": [], "in": [], "lim": ""}
        for key, v in zip(f[1::2], f[2::2]):
            v = v.strip()
            if key == "param": q["ps"].append(v.split(": ", 1))
            elif key == "ex": a, r = v.split(" => ", 1); r, w = r.split(" :: ", 1); q["ex"].append([a, r, w]); q["in"].insert(len(q["ex"]) - 1, a)
            elif key == "test": q["in"].append(v)
            else: q[key] = v
        q["s"], q["a"], q["m"] = codes(q.pop("code") + "\n", kind)
        r, args = re.search(r"^(\S.*) solution\((.*)\) \{$", q["a"], re.M).groups()
        q["rt"] = r; q["args"] = [x.rsplit(" ", 1) for x in split(args)]
        q["d"] = [" ".join(f"{t} {n} = {v};" for (t, n), v in zip(q["args"], split(a), strict=True)) for a in q["in"]]
        q["call"] = f"solution({', '.join(n for _, n in q['args'])})"
        q["main"] = main(q); out.append(q)
    assert "".join(q["k"] for q in out) == "wwbbbbffff", i
    return out
def main(q):      # 예제를 실행해 보는 main 함수
    o = "\n// 예제를 실행해 보는 main 함수예요. 고쳐도 채점에는 상관없어요.\nint main() {\n"
    for i, (a, _, _) in enumerate(q["ex"], 1):
        o += "".join(f"    {t} {n}{i} = {v};\n" for (t, n), v in zip(q["args"], split(a)))
        o += f"    {q['rt']} ret{i} = solution({', '.join(n + str(i) for _, n in q['args'])});\n"
        o += f'    cout << "예제 {i}의 결과: ";\n    for (int i = 0; i < ret{i}.size(); i++)\n        cout << ret{i}[i] << " ";\n    cout << endl;\n' if "vector" in q["rt"] else f'    cout << "예제 {i}의 결과: " << ret{i} << endl;\n'
    return o + "    return 0;\n}\n"
def show(rt, call):      # 채점할 때 답을 한 줄로 찍는 문장. vector는 [1, 2] 모양
    return f'{rt} R_ = {call}; ' + ('cout << "["; for (int i = 0; i < R_.size(); i++) { if (i) cout << ", "; cout << R_[i]; } cout << "]";' if "vector" in rt else "cout << R_;")
def pyval(v): return eval(v.replace("{", "[").replace("}", "]"))
def want(q):      # 채점할 답. 파이썬 식으로 구한다(test.py가 g++로 돌린 정답 코드와 견준다)
    f = eval(q["py"]); return [str(int(r)) if isinstance(r, bool) else str(r) for r in (f(*map(pyval, split(a))) for a in q["in"])]
