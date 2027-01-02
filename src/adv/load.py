"""알고리즘경시대회(고급) 1·2: vol1.json, vol2.json(교재에서 export.py로 꺼낸 것)과 notes1.txt, notes2.txt를 읽어 쪽마다 내용을 만든다.
build.py가 pages(vol)을 불러 <이름>/index.html로 쓴다."""
import html, json, pathlib, re
S = pathlib.Path(__file__).resolve().parent
rd = lambda f: (S / f).read_text(encoding="utf-8")
CIR = "①②③④⑤⑥⑦⑧⑨⑩"; B = "https://www.acmicpc.net/problem/"; J = "https://jungol.co.kr/problem/"
q = lambda s: html.escape(s, quote=True)
# 단원: (메뉴 이름, 한 줄 소개, 먼저 보면 좋은 이 사이트의 수업)
UNITS = {1: [("누적 합", "더한 값을 <b>미리 적어 두면</b> 어떤 구간도 뺄셈 한 번이면 돼요.", "prefix"), ("투 포인터", "손가락 두 개를 <b>앞으로만</b> 움직이면 한 번에 끝나요.", "twoptr dq"),
             ("반으로 나눠 만나기", "40개는 너무 많아요. <b>20개씩 둘로</b> 나눠 풀고 가운데서 만나요.", "backtrack bsearch twoptr"), ("빠른 거듭제곱", "2를 10억 번 곱할 때도 <b>반씩 줄이면 30번</b>이면 돼요.", "divide"),
             ("정수론", "소수를 한꺼번에 찾고, <b>나머지 세상의 나눗셈</b>을 배워요.", "number"), ("게임 이론", "둘 다 <b>가장 잘하면</b> 누가 이길까요? 시작하기 전에 알 수 있어요.", "dp bit"),
             ("최단 경로", "길이가 0인 길도, <b>시간을 되돌리는 길</b>도 있어요. 어떤 방법을 쓸지 골라요.", "dijkstra bellman dq"), ("문자열", "틀렸다고 <b>처음부터 다시</b> 보지 않아요. 맞은 만큼은 기억해요.", "kmp trie"),
             ("비트 DP", "누가 일을 맡았는지 <b>수 하나</b>로 모두 기억해요.", "bit bitdp"), ("트리 DP", "내 답은 <b>아래쪽 답</b>을 모으면 나와요. 잎부터 위로 올라가요.", "tree treedp"),
             ("세그먼트 트리", "수가 <b>바뀌어도</b> 구간의 합을 금방 알아요. 대장들이 나눠 맡아요.", "segtree"), ("느리게 갱신하기", "지금 다 고치지 않아요. <b>쪽지를 붙여 두고</b> 나중에 전해요.", "segtree lazy"),
             ("오일러 투어", "나무를 <b>한 줄로 펴면</b> 아래쪽 모두가 이어진 구간이 돼요.", "tree segtree"), ("LCA", "두 점의 <b>가장 가까운 조상</b>을 껑충껑충 올라가며 찾아요.", "tree lca"),
             ("SCC", "갈 수도 있고 <b>돌아올 수도</b> 있으면 한 무리예요.", "graph")],
         2: [("부분 점수 받기", "만점 풀이가 안 떠올라도 괜찮아요. <b>느린 풀이</b>부터 한 계단씩 올라가요.", "prefix mono"), ("DP 섞기", "DP 식은 맞는데 느리면 <b>느린 한 줄</b>만 다른 도구로 바꿔요.", "dp2 bsearch segtree"),
             ("그래프와 트리 섞기", "길 찾기에 <b>기억할 것을 하나 더</b> 붙이면 어려운 문제가 아는 문제가 돼요.", "dijkstra lca"), ("자료구조 섞기", "줄을 세우면 <b>절반은 풀린 거예요</b>. 나머지 절반은 트리에게 맡겨요.", "compress fenwick segtree")]}
