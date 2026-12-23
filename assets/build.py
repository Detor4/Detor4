#!/usr/bin/env python3
"""Generates the animated SVG panels used in README.md.

Edit the "CONTENT" section, then run:  python3 assets/build.py
No dependencies. GitHub blocks JavaScript in a README, so all motion is CSS/SMIL inside the SVGs.
"""
import math
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
BG, LINE = "#14070b", "#4d1a26"
RED, ROSE, WHITE, MUTED = "#ff4155", "#ff9a96", "#fff3f1", "#c99294"
CHIP = "#3d1420"
FONT = "ui-monospace,'JetBrains Mono','SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"

# ---------------------------------------------------------------- CONTENT
NAME = "Abdufattoh Po'latov"
ROLES = ["Game Developer", "Cyber Security", "Agency Security", "AI Engineer"]
MOTTO = "Keep Learning. Keep Building."
ABOUT = [("Nickname", "Deto"), ("Age", "22"), ("Born", "27 November 2004"), ("Country", "Uzbekistan"),
         ("Studies", "Japan Digital University"), ("Language", "C#"), ("Tools", "Git, Linux")]
SECURITY = ["Cyber Security", "Agency Security"]
AI = ["PyTorch", "Ollama", "ONNX", "Stable Diffusion", "LoRA"]
GAMES = ["Unity", "C#", "URP", "Shader Graph", "DOTween", "UniTask", "UniRx", "VContainer", "MVC", "MVP"]
SPEAKS = [("Uzbek", "Native"), ("English", "Active"), ("Russian", "Active"), ("Japanese", "Learning")]

# ---------------------------------------------------------------- HELPERS
W, H, PAD = 412, 400, 24
rnd = random.Random(7)

def text(x, y, s, fill=WHITE, size=16, bold=False, extra=""):
    """textLength pins the width, so columns line up whichever monospace font is installed."""
    weight = ' font-weight="700"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" textLength="{len(s)*size*.6:.1f}" '
            f'lengthAdjust="spacingAndGlyphs"{weight}{extra}>{escape(s)}</text>')

def save(name, w, h, label, body, css="", stroke=LINE):
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h+6}" width="{w}" height="{h+6}" role="img" '
        f'aria-label="{escape(label, True)}"><style>text{{font-family:{FONT};white-space:pre;'
        f'font-variant-ligatures:none}}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}'
        f'</style><rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="12" fill="{BG}" stroke="{stroke}" '
        f'stroke-width="1.5"/>{body}</svg>\n')

def tags(items, y, seconds=1.1):
    """Tags light up one after another, forever."""
    body, x, total = "", PAD, len(items) * seconds
    for i, item in enumerate(items):
        w = len(item) * 9 + 18
        if x + w > W - PAD + 4:
            x, y = PAD, y + 37
        box = f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="29" rx="5" '
        body += (box + f'fill="{CHIP}"/>' + box + f'class="tag" fill="#b3182f" opacity="0" '
                 f'style="animation-duration:{total:.1f}s;animation-delay:{i*seconds:.1f}s"/>'
                 + text(x + 9, y + 20, item, WHITE, 15, True))
        x += w + 8
    hold = 100 / len(items)
    return body, f".tag{{animation:t infinite}}@keyframes t{{0%,{hold*1.6:.1f}%,100%{{opacity:0}}{hold*.3:.1f}%,{hold:.1f}%{{opacity:1}}}}"

