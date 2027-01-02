"""교재(클로드/contest-textbook)의 원고를 읽어 사이트용 vol1.json, vol2.json과 그림(adv1/img, adv2/img)을 만든다.
교재를 고친 뒤 py src/adv/export.py 로 다시 만들고 py build.py 를 실행한다. (교재 폴더가 있는 컴퓨터에서만 쓴다)"""
import json, os, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; BOOK = HERE.parents[2] / "contest-textbook"
sys.dont_write_bytecode = True; sys.path.insert(0, str(BOOK)); os.chdir(BOOK)
import algo, book
from algo import Tb, F, filled, run, full
import steps2, cards1, cards2
txt = lambda L: "\n".join("".join(t for t, _ in l).rstrip() for l in L).strip("\n")
both = lambda src, inp: [[[k, t] for t, k in l] for l in run(src, inp)]      # i: 넣은 글자, o: 나온 글자
class Rec:
    def __init__(s, vol, *a): s.vol, s.ev, s.n, s.figs, s.ks = vol, [], 0, set(), dict(q=0, w=0, ex=0); s.add("intro")
    skip = False
    def add(s, k, **v):
        if k in ("h1", "unit"): s.skip = v["t"] in ("문제가 어려워 보일 때", "자주 나오는 말")      # 사이트는 load.py의 start()가 따로 보여 준다
        if not s.skip: s.ev.append(dict(k=k, **v))
    def __getattr__(s, k):
        if k.startswith("__"): raise AttributeError(k)
        return lambda *a, **kw: None      # 새 쪽, 차례처럼 종이에만 필요한 것
    def h1(s, t, brk=True, toc=True, cmds=None): s.add("h1", t=t, cmds=cmds)
    def unit(s, title, talk, pose="idea"):
        s.n += 1; s.ks = dict(q=0, w=0, ex=0); K = (cards1 if s.vol == 1 else cards2).C[s.n]; cs = []
        for cmd, mean, src, *e in K:
            e = e[0] if e else {}; cs.append(dict(cmd=cmd, mean=mean, src=src, out=e["out"] if e.get("out") else txt(run(e.get("full", src), e.get("inp", ""), e.get("files"))), lab=e.get("lab", "결과")))
        s.add("unit", t=title, talk=talk, cards=cs)
    def h(s, t): s.add("h", t=t)
    def p(s, *ts): [s.add("p", t=t) for t in ts]
    def say(s, t, pose=""): s.add("say", t=t)
    def note(s, title, *ts, c="E0661A", bg=""): s.add("note", t=title, ts=ts, c=c)
    def fig(s, name, w, alt=""): s.figs.add(name); s.add("fig", f=name, w=w)
    def table(s, hd, rows, ws, mono=(), hh=None): s.add("table", hd=hd, rows=rows, mono=list(mono))
    def trace(s, title, hd, rows, ws=None, mono=()): s.add("trace", t=title, hd=hd, rows=rows, mono=list(mono))
    def code(s, src, inp="", *a, t=None, **k): s.ks["ex"] += 1; s.add("code", src=full(F(src)), out=both(F(src), inp), t=t)
    def warm(s, text, sol, inp, hint, note=None):
        s.ks["w"] += 1; f = F(sol); s.add("warm", no=s.ks["w"], t=text, src=f, runs=[both(f, i) for i in (inp if isinstance(inp, list) else [inp])], hint=hint, note=note)
    def mock(s, i, name, mins, talk, rows, tm, c): s.mk = i; s.ks["q"] = 0; s.add("mock", i=i, t=name, mins=mins, talk=talk, rows=rows, tm=tm)
    def after(s, H): s.add("after", H=H); s.mk = 0
    def al(s, title, no, star, text, io, sol, ins, want, hint, mean, th, tab, rule, bh, fig=None, note=None, show=2, mx=46, fig2=None, why=None, plan=None, slow=(), pts=None, **k):
        s.ks["q"] += 1; src = F(sol, mx); key = no.split()[1]; ins = ins if isinstance(ins, list) else [ins]; want = want if isinstance(want, list) else [want]
        for f in (fig, fig2):
            if f: s.figs.add(f[0])
        for c in [filled(src)] + [filled(F(c, mx)) for _, c in slow]:
            for i, g in zip(ins, want): assert " ".join(t for q in run(c, i) for t, k_ in q if k_ == "o").split() == g.split(), title
        s.add("q", u=s.n, no=s.ks["q"], t=title, site=no, star=star, text=text, io=io, ex=[[i, g] for i, g in zip(ins, want)][:show], src=src, hint=hint, mean=mean, th=th,
              tab=[dict(t=T.title, head=T.head, corner=T.corner, blank=T.blank, rows=[[a, b, [int(bool(T.on(r, c))) for c in range(len(b))]] for r, (a, b) in enumerate(T.rows)]) for T in tab],
              rule=rule if isinstance(rule, list) else [rule], bh=bh, fig=fig and fig[0], fig2=fig2 and fig2[0], note=note, why=why, plan=plan, slow=[[a, F(c, mx)] for a, c in slow], pts=pts,
              step=algo.STEP.get(key) or [], new=algo.NEWC.get(key) or [])
    def finish(s, out):
        (HERE / f"vol{s.vol}.json").write_text(json.dumps(s.ev, ensure_ascii=False, indent=0), encoding="utf-8", newline="\n")
        from PIL import Image
        D = HERE.parents[1] / f"adv{s.vol}" / "img"; D.mkdir(parents=True, exist_ok=True)
        for f in s.figs:
            im = Image.open(BOOK / "img" / f"{f}.png").convert("RGBA"); b = Image.new("RGBA", im.size, "white"); b.alpha_composite(im); im = b.convert("RGB")
            if im.width > 1440: im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
            im.save(D / f"{f}.webp", quality=88, method=6)
        print(s.vol, {k: sum(e["k"] == k for e in s.ev) for k in {e["k"] for e in s.ev}}, len(s.figs))
algo.Al = Rec
for v in (1, 2): exec(compile((BOOK / f"vol{v}.py").read_text(encoding="utf8"), f"vol{v}.py", "exec"), {"__name__": "real"})
