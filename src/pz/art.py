"""파이게임 제로 수업에 쓰는 그림(PNG)과 소리(WAV)를 만든다. 그림을 고친 뒤 py src/pz/art.py, 그다음 py build.py"""
import math, os, pathlib, random, struct, subprocess, tempfile, wave
from PIL import Image
R = pathlib.Path(__file__).resolve().parents[2] / "pgzero"
K = "#1c2b3a"
eye = lambda x, y, r=3: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/>'
smile = lambda x, y, w=6: f'<path d="M{x-w} {y}q{w} {w} {2*w} 0" fill="none" stroke="{K}" stroke-width="2.5" stroke-linecap="round"/>'
def cat(face): return ('<path d="M10 26L12 4L28 14ZM54 26L52 4L36 14Z" fill="#ff9f43"/><ellipse cx="32" cy="36" rx="27" ry="24" fill="#ffb35c"/><path d="M26 13h3v9h-3zM35 13h3v9h-3z" fill="#e8842b"/><ellipse cx="32" cy="46" rx="13" ry="9" fill="#fff3e0"/>'
    + face + '<path d="M29 41h6l-3 4z" fill="#ff6b81"/><path d="M6 40l12 2M6 48l12-2M58 40l-12 2M58 48l-12-2" stroke="#b8651b" stroke-width="2" stroke-linecap="round"/>')
