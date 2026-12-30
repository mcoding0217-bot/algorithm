# 학생 코드를 실행하는 파이썬 쪽. 브라우저의 Pyodide와 점검(test.py)이 함께 써요
import sys, io, json, time, traceback
class _Slow(BaseException): pass
class _Long(BaseException): pass
class _Out(io.TextIOBase):
    def __init__(s): s.b = []; s.n = 0
    def writable(s): return True
    def write(s, t):
        s.n += len(t)
        if s.n > 20000: raise _Long
        s.b.append(t); return len(t)
sys.setrecursionlimit(1000)
def _run(code, inp, call, want, limit=3.0):
    """inp는 넣을 입력(없으면 None). call이 있으면 그 값을 구해 want와 견주고, 같으면 want를, 다르면 구한 값을 o에 담아요"""
    out = _Out(); keep = sys.stdin, sys.stdout, sys.stderr, sys.setrecursionlimit; r = {"st": "done", "ph": "run", "line": 0, "o": ""}; end = time.time() + limit; k = 0; val = None
    def watch(f, ev, a):
        nonlocal k
        k += 1
        if not k & 255 and time.time() > end: raise _Slow
        return watch
    try: prog = compile(code, "main.py", "exec")
    except (SyntaxError, ValueError) as x: return json.dumps({**r, "st": "err", "ph": "compile", "line": getattr(x, "lineno", 0) or 0, "type": type(x).__name__, "msg": getattr(x, "msg", None) or str(x)})
    g = {"__name__": "__main__", "__builtins__": __builtins__}
    try:
        sys.stdin = io.StringIO(inp or ""); sys.stdout = sys.stderr = out; sys.setrecursionlimit = lambda n: None; sys.settrace(watch)
        try:
            exec(prog, g)
            if call: val = eval(call, g)
        finally: sys.settrace(None)
    except SystemExit: r["quit"] = 1
    except _Slow: r["st"] = "slow"
    except _Long: r["st"] = "long"
    except EOFError: r["st"] = "input"
    except BaseException as x:
        tb = [t.lineno for t in traceback.extract_tb(x.__traceback__) if t.filename == "main.py"]; hint = traceback.TracebackException.from_exception(x)
        more = [l for l in "".join(hint.format_exception_only()).split("Did you mean: '")[1:]]
        r.update(st="err", line=tb[-1] if tb else 0, type=type(x).__name__, msg=str(x), mean=more[0].split("'")[0] if more else "")
    finally: sys.stdin, sys.stdout, sys.stderr, sys.setrecursionlimit = keep
    r["o"] = "".join(out.b)[:4000 if r["st"] != "done" else None]
    if call:
        if r["st"] == "done":
            w = eval(want)
            try: r["o"] = want if type(val) is type(w) and val == w else repr(val)[:2000]
            except BaseException: r["o"] = "?"
        else: r["o"] = ""
    return json.dumps(r)
