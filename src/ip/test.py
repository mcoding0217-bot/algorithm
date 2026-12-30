"""정답 점검: py src/ip/test.py  코드에 !가 붙은 문제를 진짜로 돌려 정답과 견준다. js는 Edge에서 page.js로 본다"""
import contextlib, io, os, pathlib, re, sqlite3, subprocess, sys, tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
import load as L
G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; tmp = tempfile.mkdtemp()
def run(q, n):
    s = q["src"]
    if q["lang"] == "py":
        o = io.StringIO(); 
        with contextlib.redirect_stdout(o): exec(s, {})
        return o.getvalue()
    if q["lang"] == "c":
        f = os.path.join(tmp, f"{n}.c"); open(f, "w", encoding="utf-8").write(s); env = {**os.environ, "PATH": G + ";" + os.environ["PATH"]}
        r = subprocess.run([G + r"\gcc", "-std=gnu11", f, "-o", f[:-2] + ".exe"], capture_output=True, env=env)
        return r.stderr.decode("utf-8", "replace") if r.returncode else subprocess.run([f[:-2] + ".exe"], capture_output=True, timeout=10).stdout.decode("utf-8")
    if q["lang"] == "sql":
        d = sqlite3.connect(":memory:")
        num = lambda x: None if x == "NULL" else int(x) if x.isdigit() else x
        for t, (h, *rows) in q["tabs"].items():
            d.execute(f"create table {t} ({','.join(h)})"); d.executemany(f"insert into {t} values ({','.join('?' * len(h))})", [[num(c) for c in r] for r in rows])
        return ", ".join(str(int(c) if isinstance(c, float) and c == int(c) else c) for r in d.execute(s) for c in r)
A, where = [], Counter()
for f in sorted(L.D.glob("*.txt")):
    Q = L.lesson(f.stem)[5] if f.stem.startswith("ip") else L.questions(f.read_text(encoding="utf-8"))
    want = 4 if f.stem.startswith("ip") else 20 if f.stem[0] == "q" else 60
    if len(Q) != want: print("문제 수", f.stem, len(Q))
    c = Counter(q["a"] + 1 for q in Q); print(f.stem, len(Q), "정답 자리", dict(sorted(c.items())))
    A += [(f"{f.stem}-{i}", q) for i, q in enumerate(Q, 1)]
seen = {}
for n, q in A:
    k = re.sub(r"\W", "", q["q"]) + q["src"] + str(q["tabs"])
    if k in seen: print("같은 문제", seen[k], n)
    seen[k] = n
T = [(n, q) for n, q in A if q["run"] and q["lang"] != "js"]
py = [(n, q, run(q, n)) for n, q in T if q["lang"] != "c"]
with ThreadPoolExecutor(8) as ex: C = [(n, q) for n, q in T if q["lang"] == "c"]; py += [(n, q, r) for (n, q), r in zip(C, ex.map(lambda x: run(x[1], x[0]), C))]
bad = [(n, r.strip(), q["o"][q["a"]]) for n, q, r in py if r.strip() != q["o"][q["a"]]]
print("돌려 본 문제", len(py), Counter(q["lang"] for _, q, _ in py), "틀린 것", bad); print("모두", len(A), "문제. 손으로 볼 코드 문제:", [n for n, q in A if q["lang"] and not q["run"]])
