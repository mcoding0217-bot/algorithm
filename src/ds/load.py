"""src/ds/<이름>.txt를 읽는다. 스택과 큐 수업의 프로그램 하나가 한 파일이다 (build.py와 test.py가 함께 쓴다).
VIEW는 그림 모양(stack, queue, array, ring, tree, graph, more.js의 heap, links, line, map, set, bucket), INP/ASK/OK는 처음 입력, 안내, 입력 검사. 코드 줄 끝의 " @표시"는 js의 s.at('표시', ...)와 이어진다"""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
PAGES = {"stack": ["stack1", "stack2", "stack3", "stack4"], "queue": ["queue1", "queue2", "queue3", "queue4"],
         "tree": ["tree1", "tree2", "tree3", "tree4", "tree5"], "graph": ["graph1", "graph2", "graph3", "graph4", "graph5"],
         "pq": ["pq1", "pq2", "pq3", "pq4", "pq5"], "linked": ["linked1", "linked2", "linked3", "linked4", "linked5"],
         "bsearch": ["bs1", "bs2", "bs3", "bs4", "bs5"], "mapset": ["ms1", "ms2", "ms3", "ms4"]}
PAGES.update({"stlvector": ["vec1", "vec2", "vec3", "vec4"], "stlpair": ["pair1", "pair2"], "stliter": ["iter1", "iter2"], "stlstack": ["sstk1", "sstk2"], "stldeque": ["sdq1", "sdq2"], "stlpq": ["spq1", "spq2", "spq3"],
              "stlset": ["sset1", "sset2", "sset3"], "stlmap": ["smap1", "smap2"], "stlsort": ["ssort1", "ssort2", "ssort3"], "stlalgo": ["salg1", "salg2", "salg3"]})
PAGES.update({"brute": ["brute1", "brute2", "brute3"], "greedy": ["greedy1", "greedy2", "greedy3"], "backtrack": ["back1", "back2", "back3"], "divide": ["div1", "div2", "div3"],
              "dp": ["dp1", "dp2", "dp3", "dp4", "dp5"], "prefix": ["pre1", "pre2", "pre3"], "twoptr": ["two1", "two2", "two3"]})
PAGES.update({"dq": ["dq1", "dq2", "dq3"], "unionfind": ["uf1", "uf2", "uf3"], "mst": ["mst1", "mst2", "mst3", "mst4"], "topo": ["topo1", "topo2", "topo3", "topo4"], "dijkstra": ["dk1", "dk2", "dk3"], "segtree": ["seg1", "seg2", "seg3", "seg4"], "trie": ["trie1", "trie2", "trie3"]})
PAGES.update({"floyd": ["fw1", "fw2", "fw3"], "bellman": ["bf1", "bf2"], "flood": ["fl1", "fl2", "fl3"], "param": ["pa1", "pa2"], "mono": ["mo1", "mo2"]})
PAGES.update({"number": ["nu1", "nu2", "nu3"], "compress": ["co1", "co2"], "sweep": ["sw1", "sw2"], "fenwick": ["fe1", "fe2"], "lazy": ["la1", "la2"], "lca": ["lc1", "lc2"]})
PAGES.update({"bitdp": ["bd1", "bd2"], "rangedp": ["rd1", "rd2"], "treedp": ["td1", "td2"], "kmp": ["km1", "km2"], "ccw": ["cc1", "cc2", "cc3"]})
PAGES.update({"bigo": ["bo1", "bo2", "bo3"], "dp2": ["kn1", "kn2", "li1", "li2"], "bit": ["bt1", "bt2", "bt3", "bt4"], "matching": ["mt1", "mt2"]})
MORE = [k for k in PAGES if k not in ("stack", "queue", "tree", "graph")]      # 그림 도구 more.js도 쓰는 수업
ONLY = [k for k in PAGES if k[:3] == "stl"]      # C++만 보여 주는 수업. 파이썬 코드는 점검할 때만 쓴다
def tags(code):
    out, at = [], {}
    for i, l in enumerate(code.split("\n")):
        m = re.search(r" @(\w(?:,\w)*)$", l)
        if m:
            l = l[:m.start()]
            for k in m[1].split(","): assert k not in at, k; at[k] = i
        out.append(l)
    return "\n".join(out), at
def load(name):
    head, *parts = re.split(r"^=== ", (D / f"{name}.txt").read_text(encoding="utf-8"), flags=re.M)
    s = dict(l.split(": ", 1) for l in head.strip().split("\n"))
    for p in parts: k, _, v = p.partition("\n"); s[k] = v.strip("\n")
    s["INP"] = s.get("INP", "").replace("\\n", "\n")
    for l in ("cpp", "py"): s[l], s[l + "at"] = tags(s[l])
    return s
