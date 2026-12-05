#!/usr/bin/env python3
"""
PRIYANSHU.EXE — asset generator
================================
Builds every animated pixel-art SVG used by the profile README.
No dependencies. Edit the CONFIG block, then run:

    python3 assets/build_assets.py

All art is drawn from a built-in 5x7 bitmap font and hand-made sprites,
so it renders identically everywhere (no web fonts needed).
"""
import os
import random

OUT = os.path.dirname(os.path.abspath(__file__))

# ─────────────────────────── CONFIG ───────────────────────────
NAME    = "PRIYANSHU"
HANDLE  = "PRIDEV07"
MOTTO   = "KEEP GRIND · KEEP CODE"
CLASS   = "FULL-STACK SORCERER"
GUILD   = "CODESAVVY"
STATUS  = "GRINDING"
SPECIAL = "SPECIAL MOVE: 3AM DEBUG COMBO"
# (label, value 0-100) — tweak these to taste
STATS = [("WEB", 85), ("MOBILE", 80), ("BACKEND", 75),
         ("ALGO", 90), ("DESIGN", 70), ("3D", 55)]
STAGES = ["PLAYER SELECT", "INVENTORY", "BOSS FIGHT",
          "ARENAS", "SCOREBOARD", "CO-OP MODE"]
BATTLE_LINES = [
    "A WILD BUG.EXE APPEARED!",
    f"{NAME} USED CONSOLE.LOG!",
    "IT'S NOT VERY EFFECTIVE...",
    f"{NAME} USED DEBUGGER!",
    "IT'S SUPER EFFECTIVE!",
    "BUG.EXE FAINTED!",
    "+999 XP · KEEP GRIND!",
]

# palette
BG, INK, DEEP = "#0d0221", "#0b0414", "#1a0533"
MAG, CYAN, YEL = "#ff2bd6", "#00f0ff", "#ffe600"
PUR, WHITE, DIM = "#7b2ff7", "#f8f8ff", "#9a8fc0"
GREEN, RED, ORANGE = "#39ff14", "#ff3864", "#ff7a00"
SLOT = "#2a1446"

# ─────────────────────────── 5x7 FONT ───────────────────────────
_F = {
    'A': ".###. #...# #...# ##### #...# #...# #...#",
    'B': "####. #...# #...# ####. #...# #...# ####.",
    'C': ".###. #...# #.... #.... #.... #...# .###.",
    'D': "####. #...# #...# #...# #...# #...# ####.",
    'E': "##### #.... #.... ####. #.... #.... #####",
    'F': "##### #.... #.... ####. #.... #.... #....",
    'G': ".###. #...# #.... #.### #...# #...# .####",
    'H': "#...# #...# #...# ##### #...# #...# #...#",
    'I': ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    'J': "..### ...#. ...#. ...#. ...#. #..#. .##..",
    'K': "#...# #..#. #.#.. ##... #.#.. #..#. #...#",
    'L': "#.... #.... #.... #.... #.... #.... #####",
    'M': "#...# ##.## #.#.# #.#.# #...# #...# #...#",
    'N': "#...# #...# ##..# #.#.# #..## #...# #...#",
    'O': ".###. #...# #...# #...# #...# #...# .###.",
    'P': "####. #...# #...# ####. #.... #.... #....",
    'Q': ".###. #...# #...# #...# #.#.# #..#. .##.#",
    'R': "####. #...# #...# ####. #.#.. #..#. #...#",
    'S': ".#### #.... #.... .###. ....# ....# ####.",
    'T': "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    'U': "#...# #...# #...# #...# #...# #...# .###.",
    'V': "#...# #...# #...# #...# #...# .#.#. ..#..",
    'W': "#...# #...# #...# #.#.# #.#.# #.#.# .#.#.",
    'X': "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    'Y': "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..",
    'Z': "##### ....# ...#. ..#.. .#... #.... #####",
    '0': ".###. #...# #..## #.#.# ##..# #...# .###.",
    '1': "..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.",
    '2': ".###. #...# ....# ...#. ..#.. .#... #####",
    '3': "####. ....# ....# .###. ....# ....# ####.",
    '4': "...#. ..##. .#.#. #..#. ##### ...#. ...#.",
    '5': "##### #.... ####. ....# ....# #...# .###.",
    '6': "..##. .#... #.... ####. #...# #...# .###.",
    '7': "##### ....# ...#. ..#.. .#... .#... .#...",
    '8': ".###. #...# #...# .###. #...# #...# .###.",
    '9': ".###. #...# #...# .#### ....# ...#. .##..",
    '.': "..... ..... ..... ..... ..... .##.. .##..",
    '!': "..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#..",
    ':': "..... .##.. .##.. ..... .##.. .##.. .....",
    '-': "..... ..... ..... ##### ..... ..... .....",
    '?': ".###. #...# ....# ...#. ..#.. ..... ..#..",
    '+': "..... ..#.. ..#.. ##### ..#.. ..#.. .....",
    '/': "....# ....# ...#. ..#.. .#... #.... #....",
    '*': "..... ..#.. #.#.# .###. #.#.# ..#.. .....",
    '>': "#.... .#... ..#.. ...#. ..#.. .#... #....",
    '<': "....# ...#. ..#.. .#... ..#.. ...#. ....#",
    "'": "..#.. ..#.. .#... ..... ..... ..... .....",
    ',': "..... ..... ..... ..... .##.. ..#.. .#...",
    '(': "...#. ..#.. .#... .#... .#... ..#.. ...#.",
    ')': ".#... ..#.. ...#. ...#. ...#. ..#.. .#...",
    '·': "..... ..... .##.. .##.. ..... ..... .....",
    '%': "##... ##..# ...#. ..#.. .#... #..## ...##",
    '=': "..... ..... ##### ..... ##### ..... .....",
    '_': "..... ..... ..... ..... ..... ..... #####",
    '#': ".#.#. .#.#. ##### .#.#. ##### .#.#. .#.#.",
    '&': ".##.. #..#. #.#.. .#... #.#.# #..#. .##.#",
    ' ': "..... ..... ..... ..... ..... ..... .....",
}
FONT = {k: v.split() for k, v in _F.items()}


