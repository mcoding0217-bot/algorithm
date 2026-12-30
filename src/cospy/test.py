"""점검: 정답 코드를 실행기(run.py)로 돌려 파이썬 식의 답, 예제의 답과 견준다. py src/cospy/test.py"""
import json, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(D)); sys.stdout.reconfigure(encoding="utf-8")
import load
R = {}; exec((D / "run.py").read_text(encoding="utf-8"), R); bad = []; n = c = 0; names = {}
def go(q, code, x, w): return json.loads(R["_run"](code, x + "\n", None, None) if q["lv"] == 3 else R["_run"](code, None, f"solution({x})", w))
norm = lambda s: "\n".join(l.rstrip() for l in s.strip().split("\n"))
for lv in (3, 2):
    for i in range(1, 11):
        for k, q in enumerate(load.exam(lv, i), 1):
            t = f"{lv}급 {i}회 {k}번 {q['n']}"; n += 1; c += len(q["d"])
            try: w = load.want(q)
            except Exception as x: bad.append(f"{t}: 식 오류 {x!r}"); continue
            for (a, r, _), v in zip(q["ex"], w):
                if r.replace('"', "'") != v.replace('"', "'"): bad.append(f"{t}: 예제 {a!r} → {r!r}, 계산 {v!r}")
            for a, v in zip(q["d"], w):
                r = go(q, q["a"], a, v)
                if r["st"] != "done" or norm(r["o"]) != v: bad.append(f"{t}: 입력 {a!r} 코드 {r}, 식 {v!r}")
            if len(q["d"]) < 5: bad.append(f"{t}: 채점 자료가 적음 {len(q['d'])}")
            if len(set(q["d"])) != len(q["d"]): bad.append(f"{t}: 같은 채점 자료")
            if len(set(w)) < 2: bad.append(f"{t}: 답이 모두 같음")
            if q["k"] == "f":
                R0 = [go(q, q["s"], a, v) for a, v in zip(q["d"], w)]
                if all(r["st"] == "done" and r["o"] == v for r, v in zip(R0, w)): bad.append(f"{t}: 틀린 코드가 통과")
                if all(r["st"] == "done" and r["o"] == v for r, v in zip(R0[:len(q['ex'])], w)): bad.append(f"{t}: 틀린 코드가 예제를 통과")
            if q["k"] == "w" and lv == 2 and all(go(q, q["s"], a, v)["o"] == v for a, v in zip(q["d"], w)): bad.append(f"{t}: 빈 코드가 통과")
            if re.search("작성해 주세요.*작성해 주세요|채워 주세요.*채워 주세요|return 해요를", q["q"]): bad.append(f"{t}: 마지막 문장")
            if q["n"] in names: bad.append(f"{t}: 같은 제목 {names[q['n']]}")
            names[q["n"]] = t
sys.path.pop(0)
print("\n".join(bad) or f"문제 {n}개, 채점 자료 {c}개 모두 맞음")
