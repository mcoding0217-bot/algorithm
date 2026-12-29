"""C++ 코드를 C언어 코드로 바꾼다: cout은 printf, cin은 scanf. 정수(int), 긴 정수(long long), 글자(char)만 다룬다. c(코드)를 불러 쓰고, 바꾼 다음에는 꼭 gcc로 확인한다"""
import re
TOK = re.compile(r'''"(?:\\\\.|\\.|[^"\\])*"|'(?:\\.|[^'])*'|<<|>>|[()]|.''', re.S)
def split(s, op):
    out, d = [""], 0
    for t in TOK.findall(s):
        if t in "()": d += 1 if t == "(" else -1
        if t == op and not d: out.append("")
        else: out[-1] += t
    return [x.strip() for x in out]
def c(code):
    esc = "&lt;&lt;" in code or "&gt;&gt;" in code
    if esc: code = code.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    kind = {n.split("=")[0].split("[")[0].strip(): t for t, ns in re.findall(r"\b(int|long long|char) ([^;(){]+?)(?:;|\) \{| :)", code) for n in ns.split(",")}
    f = lambda e: "%c" if e[0] == "'" or kind.get(re.sub(r"\[.*", "", e)) == "char" else "%lld" if "long long" in e or any(kind.get(w) == "long long" for w in re.findall(r"[A-Za-z_]\w*", e)) else "%d"
    def out(m):
        fmt, args = "", []
        for e in split(m[1], "<<")[1:]:
            if e[0] == '"': fmt += e[1:-1].replace("%", "%%")
            elif re.fullmatch(r"'(\\?.)'", e): fmt += e[1:-1]
            else: fmt += f(e); args.append(e)
        return f'printf("{fmt}"' + "".join(", " + a for a in args) + ");"
    def inp(m):
        v = split(m[1], ">>")[1:]
        return 'scanf("' + "".join((" " if i or f(e) == "%c" else "") + f(e) for i, e in enumerate(v)) + '", ' + ", ".join("&" + e for e in v) + ")"
    code = re.sub(r'\bcout((?:"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'])*\'|[^;"\'])*);', out, code); code = re.sub(r"\bcin((?: >> [^;&|)]+)+)", inp, code)
    return code.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") if esc else code