def f(v):
    """compact number formatting"""
    return ("%.2f" % v).rstrip("0").rstrip(".")


def tw(text, s):
    """pixel width of a string at scale s"""
    return (len(text) * 6 - 1) * s


def text_d(text, x, y, s):
    """path data for a string, merging horizontal pixel runs"""
    out, cx = [], x
    for ch in text.upper():
        g = FONT.get(ch, FONT["?"])
        for r, row in enumerate(g):
            c = 0
            while c < 5:
                if row[c] == "#":
                    c0 = c
                    while c < 5 and row[c] == "#":
                        c += 1
                    w = (c - c0) * s
                    out.append(f"M{f(cx + c0 * s)} {f(y + r * s)}h{f(w)}v{f(s)}h{f(-w)}z")
                else:
                    c += 1
        cx += 6 * s
    return "".join(out)


def ptext(text, x, y, s, fill, anchor="start", attrs=""):
    if anchor == "middle":
        x = x - tw(text, s) / 2
    elif anchor == "end":
        x = x - tw(text, s)
    return f'<path d="{text_d(text, x, y, s)}" fill="{fill}" {attrs}/>'


def sprite(rows, pal, x, y, s, classes=None):
    """render a sprite: one path per colour; classes maps colour-key → css class"""
    classes = classes or {}
    runs = {}
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            k = row[c]
            if k == ".":
                c += 1
                continue
            c0 = c
            while c < len(row) and row[c] == k:
                c += 1
            runs.setdefault(k, []).append((c0, r, c - c0))
    out = []
    for k, rr in runs.items():
        d = "".join(f"M{f(x + c0 * s)} {f(y + r * s)}h{f(n * s)}v{f(s)}h{f(-n * s)}z" for c0, r, n in rr)
        cls = f' class="{classes[k]}"' if k in classes else ""
        out.append(f'<path d="{d}" fill="{pal[k]}"{cls}/>')
    return "".join(out)


def svg_wrap(w, h, body, css, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{title}">'
            f'<title>{title}</title><style>{css}</style>{body}</svg>')


def kf(name, T, pts):
    """keyframes from (seconds, css[, timing]) tuples on a T-second loop"""
    rows = []
    for p in pts:
        t, css = p[0], p[1]
        timing = f"animation-timing-function:{p[2]};" if len(p) > 2 else ""
        rows.append(f"{f(t / T * 100)}%{{{css}{timing}}}")
    return f"@keyframes {name}{{{''.join(rows)}}}"


def write(name, svg):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(f"  ✓ {name:<18} {len(svg) / 1024:6.1f} KB")


# ─────────────────────────── SPRITES ───────────────────────────
CODER = [
    "....KCCCCCCK....",
    "..KCHHHHHHHHCK..",
    ".KCHHHHHHHHHHCK.",
    ".KHHHHHHHHHHHHK.",
    "KCCHSSSSSSSSHCCK",
    "KCCSSSSSSSSSSCCK",
    "KCCSSESSSSESSCCK",
    "KCCSSESSSSESSCCK",
    ".KKSBSSSSSSBSKK.",
    "..KSSSSMMSSSSK..",
    "...KKSSSSSSKK...",
    "..KPPKKSSKKPPK..",
    ".KPPPPPKKPPPPPK.",
    "KPPPPPWPPWPPPPPK",
    "KPPLLLLLLLLLLPPK",
    "KPPLLLLGGLLLLPPK",
    "KSSLLLLLLLLLLSSK",
    ".KKllllllllllKK.",
]
CODER_PAL = {"K": INK, "C": CYAN, "H": "#2b1446", "S": "#f2b98a", "E": INK,
             "B": "#ff8fa3", "M": "#b4533c", "P": MAG, "W": WHITE,
             "L": "#b8bdd6", "l": "#6b6f8f", "G": CYAN}

BUG = [
    "...K..........K...",
    "....K........K....",
    ".....K......K.....",
    "......KKKKKK......",
    ".....KYYKKYYK.....",
    ".....KKKKKKKK.....",
    "...KKRRRKKRRRKK...",
    "K.KRhRrRKKRrRRRK.K",
    ".KKRRRRRKKRRRRRKK.",
    "K.KRrRRRKKRRRrRK.K",
    ".KKRRRRRKKRRRRRKK.",
    "K.KRRRrRKKRrRRRK.K",
    "...KRRRRKKRRRRK...",
    "....KKRRKKRRKK....",
    "......KKKKKK......",
]
BUG_PAL = {"K": INK, "Y": YEL, "R": RED, "r": "#ff9eb1", "h": WHITE}

COIN = [
    "..KKKK..",
    ".KYYYYK.",
    "KYYWYYoK",
    "KYYWYYoK",
    "KYYWYYoK",
    "KYYWYYoK",
    ".KooooK.",
    "..KKKK..",
]
COIN_PAL = {"K": INK, "Y": YEL, "W": WHITE, "o": ORANGE}

for spr in (CODER, BUG, COIN):
    assert len({len(r) for r in spr}) == 1, "sprite rows must be equal width"

COMMON_CSS = (".blink{animation:blink 1s steps(1) infinite}"
              "@keyframes blink{50%{opacity:0}}"
              ".eyes{transform-box:fill-box;transform-origin:center;animation:eyes 4s infinite}"
              "@keyframes eyes{0%,92%,100%{transform:none}94%{transform:scaleY(.15)}}"
              ".glow{animation:glow 1.6s ease-in-out infinite}"
              "@keyframes glow{50%{fill:#ffffff}}"
              ".bob{animation:bob 1s steps(1) infinite}"
              "@keyframes bob{50%{transform:translateY(-4px)}}")


def scanlines(w, h, rx):
    return (f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#scan)" pointer-events="none"/>'
            f'<rect class="roll" x="0" y="-90" width="{w}" height="90" fill="url(#rollg)"/>')


