"""src/ds/<이름>.txt를 읽는다. 스택과 큐 수업의 프로그램 하나가 한 파일이다 (build.py와 test.py가 함께 쓴다).
VIEW는 그림 모양(stack, queue, array, ring), INP/ASK/OK는 처음 입력, 안내, 입력 검사. 코드 줄 끝의 " @표시"는 js의 s.at('표시', ...)와 이어진다"""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
PAGES = {"stack": ["stack1", "stack2", "stack3", "stack4"], "queue": ["queue1", "queue2", "queue3", "queue4"]}
def tags(code):
    out, at = [], {}
    for i, l in enumerate(code.split("\n")):
        m = re.search(r" @(\w)$", l)
        if m: l = l[:m.start()]; assert m[1] not in at, m[1]; at[m[1]] = i
        out.append(l)
    return "\n".join(out), at
def load(name):
    head, *parts = re.split(r"^=== ", (D / f"{name}.txt").read_text(encoding="utf-8"), flags=re.M)
    s = dict(l.split(": ", 1) for l in head.strip().split("\n"))
    for p in parts: k, _, v = p.partition("\n"); s[k] = v.strip("\n")
    for l in ("cpp", "py"): s[l], s[l + "at"] = tags(s[l])
    return s
