"""src/를 고친 뒤 py build.py 로 index.html과 문제별 <번호>/index.html을 다시 만든다."""
import html, pathlib, re
R = pathlib.Path(__file__).resolve().parent; S = R / "src"
rd = lambda f: (S / f).read_text(encoding="utf-8")
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=swap" rel="stylesheet">\n'
def make(src, out, code=""):
    t = rd(src)
    c = re.sub(r"(//.*)", r'<span class="c">\1</span>', html.escape(code, quote=False)).rstrip()
    for k, v in {"FONT": FONT, "CSS": rd("style.css"), "WHEEL": rd("wheel.js"), "CODE": c}.items():
        t = t.replace("{{" + k + "}}", v)
    out.parent.mkdir(exist_ok=True); out.write_text(t, encoding="utf-8", newline="\n")
make("index.html", R / "index.html")
make("2725.html", R / "2725" / "index.html", rd("2725.cpp"))
make("1664.html", R / "1664" / "index.html", rd("1664.cpp"))

# 1116부터는 공통 틀 page.html에 내용을 끼워 넣는다. 내용 파일: 첫 3줄 TITLE/DESC/LEAD, 본문, <!--notes-->, <!--js-->
def page(no):
    head = rd(f"{no}.html").split("\n", 3)
    body, rest = head[3].split("<!--notes-->"); notes, js = rest.split("<!--js-->")
    code = re.sub(r"(//.*)", r'<span class="c">\1</span>', html.escape(rd(f"{no}.cpp"), quote=False)).rstrip()
    v = {"NO": str(no), "FONT": FONT, "CSS": rd("style.css"), "BODY": body, "NOTES": notes, "JS": js, "CODE": code}
    v.update(dict(l.split(": ", 1) for l in head[:3]))
    t = re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], rd("page.html"))
    (R / str(no)).mkdir(exist_ok=True); (R / str(no) / "index.html").write_text(t, encoding="utf-8", newline="\n")
for no in (1116, 1124, 1869, 1694, 1635, 1671, 1257, 1075, 1118, 1330, 1479, 1512, 1977, 1219, 1729, 1813, 1662): page(no)
