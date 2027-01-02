// COS Pro 파이썬 실행기(워커). Pyodide를 한 번 켜 두고 코드를 하나씩 돌려요. 오류 풀이 표는 python-editor의 것과 같아요
const RUN="# 학생 코드를 실행하는 파이썬 쪽. 브라우저의 Pyodide와 점검(test.py)이 함께 써요\nimport sys, io, json, time, traceback\nclass _Slow(BaseException): pass\nclass _Long(BaseException): pass\nclass _Out(io.TextIOBase):\n    def __init__(s): s.b = []; s.n = 0\n    def writable(s): return True\n    def write(s, t):\n        s.n += len(t)\n        if s.n > 20000: raise _Long\n        s.b.append(t); return len(t)\nsys.setrecursionlimit(1000)\ndef _run(code, inp, call, want, limit=3.0):\n    \"\"\"inp는 넣을 입력(없으면 None). call이 있으면 그 값을 구해 want와 견주고, 같으면 want를, 다르면 구한 값을 o에 담아요\"\"\"\n    out = _Out(); keep = sys.stdin, sys.stdout, sys.stderr, sys.setrecursionlimit; r = {\"st\": \"done\", \"ph\": \"run\", \"line\": 0, \"o\": \"\"}; end = time.time() + limit; k = 0; val = None\n    def watch(f, ev, a):\n        nonlocal k\n        k += 1\n        if not k & 255 and time.time() > end: raise _Slow\n        return watch\n    try: prog = compile(code, \"main.py\", \"exec\")\n    except (SyntaxError, ValueError) as x: return json.dumps({**r, \"st\": \"err\", \"ph\": \"compile\", \"line\": getattr(x, \"lineno\", 0) or 0, \"type\": type(x).__name__, \"msg\": getattr(x, \"msg\", None) or str(x)})\n    g = {\"__name__\": \"__main__\", \"__builtins__\": __builtins__}\n    try:\n        sys.stdin = io.StringIO(inp or \"\"); sys.stdout = sys.stderr = out; sys.setrecursionlimit = lambda n: None; sys.settrace(watch)\n        try:\n            exec(prog, g)\n            if call: val = eval(call, g)\n        finally: sys.settrace(None)\n    except SystemExit: r[\"quit\"] = 1\n    except _Slow: r[\"st\"] = \"slow\"\n    except _Long: r[\"st\"] = \"long\"\n    except EOFError: r[\"st\"] = \"input\"\n    except BaseException as x:\n        tb = [t.lineno for t in traceback.extract_tb(x.__traceback__) if t.filename == \"main.py\"]; hint = traceback.TracebackException.from_exception(x)\n        more = [l for l in \"\".join(hint.format_exception_only()).split(\"Did you mean: '\")[1:]]\n        r.update(st=\"err\", line=tb[-1] if tb else 0, type=type(x).__name__, msg=str(x), mean=more[0].split(\"'\")[0] if more else \"\")\n    finally: sys.stdin, sys.stdout, sys.stderr, sys.setrecursionlimit = keep\n    r[\"o\"] = \"\".join(out.b)[:4000 if r[\"st\"] != \"done\" else None]\n    if call:\n        if r[\"st\"] == \"done\":\n            w = eval(want)\n            try: r[\"o\"] = want if type(val) is type(w) and val == w else repr(val)[:2000]\n            except BaseException: r[\"o\"] = \"?\"\n        else: r[\"o\"] = \"\"\n    return json.dumps(r)\n\n# 파이썬(고급) 수업의 실행기: src/cospy/run.py 뒤에 이어 붙인다. 실행할 때마다 깨끗한 폴더에 연습용 파일을 새로 넣고, 만든 파일을 알려 준다\nimport os, tempfile, importlib, shutil\n_D = tempfile.mkdtemp(); _core = _run; sys.dont_write_bytecode = True\n_FILES = {\"memo.txt\": \"사과\\n바나나\\n포도\\n\", \"num.txt\": \"3\\n8\\n5\\n10\\n\", \"score.csv\": \"이름,국어,수학\\n민아,90,80\\n준호,70,100\\n보라,85,95\\n\",\n          \"mytool.py\": \"RATE = 10\\n\\ndef double(n):\\n    return n * 2\\n\\ndef hello(name):\\n    return f\\\"안녕, {name}!\\\"\\n\\nif __name__ == \\\"__main__\\\":\\n    print(\\\"mytool을 직접 실행했어요\\\")\\n\"}\ndef _run(code, inp, call=None, want=None, limit=5.0):\n    back = os.getcwd(); mods = set(sys.modules)\n    for f in os.listdir(_D):\n        p = os.path.join(_D, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)\n    for k, v in _FILES.items():\n        with open(os.path.join(_D, k), \"w\", encoding=\"utf-8\", newline=\"\\n\") as f: f.write(v)\n    sys.path.insert(0, _D); os.chdir(_D); importlib.invalidate_caches(); new = {}\n    try:\n        r = json.loads(_core(code, inp, call, want, limit))\n        for f in sorted(os.listdir(_D)):\n            if os.path.isfile(f):\n                try:\n                    with open(f, encoding=\"utf-8\") as h: t = h.read(2000)\n                except Exception: t = \"(글자가 아닌 파일이에요)\"\n                if _FILES.get(f) != t: new[f] = t\n        r[\"files\"] = new; return json.dumps(r)\n    finally:\n        os.chdir(back); sys.path.remove(_D)\n        for m in set(sys.modules) - mods:\n            if str(getattr(sys.modules[m], \"__file__\", \"\") or \"\").startswith(_D): del sys.modules[m]\n";
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'),q=(m,i=1)=>`<code>${esc(m[i])}</code>`;
const KW='False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield'.split(' ');
/* 파이썬이 'invalid syntax'라고만 할 때, 그 줄의 모양을 보고 알려 줘요 */
const LINE=[
[/^\s*(else|elif)\b/,'<code>else</code>나 <code>elif</code>와 짝이 되는 <code>if</code>가 바로 위에 없어요. <code>if</code>와 같은 칸에 있는지, 사이에 들여쓰지 않은 다른 줄이 끼어 있지 않은지 확인해 보세요.'],
[/^\s*(print|input)\s*\(.*\)\s*:\s*$/,'<code>print()</code>나 <code>input()</code> 줄 끝에는 콜론 <code>:</code>을 쓰지 않아요. 콜론을 지워 주세요.'],
[/^\s*for\s+\S+\s+(?!in\b)/,'<code>for</code> 문에 <code>in</code>이 빠졌어요. <code>for i in range(3):</code>처럼 써 주세요.'],
[/\+\+|--\s*$/,'파이썬에는 <code>++</code>와 <code>--</code>가 없어요. 1을 더하려면 <code>x += 1</code>, 빼려면 <code>x -= 1</code>로 써 주세요.'],
[/=>|=<|=!|[<>!]\s+=/,'비교 기호의 순서나 띄어쓰기가 틀렸어요. <code>&gt;=</code> <code>&lt;=</code> <code>!=</code>처럼 등호를 뒤에 붙여 써 주세요.'],
[/\b(and|or)\s*[<>=!]/,'<code>and</code>와 <code>or</code>의 양쪽에는 각각 완전한 조건이 필요해요. <code>n &gt; 3 and n &lt; 9</code>처럼 변수 이름을 다시 써 주세요.'],
[new RegExp('^\\s*('+[...KW].join('|')+')\\s*=[^=]'),'파이썬이 이미 쓰고 있는 단어라서 변수 이름으로 쓸 수 없어요. 다른 이름을 지어 주세요.'],
[/^\s*(?!(?:if|elif|while|for|return|not|print|import|from|def|class)\b)[A-Za-z_\uac00-\ud7a3][\w\uac00-\ud7a3]*\s+[A-Za-z_\uac00-\ud7a3][\w\uac00-\ud7a3]*\s*=/,'변수 이름에는 띄어쓰기를 넣을 수 없어요. <code>my_name</code>처럼 밑줄로 이어 주세요.'],
[/[+\-*\/%=]\s*\)?\s*$/,'계산 기호나 등호 뒤에 값이 빠졌어요.']];
const WHY=[
[/SyntaxError/,/expected ':'/,()=>'줄 끝에 콜론 <code>:</code>이 빠졌어요. if, for, while, def, else 줄은 콜론으로 끝나야 해요.'],
[/SyntaxError/,/'(.)' was never closed/,m=>`${q(m)} 괄호를 열고 닫지 않았어요. 짝이 되는 닫는 괄호를 넣어 주세요.`],
[/SyntaxError/,/unmatched '(.)'/,m=>`${q(m)} 괄호가 하나 더 있어요. 여는 괄호와 닫는 괄호의 개수를 세어 보세요.`],
[/SyntaxError/,/does not match opening/,()=>'여는 괄호와 닫는 괄호의 모양이 달라요. ( )는 ( )끼리, [ ]는 [ ]끼리 짝을 맞춰 주세요.'],
[/SyntaxError/,/unterminated .*string/,()=>'따옴표를 열고 닫지 않았어요. 글자 양쪽에 같은 따옴표를 써 주세요.'],
[/SyntaxError/,/Missing parentheses in call to 'print/,()=>'<code>print</code> 뒤에 괄호가 필요해요. <code>print("안녕")</code>처럼 써 주세요.'],
[/SyntaxError/,/invalid character '([“”‘’])'/,m=>`${q(m)} 모양의 둥근 따옴표가 들어 있어요. 이 줄의 따옴표를 지우고 키보드의 곧은 따옴표 <code>"</code>로 다시 써 주세요.`],
[/SyntaxError/,/invalid character '(.+?)'/,m=>`${q(m)} 글자는 파이썬 기호가 아니에요. 복사할 때 모양이 비슷한 다른 글자가 들어왔을 수 있어요. 키보드로 다시 써 주세요.`],
[/SyntaxError/,/Maybe you meant '=='|cannot assign to/,(m,l)=>/^\s*(if|elif|while)\b/.test(l)?'같은지 비교할 때는 등호를 두 개 <code>==</code> 써야 해요.':'등호 <code>=</code>의 왼쪽에는 변수 이름만 올 수 있어요. <code>x = 3</code>처럼 이름을 왼쪽, 값을 오른쪽에 써 주세요.'],
[/SyntaxError/,/f-string/,()=>'f-문자열의 중괄호 <code>{ }</code>를 확인해 보세요. 여닫는 짝이 맞고, 안에 변수 이름이 들어 있어야 해요.'],
[/SyntaxError/,/./,(m,l)=>{for(const [x,t] of LINE)if(x.test(l))return t;}],
[/SyntaxError/,/forgot a comma/,()=>'값과 값 사이에 쉼표 <code>,</code>가 빠졌거나 따옴표 짝이 맞지 않아요.'],
[/SyntaxError/,/invalid decimal literal/,()=>'숫자 바로 뒤에 글자가 붙어 있어요. 변수 이름은 숫자로 시작할 수 없어요.'],
[/SyntaxError/,/'(break|continue|return)'/,m=>`${q(m)}의 자리가 맞지 않아요. break와 continue는 반복문 안에서, return은 함수 안에서만 쓸 수 있어요. 들여쓰기를 확인해 보세요.`],
[/IndentationError/,/expected an indented block/,()=>'콜론 <code>:</code>으로 끝난 줄의 다음 줄은 4칸 들여써야 해요. Tab을 한 번 눌러 보세요.'],
[/IndentationError/,/unexpected indent/,()=>'들여쓰지 않아도 되는 줄인데 앞에 빈칸이 있어요. 줄 앞의 빈칸을 지워 주세요.'],
[/IndentationError|TabError/,/./,()=>'들여쓰기 칸 수가 위아래로 맞지 않아요. 같은 묶음은 같은 칸 수(4칸씩)로 맞춰 주세요.'],
[/SyntaxError/,/./,()=>'문법에 맞지 않는 곳이 있어요. 괄호, 따옴표, 콜론, 띄어쓰기를 살펴보고, 표시된 줄의 바로 윗줄도 확인해 보세요.'],
[/UnboundLocalError/,/variable '(.+?)'/,m=>`함수 안에서 ${q(m)}에 값을 넣기 전에 먼저 썼어요. 함수 밖의 변수를 바꾸려면 함수 첫 줄에 <code>global ${esc(m[1])}</code> 줄을 넣어 주세요.`],
[/NameError/,/name '(.+?)' is not defined/,(m,l,r)=>{const g=r.mean&&[0,r.mean];return g?`${q(m)} 이름을 찾을 수 없어요. 혹시 ${q(g)} 아닌가요? 대문자와 소문자도 구별해요.`:`${q(m)} 이름을 찾을 수 없어요. 철자와 대소문자를 확인하세요. 글자라면 따옴표로 감싸고, 변수라면 먼저 값을 넣어 주세요.`;}],
[/ValueError/,/invalid literal for int\(\).*: ''|float: ''/,()=>'아무것도 입력하지 않은 빈 값은 숫자로 바꿀 수 없어요. 빈 줄을 읽지 않았는지 확인해 보세요.'],
[/ValueError/,/invalid literal for int\(\).*?: (.*)/,m=>`${q(m)} 값은 정수로 바꿀 수 없어요. 숫자만 입력했는지 확인해 보세요. 소수라면 <code>float()</code>를 써요.`],
[/ValueError/,/could not convert string to float/,()=>'숫자가 아닌 글자를 <code>float()</code>로 바꾸려고 했어요.'],
[/ValueError/,/unpack/,()=>'왼쪽 변수의 개수와 오른쪽 값의 개수가 달라요.'],
[/TypeError/,/can only concatenate str|unsupported operand.*(?:'int' and 'str'|'str' and 'int')/,()=>'글자와 숫자는 바로 계산할 수 없어요. 숫자로 계산하려면 <code>int()</code>, 글자로 이으려면 <code>str()</code>로 바꿔 주세요.'],
[/TypeError/,/not supported between instances/,()=>'종류가 다른 값의 크기를 비교했어요. <code>input()</code>으로 받은 값이라면 <code>int()</code>로 바꿔 주세요.'],
[/TypeError/,/'(.+?)' object is not callable/,()=>'함수가 아닌 것에 괄호 <code>( )</code>를 붙였어요. <code>print</code>나 <code>input</code> 같은 이름을 변수로 쓰지 않았는지 확인해 보세요.'],
[/TypeError/,/object is not subscriptable/,()=>'<code>[ ]</code>로 꺼낼 수 없는 값이에요. 리스트나 문자열이 맞는지 확인해 보세요.'],
[/ValueError/,/not in list|substring not found/,()=>'지우거나 찾으려는 값이 그 안에 없어요. <code>in</code>으로 먼저 있는지 확인해 보세요.'],
[/ValueError/,/empty/,()=>'비어 있는 목록에서는 최대·최소를 구할 수 없어요. 목록에 값이 있는지 확인해 보세요.'],
[/TypeError/,/can only concatenate list/,()=>'리스트는 리스트끼리만 더할 수 있어요. 값 하나를 넣으려면 <code>append()</code>를 써 주세요.'],
[/TypeError/,/object is not iterable/,()=>'하나씩 꺼낼 수 없는 값이에요. 숫자만큼 반복하려면 <code>for i in range(5):</code>처럼 <code>range()</code>로 감싸 주세요.'],
[/TypeError/,/cannot be interpreted as an integer/,()=>'정수가 필요한 자리에 다른 값이 들어갔어요. 입력받은 값이라면 <code>int()</code>로 바꿔 주세요.'],
[/TypeError/,/'str' object does not support item assignment/,()=>'문자열의 글자는 하나만 골라 바꿀 수 없어요. <code>replace()</code>로 새 문자열을 만들어 주세요.'],
[/TypeError/,/'tuple' object does not support item assignment/,()=>'튜플은 만든 뒤에 바꿀 수 없어요. 바꿔야 한다면 리스트 <code>[ ]</code>를 써 주세요.'],
[/TypeError/,/indices must be integers/,()=>'<code>[ ]</code> 안에는 0, 1, 2 같은 정수 순서를 써야 해요.'],
[/TypeError/,/has no len/,()=>'숫자에는 길이가 없어요. <code>len()</code>은 문자열이나 리스트에 써요.'],
[/TypeError/,/^\w+\.\w+\(\) takes 0 positional arguments but 1/,()=>'클래스 안의 함수는 첫 번째 매개변수로 <code>self</code>를 받아야 해요.'],
[/TypeError/,/positional argument/,()=>'함수를 부를 때 넣은 값의 개수가 함수가 받는 개수와 달라요.'],
[/TypeError/,/./,()=>'값의 종류가 이 계산이나 함수와 맞지 않아요. <code>type()</code>으로 어떤 종류인지 확인해 보세요.'],
[/ZeroDivisionError/,/./,()=>'0으로는 나눌 수 없어요. 나누는 값이 0이 되는지 확인해 보세요.'],
[/IndexError/,/./,()=>'없는 자리를 꺼내려고 했어요. 순서는 0번부터라서 3개가 있으면 마지막은 2번이에요.'],
[/KeyError/,/(.*)/,m=>`딕셔너리에 ${q(m)} 키가 없어요. <code>get()</code>을 쓰면 없을 때도 오류가 나지 않아요.`],
[/AttributeError/,/'NoneType' object/,()=>'값이 비어 있는(<code>None</code>) 변수예요. <code>x = x.append(1)</code>이나 <code>x = x.sort()</code>처럼 쓰지 않았는지 확인해 보세요. 이 기능들은 돌려주는 값이 없어요.'],
[/AttributeError/,/'list' object has no attribute '(add|push)'/,()=>'리스트에 값을 넣을 때는 <code>append()</code>를 써요.'],
[/AttributeError/,/has no attribute '(.+?)'/,(m,l,r)=>{const g=r.mean&&[0,r.mean];return `${q(m)} 기능이 없어요. `+(g?`혹시 ${q(g)} 아닌가요?`:'점(.) 뒤의 철자를 확인해 보세요.');}],
[/ModuleNotFoundError/,/No module named '(turtle|tkinter|_tkinter|pygame|pgzero|pgzrun|cv2)/,m=>`${q(m)} 모듈은 새 창이나 카메라가 필요해서 여기서는 쓸 수 없어요. 컴퓨터에 설치한 파이썬에서 실행해 주세요.`],
[/ModuleNotFoundError/,/No module named '(.+?)'/,m=>`${q(m)} 모듈을 찾을 수 없어요. 철자를 확인해 보세요. 맞게 썼다면 여기에는 없는 모듈이에요.`],
[/RecursionError/,/./,()=>'함수가 자기 자신을 끝없이 불렀어요. 멈추는 조건을 넣어 주세요.'],
[/FileNotFoundError/,/./,()=>'그런 이름의 파일이 없어요. 여기서는 내 컴퓨터의 파일을 읽을 수 없어요.'],
[/AssertionError/,/^/,()=>'<code>assert</code> 뒤의 조건이 거짓이라서 멈췄어요.'],
[/RuntimeError/,/start new thread/,()=>'여기서는 여러 일을 동시에 하는 스레드를 쓸 수 없어요.'],
[/OSError/,/stdin/,()=>'여기서는 <code>sys.stdin.read()</code>를 쓸 수 없어요. <code>input()</code>을 써 주세요.']
];
function explain(r,code){const l=(code.split('\n')[r.line-1]||'').replace(/"[^"]*"|'[^']*'/g,'""').replace(/#.*/,'');
 for(const [t,m,f] of WHY){if(!t.test(r.type))continue;const x=r.msg.match(m),h=x&&f(x,l,r);if(h)return h}return `오류가 나서 멈췄어요. <code>${esc(r.type+': '+r.msg)}</code>`}
let run,ready;
onmessage=async({data:d})=>{
 // jsDelivr가 막힌 곳에서는 같은 주소에 올려 둔 사본을 써요
 if(d.init){ready=(async()=>{let py,er;for(const b of d.init){try{if(typeof loadPyodide!=='function')importScripts(b+'pyodide.js');py=await loadPyodide({indexURL:b});break}catch(e){er=e}}if(!py)throw er;py.runPython(RUN);run=py.globals.get('_run');postMessage({ready:1})})().catch(e=>postMessage({fail:String(e)}));return}
 await ready;let r;try{r=JSON.parse(run(d.c,d.i,d.call||null,d.w||null))}catch(e){return postMessage({st:'dead',o:'',ph:'run'})}
 if(r.st==='err')r.html=explain(r,d.c);postMessage(r)};
