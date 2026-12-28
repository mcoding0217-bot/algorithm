"""스택과 큐 점검: py src/ds/test.py  (g++와 Edge가 있어야 한다)
C++, 파이썬, 그림의 출력이 같은지, 그림의 단계마다 상자 모습이 파이썬이 실제로 지나간 모습에 차례대로 나오는지 본다"""
import concurrent.futures as C, http.server, itertools, json, os, pathlib, random, re, subprocess, sys, tempfile, threading
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
from load import PAGES, load
D = pathlib.Path(__file__).resolve().parent; T = pathlib.Path(tempfile.mkdtemp()); G = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; ENV = {**os.environ, "PATH": G + ";" + os.environ["PATH"]}
EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"; R = random.Random(3); bad = []
S = {k: load(k) for v in PAGES.values() for k in v}
def rnd():
    n = R.randint(2, 6); E = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]; R.shuffle(E); E = E[:R.randint(1, min(9, len(E)))]
    return f"{n} {len(E)}\n" + "\n".join(f"{a} {b}" if R.random() < .5 else f"{b} {a}" for a, b in E)
IN = {k: [""] for k in S}
for k in S:
    if k[:4] == "tree": IN[k] = [str(i) for i in (range(1, 11) if k != "tree5" else [50, 30, 70, 20, 40, 60, 80, 1, 25, 45, 55, 65, 99])]
    if k[:5] == "graph": IN[k] = [S[k]["INP"]] + [rnd() for _ in range(12)]
WATCH = {"graph1": ("g", lambda v, n: [r[1:] for r in v[1:]], lambda x: x["mat"]), "graph2": ("g", lambda v, n: [list(r) for r in v[1:]], lambda x: x["adj"]), "graph4": ("q", lambda v, n: list(v), lambda x: x["q"]),
         "graph3": ("visited", lambda v, n: [i for i, b in enumerate(v) if b], lambda x: sorted(x["done"])), "graph5": ("dist", lambda v, n: v[1:], lambda x: [int(x["tag"][str(i)]) for i in range(1, x["n"] + 1)] if x["tag"] else [])}
IN["queue4"] = [str(i) for i in range(1, 11)]; IN["stack3"] = ["CODE", "a", "LevelUpX"]
IN["stack4"] = ["(())()", *("".join(x) for n in range(1, 5) for x in itertools.product("()", repeat=n)), "(((((())))))"[:12]]
WANT = {"stack3": lambda t: t[::-1], "stack4": lambda t: "YES" if not re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", t)))))) else "NO"}
def py(k, t):
    out = []; tr = []; ln = []; rows = iter(t.split("\n")); conv = lambda v: WATCH[k][1](v, 0) if k in WATCH else list(v); tag = {}; [tag.setdefault(i, []).append(a) for a, i in S[k]["pyat"].items()]; g = {"input": lambda: next(rows), "print": lambda *a, end="\n": out.append(" ".join(map(str, a)) + end)}; name = WATCH[k][0] if k in WATCH else "s" if k[0] == "s" else "q"
    def f(fr, e, a):
        if fr.f_code.co_filename != "<ds>": return None
        v = g.get(name)
        if e == "line" and fr.f_lineno - 1 in tag: ln.append(tag[fr.f_lineno - 1])
        if v is not None and (not tr or tr[-1] != conv(v)): tr.append(conv(v))
        return f
    c = compile(S[k]["py"], "<ds>", "exec"); sys.settrace(f)
    try: exec(c, g)
    finally: sys.settrace(None)
    return "".join(out), tr, ln
def cpp(k):
    (T / f"{k}.cpp").write_text(S[k]["cpp"], encoding="utf-8"); e = str(T / f"{k}.exe")
    r = subprocess.run([G + r"\g++", "-Wall", str(T / f"{k}.cpp"), "-o", e], capture_output=True, text=True, env=ENV, errors="replace")
    if r.stderr: return k, r.stderr[:300]
    return k, {t: subprocess.run([e], input=t + "\n", capture_output=True, text=True, timeout=10).stdout for t in IN[k]}
def main():
    with C.ThreadPoolExecutor(6) as x: CP = dict(x.map(cpp, S))
    page = ('<!DOCTYPE html><meta charset="utf-8"><script>onerror=(m,u,l,c)=>fetch("/r",{method:"POST",body:JSON.stringify([{},[m+" "+l+":"+c]])})</script><script>const PY=false,CL=false;' + (D.parent / "lesson.js").read_text(encoding="utf-8") + "\n" + (D / "viz.js").read_text(encoding="utf-8") + (D / "net.js").read_text(encoding="utf-8")
        + "\nconst RUN={" + ",".join(f"{k}:(s,inp)=>{{{s['js']}\n}}" for k, s in S.items()) + "},IN=" + json.dumps(IN) + ",O={};for(const k in RUN)O[k]=IN[k].map(t=>dsrun({run:RUN[k]},t));fetch('/r',{method:'POST',body:JSON.stringify([O,[]])})</script>")
    done = threading.Event(); got = []
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def do_GET(s): s.send_response(200); s.send_header("Content-Type", "text/html; charset=utf-8"); s.end_headers(); s.wfile.write(page.encode())
        def do_POST(s): got.append(json.loads(s.rfile.read(int(s.headers["Content-Length"])))); s.send_response(200); s.end_headers(); done.set()
    v = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=v.serve_forever, daemon=True).start()
    p = subprocess.Popen([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={T / 'e'}", f"http://127.0.0.1:{v.server_port}/"], stderr=subprocess.DEVNULL)
    if not done.wait(25): bad.append("브라우저 시간 초과")
    p.terminate(); O, E = got[0] if got else ({}, []); bad.extend(E); n = 0
    for k in S:
        if isinstance(CP[k], str): bad.append(f"{k} {CP[k]}"); continue
        used = set()
        for t, st in zip(IN[k], O.get(k, [])):
            out, tr, ln = py(k, t); n += len(st); used |= {s["t"] for s in st}; a = {" ".join(o.split()) for o in (out, CP[k][t], st[-1]["out"])}
            if len(a) > 1 or k in WANT and a != {WANT[k](t)}: bad.append(f"{k} {t} 출력 {a}")
            i = 0      # 노란 줄의 차례도 파이썬이 실제로 지나간 차례와 같아야 한다
            for s in st:
                if k == "queue2" and "돌려받은" in s["h"]: continue      # 함수에서 돌아와 부른 줄을 마저 하는 단계
                while i < len(ln) and s["t"] not in ln[i]: i += 1
                if i == len(ln): bad.append(f"{k} {t!r} 줄의 차례 {s['t']} {s['h']}"); break
                i += k[:5] != "graph" or s["t"] not in "z"
            i = 0
            if k[:4] == "tree": continue
            for s in st:
                if s["t"] not in S[k]["cppat"] or s["t"] not in S[k]["pyat"] or re.search(r"undefined|NaN|null", s["h"]): bad.append(f"{k} {s['t']} {s['h']}"); break
                w = WATCH[k][2](s["x"]) if k in WATCH else s["A"] if s["A"] else [x["v"] for x in s["L"]]
                if s["t"] in "ig" and (k in WATCH or not s["A"] and not w): continue
                while i < len(tr) and tr[i] != w: i += 1
                if i == len(tr): bad.append(f"{k} {t} [{s['t']}] {w}가 코드에 없음"); break
        if miss := (set(S[k]["cppat"]) | set(S[k]["pyat"])) - used: bad.append(f"{k} 안 쓰는 표시 {miss}")
    print("단계", n, "문제", len(bad), *bad[:20], sep="\n")
main()
