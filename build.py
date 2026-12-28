"""src/를 고친 뒤 py build.py 로 index.html과 문제별 <번호>/index.html을 다시 만든다."""
import hashlib, html, json, pathlib, re
R = pathlib.Path(__file__).resolve().parent; S = R / "src"
rd = lambda f: (S / f).read_text(encoding="utf-8")
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=swap" rel="stylesheet">\n'
# 모든 페이지 위쪽의 메뉴. up은 첫 화면까지의 길, on은 지금 있는 메뉴
MENU = (("algo", "알고리즘"), ("cout", "cout"), ("cin", "cin"), ("if", "if"), ("for", "for"), ("while", "while"), ("check1", "확인문제 1"),
        ("for2", "다중 for"), ("check2", "확인문제 2"), ("array", "1차원 배열"), ("check3", "확인문제 3"), ("array2", "2차원 배열"), ("check4", "확인문제 4"),
        ("string", "string"), ("check5", "확인문제 5"), ("function", "함수"), ("check6", "확인문제 6"), ("recursion", "재귀함수"), ("check7", "확인문제 7"),
        ("struct", "구조체"), ("check8", "확인문제 8"), ("pointer", "포인터"), ("check9", "확인문제 9"))
def menu(up, on):
    return '<nav class="menu" aria-label="메뉴">' + "".join(f'<a href="{up}{"" if k == "algo" else k + "/"}"{" class=ck" if k[:5] == "check" else ""}{" aria-current=" + chr(34) + "true" + chr(34) if k == on else ""}>{n}</a>' for k, n in MENU) + "</nav>"
def make(src, out, code="", nav=menu("../", "algo")):
    t = rd(src)
    c = re.sub(r"(//.*)", r'<span class="c">\1</span>', html.escape(code, quote=False)).rstrip()
    for k, v in {"FONT": FONT, "CSS": rd("style.css"), "LESSON": rd("lesson.css").rstrip(), "WHEEL": rd("wheel.js"), "CODE": c, "MENU": nav}.items():
        t = t.replace("{{" + k + "}}", v)
    out.parent.mkdir(exist_ok=True); out.write_text(t, encoding="utf-8", newline="\n")
make("index.html", R / "index.html", nav=menu("./", "algo"))
make("array.html", R / "array" / "index.html", nav=menu("../", "array"))
make("array2.html", R / "array2" / "index.html", nav=menu("../", "array2"))
make("2725.html", R / "2725" / "index.html", rd("2725.cpp"))
make("1664.html", R / "1664" / "index.html", rd("1664.cpp"))

# 1116부터는 공통 틀 page.html에 내용을 끼워 넣는다. 내용 파일: 첫 3줄 TITLE/DESC/LEAD, 본문, <!--notes-->, <!--js-->
# 본문의 <!--play 안내--> 자리에는 단계 보기와 내 입력 칸이 들어간다
PLAY = """<div class="two"><div><div class="say" id="say" aria-live="polite"></div><div class="btns"><button class="btn" id="prev">이전</button><button class="btn" id="next">다음</button><button class="btn" id="first">처음부터</button></div></div><div id="map"></div></div>
<h3>내 숫자로 해 보기</h3><p>%s</p><form id="f"><textarea id="t" aria-label="내 입력" spellcheck="false"></textarea><p id="err" class="ccw" role="alert"></p><div class="btns"><button class="btn">이 입력으로 과정 보기</button><button class="btn b" type="button" id="ex">문제 예제로</button></div></form>"""
def page(no):
    head = rd(f"{no}.html").split("\n", 3)
    body, rest = head[3].split("<!--notes-->"); notes, js = rest.split("<!--js-->")
    if "<!--play " in body: js = rd("play.js") + js.lstrip("\n")   # 새 형식 페이지만 도우미를 쓴다
    body = re.sub(r"<!--play (.*?)-->", lambda m: PLAY % m[1], body)
    code = re.sub(r"(//.*)", r'<span class="c">\1</span>', html.escape(rd(f"{no}.cpp"), quote=False)).rstrip()
    v = {"NO": str(no), "FONT": FONT, "CSS": rd("style.css"), "BODY": body, "NOTES": notes, "JS": js, "CODE": code, "MENU": menu("../", "algo")}
    v.update(dict(l.split(": ", 1) for l in head[:3]))
    t = re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("page.html"))
    (R / str(no)).mkdir(exist_ok=True); (R / str(no) / "index.html").write_text(t, encoding="utf-8", newline="\n")
for no in (1116, 1124, 1869, 1694, 1635, 1671, 1257, 1075, 1118, 1330, 1479, 1512, 1977, 1219, 1729, 1813, 1662,
           12498, 12499, 12494, 12491, 12492, 12493, 21025, 21026, 21027, 21028, 21029, 21030, 21031, 21032,
           8565, 8566, 8567, 8568, 8569, 8570, 8571, 8604, 8605, 8606, 8607, 8608, 8609, 8595, 8596, 8597, 8598): page(no)

