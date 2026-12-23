#!/usr/bin/env python3
"""Generates the SVG panels used in README.md.

Edit the text in the "CONTENT" section, then run:  python3 assets/build.py
No dependencies. Everything is self-hosted, so nothing breaks when a badge service is down.
"""
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).parent

BG, BAR, LINE = "#070c0b", "#0c1513", "#1c3a31"
GREEN, TEXT, DIM, AMBER = "#00f5a0", "#cfe9de", "#6f9a8a", "#ffb454"
COLORS = {"g": GREEN, "t": TEXT, "d": DIM, "a": AMBER, "l": "#2f5a4c"}
FONT = "ui-monospace,'JetBrains Mono','SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"

# ---------------------------------------------------------------- CONTENT
ROLES = ["AI Engineer in Progress", "Unity + AI Developer", "RAG Enthusiast", "Open Source Builder"]
MOTTO = "Keep Learning. Keep Building."

# A line is a list of (color, text) parts. Max 44 characters per line.
def kv(key, value, color="t"):
    return [("g", key.ljust(11)), (color, value)]

WHOAMI = [
    [("g", "deto"), ("d", "@"), ("g", "fedora")],
    [("l", "-" * 42)],
    kv("name", "Abdufattoh Pulatov"),
    kv("nickname", "Deto"),
    kv("age", "22"),
    kv("born", "27 November 2004"),
    kv("country", "Uzbekistan"),
    kv("education", "Japan Digital University (JDU)"),
    kv("os", "Fedora Linux"),
    kv("gpu", "NVIDIA GeForce RTX 4060 Laptop"),
    kv("main lang", "C#", "a"),
    kv("speaks", "Uzbek (native), English,"),
    kv("", "Russian, Japanese (learning)"),
]

def tree(groups):
    rows = [[("g", "."),]]
    for i, (name, items) in enumerate(groups):
        last = i == len(groups) - 1
        rows.append([("l", "└── " if last else "├── "), ("g", name + "/")])
        for j, item in enumerate(items):
            end = "└── " if j == len(items) - 1 else "├── "
            rows.append([("l", ("    " if last else "│   ") + end), *item])
    return rows

STACK = tree([
    ("languages", [[("a", "C#"), ("d", "  <- main")],
                   [("t", "JavaScript, TypeScript")],
                   [("t", "Dart, PHP, SQL")]]),
    ("game-and-mobile", [[("t", "Unity, Flutter, React Native")]]),
    ("backend", [[("t", "Laravel")]]),
    ("devops", [[("t", "Git, Docker, Linux (Fedora)")]]),
])
AI = tree([
    ("training", [[("t", "PyTorch")]]),
    ("inference", [[("t", "Ollama, ONNX")]]),
    ("retrieval", [[("t", "ChromaDB, FAISS")], [("t", "BM25")]]),
    ("generative", [[("t", "Stable Diffusion, LoRA")]]),
])

def js(key, values, comma=True):
    row = [("g", f'  "{key}"'), ("d", ": [")]
    for i, v in enumerate(values):
        row += [("d", ", ")] * bool(i) + [("t", f'"{v}"')]
    return row + [("d", "]," if comma else "]")]

UNITY = [
    [("d", "{")],
    js("rendering", ["URP", "Shader Graph"]),
    js("animation", ["DOTween"]),
    js("async", ["UniTask"]),
    js("reactive", ["UniRx"]),
    js("di", ["VContainer"]),
    js("architecture", ["MVC", "MVP"], False),
    [("d", "}")],
]

def bullet(text, mark="> "):
    return [("g", mark), ("t", text)]

RESEARCH = [
    [("d", "# ai & machine learning")],
    bullet("Reinforcement Learning & ML-Agents"),
    bullet("Deep Learning, LLMs, AI Agents"),
    bullet("Computer Vision (YOLO)"),
    bullet("RAG with Llama and embeddings"),
    [("d", "# development")],
    bullet("Mobile games, Unity, system design"),
    bullet("Open source, Linux"),
]
FOCUS = [[("a", "[run] "), ("t", t)] for t in [
    "Building AI-powered applications", "Reinforcement Learning research",
    "Local RAG systems", "Unity AI projects", "Computer Vision & AI Agents"]]
