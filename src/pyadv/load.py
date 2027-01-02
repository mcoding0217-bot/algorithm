"""파이썬(고급) 수업 읽기. src/pyadv/<차시>.txt의 형식은 README의 '파이썬(고급)'을 본다. 결과는 모두 진짜 파이썬으로 돌려서 얻는다"""
import html, json, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
RUN = (D.parent / "cospy" / "run.py").read_text(encoding="utf-8") + "\n" + (D / "box.py").read_text(encoding="utf-8")
_g = {"__name__": "pyadvbox"}; exec(compile(RUN, "box", "exec"), _g)
COUNT = 18
def run(code, inp=""):
    r = json.loads(_g["_run"](code, inp)); return r
def out(code, inp="", err=False):
    r = run(code, inp); assert err or r["st"] == "done", (r, code); return r["o"].rstrip("\n")
def md(s):
    # 백틱 안은 그대로 두고, 밖에서만 **굵게**와 \\n(줄 바꿈)을 바꾼다
    hold = []; s = re.sub(r"`(.+?)`", lambda m: hold.append(m[1]) or f"\0{len(hold) - 1}\0", html.escape(s, quote=False))
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s).replace("\\n", "<br>"); return re.sub("\0(\\d+)\0", lambda m: f"<code>{hold[int(m[1])]}</code>", s)
def strip(s): return s.strip("\n").rstrip()
def load(n):
    t = (D / f"{n}.txt").read_text(encoding="utf-8").replace("\r", ""); head, *parts = re.split(r"^## ", t, flags=re.M)
    L = dict(l.split(": ", 1) for l in head.strip().split("\n")); L.update(card=[], cmp=[], ex=[], trap=[], q=[], note=[], free=[], step=[]); L["STORY"] = md(L["STORY"])
    for p in parts:
        first, _, body = p.partition("\n"); kind, _, title = first.partition(" ")
        if kind == "card":
            for l in body.strip().split("\n"):
                a = l.split(" :: "); code = a[2].replace(" ⏎ ", "\n"); L["card"].append({"c": a[0], "d": md(a[1]), "e": code, "r": out(code, err=len(a) > 3) if len(a) == 3 else a[3]})
        elif kind == "trap": L["trap"] += [[md(x) for x in l.split(" :: ")] for l in body.strip().split("\n")]
        elif kind in ("note", "free"): L[kind].append([md(title), body.strip()])
        elif kind == "step":
            a = body.strip().split("\n"); L["step"].append({"t": md(title), "d": md(a[0]), "r": [l.split(" :: ") for l in a[1:]]})
        elif kind == "cmp":
            a = re.split(r"^===\n", body, flags=re.M); L["cmp"].append({"t": md(title), "cpp": strip(a[0]), "py": strip(a[1]), "d": md(a[2].strip()).replace("\n", "<br>")})
        else:
            m = {}; code = []
            for l in body.split("\n"):
                x = re.match(r"> (say|in|try|use|hint|ask|err): (.*)", l)
                if x: m[x[1]] = x[2]
                else: code.append(l)
            code = "\n".join(code)
            if kind == "ex":
                inp = m.get("in", "").replace("\\n", "\n"); code = strip(code); r = run(code, inp); assert (r["st"] == "err") == ("err" in m), (n, title, r)
                L["ex"].append({"t": md(title), "say": md(m.get("say", "")), "c": code, "i": inp, "try": [md(x) for x in m["try"].split(" | ")] if "try" in m else []})
            else:
                assert kind in ("q", "m"), kind
                start, sep, sol = code.partition("===\n"); start, sol = (strip(start), strip(sol)) if sep else ("", strip(code))
                tests = [x.replace("\\n", "\n") for x in m.get("in", "").split(" || ")]; use = m["use"].split(" ;; ") if "use" in m else []
                for u in use: assert u in sol, (n, title, u)
                L["q"].append({"t": title, "m": kind == "m", "q": md(m["ask"]), "s": start, "a": sol, "h": md(m["hint"]), "use": use, "v": [[i, out(sol, i)] for i in tests]})
    assert len(L["q"]) == 9 and L["q"][8]["m"] and not any(q["m"] for q in L["q"][:8]), (n, len(L["q"]))
    return L