# 문법 학습 페이지: src/lessons/<이름>.html. 첫 3줄 TITLE/DESC/LEAD, 그림, <!--body-->, 본문(section마다 h2), <!--js-->
NAMES = dict(MENU)
def nextlink(name):
    at = [k for k, _ in MENU].index(name); k, n = (MENU[at + 1:] or MENU)[0]
    return f'<a class="btn" style="text-decoration:none;display:inline-flex;align-items:center" href="../{"" if k == "algo" else k + "/"}">{n}{" 문제 풀러 가기" if k == "algo" else " 풀기" if k[:5] == "check" else " 배우기"}</a>'
def lesson(name):
    head = rd(f"lessons/{name}.html").split("\n", 3)
    hero, rest = head[3].split("<!--body-->"); body, js = rest.split("<!--js-->")
    parts = re.split(r"<section><h2>(.*?)</h2>", body); toc = ""; out = parts[0]
    for i in range(1, len(parts), 2):
        n = i // 2 + 1; toc += f'<a href="#s{n}">{n} {parts[i]}</a>'; out += f'<section id="s{n}"><h2>{n}. {parts[i]}</h2>{parts[i + 1]}'
    v = {"FONT": FONT, "CSS": rd("style.css"), "LESSON": rd("lesson.css").rstrip(), "MENU": menu("../", name), "ENGINE": rd("lesson.js").rstrip(), "JS": js.strip(),
         "HERO": hero.strip(), "BODY": out.strip(), "TOC": toc, "NEXT": nextlink(name)}
    v.update(dict(l.split(": ", 1) for l in head[:3]))
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("lesson.html")), encoding="utf-8", newline="\n")
for name in ("cout", "cin", "if", "for", "while", "for2", "string", "function", "recursion", "struct", "pointer"): lesson(name)

# 확인문제: src/checks/<번호>.txt. 문제는 --- 로 나누고, 첫 줄은 종류(f 빈칸, o 결과, e 틀린 줄, c 고르기)와 질문, 그다음은 코드,
# "> in/out/ans/opt/why: "는 입력, 결과, 정답(;;로 여러 개), 보기, 설명. e의 정답은 "줄 번호 ;; 고친 줄"
def check(no, *topics):
    data = []
    for block in rd(f"checks/{no}.txt").strip().split("\n---\n"):
        ls = block.split("\n"); t, _, q = ls[0].partition(" ")
        m = dict(l[2:].split(": ", 1) for l in ls[1:] if l.startswith("> "))
        d = {"t": t, "q": q or "화면에 무엇이 나올까요?", "c": "\n".join(l for l in ls[1:] if not l.startswith("> ")), "why": m["why"]}
        multi = lambda s: s.replace("\\n", "\n")
        for k in ("in", "out"):
            if k in m: d[k] = multi(m[k])
        a = m["ans"].split(" ;; ")
        if t == "f": d["ans"] = a
        elif t == "o": d["ans"] = [multi(m["ans"])]
        elif t == "e": d["ans"] = int(a[0]); d["fix"] = a[1]
        else: d["ans"] = int(a[0]); d["opt"] = m["opt"].split(" ;; ")
        data.append(d)
    assert len(data) == 30, (no, len(data))
    name = f"check{no}"
    v = {"TITLE": NAMES[name], "TOPIC": ", ".join(NAMES[t] for t in topics), "NAME": name, "FONT": FONT, "CSS": rd("style.css"), "MENU": menu("../", name), "NEXT": nextlink(name),
         "DATA": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"),
         "BACK": "".join(f'<a class="btn b" style="text-decoration:none;display:inline-flex;align-items:center" href="../{t}/">{NAMES[t]}</a>' for t in topics)}
    (R / name).mkdir(exist_ok=True); (R / name / "index.html").write_text(re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("check.html")), encoding="utf-8", newline="\n")
for a in ((1, "cout", "cin", "if", "for", "while"), (2, "for2"), (3, "array"), (4, "array2"), (5, "string"), (6, "function"), (7, "recursion"), (8, "struct"), (9, "pointer")): check(*a)

# 브라우저가 예전 페이지를 10분쯤 기억해서 메뉴가 옛날 모습으로 보이는 일을 막는다.
# 사이트 안의 링크마다 판 번호를 붙이면, 내용을 고칠 때마다 번호가 바뀌어 새 페이지를 받아 온다.
VER = hashlib.md5(b"".join(p.read_bytes() for p in sorted([*S.rglob("*.*"), R / "build.py"]))).hexdigest()[:8]
for f in [R / "index.html", *(p for p in R.glob("*/index.html") if p.parent != S)]:
    f.write_text(re.sub(r'href="((?:\.\.?/)(?:\w+/)?|\w+/)"', rf'href="\1?v={VER}"', f.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
