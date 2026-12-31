"""정답 점검: py src/ipw/test.py  코드와 SQL을 진짜로 돌려 모든 정답(다른 답까지)을 확인한다. 자바는 같은 뜻의 C#으로 옮겨 돌린다"""
import contextlib, io, os, pathlib, re, sqlite3, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True; H = pathlib.Path(__file__).parent; sys.path.insert(0, str(H))
import load as W
src = (H.parent / "ip" / "test.py").read_text(encoding="utf-8"); cs0 = {"re": re}; exec(src[src.index("def cs("):src.index("def run(")], cs0)
G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; CSC = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"; tmp = tempfile.mkdtemp()
def java(s):      # ip/test.py의 cs()가 모르는 것을 먼저 바꾼다: 추상 클래스와 인터페이스는 빈 메서드가 든 보통 클래스로
    s = re.sub(r"(?m)^  abstract int (\w+)\(\);", r"  int \1() { return 0; }", s).replace("abstract class", "class")
    s = re.sub(r"interface (\w+) \{\n  int (\w+)\(\);", r"class \1 {\n  int \2() { return 0; }", s)
    s = re.sub(r"\.charAt\((\w+)\)", r"[\1]", s); lst = "ArrayList" in s
    s = re.sub(r"(?m)^  int w, h;", "  int w;\n  int h;", s)
    s = s.replace("import java.util.ArrayList;\n", "").replace("ArrayList<Integer> list = new ArrayList<>()", "List<int> list = new List<int>()").replace("list.add(1, ", "list.Insert(1, ").replace("list.add(", "list.Add(").replace("list.get(1)", "list[1]").replace("list.size()", "list.Count")
    s = cs0["cs"](s); return s.replace("using System;", "using System; using System.Collections.Generic;", 1) if lst else s
def run(lang, s, n):
    if lang == "py":
        o = io.StringIO()
        try:
            with contextlib.redirect_stdout(o): exec(s, {"__name__": "x"})
        except Exception as e: return "오류 " + repr(e)
        return o.getvalue()
    f = os.path.join(tmp, n + (".c" if lang == "c" else ".cs"))
    if lang == "c":
        open(f, "w", encoding="utf-8").write(s); r = subprocess.run([G + r"\gcc", "-std=gnu11", f, "-o", f[:-2] + ".exe"], capture_output=True, env={**os.environ, "PATH": G + ";" + os.environ["PATH"]})
        return "오류 " + r.stderr.decode("utf-8", "replace") if r.returncode else subprocess.run([f[:-2] + ".exe"], capture_output=True, timeout=10).stdout.decode("utf-8")
    open(f, "w", encoding="utf-8-sig").write(java(s)); r = subprocess.run([CSC, "/nologo", "/utf8output", "/warn:0", "/out:" + f[:-3] + "j.exe", f], capture_output=True)
    return "오류 " + r.stdout.decode("utf-8", "replace") + java(s) if r.returncode else subprocess.run([f[:-3] + "j.exe"], capture_output=True, timeout=10).stdout.decode("cp949")
def sql(q, text, check=None):
    d = sqlite3.connect(":memory:", isolation_level=None); val = lambda x: None if x == "NULL" else int(x) if re.fullmatch(r"-?\d+", x) else x
    for t, rows in q["tabs"].items():
        h, *R = [r.strip("|").split("|") for r in rows]; d.execute(f"create table {t} ({','.join(h)})"); d.executemany(f"insert into {t} values ({','.join('?' * len(h))})", [[val(c) for c in r] for r in R])
    R = []
    for st in filter(str.strip, text.replace("\nMINUS\n", "\nEXCEPT\n").split(";")):      # MINUS는 오라클에서 EXCEPT와 같다
        R = d.execute(st).fetchall()
    if check: R = d.execute(check).fetchall()
    return "\n".join(" ".join(str(int(c) if isinstance(c, float) and c == int(c) else c) for c in r) for r in R)
tidy = lambda s: "\n".join(" ".join(l.split()) for l in s.strip().split("\n"))
jobs, hand, cnt = [], [], 0
def job(name, want, fn, *a, same=True): jobs.append((name, want, same, fn, a))
seen = {}
if "sql" in sys.argv: W.D = H.parent / "sql"
for e in ("p1", "p2") if "sql" in sys.argv else range(1, 6):
    for i, q in enumerate(W.exam(e), 1):
        name = f"{e}회 {i}번"; A = q["a"]; key = re.sub(r"\s", "", q["src"] or q["q"] + q["b"])
        if key in seen: print("같은 문제", seen[key], name)
        seen[key] = name; go = (lambda s, n, q=q: sql(q, s)) if q["lang"] == "sql" else (lambda s, n, q=q: run(q["lang"], s, n)); T = lambda: f"t{len(jobs)}"
        if q["flag"] == "#":
            L = q["src"].split("\n"); k = int(A[0]["a"][0]) - 1; pad = L[k][:len(L[k]) - len(L[k].lstrip())]
            for x in A[1]["a"]: job(name + " " + x, q["out"], go, "\n".join(L[:k] + [pad + x] + L[k + 1:]), T())
            job(name + " 고치기 전", q["out"], go, q["src"], T(), same=False)
        elif q["src"] and A[0]["k"] == "o": job(name, A[0]["a"][0], go, q["src"], T())
        elif q["flag"] == "!": job(name, A[0]["a"][0], lambda s, n, q=q: str(len(sql(q, s).split("\n"))), q["src"], T())
        elif q["src"]:
            for j, a in enumerate(A):
                for x in a["a"]:
                    s = q["src"]
                    for m, b in enumerate(A): s = s.replace("①②"[m], x if m == j else b["a"][0])
                    job(f"{name} {x}", q["out"] or "", go, s, T())
        elif A[0]["k"] == "q" and not q.get("hand"):
            for x in A[0]["a"]:
                x2 = re.sub(r" (CASCADE CONSTRAINTS|CASCADE|RESTRICT);", ";", x).replace("CREATE OR REPLACE", "CREATE").replace("ADD (전화번호 VARCHAR(20))", "ADD 전화번호 VARCHAR(20)")
                c = q["check"]; job(f"{name} {x}", c[1] if c else q["out"], lambda s, n, q=q, c=c: sql(q, s, c and c[0]), x2, T())
        else: hand.append(name)
def do(j):
    try: r = tidy(j[3](*j[4]))
    except Exception as e: r = "오류 " + repr(e)
    return (r == tidy(j[1])) == j[2], j[0], j[1], r
py = [j for j in jobs if j[4][0] and "print(" in j[4][0] and "printf" not in j[4][0] and "System" not in j[4][0]]      # 파이썬은 출력을 가로채므로 하나씩 돌린다
R = [do(j) for j in py]
with ThreadPoolExecutor(8) as ex: R += ex.map(do, [j for j in jobs if j not in py])
bad = [r[1:] for r in R if not r[0]]; print("돌려 본 답", len(R), "틀린 것", len(bad)); [print(*b, sep="\n  ") for b in bad]; print("손으로 볼 문제", hand)
