# 파이썬(고급) 수업의 실행기: src/cospy/run.py 뒤에 이어 붙인다. 실행할 때마다 깨끗한 폴더에 연습용 파일을 새로 넣고, 만든 파일을 알려 준다
import os, tempfile, importlib, shutil
_D = tempfile.mkdtemp(); _core = _run; sys.dont_write_bytecode = True
_FILES = {"memo.txt": "사과\n바나나\n포도\n", "num.txt": "3\n8\n5\n10\n", "score.csv": "이름,국어,수학\n민아,90,80\n준호,70,100\n보라,85,95\n",
          "mytool.py": "RATE = 10\n\ndef double(n):\n    return n * 2\n\ndef hello(name):\n    return f\"안녕, {name}!\"\n\nif __name__ == \"__main__\":\n    print(\"mytool을 직접 실행했어요\")\n"}
def _run(code, inp, call=None, want=None, limit=5.0):
    back = os.getcwd(); mods = set(sys.modules)
    for f in os.listdir(_D):
        p = os.path.join(_D, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for k, v in _FILES.items():
        with open(os.path.join(_D, k), "w", encoding="utf-8", newline="\n") as f: f.write(v)
    sys.path.insert(0, _D); os.chdir(_D); importlib.invalidate_caches(); new = {}
    try:
        r = json.loads(_core(code, inp, call, want, limit))
        for f in sorted(os.listdir(_D)):
            if os.path.isfile(f):
                try:
                    with open(f, encoding="utf-8") as h: t = h.read(2000)
                except Exception: t = "(글자가 아닌 파일이에요)"
                if _FILES.get(f) != t: new[f] = t
        r["files"] = new; return json.dumps(r)
    finally:
        os.chdir(back); sys.path.remove(_D)
        for m in set(sys.modules) - mods:
            if str(getattr(sys.modules[m], "__file__", "") or "").startswith(_D): del sys.modules[m]
