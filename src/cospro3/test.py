"""점검: 정답 코드를 g++로 돌려 파이썬 식의 답, 예제의 답과 견준다. py src/cospro3/test.py"""
import os, pathlib, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.stdout.reconfigure(encoding="utf-8")
import load
from concurrent.futures import ThreadPoolExecutor
BIN = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; ENV = {**os.environ, "PATH": BIN + ";" + os.environ["PATH"]}
T = pathlib.Path(tempfile.mkdtemp()); norm = lambda s: "\n".join(l.rstrip() for l in s.replace("\r", "").strip().split("\n"))
def one(a):
    e, k, q = a; t = f"{e}회 {k}번 {q['n']}"; bad = []; w = load.want(q); c = T / f"a{e}_{k}.cpp"; x = c.with_suffix(".exe")
    for (i, r, _), v in zip(q["ex"], w):
        if r != v: bad.append(f"{t}: 예제 {i!r} → {r!r}, 계산 {v!r}")
    c.write_text(load.HEAD + q["a"], encoding="utf-8"); r = subprocess.run([BIN + r"\g++.exe", "-std=c++11", "-O1", "-o", str(x), str(c)], capture_output=True, env=ENV)
    if r.returncode: return bad + [f"{t}: 컴파일 오류 " + r.stderr.decode("utf-8", "replace")]
    for i, v in zip(q["d"], w):
        r = subprocess.run([str(x)], input=(i + "\n").encode(), capture_output=True, timeout=10, env=ENV); o = norm(r.stdout.decode("utf-8", "replace"))
        if o != v or r.returncode: bad.append(f"{t}: 입력 {i!r} g++ {o!r}, 파이썬 {v!r}")
    if len(q["d"]) < 5: bad.append(f"{t}: 채점 자료가 적음 {len(q['d'])}")
    if len(set(q["d"])) != len(q["d"]): bad.append(f"{t}: 같은 채점 자료")
    if len(set(w)) < 2: bad.append(f"{t}: 답이 모두 같음")
    return bad
A = [(e, k, q) for e in range(1, 11) for k, q in enumerate(load.exam(e), 1)]
bad = sum(ThreadPoolExecutor(8).map(one, A), [])
if len({q["n"] for _, _, q in A}) != len(A): bad.append("같은 제목이 있음")
print("\n".join(bad) or f"문제 {len(A)}개, 채점 자료 {sum(len(q['d']) for *_, q in A)}개 모두 맞음")