def dino(legs, face=eye(43, 13, 3)): return ('<path d="M4 26q2 14 14 16l6-4z" fill="#3fae5a"/><rect x="28" y="3" width="29" height="22" rx="8" fill="#4cc46a"/><path d="M28 14h16v24q0 14-14 14h-6q-13 0-13-12 10 2 17-10z" fill="#4cc46a"/><path d="M42 24h15" stroke="#2c8745" stroke-width="2.500"/><path d="M42 32h8v5" fill="none" stroke="#3fae5a" stroke-width="5" stroke-linecap="round"/><path d="M24 28q-4 14-10 18M27 4l-5 5 5 4-6 5 5 4" fill="none" stroke="#2c8745" stroke-width="3" stroke-linejoin="round"/>' + face + legs)
def mole(face): return ('<path d="M8 70V36Q8 6 35 6T62 36V70Z" fill="#a9744f"/><ellipse cx="35" cy="42" rx="18" ry="14" fill="#f3d9bd"/>' + face + '<ellipse cx="35" cy="35" rx="7" ry="5" fill="#ff6b81"/><path d="M31 46h8v7h-8z" fill="#fff" stroke="#a9744f" stroke-width="1.500"/><path d="M8 62h12M50 62h12" stroke="#f3d9bd" stroke-width="9" stroke-linecap="round"/>')
x_eyes = lambda a, b, y: f'<path d="M{a-4} {y-4}l8 8M{a+4} {y-4}l-8 8M{b-4} {y-4}l8 8M{b+4} {y-4}l-8 8" stroke="{K}" stroke-width="3" stroke-linecap="round"/>'
ART = {   # 이름: (너비, 높이, 그림)
 "cat": (64, 64, cat(eye(22, 32, 4) + eye(42, 32, 4) + smile(32, 48, 5))),
 "cat_happy": (64, 64, cat(f'<path d="M17 34q5-8 10 0M37 34q5-8 10 0" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/><path d="M25 47q7 12 14 0z" fill="#d6455d"/>')),
 "star": (40, 40, '<path d="M20 2l5.500 11.800 12.900 1.600-9.500 8.900 2.500 12.800L20 30.800 8.600 37.100l2.500-12.800-9.500-8.900 12.900-1.600z" fill="#ffd21f" stroke="#e8a200" stroke-width="2" stroke-linejoin="round"/>' + eye(16, 19, 2) + eye(24, 19, 2) + smile(20, 23, 3)),
 "ball": (40, 40, '<circle cx="20" cy="20" r="18.500" fill="#ff6b6b" stroke="#c93b3b" stroke-width="2"/><path d="M4 12q16 10 32 0M4 28q16-10 32 0" fill="none" stroke="#fff" stroke-width="4"/>'),
 "apple": (40, 40, '<path d="M20 12q-4-4-10-2Q2 13 4 24t10 13q4 0 6-2 2 2 6 2 8-2 10-13T30 10q-6-2-10 2z" fill="#f04848"/><path d="M20 12q0-6 4-9" fill="none" stroke="#7a4a21" stroke-width="3" stroke-linecap="round"/><path d="M23 7q6-6 12-3-4 7-12 3z" fill="#43b05c"/><path d="M9 17q-2 5 0 9" fill="none" stroke="#ffb3b3" stroke-width="3" stroke-linecap="round"/>'),
 "banana": (40, 40, '<path d="M6 8q2 22 26 22 5 0 6 3-10 7-20 3Q2 29 3 9z" fill="#ffd93b" stroke="#d9a400" stroke-width="2" stroke-linejoin="round"/><path d="M3 9l3-5 3 1-2 5z" fill="#7a5a1e"/>'),
 "bomb": (40, 40, '<circle cx="18" cy="24" r="14.500" fill="#4a5a78"/><rect x="21" y="6" width="9" height="8" rx="2" transform="rotate(35 25 10)" fill="#6d7fa3"/><path d="M29 8q3-6 7-4" fill="none" stroke="#b07a3c" stroke-width="2.500"/><path d="M36 0l1 3 3 1-3 1-1 3-1-3-3-1 3-1z" fill="#ff9f1a"/><path d="M9 20q2-5 7-6" fill="none" stroke="#c9d5ee" stroke-width="3" stroke-linecap="round"/>'),
 "basket": (90, 50, '<path d="M14 18Q45-14 76 18" fill="none" stroke="#a8692a" stroke-width="5"/><path d="M4 16h82l-10 32H14z" fill="#d99a4e"/><path d="M8 27h74M11 38h68M28 17l4 31M45 17v31M62 17l-4 31" stroke="#b5762f" stroke-width="2.500"/><rect x="1" y="12" width="88" height="9" rx="4.500" fill="#b5762f"/>'),
 "hole": (110, 36, '<ellipse cx="55" cy="18" rx="54" ry="17" fill="#8a5a36"/><ellipse cx="55" cy="21" rx="44" ry="12" fill="#5e3b22"/>'),
 "mole": (70, 70, mole(eye(23, 27, 4) + eye(47, 27, 4))),
 "mole_hit": (70, 70, mole(x_eyes(23, 47, 27) + '<path d="M52 4l3 6 6 1-5 4 2 6-6-3" fill="#ffd21f"/>')),
 "dino1": (60, 64, dino('<path d="M22 48v13h7M36 48v7h7" fill="none" stroke="#3fae5a" stroke-width="7" stroke-linejoin="round"/>')),
 "dino2": (60, 64, dino('<path d="M22 48v7h7M36 48v13h7" fill="none" stroke="#3fae5a" stroke-width="7" stroke-linejoin="round"/>')),
 "dino_hit": (60, 64, dino('<path d="M22 48v13h7M36 48v13h7" fill="none" stroke="#3fae5a" stroke-width="7" stroke-linejoin="round"/>', f'<path d="M39 9l7 7M46 9l-7 7" stroke="{K}" stroke-width="3" stroke-linecap="round"/>')),
 "cactus": (36, 54, '<path d="M18 52V8M18 32H7V20M18 26h11V14" fill="none" stroke="#2f9e4f" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><path d="M18 46V10" stroke="#7bd391" stroke-width="2.500" stroke-dasharray="4 5"/>'),
 "cloud": (90, 44, '<path d="M18 42a15 15 0 0 1 0-30 22 22 0 0 1 40-4 17 17 0 0 1 15 34z" fill="#fff"/>'),
 "ship": (56, 60, '<path d="M14 34L2 52l14-4zM42 34l12 18-14-4z" fill="#ff7a59"/><path d="M28 1q16 18 14 48H14Q12 19 28 1z" fill="#f4f8ff" stroke="#7a94c4" stroke-width="2"/><circle cx="28" cy="25" r="7.500" fill="#4db4ff" stroke="#3b6fb5" stroke-width="2.500"/><path d="M20 49h16l-3 10-5-4-5 4z" fill="#ffb01f"/>'),
 "laser": (10, 24, '<rect x="1" y="1" width="8" height="22" rx="4" fill="#ff3d7f"/><rect x="4" y="4" width="2.500" height="14" rx="1.200" fill="#ffd1e1"/>'),
 "ufo": (60, 40, '<path d="M16 20a14 15 0 0 1 28 0z" fill="#a8e6ff" stroke="#4d9cc4" stroke-width="2"/><ellipse cx="30" cy="25" rx="29" ry="11" fill="#9b6bff"/>' + eye(25, 15, 2.5) + eye(35, 15, 2.5) + '<g fill="#ffe066"><circle cx="11" cy="25" r="3"/><circle cx="24" cy="29" r="3"/><circle cx="37" cy="29" r="3"/><circle cx="49" cy="25" r="3"/></g>'),
 "boom": (64, 64, '<path d="M32 1l7 15 16-8-6 16 14 8-15 7 8 16-17-6-7 14-7-14-16 7 7-17L2 32l14-8-7-16 16 8z" fill="#ff8a1f"/><path d="M32 15l4 10 11-3-6 9 7 7-11 0-4 10-5-10-11 1 7-8-6-9 11 3z" fill="#ffe14d"/>'),
 "heart": (32, 30, '<path d="M16 28Q1 17 2 9 4 1 11 2q4 1 5 5 1-4 5-5 7-1 9 7 1 8-14 19z" fill="#ff4d6d"/><path d="M8 7q-2 2-1 5" fill="none" stroke="#ffc2cd" stroke-width="2.500" stroke-linecap="round"/>'),
 "wall": (40, 40, '<rect width="40" height="40" fill="#f2a65a"/><path d="M0 13h40M0 26.500h40M13 0v13M30 0v13M20 13v13.500M8 26.500V40M30 26.500V40" stroke="#fff0dc" stroke-width="2.500"/>'),
 "robot": (36, 36, f'<path d="M18 2v6" stroke="#5b7ba8" stroke-width="3"/><circle cx="18" cy="3" r="3" fill="#ff6b6b"/><rect x="4" y="8" width="28" height="19" rx="6" fill="#6fb1ff"/><rect x="8" y="12" width="20" height="10" rx="5" fill="#fff"/>' + eye(14, 17, 2.5) + eye(22, 17, 2.5) + '<path d="M9 28h18v5H9z" fill="#5b7ba8"/><path d="M8 34h7M21 34h7" stroke="#3d587f" stroke-width="4" stroke-linecap="round"/>'),
 "gem": (28, 26, '<path d="M7 1h14l6 8-13 16L1 9z" fill="#2ed3c6"/><path d="M1 9h26L14 25zM7 1l3 8 4 16 4-16 3-8" fill="none" stroke="#c8fff9" stroke-width="1.500"/>'),
 "flag": (36, 38, '<path d="M8 2v35" stroke="#7a5a3a" stroke-width="4" stroke-linecap="round"/><path d="M10 3q12-4 24 3-8 6 0 13-12-3-24 1z" fill="#ff5c5c"/>'),
 "ghost": (38, 38, '<path d="M3 36V18a16 16 0 0 1 32 0v18l-5-4-5 4-6-4-5 4-5-4z" fill="#c9a7ff" stroke="#8e66d6" stroke-width="2" stroke-linejoin="round"/>' + eye(13, 17, 3.2) + eye(25, 17, 3.2) + '<ellipse cx="19" cy="25" rx="3" ry="4" fill="#5b3b9c"/>'),
 "balloon": (44, 64, '<path d="M22 47q-6 6 0 16" fill="none" stroke="#7a8794" stroke-width="2"/><ellipse cx="22" cy="23" rx="19.500" ry="22" fill="#ff7eb6"/><path d="M17 49l5-6 5 6z" fill="#e0528f"/><path d="M11 17q1-7 7-9" fill="none" stroke="#ffd6e8" stroke-width="3.500" stroke-linecap="round"/>'),
 "coin": (32, 32, '<circle cx="16" cy="16" r="14.500" fill="#ffc928" stroke="#d99a00" stroke-width="2.500"/><path d="M16 8l2.400 5 5.500.700-4 3.800 1 5.500-4.900-2.700L11.100 23l1-5.500-4-3.800 5.500-.700z" fill="#fff0ae"/>'),
 "car": (76, 42, f'<path d="M4 18h12l8-14h26l10 14h10q4 0 4 5v9H2v-9q0-5 2-5z" fill="#3aa0ff"/><path d="M27 8h9v10H21zM40 8h8l7 10H40z" fill="#e4f4ff"/><circle cx="19" cy="33" r="8" fill="{K}"/><circle cx="57" cy="33" r="8" fill="{K}"/><circle cx="19" cy="33" r="3.500" fill="#dfe7ee"/><circle cx="57" cy="33" r="3.500" fill="#dfe7ee"/>'),
 "fish": (56, 36, '<path d="M38 18L55 4v28z" fill="#ff9640"/><ellipse cx="24" cy="18" rx="22" ry="15" fill="#ffb14a"/><path d="M20 4q8 14 0 28" fill="none" stroke="#fff" stroke-width="5"/>' + eye(11, 14, 3)),
 "tree": (60, 80, '<rect x="25" y="50" width="10" height="29" fill="#a8703d"/><circle cx="30" cy="26" r="24" fill="#4cc46a"/><circle cx="15" cy="42" r="14" fill="#43b05c"/><circle cx="45" cy="42" r="14" fill="#57d177"/>'),
}
def images():
    out = R / "images"; out.mkdir(parents=True, exist_ok=True); Z = 4
    with tempfile.TemporaryDirectory() as d:
        body = "".join(f'<svg style="position:absolute;left:{(i%8)*130}px;top:{(i//8)*100}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>' for i, (w, h, s) in enumerate(ART.values()))
        f = os.path.join(d, "a.html"); open(f, "w", encoding="utf-8").write(f"<body style='margin:0'>{body}")
        p = os.path.join(d, "a.png")
        subprocess.run([r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "--headless", "--disable-gpu", f"--user-data-dir={d}/prof", "--default-background-color=00000000", f"--force-device-scale-factor={Z}", "--window-size=1040,600", f"--screenshot={p}", "file:///" + f.replace("\\", "/")], capture_output=True, timeout=50)
        im = Image.open(p).convert("RGBA"); im.load()
    for i, (n, (w, h, _)) in enumerate(ART.items()):
        x, y = (i % 8) * 130 * Z, (i // 8) * 100 * Z
        im.crop((x, y, x + w * Z, y + h * Z)).resize((w, h), Image.LANCZOS).save(out / f"{n}.png", optimize=True)
def sounds():
    out = R / "sounds"; out.mkdir(parents=True, exist_ok=True); F = 22050; rnd = random.Random(1)
    sq = lambda p: 0.6 * math.sin(p) + 0.25 * math.sin(3 * p) + 0.1 * math.sin(5 * p)
    def save(name, sec, f):
        n = int(F * sec); ph = 0; v = []
        for i in range(n):
            t = i / F; hz, vol = f(t); ph += 2 * math.pi * hz / F
            v.append((rnd.uniform(-1, 1) if hz == 0 else sq(ph)) * vol * min(1, t * 200, (sec - t) * 100))
        lo = 0
        if name == "boom":                                       # 잡음을 부드럽게
            for i in range(n): lo += 0.12 * (v[i] - lo); v[i] = lo * 3
        with wave.open(str(out / f"{name}.wav"), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(F)
            w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 15000)) for x in v))
    notes = lambda *ns: lambda t: next(((hz, 0.8) for end, hz in ns if t < end), (ns[-1][1], 0))
    save("coin", 0.28, lambda t: (988 if t < 0.07 else 1319, 0.8 * (1 - t / 0.3)))
    save("pop", 0.10, lambda t: (900 - 6000 * t, 0.9 * (1 - t / 0.1)))
    save("jump", 0.22, lambda t: (300 + 2200 * t, 0.7 * (1 - t / 0.24)))
    save("laser", 0.18, lambda t: (1500 - 6500 * t, 0.6 * (1 - t / 0.2)))
    save("boom", 0.45, lambda t: (0, 1 - t / 0.45))
    save("win", 0.62, notes((0.12, 523), (0.24, 659), (0.36, 784), (0.62, 1047)))
    save("over", 0.70, notes((0.18, 440), (0.36, 370), (0.70, 294)))
if __name__ == "__main__":
    images(); sounds(); print(len(ART), "그림,", len(list((R / "sounds").glob("*.wav"))), "소리")