# ---------------------------------------------------------------- PANELS
def hero(w=828, h=350):
    # Globe: each meridian is a circle squeezed from +1 to -1, which reads as rotation.
    cx, cy, r = 652, 175, 132
    globe = f'<circle r="{r}" fill="#1f0a11" stroke="{RED}" stroke-width="1.6"/>'
    for lat in (-60, -30, 0, 30, 60):
        a = math.radians(lat)
        globe += f'<path d="M{-r*math.cos(a):.1f} {r*math.sin(a):.1f}H{r*math.cos(a):.1f}"/>'
    for i in range(6):
        globe += (f'<circle class="mer" r="{r}" style="transform:scaleX({math.cos(math.pi*(i+.5)/6):.2f});'
                  f'animation-delay:{-i*2}s"/>')
    spots = [(-88, 40), (-34, -72), (52, -52), (92, 34), (6, 78), (-8, 4)]
    arcs = ""
    for n, (a, b) in enumerate([(0, 1), (1, 3), (2, 4), (5, 2), (3, 5), (4, 0)]):
        (x1, y1), (x2, y2) = spots[a], spots[b]
        mx, my = (x1 + x2) / 2 * 1.55, (y1 + y2) / 2 * 1.55 - 26
        d = f'M{x1} {y1}Q{mx:.0f} {my:.0f} {x2} {y2}'
        arcs += (f'<path d="{d}" stroke="{ROSE}" stroke-opacity=".25"/><path class="arc" d="{d}" pathLength="100" '
                 f'stroke="{WHITE}" stroke-width="2.4" stroke-linecap="round" style="animation-delay:{n*.7:.1f}s"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/><circle class="ping" cx="{x}" cy="{y}" r="4" '
                   f'stroke="{RED}" style="transform-origin:{x}px {y}px;animation-delay:{i*.5:.1f}s"/>'
                   for i, (x, y) in enumerate(spots))
    body = (f'<g transform="translate({cx} {cy})" fill="none"><g transform="rotate(-20)" stroke="#8c2a3c" '
            f'stroke-width="1.2">{globe}</g>{arcs}{dots}</g>')
    body += text(36, 82, "deto@github", RED, 18, True) + text(36 + 11 * 10.8, 82, ":~$ whoami", MUTED, 18)
    # Name: every letter flickers through random glyphs before it settles.
    size, cw = 38, 22.8
    for i, ch in enumerate(NAME):
        if ch == " ":
            continue
        x = 36 + i * cw
        body += text(x, 146, ch, WHITE, size, True, f' class="set" style="animation-name:s{i}"')
        for k in range(2):
            body += text(x, 146, rnd.choice("#$%&@?01<>/=+*X"), RED, size, True,
                         f' class="noise n{k}" opacity="0" style="animation-name:h{i},f{k}"')
    css = "".join(f"@keyframes s{i}{{0%{{opacity:0}}{1.5+i*.75:.2f}%,100%{{opacity:1}}}}"
                  f"@keyframes h{i}{{0%{{visibility:visible}}{1.5+i*.75:.2f}%,100%{{visibility:hidden}}}}"
                  for i in range(len(NAME)))
    # Roles: a cover slides right to "type" each one; its left edge is the cursor.
    size, y = 25, 204
    cw, tx, stops = size * .6, 66, ""
    body += f'<clipPath id="t"><rect x="{tx}" y="{y-28}" width="320" height="42"/></clipPath><g clip-path="url(#t)">'
    for i, role in enumerate(ROLES):
        n, at = len(role), i * 25
        stops += (f"{at}%{{transform:translateX(0);animation-timing-function:steps({n})}}"
                  f"{at+8}%,{at+21}%{{transform:translateX({n*cw+3:.1f}px);animation-timing-function:steps({n})}}"
                  f"{at+24.9}%{{transform:translateX(0)}}")
        body += text(tx, y, role, ROSE, size, True, f' class="r{"" if i else " first"}" style="animation-delay:{i*3}s"')
    body += (f'<g class="w" style="transform:translateX({len(ROLES[0])*cw+3:.1f}px)">'
             f'<rect x="{tx}" y="{y-28}" width="340" height="42" fill="{BG}"/>'
             f'<rect x="{tx}" y="{y-21}" width="12" height="27" fill="{RED}"/></g></g>')
    body += text(36, y, ">", RED, size, True) + text(36, 268, MOTTO, MUTED, 20)
    css += ("@keyframes w{" + stops + "100%{transform:translateX(0)}}.w{animation:w 12s infinite}"
            ".r{opacity:0;animation:o 12s steps(1) infinite}.first{opacity:1}@keyframes o{0%{opacity:1}25%,100%{opacity:0}}"
            ".set{animation:16s steps(1) infinite}.noise{animation:16s steps(1) infinite,.16s steps(1) infinite}"
            "@keyframes f0{0%{opacity:1}50%{opacity:0}}@keyframes f1{0%{opacity:0}50%{opacity:1}}"
            ".mer{animation:m 12s cubic-bezier(.37,0,.63,1) infinite;vector-effect:non-scaling-stroke}"
            "@keyframes m{from{transform:scaleX(1)}to{transform:scaleX(-1)}}"
            ".arc{stroke-dasharray:14 186;stroke-dashoffset:14;animation:a 4.2s linear infinite}"
            "@keyframes a{0%{stroke-dashoffset:14}55%,100%{stroke-dashoffset:-100}}"
            ".ping{animation:p 3s ease-out infinite}@keyframes p{0%{transform:scale(1);opacity:1}80%,100%{transform:scale(5);opacity:0}}")
    save("hero", w, h, f"{NAME}. {', '.join(ROLES)}. {MOTTO}", body, css)