SCAN_DEFS = ('<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
             '<rect width="4" height="2" fill="#000" opacity=".22"/></pattern>'
             '<linearGradient id="rollg" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#fff" stop-opacity="0"/>'
             '<stop offset=".5" stop-color="#fff" stop-opacity=".06"/>'
             '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')


def roll_css(h, dur=7):
    return f".roll{{animation:roll {dur}s linear infinite}}@keyframes roll{{to{{transform:translateY({h + 180}px)}}}}"


def frame(w, h, rx=18):
    return (f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="{rx}" fill="none" stroke="{MAG}" stroke-width="4"/>'
            f'<rect x="10" y="10" width="{w - 20}" height="{h - 20}" rx="{rx - 8}" fill="none" stroke="{CYAN}" '
            f'stroke-width="1.5" opacity=".45"/>')


# ─────────────────────────── 1 · TITLE SCREEN ───────────────────────────
def build_title():
    W, H, HZ = 960, 440, 312
    rnd = random.Random(7)
    css = [COMMON_CSS, roll_css(H)]
    b = []
    defs = [SCAN_DEFS,
            f'<clipPath id="fr"><rect width="{W}" height="{H}" rx="18"/></clipPath>',
            f'<clipPath id="floor"><rect y="{HZ}" width="{W}" height="{H - HZ}"/></clipPath>',
            f'<clipPath id="sky"><rect width="{W}" height="{HZ}"/></clipPath>',
            '<linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{BG}"/><stop offset=".55" stop-color="#2a0845"/>'
            f'<stop offset=".85" stop-color="#6b1a6b"/><stop offset="1" stop-color="{MAG}"/></linearGradient>',
            '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#2a0845"/><stop offset="1" stop-color="{BG}"/></linearGradient>',
            '<linearGradient id="sung" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{YEL}"/><stop offset=".55" stop-color="{ORANGE}"/>'
            f'<stop offset="1" stop-color="{MAG}"/></linearGradient>',
            '<linearGradient id="tg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#fffbe0"/><stop offset=".42" stop-color="{YEL}"/>'
            f'<stop offset=".5" stop-color="{ORANGE}"/><stop offset="1" stop-color="{MAG}"/></linearGradient>',
            '<radialGradient id="vig" cx=".5" cy=".5" r=".75">'
            '<stop offset=".6" stop-color="#000" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>',
            '<filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>',
            '<filter id="soft"><feGaussianBlur stdDeviation="3"/></filter>']

    # sun stripes mask
    stripes = "".join(f'<rect x="0" y="{y}" width="{W}" height="{hh}" fill="#000"/>'
                      for y, hh in [(236, 3), (252, 5), (268, 7), (283, 9), (298, 11)])
    defs.append(f'<mask id="sunm"><rect width="{W}" height="{H}" fill="#fff"/>{stripes}</mask>')

    # title glyphs (defined once, reused via <use>)
    TS = 12
    tx = (W - tw(NAME, TS)) / 2
    ty = 80
    defs.append(f'<path id="tt" d="{text_d(NAME, tx, ty, TS)}"/>')
    defs.append(f'<clipPath id="band"><rect x="0" y="{ty + 3 * TS}" width="{W}" height="{TS * 1.5}"/></clipPath>')
    defs.append(f'<clipPath id="band2"><rect x="0" y="{ty + 5.5 * TS}" width="{W}" height="{TS}"/></clipPath>')

    b.append(f'<g clip-path="url(#fr)">')
    b.append(f'<rect width="{W}" height="{HZ}" fill="url(#skyg)"/>')

    # stars
    css.append(".tw{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}")
    for _ in range(70):
        x, y = rnd.randint(16, W - 16), rnd.randint(16, HZ - 70)
        s = rnd.choice([2, 2, 2, 3, 4])
        col = rnd.choice([WHITE, WHITE, WHITE, CYAN, MAG, YEL])
        b.append(f'<rect class="tw" x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" '
                 f'style="animation-duration:{rnd.uniform(1.6, 4.5):.2f}s;animation-delay:-{rnd.uniform(0, 4):.2f}s"/>')
    # shooting star
    css.append(".shoot{animation:shoot 9s linear infinite;opacity:0}"
               "@keyframes shoot{0%,70%{opacity:0;transform:translate(0,0)}71%{opacity:1}"
               "79%{opacity:0;transform:translate(-260px,110px)}100%{opacity:0}}")
    b.append(f'<g class="shoot"><path d="M820 40 l60 -24" stroke="{WHITE}" stroke-width="2" '
             f'stroke-linecap="round" opacity=".9" shape-rendering="auto"/>'
             f'<rect x="818" y="38" width="5" height="5" fill="{WHITE}"/></g>')

    # sun
    css.append(".sunglow{animation:sunglow 3s ease-in-out infinite}@keyframes sunglow{50%{opacity:.45}}")
    b.append(f'<g clip-path="url(#sky)">'
             f'<circle class="sunglow" cx="480" cy="{HZ}" r="128" fill="{MAG}" opacity=".8" filter="url(#blur)"/>'
             f'<circle cx="480" cy="{HZ}" r="108" fill="url(#sung)" mask="url(#sunm)" shape-rendering="auto"/></g>')

    # mountains
    left = [(0, HZ), (0, 262), (55, 240), (110, 268), (170, 226), (235, 280), (300, 258), (370, HZ)]
    far = [(330, HZ), (395, 286), (430, 296), (470, HZ)]
    right = [(W - x, y) for x, y in left]
    for pts, fill, stroke in [(left, "#12032a", MAG), (right, "#12032a", MAG)]:
        p = " ".join(f"{x},{y}" for x, y in pts)
        b.append(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="2" '
                 f'stroke-linejoin="miter" shape-rendering="auto"/>')
    pfar = " ".join(f"{x},{y}" for x, y in far)
    b.append(f'<polygon points="{pfar}" fill="#1f0640" stroke="{PUR}" stroke-width="1.5" shape-rendering="auto"/>')

    # floor
    b.append(f'<rect y="{HZ}" width="{W}" height="{H - HZ}" fill="url(#floorg)"/>')
    b.append(f'<g clip-path="url(#floor)" stroke="{MAG}" stroke-width="2" shape-rendering="auto">')
    for i in range(-12, 13):
        b.append(f'<line x1="{480 + i * 16}" y1="{HZ}" x2="{480 + i * 118}" y2="{H}" opacity=".75"/>')
    css.append(f".hl{{animation:hl 2.4s cubic-bezier(.55,0,1,.6) infinite}}"
               f"@keyframes hl{{from{{transform:translateY(0);opacity:.1}}to{{transform:translateY({H - HZ}px);opacity:1}}}}")
    for i in range(8):
        b.append(f'<line class="hl" x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" style="animation-delay:-{i * 0.3:.2f}s"/>')
    b.append('</g>')
    b.append(f'<rect y="{HZ - 2}" width="{W}" height="4" fill="{MAG}"/>'
             f'<rect y="{HZ - 4}" width="{W}" height="8" fill="{MAG}" opacity=".5" filter="url(#soft)"/>')

    # HUD
    b.append(ptext("1UP", 44, 24, 3, MAG, attrs='class="blink"'))
    b.append(ptext(HANDLE, 44, 50, 3, WHITE))
    b.append(ptext("HI-SCORE", 480, 24, 3, MAG, "middle"))
    b.append(ptext("9999999", 480, 50, 3, WHITE, "middle"))
    b.append(ptext("CREDIT", 916, 24, 3, MAG, "end"))
    b.append(ptext("99", 916, 50, 3, WHITE, "end"))

    # title: outline + glow + glitch layers + main + slices
    css.append(
        ".tglow{animation:tglow 2.2s ease-in-out infinite}@keyframes tglow{50%{opacity:.35}}"
        ".gc{animation:gc 5s steps(1) infinite}.gm{animation:gm 5s steps(1) infinite}"
        "@keyframes gc{0%{transform:translate(-4px,0)}86%{transform:translate(-16px,-4px)}"
        "88%{transform:translate(10px,3px)}90%{transform:translate(-7px,0)}93%{transform:translate(-4px,0)}}"
        "@keyframes gm{0%{transform:translate(4px,0)}86%{transform:translate(14px,4px)}"
        "88%{transform:translate(-11px,-2px)}90%{transform:translate(6px,0)}93%{transform:translate(4px,0)}}"
        ".sl{animation:sl 5s steps(1) infinite;opacity:0}"
        "@keyframes sl{0%{opacity:0;transform:none}86%{opacity:1;transform:translateX(26px)}"
        "88%{opacity:1;transform:translateX(-18px)}91%{opacity:0;transform:none}}"
        ".sl2{animation:sl2 5s steps(1) infinite;opacity:0}"
        "@keyframes sl2{0%{opacity:0;transform:none}87%{opacity:1;transform:translateX(-30px)}"
        "90%{opacity:1;transform:translateX(12px)}92%{opacity:0;transform:none}}")
    b.append(f'<use href="#tt" fill="{MAG}" class="tglow" filter="url(#blur)"/>')
    for dx, dy in [(-5, 0), (5, 0), (0, -5), (0, 5), (5, 5), (-5, 5), (5, -5), (-5, -5), (8, 8)]:
        b.append(f'<use href="#tt" x="{dx}" y="{dy}" fill="{INK}"/>')
    b.append(f'<use href="#tt" class="gc" fill="{CYAN}" opacity=".9"/>')
    b.append(f'<use href="#tt" class="gm" fill="{MAG}" opacity=".9"/>')
    b.append(f'<use href="#tt" fill="url(#tg)"/>')
    b.append(f'<g clip-path="url(#band)"><use href="#tt" class="sl" fill="{CYAN}"/></g>')
    b.append(f'<g clip-path="url(#band2)"><use href="#tt" class="sl2" fill="{WHITE}"/></g>')

    # subtitle
    sy = 188
    b.append(ptext(MOTTO, 484, sy + 4, 4, INK, "middle"))
    b.append(ptext(MOTTO, 480, sy, 4, CYAN, "middle"))

    # press start + copyright
    ps = "PRESS START"
    css.append(".ps{animation:ps 1.1s steps(1) infinite}@keyframes ps{60%{opacity:0}}")
    psx = 480 - tw(ps, 4) / 2
    b.append(f'<g class="ps">'
             f'<rect x="{psx - 56}" y="366" width="{tw(ps, 4) + 92}" height="44" fill="{INK}" opacity=".75"/>'
             f'{ptext(ps, 480, 374, 4, YEL, "middle")}'
             f'<polygon points="{psx - 36},374 {psx - 36},402 {psx - 18},388" fill="{YEL}"/></g>')
    b.append(ptext(f"(C) 2026 {HANDLE} · ALL BUGS RESERVED", 480, 420, 2, DIM, "middle"))

    # crt
    b.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    b.append(scanlines(W, H, 18))
    b.append('</g>')
    b.append(frame(W, H))
    css.append("svg{animation:flick 6s steps(1) infinite}@keyframes flick{0%{opacity:1}97%{opacity:.82}98%{opacity:1}}")
    write("title.svg", svg_wrap(W, H, f"<defs>{''.join(defs)}</defs>{''.join(b)}", "".join(css),
                                f"{NAME} — {MOTTO}. Press start."))