TALK = {1: "첫 번째 모의고사예요. 점수보다 <b>시간을 나누는 연습</b>이 더 중요해요. 쉬운 것부터 차례로 풀어 봐요.", 2: "이번에는 <b>알고리즘 이름</b>을 먼저 떠올려 봐요. 문제마다 어떤 방법인지 종이에 작게 적어요.", 3: "마지막 모의고사예요. 문제마다 <b>100점</b>이고 부분 점수가 있어요. 만점 한 개보다 부분 점수 네 개가 더 클 때도 많아요."}
SWAP = (("이 책의 연습 점수", "이 사이트의 연습 점수"), ("1권의 누적 합", "고급 1의 누적 합"), ("4단원의 **빠른 거듭제곱**", "앞에서 배운 **빠른 거듭제곱**"), ("백준의 1~4단원 문제는", "백준 문제는"))
NAME = {1: "알고리즘경시대회(고급)1", 2: "알고리즘경시대회(고급)2"}
def rich(t):
    for a, b in SWAP: t = t.replace(a, b)
    out = ""
    for x in re.split(r"(\*\*.+?\*\*|`[^`]+`|<[0-9A-F]{6}:[^>]+>)", t):
        if x.startswith("**") and len(x) > 4: out += "<b>" + re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(x[2:-2], quote=False)) + "</b>"
        elif x.startswith("`") and len(x) > 2: out += f"<code>{html.escape(x[1:-1], quote=False)}</code>"
        elif re.match("<[0-9A-F]{6}:", x): out += f"<b>{html.escape(x[8:-1], quote=False)}</b>"
        else: out += html.escape(x, quote=False).replace("\n", "<br>").replace("\u3000", "&emsp;")
    return out
paras = lambda t: "".join(f"<p>{rich(x)}</p>" for x in t.split("\n"))
def paint(src): return re.sub(r"(//.*)", r'<span class="c">\1</span>', html.escape(src.rstrip(), quote=False))
def answer(src): return f'<div class="cb"><pre tabindex="0"><code>{re.sub("«(.*?)»", r"<mark>\1</mark>", paint(src), flags=re.S)}</code></pre></div><div class="btns"><button class="btn cp" type="button">코드 복사하기</button></div>'
plain = lambda src: f'<pre tabindex="0"><code>{paint(src)}</code></pre>'
def blanks(src):
    n = -1
    def one(m):
        nonlocal n; n += 1; a = re.sub(r"\s+", " ", html.unescape(m[1]))
        return f'<span class="bk"><b>{CIR[n]}</b><input data-a="{q(a)}" size="{max(6, len(a) + 2)}" aria-label="{n + 1}번 빈칸" autocomplete="off" autocapitalize="off" spellcheck="false"></span>'
    return re.sub("«(.*?)»", one, paint(src), flags=re.S)
def io(lines): return "\n".join("".join(f"<i>{html.escape(t, quote=False)}</i>" if k == "i" else html.escape(t, quote=False) for k, t in l) for l in lines)
def table(hd, rows, mono=(), cls=""):
    c = lambda i, t: f"<code>{html.escape(t, quote=False)}</code>" if i in mono and t.strip() else rich(t.strip())
    return f'<div class="scroll"><table class="tx {cls}"><tr>' + "".join(f"<th>{rich(x)}</th>" for x in hd) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c(i, t)}</td>" for i, t in enumerate(r)) + "</tr>" for r in rows) + "</table></div>"
def note(t, ts): return f'<div class="note"><p><b>{rich(t)}</b></p>' + "".join(f"<p>{rich(x)}</p>" for x in ts) + "</div>"
def hide(label, body, cls="b"): return f'<div class="op"><button class="btn {cls} sh" type="button" aria-expanded="false">{label}</button><div hidden>{body}</div></div>'
def sections(parts):
    """[(제목, 내용)] → 차례와 본문"""
    return ("".join(f'<a href="#s{i}">{i} {t}</a>' for i, (t, _) in enumerate(parts, 1)), "\n".join(f'<section id="s{i}"><h2>{i}. {t}</h2>{b}</section>' for i, (t, b) in enumerate(parts, 1)))
def notes(v):
    N = {}; k = None
    for l in rd(f"notes{v}.txt").strip().split("\n"):
        if l[0] == "#": continue
        if l[0] == "@": k = N[l[1:]] = {"짝": []}; continue
        a, b = l.split(" ", 1)
        if a == "짝": k[a].append(b.split(" => "))
        else: assert a not in k, l; k[a] = b
    for a, x in N.items(): assert set("구예비알눈느빠왜짝") <= set(x) and len(x["짝"]) == 3 and all(len(y) == 2 for y in x["짝"]), a
    return N
easy_ = lambda n: f'<div class="like"><b>🙂 쉽게 생각하면</b><p>{rich(n["비"])}</p></div>'
def algo(n):
    a, b = n["알"].split(": ", 1); return a, b