def about():
    step, top = 45, 68
    body = (text(PAD, 44, "About me", WHITE, 24, True)
            + f'<rect class="row" x="10" y="{top}" width="{W-20}" height="{step}" rx="7" fill="{CHIP}"/>')
    for i, (k, v) in enumerate(ABOUT):
        y = top + i * step + 29
        body += text(PAD, y, k, ROSE, 15) + text(PAD + 98, y, v, WHITE, 18, True)
    n = len(ABOUT)
    stops = "".join(f"{i*100/n:.2f}%,{(i+.75)*100/n:.2f}%{{transform:translateY({i*step}px)}}" for i in range(n))
    save("about", W, H, "About me", body,
         f".row{{animation:r {n*1.6:.1f}s ease-in-out infinite}}@keyframes r{{{stops}100%{{transform:translateY(0)}}}}")

def security():
    cx, cy, r, turn = 206, 150, 124, 5
    body = f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="#210a11"/>'
    body += "".join(f'<circle r="{r*k/3:.0f}" fill="none" stroke="#8c2a3c"/>' for k in (1, 2, 3))
    body += f'<path d="M{-r} 0H{r}M0 {-r}V{r}" stroke="#5e1e2c"/><g class="sweep">'
    for i in range(10):  # stacked slices fake an angular fade
        a = math.radians(-(i + 1) * 7)
        body += f'<path d="M0 0L{r} 0A{r} {r} 0 0 0 {r*math.cos(a):.1f} {r*math.sin(a):.1f}z" fill="{RED}" opacity=".07"/>'
    body += f'<path d="M0 0H{r}" stroke="{WHITE}" stroke-width="2.5"/></g>'
    for deg, dist in ((35, 70), (110, 96), (160, 48), (228, 84), (300, 104), (330, 40)):
        x, y = dist * math.cos(math.radians(deg)), dist * math.sin(math.radians(deg))
        delay = deg / 360 * turn - turn  # flashes as the beam passes over it
        body += (f'<circle class="blip" cx="{x:.0f}" cy="{y:.0f}" r="5.5" fill="{WHITE}" style="animation-delay:{delay:.2f}s"/>'
                 f'<circle class="ring" cx="{x:.0f}" cy="{y:.0f}" r="6" fill="none" stroke="{RED}" stroke-width="2" opacity="0" '
                 f'style="transform-origin:{x:.0f}px {y:.0f}px;animation-delay:{delay:.2f}s"/>')
    body += "</g>"
    for i, s in enumerate(SECURITY):
        body += text((W - len(s) * 28 * .6) / 2, 324 + i * 42, s, RED if i == 0 else WHITE, 28, True)
    css = (f".sweep{{animation:s {turn}s linear infinite}}@keyframes s{{to{{transform:rotate(360deg)}}}}"
           f".blip{{animation:b {turn}s infinite}}@keyframes b{{0%{{opacity:1}}70%,100%{{opacity:.12}}}}"
           f".ring{{animation:g {turn}s ease-out infinite}}@keyframes g{{0%{{opacity:1;transform:scale(1)}}22%,100%{{opacity:0;transform:scale(4)}}}}")
    save("security", W, H, " and ".join(SECURITY), body, css, RED)