# ─────────────────────────── 2 · PLAYER SELECT ───────────────────────────
def build_player():
    W, H = 960, 448
    css = [COMMON_CSS, roll_css(H, 8)]
    defs = [SCAN_DEFS,
            f'<clipPath id="fr"><rect width="{W}" height="{H}" rx="18"/></clipPath>',
            '<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<rect x="11" y="11" width="2" height="2" fill="{SLOT}"/></pattern>',
            '<linearGradient id="cardg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#2a0845"/><stop offset="1" stop-color="{BG}"/></linearGradient>']
    b = [f'<g clip-path="url(#fr)">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>']

    # header bar
    b.append(f'<rect width="{W}" height="64" fill="{DEEP}"/><rect y="62" width="{W}" height="3" fill="{MAG}"/>')
    hdr = "PLAYER SELECT"
    b.append(ptext(hdr, 480, 22, 4, YEL, "middle"))
    hx = tw(hdr, 4) / 2
    css.append(".nl{animation:nl .8s steps(1) infinite}.nr{animation:nr .8s steps(1) infinite}"
               "@keyframes nl{50%{transform:translateX(-6px)}}@keyframes nr{50%{transform:translateX(6px)}}")
    b.append(ptext("<", 480 - hx - 50, 22, 4, MAG, attrs='class="nl"'))
    b.append(ptext(">", 480 + hx + 26, 22, 4, MAG, attrs='class="nr"'))

    # character card
    cx, cy, cw, ch = 40, 88, 270, 332
    b.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="url(#cardg)" stroke="{CYAN}" stroke-width="3"/>')
    L = 22
    corners = ""
    for (x, y, sx, sy) in [(cx - 8, cy - 8, 1, 1), (cx + cw + 8, cy - 8, -1, 1),
                           (cx - 8, cy + ch + 8, 1, -1), (cx + cw + 8, cy + ch + 8, -1, -1)]:
        corners += f'<path d="M{x} {y + sy * L}V{y}H{x + sx * L}" fill="none" stroke="{YEL}" stroke-width="5"/>'
    b.append(f'<g class="blink">{corners}</g>')
    b.append(ptext("P1", cx + 14, cy + 14, 3, MAG))
    b.append(f'<ellipse cx="{cx + cw / 2}" cy="{cy + 262}" rx="74" ry="9" fill="#000" opacity=".55" shape-rendering="auto"/>')
    S = 12
    sx0 = cx + cw / 2 - 8 * S
    b.append(f'<g class="bob">{sprite(CODER, CODER_PAL, sx0, cy + 42, S, {"E": "eyes", "G": "glow"})}</g>')
    b.append(ptext("READY!", cx + cw / 2, cy + 290, 3, GREEN, "middle", 'class="blink"'))

    # info panel
    X = 352
    b.append(ptext("NAME", X, 90, 2, DIM))
    b.append(ptext(NAME, X + 4, 112, 6, INK))
    b.append(ptext(NAME, X, 108, 6, YEL))
    b.append(ptext("STATUS", 724, 90, 2, DIM))
    b.append(ptext(STATUS, 724, 112, 3, GREEN))
    b.append(f'<rect class="blink" x="{724 + tw(STATUS, 3) + 6}" y="112" width="12" height="21" fill="{GREEN}"/>')
    b.append(ptext("CLASS", X, 170, 2, DIM))
    b.append(ptext(CLASS, X, 188, 3, CYAN))
    b.append(ptext("GUILD", 724, 170, 2, DIM))
    b.append(ptext(GUILD, 724, 188, 3, MAG))
    b.append(ptext("STATS", X, 230, 2, DIM))
    b.append(f'<rect x="{X + 70}" y="236" width="{916 - X - 70}" height="2" fill="{SLOT}"/>')

    css.append(".seg{transform-box:fill-box;transform-origin:center bottom;animation:pop .28s both}"
               "@keyframes pop{from{opacity:0;transform:scaleY(.15)}to{opacity:1;transform:none}}"
               ".tip{animation:tip .6s steps(1) infinite}@keyframes tip{50%{opacity:.25}}")
    grad = [CYAN, "#4fb8ff", PUR, "#c13cf0", MAG, "#ff5a9e", ORANGE, YEL]

    def lerp_col(t):
        i = min(int(t * (len(grad) - 1)), len(grad) - 2)
        return grad[i + (1 if (t * (len(grad) - 1) - i) > .5 else 0)]

    y = 250
    for row, (label, val) in enumerate(STATS):
        b.append(ptext(label, X, y, 3, WHITE))
        n = max(1, round(val / 5))
        for i in range(20):
            x = 506 + i * 18
            b.append(f'<rect x="{x}" y="{y + 2}" width="14" height="17" fill="{SLOT}"/>')
        for i in range(n):
            x = 506 + i * 18
            delay = 0.35 + row * 0.22 + i * 0.035
            cls = "seg tip" if i == n - 1 else "seg"
            style = f"animation-delay:{delay:.2f}s" if i < n - 1 else f"animation:pop .28s {delay:.2f}s both,tip .6s {delay + .3:.2f}s steps(1) infinite"
            b.append(f'<rect class="{cls}" x="{x}" y="{y + 2}" width="14" height="17" fill="{lerp_col(i / 19)}" style="{style}"/>')
        b.append(ptext(str(val), 916, y, 3, YEL, "end"))
        y += 26
    b.append(ptext(SPECIAL, X, y + 8, 2, MAG, attrs='class="blink"'))

    b.append(scanlines(W, H, 18))
    b.append('</g>')
    b.append(frame(W, H))
    write("player.svg", svg_wrap(W, H, f"<defs>{''.join(defs)}</defs>{''.join(b)}", "".join(css),
                                 f"Player select: {NAME}, class {CLASS}, guild {GUILD}"))