GOALS = [[("d", "[ ] "), ("t", t)] for t in [
    "Become an AI Engineer", "Build intelligent autonomous systems",
    "Create impactful open-source projects", "Master the intersection of AI and Unity"]]

# ---------------------------------------------------------------- RENDERING
W, SIZE, CW, LH = 412, 14, 8.43, 22

STYLE = f"""text{{font-family:{FONT};white-space:pre;font-variant-ligatures:none}}
.cur{{animation:b 1.1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}"""
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

def text(x, y, s, fill, size=SIZE, cw=CW, extra=""):
    """textLength pins the width, so columns line up whichever monospace font is installed."""
    lead = len(s) - len(s.lstrip())
    s, x = s.strip(), x + lead * cw
    if not s:
        return ""
    fit = f' textLength="{len(s) * cw:.1f}" lengthAdjust="spacingAndGlyphs"'
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}"{fit}{extra}>{escape(s)}</text>'

def svg(w, h, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label, True)}"><style>{STYLE}{css}{CALM}</style>{body}</svg>\n')

def frame(w, h, title):
    return (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="6" fill="{BG}" stroke="{LINE}"/>'
            f'<path d="M1 30V7a6 6 0 0 1 6-6H{w-7}a6 6 0 0 1 6 6V30z" fill="{BAR}"/>'
            f'<path d="M1 30.5H{w-1}" stroke="{LINE}"/>'
            + text(18, 20, "$", GREEN, 13, 7.83) + text(33.7, 20, title, TEXT, 13, 7.83)
            + f'<rect class="cur" x="{33.7 + (len(title) + .6) * 7.83:.1f}" y="9" width="7" height="14" fill="{GREEN}"/>')

def panel(name, cmd, rows, h):
    body = frame(W, h, cmd)
    top = 30 + (h - 30 - len(rows) * LH) / 2 + 16
    for i, row in enumerate(rows):
        col = 0
        for c, s in row:
            body += text(18 + col * CW, top + i * LH, s, COLORS[c])
            col += len(s)
        assert col <= 45, (name, col, row)
    (OUT / f"{name}.svg").write_text(svg(W, h, cmd, body))

def portrait(h):
    ramp = {**dict.fromkeys(".:", "#1d5c48"), **dict.fromkeys(";+", "#17805f"),
            **dict.fromkeys("xX", "#0f6b4e"), "$": "#12c98a", "&": "#8dffd6"}
    rows = (OUT / "portrait.txt").read_text().splitlines()
    cw, lh = (W - 24) / max(map(len, rows)), (h - 30 - 20) / len(rows)
    body = frame(W, h, "cat portrait.txt")
    for r, row in enumerate(rows):
        start = 0
        while start < len(row):
            c, end = ramp.get(row[start]), start
            while end < len(row) and ramp.get(row[end]) == c:
                end += 1
            if c:
                body += text(12 + start * cw, 30 + 10 + (r + .8) * lh, row[start:end], c, 8.6, cw)
            start = end
    body += (f'<rect class="scan" x="1" y="31" width="{W-2}" height="34" fill="url(#s)"/>'
             f'<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="{GREEN}" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="{GREEN}" stop-opacity=".28"/></linearGradient></defs>')
    css = f".scan{{animation:s 6s linear infinite}}@keyframes s{{to{{transform:translateY({h-66}px)}}}}"
    (OUT / "portrait.svg").write_text(svg(W, h, "ASCII portrait of Deto", body, css))

PIXELS = {
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
}

