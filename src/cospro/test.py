"""점검: 정답 코드를 g++로 돌려 파이썬 식의 답, 예제의 답과 견주고, main 함수도 실행해 본다. py src/cospro/test.py"""
import os, pathlib, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.stdout.reconfigure(encoding="utf-8")
import load
from concurrent.futures import ThreadPoolExecutor
BIN = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; ENV = {**os.environ, "PATH": BIN + ";" + os.environ["PATH"]}
T = pathlib.Path(tempfile.mkdtemp())
def run(name, code):
    (T / f"{name}.cpp").write_text(code, encoding="utf-8"); x = subprocess.run([BIN + r"\g++.exe", "-std=c++11", "-O1", "-o", str(T / f"{name}.exe"), str(T / f"{name}.cpp")], capture_output=True, env=ENV)
    if x.returncode: return "컴파일 오류 " + x.stderr.decode("utf-8", "replace")
    r = subprocess.run([str(T / f"{name}.exe")], capture_output=True, timeout=10, env=ENV); return r.stdout.decode("utf-8", "replace").replace("\r", "") + (f"\n멈춤 {r.returncode}" if r.returncode else "")
def one(a):
    e, k, q = a; t = f"{e}회 {k}번 {q['n']}"; bad = []; w = load.want(q)
    for (a, r, _), v in zip(q["ex"], w):
        if r != v: bad.append(f"{t}: 예제 {a} → {r}, 계산 {v}")
    # 채점과 예제 main을 한 번에 컴파일한다
    all_ = run(f"a{e}_{k}", load.HEAD + q["a"] + q["main"].replace("int main()", "int main_()") + "int main() {\n" + "".join("{ " + d + " " + load.show(q["rt"], q["call"]) + " cout << endl; }\n" for d in q["d"]) + 'cout << "====" << endl; main_(); }\n')
    got, _, m = all_.partition("====\n"); got = got.split("\n")[:-1]; m = m.strip().split("\n")
    if got != w: bad.append(f"{t}: g++ {got}\n   파이썬 {w}")
    if [x.split(": ", 1)[-1].strip() for x in m] != [r.strip("[]").replace(",", "") if "vector" in q["rt"] else r for _, r, _ in q["ex"]]: bad.append(f"{t}: main {m}")
    if len(q["in"]) < 6: bad.append(f"{t}: 채점 자료가 적음 {len(q['in'])}")
    return bad
A = [(e, k, q) for e in range(1, 11) for k, q in enumerate(load.exam(e), 1)]
bad = sum(ThreadPoolExecutor(8).map(one, A), [])
if len({q["n"] for _, _, q in A}) != len(A): bad.append("같은 제목이 있음")
print("\n".join(bad) or f"문제 {len(A)}개, 채점 자료 {sum(len(q['in']) for *_, q in A)}개 모두 맞음")
