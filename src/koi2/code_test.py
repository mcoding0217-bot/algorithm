"""2차 문제 검산: py src/koi2/code_test.py [회 ...]  → ① 제약과 부분문제 조건 ② f와 따로 쓴 느린 풀이 b를 작은 입력 400개로 ③ 화면에 싣는 C++와 파이썬 정답을 모든 채점 자료로 견준다"""
import importlib.util, os, pathlib, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
D = pathlib.Path(__file__).resolve().parent; s = importlib.util.spec_from_file_location("koi2code", D / "code.py"); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
sys.stdout.reconfigure(encoding="utf-8"); G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; env = {**os.environ, "PATH": G + ";" + os.environ["PATH"]}; T = pathlib.Path(tempfile.mkdtemp())
def rules(i, j, q):
    p = C.P[i, j]; bad = []; v = p["v"]
    for x, _, _ in q["ex"]:
        if not v(x)[0]: bad.append(("예제 제약", x[:60]))
    for k, u in enumerate(q["sub"]):
        if len(v(u["d"][0][0])) != len(q["sub"]) + 1: bad.append("조건 개수")
        for x, _ in u["d"]:
            w = v(x)
            if not w[0] or not w[k + 1]: bad.append((k + 1, "조건 어긋남", x[:80]))
    C.R.seed(i * 10 + j); seen = set()
    for _ in range(400):
        x = p["g"](); a, b = str(p["f"](x)), str(p["b"](x)); seen.add(a)
        if not v(x)[0]: bad.append(("작은 입력 제약", x)); break
        if a != b: bad.append(("느린 풀이와 다름", x, a, b)); break
    if len(seen) < 3: bad.append(("작은 답이 단조로움", seen))
    return bad
def one(a):
    i, j, q = a; b = T / f"{i}_{j}"; b.with_suffix(".cpp").write_text(q["cpp"], encoding="utf-8"); b.with_suffix(".py").write_text(q["py"], encoding="utf-8"); bad = []
    r = subprocess.run([G + r"\g++.exe", "-O2", "-Wall", "-std=c++11", "-o", str(b) + ".exe", str(b) + ".cpp"], capture_output=True, text=True, env=env, errors="replace")
    if r.returncode or "warning" in r.stderr: bad.append(r.stderr[:500])
    D = [[a, w] for a, w, _ in q["ex"]] + [d for s in q["sub"] for d in s["d"]]; slow = 0
    for x, w in D:
        for cmd in ([str(b) + ".exe"], [sys.executable, str(b) + ".py"]):
            t = time.time(); o = subprocess.run(cmd, input=x + "\n", capture_output=True, text=True, env=env); slow = max(slow, time.time() - t)
            if o.stdout.strip() != w: bad.append((cmd[-1][-6:], x[:60], w[:40], o.stdout[:40], o.stderr[-200:]))
    return f"{i}회 {j}번 {q['n']}: 자료 {len(D)}개, 답의 가짓수 {len({w for _, w in D})}, 예제 {[w for _, w, _ in q['ex']]}, 부분문제 답 {[[w[:9] for _, w in s['d']] for s in q['sub']]}, 가장 느린 {slow:.2f}초, 자료 크기 {sum(len(x) for x, _ in D)//1000}KB", bad
n = 0; A = [(i, j, q) for i in map(int, sys.argv[1:] or range(1, 11)) for j, q in enumerate(C.exam(i), 1)]; R = [rules(*a) for a in A]
with ThreadPoolExecutor(8) as E:
    for (m, b), r in zip(E.map(one, A), R): b = r + b; print(m, *b[:4], sep="\n  "); n += len(b)
print("틀린 곳", n)
