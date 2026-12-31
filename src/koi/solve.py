"""1교시 문제 검산: py src/koi/solve.py  → 답을 모두 다시 구해 견주고, 조작 문제의 가장 좋은 값을 sol.json에 적는다"""
import http.server, json, os, pathlib, subprocess, sys, tempfile, threading
D = pathlib.Path(__file__).resolve().parent; rd = lambda f: (D / f).read_text(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8")
EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"; got = {}; done = threading.Event()
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s, *a): pass
    def do_GET(s):
        i = s.path.strip("/"); b = "".join(f'<iframe src="/{k}"></iframe>' for k in range(1, 6)) if not i else "<meta charset=utf-8><script>onerror=(m,f,l)=>fetch('/r%s',{method:'POST',body:JSON.stringify({err:m+' '+l})})</script><script>%s\n%s\n%s\nfetch('/r%s',{method:'POST',body:JSON.stringify(report)})</script>" % (i, rd("widgets.js"), rd(f"{i}.js"), rd("solve.js"), i) if i.isdigit() else ""
        s.send_response(200); s.send_header("Content-Type", "text/html; charset=utf-8"); s.end_headers(); s.wfile.write(b.encode())
    def do_POST(s):
        got.setdefault(s.path[2:], json.loads(s.rfile.read(int(s.headers["Content-Length"])))); s.send_response(200); s.end_headers()
        if len(got) == 5: done.set()
v = http.server.ThreadingHTTPServer(("127.0.0.1", 8871), H); threading.Thread(target=v.serve_forever, daemon=True).start()
p = subprocess.Popen([EDGE, "--headless=new", "--disable-gpu", "--user-data-dir=" + tempfile.mkdtemp(), "http://127.0.0.1:8871/"], stderr=subprocess.DEVNULL)
if not done.wait(100): print("시간 초과", sorted(got))
p.terminate(); sol, bad = {}, 0
for i in sorted(got):
    r = got[i]
    if isinstance(r, dict): print(i, "회", r); bad += 1; continue
    pts = [q["p"] for q in r]; tot = (len(r), sum(pts)); print(f"{i}회 문제 {tot[0]}개 {tot[1]}점, 보기 정답 자리 {[q['pos'] for q in r if q.get('pos')]}"); bad += tot != (20, 200)
    for q in r:
        if q.get("err"): print("  틀림", q["i"], q["n"], q["err"]); bad += 1
        elif "sol" in q: sol[f"{i}-{q['i']}"] = [q["best"], q["sol"]]; print(f"  {q['i']} {q['n']}: 가장 좋은 값 {q['best']}, 그런 답 {q['ways']}가지, 살펴본 수 {q['space']}, 걸음 {len(q['sol'])}")
if len(sol) == 40: (D / "sol.json").write_text(json.dumps(sol, separators=(",", ":")), encoding="utf-8", newline="\n")
print("고칠 것", bad)
