"""src/sort/<이름>.txt를 읽는다 (build.py와 test.py가 함께 쓴다).
"이름: 값" 줄 다음에 "=== 칸" 이 이어진다. cpp와 py에는 정렬하는 부분만 쓴다. "---" 위는 함수, 아래는 본문이고
"+이름" 줄은 include/import다. 줄 끝의 " @표시"는 그림의 단계와 이어지는 줄이다(js의 s.at('표시', ...))."""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
ORDER = "select bubble insert cocktail gnome oddeven comb shell merge quick heap tree count radix bucket cycle pancake bitonic bogo tim intro".split()
def _split(t):
    inc = re.findall(r"^\+(.+)$", t, re.M); t = re.sub(r"^\+.+\n", "", t, flags=re.M)
    fn, _, body = t.rpartition("---\n"); return inc, fn.strip("\n"), body.strip("\n")
def cpp(t):
    inc, fn, body = _split(t)
    return "\n".join(["#include <iostream>", *(f"#include <{i}>" for i in inc), "using namespace std;", "", "int n, a[1000];", "", *([fn, ""] if fn else []), "int main() {", "    cin >> n;",
        "    for (int i = 0; i < n; i++) cin >> a[i]; @in", "", *(("    " + l) if l else "" for l in body.split("\n")), "", '    for (int i = 0; i < n; i++) cout << a[i] << " "; @out', "    return 0;", "}"])
def py(t):
    inc, fn, body = _split(t)
    return "\n".join([*inc, *([""] if inc else []), *([fn, ""] if fn else []), "n = int(input())", "a = list(map(int, input().split())) @in", "", body, "", "print(*a) @out"])
def tags(code):
    """표시를 떼어 낸 코드와 {표시: 줄 번호}"""
    out, at = [], {}
    for i, l in enumerate(code.split("\n")):
        m = re.search(r" @([\w,]+)$", l)
        if m:
            l = l[:m.start()].rstrip()
            for k in m[1].split(","): assert k not in at, k; at[k] = i
        out.append(l)
    return "\n".join(out), at
def load(name):
    head, *parts = re.split(r"^=== ", (D / f"{name}.txt").read_text(encoding="utf-8"), flags=re.M)
    s = dict(l.split(": ", 1) for l in head.strip().split("\n"))
    for p in parts: k, _, v = p.partition("\n"); s[k.strip()] = v.strip("\n")
    s["cpp"], s["cppat"] = tags(cpp(s["cpp"])); s["py"], s["pyat"] = tags(py(s["py"]))
    return s
