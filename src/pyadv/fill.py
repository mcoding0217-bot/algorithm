"""py src/pyadv/fill.py [show]: check/<번호>.txt에 짧게 쓴 확인문제에 결과를 채워 src/checks/pyadv<번호>.txt로 만든다. 답은 진짜 파이썬으로 돌려 얻고 확인한다"""
import sys, pathlib
D = pathlib.Path(__file__).resolve().parent; S = D.parent; sys.path.insert(0, str(D)); sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); import load
nl = lambda s: s.replace("\n", "\\n")
for n in range(1, 10):
    B = (D / "check" / f"{n}.txt").read_text(encoding="utf-8").strip().split("\n---\n"); out = []; K = {}
    if len(B) != 30: print(n, "문제 수", len(B))
    for i, b in enumerate(B, 1):
        ls = b.split("\n"); t, _, q = ls[0].partition(" "); m = dict(l[2:].split(": ", 1) for l in ls[1:] if l.startswith("> ")); c = "\n".join(l for l in ls[1:] if not l.startswith("> ")); inp = m.get("in", "").replace("\\n", "\n"); K[t] = K.get(t, 0) + 1; bad = lambda *a: print(n, i, *a)
        try:
            if t == "o": m["ans"] = nl(load.out(c, inp).rstrip())
            if t == "f":
                assert c.count("____") == 1; r = {load.out(c.replace("____", a), inp) for a in m["ans"].split(" ;; ")}; assert len(r) == 1, r; m["out"] = nl(r.pop().rstrip())
            if t == "e":
                k, fix = m["ans"].split(" ;; "); L = c.split("\n"); old = L[int(k) - 1]; L[int(k) - 1] = old[:len(old) - len(old.lstrip())] + fix.strip(); good = load.out("\n".join(L), inp).rstrip(); r = load.run(c, inp)
                if r["st"] == "done" and r["o"].rstrip() == good: bad("틀리지 않음")
                m["out"] = nl(good)
            if t == "c": K["a" + m["ans"]] = K.get("a" + m["ans"], 0) + 1; assert 1 <= int(m["ans"]) <= len(m["opt"].split(" ;; "))
        except AssertionError as e: bad(t, str(e)[:300]); continue
        out.append("\n".join([ls[0], c, *(f"> {k}: {m[k]}" for k in ("in", "out", "opt", "ans", "why") if k in m)]))
        if t == "o" and len(sys.argv) > 1: print(n, i, m["ans"], "|", m["why"])
    (S / "checks" / f"pyadv{n}.txt").write_text("\n---\n".join(out) + "\n", encoding="utf-8", newline="\n"); print(n, K)