# ─────────────────────────── 3 · BOSS FIGHT ───────────────────────────
def build_battle():
    W, H, T = 960, 456, 16.0
    rnd = random.Random(3)
    css = [COMMON_CSS, roll_css(H, 9)]
    defs = [SCAN_DEFS,
            f'<clipPath id="fr"><rect width="{W}" height="{H}" rx="18"/></clipPath>',
            '<linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#3a0d5c"/></linearGradient>',
            '<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/>'
            '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>']
    b = [f'<g clip-path="url(#fr)">', f'<rect width="{W}" height="{H}" fill="url(#bsky)"/>']

    # skyline with blinking windows
    css.append(".win{animation:win 2s steps(1) infinite}@keyframes win{50%{opacity:.15}}")
    x = 0
    while x < W:
        bw, bh = rnd.randint(36, 80), rnd.randint(50, 170)
        top = 262 - bh
        b.append(f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" fill="#26094d"/>'
                 f'<rect x="{x}" y="{top}" width="{bw}" height="3" fill="{PUR}" opacity=".8"/>')
        for wy in range(top + 10, 252, 14):
            for wx in range(x + 7, x + bw - 8, 12):
                if rnd.random() < .28:
                    cls = ' class="win"' if rnd.random() < .3 else ""
                    st = f' style="animation-delay:-{rnd.uniform(0, 2):.2f}s;animation-duration:{rnd.uniform(1.5, 4):.1f}s"' if cls else ""
                    b.append(f'<rect{cls} x="{wx}" y="{wy}" width="5" height="6" '
                             f'fill="{rnd.choice([YEL, CYAN, MAG])}" opacity=".7"{st}/>')
        x += bw + rnd.randint(2, 10)
    b.append(f'<rect y="262" width="{W}" height="{H - 262}" fill="#14042b"/>')
    for i, yy in enumerate([270, 282, 298, 320]):
        b.append(f'<rect y="{yy}" width="{W}" height="2" fill="{PUR}" opacity="{.5 - i * .1:.2f}"/>')

    # platforms
    b.append(f'<ellipse cx="712" cy="200" rx="150" ry="24" fill="{SLOT}" stroke="{MAG}" stroke-width="3" shape-rendering="auto"/>')
    b.append(f'<ellipse cx="236" cy="336" rx="170" ry="28" fill="{SLOT}" stroke="{CYAN}" stroke-width="3" shape-rendering="auto"/>')

    def p(t):  # seconds → % string
        return f(t / T * 100) + "%"

    # enemy: enter → shake → faint (nested groups so transforms don't fight)
    css.append(kf("enter", T, [(0, "transform:translateX(320px);opacity:0"),
                               (0.7, "transform:none;opacity:1"),
                               (T, "transform:none;opacity:1")]))
    css.append(kf("shake", T, [(0, "transform:none"), (4.3, "transform:none"),
                               (4.38, "transform:translateX(-10px)"), (4.46, "transform:translateX(10px)"),
                               (4.54, "transform:translateX(-6px)"), (4.62, "transform:none"),
                               (8.55, "transform:none"), (8.63, "transform:translateX(-14px)"),
                               (8.71, "transform:translateX(14px)"), (8.79, "transform:translateX(-12px)"),
                               (8.87, "transform:translateX(12px)"), (8.95, "transform:translateX(-6px)"),
                               (9.05, "transform:none"), (T, "transform:none")]))
    css.append(kf("faint", T, [(0, "transform:none;opacity:1"), (12.0, "transform:none;opacity:1"),
                               (12.15, "opacity:0"), (12.3, "opacity:1"), (12.45, "opacity:0"),
                               (12.6, "opacity:1;transform:translateY(10px)"),
                               (13.0, "transform:translateY(46px);opacity:0"),
                               (T - 0.01, "transform:translateY(46px);opacity:0"),
                               (T, "transform:none;opacity:0")]))
    css.append(".enter{animation:enter 16s infinite}.shake{animation:shake 16s infinite}"
               ".faint{animation:faint 16s steps(1) infinite}"
               f".faint{{animation-timing-function:linear}}"
               ".ebob{animation:ebob .7s steps(1) infinite}@keyframes ebob{50%{transform:translateY(-5px)}}")
    BS = 9
    ex = 712 - 9 * BS
    b.append(f'<g class="enter"><g class="shake"><g class="faint"><g class="ebob">'
             f'{sprite(BUG, BUG_PAL, ex, 200 - 15 * BS + 8, BS, {"Y": "glow"})}</g></g></g></g>')

    # player + victory hop
    css.append(kf("hop", T, [(0, "transform:none"), (13.6, "transform:none"),
                             (13.8, "transform:translateY(-26px)"), (14.0, "transform:none"),
                             (14.2, "transform:translateY(-26px)"), (14.4, "transform:none"), (T, "transform:none")]))
    css.append(".hop{animation:hop 16s infinite}")
    PS = 8
    b.append(f'<g class="hop"><g class="bob">'
             f'{sprite(CODER, CODER_PAL, 236 - 8 * PS, 336 - 18 * PS + 2, PS, {"E": "eyes", "G": "glow"})}</g></g>')

    # projectile (console.log) 3.7 → 4.3
    css.append(kf("proj", T, [(0, "opacity:0;transform:none"), (3.7, "opacity:1;transform:none"),
                              (4.3, "opacity:1;transform:translate(412px,-148px)"),
                              (4.31, "opacity:0;transform:translate(412px,-148px)"), (T, "opacity:0")]))
    css.append(".proj{animation:proj 16s linear infinite;opacity:0}")
    b.append(f'<g class="proj" filter="url(#gl)"><rect x="284" y="262" width="16" height="16" fill="{CYAN}"/>'
             f'<rect x="268" y="266" width="10" height="8" fill="{CYAN}" opacity=".6"/>'
             f'<rect x="256" y="268" width="6" height="4" fill="{CYAN}" opacity=".35"/></g>')

    # debugger beam 8.0 → 8.55
    css.append(kf("beam", T, [(0, "opacity:0"), (8.0, "opacity:0"), (8.05, "opacity:1"), (8.15, "opacity:.4"),
                              (8.25, "opacity:1"), (8.35, "opacity:.5"), (8.45, "opacity:1"), (8.55, "opacity:0"),
                              (T, "opacity:0")]))
    css.append(".beam{animation:beam 16s steps(1) infinite;opacity:0}")
    b.append(f'<g class="beam" filter="url(#gl)" shape-rendering="auto">'
             f'<polygon points="300,250 300,282 700,150 700,122" fill="{YEL}"/>'
             f'<polygon points="300,260 300,272 700,140 700,132" fill="{WHITE}"/></g>')

    # hit sparks
    css.append(kf("spark", T, [(0, "opacity:0;transform:scale(.4)"), (4.3, "opacity:0;transform:scale(.4)"),
                               (4.35, "opacity:1;transform:scale(1.2)"), (4.7, "opacity:0;transform:scale(1.6)"),
                               (8.5, "opacity:0;transform:scale(.4)"), (8.55, "opacity:1;transform:scale(1.4)"),
                               (9.1, "opacity:0;transform:scale(2.2)"), (T, "opacity:0")]))
    css.append(".spark{transform-box:fill-box;transform-origin:center;animation:spark 16s infinite;opacity:0}")
    for (sx, sy, c) in [(664, 100, YEL), (748, 84, WHITE), (724, 150, CYAN), (644, 152, MAG)]:
        b.append(ptext("*", sx, sy, 4, c, attrs='class="spark"'))

    # screen flash
    css.append(kf("flash", T, [(0, "opacity:0"), (8.45, "opacity:0"), (8.5, "opacity:.85"),
                               (8.75, "opacity:0"), (T, "opacity:0")]))
    css.append(".flash{animation:flash 16s infinite;opacity:0}")

    # XP sparkles around player 13.4 → 15.6
    css.append(kf("xp", T, [(0, "opacity:0"), (13.4, "opacity:0"), (13.5, "opacity:1"),
                            (15.5, "opacity:1"), (15.6, "opacity:0"), (T, "opacity:0")]))
    css.append(".xp{animation:xp 16s infinite;opacity:0}")
    spk = "".join(ptext("*", x0, y0, 3, c, attrs='class="tw" style="animation-delay:-%.1fs;animation-duration:.6s"' % d)
                  for x0, y0, c, d in [(150, 196, YEL, 0), (306, 206, CYAN, .2), (130, 270, MAG, .4),
                                        (330, 280, YEL, .1), (236, 170, WHITE, .3)])
    css.append(".tw{animation:tw .6s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}")
    b.append(f'<g class="xp">{spk}</g>')

    # HP boxes
    def box(x, y, w, h):
        return (f'<rect x="{x + 6}" y="{y + 6}" width="{w}" height="{h}" fill="#000" opacity=".45"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{INK}" stroke="{WHITE}" stroke-width="3"/>'
                f'<rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 12}" fill="none" stroke="{PUR}" stroke-width="2"/>')

    css.append(".bar{transform-box:fill-box;transform-origin:left center}")
    css.append(kf("ehp", T, [(0, f"transform:scaleX(1);fill:{GREEN}"), (4.3, f"transform:scaleX(1);fill:{GREEN}"),
                             (4.7, f"transform:scaleX(.82);fill:{GREEN}"), (8.6, f"transform:scaleX(.82);fill:{GREEN}"),
                             (8.9, f"transform:scaleX(.45);fill:{YEL}"), (9.4, f"transform:scaleX(0);fill:{RED}"),
                             (15.5, f"transform:scaleX(0);fill:{RED}"), (15.9, f"transform:scaleX(1);fill:{GREEN}"),
                             (T, f"transform:scaleX(1);fill:{GREEN}")]))
    css.append(kf("mp", T, [(0, "transform:scaleX(1)"), (3.6, "transform:scaleX(1)"), (3.9, "transform:scaleX(.72)"),
                            (7.9, "transform:scaleX(.72)"), (8.2, "transform:scaleX(.3)"),
                            (15.5, "transform:scaleX(.3)"), (15.9, "transform:scaleX(1)"), (T, "transform:scaleX(1)")]))
    css.append(".ehp{animation:ehp 16s infinite}.mp{animation:mp 16s infinite}")

    # enemy box
    b.append(box(36, 30, 380, 104))
    b.append(ptext("BUG.EXE", 58, 50, 3, WHITE))
    b.append(ptext("LV99", 394, 50, 3, RED, "end"))
    b.append(ptext("HP", 58, 94, 2, YEL))
    b.append(f'<rect x="90" y="90" width="300" height="20" fill="{SLOT}" stroke="{WHITE}" stroke-width="2"/>')
    b.append(f'<rect class="bar ehp" x="93" y="93" width="294" height="14" fill="{GREEN}"/>')

    # player box
    b.append(box(540, 232, 384, 104))
    b.append(ptext(NAME, 562, 252, 3, WHITE))
    b.append(ptext("LV MAX", 902, 252, 3, CYAN, "end"))
    b.append(ptext("HP", 562, 284, 2, YEL))
    b.append(f'<rect x="640" y="280" width="262" height="16" fill="{SLOT}" stroke="{WHITE}" stroke-width="2"/>')
    b.append(f'<rect x="643" y="283" width="256" height="10" fill="{GREEN}"/>')
    b.append(ptext("COFFEE", 562, 308, 2, YEL))
    b.append(f'<rect x="640" y="304" width="262" height="16" fill="{SLOT}" stroke="{WHITE}" stroke-width="2"/>')
    b.append(f'<rect class="bar mp" x="643" y="307" width="256" height="10" fill="{ORANGE}"/>')

    # dialogue box with typewriter messages
    DX, DY, DW, DH = 20, 352, 920, 86
    b.append(f'<rect x="{DX}" y="{DY}" width="{DW}" height="{DH}" fill="{INK}" stroke="{WHITE}" stroke-width="4"/>')
    b.append(f'<rect x="{DX + 8}" y="{DY + 8}" width="{DW - 16}" height="{DH - 16}" fill="none" stroke="{CYAN}" stroke-width="2"/>')
    defs.append(f'<clipPath id="dlg"><rect x="{DX + 12}" y="{DY + 12}" width="{DW - 24}" height="{DH - 24}"/></clipPath>')
    windows = [(0.7, 2.6), (2.6, 5.0), (5.0, 7.0), (7.0, 9.6), (9.6, 11.4), (11.4, 13.4), (13.4, 15.6)]
    TXS, tx0, ty0 = 4, DX + 34, DY + 29
    b.append(f'<g clip-path="url(#dlg)">')
    for i, (msg, (t0, t1)) in enumerate(zip(BATTLE_LINES, windows)):
        n = len(msg)
        wpx = tw(msg, TXS) + 8
        td = min(0.05 * n + 0.2, (t1 - t0) * 0.6)
        col = YEL if i == len(BATTLE_LINES) - 1 else (MAG if "SUPER" in msg else WHITE)
        css.append(kf(f"m{i}", T, [(0, "opacity:0"), (t0 - 0.001, "opacity:0"), (t0, "opacity:1"),
                                   (t1 - 0.001, "opacity:1"), (t1, "opacity:0"), (T, "opacity:0")]))
        css.append(kf(f"c{i}", T, [(0, "transform:none"), (t0, "transform:none", f"steps({n},end)"),
                                   (t0 + td, f"transform:translateX({f(wpx)}px)"),
                                   (T, f"transform:translateX({f(wpx)}px)")]))
        css.append(f".m{i}{{animation:m{i} 16s infinite;opacity:0}}.c{i}{{animation:c{i} 16s infinite}}")
        b.append(f'<g class="m{i}">{ptext(msg, tx0, ty0, TXS, col)}'
                 f'<rect class="c{i}" x="{tx0 - 4}" y="{ty0 - 4}" width="{wpx + 4}" height="{7 * TXS + 8}" fill="{INK}"/></g>')
    b.append('</g>')
    css.append(".nxt{animation:nxt .7s steps(1) infinite}@keyframes nxt{50%{transform:translateY(5px)}}")
    b.append(f'<polygon class="nxt" points="{DX + DW - 52},{DY + 34} {DX + DW - 28},{DY + 34} {DX + DW - 40},{DY + 50}" fill="{YEL}"/>')

    b.append(f'<rect class="flash" width="{W}" height="{H}" fill="#fff"/>')
    b.append(scanlines(W, H, 18))
    b.append('</g>')
    b.append(frame(W, H))
    write("battle.svg", svg_wrap(W, H, f"<defs>{''.join(defs)}</defs>{''.join(b)}", "".join(css),
                                 f"Boss fight: {NAME} versus BUG.EXE. It's super effective."))


