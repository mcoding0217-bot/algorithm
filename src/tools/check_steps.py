"""문법 수업의 '한 줄씩 따라가기' 점검: 그림의 마지막 출력과 진짜로 실행한 결과를 견준다. 쓰는 법: py src/tools/check_steps.py <포트> type skip ctype pyfloat ...  (퀴즈 코드도 함께 본다)
다른 입력은 아래 MORE에 적는다"""
import concurrent.futures as F, json, os, pathlib, subprocess, sys, tempfile
from check_code import run, norm
R = pathlib.Path(__file__).resolve().parents[2]; os.chdir(R)
NUM = lambda *a: [str(x) for x in a]
MORE = {"정수 나누기와 소수 나누기": ["6 3", "99 7", "1 99", "50 8"], "넘치는 int": NUM(1, 46340, 46341, 65536, 99999), "글자와 글자 번호": ["Y", "M"], "참과 거짓 담기": NUM(0, 10, 11), "소수 둘째 자리까지": ["1 8", "3 8", "5 8", "99 1", "2 3", "1 99"],
        "3의 배수 건너뛰기": NUM(1, 3, 12), "번호로 고르기": NUM(0, 1, 3, 9), "break를 빼먹으면": NUM(0, 2, 5), "글자로 고르는 계산기": ["3 + 4", "5 - 9", "8 / 2"], "빼고 더하기": ["0", "-5 0", "1 2 3 4 5 6 7 0"],
        "절반 구하기": ["0.5", "152.5", "3.14", "999"], "나누기 세 가지": ["1 8", "3 8", "5 8", "6 3", "1 99", "99 8"], "세 과목의 평균": ["100 100 100", "0 0 1", "70 80 95"], "가장 작은 약수 찾기": NUM(2, 97, 49), "0보다 큰 수만 더하기": ["0", "-1\n0", "9\n-9\n9\n0"],
        "같은 수는 한 번만": ["7", "1 1 1 1", "9 8 7 6 5 4 3 2"], "처음 다시 나온 수": ["1 2 3", "5 5"], "똑같이 나누어 담기": ["7 9", "999 27", "5 5"], "필요한 버스의 수": ["90 45", "1 999", "7 3"], "빠른 입력으로 더하기": ["1\n-5", "6\n1\n2\n3\n4\n5\n6"]}
def page(name, port):
    js = "const M=" + json.dumps(MORE) + ";if(typeof PROGS=='undefined')return {o:[],q:[]};const o=[];for(const p of PROGS)for(const t of [p.inp||'',...(M[p.name]||[])]){let r;try{if(p.inp&&p.check(p.line?[t]:t.trim().split(/\\s+/)))r='입력 거절';else{const s=trace(p,t);r=s[s.length-1].out;if(s.some(x=>/undefined|NaN|\\(으\\)/.test(x.h+JSON.stringify(x.frames))))r='글 이상'}}catch(e){r='ERR '+e.message}o.push([p.name,p.code,t,r])}return {o,q:QUIZ.filter(q=>q[5]!=null).map(q=>[q[1],q[5],q[2][q[3]]])}"
    f = pathlib.Path(tempfile.mkdtemp()) / "j.js"; f.write_text(js, encoding="utf-8")
    r = subprocess.run([sys.executable, "src/jb/test/head.py", name, str(f), str(port)], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "S": os.environ["TEMP"]}); return name, json.loads(r.stdout)
if __name__ == "__main__":
    P, names = int(sys.argv[1]), sys.argv[2:]
    if no := [n for n in names if not (R / n / "index.html").exists()]: sys.exit(f"없는 수업: {no}")
    bad = []; J = []
    with F.ThreadPoolExecutor(3) as x: D = dict(x.map(page, names, range(P, P + len(names))))
    for n in names:
        lang = "py" if n[:2] == "py" else "c" if n[0] == "c" and n not in ("cout", "cin") else ""
        for i, (p, c, t, r) in enumerate(D[n]["o"]): J.append((f"{n} {p} {t!r}", lang, c, t, r, f"s_{n}_{i}"))
        for i, (c, t, r) in enumerate(D[n]["q"]): J.append((f"{n} 퀴즈 {i}", lang, c, t, r, f"q_{n}_{i}"))
    with F.ThreadPoolExecutor(8) as x: O = list(x.map(lambda j: norm(run(j[1], j[2], j[3], j[5])), J))
    bad = [f"{j[0]}: 그림 {j[4]!r} 실행 {o!r}" for j, o in zip(J, O) if norm(j[4]) != o]
    print("점검", len(J), "틀린 것", len(bad), *bad, sep="\n")
