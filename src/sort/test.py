"""정렬 점검: py src/sort/test.py  (g++와 Edge가 있어야 한다)
1) C++와 파이썬이 여러 입력을 바르게 정렬하는지 2) 같은 수의 순서를 지키는지
3) 그림(js)의 단계마다 배열 모습이 파이썬 코드가 실제로 지나간 모습에 차례대로 나오는지"""
import collections, concurrent.futures as C, http.server, io, json, os, pathlib, random, re, subprocess, sys, tempfile, threading
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.setrecursionlimit(5000)
from load import ORDER, load
D = pathlib.Path(__file__).resolve().parent; T = pathlib.Path(tempfile.mkdtemp()); G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; ENV = {**os.environ, "PATH": G + ";" + os.environ["PATH"]}
EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
S = {k: load(k) for k in ORDER}; bad = []; R = random.Random(7)
def gen(k, small=False):
    if k == "bogo": n = R.randint(2, 4)
    elif k == "bitonic": n = R.choice([2, 4, 8])
    elif small: n = R.randint(2, {"intro": 12, "tim": 12, "tree": 7, "gnome": 8}.get(k, 10))
    else: n = R.choice([1, 2, 3, 9, 40, 200])
    hi = 9 if k == "count" and small else R.choice([5, 99]); lo = 0 if k in ("radix", "bucket") else 1
    a = [R.randint(lo, hi) for _ in range(n)]; w = R.random()
    return sorted(a) if w < .12 else sorted(a, reverse=True) if w < .24 else a
def runpy(k, a, num=int, trace=None):
    """코드를 그대로 돌린다. trace를 주면 배열 a가 바뀔 때마다 모습을 모은다"""
    src = iter([str(len(a)), a if num is int else a]); out = []; g = {"__name__": "x"}
    lines = iter([str(len(a)), " ".join(map(str, range(len(a)))) if num is not int else " ".join(map(str, a))]); first = [True]
    def mk(x):
        if num is int or first[0]: first[0] = False; return int(x)
        return num(int(x))
    g.update(input=lambda: next(lines), print=lambda *x: out.extend(x), int=mk)
    code = compile(S[k]["py"], "<sort>", "exec")
    def tr(f, e, arg):
        if f.f_code.co_filename != "<sort>": return None
        v = g.get("a")
        if isinstance(v, list) and (not trace or trace[-1] != v): trace.append(list(v))
        return tr
    if trace is not None: sys.settrace(tr)
    try: exec(code, g)
    finally: sys.settrace(None)
    return out
def cpp(k):
    f = T / f"{k}.cpp"; f.write_text(S[k]["cpp"], encoding="utf-8"); e = T / f"{k}.exe"
    r = subprocess.run([G + r"\g++", "-Wall", "-O1", str(f), "-o", str(e)], capture_output=True, env=ENV, text=True, errors="replace")
    if r.returncode or r.stderr: return [f"{k} C++ 컴파일 {r.stderr[:400]}"]
    out = []
    for a in CASES[k]:
        r = subprocess.run([str(e)], input=f"{len(a)}\n{' '.join(map(str, a))}\n", capture_output=True, text=True, timeout=20)
        if list(map(int, r.stdout.split())) != sorted(a): out.append(f"{k} C++ {a[:12]} → {r.stdout[:60]}")
    return out
CASES = {k: [gen(k) for _ in range(12)] for k in ORDER}
STABLE = set("bubble insert cocktail gnome oddeven merge tree radix tim".split())
def codes():
    for k in ORDER:
        for a in CASES[k] + [gen(k, True) for _ in range(40)]:
            if (r := runpy(k, a)) != sorted(a): bad.append(f"{k} 파이썬 {a[:12]} → {r[:12]}")
        fact = dict(l.split(" :: ") for l in S[k]["facts"].split("\n")).get("같은 수의 순서", "")
        if k in ("count", "bucket", "radix"): continue
        ok = True; cnt = 0
        for _ in range(60):      # 값은 같고 번호만 다른 수로 돌려 본다
            ks = [R.randint(1, 3) for _ in range(R.choice([4, 8]) if k == "bitonic" else 4 if k == "bogo" else 9)]
            class N:
                def __init__(s, i): s.i, s.k = i, ks[i]
                def __lt__(s, o): return s.k < o.k
                def __gt__(s, o): return s.k > o.k
                def __le__(s, o): return s.k <= o.k
                def __ge__(s, o): return s.k >= o.k
                def __eq__(s, o): return s.k == o.k
            r = runpy(k, ks, N); assert [x.k for x in r] == sorted(ks), k
            ok &= all(x.i < y.i for x, y in zip(r, r[1:]) if x.k == y.k)
        if ok != (k in STABLE) or fact.startswith("지켜요") != ok: bad.append(f"{k} 같은 수의 순서: 실제 {ok}, 설명 {fact}")
    with C.ThreadPoolExecutor(6) as x:
        for r in x.map(cpp, ORDER): bad.extend(r)
