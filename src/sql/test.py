"""필기 대비(a1·a2)의 SQL 답을 실제로 돌려 확인한다. 실기 대비는 py src/ipw/test.py sql, 수업의 미션은 page.test.js가 브라우저에서 돌린다"""
import re, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True; sys.path.insert(0, __file__.rsplit("test.py")[0] or ".")
import load as L
bad, n, seen = [], 0, {}
for k in ("a1", "a2"):
    Q = L.IL.questions((L.D / f"{k}.txt").read_text(encoding="utf-8")); print(k, len(Q), "정답 자리", dict(sorted(Counter(q["a"] + 1 for q in Q).items())))
    for i, q in enumerate(Q, 1):
        key = q["q"] + q["src"]; seen[key] = seen.get(key, 0) + 1
        if not q["run"]: continue
        n += 1; d = sqlite3.connect(":memory:"); val = lambda x: None if x == "NULL" else int(x) if re.fullmatch(r"-?\d+", x) else x
        for t, (h, *R) in q["tabs"].items(): d.execute(f"create table {t} ({','.join(h)})"); d.executemany(f"insert into {t} values ({','.join('?' * len(h))})", [[val(c) for c in r] for r in R])
        r = d.execute(q["src"]).fetchall(); got = str(len(r)) if q["run"] == "#" else ", ".join(str(int(c) if isinstance(c, float) and c == int(c) else c) for x in r for c in x)
        if got != q["o"][q["a"]]: bad.append((k, i, got, q["o"][q["a"]]))
print("돌려 본 문제", n, "틀린 것", bad, "겹친 문제", [k for k, v in seen.items() if v > 1])
for x in L.NAMES: r = L.lesson(x); print(x, r[0][:20], "낱말", len(r[4]), "퀴즈", len(r[5]), "미션", len(r[6]))
