"""2교시 문제 검산: py src/koi/code_test.py  → 화면에 싣는 C++와 파이썬 정답을 진짜로 돌려, 따로 쓴 f의 답과 모든 채점 자료에서 견준다"""
import importlib.util, os, pathlib, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
D = pathlib.Path(__file__).resolve().parent; s = importlib.util.spec_from_file_location("koicode", D / "code.py"); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
sys.stdout.reconfigure(encoding="utf-8"); G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; env = {**os.environ, "PATH": G + ";" + os.environ["PATH"]}; T = pathlib.Path(tempfile.mkdtemp())
def one(a):
    i, j, q = a; b = T / f"{i}_{j}"; b.with_suffix(".cpp").write_text(q["cpp"], encoding="utf-8"); b.with_suffix(".py").write_text(q["py"], encoding="utf-8"); bad = []
    r = subprocess.run([G + r"\g++.exe", "-O2", "-Wall", "-o", str(b) + ".exe", str(b) + ".cpp"], capture_output=True, text=True, env=env, errors="replace")
    if r.returncode or "warning" in r.stderr: bad.append(r.stderr[:500])
    D = [[a, w] for a, w, _ in q["ex"]] + [d for s in q["sub"] for d in s["d"]]; slow = 0
    for x, w in D:
        for cmd in ([str(b) + ".exe"], [sys.executable, str(b) + ".py"]):
            t = time.time(); o = subprocess.run(cmd, input=x + "\n", capture_output=True, text=True, env=env); slow = max(slow, time.time() - t)
            if o.stdout.strip() != w: bad.append((cmd[-1][-6:], x[:60], w, o.stdout[:40], o.stderr[-200:]))
    return f"{i}회 {j}번 {q['n']}: 자료 {len(D)}개, 답의 가짓수 {len({w for _, w in D})}, 예제 {[w for _, w, _ in q['ex']]}, 가장 느린 {slow:.2f}초", bad
n = 0
with ThreadPoolExecutor(8) as E:
    for m, b in E.map(one, [(i, j, q) for i in range(1, 6) for j, q in enumerate(C.exam(i), 1)]):
        print(m, *b[:3], sep="\n  "); n += len(b)
print("틀린 곳", n)
