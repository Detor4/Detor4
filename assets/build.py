#!/usr/bin/env python3
"""Generates the SVG panels used in README.md.

Edit the "CONTENT" section, then run:  python3 assets/build.py
No dependencies, and no external badge services.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
BG, LINE, GREEN, TEXT, DIM = "#050807", "#24483c", "#00f5a0", "#d6ebe2", "#7aa394"
FONT = "ui-monospace,'JetBrains Mono','SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"

# ---------------------------------------------------------------- CONTENT
ROLES = ["AI Engineer in Progress", "Unity + AI Developer", "RAG Enthusiast", "Open Source Builder"]
MOTTO = "Keep Learning. Keep Building."
WHOAMI = [
    ("name", "Abdufattoh Pulatov"), ("nickname", "Deto"), ("age", "22"),
    ("born", "27 November 2004"), ("country", "Uzbekistan"),
    ("education", "Japan Digital University (JDU)"),
    ("os", "Fedora Linux"), ("gpu", "NVIDIA GeForce RTX 4060 Laptop"),
    ("speaks", "Uzbek (native), English,"), ("", "Russian, Japanese (learning)"),
]
FOCUS = ["Building AI-powered applications", "Reinforcement Learning research",
         "Local RAG systems", "Unity AI projects", "Computer Vision & AI Agents"]
GOALS = ["Become an AI Engineer", "Build intelligent autonomous systems",
         "Create impactful open-source projects", "Master the intersection of AI and Unity"]
# Tags: a leading * marks the main one (filled).
STACK = [("languages", ["*C#", "JavaScript", "TypeScript", "Dart", "PHP", "SQL"]),
         ("game/mobile", ["Unity", "Flutter", "React Native"]),
         ("backend", ["Laravel"]), ("devops", ["Git", "Docker", "Linux"])]
AI = [("training", ["PyTorch"]), ("inference", ["Ollama", "ONNX"]),
      ("retrieval", ["ChromaDB", "FAISS", "BM25"]), ("generative", ["Stable Diffusion", "LoRA"])]
UNITY = [("rendering", ["URP", "Shader Graph"]), ("tweening", ["DOTween"]),
         ("async", ["UniTask", "UniRx"]), ("di", ["VContainer"]), ("patterns", ["MVC", "MVP"])]
INTERESTS = ["Reinforcement Learning & ML-Agents", "Deep Learning, LLMs, AI Agents",
             "Computer Vision (YOLO)", "RAG with Llama and embeddings",
             "Mobile game development", "System design", "Open source, Linux"]

# ---------------------------------------------------------------- RENDERING
W, SIZE, CW, LH = 412, 14, 8.43, 24

def text(x, y, s, fill=TEXT, size=SIZE, cw=CW, extra=""):
    """textLength pins the width, so columns line up whichever monospace font is installed."""
    if not s:
        return ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" textLength="{len(s)*cw:.1f}" '
            f'lengthAdjust="spacingAndGlyphs"{extra}>{escape(s)}</text>')

def save(name, w, h, label, body, css=""):
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
        f'aria-label="{escape(label, True)}"><style>text{{font-family:{FONT};white-space:pre;'
        f'font-variant-ligatures:none}}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}'
        f'</style>{body}</svg>\n')

def pane(y, h, title):
    """A tmux/btop style box with its title set into the top border."""
    tw = len(title) * CW + 16
    return (f'<rect x="0" y="{y}" width="{W}" height="{h}" fill="{BG}"/>'
            f'<rect x="1" y="{y+11}" width="{W-2}" height="{h-12}" fill="none" stroke="{LINE}" stroke-width="2"/>'
            f'<rect x="16" y="{y+1}" width="{tw:.1f}" height="21" fill="{GREEN}"/>' + text(24, y + 16, title, BG, extra=' font-weight="700"'))

def rows_pane(y, h, title, rows, mark):
    body, top = pane(y, h, title), y + 22 + (h - 22 - len(rows) * LH) / 2 + 16
    for i, r in enumerate(rows):
        body += text(18, top + i * LH, mark, GREEN) + text(18 + (len(mark) + 1) * CW, top + i * LH, r)
    return body

def whoami(h):
    body, lh = pane(0, h, "whoami"), 30
    top = 22 + (h - 22 - len(WHOAMI) * lh) / 2 + 19
    for i, (k, v) in enumerate(WHOAMI):
        y = top + i * lh - (6 if not k else 0)
        body += text(18, y, k, DIM) + text(18 + 11 * CW, y, v)
    save("whoami", W, h, "whoami", body)

def tags(name, title, groups, h):
    pad, th, gap, left = 8, 26, 7, 18 + 12 * CW
    out, y = [], 0
    for label, items in groups:
        out.append(("label", 18, y, label, 0))
        x = left
        for item in items:
            main, item = item[0] == "*", item.lstrip("*")
            w = len(item) * CW + 2 * pad
            if x + w > W - 16:
                x, y = left, y + th + gap
            out.append(("main" if main else "tag", x, y, item, w))
            x += w + gap
        y += th + gap + 7
    top = 22 + (h - 22 - (y - gap - 7)) / 2
    body = pane(0, h, title)
    for kind, x, y, s, w in out:
        y += top
        if kind == "label":
            body += text(x, y + 18, s, DIM)
            continue
        main = kind == "main"
        body += (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{th}" '
                 f'fill="{GREEN if main else "#0f231c"}"/>'
                 + text(x + pad, y + 18, s, BG if main else TEXT, extra=' font-weight="700"' if main else ""))
    save(name, W, h, title, body)

def portrait(x0, y0, w, h, lines=74):
    """Draws the ASCII art as CRT scanlines: brighter characters make the line thicker."""
    level = {c: i / 8 for i, c in enumerate(" .:;+xX$&")}
    art = (OUT / "portrait.txt").read_text().splitlines()
    cols = max(map(len, art))
    grid = [[level.get(c, 0) for c in r.ljust(cols)] for r in art]
    pitch, d = h / lines, ""
    for n in range(lines):
        f = n / (lines - 1) * (len(grid) - 1)
        a = int(f); b = min(a + 1, len(grid) - 1); t = f - a
        half = []
        for c in range(cols):
            v = grid[a][c] * (1 - t) + grid[b][c] * t
            half.append(v ** 1.7 * pitch * .43)
        y, step = y0 + (n + .5) * pitch, w / (cols - 1)
        pts = [(x0 + c * step, v) for c, v in enumerate(half)
               if c in (0, cols - 1) or not abs(half[c-1] - v) < .02 > abs(half[c+1] - v)]
        d += "M" + "L".join(f"{x:.1f} {y-v:.2f}" for x, v in pts)
        d += "L" + "L".join(f"{x:.1f} {y+v:.2f}" for x, v in reversed(pts)) + "z"
    return d

PIXELS = {"D": ["1110", "1001", "1001", "1001", "1110"], "E": ["1111", "1000", "1110", "1000", "1111"],
          "T": ["11111", "00100", "00100", "00100", "00100"], "O": ["0110", "1001", "1001", "1001", "0110"]}

def hero():
    w, h, px, left = 828, 400, 17, 36
    word, x = "", left
    for ch in "DETO":
        for r, row in enumerate(PIXELS[ch]):
            for c, on in enumerate(row):
                if on == "1":
                    word += f"M{x + c*px} {78 + r*24}h{px}v20h-{px}z"
        x += (len(PIXELS[ch][0]) + 1) * px
    px0, pw = 408, 420
    face = portrait(px0, 0, pw, h)
    body = (f'<defs><linearGradient id="m"><stop stop-color="#000"/><stop offset=".3" stop-color="#fff"/></linearGradient>'
            f'<mask id="k"><rect x="{px0}" width="{pw}" height="{h}" fill="url(#m)"/></mask>'
            f'<path id="p" d="{face}"/><path id="w" d="{word}"/>'
            f'<clipPath id="b"><rect class="band" x="{px0}" y="0" width="{pw}" height="46"/></clipPath>'
            f'<clipPath id="t"><rect x="{left}" y="262" width="350" height="38"/></clipPath></defs>'
            f'<rect width="{w}" height="{h}" fill="{BG}"/>'
            f'<g mask="url(#k)"><use href="#p" fill="{GREEN}" opacity=".62"/>'
            f'<g clip-path="url(#b)"><use href="#p" fill="#d9fff1"/></g></g>'
            f'<use class="gl" href="#w" fill="#d9fff1" opacity="0"/><use href="#w" fill="{GREEN}"/>')
    body += text(left, 236, "Abdufattoh Pulatov", TEXT, 27, 16.25, ' font-weight="700"')
    cw, tx, stops = 13.2, left + 26, ""
    body += '<g clip-path="url(#t)">'
    for i, role in enumerate(ROLES):
        n, at = len(role), i * 25
        stops += (f"{at}%{{transform:translateX(0);animation-timing-function:steps({n})}}"
                  f"{at+10}%,{at+24.99}%{{transform:translateX({n*cw+3:.1f}px)}}")
        body += text(tx, 288, role, TEXT, 21, cw, f' class="role" style="animation-delay:{i*3}s"'
                     + ("" if i else ' opacity="1"'))
    # A cover slides right to "type" each role; its left edge is the cursor.
    body += (f'<g class="wipe" style="transform:translateX({len(ROLES[0])*cw+3:.1f}px)">'
             f'<rect x="{tx}" y="262" width="400" height="38" fill="{BG}"/>'
             f'<rect x="{tx}" y="270" width="11" height="24" fill="{GREEN}"/></g></g>')
    body += text(left, 288, ">", GREEN, 21, cw)
    body += text(left, 336, MOTTO, DIM, 17, 10.23)
    css = ("@keyframes w{" + stops + "100%{transform:translateX(0)}}.wipe{animation:w 12s infinite}"
           ".role{opacity:0;animation:o 12s steps(1) infinite}.role[opacity]{opacity:1}"
           "@keyframes o{0%{opacity:1}25%,100%{opacity:0}}"
           ".band{animation:s 7s linear infinite}@keyframes s{0%{transform:translateY(-46px)}"
           "70%,100%{transform:translateY(400px)}}"
           ".gl{animation:g 6s steps(1) infinite}@keyframes g{0%,100%{opacity:0}"
           "92%{opacity:.8;transform:translate(-6px,3px)}94%{opacity:.8;transform:translate(6px,-3px)}96%{opacity:0}}")
    save("hero", w, h, f"DETO, Abdufattoh Pulatov. {MOTTO}", body, css)

def status():
    body = f'<rect width="828" height="30" fill="{GREEN}"/>'
    body += text(14, 20, "[deto] 0:whoami 1:now 2:stack 3:ai 4:unity 5:interests", BG)
    s = "deto@fedora"
    body += text(828 - 14 - len(s) * CW, 20, s, BG, extra=' font-weight="700"')
    save("status", 828, 30, "deto@fedora", body)

hero()
status()
whoami(356)
save("now", W, 356, "Current focus and goals",
     rows_pane(0, 188, "now", FOCUS, ">") + rows_pane(196, 160, "next", GOALS, "[ ]"))
tags("stack", "stack", STACK, 258)
tags("ai", "ai", AI, 258)
tags("unity", "unity", UNITY, 246)
save("interests", W, 246, "interests", rows_pane(0, 246, "interests", INTERESTS, "*"))