def whybox(n):
    r = lambda k, c, t: '<div class="%s"><b>%s</b><p>%s</p><strong>%s</strong></div>' % (c, t, *map(rich, n[k].split(" | ")))
    return f'<div class="vs">{r("느", "bad", "🐢 그냥 풀면")}{r("빠", "good", "🚀 이 방법이면")}</div><h4>이렇게 하면 왜 답이 나올까요?</h4><p>{rich(n["왜"])}</p>'
def pairs(n): return table(["문제에서는", "코드에서는"], n["짝"], cls="l")
def grid(T):
    o = f'<h4>✏️ {rich(T["t"])}</h4><div class="scroll"><table class="hg"><tr><th>{rich(T["corner"])}</th>' + "".join(f"<th>{rich(x)}</th>" for x in T["head"]) + "</tr>"
    for a, b, on in T["rows"]:
        o += f"<tr><th>{rich(a)}</th>" + "".join(f"<td>{rich(x)}</td>" if k else f'<td><button type="button" class="hc" aria-label="답 보기" data-h="{q(rich(x))}">?</button></td>' for x, k in zip(b, on)) + "</tr>"
    return o + "</table></div>"
def rules(R):
    o = ""
    for t, a in R:
        y = iter(a if isinstance(a, (list, tuple)) else [a]); P = t.split("□")
        o += "<p>📌 " + "".join(rich(u) + (f'<button type="button" class="hc w" aria-label="답 보기" data-h="{q(rich(next(y)))}">?</button>' if i < len(P) - 1 else "") for i, u in enumerate(P)) + "</p>"
    return f'<div class="rule"><p><b>규칙을 말해 봐요</b></p>{o}</div>'
def picture(v, f, alt): return f'<div class="pic"><img src="../{"adv%d" % v}/img/{f}.webp" alt="{q(alt)}" loading="lazy"></div>' if f else ""
def example(ex):
    return "".join(f'<div class="ex2"><div><h4>입력{" 예 %d" % (i + 1) if len(ex) > 1 else " 예"}</h4><pre>{html.escape(a, quote=False)}</pre></div><div><h4>출력{" 예 %d" % (i + 1) if len(ex) > 1 else " 예"}</h4><pre>{html.escape(b, quote=False)}</pre></div></div>' for i, (a, b) in enumerate(ex))
def statement(v, e, n):
    return paras(e["text"]) + picture(v, e["fig"], e["t"] + " 문제를 그린 그림") + f'<h3>입력</h3>{paras(e["io"][0])}<h3>출력</h3>{paras(e["io"][1])}<div class="ask"><b>🎯 무엇을 구하나요?</b><p>{rich(n["구"])}</p></div>' + example(e["ex"]) + f'<h3>예제의 답은 왜 이럴까요?</h3><p>{rich(n["예"])}</p>'
def be(a):
    """이에요/예요. 영어 줄임말은 XOR만 받침이 있다"""
    c = re.sub(r"\(.*?\)", "", a).strip()[-1]
    return "이에요" if c == "R" or "가" <= c <= "힣" and (ord(c) - 0xAC00) % 28 else "예요"
star = lambda n: "★" * n + "☆" * (3 - n)
def sites(key, n):
    """원래 문제로 가는 단추. 백준은 번호가 같은 문제, 정올은 확인한 것만"""
    o = [(f"{B}{key}", f"백준 {key}번", "이 문제예요")]; j = n.get("정")
    if j: no, t = j[1:].split(" ", 1); o.append((J + no, f"정올 {no}번", ("같은 문제예요" if j[0] == "=" else "비슷한 문제로 더 연습해요") + f" · {t}"))
    return '<ul class="go">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener"><b>{a}</b> {html.escape(b)}</a></li>' for u, a, b in o) + "</ul>" + ("" if j else "<p>정올에서는 꼭 맞는 문제를 찾지 못했어요. 백준에서 풀어요.</p>")