def steps():
    J = {k: [gen(k, True) for _ in range(25)] for k in ORDER}
    lesson = (D.parent / "lesson.js").read_text(encoding="utf-8"); viz = (D / "viz.js").read_text(encoding="utf-8")
    runs = ",".join(f"{k}:[(s,n,v)=>{{{S[k]['js']}\n}},{{{S[k]['opt']}}}]" for k in ORDER)
    page = f"""<!DOCTYPE html><meta charset="utf-8"><script>onerror=(m,u,l,c)=>fetch('/r',{{method:'POST',body:JSON.stringify([{{}},[m+' '+l+':'+c]])}})</script><script>const PY=false,CL=false;{lesson}\n{viz}\nconst RUN={{{runs}}},CASE={json.dumps(J)},O={{}},ERR=[];
for(const k in RUN)O[k]=[RUN[k][1].def,...(RUN[k][1].pre||[]).map(p=>p[1]),...CASE[k]].map(a=>{{try{{return [a,sorting(RUN[k][0],a).map(s=>[s.t,s.a.map(x=>x&&x.v),s.h])]}}catch(e){{ERR.push(k+' '+a+' '+e.stack);return [a,[]]}}}});
fetch('/r',{{method:'POST',body:JSON.stringify([O,ERR])}})</script>"""
    done = threading.Event(); got = []
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def do_GET(s): s.send_response(200); s.send_header("Content-Type", "text/html; charset=utf-8"); s.end_headers(); s.wfile.write(page.encode())
        def do_POST(s): got.append(json.loads(s.rfile.read(int(s.headers["Content-Length"])))); s.send_response(200); s.end_headers(); done.set()
    v = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=v.serve_forever, daemon=True).start()
    p = subprocess.Popen([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={T / 'e'}", f"http://127.0.0.1:{v.server_port}/"], stderr=subprocess.DEVNULL)
    if not done.wait(25): bad.append("브라우저 시간 초과")
    p.terminate(); O, ERR = got[0] if got else ({}, []); bad.extend(ERR); n = 0; long = {}
    for k, L in O.items():
        used = collections.Counter()
        for a, st in L:
            if not st: continue
            used.update(t for t, *_ in st); n += len(st)
            if st[-1][1] != sorted(a): bad.append(f"{k} 그림 {a} → {st[-1][1]}")
            for t, _, h in st:
                if t not in S[k]["cppat"] or t not in S[k]["pyat"]: bad.append(f"{k} 표시 {t}"); break
                if re.search(r"undefined|NaN|null|\[object", h): bad.append(f"{k} 글 {h}"); break
            if k == "bogo": continue
            tr = []; runpy(k, a, trace=tr); i = 0
            for t, w, h in st:
                while i < len(tr) and not all(x is None or (j < len(tr[i]) and tr[i][j] == x) for j, x in enumerate(w)): i += 1
                if i == len(tr): bad.append(f"{k} {a}: 단계 [{t}] {w}가 코드에 없음 ({h})"); break
        if miss := (set(S[k]["cppat"]) | set(S[k]["pyat"])) - set(used): bad.append(f"{k} 안 쓰는 표시 {miss}")
        long[k] = len(L[0][1])
    print("단계", n, "처음 예의 단계 수", long)
if __name__ == "__main__":      # py test.py code | step 으로 나눠 동시에 돌릴 수 있다
    if sys.argv[1:] != ["step"]: codes()
    if sys.argv[1:] != ["code"]: steps()
    print("문제", len(bad), *collections.OrderedDict.fromkeys(bad), sep="\n")
