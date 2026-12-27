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