def slows(e): return "".join(hide(f"🎯 부분 점수 코드 보기 ({html.escape(a)})", plain(re.sub("[«»]", "", c))) for a, c in e["slow"])
def problem(v, e, n, name):
    key = e["site"].split()[1]; a, easy = algo(n); hints = e["hint"].split("\n")
    P = [("문제 읽기", statement(v, e, n) + "<h3>먼저 스스로 생각해 봐요</h3><p>막힐 때만 하나씩 열어 봐요.</p>" + "".join(hide(f"💡 힌트 {i + 1}" if len(hints) > 1 else "💡 힌트", f"<p>{rich(h)}</p>") for i, h in enumerate(hints)))]
    alg = (f'<p class="al"><b>{rich(a)}</b><span>{rich(easy)}</span></p><h3>👀 어떻게 알아챘을까요?</h3><p>{rich(n["눈"])}</p>' + easy_(n))
    # 2권은 스스로 찾는 연습이라 눌러야 보인다
    P.append(("어떤 알고리즘을 쓸까요?", alg if v == 1 else "<p>N의 크기와 문제의 말을 보고 먼저 떠올려 봐요. 아래쪽에는 풀이가 있으니 <b>생각한 다음</b> 내려가요.</p>" + hide("어떤 알고리즘인지 보기", alg)))
    P.append(("왜 이렇게 해야 할까요?", whybox(n) + (note("조심해요", [e["why"]]) if e["why"] else "")))
    if e["plan"]: P.append(("부분 점수 계획표", "<p>작은 경우부터 차례로 점수를 모아요. 점수는 이 사이트의 연습 점수예요.</p>" + table(["이만큼이면", "이 방법으로", "점수"], [[x, y, f"**{z}점**".replace(" ", "")] for x, y, z in e["plan"]]) + slows(e)))
    P.append(("문제에 어떻게 적용할까요?", pairs(n) + f'<div class="key"><b>핵심 생각</b><p>{rich(e["mean"])}</p></div><h3>예제를 한 걸음씩 따라가요</h3><div class="st2"><ol>' + "".join(f"<li>{rich(t)}</li>" for t in e["th"]) + '</ol><div class="btns"><button class="btn pv" type="button">이전</button><button class="btn nx" type="button">다음</button></div></div>' + picture(v, e["fig2"], e["t"] + " 풀이를 그린 그림")))
    P.append(("손으로 해 보기", '<p>표의 <b>?</b> 칸을 먼저 생각한 다음, 눌러서 맞았는지 봐요.</p><div class="hand">' + "".join(map(grid, e["tab"])) + rules(e["rule"]) + '<div class="btns"><button class="btn b all" type="button">모두 열기</button></div></div>'))
    helps = "".join(f"<li><b>{CIR[i]}</b> {rich(h)}</li>" for i, h in enumerate(e["bh"])); new = "".join(f"<li><code>{html.escape(x, quote=False)}</code> {rich(y)}</li>" for x, y in e["new"])
    P.append(("소스코드 힌트", "<h3>🗣️ 코드가 할 일을 말로 먼저</h3><ol>" + "".join(f"<li>{rich(t)}</li>" for t in e["step"]) + f'</ol><h3>⌨️ 빈칸을 채워 완성해요</h3><div class="fill"><div class="cb"><pre><code>{blanks(e["src"])}</code></pre></div><div class="btns"><button class="btn ck" type="button">맞았는지 보기</button><button class="btn b cl" type="button">지우고 다시</button></div><p class="rs" aria-live="polite"></p><h4>빈칸 도움말</h4><ul class="hp">{helps}</ul>' + (f'<h4>🆕 처음 나온 코드</h4><ul class="hp">{new}</ul>' if new else "") + "</div>"))
    P.append(("정답 보기", "<p>빈칸을 모두 채워 본 다음에 열어요. 답은 하나가 아니에요. <b>결과가 같으면</b> 다르게 써도 맞아요.</p>" + hide("정답 코드 보기", answer(e["src"]) + '<p>노란 곳이 빈칸의 답이에요.</p>' + "".join(f"<p>{rich(x)}</p>" for x in (e["note"] or "").split("\n") if x), "")))
    P.append(("직접 내고 채점받기", "<p>완성한 코드를 진짜 채점 사이트에 내 봐요. 새 창으로 열리고, 내려면 그 사이트에 로그인해요.</p>" + sites(key, n)))
    toc, body = sections(P); t = re.sub(r"\*\*|`", "", e["text"].split("\n")[0])
    return dict(name=name, title=e["t"], desc=f'{e["site"]} {e["t"]}: {a}로 푸는 방법을 그림과 표, 빈칸 코드로 쉽게 배워요.', lead=f'{e["site"]}번 문제예요. 사용하는 알고리즘은 <b>{rich(a)}</b>{be(a)}.' if v == 1 else f'{e["site"]}번 문제예요. 어떤 알고리즘을 섞었을까요? 먼저 스스로 떠올려 봐요.', chip=f'난이도 {star(e["star"])}', toc=toc, body=body, algo=a, site=e["site"], star=e["star"], first=t)
