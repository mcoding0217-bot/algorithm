"""자료구조, STL 등 그림 단계가 있는 수업 점검: py src/ds/test.py [수업 이름...]  (g++와 Edge가 있어야 한다)
C++, 파이썬, 그림의 출력이 같은지, 그림의 단계마다 상자 모습이 파이썬이 실제로 지나간 모습에 차례대로 나오는지 본다"""
import math
import concurrent.futures as C, http.server, itertools, json, os, pathlib, random, re, subprocess, sys, tempfile, threading
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
from load import MORE, PAGES, load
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
SG = [3, 1, 4, 2, 6, 5, 2, 7]
def lca(t):
    a, b = map(int, t.split())
    while a != b: a, b = (a // 2, b) if a > b else (a, b // 2)
    return str(a)
def pal(t):  # 끼워 넣을 글자 수 = 길이 - 거꾸로 읽어도 같은 가장 긴 부분
    return str(len(t) - max(len(c) for n in range(1, len(t) + 1) for c in itertools.combinations(t, n) if c == c[::-1]))
def pack(t, W, one):  # 가방에 담는 방법을 모두 해 본다
    k = int(t); return str(max(sum(a * v for a, (w, v) in zip(c, W)) for c in itertools.product(range(2 if one else 5), repeat=len(W)) if sum(a * w for a, (w, v) in zip(c, W)) <= k))
def lis(t): a = t.split()[1:]; return max(n for n in range(1, len(a) + 1) for c in itertools.combinations(map(int, a), n) if all(x < y for x, y in zip(c, c[1:])))
def halves(t): return str(len(bin(int(t))) - 3)
WANT = {"bo1": lambda t: t, "bo2": lambda t: str(int(t) ** 2), "bo3": halves, "kn1": lambda t: pack(t, ((2, 3), (3, 4), (4, 6)), 1), "kn2": lambda t: pack(t, ((3, 4), (4, 6)), 0), "li2": lambda t: str(lis(t)),
        "bt1": lambda t: (lambda a, b: f"{a & b} {a | b} {a ^ b}")(*map(int, t.split())), "bt2": lambda t: str(bin(int(t)).count("1")), "bt3": lambda t: str(sum(sum(c) == int(t) for n in range(4) for c in itertools.combinations((3, 5, 8), n))), "bt4": lambda t: "6", "mt1": lambda t: "3", "mt2": lambda t: "3",
        "bd1": lambda t: "5 yes 1", "bd2": lambda t: "9", "rd1": lambda t: "25", "rd2": pal, "td1": lambda t: "9 5", "td2": lambda t: "21", "km2": lambda t: "2", "cc2": lambda t: "5", "cc3": lambda t: "14.5",
        "km1": lambda t: " ".join(str(max(k for k in range(i) if t[:k] == t[i - k:i])) for i in range(1, len(t) + 1)),
        "cc1": lambda t: (lambda x, y: "left" if 2 * y > x + 1 else "right" if 2 * y < x + 1 else "line")(*map(int, t.split())),
        "nu1": lambda t: "2 3 5 7 11 13 17 19 23 29", "nu2": lambda t: (lambda a, b: f"{math.gcd(a, b)} {a * b // math.gcd(a, b)}")(*map(int, t.split())), "co1": lambda t: "3 0 1 0 2", "co2": lambda t: "2", "sw1": lambda t: "9", "sw2": lambda t: "3",
        "fe1": lambda t: str(sum(SG[:int(t)])), "fe2": lambda t: "6", "la1": lambda t: "42", "la2": lambda t: (lambda a, b: str(sum(v + 3 for v in SG[a - 1:b])))(*map(int, t.split())), "lc1": lca, "lc2": lca,
        "fw1": lambda t: "6 4", "fw2": lambda t: "2", "bf1": lambda t: "0 4 2 4", "bf2": lambda t: "-1" if int(t) < 4 else "2", "fl1": lambda t: "4", "fl2": lambda t: "9",
        "pa1": lambda t: str(max(x for x in range(10) if sum(max(0, h - x) for h in (7, 3, 9, 5)) >= int(t))),
        "pa2": lambda t: str(min(max(sum((4, 2, 6, 3, 5)[a:b]) for a, b in zip((0, *c), (*c, 5))) for n in range(int(t)) for c in itertools.combinations(range(1, 5), n))),
        "mo1": lambda t: "5 6 4 4 6 -1", "mo2": lambda t: "10",
        "topo1": lambda t: "3 1 6 4 2 5", "topo3": lambda t: "3 1 6 2 4 5", "topo4": lambda t: "11", "mst1": lambda t: "16", "mst2": lambda t: "16", "mst3": lambda t: "16", "mst4": lambda t: "16" if int(t) > 5 else "-1", "pq3": lambda t: str(min(map(int, t.split()[1:]))), "ms3": lambda t: " ".join(map(str, [*(d := dict.fromkeys(map(int, t.split()[1:]))), len(d)])), "bs4": lambda t: str([1, 3, 3, 5, 5, 5, 8, 9].count(int(t))), "bs3": lambda t: str(sum(v < int(t) for v in [1, 3, 3, 5, 5, 5, 8, 9])),
        "bs5": lambda t: str(max(m for m in range(1, 11) if 8 // m + 10 // m + 5 // m >= int(t))), "linked4": lambda t: " ".join(t.split()[:0:-1]), "ms4": lambda t: "YES" if int(t) in (12, 27, 5, 31, 22) else "NO",
        **{k: lambda t: str([3, 8, 15, 21, 29, 34, 46, 58, 67, 80].index(int(t)) if int(t) in (3, 8, 15, 21, 29, 34, 46, 58, 67, 80) else -1) for k in ("bs1", "bs2")},
        "stack3": lambda t: t[::-1], "stack4": lambda t: "YES" if not re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", re.sub(r"\(\)", "", t)))))) else "NO"}
# 새 수업(MORE): 그림의 모습 PIC(파이썬 변수 -> 모습)과 단계의 변수가 파이썬이 지나간 순간에 차례대로 나와야 한다
NEW = {k for p in MORE for k in PAGES[p]}
nums = lambda n, hi=99: f"{n}\n" + " ".join(str(R.randint(1, hi)) for _ in range(n))
for k in ("pq3", "pq5", "ms3"): IN[k] = [S[k]["INP"]] + [nums(n, h) for n in range(1, 8) for h in (9, 99)]
IN["linked4"] = [S["linked4"]["INP"]] + [nums(n) for n in range(1, 6)]
IN["ms2"] = [S["ms2"]["INP"]] + [f"{n}\n" + " ".join(R.choice(("a", "bee", "cat", "dog")) for _ in range(n)) for n in range(1, 9)]
for k in ("bs1", "bs2", "bs3", "bs4", "ms4"): IN[k] = [str(i) for i in range(1, 100)]
IN["bs5"] = [str(i) for i in range(1, 24)]
for k in NEW:      # 따로 정하지 않은 것은 입력 검사 모양에 맞춰 만든다
    if IN[k] == [""] and S[k]["INP"]:
        c = S[k].get("CHECK"); IN[k] = [S[k]["INP"]] + ([nums(n, h) for n in range(1, 8) for h in (5, 99)] if c == "nums" else [f"{n}\n" + " ".join(R.choice(("a", "bee", "ant", "dog", "tiger")) for _ in range(n)) for n in range(1, 9)] if c == "words" else [t for t in [*map(str, range(1000)), *(f"{a} {b}" for a in range(1, 10) for b in range(1, 10))] if re.search(S[k]["OK"], t)])
def walk(p):
    r = []
    while p is not None and len(r) < 20: r.append(p.v); p = p.next
    return r
def nwalk(g):
    r = []; i = g["nxt"][0]
    while i: r.append(g["v"][i]); i = g["nxt"][i]
    return r
def pic(k, g):
    try: return {"pq1": lambda: list(g["h"]), "pq2": lambda: [-v for v in g["h"]], "pq3": lambda: g["h"][1:], "pq4": lambda: g["h"][1:g["n"] + 1], "pq5": lambda: list(g["h"]),
                 "linked4": lambda: walk(g["head"]), "linked5": lambda: [nwalk(g), list(g["v"]), list(g["nxt"])], "ms1": lambda: [list(i) for i in g["m"].items()], "ms2": lambda: [list(i) for i in g["m"].items()], "ms3": lambda: sorted(g["s"]), "ms4": lambda: [list(r) for r in g["b"]]}.get(k, (lambda: walk(g["a"])) if k[:2] == "li" else lambda: 0)()
    except (KeyError, AttributeError, IndexError): return None
def jpic(k, x):
    if k[:2] == "pq": return x["h"]
    if k[:2] == "li":
        r = []; p = x.get("head"); v = {n["k"]: n["v"] for n in x["N"]}
        while p is not None: r.append(v[p]); p = x["nx"].get(p)
        return [r] + [c[1] for c in x["tab"]] if k == "linked5" else r
    return x["m"] if k in ("ms1", "ms2") else sorted(x["s"]) if k == "ms3" else x["b"] if k == "ms4" else 0
IN["dq1"] = ["level", "abba", "abca", "a", "ab", "aa", "abcdcba", "abcdefgh", "noon"]
for k in ("trie2", "trie3"): IN[k] = ["do", "car", "ca", "c", "d", "dog", "dogs", "care", "cared", "cat", "x", "card", "dg"]
IN["rd2"] = ["abcda", "ab", "aa", "abc", "aba", "level", "abcab", "zzazz", "abcde"]
IN["km1"] = ["ababaca", "a", "aaaaaaaa", "abcabcab", "aabaaab", "abacabab", "abcdefgh"]
IN["nu2"] += ["48 18", "18 48", "17 5", "99 66", "36 36"]
def moments(k, t, names=()):
    rows = iter(t.split("\n")); g = {"input": lambda: next(rows), "print": lambda *a, **b: None}; tr = []
    def f(fr, e, a):
        if fr.f_code.co_filename != "<ds>": return None
        if fr.f_code.co_name[0] != "_": tr.append((json.loads(json.dumps(box(names, g) if names else pic(k, g))), {a: b for a, b in {**g, **fr.f_locals}.items() if type(b) in (int, str)}))
        return f
    c = compile(S[k]["py"], "<ds>", "exec"); sys.settrace(f)
    try: exec(c, g)
    finally: sys.settrace(None)
    return tr
def box(names, g):
    r = {}
    for n in names:
        try: r[n] = eval(n, dict(g)); r[n] = list(r[n]) if type(r[n]).__name__ == "deque" else r[n]
        except (NameError, IndexError): pass
    return r
def follow(k, t, st):
    bx = S[k]["VIEW"] == "box"; tr = moments(k, t, sorted({n for s in st for n in s["x"]["c"] if n[0] != "~"}) if bx else ()); i = 0
    for s in st:
        if s["t"] not in S[k]["cppat"] or s["t"] not in S[k]["pyat"] or re.search(r"undefined|NaN|null|\(으\)", s["h"]): return f"{k} {s['t']} {s['h']}"
        w = {n: v for n, v in s["x"]["c"].items() if n[0] != "~"} if bx else jpic(k, s["x"]); j = i
        if bx: s["vars"].update({a: v for m in s["x"]["mk"].values() for a, v in m.items()})
        while j < len(tr) and not ((tr[j][0] == w or bx and all(tr[j][0].get(n, [] if v == [] else None) == v for n, v in w.items()) or not w and tr[j][0] is None) and all(tr[j][1].get(a) == v for a, v in s["vars"].items())): j += 1
        if j == len(tr): return f"{k} {t!r} [{s['t']}] {w} {s['vars']}가 코드에 없음"
        i = j
def py(k, t):
    out = []; tr = []; ln = []; rows = iter(t.split("\n")); conv = lambda v: WATCH[k][1](v, 0) if k in WATCH else list(v); tag = {}; [tag.setdefault(i, []).append(a) for a, i in S[k]["pyat"].items()]; g = {"input": lambda: next(rows), "print": lambda *a, end="\n", sep=" ": out.append(sep.join(map(str, a)) + end)}; name = WATCH[k][0] if k in WATCH else "s" if k[0] == "s" else "q"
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
    if sys.argv[1:]:      # py test.py stack queue 처럼 수업 이름을 쓰면 그것만 점검한다
        for k in set(S) - {k for p in sys.argv[1:] for k in PAGES[p]}: S.pop(k); IN.pop(k)
    with C.ThreadPoolExecutor(6) as x: CP = dict(x.map(cpp, S))
    page = ('<!DOCTYPE html><meta charset="utf-8"><script>onerror=(m,u,l,c)=>fetch("/r",{method:"POST",body:JSON.stringify([{},[m+" "+l+":"+c]])})</script><script>const PY=false,CL=false,ONLY=false;' + (D.parent / "lesson.js").read_text(encoding="utf-8") + "\n" + (D / "viz.js").read_text(encoding="utf-8") + (D / "net.js").read_text(encoding="utf-8") + (D / "more.js").read_text(encoding="utf-8")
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
            if k in NEW:
                if e := follow(k, t, st): bad.append(e)
                continue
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
