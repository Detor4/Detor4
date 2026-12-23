#!/usr/bin/env python3
"""Generates the SVG panels used in README.md.

Edit the "CONTENT" section, then run:  python3 assets/build.py
No dependencies, and no external badge services.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
DARK, WINE, CHIP = "#1d060b", "#34101a", "#5c1626"      # grounds
RED, ROSE, WHITE = "#c4162f", "#ff9a96", "#fff4f2"      # field, labels, values
FONT = "ui-monospace,'JetBrains Mono','SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"

# ---------------------------------------------------------------- CONTENT
NAME = "Abdufattoh Po'latov"
ROLES = ["Game Developer", "Cyber Security", "Agency Security", "AI Engineer"]
MOTTO = "Keep Learning. Keep Building."
ABOUT = [("Name", NAME), ("Nickname", "Deto"), ("Age", "22"), ("Born", "27 November 2004"),
         ("Country", "Uzbekistan"), ("Studies", "Japan Digital University")]
SECURITY = ["Cyber Security", "Agency Security"]
SECURITY_TOOLS = []  # e.g. ["Nmap", "Wireshark"]: shown as tags in the security panel
# Tags: a leading * marks the main one.
STACK = [("Main language", ["*C#"]), ("Game engine", ["Unity"]),
         ("Tools", ["Git", "Linux"])]
AI = [("Training", ["PyTorch"]), ("Running models", ["Ollama", "ONNX"]),
      ("Image generation", ["Stable Diffusion", "LoRA"])]
UNITY = [("Rendering and animation", ["URP", "Shader Graph", "DOTween"]),
         ("Async and reactive", ["UniTask", "UniRx"]),
         ("Architecture", ["VContainer", "MVC", "MVP"])]
SPEAKS = [("Uzbek", "Native"), ("English", "Active"), ("Russian", "Active"), ("Japanese", "Learning")]

# ---------------------------------------------------------------- RENDERING
W, PAD = 412, 22

def text(x, y, s, fill=WHITE, size=16, bold=False, extra=""):
    """textLength pins the width, so columns line up whichever monospace font is installed."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" textLength="{len(s)*size*.6:.1f}" '
            f'lengthAdjust="spacingAndGlyphs"{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}{extra}>{escape(s)}</text>')

def save(name, w, h, label, body, css=""):
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
        f'aria-label="{escape(label, True)}"><style>text{{font-family:{FONT};white-space:pre;'
        f'font-variant-ligatures:none}}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}'
        f'</style>{body}</svg>\n')

def panel(h, title, ground=DARK):
    soft = WHITE if ground == RED else ROSE
    return (f'<rect width="{W}" height="{h-6}" fill="{ground}"/>'
            + text(PAD, 40, "~/", soft, 22) + text(PAD + 26.4, 40, title, WHITE, 22, True))

def pairs(name, title, rows, h, step):
    body = panel(h, title)
    for i, (k, v) in enumerate(rows):
        y = 60 + i * step
        if i % 2 == 0:
            body += f'<rect y="{y}" width="{W}" height="{step}" fill="{WINE}"/>'
        body += text(PAD, y + step / 2 + 5, k, ROSE, 15) + text(PAD + 102, y + step / 2 + 6, v, WHITE, 18, True)
    save(name, W, h, title, body)

def roles(h=370, step=74, size=30):
    body = panel(h, "what-i-do", RED)
    for i, r in enumerate(ROLES):
        y, main = 60 + i * step, r == SECURITY[0]
        if main:  # the emphasised role sits on a white bar
            body += f'<rect y="{y+8}" width="{W}" height="{step-16}" fill="{WHITE}"/>'
        body += text(PAD, y + step / 2 + 10, r, RED if main else WHITE, size, True)
    save("roles", W, h, "what I do", body)

LOCK = ["00111100", "01100110", "01000010", "01000010", "11111111",
        "11111111", "11100111", "11100111", "11111111", "11111111"]

def security(h=306, cell=19):
    """A padlock built from the hex bytes of the panel's own text."""
    body, code, n = panel(h, "cyber-security", RED), " / ".join(SECURITY) + " / ", 0
    for r, row in enumerate(LOCK):
        for c, on in enumerate(row):
            if on == "1":
                x, y = PAD + c * cell, 76 + r * cell
                body += (f'<rect x="{x}" y="{y}" width="{cell+.3}" height="{cell+.3}" fill="{WHITE}"/>'
                         + text(x + 2.9, y + 13.6, f"{ord(code[n % len(code)]):02x}", RED, 11, True))
                n += 1
    x = PAD + 8 * cell + 24
    for i, s in enumerate(SECURITY):
        for j, word in enumerate(s.split()):
            body += text(x, 104 + i * 84 + j * 30, word, WHITE, 26, True)
    x0, y = x, 246
    for tool in SECURITY_TOOLS:
        w = len(tool) * 8.4 + 14
        if x + w > W - 10:
            x, y = x0, y + 30
        body += f'<rect x="{x}" y="{y}" width="{w:.1f}" height="25" fill="{DARK}"/>' + text(x + 7, y + 17, tool, WHITE, 14, True)
        x += w + 6
    save("security", W, h, "cyber security", body)