def blocks(v, E):
    o = ""
    for e in E:
        k = e["k"]
        if k == "p": o += f"<p>{rich(e['t'])}</p>"
        elif k == "fig": o += picture(v, e["f"], e.get("alt", "개념을 그린 그림"))
        elif k == "note": o += note(e["t"], e["ts"])
        elif k == "table": o += table(e["hd"], e["rows"], e["mono"])
        elif k == "trace": o += f"<h3>👣 손으로 따라가기</h3><p>{rich(e['t'])}</p>" + table(e["hd"], e["rows"], e["mono"])
        elif k == "code": o += f'<div class="ex2 wide"><div><h4>예제 코드</h4>{plain(e["src"])}</div><div><h4>실행 결과</h4><pre class="o">{io(e["out"])}</pre></div></div>'
        elif k == "warm": o += f'<div class="wm"><h3>연습 {e["no"]}</h3>{paras(e["t"])}<h4>실행 예</h4>' + "".join(f'<pre class="o">{io(r)}</pre>' for r in e["runs"]) + hide("💡 힌트", f"<p>{rich(e['hint'])}</p>") + hide("정답 코드 보기", answer(e["src"]) + (f"<p>{rich(e['note'])}</p>" if e["note"] else ""), "") + "</div>"
    return o
def splith(E):
    """h마다 나눈다. 그림의 설명은 그 제목으로"""
    P = []
    for e in E:
        if e["k"] in ("h", "h1"): P.append((rich(e["t"]), []))
        elif P:
            if e["k"] == "fig": e = {**e, "alt": re.sub("<.*?>", "", P[-1][0]) + " 그림"}
            P[-1][1].append(e)
    return P
def cards(cs): return '<div class="cds">' + "".join(f'<div><p><code>{html.escape(c["cmd"], quote=False)}</code> {rich(c["mean"])}</p>{plain(c["src"])}<h4>{html.escape(c["lab"])}</h4><p class="ot">{html.escape(c["out"], quote=False)}</p></div>' for c in cs) + "</div>"
def plist(L): return '<ul class="pl">' + "".join(f'<li><a href="../{p["name"]}/"><b>{i}. {html.escape(p["title"])}</b><span>{p["site"]} · {star(p["star"])}</span><small>{html.escape(p["first"])}</small></a></li>' for i, p in enumerate(L, 1)) + "</ul>"
def unit(v, i, E, U, L, lessons):
    n, lead, less = U; P = []; head = E[0]
    P.append(("먼저 카드 세 장", "<p>이 단원에서 가장 중요한 코드예요. 지금은 구경만 하고, 다 배운 다음에 다시 봐요.</p>" + cards(head["cards"])))
    P += [(t, ("<p>큰 문제를 풀기 전에 쉬운 문제로 준비 운동을 해요. 주황색은 키보드로 넣은 글자예요.</p>" if "몸풀기" in t else "") + blocks(v, x)) for t, x in splith([e for e in E if e["k"] not in ("q", "unit")])]
    P.append(("문제 풀기", "<p>위에서부터 차례대로 풀어요. 문제를 누르면 <b>힌트 → 알고리즘 → 이유 → 적용 → 빈칸 코드 → 정답</b> 순서로 볼 수 있어요.</p>" + plist(L)))
    toc, body = sections(P)
    need = '<p class="need">어려우면 먼저 보고 와요: ' + " ".join(f'<a href="../{k}/">{lessons(k)}</a>' for k in less.split()) + "</p>"
    full = html.escape(head["t"])
    return dict(name=f"adv{v}u{i}", title=n, desc=f"{NAME[v]} {i}단원 {full}. 그림과 쉬운 연습으로 배우고 백준 문제까지 풀어요.", lead=lead, chip=f"{i}단원", toc=toc, body=need + body)