# ─────────────────────────── 4 · CONTINUE? ───────────────────────────
def build_gameover():
    W, H, T = 960, 260, 12
    rnd = random.Random(11)
    css = [COMMON_CSS, roll_css(H, 6)]
    defs = [SCAN_DEFS, f'<clipPath id="fr"><rect width="{W}" height="{H}" rx="18"/></clipPath>']
    b = [f'<g clip-path="url(#fr)">', f'<rect width="{W}" height="{H}" fill="{INK}"/>']
    css.append(".tw{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.1}}")
    for _ in range(40):
        b.append(f'<rect class="tw" x="{rnd.randint(20, W - 20)}" y="{rnd.randint(20, H - 20)}" width="2" height="2" '
                 f'fill="{rnd.choice([WHITE, CYAN, MAG])}" style="animation-delay:-{rnd.uniform(0, 3):.1f}s"/>')
    c = "CONTINUE?"
    b.append(ptext(c, 104, 50, 9, PUR))
    b.append(ptext(c, 98, 44, 9, MAG))
    # countdown 9..0 then GG
    for i in range(11):
        label = str(9 - i) if i < 10 else "GG"
        t0, t1 = i, (i + 1 if i < 10 else T)
        css.append(kf(f"d{i}", T, [(0, "opacity:0"), (t0, "opacity:1"), (t1 - 0.001, "opacity:1"),
                                   (t1, "opacity:0"), (T, "opacity:0")]))
        css.append(f".d{i}{{animation:d{i} {T}s steps(1) infinite;opacity:0}}")
        col = YEL if i < 10 else GREEN
        b.append(f'<g class="d{i}">{ptext(label, 798, 32, 13, PUR, "middle")}{ptext(label, 792, 26, 13, col, "middle")}</g>')
    b.append(ptext("THANKS FOR PLAYING!", 480, 150, 4, CYAN, "middle"))
    b.append(ptext("DROP A * TO SAVE YOUR PROGRESS", 480, 200, 3, YEL, "middle", 'class="blink"'))
    b.append(scanlines(W, H, 18))
    b.append('</g>')
    b.append(frame(W, H))
    write("continue.svg", svg_wrap(W, H, f"<defs>{''.join(defs)}</defs>{''.join(b)}", "".join(css),
                                   "Continue? Thanks for playing! Drop a star to save your progress."))