def speaks():
    """Full-width closing strip, one column per language."""
    body = f'<rect width="828" height="118" fill="{RED}"/>'
    for i, (language, level) in enumerate(SPEAKS):
        x = 28 + i * 204
        body += text(x, 56, language, WHITE, 28, True) + text(x, 90, level, WHITE, 22)
    save("speaks", 828, 118, "Languages I speak", body)

def tags(name, title, groups, h, ground=DARK):
    body, y = panel(h, title, ground), 78
    for label, items in groups:
        body += text(PAD, y, label, ROSE, 15)
        x, y = PAD, y + 12
        for item in items:
            main, item = item[0] == "*", item.lstrip("*")
            w = len(item) * 9.6 + 20
            if x + w > W - 14:
                x, y = PAD, y + 38
            body += (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="31" fill="{WHITE if main else CHIP}"/>'
                     + text(x + 10, y + 21, item, RED if main else WHITE, 16, True))
            x += w + 8
        y += 62
    save(name, W, h, title, body)

PIXELS = {"D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
          "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
          "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
          "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"]}

def hero():
    """A real hex dump: the bytes are the ASCII codes of the profile text, row by row."""
    w, cols, rows, cw, ch = 828, 48, 17, 17.25, 17
    source = " / ".join([NAME, "Deto", *ROLES, MOTTO, *(f"{k}: {v}" for k, v in ABOUT), *SECURITY_TOOLS,
                         *(i.lstrip("*") for g in STACK + AI + UNITY for i in g[1])]) + " / "
    lit = {(1 + 6 * 2 * n + 2 * c + dc, 1 + 2 * r + dr) for n, letter in enumerate("DETO")
           for r, row in enumerate(PIXELS[letter]) for c, on in enumerate(row) if on == "1"
           for dc in (0, 1) for dr in (0, 1)}
    top = rows * ch
    h = top + 132
    body = f'<rect width="{w}" height="{h}" fill="{DARK}"/>'
    for c in range(cols):
        cells = [[], []]
        block = ""
        for r in range(rows):
            byte = f"{ord(source[(r * cols + c) % len(source)]):02x}"
            on = (c, r) in lit
            if on:
                block += f"M{c*cw:.2f} {r*ch}h{cw+.3:.2f}v{ch+.3}h-{cw+.3:.2f}z"
            cells[on].append(f'<tspan x="{c*cw+2.4:.1f}" y="{r*ch+12.6:.1f}">{byte}</tspan>')
        body += f'<text font-size="10.5" fill="#8a2a3b">{"".join(cells[0])}</text>'
        if block:
            body += (f'<g class="c" style="animation-delay:{c*.03:.2f}s"><path d="{block}" fill="#ff4d55"/>'
                     f'<text font-size="10.5" font-weight="700" fill="#7d0a1d">{"".join(cells[1])}</text></g>')
    body += f'<rect y="{top}" width="{w}" height="{h-top}" fill="{RED}"/>'
    body += text(28, top + 57, NAME, WHITE, 41, True)
    size = 23
    cw2, tx, y, stops = size * .6, 28 + 2 * size * .6, top + 102, ""
    body += f'<clipPath id="t"><rect x="28" y="{y-26}" width="420" height="38"/></clipPath><g clip-path="url(#t)">'
    for i, role in enumerate(ROLES):
        n, at = len(role), i * 25
        stops += (f"{at}%{{transform:translateX(0);animation-timing-function:steps({n})}}"
                  f"{at+10}%,{at+24.99}%{{transform:translateX({n*cw2+3:.1f}px)}}")
        body += text(tx, y, role, WHITE, size, False, f' class="r{"" if i else " first"}" style="animation-delay:{i*4}s"')
    # A cover slides right to "type" each role; its left edge is the cursor.
    body += (f'<g class="w" style="transform:translateX({len(ROLES[0])*cw2+3:.1f}px)">'
             f'<rect x="{tx:.1f}" y="{y-26}" width="420" height="38" fill="{RED}"/>'
             f'<rect x="{tx:.1f}" y="{y-20}" width="12" height="26" fill="{WHITE}"/></g></g>')
    body += text(28, y, "$", WHITE, size)
    a, b = MOTTO.split(". ")
    for i, part in enumerate([a + ".", b]):
        body += text(w - 28 - len(part) * 12, top + 76 + i * 26, part, WHITE, 20, True)
    css = ("@keyframes w{" + stops + "100%{transform:translateX(0)}}.w{animation:w 16s infinite}"
           ".r{opacity:0;animation:o 16s steps(1) infinite}.first{opacity:1}"
           "@keyframes o{0%{opacity:1}25%,100%{opacity:0}}"
           ".c{animation:c .5s steps(3) backwards}@keyframes c{from{opacity:0}}")
    save("hero", w, h + 6, f"DETO, {NAME}. {MOTTO}", body, css)

hero()
pairs("about", "about", ABOUT, 370, 50)
roles()
security()
tags("ai", "ai", AI, 306)
tags("unity", "unity", UNITY, 306, WINE)
tags("stack", "stack", STACK, 306, WINE)
speaks()