def mock(v, M, Q, A, N):
    i = M["i"]; tot = sum(r[1] for r in M["rows"]); parts = [("시험 보는 방법", f'<ul><li>{M["mins"]}분 동안 4문제, {tot}점 만점이에요. 위쪽의 <b>시작하기</b>를 누르고 혼자 풀어요.</li><li>코드는 Dev-C++ 같은 내 프로그램에서 쓰고, 예제로 확인해요.</li><li>막히면 작은 경우부터 풀어 <b>부분 점수</b>를 받아요.</li><li>시간이 끝나면 풀이를 보고, 맞힌 점수에 표시해요. 총점은 저절로 더해져요.</li></ul><h3>시간은 이렇게 써요</h3>' + table(["언제", "무엇을 하나요?"], M["tm"], cls="l"))]
    for j, (e, (t, hs)) in enumerate(zip(Q, A["H"])):
        n = N[e["site"].split()[1]]; a, easy = algo(n); assert t == e["t"]
        sub = '<div class="sub"><b>내가 맞힌 점수</b>' + "".join(f'<label><input type="checkbox" data-p="{p}"> {rich(x)} <b>{p}점</b></label>' for x, p in e["pts"]) + "</div>"
        sol = f'<p class="al"><b>{rich(a)}</b><span>{rich(easy)}</span></p><h3>👀 어떻게 알아챌까요?</h3><p>{rich(n["눈"])}</p>{easy_(n)}<h3>왜 이렇게 해야 할까요?</h3>{whybox(n)}<h3>문제에 이렇게 적용해요</h3>{pairs(n)}' + paras(e["note"])
        parts.append((f'{html.escape(e["t"])} <small>{sum(p for _, p in e["pts"])}점</small>', statement(v, e, n) + sub + "<h3>막힐 때만 봐요</h3>" + "".join(hide(f"💡 힌트 {k + 1}", f"<p>{rich(h)}</p>") for k, h in enumerate(hs)) + hide("풀이 보기", sol) + hide("정답 코드 보기", answer(e["src"]), "") + slows(e)))
    toc, body = sections(parts); toc = re.sub(r" ?<small>.*?</small>", "", toc)
    timer = rd("timer.html").replace("MIN", str(M["mins"])).replace("TOT", str(tot))
    return dict(name=f"adv{v}m{i}", title=f"모의고사 {i}회", desc=f'{NAME[v]} 모의고사 {i}회. {M["mins"]}분 동안 새 문제 4개를 풀고 힌트와 풀이로 확인해요.', lead=TALK[i], chip=html.escape(M["t"]), toc=toc, body=timer + body, mins=M["mins"], probs=[r[0] for r in M["rows"]], tot=tot)