# ─────────────────────────── 5 · STAGE BANNERS ───────────────────────────
def build_stage(n, title):
    W, H = 960, 84
    css = [COMMON_CSS,
           ".coin{transform-box:fill-box;transform-origin:center;animation:spin 1.2s steps(6) infinite}"
           "@keyframes spin{50%{transform:scaleX(.1)}}",
           ".ch{animation:ch 1.2s steps(1) infinite}@keyframes ch{0%{fill:#2a1446}10%{fill:#ffe600}30%{fill:#2a1446}}"]
    b = [f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="12" fill="{BG}" stroke="{PUR}" stroke-width="3"/>',
         f'<rect x="2" y="{H - 8}" width="{W - 4}" height="4" fill="{MAG}"/>',
         f'<g class="coin">{sprite(COIN, COIN_PAL, 26, 22, 5)}</g>',
         ptext(f"WORLD {n}-1", 92, 20, 2, MAG),
         f'{ptext(title, 96, 44, 4, INK)}{ptext(title, 92, 40, 4, YEL)}']
    for i in range(12):
        x = 600 + i * 23
        b.append(f'<rect class="ch" x="{x}" y="34" width="12" height="12" fill="{SLOT}" style="animation-delay:{i * .1:.1f}s"/>')
    b.append(ptext(f"{n:02d}", 940, 30, 3, CYAN, "end"))
    write(f"stage-{n}.svg", svg_wrap(W, H, "".join(b), "".join(css), f"Stage {n}: {title}"))


if __name__ == "__main__":
    print("PRIYANSHU.EXE — building assets")
    build_title()
    build_player()
    build_battle()
    build_gameover()
    for i, s in enumerate(STAGES, 1):
        build_stage(i, s)
    print("done. GG.")
