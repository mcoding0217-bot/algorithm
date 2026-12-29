"""문법 확인문제 점검: 코드를 진짜로 실행해 정답과 견준다. 쓰는 법: py src/tools/check_code.py 10 11 c10 py10 ...  (숫자만은 C++, c는 C언어, py는 파이썬)
틀린 줄 찾기는 고치기 전에는 틀리고 고친 뒤에는 맞아야 한다. 고르기는 보기마다 결과를 보여 주니 눈으로 확인한다"""
import concurrent.futures as F, os, pathlib, re, subprocess, sys, tempfile
sys.stdout.reconfigure(encoding="utf-8"); G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; ENV = {**os.environ, "PATH": G + ";" + os.environ["PATH"], "PYTHONIOENCODING": "utf-8"}; T = pathlib.Path(tempfile.mkdtemp())
CPP = "".join(f"#include <{h}>\n" for h in ("iostream", "iomanip", "string", "vector", "algorithm")) + "using namespace std;\n"; C = "".join(f"#include <{h}.h>\n" for h in ("stdio", "string", "stdbool", "stdlib"))
def run(lang, code, inp, key):
    kw = dict(input=inp.replace("\\n", "\n") + "\n", capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    try:
        if lang == "py": r = subprocess.run([sys.executable, "-c", code], timeout=3, **kw); return ("ERR " + r.stderr.strip().split("\n")[-1]) if r.returncode else r.stdout
        ext = "cpp" if lang == "" else "c"; f = T / f"{key}.{ext}"; body = code if "int main" in code else f"int main() {{\n{code}\nreturn 0;}}"
        f.write_text((CPP if ext == "cpp" else C) + body, encoding="utf-8")
        r = subprocess.run([G + ("\\g++" if ext == "cpp" else "\\gcc"), "-std=gnu++11" if ext == "cpp" else "-std=gnu11", "-Wno-format" if "%lld" in code else "-Wformat", str(f), "-o", str(f)[:-len(ext)] + "exe"], **{**kw, "input": ""})
        if r.returncode or "format" in r.stderr: return "ERR " + r.stderr[-150:]
        return subprocess.run([str(f)[:-len(ext)] + "exe"], timeout=3, **kw).stdout
    except subprocess.TimeoutExpired: return "ERR 끝나지 않음"
norm = lambda s: "\n".join(" ".join(l.split()) for l in s.replace("\\n", "\n").strip().split("\n"))
def one(a):
    no, i, b = a; lang = re.sub(r"\d", "", no); ls = b.split("\n"); t = ls[0][0]; m = dict(l[2:].split(": ", 1) for l in ls[1:] if l.startswith("> ")); c = "\n".join(l for l in ls[1:] if not l.startswith("> ")); k = f"{no}_{i}"; inp = m.get("in", ""); A = m["ans"].split(" ;; "); bad = []; see = ""
    go = lambda code, n="": norm(run(lang, code, inp, k + n))
    if t == "o" and (r := go(c)) != norm(m["ans"]): bad.append(f"{k} 결과 {r!r} 정답 {m['ans']!r}")
    if t in "fe" and "out" not in m: bad.append(f"{k} out 없음")
    elif t == "f":
        for j, a in enumerate(A):
            if c.count("____") != 1 or (r := go(c.replace("____", a), str(j))) != norm(m["out"]): bad.append(f"{k} {a} {r!r} / {m['out']!r}")
    elif t == "e":
        L = c.split("\n"); n = int(A[0]) - 1
        if go(c) == norm(m["out"]): bad.append(f"{k} 고치기 전에도 맞음")
        L[n] = re.match(" *", L[n])[0] + A[1]
        if (r := go("\n".join(L), "x")) != norm(m["out"]): bad.append(f"{k} 고친 뒤 {r!r} / {m['out']!r}")
    elif t == "c":
        O = m["opt"].split(" ;; "); n = int(A[0]) - 1
        if len(set(O)) != len(O): bad.append(f"{k} 같은 보기")
        see = f"{k} {ls[0][2:]} [{O[n]}] " + (" | ".join(("★" if j == n else "") + o + " → " + go(c.replace("____", o), str(j))[:40] for j, o in enumerate(O)) if "____" in c else go(c)[:60])
    return bad, see
if __name__ == "__main__":
    D = pathlib.Path(__file__).resolve().parents[1] / "checks"; J = [(n, i, b) for n in sys.argv[1:] for i, b in enumerate((D / f"{n}.txt").read_text(encoding="utf-8").strip().split("\n---\n"), 1)]
    with F.ThreadPoolExecutor(8) as x: R = list(x.map(one, J))
    print(*(s.replace("\n", "/") for _, s in R if s), sep="\n"); print("문제", len(J), "틀린 것", sum(len(b) for b, _ in R), *(e for b, _ in R for e in b), sep="\n")