STEPS = [("문제 읽기", "쉬운 말과 그림으로 읽어요. 막히면 힌트를 <b>하나씩만</b> 열어요."), ("어떤 알고리즘을 쓸까요?", "문제의 어느 말을 보고 알아채는지 배워요."), ("왜 이렇게 해야 할까요?", "그냥 풀 때와 몇 번 계산하는지 견주어 봐요."), ("문제에 어떻게 적용할까요?", "문제의 말이 코드에서 무엇이 되는지 짝지어 봐요."), ("손으로 해 보기", "표의 ? 칸을 생각하고 눌러서 확인해요."), ("소스코드 힌트", "빈칸을 채워 코드를 완성해요."), ("정답 보기", "다 해 본 다음에 열어요."), ("직접 내고 채점받기", "백준과 정올에 내 봐요.")]
WORDS = [["N, M, K", "문제에서 정해 주는 수예요. **N이 얼마나 큰지**가 가장 큰 힌트!"], ["상자, 칸, 배열", "수를 담는 곳이에요. `a[3]`은 a 상자의 3번 칸이에요."], ["줄 세우기, 정렬", "작은 것부터 차례로 놓기예요. `sort`를 써요."], ["이분 탐색", "줄 세운 곳에서 **반씩 줄이며** 찾기예요."], ["구간", "l번부터 r번까지처럼 **이어진 칸들**이에요."], ["점과 길", "도시와 도로처럼 생각해요. 점과 길을 모은 것이 **그래프**예요."], ["트리, 뿌리, 잎", "동그랗게 도는 길이 없는 나무 모양이에요. 맨 위가 **뿌리**, 맨 아래가 **잎**이에요."], ["부모, 자식", "트리에서 바로 위가 부모, 바로 아래가 자식이에요."], ["대장, 부하", "세그먼트 트리에서 구간을 맡은 칸이 대장, 그 구간을 반씩 나눠 맡은 두 칸이 부하예요."], ["재귀", "함수가 **자기 자신을 다시 부르는** 것이에요."], ["DP, 다이나믹", "작은 답을 적어 두고 큰 답에 **다시 쓰는** 방법이에요."], ["1,000,000,007로 나눈 나머지", "답이 너무 커서 나머지만 적으라는 뜻이에요. 코드에서는 `MOD`라고 써요."], ["INF", "\"아직 몰라요, 아직 못 가요\"를 나타내는 **아주 큰 수**예요."], ["long long", "약 21억보다 큰 수를 담는 상자예요."], ["이야기의 수", "한 번 실행해서 **따로 푸는 문제가 몇 개**인지예요. 이야기마다 상자를 비워요!"]]
def start(v, E):
    P = [(t, blocks(v, x)) for t, x in splith(E) if "시작해요" not in t and "이 책은" not in t and "무엇이 다를까요" not in t or "대회 문제는" in t]
    if v == 2: P.insert(0, ("고급 1과 무엇이 다를까요?", table(["고급 1", "고급 2"], [["단원 이름이 힌트예요.", "**어떤 방법인지** 스스로 찾아요."], ["힌트가 세 개예요.", "힌트가 **하나**예요."], ["만점 풀이만 봐요.", "**부분 점수**부터 차례로 풀어요."], ["천천히 풀어요.", "모의고사는 **시계**를 켜고 풀어요."]])))
    P.append(("문제가 어려워 보일 때", "<p>알고리즘 이름을 몰라도 괜찮아요. 아래 네 가지를 차례로 물어보면 길이 보여요.</p>" + table(["나에게 묻기", "예) 구간 합 구하기"], [["**① 무엇을 구하나요?** 한 문장으로 말해 봐요.", "l번부터 r번까지 더한 수"], ["**② 작은 예제를 손으로 풀면?** 내가 하는 일을 지켜봐요.", "1 + 4 + 1을 더해서 6"], ["**③ 그대로 하면 몇 번 계산하나요?** 1억 번이 넘으면 느려요.", "10만 × 10만 = 100억 번. 너무 느려요!"], ["**④ 똑같은 일을 또 하는 곳은 어디인가요?** 거기를 줄이는 것이 알고리즘이에요.", "같은 수를 자꾸 또 더해요 → 미리 더해 적어 둬요"]], cls="l") + note("알고리즘은 외우는 마법이 아니에요", ["**같은 일을 두 번 하지 않는 방법**일 뿐이에요. 처음 읽고 모르는 것은 당연해요. 힌트를 열어도 지는 게 아니에요!"])))
    P.append(("자주 나오는 말", table(["말", "쉬운 뜻"], WORDS, cls="l")))
    P.append(("문제마다 이 차례로 배워요", "<ol>" + "".join(f"<li><b>{a}</b><br>{b}</li>" for a, b in STEPS) + "</ol>" + note("별은 어려운 정도예요", ["★☆☆ 쉬워요", "★★☆ 생각해야 해요", "★★★ 도전! 선생님과 함께 풀어도 좋아요."]) + (note("점수에 대해", ["부분 점수 계획표의 점수는 **이 사이트의 연습 점수**예요. 백준에서는 모든 경우를 맞혀야 '맞았습니다'가 나와요."]) if v == 2 else "")))
    P.append(("Dev-C++ 준비하기", "<p>코드는 모두 <b>C++14</b>예요. 켜지 않으면 <code>for(int y : g[x])</code>에서 오류가 나요.</p><ol><li>메뉴에서 <b>도구 → 컴파일러 설정</b>을 눌러요.</li><li><b>컴파일러 추가 명령</b> 칸을 체크하고 <code>-std=c++14</code>라고 써요.</li></ol>"))
    toc, body = sections(P); lead = "새 알고리즘 15가지를 쉬운 것부터 배우고 백준 문제 32개를 풀어요. <b>다이나믹과 그래프</b>까지 배우고 오면 좋아요." if v == 1 else "알고리즘이 <b>둘씩 섞인</b> 문제 13개와 모의고사 3회를 풀어요. 고급 1을 먼저 배우고 와요."
    return dict(name=f"adv{v}start", title="시작하기 전에", desc=f"{NAME[v]}을 공부하는 차례와 준비할 것을 알려 줘요.", lead=lead, chip=NAME[v], toc=toc, body=body)
def end(v, E):
    P = [(t.replace("1권에서 배운 것", "이런 문제는 이 방법으로").replace("2권에서 배운 것", "이렇게 섞어요"), blocks(v, x)) for t, x in splith(E) if "오답 노트" not in t]
    toc, body = sections(P)
    return dict(name=f"adv{v}end", title="대회 점수 올리기" if v == 1 else "대회 준비 마무리", desc=f"{NAME[v]}에서 배운 것을 한눈에 정리하고 대회에서 점수를 더 받는 방법을 알아봐요.", lead="새 알고리즘 15단원과 32문제를 모두 만났어요. 어떤 문제에 어떤 방법을 쓰는지 한눈에 봐요." if v == 1 else "섞인 문제 13개와 모의고사 12문제를 모두 만났어요. 틀린 문제를 <b>다시 푸는 것</b>이 상을 받는 지름길이에요.", chip="정리", toc=toc, body=body)
