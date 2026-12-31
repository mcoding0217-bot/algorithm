"""Python·C언어 문제의 답을 실제로 돌려 구한다: py src/itc/check.py [py|c] [회]  → ans.json. 보기에 답이 없거나 둘 이상이면 알려 준다"""
import importlib.util, json, os, pathlib, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
D = pathlib.Path(__file__).resolve().parent; s = importlib.util.spec_from_file_location("itcload", D / "load.py"); L = importlib.util.module_from_spec(s); s.loader.exec_module(L)
sys.stdout.reconfigure(encoding="utf-8"); G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; env = {**os.environ, "PATH": G + ";" + os.environ["PATH"], "PYTHONIOENCODING": "utf-8", "PYTHONWARNINGS": "ignore"}; T = pathlib.Path(tempfile.mkdtemp())
def run(lang, code, inp, tag):
    f = T / tag
    if lang == "py": f.with_suffix(".py").write_text(code, encoding="utf-8"); cmd = [sys.executable, str(f) + ".py"]; warn = ""
    else:
        f.with_suffix(".c").write_text(code, encoding="utf-8"); r = subprocess.run([G + r"\gcc.exe", "-std=gnu11", "-Wall", "-Wextra", "-Wno-parentheses", "-Wno-sign-compare", "-Wno-unused", "-O0", "-o", str(f) + ".exe", str(f) + ".c", "-lm"], capture_output=True, text=True, env=env, errors="replace"); warn = r.stderr[:300]
        if r.returncode: return "에러 발생", warn
        cmd = [str(f) + ".exe"]
    r = subprocess.run(cmd, input=inp + "\n" if inp else "", capture_output=True, text=True, env=env, encoding="utf-8", timeout=10)
    if r.returncode: return "에러 발생", (r.stderr.strip().split("\n") or [""])[-1]
    return "\n".join(l.rstrip() for l in r.stdout.rstrip().split("\n")), warn
def one(a):
    lang, r, q = a; tag = f"{lang}{r}_{q['no']}"; where = f"{lang}{r} #{q['no']} {q['lv']} {q['t']}"
    if q["star"]: return q["key"], q["star"][0], [] if len(q["star"]) == 1 else [where + " 별표가 하나가 아님"]
    if not q["code"]: return q["key"], "", [where + " 코드도 별표도 없음"]
    if q["goal"]:
        got = [run(lang, q["code"].replace("□", o), q["in"], tag + f"_{j}")[0] for j, o in enumerate(q["o"])]; ok = [o for o, g in zip(q["o"], got) if g == q["goal"]]
        return q["key"], ok[0] if ok else "", [] if len(ok) == 1 else [f"{where} 목표 {q['goal']!r} 나온 값 {list(zip(q['o'], got))}"]
    v, warn = run(lang, q["code"], q["in"], tag); bad = [f"{where} 경고 {warn}"] if warn and v != "에러 발생" else []
    if q["o"] and v not in q["o"]: bad.append(f"{where} 진짜 답 {v!r} 보기 {q['o']} {warn if v == '에러 발생' else ''}")
    if not q["o"] and (v == "에러 발생" or "\n" in v): bad.append(f"{where} 단답형 답이 이상함 {v!r} {warn}")
    return q["key"], v, bad
if __name__ == "__main__":
    langs = [sys.argv[1]] if len(sys.argv) > 1 else ["py", "c"]; rounds = [int(sys.argv[2])] if len(sys.argv) > 2 else [1, 2, 3]; A = [(l, r, q) for l in langs for r in rounds if (D / f"{l}{r}.txt").exists() for q in L.load(l, r)]
    with ThreadPoolExecutor(12) as E: R = list(E.map(one, A))
    old = json.loads((D / "ans.json").read_text(encoding="utf-8")) if (D / "ans.json").exists() else {}; full = len(sys.argv) == 1
    new = {k: v for k, v, _ in R}; (D / "ans.json").write_text(json.dumps(new if full else {**old, **new}, ensure_ascii=False, indent=0), encoding="utf-8", newline="\n")
    n = 0
    for _, _, b in R:
        for x in b: print(x); n += 1
    for l in langs:
        for r in rounds:
            c = {}
            for a in A:
                if a[:2] == (l, r): k = a[2]["lv"] + ("" if a[2]["o"] else "!"); c[k] = c.get(k, 0) + 1
            if c: print(l, r, sum(c.values()), "" if c == L.NEED else {k: (c.get(k, 0), v) for k, v in L.NEED.items() if c.get(k, 0) != v})
    seen = {}
    for l, r, q in A:
        z = re.sub(r"\s", "", q["code"])
        if z and z in seen and not q["goal"]: print("같은 코드", l, r, q["no"], seen[z]); n += 1
        seen[z] = (l, r, q["no"])
    print("문제", len(A), "틀린 곳", n)
    if "-v" in os.environ.get("ITC", ""):
        for (l, r, q), (_, v, _) in zip(A, R): print(l, r, q["no"], repr(v), "|", q["w"])
