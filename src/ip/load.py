"""정보처리기능사(필기): 쉬운 글 형식을 화면으로 바꾼다.
수업 src/ip/ip*.txt
  TITLE: / LEAD: / % 그림(머리 그림) 다음에 "== 제목"마다 한 칸. "== 퀴즈"는 문제 형식으로 쓴다
  "% [상자] → [*노란 상자] [+초록] [-회색]"은 그림 한 줄(//는 줄 바꿈, 기호로 시작하는 글은 [\\* ...]), "~ 그림 || 설명"은 한 걸음씩 보기
  "* 낱말 :: 뜻"은 표이자 낱말 카드, "|a|b|"는 표, "- "는 목록, "### "는 작은 제목, "! "는 노란 안내, ```는 코드
문제 src/ip/q1~q7.txt(단원 문제 20개), q8~q10.txt(집중 문제 20개), m1~m8.txt(모의고사 60개, m4부터는 쉬운 개념 문제, "# 1"은 그 아래가 1단원이라는 뜻)
  "? 질문" / "@표이름"과 "|a|b|" / "`언어" 다음 줄부터 코드("`py!"처럼 !가 있으면 test.py가 돌려 보고 답과 견준다. "`sql#"은 나온 줄 수와 견준다) / "> 정답 ;; 오답 ;; 오답 ;; 오답" / "= 풀이"
  정답은 늘 맨 앞에 쓴다. 화면의 차례는 shuffle()이 섞는다"""
import hashlib, html, pathlib, random, re
D = pathlib.Path(__file__).resolve().parent
UNITS = ["프로그래밍 언어", "네트워크·DB 기초", "화면 구현·UI", "SQL", "테스트·배포", "운영체제·개발 환경", "백업·형상 관리"]
LANG = {"c": "C", "java": "자바", "py": "파이썬", "js": "자바스크립트", "sql": "SQL"}
def esc(s): return html.escape(s, quote=False)
def rich(s):      # 굵게, 코드, 작은 글씨, 사이트 안의 링크만 살리고 나머지 < >는 글자로 보여 준다
    return re.sub(r'&lt;(/?(?:b|code|small|br)|a href="\.\./[^"]*"|/a)&gt;', r"<\1>", s.replace("<", "&lt;").replace(">", "&gt;"))
def pic(s):
    out = ""
    for row in s.split(" // "):
        out += '<div class="pr">' + "".join(
            f'<span class="bb{ {"*": " y", "+": " g", "-": " n"}.get(m[1], "")}">{rich(m[2])}</span>' if m[2] is not None else f"<i>{rich(m[0].strip())}</i>" if m[0].strip() else ""
            for m in re.finditer(r"\[([*+\\-]?)(.*?)\]|[^\[]+", row)) + "</div>"
    return f'<div class="pp">{out}</div>'