# 교재 글 가운데 사이트에서 더 쉽게 바꾼 말: (문제 번호 또는 None=모두, 바꿀 말, 새 말). 교재에서 말이 바뀌면 여기서 멈춘다
FIX = [(None, "첫 줄에 이야기의 수", "첫 줄에 이야기(따로 푸는 문제)의 수"), (None, "아이들에게 먼저", "자식에게 먼저"), (None, "공짜로 지나가면 아래층으로 내려가요", "공짜로 지나가면 다음 층으로 가요"),
    ("11657", "첫 번째에는 3번과 2번 도시의 시간만 몰라요 → 알아요로 바뀌어요.", "첫째 바퀴에는 1 → 3과 1 → 2만 쓸모가 있어요. 2번과 3번 도시의 시간을 알게 돼요."), ("11657", "두 번째에는 3→4와 2→3이", "둘째 바퀴에는 3→4와 2→3이"), ("11657", '["1번", ["0", "5"', '["첫째 바퀴", ["0", "5"'), ("11657", '["2번", ["0"', '["둘째 바퀴", ["0"'), ("11657", '["3번", ["0"', '["셋째 바퀴", ["0"'),
    ("11868", "3, 5, 7도 해 봐요.", "3, 5, 7도 해 봐요. (3과 5는 위 표와 같고, 7만 달라요)"), ("2098", "dp의 칸을 말로 풀어 봐요.", "dp의 칸을 말로 풀어 봐요. (스위치는 맨 오른쪽이 0번 도시예요)"),
    ("1162", "1층은 포장 0개, 2층은 포장 1개!", "첫째 층은 포장 0개, 둘째 층은 포장 1개!"), ("3176", "4과 ", "4와 "), ("9370", '"교차로"', '"도착한 곳"'), ("5419", "y를 1, 2, 3 …번으로 바꿔요.", "y를 1, 2, 3 …번으로 바꿔요. **높은 섬이 1번**이에요.")]
DATA = {v: json.loads(rd(f"vol{v}.json")) for v in (1, 2)}
for no, a, b in FIX:
    n = 0
    for E in DATA.values():
        for i, e in enumerate(E):
            if no and (e["k"] != "q" or e["site"] != "백준 " + no): continue
            s = json.dumps(e, ensure_ascii=False); k = s.count(a)
            if k: n += k; E[i] = json.loads(s.replace(a, b))
    assert n, (no, a)
NOTE = {v: notes(v) for v in (1, 2)}
def menu(v):
    return (("adv%dstart" % v, "시작하기 전에"), *((f"adv{v}u{i}", u[0]) for i, u in enumerate(UNITS[v], 1)), *((f"adv2m{i}", f"모의고사 {i}회") for i in (1, 2, 3) if v == 2), (f"adv{v}end", "대회 점수 올리기" if v == 1 else "대회 준비 마무리"))
def pages(v, lessons):
    """→ [쪽 …] 차례대로. 문제 쪽에는 unit(단원 이름)이 들어 있다"""
    E = DATA[v]; N = NOTE[v]; at = [i for i, e in enumerate(E) if e["k"] == "unit"]; out = [start(v, E[:at[0]])]; used = set()
    stop = [i for i in range(at[-1], len(E)) if E[i]["k"] in ("h1", "mock")][0]; at.append(stop)
    for i, u in enumerate(UNITS[v], 1):
        X = E[at[i - 1]:at[i]]; L = []
        for e in X:
            if e["k"] == "q": k = e["site"].split()[1]; used.add(k); L.append({**problem(v, e, N[k], f"adv{v}u{i}p{len(L) + 1}"), "unit": f"adv{v}u{i}"})
        out.append({**unit(v, i, X, u, L, lessons), "probs": [p["title"] for p in L]}); out += L
    if v == 2:
        M = [i for i, e in enumerate(E) if e["k"] == "mock"]
        for m in M:
            a = next(i for i in range(m, len(E)) if E[i]["k"] == "after"); Q = [e for e in E[m:a] if e["k"] == "q"]; used |= {e["site"].split()[1] for e in Q}; out.append(mock(v, E[m], Q, E[a], N)); stop = a + 1
    assert used == set(N), used ^ set(N)
    return out + [end(v, E[stop:])]