def ai():
    layers = [3, 5, 5, 2]
    pos = [[(56 + i * 100, 116 + (k - (n - 1) / 2) * 38) for k in range(n)] for i, n in enumerate(layers)]
    wires = pulses = nodes = ""
    for i in range(len(layers) - 1):
        for a in pos[i]:
            for b in pos[i + 1]:
                d = f'M{a[0]} {a[1]:.0f}L{b[0]} {b[1]:.0f}'
                wires += d
                if rnd.random() < .5:
                    pulses += (f'<path class="sig" d="{d}" pathLength="100" '
                               f'style="animation-delay:{i*.6 + rnd.choice((0, .15, .3)):.2f}s"/>')
        nodes += "".join(f'<circle class="node" cx="{x}" cy="{y:.0f}" r="10" style="animation-delay:{i*.6:.1f}s"/>' for x, y in pos[i])
    nodes += "".join(f'<circle class="node" cx="{x}" cy="{y:.0f}" r="10" style="animation-delay:1.8s"/>' for x, y in pos[-1])
    chips, css = tags(AI, 286)
    body = (f'<path d="{wires}" stroke="#5e1e2c" fill="none"/><g fill="none" stroke="{ROSE}" stroke-width="2.6" '
            f'stroke-linecap="round">{pulses}</g><g fill="#7a1f30" stroke="{RED}" stroke-width="2">{nodes}</g>'
            + text(PAD, 262, "AI Engineer", WHITE, 24, True) + chips)
    save("ai", W, H, "AI Engineer: " + ", ".join(AI), body, css +
         ".sig{stroke-dasharray:12 188;stroke-dashoffset:13;animation:g 3s linear infinite}"
         "@keyframes g{0%{stroke-dashoffset:13}24%,100%{stroke-dashoffset:-101}}"
         ".node{animation:n 3s infinite}@keyframes n{0%{fill:#fff3f1}30%,100%{fill:#7a1f30}}")

def games():
    def cube(angle, half, cx=206, cy=108):
        pts = []
        for x, y, z in [(x, y, z) for y in (-1, 1) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]:
            c, s = math.cos(angle), math.sin(angle)
            x, z = x * c - z * s, x * s + z * c
            y, z = y * .92 - z * .38, y * .38 + z * .92
            k = half * 4.6 / (4.6 + z)
            pts.append((cx + x * k, cy + y * k))
        edges = [(i, (i + 1) % 4) for i in range(4)] + [(i + 4, (i + 1) % 4 + 4) for i in range(4)] + [(i, i + 4) for i in range(4)]
        return "".join(f"M{pts[a][0]:.1f} {pts[a][1]:.1f}L{pts[b][0]:.1f} {pts[b][1]:.1f}" for a, b in edges)
    def spinning(half, sign, colour, width):
        frames = [cube(sign * math.pi / 2 * f / 24 + .35, half) for f in range(25)]
        return (f'<path d="{frames[0]}" stroke="{colour}" stroke-width="{width}" stroke-linecap="round">'
                f'<animate attributeName="d" dur="4s" repeatCount="indefinite" values="{";".join(frames)}"/></path>')
    floor = "".join(f"M206 128L{206 + k*70} 226" for k in range(-6, 7))
    body = (f'<clipPath id="f"><rect x="2" y="160" width="408" height="62"/></clipPath><g fill="none"><g clip-path="url(#f)" stroke="{LINE}">'
            f'<path d="{floor}"/>' + "".join(f'<path class="fl" d="M0 160H412" style="animation-delay:{-i*.8:.1f}s"/>' for i in range(5))
            + "</g>" + spinning(62, 1, RED, 3) + spinning(27, -1, WHITE, 2.2) + "</g>")
    chips, css = tags(GAMES, 270, .8)
    body += text(PAD, 254, "Game Developer", WHITE, 24, True) + chips
    save("games", W, H, "Game Developer: " + ", ".join(GAMES), body, css +
         ".fl{animation:f 4s cubic-bezier(.6,0,1,.6) infinite}@keyframes f{to{transform:translateY(64px)}}")

def speaks(w=828, h=104):
    body = ""
    for i, (language, level) in enumerate(SPEAKS):
        x = 36 + i * 200
        body += text(x, 50, language, WHITE, 26, True) + text(x, 80, level, ROSE, 20)
    save("speaks", w, h, "Languages I speak", body)

def verdict(name, title, note, colour, css):
    """Result banners for the game in the README."""
    body = (f'<g class="v"><rect x="1" y="1" width="{W-2}" height="82" rx="11" fill="{colour}"/>'
            + text(PAD, 38, title, WHITE, 25, True) + text(PAD, 66, note, WHITE, 16) + "</g>")
    save(name, W, 84, f"{title}. {note}", body, css)

hero()
about()
security()
ai()
games()
speaks()
shake = ".v{animation:v 2.4s infinite}@keyframes v{0%,16%,100%{transform:none}3%,9%{transform:translateX(-5px)}6%,12%{transform:translateX(5px)}}"
glow = ".v{animation:v 1.8s ease-in-out infinite}@keyframes v{50%{opacity:.78}}"
verdict("denied", "Access denied", "Close this one and try another.", "#571521", shake)
verdict("granted", "Access granted", "The next lock is below.", "#c4162f", glow)
verdict("root", "You are root", "All three locks are open.", "#c4162f", glow)