def hero():
    w, h, px = 840, 300, 16
    rnd = random.Random(4)
    body = (f'<clipPath id="c"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="6"/></clipPath>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="6" fill="{BG}" stroke="{LINE}"/><g clip-path="url(#c)">')
    # Falling code: each column holds two identical halves, so the loop is seamless.
    for i in range(35):
        glyphs = [rnd.choice("01<>{}[]/\\=+*#$;:&") if rnd.random() < .55 else "" for _ in range(17)] * 2
        x = 12 + i * 24.3
        tone = .13 if 170 < x < 670 else .34
        spans = "".join(f'<text x="{x:.0f}" y="{k*18-290}">{escape(g)}</text>' for k, g in enumerate(glyphs) if g)
        body += (f'<g class="r" fill="{GREEN}" font-size="13" opacity="{tone}" '
                 f'style="animation-duration:{rnd.uniform(9, 22):.1f}s">{spans}</g>')
    path, x0 = "", (w - (4 * 5 + 3 * 2) * px) / 2
    for n, ch in enumerate("DETO"):
        for r, row in enumerate(PIXELS[ch]):
            for c, on in enumerate(row):
                if on == "1":
                    path += f"M{x0 + (n * 7 + c) * px:.0f} {44 + r * px}h{px-2}v{px-2}h-{px-2}z"
    body += (f'<path class="gl" d="{path}" fill="{AMBER}" opacity="0"/>'
             f'<path d="{path}" fill="{GREEN}"/>')
    def center(y, s, fill, size, cw, extra=""):
        return text((w - len(s) * cw) / 2, y, s, fill, size, cw, extra)
    body += center(192, "ABDUFATTOH PULATOV", TEXT, 24, 18)
    css = (".r{animation:f linear infinite}@keyframes f{to{transform:translateY(306px)}}"
           ".gl{animation:g 7s steps(1) infinite}@keyframes g{0%,100%{opacity:0}"
           "92%{opacity:.9;transform:translate(-7px,3px)}94%{opacity:.9;transform:translate(6px,-2px)}96%{opacity:0}}"
           ".role{opacity:0;animation:o 12s steps(1) infinite}.role:first-of-type{opacity:1}"
           "@keyframes o{0%{opacity:1}25%,100%{opacity:0}}"
           ".wipe{animation:w 12s infinite}")
    # The cover slides right to "type" the line; its left edge is the cursor.
    cw, left = 14.4, 247
    stops = ""
    for i, role in enumerate(ROLES):
        n, at = len(role), i * 25
        end = f"transform:translateX({n * cw + 3:.1f}px)"
        stops += (f"{at}%{{transform:translateX(0);animation-timing-function:steps({n})}}"
                  f"{at + 10}%,{at + 24.99}%{{{end}}}")
    css += f"@keyframes w{{{stops}100%{{transform:translateX(0)}}}}"
    body += '<clipPath id="t"><rect x="215" y="214" width="410" height="36"/></clipPath><g clip-path="url(#t)"><g>'
    for i, role in enumerate(ROLES):
        body += text(left, 240, role, GREEN, 22, cw, f' class="role" style="animation-delay:{i*3}s"')
    body += (f'</g><g class="wipe" style="transform:translateX(348px)"><rect x="{left}" y="214" width="420" height="36" fill="{BG}"/>'
             f'<rect x="{left}" y="221" width="12" height="24" fill="{GREEN}"/></g></g>')
    body += text(left - 28, 240, ">", AMBER, 22, cw)
    body += center(276, MOTTO, DIM, 16, 9.63) + "</g>"
    (OUT / "hero.svg").write_text(svg(w, h, "DETO - Abdufattoh Pulatov. " + MOTTO, body, css))

hero()
portrait(372)
panel("whoami", "neofetch", WHOAMI, 372)
panel("stack", "tree ~/stack", STACK, 300)
panel("ai", "tree ~/ai", AI, 300)
panel("unity", "cat unity-stack.json", UNITY, 228)
panel("research", "cat interests.md", RESEARCH, 228)
panel("focus", "ps --current-focus", FOCUS, 164)
panel("goals", "cat goals.todo", GOALS, 164)