def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    if rows[0].startswith("| |"): cells[0] = [""] + [c.strip() for c in rows[0][3:].strip("|").split("|")]
    return '<div class="scroll"><table class="tb"><tr>' + "".join(f"<th>{rich(c)}</th>" for c in cells[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{rich(c)}</td>" for c in r) + "</tr>" for r in cells[1:]) + "</table></div>"
def code(ls): return f'<pre tabindex="0"><code>{esc(chr(10).join(ls))}</code></pre>'
def shuffle(q, opts):
    """보기를 섞는다. 수만 있으면 작은 것부터 놓고, '없다'와 '같다'는 맨 뒤에 둔다. (보기, 정답 자리)"""
    n = [re.fullmatch(r"(-?\d+(?:\.\d+)?)([^\d\s,.]*)", o) for o in opts]
    if all(n) and len({m[2] for m in n}) == 1: out = sorted(opts, key=lambda o: float(re.match(r"-?[\d.]+", o)[0]))
    else:
        out = opts[:]; random.Random(hashlib.md5(q.encode()).hexdigest()).shuffle(out)
        out.sort(key=lambda o: o in ("없다", "모두 같다", "셋 다 같다", "오류"))
    return out, out.index(opts[0])
def questions(text):
    Q, unit = [], 0
    for ch in re.split(r"(?m)^(?=\? |# \d)", text.strip() + "\n"):
        ls = ch.rstrip("\n").split("\n")
        if not ch.strip(): continue
        if ls[0].startswith("# "): unit = int(ls[0][2:]); continue
        q = ls[0][2:]; body, tabs, src, lang, run, i = "", {}, [], "", False, 1
        while not ls[i].startswith("> ") or lang and not any(l.startswith("= ") for l in ls[i + 1:i + 2]):
            l = ls[i]; i += 1
            if lang: src.append(l)
            elif l[0] == "`": lang = l[1:].rstrip("!#"); run = l[-1] if l[-1] in "!#" else ""
            else:
                name = l[1:] if l[0] == "@" else ""; rows = []
                if not name: i -= 1
                while ls[i].startswith("|"): rows.append(ls[i]); i += 1
                assert rows, ch
                tabs[name] = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
                body += (f'<p class="tn">&lt;{name}&gt; 테이블</p>' if name else "") + table(rows)
        if lang: body += f'<p class="tn">{LANG[lang]}</p>' + code(src)
        opts = ls[i][2:].split(" ;; "); why = ls[i + 1]; assert why.startswith("= ") and len(ls) == i + 2, ch
        assert len(opts) == 4 and len(set(opts)) == 4, ch
        o, a = shuffle(q + str(src), opts)
        Q.append({"q": rich(q), "b": body, "o": o, "a": a, "w": rich(why[2:]), "u": unit, "run": run, "lang": lang, "src": "\n".join(src), "tabs": tabs})
    return Q
def public(Q): return [{k: q[k] for k in "qboawu"} for q in Q]
def lesson(name):
    """수업 글 → (제목, 소개, 머리 그림, 본문, 낱말 [[낱말, 뜻]], 퀴즈)"""
    t = (D / f"{name}.txt").read_text(encoding="utf-8").strip(); head, *secs = re.split(r"(?m)^== ", t)
    title, lead, *hero = head.strip().split("\n"); words, body, quiz = [], "", []
    for s in secs:
        h, _, rest = s.partition("\n")
        if h == "퀴즈": quiz = questions(rest); continue
        body += f"<section><h2>{h}</h2>"; ls = rest.strip().split("\n"); i = 0
        def take(p):
            nonlocal i; g = []
            while i < len(ls) and ls[i].startswith(p): g.append(ls[i][len(p):]); i += 1
            return g
        while i < len(ls):
            l = ls[i]
            if l == "```":
                j = ls.index("```", i + 1); body += code(ls[i + 1:j]); i = j + 1
            elif l.startswith("* "):
                g = [x.split(" :: ", 1) for x in take("* ")]; words += [[esc(a), rich(b)] for a, b in g]
                body += '<div class="scroll"><table class="wd">' + "".join(f'<tr><th class="l" scope="row">{esc(a)}</th><td class="l">{rich(b)}</td></tr>' for a, b in g) + "</table></div>"
            elif l.startswith("~ "):
                g = [x.split(" || ", 1) for x in take("~ ")]
                body += '<div class="sp"><div class="sf">' + "".join(f'<div class="s1"><p class="sn">{n} / {len(g)}</p>{pic(a)}<p>{rich(b)}</p></div>' for n, (a, b) in enumerate(g, 1)) + '</div><div class="btns"><button class="btn b">이전</button><button class="btn">다음</button></div></div>'
            elif l.startswith("- "): body += "<ul>" + "".join(f"<li>{rich(x)}</li>" for x in take("- ")) + "</ul>"
            elif l[0] == "@": body += f'<p class="tn">&lt;{l[1:]}&gt; 테이블</p>'; i += 1
            elif l[0] == "|": body += table(["|" + x for x in take("|")])
            else:
                body += pic(l[2:]) if l.startswith("% ") else f"<h3>{rich(l[4:])}</h3>" if l.startswith("### ") else f'<div class="note">{rich(l[2:])}</div>' if l.startswith("! ") else l if l.startswith("<div") else f"<p>{rich(l)}</p>"
                i += 1
        body += "</section>\n"
    assert len(quiz) == 4, name
    return title[7:], lead[6:], "".join(pic(x[2:]) for x in hero if x), body, words, quiz
