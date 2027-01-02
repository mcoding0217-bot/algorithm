"""만든 쪽에서 코드를 그대로 꺼내 컴파일하고, 쪽에 적힌 실행 예와 같은지 본다. 링크와 그림이 있는지도 본다: py src/adv/test.py"""
import html, os, pathlib, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = pathlib.Path(__file__).resolve().parents[2]; GPP = r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin\g++.exe"
ENV = {**os.environ, "PATH": os.path.dirname(GPP) + ";" + os.environ["PATH"]}; sys.stdout.reconfigure(encoding="utf-8")
text = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s)); bad = []; jobs = []; hosts = {}; PRE = r'<pre tabindex="0"><code>(.*?)</code></pre>'
for f in sorted([*R.glob("adv1*/index.html"), *R.glob("adv2*/index.html")]):
    n = f.parent.name; t = f.read_text(encoding="utf-8"); body = t[t.index('<div class="wrap">'):]
    for u in re.findall(r'(?:href|src)="(\.\./[^"?#]*)', body):
        p = (f.parent / u).resolve()
        if not (p / "index.html" if u.endswith("/") else p).exists(): bad.append(f"{n} 없는 링크 {u}")
    for u in re.findall(r'href="(https?://[^"]+)"', body): hosts.setdefault(u, n)
    for i in re.findall(r'href="#(s\d+)"', body):
        if f'id="{i}"' not in body: bad.append(f"{n} 차례 {i}")
    if re.search(r"\{\{[A-Z]+\}\}|«|»|\*\*|None|undefined", text(re.sub(r"<script.*?</script>", "", body, flags=re.S))): bad.append(f"{n} 남은 기호")
    for src in re.findall(PRE, body, re.S):      # 모든 코드는 적어도 컴파일되어야 한다
        if "main()" in src: jobs.append((n, text(src), []))
    def add(src, ex): jobs.append((n, text(src), ex))
    ex2 = lambda s: [(text(a), text(b)) for a, b in re.findall(r'<h4>입력[^<]*</h4><pre>(.*?)</pre></div><div><h4>출력[^<]*</h4><pre>(.*?)</pre>', s, re.S)]
    if re.match(r"adv\du\d+p\d", n):
        E = ex2(body); assert E, n; C = re.findall(PRE, body, re.S); [add(c, E) for c in C]
        fill = re.search(r'<div class="fill">.*?<pre><code>(.*?)</code></pre>', body, re.S)[1]
        whole = text(re.sub(r'<span class="bk"><b>.</b><input data-a="(.*?)".*?></span>', r"\1", fill, flags=re.S))
        if re.sub(r"\s", "", whole) != re.sub(r"\s", "", text(C[-1])): bad.append(f"{n} 빈칸 코드와 정답이 다름")
        if "acmicpc.net/problem/" not in body: bad.append(f"{n} 백준 링크 없음")
    elif re.match(r"adv2m", n):
        for s in re.split(r"(?=<section id=)", body):
            if ex2(s): [add(c, ex2(s)) for c in re.findall(PRE, s, re.S)]
    else:
        for s in re.split(r'(?=<div class="wm">)', body)[1:]:
            runs = re.findall(r'<pre class="o">(.*?)</pre>', s, re.S); add(re.search(PRE, s, re.S)[1], [("\n".join(text(x) for x in re.findall(r"<i>(.*?)</i>", r, re.S)), text(re.sub(r"<i>.*?</i>", "", r, flags=re.S))) for r in runs])
        for c, o in re.findall(r'예제 코드</h4>' + PRE + r'.*?<pre class="o">(.*?)</pre>', body, re.S): add(c, [("", text(o))])
only = {}
for n, c, e in jobs: only.setdefault((n, c), []).extend(e)
def go(a):
    (n, c), E = a
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        open(d + "/a.cpp", "w", encoding="utf-8").write(c); x = subprocess.run([GPP, "-std=c++14", "-O1", "a.cpp", "-o", "a.exe"], cwd=d, env=ENV, capture_output=True)
        if x.returncode: return f"{n} 컴파일 오류 {x.stderr.decode('utf8', 'replace')[:300]}"
        for i, w in E:
            o = subprocess.run([d + "/a.exe"], input=i.encode() + b"\n", env=ENV, capture_output=True, timeout=20).stdout.decode("utf8", "replace")
            if o.split() != w.split(): return f"{n} 결과 다름\n입력 {i!r}\n나옴 {o[:200]!r}\n적힘 {w[:200]!r}"
with ThreadPoolExecutor(max(2, (os.cpu_count() or 4) - 2)) as x: bad += [r for r in x.map(go, only.items()) if r]
print(f"코드 {len(only)}개, 실행 예 {sum(map(len, only.values()))}개, 바깥 링크 {len(hosts)}개"); print("\n".join(bad) if bad else "모두 맞음")
if "-l" in sys.argv: print("\n".join(f"{b} {a}" for a, b in hosts.items()))
