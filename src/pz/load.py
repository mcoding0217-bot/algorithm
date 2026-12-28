"""src/pz/<이름>.txt와 src/js/<이름>.txt를 읽어 프로그램 목록으로 바꾼다 (build.py와 점검 도구가 함께 쓴다).
"=== 이름" 다음에 "> say/keys/pad/try: "와 코드. 게임은 맨 끝 "=== code"에 코드 한 벌만 쓰고,
줄 끝의 " #@3"은 3단계부터, " #@3-5"는 3~5단계에만 나오는 줄이다."""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
def programs(name):
    out, code = [], None
    for block in re.split(r"^=== ", ((D.parent / "js" if name[:2] == "js" else D) / f"{name}.txt").read_text(encoding="utf-8"), flags=re.M)[1:]:
        title, _, rest = block.partition("\n"); ls = rest.rstrip("\n").split("\n")
        if title == "code": code = ls; continue
        p = {"name": title, "say": "", "keys": "", "pad": [], "try": [], "next": False}
        for l in ls:
            if l.startswith("> "):
                k, v = l[2:].split(": ", 1)
                if k == "try": p["try"].append(v)
                else: p[k] = v.split() if k == "pad" else v
        p["code"] = "\n".join(l for l in ls if not l.startswith("> ")).strip("\n"); out.append(p)
    if code:
        for n, p in enumerate(out, 1):
            L = []
            for l in code:
                m = re.search(r" #@(\d)(-\d)?$", l)
                if m:
                    if not int(m[1]) <= n <= int((m[2] or "-9")[1:]): continue
                    l = l[:m.start()]
                if l or (L and L[-1]): L.append(l)
            p["code"] = "\n".join(L).strip("\n"); p["next"] = n > 1
            if n < len(out) and not p["keys"] and n > 1: p["keys"], p["pad"] = {"pzgame1": ("← → 키", ["LEFT", "RIGHT"]), "pzgame3": ("스페이스 키로 점프", ["SPACE"]), "pzgame4": ("마우스를 움직여요", []),
                "pzgame5": ("← → 키" + ("로 움직이고 스페이스 키로 쏘기" if n > 2 else ""), ["LEFT", "RIGHT"] + ["SPACE"] * (n > 2)), "pzgame6": ("← ↑ ↓ → 키" if n > 2 else "", ["LEFT", "UP", "DOWN", "RIGHT"] * (n > 2))}.get(name, ("", []))
    return out
