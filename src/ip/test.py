"""정답 점검: py src/ip/test.py  코드에 !가 붙은 문제를 진짜로 돌려 정답과 견준다. js는 Edge에서 page.test.js로 본다.
자바는 이 컴퓨터에 없어서 아래 cs()가 똑같은 뜻의 C#으로 옮겨 윈도의 csc로 돌린다"""
import contextlib, io, os, pathlib, re, sqlite3, subprocess, sys, tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
import load as L
G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; tmp = tempfile.mkdtemp()
CSC = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
def cs(s):
    for a, b in (("class Main", "class Program"), ("System.out.println", "Console.WriteLine"), ("System.out.print", "Console.Write"), ("ArrayIndexOutOfBoundsException", "IndexOutOfRangeException"), ("ArithmeticException", "DivideByZeroException"), ("super.", "base."), (".length()", ".Length"), (".length", ".Length"), (" extends ", " : "), (" implements ", " : ")): s = s.replace(a, b)
    s = re.sub(r"\bString\b", "string", s).replace("static void main(", "static void Main("); s = re.sub(r"for \((\w+) (\w+) : (\w+)\)", r"foreach (\1 \2 in \3)", s); s = re.sub(r"(\w+\([^()]*\)) \{ super(\([^()]*\));", r"\1 : base\2 {", s)
    s = re.sub(r"int\[\]\[\] (\w+) = \{(.*)\};", lambda m: f"int[][] {m[1]} = {{" + re.sub(r"\{", "new[]{", m[2]) + "};", s)
    out, seen = [], set()      # 자바의 메서드는 모두 virtual이고, 부모에 같은 이름이 있으면 override
    for part in re.split(r"(?m)^(?=(?:public |abstract )*(?:class|interface) )", s):
        child = " : " in part.split("{")[0]; mine = set()
        def f(m):
            mine.add(m[3]); return f"{m[1]}public {'override' if child and m[3] in seen else 'virtual'} {m[2]} {m[3]}("
        part = re.sub(r"(?m)(^\s+|\{ )(?:public )?(void|int|string) (\w+)\(", f, part); part = re.sub(r"(?m)(^\s+|\{ )((?:static )?int(?:\[\])?) (\w+)( = \d+)?;", lambda m: m[0] if "Main(" in part and m[1] != "  " else f"{m[1]}public {m[2]} {m[3]}{m[4] or ''};", part)
        name = re.search(r"class (\w+)", part)
        if name: part = re.sub(rf"(?m)(^\s+|\{{ ){name[1]}\(", rf"\1public {name[1]}(", part)
        seen |= mine; out.append(part)
    return "using System;\n" + "".join(out)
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
    if q["lang"] == "java":
        f = os.path.join(tmp, f"{n}.cs"); open(f, "w", encoding="utf-8-sig").write(cs(s))
        r = subprocess.run([CSC, "/nologo", "/utf8output", "/warn:0", "/out:" + f[:-3] + "j.exe", f], capture_output=True)
        if r.returncode: return r.stdout.decode("utf-8", "replace") + cs(s)
        return subprocess.run([f[:-3] + "j.exe"], capture_output=True, timeout=10).stdout.decode("cp949")
    if q["lang"] == "sql":
        d = sqlite3.connect(":memory:")
        num = lambda x: None if x == "NULL" else int(x) if x.isdigit() else x
        for t, (h, *rows) in q["tabs"].items():
            d.execute(f"create table {t} ({','.join(h)})"); d.executemany(f"insert into {t} values ({','.join('?' * len(h))})", [[num(c) for c in r] for r in rows])
        if q["run"] == "#": return str(len(d.execute(s).fetchall()))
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
py = [(n, q, run(q, n)) for n, q in T if q["lang"] not in ("c", "java")]
with ThreadPoolExecutor(8) as ex: C = [(n, q) for n, q in T if q["lang"] in ("c", "java")]; py += [(n, q, r) for (n, q), r in zip(C, ex.map(lambda x: run(x[1], x[0]), C))]
bad = [(n, r.strip(), q["o"][q["a"]]) for n, q, r in py if r.strip() != q["o"][q["a"]]]
print("돌려 본 문제", len(py), Counter(q["lang"] for _, q, _ in py), "틀린 것", bad); print("모두", len(A), "문제. 손으로 볼 코드 문제:", [n for n, q in A if q["lang"] and not q["run"]])
