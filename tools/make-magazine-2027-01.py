#!/usr/bin/env python3
"""Build el-magazine-2027-01.pdf — The Language of Growth (January 2027), Issue No. 5.

Same newsstand system as No. 4 (The Language of Home): full-bleed illustrated openers,
cover lines, contents spread, bylines and standfirsts, raised initials, pull quotes,
multi-column body text and section tabs. Text shared with the interactive edition lives
in tools/mag_2027_01_text.py. The ELPA21 insert (tools/make-elpa21-insert-2027-01.py)
is bound in after the back cover.

Run from the repo root:  python3 tools/make-elpa21-insert-2027-01.py && python3 tools/make-magazine-2027-01.py
All art is drawn in code (no stock photos), so the issue is fully original.
"""
import math, random, os, tempfile
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, Color, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import Paragraph, Frame, Spacer, Table, TableStyle, KeepTogether
from fontTools.ttLib import TTFont as FTFont
from fontTools.varLib import instancer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mag_2027_01_text import *
OUT = os.path.join(ROOT, "el-magazine-2027-01.pdf")
W, H = letter

# ---------- fonts ----------
FD = tempfile.mkdtemp(prefix="mag01fonts")
def inst(src, name, **loc):
    f = FTFont(src); f.flavor = None
    axes = {a.axisTag: a.defaultValue for a in f["fvar"].axes}; axes.update(loc)
    p = os.path.join(FD, name + ".ttf")
    g = instancer.instantiateVariableFont(f, axes)
    for rec in g["name"].names:          # ReportLab keys embedded fonts by name: give every instance its own
        if rec.nameID in (1, 3, 4, 6, 16): rec.string = "ELM" + name
    g.save(p); return p
FR = os.path.join(ROOT, "tools/fonts/Fraunces.ttf"); IN = os.path.join(ROOT, "tools/fonts/Inter.ttf")
FRI = os.path.join(ROOT, "fonts/fraunces-italic.woff2")
pdfmetrics.registerFont(TTFont("Fr-X", inst(FR, "FrX", wght=800, opsz=144, SOFT=0, WONK=1)))
pdfmetrics.registerFont(TTFont("Fr-B", inst(FR, "FrB", wght=700, opsz=72, SOFT=0, WONK=1)))
pdfmetrics.registerFont(TTFont("Fr-S", inst(FR, "FrS", wght=600, opsz=36, SOFT=0, WONK=0)))
pdfmetrics.registerFont(TTFont("Fr-R", inst(FR, "FrR", wght=400, opsz=14, SOFT=0, WONK=0)))
pdfmetrics.registerFont(TTFont("Fr-I", inst(FRI, "FrI", wght=500, opsz=36)))
pdfmetrics.registerFont(TTFont("Fr-IX", inst(FRI, "FrIX", wght=700, opsz=144)))
pdfmetrics.registerFont(TTFont("In-R", inst(IN, "InR", wght=400)))
pdfmetrics.registerFont(TTFont("In-M", inst(IN, "InM", wght=500)))
pdfmetrics.registerFont(TTFont("In-S", inst(IN, "InS", wght=600)))
pdfmetrics.registerFont(TTFont("In-B", inst(IN, "InB", wght=700)))
pdfmetrics.registerFont(TTFont("In-X", inst(IN, "InX", wght=800)))
pdfmetrics.registerFontFamily("In-R", normal="In-R", bold="In-B", italic="Fr-I", boldItalic="In-B")
pdfmetrics.registerFontFamily("Fr-R", normal="Fr-R", bold="Fr-B", italic="Fr-I", boldItalic="Fr-B")

# ---------- palette ----------
NAVY = HexColor("#1E2761"); NAVYDK = HexColor("#141A44"); NIGHT = HexColor("#0B0F2C"); GOLD = HexColor("#C9A227"); GOLDLT = HexColor("#EBD9A0")
GOLDINK = HexColor("#7A5F0E"); MIST = HexColor("#F4F5FA"); INK = HexColor("#1F2330"); MUTED = HexColor("#5D6480")
RULE = HexColor("#DCDEE9"); RUST = HexColor("#B35A3C"); PINE = HexColor("#3E5F57")
SLATE = HexColor("#1F2F3F"); EMBER = HexColor("#E8A24A"); CREAM = HexColor("#FBF7EC"); PLUM = HexColor("#4A2E5C"); SKY2 = HexColor("#2E3F86")

M = 44; CW = W - 2 * M; GUT = 14
C3 = (CW - 2 * GUT) / 3; C2 = (CW - GUT) / 2

# ---------- styles ----------
def S(name, font, size, lead, color=INK, **kw):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=lead, textColor=color, **kw)
body = S("body", "In-R", 9.3, 12.9, INK, spaceAfter=5)
bodyS = S("bodyS", "In-R", 8.7, 11.8, MUTED, spaceAfter=4)
small = S("small", "In-R", 7.8, 10.4, MUTED)
h2 = S("h2", "In-X", 8.2, 11, NAVY, spaceBefore=6, spaceAfter=3, keepWithNext=1)
h2r = S("h2r", "In-X", 8.2, 11, RUST, spaceBefore=6, spaceAfter=3, keepWithNext=1)
h2p = S("h2p", "In-X", 8.2, 11, PINE, spaceBefore=6, spaceAfter=3, keepWithNext=1)
num = S("num", "In-R", 9.3, 12.9, INK, leftIndent=13, firstLineIndent=-13, spaceAfter=2)
bul = S("bul", "In-R", 9.3, 12.9, INK, leftIndent=10, firstLineIndent=-10, spaceAfter=2)
wbody = S("wbody", "In-R", 9, 12.4, white, spaceAfter=4)
std = S("std", "Fr-R", 12.5, 17, INK)
wstd = S("wstd", "Fr-R", 12.5, 17, GOLDLT)
story = S("story", "In-R", 10, 14.2, INK, spaceAfter=5)

def P(t, st=body): return Paragraph(t, st)
def NL(items, st=num): return [Paragraph(f"<b>{i+1}.</b> {t}", st) for i, t in enumerate(items)]
def BL(items, st=bul): return [Paragraph("•&nbsp; " + t, st) for t in items]
def cap(t, st=body):
    """Raised initial, magazine style. Works on plain text or text starting with a <b>…</b> tag."""
    st2 = ParagraphStyle(st.name + "cap", parent=st, spaceAfter=st.spaceAfter + 9)
    if t.startswith("<b>"):
        end = t.index("</b>") + 4; rest = t[end:].replace("&nbsp;", " ").lstrip()
        return Paragraph(t[:end] + f'&nbsp; <font name="Fr-X" size="21" color="#B35A3C">{rest[0]}</font>{rest[1:]}', st2)
    return Paragraph(f'<font name="Fr-X" size="21" color="#B35A3C">{t[0]}</font>{t[1:]}', st2)

# ---------- drawing primitives ----------
PAGE_MIN = [H]; LAST_ENDS = []
def note(y):
    if 40 < y: PAGE_MIN[0] = min(PAGE_MIN[0], y)
def rect(c, x, y, w, h, fill, stroke=None, r=0, sw=.6):
    note(y); c.saveState(); c.setFillColor(fill)
    if stroke: c.setStrokeColor(stroke); c.setLineWidth(sw)
    if r: c.roundRect(x, y, w, h, r, fill=1, stroke=1 if stroke else 0)
    else: c.rect(x, y, w, h, fill=1, stroke=1 if stroke else 0)
    c.restoreState()
def text(c, x, y, s, font="In-R", size=9, color=INK, align="l", track=0):
    note(y); c.saveState()
    w = c.stringWidth(s, font, size) + track * max(len(s) - 1, 0)
    sx = x if align == "l" else (x - w if align == "r" else x - w / 2)
    t = c.beginText(sx, y); t.setFont(font, size); t.setFillColor(color)
    if track: t.setCharSpace(track)
    t.textOut(s); c.drawText(t); c.restoreState(); return w
def fade(c, x, y, w, h, rgb=(.04, .06, .17), a_bottom=.9, a_top=0.0, steps=90):
    """Vertical fade drawn as translucent strips (shadings ignore alpha)."""
    c.saveState()
    for i in range(steps):
        a = a_bottom + (a_top - a_bottom) * (i / (steps - 1))
        y0 = y + h * i / steps; y1 = y + h * (i + 1) / steps
        c.setFillColor(Color(*rgb, alpha=max(0, a))); c.rect(x, y0, w, y1 - y0, fill=1, stroke=0)
    c.restoreState()
def hline(c, x1, x2, y, col=RULE, w=.6):
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(w); c.line(x1, y, x2, y); c.restoreState()
def vline(c, x, y1, y2, col=RULE, w=.6):
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(w); c.line(x, y1, x, y2); c.restoreState()
def flatten(flow):
    out = []
    for it in flow:
        if isinstance(it, list): out.extend(it)
        else: out.append(it)
    return out
def place(f, flow, c):
    """Like Frame.addFromList, but a heading never ends a frame on its own."""
    while flow:
        it = flow[0]
        if isinstance(it, Paragraph) and getattr(it.style, "keepWithNext", 0) and len(flow) > 1:
            avail = f._y - f._y1p; _, h1 = it.wrap(f._aW, avail); nxt = flow[1]
            try: _, h2_ = nxt.wrap(f._aW, avail)
            except Exception: h2_ = 24
            if h1 + min(h2_, 28) + it.getSpaceBefore() > avail: return
        if f.add(it, c, trySplit=0):
            flow.pop(0); continue
        avail = f._y - f._y1p
        try: S = it.split(f._aW, avail) if avail > 14 else []
        except Exception: S = []
        if S and f.add(S[0], c, trySplit=0):
            flow[0:1] = S[1:]
        return
def col(c, x, y, w, h, flow, pad=0):
    f = Frame(x, y, w, h, leftPadding=pad, rightPadding=pad, topPadding=0, bottomPadding=0, showBoundary=0)
    flow = flatten(flow); place(f, flow, c)
    if flow: print(f"  !! overflow p{c.getPageNumber()}: {len(flow)} left: {(flow[0].getPlainText() if hasattr(flow[0], 'getPlainText') else str(flow[0]))[:70]!r}")
    note(f._y); return f._y
def columns(c, flow, n, top, bottom, x=M, w=CW, rules=True):
    flow = flatten(flow); cw = (w - (n - 1) * GUT) / n; ends = []
    for i in range(n):
        f = Frame(x + i * (cw + GUT), bottom, cw, top - bottom, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, showBoundary=0)
        place(f, flow, c); ends.append(f._y)
        if rules and i < n - 1 and flow: vline(c, x + (i + 1) * (cw + GUT) - GUT / 2, bottom, top, RULE)
    if flow: print(f"  !! overflow p{c.getPageNumber()} (columns): {len(flow)} left: {str(flow[0])[:60]!r}")
    e = min(ends); note(e); LAST_ENDS[:] = ends; return e

# ---------- scenes (all vector) ----------
def glow(c, cx, cy, r, col=(0.91, 0.64, 0.29), steps=6, a=.16):
    c.saveState()
    for i in range(steps, 0, -1):
        c.setFillColor(Color(*col, alpha=a / steps)); c.circle(cx, cy, r * i / steps * 1.6, fill=1, stroke=0)
    c.restoreState()
def sky(c, x, y, w, h, stars=90, seed=1, moon=False, cols=(NIGHT, NAVY, SKY2)):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, y + h, x, y, cols, (0, .55, 1), extend=True)
    rnd = random.Random(seed)
    for _ in range(stars):
        sx = x + rnd.random() * w; sy = y + h * (.3 + .7 * rnd.random()); r = rnd.choice([.5, .6, .8, 1.0, 1.3])
        c.setFillColor(Color(1, 1, 1, alpha=rnd.uniform(.3, .95))); c.circle(sx, sy, r, fill=1, stroke=0)
    if moon:
        mx, my = x + w * .78, y + h * .8; glow(c, mx, my, 26, (.9, .9, 1), a=.25)
        c.setFillColor(HexColor("#F3EFD8")); c.circle(mx, my, 13, fill=1, stroke=0)
        c.setFillColor(cols[1]); c.circle(mx + 7, my + 4, 11, fill=1, stroke=0)
    c.restoreState()
def trees(c, x, y, w, seed=3, col=NIGHT, scale=1.0):
    rnd = random.Random(seed); c.saveState(); c.setFillColor(col); cx = x
    while cx < x + w:
        r = rnd.uniform(14, 30) * scale; hgt = rnd.uniform(18, 40) * scale
        c.rect(cx - 2 * scale, y, 4 * scale, hgt, fill=1, stroke=0)
        for k in range(3):
            c.circle(cx + rnd.uniform(-r * .5, r * .5), y + hgt + rnd.uniform(0, r * .8), r * rnd.uniform(.6, 1), fill=1, stroke=0)
        cx += rnd.uniform(r * 1.6, r * 3.2)
    c.restoreState()
def housefront(c, x, y, w, h, col=NAVYDK, lit=True, door=True, porch=False, seed=0):
    rnd = random.Random(seed); c.saveState(); c.setFillColor(col); c.rect(x, y, w, h, fill=1, stroke=0)
    p = c.beginPath(); p.moveTo(x - 6, y + h); p.lineTo(x + w / 2, y + h + w * .36); p.lineTo(x + w + 6, y + h); p.close(); c.drawPath(p, fill=1, stroke=0)
    if rnd.random() < .5: c.rect(x + w * .7, y + h, w * .1, w * .2, fill=1, stroke=0)
    ww, wh = w * .2, h * .3
    for k in range(2):
        wx = x + w * (.14 + .52 * k); wy = y + h * .5
        if lit and rnd.random() < .85:
            c.setFillColor(rnd.choice([GOLD, EMBER, GOLDLT])); c.rect(wx, wy, ww, wh, fill=1, stroke=0)
            c.setFillColor(col); c.rect(wx + ww / 2 - .8, wy, 1.6, wh, fill=1, stroke=0); c.rect(wx, wy + wh / 2 - .8, ww, 1.6, fill=1, stroke=0)
        else:
            c.setFillColor(HexColor("#26306E")); c.rect(wx, wy, ww, wh, fill=1, stroke=0)
    if door:
        c.setFillColor(EMBER if lit else HexColor("#26306E")); c.roundRect(x + w * .42, y, w * .16, h * .36, 2, fill=1, stroke=0)
    if porch:
        c.setFillColor(col); c.rect(x - 4, y + h * .40, w + 8, 3, fill=1, stroke=0)
        for px in (x - 2, x + w + 1): c.rect(px, y, 2.2, h * .4, fill=1, stroke=0)
    c.restoreState()
def street(c, x, y, w, h, seed=5, moon=True, big=True):
    sky(c, x, y, w, h, stars=int(w / 5), seed=seed, moon=moon)
    gy = y + h * .18
    rnd = random.Random(seed + 1); cx = x - 10
    while cx < x + w:
        bw = rnd.uniform(26, 48); bh = rnd.uniform(22, 44); c.saveState(); c.setFillColor(HexColor("#171D4F")); c.rect(cx, gy + 8, bw, bh, fill=1, stroke=0)
        p = c.beginPath(); p.moveTo(cx, gy + 8 + bh); p.lineTo(cx + bw / 2, gy + 8 + bh + bw * .3); p.lineTo(cx + bw, gy + 8 + bh); p.close(); c.drawPath(p, fill=1, stroke=0); c.restoreState(); cx += bw + rnd.uniform(4, 14)
    trees(c, x, gy + 4, w, seed=seed + 2, col=HexColor("#10153A"), scale=.9)
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, gy - y + 6); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, gy + 6, x, y, (HexColor("#10153A"), HexColor("#2A2A3A")), extend=True); c.restoreState()
    rnd = random.Random(seed + 3); cx = x + 10; i = 0
    while cx < x + w - 40:
        bw = rnd.uniform(70, 110) if big else rnd.uniform(50, 80); bh = bw * rnd.uniform(.55, .75)
        housefront(c, cx, gy, bw, bh, col=rnd.choice([NAVYDK, HexColor("#1A2254"), HexColor("#121842")]), porch=(i % 2 == 0), seed=seed + i)
        if i % 2 == 0:
            glow(c, cx + bw * .5, gy + bh * .42, 10, a=.22); c.saveState(); c.setFillColor(GOLDLT); c.circle(cx + bw * .5, gy + bh * .42, 2.6, fill=1, stroke=0); c.restoreState()
        c.saveState(); c.setFillColor(Color(.91, .64, .29, alpha=.10)); c.ellipse(cx + bw * .2, gy - 14, cx + bw * .8, gy + 4, fill=1, stroke=0); c.restoreState()
        cx += bw + rnd.uniform(14, 30); i += 1
def street_hi(c, x, y, w, h, seed=31):
    """Street scene for openers: houses sit above the title band."""
    c.saveState(); c.setFillColor(NIGHT); c.rect(x, y, w, h, fill=1, stroke=0); c.restoreState()
    street(c, x, y + 90, w, h - 90, seed=seed, moon=True, big=True)
def lantern(c, cx, cy, s=1.0, col=EMBER, glow_=True):
    c.saveState()
    if glow_: glow(c, cx, cy, 26 * s, a=.2)
    c.setStrokeColor(NAVYDK); c.setLineWidth(1.1 * s); c.line(cx, cy + 30 * s, cx, cy + 48 * s)
    c.setFillColor(NAVYDK); c.rect(cx - 8 * s, cy + 27 * s, 16 * s, 3.5 * s, fill=1, stroke=0); c.rect(cx - 8 * s, cy - 31 * s, 16 * s, 3.5 * s, fill=1, stroke=0)
    c.setFillColor(col); c.roundRect(cx - 17 * s, cy - 28 * s, 34 * s, 56 * s, 8 * s, fill=1, stroke=0)
    c.setFillColor(GOLDLT); c.roundRect(cx - 10 * s, cy - 20 * s, 20 * s, 40 * s, 5 * s, fill=1, stroke=0)
    c.setFillColor(white); c.ellipse(cx - 3.5 * s, cy - 10 * s, cx + 3.5 * s, cy + 8 * s, fill=1, stroke=0)
    c.restoreState()
def paper_lantern(c, cx, cy, r, col):
    c.saveState(); glow(c, cx, cy, r * 1.1, a=.18); c.setFillColor(col); c.ellipse(cx - r, cy - r * .8, cx + r, cy + r * .8, fill=1, stroke=0)
    c.setFillColor(Color(1, 1, 1, alpha=.22)); c.ellipse(cx - r * .55, cy - r * .5, cx + r * .55, cy + r * .5, fill=1, stroke=0)
    c.setFillColor(NAVYDK); c.rect(cx - r * .25, cy + r * .78, r * .5, 3, fill=1, stroke=0); c.rect(cx - r * .25, cy - r * .82, r * .5, 3, fill=1, stroke=0)
    c.setStrokeColor(Color(1, 1, 1, alpha=.25)); c.setLineWidth(.6)
    for k in (-.5, 0, .5): c.ellipse(cx - r * (1 - abs(k) * .3), cy - r * .8 + r * .8 * k, cx + r * (1 - abs(k) * .3), cy - r * .8 + r * .8 * k + 1, fill=0, stroke=1)
    c.restoreState()
def figure(c, cx, y, h=40, col=NIGHT, lantern_=True):
    c.saveState(); c.setFillColor(col); c.circle(cx, y + h * .86, h * .12, fill=1, stroke=0)
    p = c.beginPath(); p.moveTo(cx - h * .16, y); p.lineTo(cx - h * .13, y + h * .72); p.lineTo(cx + h * .13, y + h * .72); p.lineTo(cx + h * .16, y); p.close(); c.drawPath(p, fill=1, stroke=0)
    if lantern_:
        c.setStrokeColor(col); c.setLineWidth(1.4); c.line(cx + h * .12, y + h * .6, cx + h * .36, y + h * .5)
        glow(c, cx + h * .38, y + h * .36, h * .22, a=.3); c.setFillColor(EMBER); c.roundRect(cx + h * .3, y + h * .28, h * .16, h * .2, 2, fill=1, stroke=0)
    c.restoreState()
def bridge(c, x, y, w, h, seed=9):
    sky(c, x, y, w, h, stars=120, seed=seed, moon=True)
    wy = y + h * .34
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, wy - y); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, wy, x, y, (HexColor("#1B2461"), HexColor("#0B0F2C")), extend=True); c.restoreState()
    c.saveState(); c.setFillColor(NIGHT); c.rect(x, wy + 26, w, 10, fill=1, stroke=0)
    n = 4; aw = w / n
    for i in range(n):
        ax = x + i * aw; p = c.beginPath(); p.moveTo(ax, wy - 10); p.lineTo(ax, wy + 26); p.lineTo(ax + aw, wy + 26); p.lineTo(ax + aw, wy - 10); p.lineTo(ax + aw - 8, wy - 10)
        p.arcTo(ax + 8, wy - 50, ax + aw - 8, wy + 20, startAng=0, extent=180); p.close(); c.setFillColor(NIGHT); c.drawPath(p, fill=1, stroke=0)
        lx = ax + aw / 2; c.rect(lx - 1, wy + 36, 2, 26, fill=1, stroke=0); glow(c, lx, wy + 66, 10, a=.3); c.setFillColor(GOLDLT); c.circle(lx, wy + 66, 3, fill=1, stroke=0)
        c.setFillColor(Color(.91, .64, .29, alpha=.18))
        for k in range(5): c.rect(lx - 6 + k, wy - 8 - k * 9, 12 - k * 1.5, 3, fill=1, stroke=0)
    c.restoreState()
    trees(c, x, wy + 36, w * .22, seed=seed + 4, col=NIGHT, scale=1.1); trees(c, x + w * .8, wy + 36, w * .2, seed=seed + 5, col=NIGHT, scale=1.1)
def hall_of_lanterns(c, x, y, w, h, seed=13):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, y + h, x, y, (NIGHT, NAVYDK, HexColor("#1E2761")), extend=True)
    rnd = random.Random(seed)
    for row in range(3):
        ry = y + h * (.82 - row * .22); c.setStrokeColor(Color(1, 1, 1, alpha=.25)); c.setLineWidth(.8)
        p = c.beginPath(); p.moveTo(x, ry + 10); p.curveTo(x + w * .3, ry - 6, x + w * .7, ry - 6, x + w, ry + 10); c.drawPath(p, stroke=1, fill=0)
        n = 7 + row
        for i in range(n):
            lx = x + w * (i + .5) / n; ly = ry - 14 - rnd.uniform(0, 8) + (abs(lx - x - w / 2) / (w / 2)) ** 2 * 10
            paper_lantern(c, lx, ly, rnd.uniform(9, 15) - row * 1.5, rnd.choice([EMBER, GOLD, RUST, GOLDLT, HexColor("#D96B4F")]))
    c.restoreState()
def key_scene(c, x, y, w, h):
    sky(c, x, y, w, h, stars=70, seed=23, cols=(NIGHT, NAVYDK, HexColor("#243070")))
    wx, wy, ww, wh = x + w * .06, y + h * .22, w * .26, h * .62
    c.saveState(); c.setFillColor(NIGHT); c.rect(wx - 8, wy - 8, ww + 16, wh + 16, fill=1, stroke=0)
    p = c.beginPath(); p.rect(wx, wy, ww, wh); c.clipPath(p, stroke=0, fill=0); c.linearGradient(wx, wy, wx, wy + wh, (EMBER, GOLDLT), extend=True); c.restoreState()
    c.saveState(); c.setFillColor(NIGHT); c.rect(wx + ww / 2 - 2, wy, 4, wh, fill=1, stroke=0); c.rect(wx, wy + wh * .55, ww, 4, fill=1, stroke=0)
    c.setFillColor(HexColor("#5A3A1E")); c.circle(wx + ww * .3, wy + wh * .36, 7, fill=1, stroke=0); c.rect(wx + ww * .2, wy + wh * .08, 20, 22, fill=1, stroke=0)
    c.setFillColor(HexColor("#3B2A14")); c.rect(wx + ww * .1, wy + wh * .06, ww * .8, 4, fill=1, stroke=0); c.restoreState()
    kx, ky = x + w * .78, y + h * .5; s = h / 150
    c.saveState(); c.setStrokeColor(PINE); c.setLineWidth(2.2 * s); p = c.beginPath(); p.moveTo(kx - 10 * s, ky + 52 * s); p.curveTo(kx - 60 * s, ky + 90 * s, kx + 40 * s, ky + 110 * s, kx + 4 * s, ky + 52 * s); c.drawPath(p, stroke=1, fill=0)
    glow(c, kx, ky, 40 * s, (.79, .64, .15), a=.22)
    c.setFillColor(GOLD); c.circle(kx, ky + 36 * s, 22 * s, fill=1, stroke=0); c.setFillColor(NAVYDK); c.circle(kx, ky + 36 * s, 10 * s, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(kx - 6 * s, ky - 60 * s, 12 * s, 80 * s, fill=1, stroke=0)
    for dy, dw in [(-60, 16), (-46, 12), (-34, 18)]: c.rect(kx + 6 * s, ky + dy * s, dw * s, 7 * s, fill=1, stroke=0)
    c.setFillColor(GOLDLT); c.rect(kx - 6 * s, ky - 60 * s, 3 * s, 80 * s, fill=1, stroke=0); c.restoreState()
def kitchen(c, x, y, w, h):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, y + h, x, y, (HexColor("#3A2314"), HexColor("#6B3F22")), extend=True)
    sky(c, x + w * .58, y + h * .42, w * .3, h * .48, stars=30, seed=41, moon=True)
    c.setFillColor(HexColor("#2A180C")); c.rect(x + w * .58 - 6, y + h * .42 - 6, w * .3 + 12, 6, fill=1, stroke=0); c.rect(x + w * .58 - 6, y + h * .42, 6, h * .48 + 6, fill=1, stroke=0); c.rect(x + w * .88, y + h * .42, 6, h * .48 + 6, fill=1, stroke=0); c.rect(x + w * .58 + w * .15 - 2, y + h * .42, 4, h * .48, fill=1, stroke=0)
    c.setFillColor(HexColor("#8A5A34")); c.rect(x, y, w, h * .36, fill=1, stroke=0); c.setFillColor(HexColor("#A56D3E")); c.rect(x, y + h * .34, w, 6, fill=1, stroke=0)
    px, py = x + w * .3, y + h * .38; glow(c, px, py + 30, 30, a=.1)
    c.setFillColor(HexColor("#2B2B33")); c.roundRect(px - 48, py, 96, 54, 10, fill=1, stroke=0); c.setFillColor(HexColor("#3A3A44")); c.rect(px - 52, py + 48, 104, 7, fill=1, stroke=0)
    c.setFillColor(HexColor("#5C3A1E")); c.ellipse(px - 44, py + 44, px + 44, py + 54, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#D9B37A")); c.setLineWidth(3); c.line(px + 20, py + 50, px + 70, py + 120); c.setLineWidth(1.2)
    for k in range(-3, 4): c.line(px + 20 + k * 2, py + 52, px + 8 + k * 5, py + 30)
    for cx in (x + w * .62, x + w * .75):
        cy = y + h * .36; c.setFillColor(HexColor("#E7DCC8")); c.roundRect(cx - 14, cy, 28, 24, 4, fill=1, stroke=0); c.setStrokeColor(HexColor("#E7DCC8")); c.setLineWidth(3); c.ellipse(cx + 12, cy + 6, cx + 22, cy + 18, fill=0, stroke=1)
        c.setStrokeColor(Color(1, 1, 1, alpha=.35)); c.setLineWidth(1.2)
        for k in range(2):
            p = c.beginPath(); p.moveTo(cx - 6 + k * 10, cy + 28); p.curveTo(cx - 12 + k * 10, cy + 40, cx + k * 10, cy + 46, cx - 6 + k * 10, cy + 58); c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(HexColor("#8E4B21"))
    for k in range(3): c.saveState(); c.translate(x + w * .5 + k * 9, y + h * .2); c.rotate(25); c.roundRect(-3, -22, 6, 44, 3, fill=1, stroke=0); c.restoreState()
    c.restoreState()
def wall_of_cards(c, x, y, w, h, seed=17):
    rect(c, x, y, w, h, HexColor("#2A2F5E")); rnd = random.Random(seed)
    cols_ = [NAVY, PINE, RUST, GOLD, PLUM, SLATE, EMBER]
    cw, ch = 54, 36; n = int(w // (cw + 10)); rows = int(h // (ch + 12))
    for r in range(rows):
        for k in range(n):
            cx = x + 12 + k * (cw + 10) + rnd.uniform(-3, 3); cy = y + h - 14 - (r + 1) * (ch + 12) + rnd.uniform(-2, 2)
            c.saveState(); c.translate(cx + cw / 2, cy + ch / 2); c.rotate(rnd.uniform(-4, 4)); c.setFillColor(Color(0, 0, 0, alpha=.12)); c.rect(-cw / 2 + 2, -ch / 2 - 2, cw, ch, fill=1, stroke=0)
            c.setFillColor(white); c.rect(-cw / 2, -ch / 2, cw, ch, fill=1, stroke=0); c.setFillColor(rnd.choice(cols_)); c.rect(-cw / 2, ch / 2 - 6, cw, 6, fill=1, stroke=0)
            c.setFillColor(HexColor("#B9B5C9"))
            for j in range(3): c.rect(-cw / 2 + 6, ch / 2 - 14 - j * 7, cw * rnd.uniform(.4, .8), 2.2, fill=1, stroke=0)
            c.setFillColor(GOLD); c.circle(cw / 2 - 7, -ch / 2 + 7, 3, fill=1, stroke=0); c.restoreState()
def sun_arc(c, x, y, w, h):
    rect(c, x, y, w, h, MIST, r=4); c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    base = y + h * .3; c.setStrokeColor(RULE); c.setLineWidth(.8); c.line(x, base, x + w, base)
    for lat, colr, label in [(10.5, GOLD, "Caracas"), (31.7, NAVY, "Laurel")]:
        hrs = daylight_hours(lat); half = hrs / 24 * w * .92; top = h * .6 * (hrs / 12)
        c.setStrokeColor(colr); c.setLineWidth(2.2); p = c.beginPath(); p.moveTo(x + w / 2 - half, base); p.curveTo(x + w / 2 - half * .5, base + top * 1.3, x + w / 2 + half * .5, base + top * 1.3, x + w / 2 + half, base); c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(GOLD); c.circle(x + w / 2, base + h * .6 * .9 * .9, 5, fill=1, stroke=0)
    text(c, x + 8, y + h * .12, "sunrise", "In-R", 6.5, MUTED); text(c, x + w - 8, y + h * .12, "sunset", "In-R", 6.5, MUTED, "r")
    c.restoreState()

# ---------- daylight ----------
def daylight_hours(lat_deg, decl_deg=-23.44):
    lat = math.radians(lat_deg); d = math.radians(decl_deg); z = math.radians(90.833)
    cosH = (math.cos(z) - math.sin(lat) * math.sin(d)) / (math.cos(lat) * math.cos(d))
    return 2 * math.degrees(math.acos(max(-1, min(1, cosH)))) / 15
CITIES = [("Laurel, Mississippi", 31.7), ("Guatemala City, Guatemala", 14.6), ("Tegucigalpa, Honduras", 14.1), ("San Salvador, El Salvador", 13.7), ("Mexico City, Mexico", 19.4), ("Port-au-Prince, Haiti", 18.5), ("Hanoi, Vietnam", 21.0), ("Caracas, Venezuela", 10.5)]
DATA = [(n, lat, int(round(daylight_hours(lat) * 60 / 5) * 5)) for n, lat in CITIES]

# ---------- page furniture ----------
SECTIONS = {"features": (RUST, "FEATURES"), "labs": (PINE, "THE LABS"), "community": (PLUM, "COMMUNITY"), "planner": (NAVY, "TEACHER DESK"), "front": (GOLDINK, "UP FRONT")}
def tab(c, page, section):
    colr, lab = SECTIONS[section]; right = page % 2 == 1
    x = W - 14 if right else 0
    c.saveState(); c.setFillColor(colr); c.rect(x, H - 250, 14, 150, fill=1, stroke=0)
    c.translate(x + 11, H - 175); c.rotate(90)
    tw_ = c.stringWidth(lab, "In-B", 6.6) + 1.6 * (len(lab) - 1)
    t = c.beginText(-tw_ / 2, 0); t.setCharSpace(1.6); t.setFont("In-B", 6.6); t.setFillColor(white); t.textOut(lab); c.drawText(t); c.restoreState()
def folio(c, page, section, dark=False):
    saved = PAGE_MIN[0]; fg = GOLDLT if dark else MUTED; strong = white if dark else NAVY
    right = page % 2 == 1
    hline(c, M, W - M, 30, GOLD if dark else RULE, .6)
    if right:
        text(c, M, 19, "EL PUBLISHING  ·  THE LANGUAGE OF GROWTH", "In-S", 6.4, fg, track=.9)
        text(c, W - M - 20, 19, "JANUARY 2027", "In-S", 6.4, fg, "r", track=.9); text(c, W - M, 19, str(page), "In-X", 9.5, strong, "r")
    else:
        text(c, M, 19, str(page), "In-X", 9.5, strong); text(c, M + 20, 19, "JANUARY 2027", "In-S", 6.4, fg, track=.9)
        text(c, W - M, 19, "EL PUBLISHING  ·  THE LANGUAGE OF GROWTH", "In-S", 6.4, fg, "r", track=.9)
    tab(c, page, section); PAGE_MIN[0] = saved
def runhead(c, section_label, kicker=None):
    text(c, M, H - 34, section_label.upper(), "In-B", 6.8, GOLDINK, track=1.6)
    if kicker: text(c, W - M, H - 34, kicker.upper(), "In-S", 6.8, MUTED, "r", track=1.2)
    hline(c, M, W - M, H - 40, RULE)
def display(c, x, y, lines, size=34, color=NAVY, font="Fr-B", lead=1.02):
    c.saveState(); c.setFillColor(color); c.setFont(font, size)
    for i, l in enumerate(lines): c.drawString(x - 1, y - i * size * lead, l)
    c.restoreState(); return y - (len(lines) - 1) * size * lead
def byline(c, x, y, who="By the EL Publishing desk", color=MUTED):
    text(c, x, y, who.upper(), "In-B", 6.8, color, track=1.4)
def standfirst(c, x, y, w, t, st=std):
    para = Paragraph(t, st); _, hh = para.wrap(w, 300); col(c, x, y - hh, w, hh, [para]); return y - hh
def pull(c, x, y, w, t, color=RUST, size=15):
    st = S("pq", "Fr-I", size, size * 1.22, color); para = Paragraph(t, st); _, hh = para.wrap(w, 300)
    hline(c, x, x + w, y, color, 1.4); col(c, x, y - 10 - hh, w, hh, [para]); hline(c, x, x + w, y - 18 - hh, color, .6); return y - 24 - hh
def box(c, x, y, w, h, title, flow, fill=MIST, tcol=NAVY, bar=None):
    rect(c, x, y, w, h, fill, r=3)
    if bar: rect(c, x, y, 4, h, bar)
    col(c, x + 11, y + 8, w - 22, h - 16, [P(title.upper(), S("bt", "In-X", 6.8, 9.6, tcol)), Spacer(1, 4)] + list(flow))
def dark_box(c, x, y, w, h, title, flow, fill=NAVY, tcol=GOLDLT):
    rect(c, x, y, w, h, fill, r=3)
    col(c, x + 11, y + 8, w - 22, h - 16, [P(title.upper(), S("dbt", "In-X", 6.8, 9.6, tcol)), Spacer(1, 4)] + list(flow))
def opener(c, scene, kicker, lines, standfirst_, size=40, h_=300, byline_=True):
    scene(c, 0, H - h_, W, h_)
    fade(c, 0, H - h_, W, h_ * .68, a_bottom=.94, a_top=0)
    text(c, M, H - 34, kicker.upper(), "In-B", 7, GOLD, track=1.8)
    sf = Paragraph(standfirst_, wstd); _, sh = sf.wrap(CW * .8, 300)
    base = H - h_ + 16 + (12 if byline_ else 0) + sh + 12
    ye = display(c, M, base + (len(lines) - 1) * size * 1.0, lines, size=size, color=white)
    col(c, M, base - 12 - sh, CW * .8, sh, [sf])
    if byline_: byline(c, M, H - h_ + 12, color=GOLDLT)
    PAGE_MIN[0] = H; return H - h_ - 16
def endpage(c, page, section, dark=False):
    folio(c, page, section, dark); c.showPage(); PAGE_MIN[0] = H


# ---------- smooth fades (one RGBA image instead of strips, so no seams) ----------
from PIL import Image as PILImage
from reportlab.lib.utils import ImageReader
_FADES = {}
def fade(c, x, y, w, h, rgb=(.04, .06, .17), a_bottom=.9, a_top=0.0, steps=None):
    key = (rgb, round(a_bottom, 3), round(a_top, 3))
    if key not in _FADES:
        im = PILImage.new("RGBA", (4, 512)); px = im.load()
        for j in range(512):
            t = j / 511; a = a_top + (a_bottom - a_top) * t          # row 0 is the top of the image
            for i in range(4): px[i, j] = (int(rgb[0] * 255), int(rgb[1] * 255), int(rgb[2] * 255), int(max(0, min(1, a)) * 255))
        _FADES[key] = ImageReader(im)
    c.drawImage(_FADES[key], x, y, w, h, mask="auto")

def fill_right(c, title, flow, fill=NAVY, minh=90):
    """Close a short right column with a box from where the text ended down to the folio."""
    e2 = LAST_ENDS[1] if len(LAST_ENDS) > 1 else 0
    if e2 - 14 - 44 >= minh: dark_box(c, M + C2 + GUT, 44, C2, e2 - 14 - 44, title, flow, fill)

# ---------- January scenes (all vector) ----------
SECTIONS.update({"k12": (EMBER, "K–12 EDITION"), "every": (SKY2, "EVERY CLASSROOM"), "cover": (GOLD, "COVER STORY")})
DUSK = HexColor("#5B3E6E"); DEEP = HexColor("#33295A"); PEACH = HexColor("#D9785A"); SUN = HexColor("#FFE7A8")
def dawn_sky(c, x, y, w, h, seed=2):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, y + h, x, y, (NIGHT, HexColor("#2A3577"), HexColor("#7B4A78"), PEACH, GOLDLT), (0, .36, .6, .8, 1), extend=True)
    rnd = random.Random(seed)
    for _ in range(int(w / 5)):
        sx = x + rnd.random() * w; f = rnd.random(); sy = y + h * (.6 + .4 * f)
        c.setFillColor(Color(1, 1, 1, alpha=max(0, rnd.uniform(.25, .9) * f))); c.circle(sx, sy, rnd.choice([.5, .7, .9, 1.1]), fill=1, stroke=0)
    c.restoreState()
def ridge(c, x, y, w, base, amp, col_, seed, n=16):
    rnd = random.Random(seed); p = c.beginPath(); p.moveTo(x - 10, y)
    for i in range(n + 1):
        xx = x - 10 + (w + 20) * i / n
        yy = base + amp * (.5 + .5 * math.sin(i * 1.3 + seed)) + rnd.uniform(-amp * .25, amp * .25)
        p.lineTo(xx, yy)
    p.lineTo(x + w + 10, y); p.close(); c.saveState(); c.setFillColor(col_); c.drawPath(p, fill=1, stroke=0); c.restoreState()
def mountain(c, x, y, w, h, px, py, col_=NIGHT, seed=5):
    """One big front mountain with a ragged outline; returns the peak."""
    rnd = random.Random(seed); p = c.beginPath(); p.moveTo(x - 10, y); p.lineTo(x - 10, y + h * .08)
    for i in range(1, 9):
        t = i / 9; p.lineTo(x - 10 + (px - x + 10) * t, y + h * .08 + (py - y - h * .08) * t + rnd.uniform(-5, 5))
    p.lineTo(px, py)
    for i in range(1, 9):
        t = i / 9; p.lineTo(px + (x + w + 10 - px) * t, py + (y + h * .16 - py) * t + rnd.uniform(-5, 5))
    p.lineTo(x + w + 10, y); p.close(); c.saveState(); c.setFillColor(col_); c.drawPath(p, fill=1, stroke=0); c.restoreState()
def trail(c, x0, y0, px, py, turns=6, width=60, col_=GOLD):
    c.saveState(); c.setStrokeColor(col_); c.setLineWidth(1.5); c.setDash(3, 3)
    p = c.beginPath(); p.moveTo(x0, y0); pts = [(x0, y0)]
    for i in range(1, turns + 1):
        t = i / turns; yy = y0 + (py - y0) * t; half = width * (1 - t) * .5 + 4
        xx = px + (-half if i % 2 else half) if i < turns else px
        p.lineTo(xx, yy - (6 if i == turns else 0)); pts.append((xx, yy))
    c.drawPath(p, stroke=1, fill=0); c.restoreState(); return pts
def flag(c, x, y, s=1.0, col_=GOLD):
    c.saveState(); c.setStrokeColor(SUN); c.setLineWidth(1.2 * s); c.line(x, y, x, y + 26 * s)
    c.setFillColor(col_); p = c.beginPath(); p.moveTo(x, y + 26 * s); p.lineTo(x + 16 * s, y + 21 * s); p.lineTo(x, y + 16 * s); p.close(); c.drawPath(p, fill=1, stroke=0); c.restoreState()
def walker(c, cx, y, h=16, col_=NIGHT):
    c.saveState(); c.setFillColor(col_); c.circle(cx, y + h * .88, h * .13, fill=1, stroke=0)
    p = c.beginPath(); p.moveTo(cx - h * .15, y); p.lineTo(cx - h * .1, y + h * .74); p.lineTo(cx + h * .12, y + h * .74); p.lineTo(cx + h * .16, y); p.close(); c.drawPath(p, fill=1, stroke=0)
    c.rect(cx - h * .24, y + h * .3, h * .14, h * .34, fill=1, stroke=0); c.restoreState()
def dawn(c, x, y, w, h, seed=4, sunx=.66, peak=(.42, .62), walkers=True):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    dawn_sky(c, x, y, w, h, seed)
    sx, sy = x + w * sunx, y + h * .42
    glow(c, sx, sy, h * .2, (1, .82, .5), steps=8, a=.4); c.setFillColor(SUN); c.circle(sx, sy, min(h * .075, 46), fill=1, stroke=0)
    for k in range(5):
        c.setFillColor(Color(1, .95, .8, alpha=.10 - k * .015)); c.rect(x, sy - 3 - k * 9, w, 2, fill=1, stroke=0)
    ridge(c, x, y, w, y + h * .36, h * .10, DUSK, seed + 1)
    ridge(c, x, y, w, y + h * .26, h * .12, DEEP, seed + 2, 12)
    px, py = x + w * peak[0], y + h * peak[1] * .62
    mountain(c, x, y, w, h * .62, px, py, NIGHT, seed + 3)
    pts = trail(c, px - w * .16, y + h * .02, px, py, 7, w * .34)
    flag(c, px, py - 2, max(.7, h / 500))
    if walkers:
        for i in (2, 4):
            ax, ay = pts[i]; walker(c, ax, ay - 2, max(10, h * .03), HexColor("#0E1336"))
    c.restoreState()
def pot(c, x, y, s=1.0, sprout=1.0, seed=0):
    rnd = random.Random(seed); c.saveState()
    c.setFillColor(HexColor("#A8552F")); p = c.beginPath(); p.moveTo(x - 13 * s, y + 24 * s); p.lineTo(x + 13 * s, y + 24 * s); p.lineTo(x + 9 * s, y); p.lineTo(x - 9 * s, y); p.close(); c.drawPath(p, fill=1, stroke=0)
    c.setFillColor(HexColor("#C46A3E")); c.rect(x - 15 * s, y + 21 * s, 30 * s, 6 * s, fill=1, stroke=0)
    if sprout > 0:
        c.setStrokeColor(HexColor("#7FB069")); c.setLineWidth(1.6 * s); hh = 30 * s * sprout
        c.line(x, y + 26 * s, x, y + 26 * s + hh)
        c.setFillColor(HexColor("#8CC46A"))
        for k in range(int(1 + 3 * sprout)):
            ly = y + 26 * s + hh * (.35 + .22 * k); side = 1 if k % 2 else -1
            c.saveState(); c.translate(x, ly); c.rotate(28 * side); c.ellipse(0 if side > 0 else -14 * s, -3.5 * s, 14 * s if side > 0 else 0, 3.5 * s, fill=1, stroke=0); c.restoreState()
    c.restoreState()
def catalog(c, x, y, w, h, cols=6, rows=5, labels=None, light=True):
    rect(c, x, y, w, h, HexColor("#6B4423"), r=3); rect(c, x + 5, y + 5, w - 10, h - 10, HexColor("#8A5A34"))
    dw, dh = (w - 10) / cols, (h - 10) / rows; k = 0
    for r in range(rows):
        for q in range(cols):
            dx, dy = x + 5 + q * dw, y + 5 + (rows - 1 - r) * dh
            c.saveState(); c.setStrokeColor(HexColor("#4E3118")); c.setLineWidth(.8); c.setFillColor(HexColor("#9C6A3F")); c.rect(dx + 2, dy + 2, dw - 4, dh - 4, fill=1, stroke=1)
            c.setFillColor(HexColor("#F3EAD3")); c.rect(dx + dw * .22, dy + dh * .56, dw * .56, dh * .26, fill=1, stroke=0)
            c.setFillColor(GOLD); c.circle(dx + dw / 2, dy + dh * .3, max(1.4, dh * .07), fill=1, stroke=0); c.restoreState()
            if labels and k < len(labels):
                text(c, dx + dw / 2, dy + dh * .62, labels[k], "In-B", max(4.2, min(6.2, dh * .17)), HexColor("#3B2A14"), "c")
            k += 1
def window_room(c, x, y, w, h, seed=8):
    """Library window at dawn, a shelf of seedlings, the old card catalog."""
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, y + h, x, y, (HexColor("#2B2350"), HexColor("#4A3560")), extend=True)
    wx, wy, ww, wh = x + w * .08, y + h * .34, w * .5, h * .56
    dawn(c, wx, wy, ww, wh, seed=seed, walkers=False)
    c.setFillColor(HexColor("#1A1438")); c.rect(wx - 8, wy - 8, ww + 16, 8, fill=1, stroke=0); c.rect(wx - 8, wy, 8, wh + 8, fill=1, stroke=0); c.rect(wx + ww, wy, 8, wh + 8, fill=1, stroke=0); c.rect(wx - 8, wy + wh, ww + 16, 8, fill=1, stroke=0)
    c.rect(wx + ww / 2 - 3, wy, 6, wh, fill=1, stroke=0); c.rect(wx, wy + wh * .5 - 3, ww, 6, fill=1, stroke=0)
    c.setFillColor(HexColor("#6B4423")); c.rect(wx - 14, wy - 16, ww + 28, 9, fill=1, stroke=0)
    for i in range(6): pot(c, wx + 14 + i * (ww - 28) / 5, wy - 7, s=.9, sprout=.25 + .15 * i, seed=i)
    catalog(c, x + w * .66, y + h * .06, w * .28, h * .5, 4, 5)
    c.setFillColor(HexColor("#3A2A55")); c.rect(x, y, w, h * .06, fill=1, stroke=0)
    c.restoreState()
def metronome(c, x, y, s=1.0, ang=-18):
    c.saveState(); c.setFillColor(HexColor("#1A1A22")); p = c.beginPath(); p.moveTo(x - 22 * s, y); p.lineTo(x + 22 * s, y); p.lineTo(x + 9 * s, y + 70 * s); p.lineTo(x - 9 * s, y + 70 * s); p.close(); c.drawPath(p, fill=1, stroke=0)
    c.setFillColor(HexColor("#E7DCC8")); p = c.beginPath(); p.moveTo(x - 13 * s, y + 10 * s); p.lineTo(x + 13 * s, y + 10 * s); p.lineTo(x + 6 * s, y + 58 * s); p.lineTo(x - 6 * s, y + 58 * s); p.close(); c.drawPath(p, fill=1, stroke=0)
    for k in range(6): c.setStrokeColor(HexColor("#8A7E6A")); c.setLineWidth(.5); c.line(x - 4 * s, y + (16 + k * 7) * s, x + 4 * s, y + (16 + k * 7) * s)
    c.translate(x, y + 12 * s); c.rotate(ang); c.setStrokeColor(GOLD); c.setLineWidth(1.6 * s); c.line(0, 0, 0, 56 * s); c.setFillColor(GOLD); c.rect(-4 * s, 34 * s, 8 * s, 6 * s, fill=1, stroke=0)
    c.restoreState()
def trumpet(c, x, y, s=1.0, col_=GOLD):
    c.saveState(); c.setStrokeColor(col_); c.setLineWidth(3 * s); c.line(x, y, x + 70 * s, y)
    c.setFillColor(col_); p = c.beginPath(); p.moveTo(x + 66 * s, y - 2 * s); p.curveTo(x + 80 * s, y - 4 * s, x + 88 * s, y - 14 * s, x + 92 * s, y - 16 * s); p.lineTo(x + 92 * s, y + 16 * s); p.curveTo(x + 88 * s, y + 14 * s, x + 80 * s, y + 4 * s, x + 66 * s, y + 2 * s); p.close(); c.drawPath(p, fill=1, stroke=0)
    c.setLineWidth(2.2 * s); c.roundRect(x + 14 * s, y - 14 * s, 44 * s, 14 * s, 6 * s, fill=0, stroke=1)
    for k in range(3): c.rect(x + (26 + k * 9) * s, y, 4 * s, 12 * s, fill=1, stroke=0); c.circle(x + (28 + k * 9) * s, y + 14 * s, 3 * s, fill=1, stroke=0)
    c.rect(x - 8 * s, y - 2.5 * s, 8 * s, 5 * s, fill=1, stroke=0); c.restoreState()
def practice_room(c, x, y, w, h):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, y + h, x, y, (NIGHT, HexColor("#1B1F4A"), HexColor("#2A2244")), extend=True)
    cx = x + w * .5; c.setFillColor(Color(1, .9, .6, alpha=.07))
    for k in range(5):
        p = c.beginPath(); p.moveTo(cx - 20 + k * 2, y + h); p.lineTo(cx - w * .32 + k * 18, y); p.lineTo(cx + w * .32 - k * 18, y); p.lineTo(cx + 20 - k * 2, y + h); p.close(); c.drawPath(p, fill=1, stroke=0)
    c.setFillColor(HexColor("#3A2E2A")); c.rect(x, y, w, h * .14, fill=1, stroke=0)
    sx, sy = x + w * .36, y + h * .14
    c.setStrokeColor(HexColor("#9AA0C0")); c.setLineWidth(2); c.line(sx, sy, sx, sy + h * .36); c.line(sx - 22, sy, sx, sy + 12); c.line(sx + 22, sy, sx, sy + 12)
    c.saveState(); c.translate(sx, sy + h * .36); c.rotate(-8); c.setFillColor(HexColor("#F7F1E3")); c.rect(-58, 0, 116, 78, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#7D7466")); c.setLineWidth(.5)
    for st in range(3):
        for l in range(5): c.line(-50, 62 - st * 22 - l * 2.6, 50, 62 - st * 22 - l * 2.6)
    c.setFillColor(HexColor("#2B2B33"))
    rnd = random.Random(3)
    for st in range(3):
        for n in range(14): c.circle(-46 + n * 7, 62 - st * 22 - rnd.randint(0, 4) * 2.6, 1.3, fill=1, stroke=0)
    for i, nn in enumerate(("60", "72", "88", "100", "112")): c.setFont("In-B", 5.5); c.setFillColor(GOLDINK); c.drawString(38, 70 - i * 6.4, nn)
    c.restoreState()
    metronome(c, x + w * .7, y + h * .14, s=min(1.6, h / 150))
    trumpet(c, x + w * .5, y + h * .1, s=min(1.0, h / 260))
    c.restoreState()
def staircase(c, x, y, w, h, labels=("6", "5", "4", "3", "2", "1"), dark=True):
    n = len(labels); sw = w / (n + .6); shades = [HexColor("#2E3F86"), HexColor("#34478F"), HexColor("#3C5199"), HexColor("#4A5EA6"), HexColor("#B88A2A"), GOLD]
    for i, lab in enumerate(labels):
        bx = x + i * sw; bh = h * (.2 + .13 * i)
        rect(c, bx, y, sw - 4, bh, shades[i % len(shades)], r=2)
        text(c, bx + (sw - 4) / 2, y + bh - 22, lab, "Fr-X", 20, white if i < 4 else NAVYDK, "c")
        text(c, bx + (sw - 4) / 2, y + bh - 33, "WEEK" if lab != "1" else "WEEK", "In-B", 5.6, GOLDLT if i < 4 else NAVYDK, "c", track=1)
    fx = x + (n - 1) * sw + (sw - 4) / 2; flag(c, fx, y + h * (.2 + .13 * (n - 1)), 1.1, NAVY)

# =====================================================================
c = canvas.Canvas(OUT, pagesize=letter, pageCompression=1)
c.setTitle("The Language of Growth · January 2027 · EL Publishing"); c.setAuthor("Richard A. Daniel, M.Ed. · EL Publishing")
c.setSubject("The January 2027 issue (No. 5) of the EL Publishing English Learner Magazine, grades 9–12 with a K–12 edition")

# ---------------- 01 COVER ----------------
rect(c, 0, 0, W, H, NIGHT)
dawn(c, 0, 150, W, H - 150, seed=11, sunx=.7, peak=(.36, .66))
rect(c, 0, 0, W, 152, NIGHT)
fade(c, 0, H - 250, W, 250, a_bottom=0, a_top=.72); fade(c, 0, 150, W, 150, a_bottom=.97, a_top=0)
text(c, M, H - 86, "EL PUBLISHING", "Fr-X", 54, white)
text(c, M + 2, H - 102, "THE ENGLISH LEARNER MAGAZINE", "In-B", 7.6, GOLD, track=3)
text(c, W - M, H - 102, "JANUARY 2027  ·  NO. 5", "In-B", 7.6, GOLD, "r", track=2)
hline(c, M, W - M, H - 112, GOLD, .9)
cl = [("THE COUNTDOWN", "six weeks to the ELPA21 window, one domain a week"), ("15 LESSONS", "for the first three weeks of the semester"), ("WILL / GOING TO", "the grammar of plans, in seven minutes"), ("K–12 EDITION", "the goal routine for K–2, 3–5 and 6–8"), ("EVERY CLASSROOM", "ELA standards and one move for every subject")]
yy = H - 140
for a, b in cl:
    text(c, M, yy, a, "In-X", 10.5, GOLDLT, track=1); text(c, M, yy - 12, b, "In-R", 8.6, white); yy -= 34
c.saveState(); c.setFillColor(GOLD); c.circle(W - M - 44, H - 180, 44, fill=1, stroke=0); c.restoreState()
text(c, W - M - 44, H - 176, "FREE", "Fr-X", 21, NAVYDK, "c"); text(c, W - M - 44, H - 190, "TO READ, TEACH", "In-B", 5.6, NAVYDK, "c", track=.8); text(c, W - M - 44, H - 198, "& SHARE", "In-B", 5.6, NAVYDK, "c", track=.8)
display(c, M, 270, ["The language", "of"], size=60, color=white, lead=1.0)
c.saveState(); c.setFillColor(GOLD); c.setFont("Fr-IX", 60); c.drawString(M - 1 + c.stringWidth("of ", "Fr-B", 60), 270 - 60, "growth."); c.restoreState()
col(c, M, 120, 350, 62, [P("A new semester is a second first day. This issue turns growth into something students can see: know where you are, aim at one next step, and show the evidence.", S("ctag", "Fr-R", 12.4, 16, GOLDLT))])
text(c, M, 98, "PLUS", "In-X", 7.6, GOLD, track=2); text(c, M + 32, 98, "The Seed Library on the Second Floor  ·  Slow Is How Fast Happens  ·  The Goal Wall", "In-M", 7.6, white)
text(c, M, 84, "BOUND IN", "In-X", 7.6, GOLD, track=2); text(c, M + 58, 84, "The January ELPA21 insert · 8 pages, black and white, ready to copy", "In-M", 7.6, white)
bx, by = W - M - 112, 66; rect(c, bx, by, 112, 50, white)
rnd = random.Random(15); xx = bx + 8
while xx < bx + 104:
    bw = rnd.choice([1, 1, 1.5, 2, 3]); rect(c, xx, by + 14, bw, 30, NIGHT); xx += bw + rnd.choice([1, 1.5, 2])
text(c, bx + 56, by + 5, "RADAN55.GITHUB.IO/EVERYTEACHER", "In-M", 5.2, NIGHT, "c")
text(c, M, 34, "GRADES K–12  ·  42 PAGES  ·  ISSUE NO. 5  ·  MANY VOICES · ONE STORM", "In-B", 7, GOLDLT, track=1.4)
c.showPage(); PAGE_MIN[0] = H

# ---------------- 02 CONTENTS ----------------
runhead(c, "Contents", "January 2027 · No. 5")
display(c, M, H - 92, ["Inside."], size=46, color=NAVY)
text(c, M + 150, H - 92, "A cover story, two features, six labs, the teacher desk, every classroom, and K–12.", "Fr-R", 12, MUTED)
feat = [("04", "Growth you can see", "Know it, aim it, show it: a goal routine for any class.", lambda c, x, y, w, h: dawn(c, x, y, w, h, seed=21, walkers=False)),
        ("06", "The countdown", "Six weeks to the ELPA21 window, one domain at a time.", lambda c, x, y, w, h: (rect(c, x, y, w, h, NAVY), staircase(c, x + 8, y + 4, w - 10, h - 8))),
        ("09", "The Seed Library", "A newcomer, an envelope of beans, sixty drawers.", window_room),
        ("15", "Slow Is How Fast Happens", "Original fiction: a trumpet and a metronome.", practice_room)]
tw = (CW - 3 * 10) / 4; ty = H - 118
for i, (pg, t, d, scn) in enumerate(feat):
    tx = M + i * (tw + 10); c.saveState(); p = c.beginPath(); p.rect(tx, ty - 96, tw, 96); c.clipPath(p, stroke=0, fill=0); scn(c, tx, ty - 96, tw, 96); c.restoreState()
    rect(c, tx, ty - 96, 30, 18, GOLD); text(c, tx + 15, ty - 91, pg, "In-X", 9, NAVYDK, "c")
    col(c, tx, ty - 156, tw, 56, [P(t, S("ft", "Fr-B", 11, 12.5, NAVY, spaceAfter=2)), P(d, S("ftd", "In-R", 7.4, 9.6, MUTED))])
yy = ty - 184
def toclist(c, x, y, w, title, items):
    text(c, x, y, title, "In-X", 7, GOLDINK, track=1.6); hline(c, x, x + w, y - 6, GOLD, .8); ly = y - 22
    for pg, t, d in items:
        text(c, x, ly, pg, "In-X", 12, RUST); text(c, x + 36, ly + 1, t, "In-B", 8.8, NAVY)
        col(c, x + 36, ly - 22, w - 36, 20, [P(d, S("tocd", "In-R", 7.5, 9.4, MUTED))]); hline(c, x, x + w, ly - 14, RULE); ly -= 38
    return ly
feats = [("03", "From the editor", "A second first day"), ("04", "Feature · Growth you can see", "Know it, aim it, show it, with three supports"), ("06", "Cover story · The countdown", "Six weeks, six steps, and the coaching notes"), ("08", "January with care", "The dates, and a goal that is not a resolution"), ("09", "Reading lab", "The Seed Library on the Second Floor + response"), ("11", "Voice studio", "Seventeen Fridays, a listening script + a 60-second goal talk"), ("13", "Language workshop", "Will, going to, so that · six words that travel"), ("15", "Literary lens", "Slow Is How Fast Happens + analysis"), ("17", "Writing & data", "A letter to your May self · the daylight comes back")]
regs = [("19", "Community", "The Goal Wall + the family page in English & Spanish"), ("21", "Teacher desk", "90-minute block + fifteen lessons"), ("23", "Check & rubric", "Can you explain a plan? + the growth log"), ("25", "Answer keys", "Two pages, with the next teaching move"), ("27", "Every classroom", "ELA standards, eight activities, one move per subject"), ("29", "K–12 edition", "The goal routine for K–2, 3–5 and 6–8"), ("33", "Sources", "What we read, and how the art was made"), ("34", "Back cover", "The five-day growth challenge"), ("35", "The ELPA21 insert", "Eight black-and-white pages for grades 9–12")]
toclist(c, M, yy, C2, "FEATURES & LABS", feats); toclist(c, M + C2 + GUT, yy, C2, "REGULARS, TEACHER DESK & INSERT", regs)
rect(c, M, 44, CW, 50, NAVY, r=3)
col(c, M + 12, 50, CW - 24, 40, [P("<b>Independent classroom edition.</b> Original passages, scripts, activities and art. Students answer in a notebook or on separate paper. Emerging and Progressing are planning labels, not fixed descriptions of ability. Not an official ELPA21 publication; practice is written in the style of ELPA21 task types.", S("ice", "In-R", 7.8, 10.2, white))])
endpage(c, 2, "front")

# ---------------- 03 EDITOR ----------------
runhead(c, "From the editor", "Richard A. Daniel, M.Ed.")
display(c, M, H - 96, ["A second", "first day."], size=36, color=NAVY)
sy = standfirst(c, M, H - 182, CW * .66, "January gives every classroom a rare thing: a fresh start with students you already know. This issue spends it on growth that students can see for themselves.")
L = [cap("In December we wrote about the language of home. This month we turn to the language of growth, and to a promise we made on our back page: the countdown to the ELPA21 window. In most Mississippi schools that window opens within weeks of winter break, and January is the month that decides whether students walk in anxious or ready."),
     P("Ready does not mean drilled. It means a student knows where they stand in each domain, has chosen one next step, and has evidence of their own progress in a notebook or on a phone. Our teaching feature builds that in three moves: <b>know it</b>, <b>aim it</b>, <b>show it</b>. The cover story lays the next six weeks out one domain at a time."),
     P("The readings are original. <i>The Seed Library on the Second Floor</i> follows a newcomer whose grandmother's beans become a school library that lends seeds. <i>Slow Is How Fast Happens</i> is a short story about a trumpet player and a metronome. The listening script is a radio interview with a student who has recorded himself every Friday since September."),
     P("Pages 27–28 are for every classroom: the Mississippi ELA standards each activity meets, and one goal-and-evidence move for every subject in the building. The K–12 edition follows. The ELPA21 insert, bound in after the back cover, is ready to copy."),
     P("Happy new year. Teach well, and go home on time."), Spacer(1, 6), P("<b>Richard A. Daniel, M.Ed.</b><br/>Editor, EL Publishing · ENL/EL Specialist, Laurel High School", bodyS)]
columns(c, L, 2, H - 244, 236, x=M, w=CW * .66 - GUT)
rx = M + CW * .66; rw = CW * .34
c.saveState(); p = c.beginPath(); p.roundRect(rx, H - 244 - 180, rw, 180, 3); c.clipPath(p, stroke=0, fill=0); dawn(c, rx, H - 244 - 180, rw, 180, seed=31, walkers=False); c.restoreState()
fade(c, rx, H - 244 - 180, rw, 70, a_bottom=.9, a_top=0)
col(c, rx + 10, H - 244 - 174, rw - 20, 44, [P("“Growth is rarely visible from the inside. That is why we write it down.”", S("eq", "Fr-I", 10, 12.6, GOLDLT, alignment=TA_CENTER))])
box(c, rx, 236, rw, H - 244 - 190 - 236, "In this issue", BL(["One routine: know it, aim it, show it.", "A six-week ELPA21 countdown.", "Two original readings, one listening script.", "A family page in English and Spanish.", "A check, a rubric, the keys and an insert."], S("bulS", "In-R", 8.2, 11, INK, leftIndent=9, firstLineIndent=-9, spaceAfter=1)))
rect(c, M, 44, CW, 176, CREAM, r=3)
text(c, M + 14, 202, "THE MASTHEAD", "In-X", 7, GOLDINK, track=1.6)
mast = [("Editor & writer", "Richard A. Daniel, M.Ed."), ("Design", "EL Publishing · navy and gold · Fraunces and Inter"), ("Art", "Drawn in code for this issue; no stock photos, no real students or schools"), ("Readings", "The Seed Library on the Second Floor · Slow Is How Fast Happens · Seventeen Fridays (all original)"), ("Published", "Monthly, free, at radan55.github.io/everyteacher"), ("Previous issues", "No. 4 The Language of Home · No. 3 The Language of Belonging · No. 2 The Field Atlas · No. 1"), ("Write to us", "richard.spanishteacher@gmail.com")]
ly = 188
for a, b in mast:
    text(c, M + 14, ly, a.upper(), "In-B", 6.6, NAVY, track=1); text(c, M + 110, ly, b, "In-R", 8.0, INK); ly -= 16.5
col(c, M + 14, 50, CW - 28, 24, [P("<b>How to use the supports.</b> Every lab shows Emerging and Progressing supports side by side, with an Extension for students who are ready. The labels describe the plan for the day, not the student.", S("hu", "In-R", 7.8, 10.2, MUTED))])
endpage(c, 3, "front")

# ---------------- 04 FEATURE: GROWTH YOU CAN SEE ----------------
yt = opener(c, lambda c, x, y, w, h: dawn(c, x, y, w, h, seed=41, sunx=.72, peak=(.5, .7)), "Teaching feature", ["Growth you", "can see."], "A goal routine for any class in January: students learn where they stand in one language domain, choose one next step, and collect weekly evidence that they took it.", size=40, h_=330)
bw = (CW - 20) / 3
for i, (lab, q, colr) in enumerate([("Know it", "Where am I now, in this domain?", SLATE), ("Aim it", "What is my one next step?", PINE), ("Show it", "What proves I took it?", RUST)]):
    bx = M + i * (bw + 10); rect(c, bx, yt - 48, bw, 44, colr, r=3)
    text(c, bx + 10, yt - 18, lab.upper(), "In-X", 8, white, track=1.2); col(c, bx + 10, yt - 46, bw - 20, 24, [P(q, S("mq", "In-R", 8.2, 10.6, white))])
F = [P("1. Know it: start from a real sample", h2r), cap("A goal that starts from a feeling (“I want to be better at English”) has nowhere to go. A goal that starts from a sample does. Hand back one dated piece of student work from the fall: a writing sample, a recorded answer, a reading log. Ask one question: <i>What can you do here, and what can't you do yet?</i> Students answer in a sentence."),
     P("2. Aim it: one step, one domain, one date", h2r), P("Students choose a single domain and a single next step that a person could watch them do. “Write a paragraph with a reason and an example” is a step. “Get better at writing” is a wish. The step gets a date six to eight weeks away, which lands it near the ELPA21 window."),
     P("3. Show it: weekly evidence, kept by the student", h2r), P("Every Friday, students produce the same small thing: one minute of speech recorded on a phone, ten minutes of writing, a timed reading. Same task, same day, same conditions. They keep it in a folder or a notebook. Growth becomes visible only when two samples far apart sit side by side."),
     P("A classroom snapshot", h2r), P("A tenth-grade English class opens its September writing samples. A student reads her own: two sentences. She writes on a card: <i>Right now I can write two sentences about a reading. I can't yet explain my reason.</i> Her aim: <i>By February 26, I will write five sentences with a reason and an example.</i> Every Friday she writes for ten minutes and counts sentences. By the third Friday she is at four. Nobody had to tell her she was growing; the count did."),
     P("Keep the levels private", h2r), P("Students may know their ELPA21 domain levels, and the routine works better when they do. But levels and scores belong in a conversation or a folder, never on a wall. The goal goes public; the number stays private."),
     P("Try this tomorrow", h2r), P("Return one fall sample to each student. Ask for one <i>can</i> sentence and one <i>can't yet</i> sentence. That is the first move, and it takes eight minutes.")]
e = columns(c, F, 3, yt - 62, 44); e3 = LAST_ENDS[2]
if e3 > 170: pull(c, M + 2 * (C3 + GUT), e3 - 24, C3, "“The goal goes public; the number stays private.”", RUST, 13)
endpage(c, 4, "features")

# ---------------- 05 FEATURE: THREE SUPPORTS + GOAL CARD ----------------
runhead(c, "Teaching feature · 2 of 2", "The routine, differentiated")
display(c, M, H - 92, ["Same routine.", "Three supports."], size=34, color=NAVY)
sy = standfirst(c, M, H - 176, CW * .62, "Shared objective: describe current ability in one domain, state a dated next step, and name the evidence that will show it.")
pull(c, M + CW * .66, H - 92, CW * .34, "“A wish says better. A goal says what, by when, and how you'll know.”", RUST, 13)
y = H - 248
def support(c, y, kicker, title, body_, frame, h_, colr):
    rect(c, M, y - h_, CW, h_, MIST, r=3); rect(c, M, y - h_, 5, h_, colr)
    col(c, M + 16, y - h_ + 8, CW * .58, h_ - 16, [P(kicker.upper(), S("sk", "In-X", 6.8, 9.6, colr)), P(title, S("st", "Fr-B", 14, 16.5, NAVY, spaceAfter=3)), P(body_, bodyS)])
    col(c, M + CW * .62, y - h_ + 14, CW * .36, h_ - 24, [P("THE FRAME", S("fk", "In-X", 6.6, 9, colr)), Spacer(1, 3), P(frame, S("fr", "Fr-I", 11, 14, colr))])
    return y - h_ - 10
y = support(c, y, "Emerging · more guidance", "Choose from three", "Offer three ready-made steps for the domain, each with a picture: <i>say three sentences about my day; read a short text and find the main idea; write two sentences with and.</i> Students circle one, copy the frame, and record the first sample with a partner holding the phone.", "“Now I can ____. By ____, I will ____.”", 96, SLATE)
y = support(c, y, "Progressing · growing independence", "Write the step", "Students compare a fall sample with the ELPA21-style can-do list for their domain, find the first thing they can't yet do, and write their own step and evidence. They plan the Friday routine: what, how long, where the samples live.", "“Right now I can ____, but I can't yet ____. By ____, I will ____. I'll know because ____.”", 104, PINE)
y = support(c, y, "Extension · greater precision", "Measure the step", "Students choose a number that will show growth (sentences per paragraph, words per minute, “um” count in one minute), graph it each Friday, and write a two-sentence analysis of the trend at the end of each week.", "“My data show ____. One reason may be ____. Next week I will ____.”", 96, RUST)
gh = y - 44
rect(c, M, 44, C2 + 40, gh, NAVY, r=3); text(c, M + 12, 44 + gh - 18, "THE GOAL CARD  ·  COPY ONE FOR EVERY STUDENT", "In-X", 7, GOLDLT, track=1.2)
step_ = (gh - 34) / len(GOAL_FIELDS); gy = 44 + gh - 38
for _, lab, hint in GOAL_FIELDS:
    text(c, M + 12, gy, lab, "In-B", 8.6, white); text(c, M + 12, gy - 12, hint, "Fr-I", 8.8, GOLDLT)
    hline(c, M + 12, M + C2 + 28, gy - step_ + 12, HexColor("#5A64A8"), .7); gy -= step_
box(c, M + C2 + 40 + GUT, 44, C2 - 40, gh, "Teacher check", [P("If a student's step can't be watched or counted, ask: <i>What would I see you do?</i> Keep asking until the answer is an action. If the date is in May, pull it closer; six to eight weeks keeps the goal in sight.", bodyS)])
endpage(c, 5, "features")

# ---------------- 06 COVER STORY: THE COUNTDOWN 1 ----------------
yt = opener(c, lambda c, x, y, w, h: (dawn(c, x, y, w, h, seed=51, sunx=.85, peak=(.75, .7), walkers=False), staircase(c, x + M, y + 150, w * .58, h - 200)), "Cover story", ["The countdown."], "Six weeks before your district's ELPA21 window, give each week one domain, one routine and one coaching note. Students practice every domain every week; the focus moves.", size=44, h_=360)
cw6 = (CW - 2 * GUT) / 3; yy = yt - 6
for i, (wk, dom, routine, note_) in enumerate(COUNTDOWN):
    bx = M + (i % 3) * (cw6 + GUT); by = yy - (i // 3) * 138
    rect(c, bx, by - 130, cw6, 130, MIST, r=3); rect(c, bx, by - 30, cw6, 30, [SLATE, PINE, NAVY, RUST, PLUM, GOLDINK][i], r=3)
    text(c, bx + 10, by - 20, f"WEEK {wk}", "In-X", 7.4, GOLDLT, track=1.4); text(c, bx + cw6 - 10, by - 21, dom.upper(), "In-X", 8.6, white, "r", track=.8)
    col(c, bx + 10, by - 126, cw6 - 20, 92, [P(routine, S("cdr", "Fr-B", 11, 13, NAVY, spaceAfter=3)), P(note_, S("cdn", "In-R", 8.1, 10.7, INK))])
bh6 = yy - 2 * 138 - 52
rect(c, M, 44, CW, bh6, NAVY, r=3)
cdf = S("cdf", "In-R", 7.9, 10.5, white, spaceAfter=4); cdh = S("cdh", "In-X", 6.8, 9.6, GOLDLT, spaceAfter=3)
col(c, M + 12, 52, C2 - 18, bh6 - 18, [P("FIND YOUR DATE FIRST", cdh), P("Testing windows are set by the Mississippi Department of Education and scheduled by each district. Write your school's first test day here: ________________. Count back six Mondays and write the week numbers on your planner. Dates in this issue are planning examples, not the state calendar.", cdf)])
col(c, M + C2 + GUT + 6, 52, C2 - 18, bh6 - 18, [P("EVERY WEEK, EVERY DOMAIN", cdh), P("The focus domain gets the mini-lesson and the longest practice. The other three still get ten minutes each, so no skill goes quiet for a month. Friday is sample day: the same small task, saved with the date.", cdf)])
endpage(c, 6, "cover")

# ---------------- 07 COVER STORY: THE COUNTDOWN 2 ----------------
runhead(c, "Cover story · 2 of 2", "Coaching notes for every domain")
display(c, M, H - 92, ["Calm is a skill.", "Teach it too."], size=34, color=NAVY)
sy = standfirst(c, M, H - 176, CW * .64, "Students do their best on a computer test when the format is familiar, the task types are known and the adults around them sound calm. Here is what to say, what to practice and what to leave alone.")
pull(c, M + CW * .68, H - 92, CW * .32, "“Practice the format until it is boring. Boring is calm.”", RUST, 12.5)
CD = [P("What students see", h2), P("ELPA21 is taken on a computer with a headset. Listening items play audio; speaking items record the student's voice; writing is typed. Items appear one at a time, students can flag and return to items, and many task types use drag-and-drop, matching or selecting text. Use the state's practice test site so the screens look familiar."),
      P("Listening · coaching note", h2p), P("Teach students to read the question stem before pressing play when the screen allows it, and to listen for the speaker's purpose. Say: <i>Your job is not every word. Your job is the reason they are talking.</i>"),
      P("Reading · coaching note", h2p), P("“Read the question first” is the single most useful move. Then: find the paragraph, prove the answer, choose. Say: <i>If you can point to it, you can choose it.</i>"),
      P("Writing · coaching note", h2p), P("Typed answers lose marks to missing capitals and run-ons more than to vocabulary. Practice on a keyboard with spell-check off. Say: <i>Plan for two minutes. It saves you ten.</i>"),
      P("Speaking · coaching note", h2p), P("Students who answer in one word lose points they could have earned. Teach the three-part answer: <b>answer, reason, example</b>. Practice into a headset, because talking to a computer feels strange the first time. Say: <i>Talk to the microphone like it is a friend who is a little hard of hearing.</i>"),
      P("Accommodations", h2r), P("Provide only the accommodations listed for each student in their plan, and practice with them in January so they are familiar on test day. Check the current Mississippi testing accommodations manual; do not guess."),
      P("What to leave alone", h2r), BL(["Score predictions in front of students.", "“This test decides your future.” It does not, and they believe you.", "Last-minute new strategies. The countdown is for routines they already know."]),
      P("On the hub", h2), P("<b>Dress Rehearsal</b> (device check), <b>Teaching the ELPT</b> (special issue and workshop), the <b>Storm reading, writing, listening and speaking sets</b>, and <b>Read Your Roster</b> (the level decoder) all live at radan55.github.io/everyteacher.", bodyS)]
columns(c, CD, 2, sy - 20, 44); e2 = LAST_ENDS[1]
tx_ = M + C2 + GUT; top_ = e2 - 16
rows7 = [["WEEK", "DATES", "FOCUS", "DONE"]] + [[w_, "______ to ______", d_, "☐"] for w_, d_, _, _ in COUNTDOWN]
t7 = Table([[Paragraph(x, S("t7", "In-X" if r == 0 else "In-R", 6.8 if r == 0 else 8.2, 10.4, white if r == 0 else INK)) for x in row] for r, row in enumerate(rows7)], colWidths=[34, 92, C2 - 34 - 92 - 34, 34])
t7.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("LINEBELOW", (0, 1), (-1, -1), .5, RULE), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 5)]))
text(c, tx_, top_, "THE COUNTDOWN TRACKER", "In-X", 7, GOLDINK, track=1.4); _, th7 = t7.wrap(C2, 300); t7.drawOn(c, tx_, top_ - 8 - th7)
dy_ = top_ - 8 - th7 - 14
dark_box(c, tx_, 44, C2, dy_ - 44, "What to say on the first day back", [P("“Welcome back. In a few weeks you will show what you know in English: listening, speaking, reading and writing. You already know more than you did in August, and we are going to prove it to you. Every Friday you will make one small sample. By test week you will have six, and you will hear your own growth.”", S("fd", "Fr-I", 10, 13.6, white))])
endpage(c, 7, "cover")

# ---------------- 08 JANUARY WITH CARE ----------------
runhead(c, "January with care", "The month's dates")
display(c, M, H - 92, ["A goal, not", "a resolution."], size=34, color=NAVY)
sy = standfirst(c, M, H - 176, CW * .62, "Resolutions are promises about who we will be. Goals are plans about what we will do. January is full of both, and students from many places mark the new year at different times.")
rect(c, M + CW * .66, H - 92 - 150, CW * .34, 160, NAVY, r=3)
for i in range(4): pot(c, M + CW * .70 + 16 + i * 36, H - 92 - 140, s=.9, sprout=.3 + .23 * i, seed=i + 3)
col(c, M + CW * .66 + 10, H - 92 - 56, CW * .34 - 20, 60, [P("THE SHARED THREAD", S("sh", "In-X", 6.6, 9, GOLDLT)), P("Every culture marks a new beginning. Ask when, and how, before you assume January 1.", S("shb", "In-R", 7.8, 10.2, white))])
D = [P("Three questions first", h2)] + NL(["<b>Does the task assume a calendar?</b> Many families also celebrate a new year in February, March or the fall. “Describe a new beginning in your family” works for everyone.", "<b>Can a student share without exposing family details?</b> Offer a real or an imagined beginning. Both produce the same language.", "<b>Is the goal the student's own?</b> A resolution a teacher chooses is a rule. Let students pick the domain and the step."]) + [
     P("Two dates worth teaching", h2), P("<b>Martin Luther King Jr. Day, January 18, 2027.</b> A federal holiday on the third Monday of January, first observed in 1986. A fair task: students read a short, reliable biography and write three sentences about one goal Dr. King worked toward, using <i>wanted to</i>, <i>worked to</i> and <i>so that</i>."),
     P("<b>International Day of Education, January 24.</b> Proclaimed by the UN General Assembly in 2018. Students interview one adult about a teacher who helped them, then report back in two sentences with a past-to-present connector."),
     P("A new-beginnings inquiry · 20 minutes", h2), P("<b>Before:</b> students list ways their families mark a new beginning: a new year, a birthday, a first day, a move. <b>During:</b> pairs choose one and answer: When? Who? What do people do or eat? What do they hope for? <b>After:</b> one sentence per pair on the wall: <i>In my family, a new beginning means ____.</i>")]
columns(c, D, 2, H - 268, 262, x=M, w=CW)
rect(c, M, 44, CW, 208, CREAM, r=3)
text(c, M + 14, 236, "JANUARY AND EARLY FEBRUARY  ·  ONE LINE EACH  ·  VERIFY DATES LOCALLY; SOME FOLLOW LUNAR CALENDARS", "In-X", 6.8, GOLDINK, track=1.0)
rows = [("Jan 1", "New Year's Day", "The new year on the calendar most school schedules use."), ("Jan 6", "Día de Reyes", "Families in Mexico, Spain and beyond share a rosca, a sweet bread ring."), ("January", "National Mentoring Month", "A U.S. observance since 2002 that honors mentors of young people."), ("Jan 18", "Martin Luther King Jr. Day", "Federal holiday, third Monday of January; many schools close."), ("Jan 24", "International Day of Education", "UN observance proclaimed in 2018."), ("Feb 2", "Groundhog Day", "A U.S. folk tradition about how long winter lasts; good for predictions."), ("Feb 6", "Lunar New Year (2027)", "Tết in Vietnam and the Spring Festival in China and beyond; families gather."), ("Any day", "A student's own new beginning", "A first day in a new school is a new year too.")]
ry = 216
for d, n, s_ in rows:
    text(c, M + 14, ry, d, "In-B", 8, RUST); text(c, M + 70, ry, n, "In-S", 8.2, NAVY); text(c, M + 214, ry, s_, "In-R", 7.7, INK); hline(c, M + 14, W - M - 14, ry - 5, HexColor("#EADFC4")); ry -= 20
endpage(c, 8, "front")

# ---------------- 09 READING LAB: TEXT ----------------
yt = opener(c, window_room, "Reading lab · Original informational narrative", ["The Seed Library on", "the Second Floor"], SEED_DEK, size=34, h_=250)
text(c, M, yt - 10, "BEFORE YOU READ", "In-X", 6.8, GOLDINK, track=1.4)
col(c, M, yt - 56, CW, 42, [P(f"Numbers in brackets mark the sections. Read once for the story, then again to answer the questions on page 10. New words: <b>{SEED_WORDS}.</b> Reading goal: explain how the seed library grew and what made each step possible, using details from the text.", bodyS)])
story9 = S("story9", "In-R", 9.5, 13.3, INK, spaceAfter=4)
VI = lambda t: t.replace("đậu", "<font name='In-R'>đậu</font>").replace("cà chua", "<font name='In-R'>cà chua</font>")
ST = [cap(f"<b>[1]</b>&nbsp; {SEED[0]}", story9)] + [P(VI(f"<b>[{i + 2}]</b>&nbsp; {t}"), story9) for i, t in enumerate(SEED[1:])] + [
      Spacer(1, 4), P("<b>Quick glossary:</b> <i>frijol</i> = bean (Spanish); <i>card catalog</i> = a wooden cabinet libraries once used to hold index cards for every book; <i>germination test</i> = counting how many seeds sprout. Original text by EL Publishing; any resemblance to real schools or people is coincidental.", small)]
e = columns(c, ST, 2, yt - 66, 44)
e2_ = LAST_ENDS[1]
if e2_ > 120:
    lab_ = ["TOMATO", "BEAN", "OKRA", "PEPPER", "SQUASH", "CHILE", "CORN", "BASIL", "MELON", "ONION", "PEA", "KALE"]
    catalog(c, M + C2 + GUT + 10, 50, C2 - 20, min(e2_ - 66, 140), 4, 3, lab_)
endpage(c, 9, "labs")

# ---------------- 10 READING RESPONSE ----------------
runhead(c, "Reading lab · Response", "Pages 9–10")
display(c, M, H - 92, ["Notice. Explain. Prove."], size=32, color=NAVY)
sy = standfirst(c, M, H - 132, CW, "Use section numbers from page 9. Answer in a notebook or on separate paper. Explain your thinking to a partner before writing.")
A = [P("A / Build understanding", h2)] + NL(["What did Ana Lucía miss most, and why?", "What is a seed library? Use the librarian's explanation from section [3].", "What was the hard part of the proposal, and how was it solved?", "How did the agriculture class test the old seeds? What happened?", "Why did none of the sunflower seeds sprout?"]) + [
     P("B / Follow the growth", h2), P("Complete the chain with details from sections [2], [5] and [7]:", bodyS), P("<b>Beginning:</b> one envelope that said ____.<br/><b>The test:</b> ____ of ten beans sprouted.<br/><b>By March:</b> the library had lent ____ packets.<br/><b>October:</b> Ana Lucía returned an envelope that said ____.", S("ch", "In-R", 9.3, 13.4, INK, leftIndent=10, spaceAfter=4)),
     P("C / Read like a writer", h2)] + NL(["The author repeats the detail of writing the name and year <i>in pencil</i>. Find both places. Why might the author repeat it?", "Why do you think the article ends with a date instead of a sentence about feelings?"]) + [
     P("D / Make an inference", h2)] + NL(["The ninth grader taped a card to the cabinet himself. What does this show about the people in the seed library?", "The principal said yes “as long as every drawer was labeled clearly.” Why might that rule matter in a school with many languages?"]) + [
     P("E / Turn reading into action", h2), P("Choose one. Write 80–120 words.", bodyS), BL(["Write the three-part proposal Ana Lucía wrote: what it is, what it costs, who runs it.", "Write the label for one drawer in English and a home language, then a two-sentence planting tip."]),
     P("Language support", h2), P("<b>Start here:</b> “In section ____, the author says ____. This shows ____.”<br/><b>Build further:</b> “The library grew because ____. As a result, ____.”<br/><b>Stretch:</b> “Although the project started with ____, it became ____ when ____.”", S("ls", "In-R", 8.8, 12.4, INK))]
e = columns(c, A, 2, sy - 16, 150)
by = max(min(e - 14, H - 160), 150)
box(c, M, by - 100, C2, 100, "Check before you finish", [P("Circle the section number beside every answer. Underline one detail you used. If you wrote an opinion, point to the sentence in the text that supports it. Trade papers with a partner and read one answer aloud.", bodyS)], GOLDLT, GOLDINK)
dark_box(c, M + C2 + GUT, by - 100, C2, 100, "Know it · Aim it · Show it", [P("Reading goal check: Before reading, rate yourself 1–4 on <i>I can explain a sequence of events.</i> After, rate again and write one sentence of evidence: <i>I can now ____, because I ____.</i>", S("ncb", "In-R", 8.6, 11.4, white))])
endpage(c, 10, "labs")

# ---------------- 11 VOICE STUDIO: LISTENING ----------------
def studio(c, x, y, w, h):
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(x, y + h, x, y, (NIGHT, NAVYDK, HexColor("#2A2F6E")), extend=True)
    rnd = random.Random(5); cx0 = x + 40
    for i in range(int(w / 9)):
        hh = abs(math.sin(i * .37) * math.cos(i * .11)) * h * .42 + rnd.uniform(4, 16)
        cc = Color(.79, .64, .15, alpha=.55 + .4 * rnd.random()) if i % 7 else Color(.91, .64, .29, alpha=.9)
        c.setFillColor(cc); c.roundRect(cx0 + i * 9, y + h * .52 - hh / 2, 4, hh, 2, fill=1, stroke=0)
    mx, my = x + w * .8, y + h * .3
    c.setFillColor(HexColor("#C9CEEA")); c.roundRect(mx - 14, my, 28, 52, 14, fill=1, stroke=0)
    c.setFillColor(HexColor("#8A90B5"))
    for k in range(5): c.rect(mx - 10, my + 10 + k * 7, 20, 2, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#C9CEEA")); c.setLineWidth(3); c.line(mx, my, mx, my - 30); c.line(mx - 18, my - 30, mx + 18, my - 30)
    p = c.beginPath(); p.arc(mx - 22, my - 6, mx + 22, my + 38, 180, 180); c.drawPath(p, stroke=1, fill=0)
    c.restoreState()
yt = opener(c, studio, "Voice studio · Listening", ["Seventeen", "Fridays."], "Teacher-read script in two voices. Read it twice; students may take notes during the second reading. Original content, not an official test item.", size=40, h_=270)
scr = [P("Teacher script · Neighborhood Hour", h2p)] + [P(f"<b>{who}:</b> {line}") for who, line in RADIO]
Q = [P("Listen 1 / Purpose", h2)] + NL(["What is the main purpose of this interview?", "What does Tomás record, and how long is each recording?", "Why does he record on Fridays?"]) + [P("Listen 2 / Details", h2)] + NL(["How many recordings does he have?", "How many times did he say “um” in the first recording? In the newest?", "What two grammar changes does he notice?"]) + [P("After listening / Reflect", h2)] + NL(["Explain this idea in your own words: <i>You only see growth when you compare two recordings that are far apart.</i>", "What is Tomás's goal for the spring, and how will he know if he reached it?"])
col(c, M, 44, C2 + 10, yt - 54, scr); e2 = col(c, M + C2 + 10 + GUT, 44, C2 - 10, yt - 54, Q); vline(c, M + C2 + 10 + GUT / 2, 44, yt - 10, RULE)
by = max(min(e2 - 14, yt - 60), 140)
dark_box(c, M + C2 + 10 + GUT, by - 92, C2 - 10, 92, "Language support", [P("Emerging: hear the script three times; answer 1–3 with a partner. Progressing: answer all; add one sentence beginning <i>According to Tomás, ____.</i> Everyone: speakers pause after each turn so students can write.", S("lsb", "In-R", 8.4, 11, white))], PINE)
endpage(c, 11, "labs")

# ---------------- 12 VOICE STUDIO: SPEAKING ----------------
runhead(c, "Voice studio · Speaking", "Partner task")
display(c, M, H - 92, ["Sixty seconds.", "One goal. Your voice."], size=30, color=NAVY)
sy = standfirst(c, M, H - 168, CW, "Partner task: tell a classmate one goal for this semester, why it matters and how you will know you reached it. Plan, rehearse, deliver, and record Round 2 as your first Friday sample.")
y = sy - 22
for i, (n, t, s_, colr) in enumerate([("1", "PLAN", "Fill the goal card.", PINE), ("2", "REHEARSE", "Say it twice to a partner.", RUST), ("3", "DELIVER", "Sixty seconds, then one question.", NAVY)]):
    bx = M + i * (CW / 3); c.saveState(); c.setFillColor(colr); c.circle(bx + 16, y - 10, 13, fill=1, stroke=0); c.restoreState()
    text(c, bx + 16, y - 14, n, "In-X", 11, white, "c"); text(c, bx + 36, y - 7, t, "In-X", 8.6, NAVY, track=1); text(c, bx + 36, y - 19, s_, "In-R", 8.2, MUTED)
y -= 40
L2 = [P("The prompt", h2), P("“Describe one goal you have for this semester, in school or outside it. Explain why it matters to you, what you will do each week, and how you will know you reached it.”", S("pr", "Fr-I", 11.5, 15, NAVY, spaceAfter=6)),
      P("<b>More guidance:</b> read your goal card aloud, one line at a time, then try it without looking.", bodyS), P("<b>Growing independence:</b> add one obstacle you expect and what you will do about it.", bodyS),
      P("Round 1 / 45–60 seconds", h2), P("Speaker: talk. Listener: write the goal and the evidence in one sentence each. Swap."), P("Round 2 / Improve one move", h2), P("Repeat with one change: a clearer reason, a stronger example, or a future form from page 13. Say the change before you begin. Record this round."),
      P("Questions that keep talking going", h2), BL(["What will you do if you miss a week?", "Who could help you?", "What will be different in May if you reach it?"]),
      P("Planning card", h2), P("<b>GOAL:</b> This semester I am going to ____.<br/><b>WHY:</b> It matters to me because ____.<br/><b>EVERY WEEK:</b> Every ____, I will ____.<br/><b>EVIDENCE:</b> I will know I reached it when ____.<br/><b>OBSTACLE:</b> If ____, I will ____.", S("pc", "In-R", 9, 13.6, INK, leftIndent=4)),
      P("Feedback that helps", h2), P("Say: “Your clearest part was ____.” Then: “I wanted to know ____.” Name one thing to keep and one thing to add."),
      P("Teacher listening guide", h2), P("Listen for a complete goal (what, when, evidence), one future form (<i>will, going to</i>), and one purpose connector (<i>so that, because</i>). Note students who use all three; they are ready for the Extension on page 5.")]
e = columns(c, L2, 2, y, 150)
by = max(min(e - 14, y), 150)
dark_box(c, M, by - 80, CW, 80, "Save the growth", [P("Round 2 is the first Friday sample. Students save it with the date in the file name. In six weeks they record the same prompt and listen to both: <i>In January I ____. Now I ____.</i> That comparison is the evidence the routine on page 4 asks for.", wbody)], PINE)
endpage(c, 12, "labs")

# ---------------- 13 GRAMMAR ----------------
runhead(c, "Language workshop · Grammar", "Will · going to · so that")
display(c, M, H - 92, ["Now and next.", "The grammar of plans."], size=30, color=NAVY)
sy = standfirst(c, M, H - 168, CW, "A goal is a sentence about the future. Three structures carry most of the work: <i>will</i> + verb, <i>be going to</i> + verb, and <i>so that</i> for purpose.")
y = sy - 22; bw = (CW - 20) / 3
for i, (t, s_, colr) in enumerate([("WILL + VERB", "a promise or a decision made now", SLATE), ("BE GOING TO + VERB", "a plan already made", PINE), ("SO THAT · BY + TIME", "the purpose, and the deadline", RUST)]):
    bx = M + i * (bw + 10); rect(c, bx, y - 36, bw, 36, colr, r=3); text(c, bx + 10, y - 16, t, "In-X", 7.8, white, track=1); text(c, bx + 10, y - 28, s_, "In-R", 8, white)
y -= 48
G = [P("Read the difference", h2), P("<b>Going to:</b> Tomás <i>is going to</i> explain a lab without notes. (He already has the plan.)<br/><b>Will:</b> “If I miss a Friday, I <i>will</i> record on Monday.” (A promise, decided now.)<br/><b>So that:</b> He records every week <i>so that</i> he can hear the change. <b>By + time:</b> <i>By March</i>, he will be ready."),
     P("A / Choose the form", h2), NL(["Ana Lucía ____ (plant) the beans in a bucket. She bought the bucket yesterday.", "“That box is heavy. I ____ (help) you carry it.”", "The class tested the seeds ____ they could see which ones were still alive."]),
     P("B / Combine the ideas", h2), P("Join each pair with <i>so that</i> or <i>by</i>. Keep the meaning."), NL(["I will read every night. I want to read faster.", "Wilmer practiced slowly. He could play measure 37.", "I will finish my paragraph. The deadline is Friday."]),
     P("C / Apply it to your life", h2), P("Write three sentences about your semester: one with <i>going to</i>, one with <i>will</i>, one with <i>so that</i>. Underline the structure."),
     P("Teacher mini-lesson / 7 minutes", h2r), P("Write Tomás's two sentences side by side. Ask which one was planned and which one was decided on the spot. Then ask Spanish speakers how they say <i>I'm going to study</i>: <i>Voy a estudiar</i>, almost the same structure. Ask Vietnamese speakers: <font name='In-M'>sẽ</font> goes before the verb, like <i>will</i>. Compare: English often uses <i>going to</i> for plans and <i>will</i> for promises, but both are correct in many sentences."),
     P("Common mistakes to expect", h2r), BL(["<i>I will to study</i>: after <i>will</i>, the base verb with no <i>to</i>.", "<i>I going to study</i>: <i>going to</i> needs <i>am, is</i> or <i>are</i>.", "<i>so that</i> with no subject: <i>so that improve</i>. Ask: so that who does what?"]),
     P("D / Error hunt", h2), P("Find and fix the mistake in each sentence."), NL(["This semester I going to read twenty minutes a day.", "By May I will to write a strong paragraph.", "I practice every Friday so that improve my speaking."]),
     P("Spanish bridge", h2p), P("<b>going to</b> ≈ <i>ir a</i> + infinitivo (<i>voy a leer</i>) · <b>will</b> ≈ futuro (<i>leeré</i>) · <b>so that</b> = para que · <b>by March</b> = para marzo · <b>goal</b> = meta", S("sb", "In-R", 8.8, 12.4, PINE))]
columns(c, G, 2, y, 44)
fill_right(c, "Partner drill · will or going to?", [P("Partner A reads a situation; Partner B answers with the right form, then they swap.", S("fbx", "In-R", 8.6, 11.6, white, spaceAfter=3))] + NL(["You already bought the paint. (I'm going to paint my room.)", "The phone is ringing. (I'll get it!)", "Your plan for Saturday is written on the calendar.", "A friend drops her books.", "You signed up for the soccer team last week.", "Your teacher asks who can help after class."], S("fbn", "In-R", 8.6, 11.6, white, leftIndent=13, firstLineIndent=-13, spaceAfter=2)), PINE)
endpage(c, 13, "labs")

# ---------------- 14 VOCABULARY ----------------
runhead(c, "Language workshop · Vocabulary", "Six words that travel")
display(c, M, H - 92, ["Words that grow with you."], size=32, color=NAVY)
sy = standfirst(c, M, H - 132, CW, "Study the word, use it in a meaningful sentence, and compare it with your home language. Spanish is one optional bridge; invite other languages too.")
words = [("goal", "meta", "something you are working to do or reach", "My goal for this month is to ____."), ("progress", "progreso", "movement toward a goal (noun); to move forward (verb)", "I made progress in ____ when ____."), ("improve", "mejorar", "to become better, or to make something better", "I want to improve my ____ by ____."), ("evidence", "evidencia", "facts or examples that show something is true", "My evidence is ____."), ("strategy", "estrategia", "a plan or method for reaching a goal", "One strategy that helps me is ____."), ("achieve", "lograr", "to succeed in doing something after effort", "By May, I will achieve ____.")]
y = sy - 26
for i, (w_, sp, d, fr) in enumerate(words):
    bx = M + (i % 3) * (C3 + GUT); by = y - (i // 3) * 92
    rect(c, bx, by - 82, C3, 82, MIST, r=3); rect(c, bx, by - 82, C3, 3, GOLD)
    text(c, bx + 10, by - 20, w_, "Fr-B", 15, NAVY); text(c, bx + 10, by - 32, sp, "Fr-I", 10, PINE)
    col(c, bx + 10, by - 78, C3 - 20, 42, [P(d, S("wd", "In-R", 8.2, 10.6, MUTED, spaceAfter=3)), P(fr, S("wf", "In-M", 8.2, 10.6, RUST))])
yy = y - 2 * 92 - 10
V = [P("A / Word-family builder", h2), P("Fill the family. The first one is done."), P("<b>improve</b> → improvement (n.) → improved (adj.)<br/><b>achieve</b> → ____ (n.) → ____ (adj.: an ____ goal)<br/><b>evidence</b> → ____ (adj.: it was ____ that she grew)<br/><b>strategy</b> → ____ (adj.: a ____ plan)", S("wfb", "In-R", 9, 13.4, INK, leftIndent=6, spaceAfter=5)),
     P("B / Meaning detective", h2), NL(["<i>Progress</i> can be a noun or a verb, and the stress moves: <b>PRO</b>-gress (noun), pro-<b>GRESS</b> (verb). Say both. Find another word that does this (try <i>record</i> or <i>present</i>).", "<i>Lograr</i> and <i>achieve</i> are not cognates. Which word on this page has a cognate that could fool you? (Hint: <i>evidente</i> means obvious.)"]),
     P("C / Use it with purpose", h2), P("Write a five-sentence paragraph about your goal card using at least four words from this page. Underline them."),
     P("D / Know it, aim it, show it", h2), P("Choose <b>evidence</b>. Know it: say it in your home language. Aim it: is your word used in science, in court, or both? Show it: write one school sentence (<i>The data are evidence that ____</i>) and one sentence about your own growth."),
     P("Say it", h2), P("Clap the syllables: GOAL, im·PROVE, EV·i·dence, STRAT·e·gy, a·CHIEVE. Stress falls on the capital syllable. Partners listen for it.", bodyS)]
columns(c, V, 2, yy, 44)
endpage(c, 14, "labs")

# ---------------- 15 STORY ----------------
yt = opener(c, practice_room, "Literary lens · Original fiction", ["Slow Is How", "Fast Happens"], STORY_DEK, size=40, h_=250)
SL = []
for num_, t in STORY:
    t2 = (f"<b>{num_}</b>&nbsp; " + t) if num_ else t
    SL.append(cap(t2, S("story1", "In-R", 9.2, 12.9, INK, spaceAfter=4)) if num_ == "1" else P(t2, S("story2", "In-R", 9.2, 12.9, INK, spaceAfter=3.5)))
SL += [Spacer(1, 4), P("<b>Glossary:</b> <i>measure</i> = a small section of written music; <i>sixteenth notes</i> = very fast notes; <i>valve</i> = a key on a trumpet; <i>metronome</i> = a device that clicks a steady beat (60 = sixty clicks a minute). <i>Despacio se va lejos</i> = Slowly, you go far. Original story by EL Publishing.", small)]
columns(c, SL, 3, yt - 14, 44)
endpage(c, 15, "labs")

# ---------------- 16 ANALYSIS ----------------
runhead(c, "Literary lens · Analysis", "Slow Is How Fast Happens")
display(c, M, H - 92, ["Read it twice.", "Watch the numbers."], size=30, color=NAVY)
sy = standfirst(c, M, H - 168, CW, "The story is told in four numbered parts. Use the part numbers in every answer.")
AN = [P("A / Understand the story", h2)] + NL(["What problem does Wilmer have in part 1?", "What does Mr. Delacroix ask him to do, and what is the rule for moving the dial?", "What does Wilmer discover when he plays at 60?", "What happens in English class in part 3?", "What does Wilmer give the freshman at the end, and why?"]) + [
      P("B / Character change", h2), P("Complete the chart with evidence from the text.", bodyS), P("<b>At the start, Wilmer thinks</b> slow practice is ____ (part 1, quote).<br/><b>In the middle, he notices</b> ____ (part 2).<br/><b>At the end, he believes</b> ____ (part 4, what he does).", S("cc", "In-R", 9.2, 13.4, INK, leftIndent=8, spaceAfter=4)),
      P("C / Author's craft", h2)] + NL(["The numbers 60, 72, 88, 100, 104, 108, 112 appear on the corner of the page. Why does the author show the numbers instead of telling us Wilmer improved?", "Find the simile in part 1 (a comparison using <i>like</i>). What does it help you see?", "The title and the grandmother's saying mean almost the same thing. Explain the connection."]) + [
      P("D / Theme", h2), P("Which statement best describes a theme? Choose one and support it with two details.", bodyS), BL(["Talent matters more than practice.", "Careful, patient practice leads to real improvement.", "Teachers should not give students metronomes."]),
      P("E / Make a connection", h2), P("Wilmer slows down when he speaks in English class (part 3). Write 60–100 words: When could slowing down help you in English? Use one detail from the story and one example from your life."),
      P("Language support", h2), P("<b>Start:</b> “In part ____, Wilmer ____. This shows ____.”<br/><b>Build:</b> “At first Wilmer ____, but later he ____ because ____.”<br/><b>Stretch:</b> “The author uses ____ to show that ____.”", S("ls2", "In-R", 8.8, 12.4, INK))]
e = columns(c, AN, 2, sy - 16, 140)
by = max(min(e - 14, sy - 16), 140)
rect(c, M, by - 96, CW, 96, NAVY, r=3); metronome(c, W - M - 50, by - 88, .9)
col(c, M + 14, by - 88, CW - 120, 80, [P("THE CLASSROOM METRONOME", S("cm", "In-X", 6.8, 9.6, GOLDLT)), Spacer(1, 4), P("Try the story's strategy with speaking. Students read one paragraph aloud at a slow, steady pace with a metronome app set to 60, one word per click. Then 72, then 88. Ask: <i>At which speed were you clearest? Which mistakes could you hear at 60 that you could not hear at 88?</i>", S("cmb", "In-R", 8.8, 11.8, white))])
endpage(c, 16, "labs")

# ---------------- 17 WRITING WORKSHOP ----------------
runhead(c, "Writing workshop", "A letter to your May self")
display(c, M, H - 92, ["Dear May me."], size=40, color=NAVY)
sy = standfirst(c, M, H - 132, CW * .62, "Students write a sealed letter to the person they will be in May: where they are now, what they will do, and what they hope to read when they open it. It is a goal, a time capsule and a writing sample in one.")
rect(c, M + CW * .66, sy - 6, CW * .34, H - 92 - sy + 18, CREAM, r=3)
ex_, ey_ = M + CW * .66 + 18, sy + 10
c.saveState(); c.setFillColor(white); c.setStrokeColor(GOLDINK); c.setLineWidth(.8); c.rect(ex_, ey_, CW * .34 - 36, 76, fill=1, stroke=1)
p = c.beginPath(); p.moveTo(ex_, ey_ + 76); p.lineTo(ex_ + (CW * .34 - 36) / 2, ey_ + 34); p.lineTo(ex_ + CW * .34 - 36, ey_ + 76); c.drawPath(p, stroke=1, fill=0)
c.setFillColor(RUST); c.circle(ex_ + (CW * .34 - 36) / 2, ey_ + 36, 9, fill=1, stroke=0); c.restoreState()
text(c, ex_ + (CW * .34 - 36) / 2, ey_ + 33, "M", "Fr-X", 9, white, "c")
text(c, ex_ + 6, ey_ + 8, "TO BE OPENED IN MAY 2027", "In-B", 6, GOLDINK, track=1)
WW = [P("The model letter", h2), P("<i>Dear May me,<br/>Right now it is January, and I can write about four sentences before I get stuck. My teacher says my ideas are good, but I forget to explain why. This semester I am going to write for ten minutes every Friday and count my sentences. I will use</i> because <i>in every paragraph so that my reader understands my reason. I am a little nervous about the ELPA21 writing test, but I have a plan. When you open this, I hope you are writing paragraphs without thinking about it. If not, keep going. Slow is how fast happens.<br/>From, January me</i>", S("ml", "Fr-R", 10, 14, INK, spaceAfter=6)),
      P("The four parts", h2)] + NL(["<b>Right now:</b> one honest sentence about what you can do, and one about what you can't do yet.", "<b>The plan:</b> what you will do, how often and for how long (use <i>going to</i> and <i>will</i>).", "<b>The feeling:</b> one sentence about how you feel, and why.", "<b>The hope:</b> what you hope May you can do, and a message if the goal isn't reached yet."]) + [
      P("Frames by support level", h2), P("<b>Emerging:</b> “Now I can ____. I can't yet ____. Every ____, I will ____. I feel ____. In May, I hope ____.”<br/><b>Progressing:</b> “Right now ____, but ____. This semester I am going to ____ so that ____. When you read this, I hope ____.”<br/><b>Extension:</b> Add a short paragraph that predicts one obstacle and explains how you will handle it.", S("fbs", "In-R", 8.8, 12.4, INK, spaceAfter=5)),
      P("Process · 3 short sessions", h2), P("<b>Day 1:</b> read the model, mark the four parts, fill the goal card (page 5). <b>Day 2:</b> draft by hand or typed, 15 minutes. <b>Day 3:</b> partner check, final copy, seal the envelope, write <i>To be opened in May 2027</i> and the student's name. The teacher keeps the envelopes unopened."),
      P("Checklist", h2), BL(["Greeting and closing (<i>Dear ____, From ____</i>).", "One <i>going to</i>, one <i>will</i>, one <i>so that</i> or <i>because</i>.", "Capital letters, end punctuation, one paragraph per part.", "It sounds like you."]),
      P("Privacy note", h2r), P("These letters are private. Do not read them aloud, grade them for content, or display them. Score only a typed copy the student chooses to share, with the rubric on page 24.", bodyS)]
columns(c, WW, 2, sy - 22, 44)
fill_right(c, "Keeping the envelopes", [P("Store the sealed letters in one box with the class name and <i>Open in May 2027</i> on the lid. In May, hand them back unopened and give students ten quiet minutes. Then one prompt: <i>What did January you get right? What surprised you?</i> Students who reached the goal write the evidence; students who didn't write the next step. Both are growth.", S("kp", "In-R", 8.7, 11.8, white))], RUST)
endpage(c, 17, "labs")

# ---------------- 18 VISUAL LITERACY: DAYLIGHT ----------------
def decl(n): return -23.44 * math.cos(2 * math.pi / 365 * (n + 10))
def dl_min(lat, n): return daylight_hours(lat, decl(n)) * 60
LAT_L = 31.69; START = -10  # day index: Dec 21 = -10 (Jan 1 = 0)
SER = [(n, dl_min(LAT_L, n)) for n in range(-10, 79)]
SER_C = [(n, dl_min(10.5, n)) for n in range(-10, 79)]
def at(n): return round(dl_min(LAT_L, n))
J1, F1, F28, M20 = at(0), at(31), at(58), at(78); D21 = at(-10)
def hm(m): return f"{int(m // 60)} h {int(round(m % 60))} min"
runhead(c, "Writing & data · Visual literacy", "The daylight comes back")
display(c, M, H - 92, ["The light is", "already growing."], size=32, color=NAVY)
sy = standfirst(c, M, H - 168, CW * .64, "The shortest day of the year was December 21. Since then, every day in Laurel has been a little longer than the one before. The graph shows how much, and why growth you can't feel day to day is easy to see across two months.")
gx, gy, gw, gh_ = M + 30, sy - 230, CW - 50, 190
rect(c, M, gy - 34, CW, gh_ + 56, MIST, r=3)
lo, hi = 9 * 60 + 30, 12 * 60 + 30
def gxp(n): return gx + gw * (n + 10) / 88
def gyp(m): return gy + gh_ * (m - lo) / (hi - lo)
for m in range(lo, hi + 1, 30):
    hline(c, gx, gx + gw, gyp(m), RULE, .5); text(c, gx - 6, gyp(m) - 3, f"{m // 60}:{m % 60:02d}", "In-R", 6.6, MUTED, "r")
for n, lab in [(-10, "Dec 21"), (0, "Jan 1"), (31, "Feb 1"), (59, "Mar 1"), (78, "Mar 20")]:
    vline(c, gxp(n), gy, gy + gh_, RULE, .5); text(c, gxp(n), gy - 12, lab, "In-S", 7, NAVY, "c")
for ser, colr, w_ in [(SER_C, GOLD, 1.8), (SER, NAVY, 2.6)]:
    c.saveState(); c.setStrokeColor(colr); c.setLineWidth(w_); p = c.beginPath(); p.moveTo(gxp(ser[0][0]), gyp(ser[0][1]))
    for n, m in ser[1:]: p.lineTo(gxp(n), gyp(m))
    c.drawPath(p, stroke=1, fill=0); c.restoreState()
for n, m in [(0, J1), (31, F1), (58, F28)]:
    c.saveState(); c.setFillColor(RUST); c.circle(gxp(n), gyp(m), 3.4, fill=1, stroke=0); c.restoreState()
    tw_ = c.stringWidth(hm(m), "In-B", 7.2); rect(c, gxp(n) + 4, gyp(m) - 19, tw_ + 8, 12, white, r=2); text(c, gxp(n) + 8, gyp(m) - 15, hm(m), "In-B", 7.2, RUST)
text(c, gx + 4, gy + gh_ - 12, "HOURS OF DAYLIGHT, SUNRISE TO SUNSET (CALCULATED)", "In-X", 6.6, GOLDINK, track=1.2)
rect(c, gx + gw - 170, gy + 10, 10, 3, NAVY); text(c, gx + gw - 154, gy + 8, "Laurel, Mississippi (31.7° N)", "In-R", 7, INK)
rect(c, gx + gw - 170, gy + 24, 10, 3, GOLD); text(c, gx + gw - 154, gy + 22, "Caracas, Venezuela (10.5° N)", "In-R", 7, INK)
VL = [P("A / Read the graph", h2)] + NL([f"About how much daylight did Laurel have on January 1?", "On which date shown does Laurel have the most daylight?", "About how many minutes of daylight does Laurel gain between January 1 and February 1?", "Which city's line is flatter? What does that tell you about daylight near the equator?"]) + [
      P("B / Explain the pattern", h2), P("Earth's axis is tilted about 23.5 degrees. After the December solstice, the Northern Hemisphere slowly tilts back toward the sun. Explain in two sentences why the gain is <b>small at first and faster in February</b>. Use the words <i>tilt</i> and <i>gradually</i>.", body),
      P("C / Connect to growth", h2), P("A student says, “I practiced all January and I don't feel any better.” Use the graph to write a three-sentence reply. Begin: <i>Day to day, the change is small, but ____.</i>", body),
      P("Language support", h2), P("“The graph shows ____.” · “Between ____ and ____, daylight increases by about ____ minutes.” · “Compared with Laurel, Caracas ____.” · “This suggests that ____.”", S("vls", "In-R", 8.8, 12.4, INK)),
      P("Data note", h2r), P("Times are calculated from latitude for a flat horizon and rounded; local weather and hills change what you see. The method is in Sources (page 33).", bodyS)]
columns(c, VL, 2, gy - 46, 44); e2 = LAST_ENDS[1]
if e2 > 140: dark_box(c, M + C2 + GUT, 44, C2, e2 - 58, "Try it with your own data", [P("Students graph their own Friday samples the same way: dates across the bottom, the count up the side (sentences, words per minute, “um”s per minute). After four Fridays they write one sentence about the slope: <i>My line is rising / flat / falling, which means ____.</i>", wbody)], PINE)
endpage(c, 18, "labs")

# ---------------- 19 COMMUNITY: THE GOAL WALL ----------------
def goal_wall(c, x, y, w, h, seed=27):
    rect(c, x, y, w, h, HexColor("#2A2F5E")); rnd = random.Random(seed)
    cols_ = [PINE, RUST, GOLD, PLUM, SLATE, EMBER, SKY2]; cw, ch = 62, 44; n = int((w - 20) // (cw + 12)); rows = max(1, int((h - 20) // (ch + 14)))
    for r in range(rows):
        for k in range(n):
            cx = x + 14 + k * (cw + 12) + rnd.uniform(-3, 3); cy = y + h - 14 - (r + 1) * (ch + 14) + rnd.uniform(-2, 2)
            c.saveState(); c.translate(cx + cw / 2, cy + ch / 2); c.rotate(rnd.uniform(-4, 4)); c.setFillColor(Color(0, 0, 0, alpha=.14)); c.rect(-cw / 2 + 2, -ch / 2 - 2, cw, ch, fill=1, stroke=0)
            c.setFillColor(white); c.rect(-cw / 2, -ch / 2, cw, ch, fill=1, stroke=0); colr = rnd.choice(cols_); c.setFillColor(colr); c.rect(-cw / 2, ch / 2 - 7, cw, 7, fill=1, stroke=0)
            c.setFillColor(HexColor("#B9B5C9"))
            for j in range(2): c.rect(-cw / 2 + 6, ch / 2 - 15 - j * 6, cw * rnd.uniform(.45, .8), 2.2, fill=1, stroke=0)
            done = rnd.randint(1, 6)
            for j in range(6):
                c.setFillColor(colr if j < done else HexColor("#E4E2EE")); c.circle(-cw / 2 + 8 + j * 9, -ch / 2 + 8, 3, fill=1, stroke=0)
            c.restoreState()
yt = opener(c, goal_wall, "Community · Student publishing", ["The Goal Wall."], "Goals go public, scores stay private. A wall of student goal cards, each with six dots for six Fridays, turns a quiet routine into a class that cheers for each other.", size=44, h_=260)
GW = [P("Build it in one class period", h2), cap("Each student copies one sentence from their goal card onto a colored index card: <i>By February 26, I will ____.</i> Underneath, they draw one small picture of the step. Along the bottom edge they draw six empty circles, one for each Friday of the countdown. The cards go up by domain: a listening column, a speaking column, a reading column, a writing column."),
      P("Every Friday", h2), P("After the sample, students fill one circle on their own card. They do not need to say anything. A full row of circles is the evidence; a row with gaps is a conversation for the teacher, privately, at the desk."),
      P("Three rules", h2)] + NL(["<b>No levels, no scores, no grades on the wall.</b> ELPA21 levels and test results are private student information. The card shows the goal and the effort, nothing more.", "<b>Students choose what to write.</b> A student may keep a goal private and put up a card that says only the domain.", "<b>Celebrate the dots, not the finish.</b> On the last Friday, the class reads the wall together and every student names one card that is not their own."]) + [
      P("Sample cards (invented)", h2), BL(["<i>By February 26, I will answer a speaking question with a reason and an example.</i>", "<i>By February 19, I will read a page of my science book and write the main idea in one sentence.</i>", "<i>By March 5, I will write a paragraph with five sentences and the word because.</i>"]),
      P("For the hallway", h2), P("A class that wants a bigger audience can make a hallway version with domains as columns and no names at all, only the goal sentences. Visitors read a wall of plans written by English learners, which is a message on its own."),
      P("Name it in every language", h2), P("Add the word <i>goal</i> at the top of the wall in every home language in the class. Students write their own. (Spanish: <i>meta</i>.)", bodyS)]
columns(c, GW, 2, yt - 10, 44); e2 = LAST_ENDS[1]
if e2 > 230:
    cx_, cw_, ch_ = M + C2 + GUT + 14, C2 - 28, min(170, e2 - 90)
    cy_ = 44 + (e2 - 44 - ch_) / 2 - 6
    c.saveState(); c.translate(cx_ + cw_ / 2, cy_ + ch_ / 2); c.rotate(-2.5)
    c.setFillColor(Color(0, 0, 0, alpha=.12)); c.rect(-cw_ / 2 + 4, -ch_ / 2 - 4, cw_, ch_, fill=1, stroke=0)
    c.setFillColor(white); c.setStrokeColor(RULE); c.rect(-cw_ / 2, -ch_ / 2, cw_, ch_, fill=1, stroke=1)
    c.setFillColor(RUST); c.rect(-cw_ / 2, ch_ / 2 - 16, cw_, 16, fill=1, stroke=0)
    c.setFillColor(white); c.setFont("In-X", 7.4); c.drawString(-cw_ / 2 + 10, ch_ / 2 - 11, "SPEAKING")
    c.setFillColor(GOLD); c.circle(cw_ / 2 - 12, ch_ / 2 + 2, 5, fill=1, stroke=0)
    pp = Paragraph("By February 26, I will answer a speaking question with a reason and an example.", S("gwc", "Fr-I", 13, 16.5, NAVY)); _, ph_ = pp.wrap(cw_ - 24, 200); pp.drawOn(c, -cw_ / 2 + 12, ch_ / 2 - 26 - ph_)
    for j in range(6):
        c.setFillColor(RUST if j < 3 else HexColor("#E4E2EE")); c.circle(-cw_ / 2 + 18 + j * 22, -ch_ / 2 + 18, 7, fill=1, stroke=0)
    c.setFont("In-R", 6.6); c.setFillColor(MUTED); c.drawRightString(cw_ / 2 - 10, -ch_ / 2 + 15, "3 of 6 Fridays")
    c.restoreState()
    text(c, cx_, 50, "A SAMPLE CARD AFTER THREE FRIDAYS (INVENTED)", "In-B", 6.4, MUTED, track=1)
endpage(c, 19, "community")

# ---------------- 20 FAMILY PAGE ----------------
runhead(c, "Community · Family page", "English · Español")
display(c, M, H - 92, ["Welcome back.", "Bienvenidos de nuevo."], size=30, color=NAVY)
sy = standfirst(c, M, H - 168, CW, "Copy this page for families. The English and Spanish say the same thing. Teachers: add your school's test dates and your contact information before sending.")
EN = [P("Dear families,", S("fh", "Fr-B", 12, 15, NAVY, spaceAfter=4)),
      P("A new semester has begun. In the next few weeks, your child will take the ELPA21, a yearly test that shows how well English learners listen, speak, read and write in English. It is not a test your child passes or fails, and it does not decide whether your child moves to the next grade. It helps the school plan the right support and decide when your child is ready to leave English learner services."),
      P("How you can help at home", h2)] + NL(["<b>Sleep.</b> Keep a regular bedtime, especially during test week.", "<b>Talk in your home language every day.</b> Strong thinking in any language helps English grow.", "<b>Read together for 20 minutes</b>, in any language.", "<b>Ask three questions after school:</b> What did you learn? What was hard? What will you do tomorrow?", "<b>Ask to see your child's goal card.</b> Ask what they practice every Friday."]) + [
      P("Our test dates: ____________  ·  Questions: ____________", S("fd1", "In-B", 8.6, 12, RUST))]
ES = [P("Estimadas familias:", S("fh2", "Fr-B", 12, 15, PINE, spaceAfter=4)),
      P("Comenzó un nuevo semestre. En las próximas semanas, su hijo o hija tomará el ELPA21, un examen anual que muestra qué tan bien los estudiantes que aprenden inglés escuchan, hablan, leen y escriben en inglés. No es un examen que se aprueba o se reprueba, y no decide si su hijo pasa al siguiente grado. Ayuda a la escuela a planear el apoyo adecuado y a decidir cuándo su hijo está listo para dejar los servicios para estudiantes de inglés."),
      P("Cómo puede ayudar en casa", h2p)] + NL(["<b>El sueño.</b> Mantenga una hora fija para dormir, sobre todo la semana del examen.", "<b>Hablen en su idioma todos los días.</b> Pensar bien en cualquier idioma ayuda a que crezca el inglés.", "<b>Lean juntos 20 minutos</b>, en cualquier idioma.", "<b>Haga tres preguntas después de la escuela:</b> ¿Qué aprendiste? ¿Qué fue difícil? ¿Qué vas a hacer mañana?", "<b>Pida ver la tarjeta de metas de su hijo.</b> Pregúntele qué practica cada viernes."]) + [
      P("Fechas del examen: ____________  ·  Preguntas: ____________", S("fd2", "In-B", 8.6, 12, RUST))]
y20 = sy - 18
col(c, M, 236, C2, y20 - 236, EN); col(c, M + C2 + GUT, 236, C2, y20 - 236, ES); vline(c, M + C2 + GUT / 2, 236, y20, RULE)
rect(c, M, 44, CW, 180, CREAM, r=3)
text(c, M + 14, 206, "FAMILY INTERVIEW  ·  ENTREVISTA FAMILIAR", "In-X", 7, GOLDINK, track=1.4)
FI = [("Tell me about a time you learned something hard.", "Cuéntame de una vez que aprendiste algo difícil."), ("How long did it take?", "¿Cuánto tiempo te tomó?"), ("What helped you keep going?", "¿Qué te ayudó a seguir adelante?"), ("What advice would you give me this semester?", "¿Qué consejo me darías para este semestre?")]
fy = 186
for i, (en, es) in enumerate(FI):
    text(c, M + 14, fy, f"{i + 1}.", "In-X", 9, RUST); text(c, M + 30, fy, en, "In-S", 8.8, NAVY); text(c, M + 30, fy - 12, es, "Fr-I", 9, PINE); fy -= 30
col(c, M + 14, 52, CW - 28, 22, [P("<b>Student:</b> ask in any language, then report back in English with two sentences: <i>My ____ learned ____. It took ____, and ____ helped.</i>", S("fis", "In-R", 8.4, 11, INK))])
endpage(c, 20, "community")

# ---------------- 21 TEACHER DESK: 90-MINUTE BLOCK ----------------
runhead(c, "Teacher desk · The 90-minute block", "January, any day")
display(c, M, H - 92, ["Ninety minutes,", "four lanes, one goal."], size=30, color=NAVY)
sy = standfirst(c, M, H - 168, CW, "One block plan for the whole countdown. The domain station changes each week (page 6); everything else stays the same, so students spend their energy on English, not on new routines.")
rows = [["TIME", "SEGMENT", "WHAT HAPPENS", "NEWCOMER", "EMERGING", "PROGRESSING", "CHALLENGE"],
        ["0–10", "Goal check", "Students reread their goal card and write today's one step.", "Picture card; point to the step", "Frame: “Today I will ____.”", "Write the step + time", "Write the step + a measure"],
        ["10–25", "Mini-lesson", "Grammar or vocabulary from pages 13–14, modeled and practiced aloud.", "Gesture + picture words", "Choral practice, frames", "Partner practice", "Explain the rule to a partner"],
        ["25–55", "The lab", "Reading, listening or literary lab from this issue, by lane.", "Read-aloud with pictures (K–12 pages)", "Section A–B with support", "Sections A–D", "All + E, independent"],
        ["55–75", "Domain station", "This week's countdown domain, in the test format, on devices.", "Headset practice with a partner", "One task type, modeled", "Two task types", "Timed, full set"],
        ["75–85", "Friday sample / talk", "Fri: record or write the sample. Mon–Thu: partner talk on the goal.", "Say two sentences", "Planning card", "60-second talk", "Talk + feedback"],
        ["85–90", "Exit", "One sentence: what I practiced, and one dot on the goal wall (Fri).", "Draw + one word", "Frame", "Sentence", "Sentence + next step"]]
tdata = [[Paragraph(x, S("bk", "In-X" if r == 0 else ("In-B" if ci < 2 else "In-R"), 6.6 if r == 0 else 7.8, 8.8 if r == 0 else 10, white if r == 0 else INK)) for ci, x in enumerate(row)] for r, row in enumerate(rows)]
bt = Table(tdata, colWidths=[34, 62, 128, (CW - 224) / 4, (CW - 224) / 4, (CW - 224) / 4, (CW - 224) / 4])
bt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("BACKGROUND", (0, 1), (1, -1), MIST), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), .5, RULE), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6), ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
_, bth = bt.wrap(CW, 500); bt.drawOn(c, M, sy - 18 - bth); yy = sy - 18 - bth - 16
BK = [P("Why the routine stays still", h2), P("In the weeks before a big test, novelty costs attention. When students know exactly what happens at minute 55, they spend that minute on the task. Keep the segments, change the content."),
      P("Grouping", h2), P("Lanes are flexible and change by domain. A student can be Progressing in speaking and Emerging in writing. Regroup on Monday of each countdown week using the latest Friday sample, not last year's score."),
      P("Devices", h2), P("The domain station runs on the same devices and headsets students will test on whenever possible. Ten minutes of headset practice a day is worth more than one long session the week before."),
      P("If you have 50 minutes", h2), P("Keep the goal check (5), the mini-lesson (10), the domain station (25) and the exit (5). Run the lab on alternate days. Friday's sample replaces the station.", bodyS)]
col(c, M, 44, C2, yy - 44, BK[:4]); col(c, M + C2 + GUT, 44, C2, yy - 44, BK[4:]); vline(c, M + C2 + GUT / 2, 44, yy, RULE)
endpage(c, 21, "planner")

# ---------------- 22 FIFTEEN LESSONS ----------------
runhead(c, "Teacher desk · Fifteen lessons", "Weeks of Jan 4, Jan 11 and Jan 19")
display(c, M, H - 92, ["Fifteen lessons."], size=36, color=NAVY)
sy = standfirst(c, M, H - 136, CW, "Three weeks, five lessons each. Martin Luther King Jr. Day falls on Monday, January 18, so week three runs Tuesday to Friday: combine lessons 11 and 12, or move lesson 15 to January 25. Adjust to your district calendar.")
WK = [("WEEK 1 · KNOW IT", "Jan 4–8", SLATE, ["Welcome back. The editor's letter + a fall sample returned. One <i>can</i> and one <i>can't yet</i> sentence (p. 4).", "Reading lab: The Seed Library, first read, sections 1–4 (p. 9).", "Reading lab: sections 5–7, response A–B (p. 10). Vocabulary, six words (p. 14).", "Goal card (p. 5). Grammar mini-lesson: will / going to (p. 13).", "Friday sample #1: the 60-second goal talk, Round 2 recorded (p. 12). Build the Goal Wall (p. 19)."]),
      ("WEEK 2 · AIM IT", "Jan 11–15", PINE, ["Countdown week 6: device and headset check. Grammar B–D (p. 13).", "Listening: Seventeen Fridays, two readings, questions (p. 11).", "Literary lens: Slow Is How Fast Happens, parts 1–2 (p. 15).", "Story parts 3–4 and analysis A–C (p. 16). The classroom metronome.", "Friday sample #2. Insert Reading A–B (insert pp. 1–2)."]),
      ("WEEK 3 · SHOW IT", "Jan 19–22", RUST, ["(Tue) Countdown week 5: listening. Insert listening, scripts from the key (insert p. 3). Story analysis D–E.", "Writing workshop: model letter and the four parts (p. 17). Draft.", "Visual literacy: the daylight graph (p. 18). Insert writing (insert p. 4).", "Letter final copy, sealed. Insert speaking (insert p. 5).", "Friday sample #3. Student check (p. 23) and rubric (p. 24). Send the family page (p. 20)."])]
cw3 = (CW - 2 * GUT) / 3; ty_ = sy - 18
for i, (t, d, colr, ls) in enumerate(WK):
    x_ = M + i * (cw3 + GUT); rect(c, x_, ty_ - 40, cw3, 40, colr, r=3)
    text(c, x_ + 10, ty_ - 17, t, "In-X", 7.8, white, track=1); text(c, x_ + 10, ty_ - 31, d, "In-S", 8, GOLDLT)
    ly_ = ty_ - 50
    for k, l in enumerate(ls):
        n_ = i * 5 + k + 1; para = Paragraph(l, S("ls15", "In-R", 9.2, 12.6, INK)); _, ph = para.wrap(cw3 - 34, 200)
        rect(c, x_, ly_ - ph - 22, cw3, ph + 22, MIST if k % 2 == 0 else white, r=2)
        text(c, x_ + 8, ly_ - 19, str(n_), "Fr-X", 15, colr); para.drawOn(c, x_ + 30, ly_ - 11 - ph); ly_ -= ph + 26
dark_box(c, M, 44, CW, 80, "Planning notes", [P("Every lesson ends with the exit sentence and, on Fridays, a dot on the Goal Wall. The ELPA21 insert (pages 35–42) slots into weeks 2 and 3 as the domain station. Countdown weeks 4 to 1 continue after this issue: repeat the block on page 21 with the next domain each week, and use the Storm practice sets on the hub for new material.", wbody)])
endpage(c, 22, "planner")

# ---------------- 23 STUDENT CHECK ----------------
runhead(c, "Check & rubric · Student check", "Can you explain a plan?")
display(c, M, H - 92, ["Can you explain", "a plan?"], size=32, color=NAVY)
sy = standfirst(c, M, H - 168, CW * .7, "Read Daniela's goal statement. Answer the questions. Then write your own. About 30 minutes.")
para = Paragraph(CHECK_TEXT, S("chk", "Fr-R", 11, 15.6, INK)); _, ph = para.wrap(CW - 28, 300)
rect(c, M, sy - 22 - ph, CW, ph + 16, CREAM, r=3); para.drawOn(c, M + 14, sy - 14 - ph); yy = sy - 34 - ph
CK = [P("Part 1 / Choose the best answer", h2)]
for i, (stem, opts, ans, _) in enumerate(CHECK_MC):
    CK.append(P(f"<b>{i + 1}.</b>&nbsp; {stem}", S("ckq", "In-S", 8.8, 11.6, INK, spaceBefore=4, spaceAfter=1, keepWithNext=1)))
    CK += [P(f"<font name='In-B'>{chr(65 + k)}</font>&nbsp; {o}", S("cko", "In-R", 8.4, 10.8, INK, leftIndent=26, firstLineIndent=-12)) for k, o in enumerate(opts)]
CK += [P("Part 2 / Short answer", h2)] + NL(["Rewrite Daniela's goal as one sentence that begins <i>By March, I will ____.</i>", "Daniela says she <i>used to</i> write short answers. Write one sentence about something you <i>used to</i> do in English and what you do <i>now</i>."], S("cknl", "In-R", 8.8, 12, INK, leftIndent=13, firstLineIndent=-13, spaceAfter=3)) + [
       P("Part 3 / Your plan", h2), P("Write a paragraph of five to seven sentences about your own goal. Include where you are now, your step, how often you will practice, your evidence, and one <i>so that</i> or <i>because</i>. Use the rubric on page 24 to check it.", S("ckp", "In-R", 8.8, 12, INK))]
columns(c, CK, 2, yy, 44); e2 = LAST_ENDS[1]
lx_ = M + C2 + GUT; ly_ = e2 - 20
while ly_ > 56: hline(c, lx_, lx_ + C2, ly_, RULE, .6); ly_ -= 20
endpage(c, 23, "planner")

# ---------------- 24 RUBRIC + GROWTH LOG ----------------
runhead(c, "Check & rubric · Rubric and growth log", "Score the sample, keep the log")
display(c, M, H - 92, ["One rubric.", "Six Fridays."], size=32, color=NAVY)
sy = standfirst(c, M, H - 168, CW, "Use the rubric for the Part 3 paragraph, the letter (if shared) and any Friday writing or speaking sample. Score the same rows every time so students can compare.")
rr = [["", "1 · BEGINNING", "2 · DEVELOPING", "3 · SECURE", "4 · EXTENDING"],
      ["Meaning", "Goal is unclear or missing.", "Goal is stated but vague (“get better”).", "Goal is specific: what and by when.", "Goal, deadline and a reason that persuades."],
      ["Plan & evidence", "No plan or evidence.", "A plan or evidence, not both.", "A weekly plan and a way to know it worked.", "Plan, evidence and a measure (a number to track)."],
      ["Structure", "Words or phrases.", "Simple sentences; some errors block meaning.", "Complete sentences with <i>will / going to</i>; errors do not block meaning.", "Varied sentences with <i>so that, because, if</i>; few errors."],
      ["Vocabulary", "Everyday words only.", "One or two words from page 14.", "Three words from page 14, used correctly.", "Precise academic words beyond the page."]]
rdata = [[Paragraph(x, S("rb", "In-X" if (r == 0 or ci == 0) else "In-R", 6.8 if r == 0 else 8, 9 if r == 0 else 10.6, white if r == 0 else (NAVY if ci == 0 else INK))) for ci, x in enumerate(row)] for r, row in enumerate(rr)]
rt = Table(rdata, colWidths=[76] + [(CW - 76) / 4] * 4)
rt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("BACKGROUND", (0, 1), (0, -1), MIST), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), .5, RULE), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7), ("LEFTPADDING", (0, 0), (-1, -1), 6)]))
_, rth = rt.wrap(CW, 400); rt.drawOn(c, M, sy - 16 - rth); yy = sy - 16 - rth - 22
text(c, M, yy, "MY GROWTH LOG  ·  ONE ROW EVERY FRIDAY", "In-X", 7.4, GOLDINK, track=1.4)
lg = [["FRIDAY", "DATE", "MY SAMPLE (WHAT I DID)", "MY NUMBER", "ONE SENTENCE: WHAT I NOTICE"]] + [[str(i), "", "", "", ""] for i in range(1, 7)]
ldata = [[Paragraph(x, S("lg", "In-X" if r == 0 else "In-B", 6.6 if r == 0 else 9, 9, white if r == 0 else NAVY)) for x in row] for r, row in enumerate(lg)]
lt = Table(ldata, colWidths=[46, 62, 170, 62, CW - 340], rowHeights=[18] + [30] * 6)
lt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), PINE), ("GRID", (0, 0), (-1, -1), .5, RULE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 6)]))
_, lth = lt.wrap(CW, 400); lt.drawOn(c, M, yy - 10 - lth); yy = yy - 10 - lth - 14
box(c, M, 44, C2, yy - 44, "How to score fast", [P("Score one row per sample, not all four, on busy Fridays. Rotate: Meaning in week 1, Plan and evidence in week 2, and so on. The full rubric is for the Part 3 paragraph and the last Friday.", bodyS)], GOLDLT, GOLDINK)
dark_box(c, M + C2 + GUT, 44, C2, yy - 44, "Student self-check", [P("Before handing in, students score themselves on one row and circle the number. Where their score and yours differ by two, talk for one minute. That conversation is the lesson.", wbody)])
endpage(c, 24, "planner")

# ---------------- 25 ANSWER KEY 1 ----------------
keyh = S("keyh", "In-X", 7.6, 10, NAVY, spaceBefore=7, spaceAfter=2, keepWithNext=1)
keyb = S("keyb", "In-R", 8.3, 11.2, INK, spaceAfter=2)
keym = S("keym", "In-R", 8.1, 11, PINE, spaceAfter=3, leftIndent=8)
def K(title, items, move):
    out = [P(title.upper(), keyh)] + [P(t, keyb) for t in items]
    if move: out.append(P(f"<b>Next move:</b> {move}", keym))
    return out
runhead(c, "Answer keys · 1 of 2", "Pages 10–14")
display(c, M, H - 92, ["Answer keys."], size=34, color=NAVY)
sy = standfirst(c, M, H - 132, CW, "Sample answers. Accept any answer that is supported by the text and makes the thinking clear; each section ends with a next teaching move.")
K1 = K("Reading lab response · page 10", ["<b>A1</b> Her grandmother's garden [1]; she grew up with it, and her grandmother saved seeds her whole life [2].", "<b>A2</b> A collection where people borrow seeds in the spring, grow the plants and return new seeds from the harvest in the fall [3].", "<b>A3</b> The cost. She found an old card catalog with sixty drawers in a storage room, and the principal let her use it [4].", "<b>A4</b> Ten seeds from each envelope on a wet paper towel for a week, then they counted. Nine of the ten 2025 beans sprouted [5].", "<b>A5</b> They had been roasted [6].", "<b>B</b> <i>frijol, 2025</i> · nine · two hundred · <i>frijol, 2027</i>.", "<b>C1</b> Sections [2] and [7]. It shows Ana Lucía now does exactly what her grandmother did; the tradition continues in a new place.", "<b>C2</b> The date shows the cycle starting again, and lets readers feel the ending for themselves.", "<b>D1</b> Mistakes are welcome; the group is friendly enough to laugh together.", "<b>D2</b> Clear labels in several languages let every family use the library."], "if answers list events without causes, model one <i>because / so</i> chain from section [4] to section [5].") + \
     K("Listening · page 11", ["<b>1</b> To show how Tomás tracks his speaking growth with weekly recordings.", "<b>2</b> One minute, answering <i>What did I learn this week?</i>", "<b>3</b> He is most tired on Fridays; if he sounds better tired, he is really better.", "<b>4</b> Seventeen. <b>5</b> Twenty-two; four.", "<b>6</b> In September he used only the present tense; now he uses <i>used to</i> and <i>going to</i>.", "<b>7</b> Week-to-week change is too small to notice; samples far apart show it.", "<b>8</b> To explain a science lab without notes; his recordings will show it."], "if students miss 5, replay only that turn and have them write the two numbers before answering.")
K2_ = K("Grammar · page 13", ["<b>A1</b> is going to plant (already planned) <b>A2</b> will help / 'll help (decided now) <b>A3</b> so that.", "<b>B1</b> I will read every night so that I can read faster. <b>B2</b> Wilmer practiced slowly so that he could play measure 37. <b>B3</b> I will finish my paragraph by Friday.", "<b>D1</b> This semester I <b>am going to</b> read… <b>D2</b> By May I <b>will write</b>… <b>D3</b> …so that <b>I can</b> improve my speaking."], "for students who still write <i>will to</i>, cross out <i>to</i> in three sentences together and read them aloud.") + \
      K("Vocabulary · page 14", ["<b>A</b> achievement, achievable · evident · strategic.", "<b>B1</b> REC-ord / re-CORD; PRES-ent / pre-SENT. <b>B2</b> <i>evidence</i>: Spanish <i>evidente</i> means obvious, not proven.", "<b>C–D</b> Accept any paragraph that uses four words correctly; check that <i>evidence</i> names something you could show."], "add <i>progress / progress</i> to the speaking warm-up: students say the noun, then the verb.")
columns(c, K1 + K2_, 2, sy - 14, 44)
endpage(c, 25, "planner")

# ---------------- 26 ANSWER KEY 2 ----------------
runhead(c, "Answer keys · 2 of 2", "Pages 16–32")
K3 = K("Literary lens analysis · page 16", ["<b>A1</b> He can't play measures 33–40; it falls apart at measure 37 (part 1).", "<b>A2</b> Play the passage perfectly at 60 three times in a row, then move up one notch, not two.", "<b>A3</b> He was pressing the third valve a little too late in measure 37 (part 2).", "<b>A4</b> He slows down while speaking, uses <i>although</i> correctly, and Ms. Haddad understands all of it.", "<b>A5</b> The metronome, and the advice; he passes the strategy on.", "<b>B</b> “Sixty is too slow… It sounds like a funeral” → slow practice lets him hear mistakes hiding in the noise → he gives the metronome away and says “Start at sixty.”", "<b>C1</b> The numbers show gradual, uneven progress, including a setback, without the narrator telling us. <b>C2</b> “like a stack of plates”: the passage collapses all at once. <b>C3</b> Both say that patience is the fastest road.", "<b>D</b> “Careful, patient practice leads to real improvement,” supported by the numbers and the concert."], "have students track a second detail that changes (how Wilmer talks in class) and compare it with the numbers.") + \
     K(f"Visual literacy · page 18", [f"<b>A1</b> About {hm(J1)}. <b>A2</b> March 20. <b>A3</b> About {F1 - J1} minutes ({hm(J1)} to {hm(F1)}).", "<b>A4</b> Caracas. Near the equator, daylight changes very little during the year.", "<b>B</b> The Northern Hemisphere tilts back toward the sun gradually; the change in daylight is slowest right after the solstice and speeds up toward the March equinox.", "<b>C</b> Sample: “Day to day, the change is small, but across a month it adds up, like the daylight from January to February.”"], "ask students to read one value off the graph aloud with the units every time.")
K4 = K("Student check · page 23", ["<b>1</b> B <b>2</b> A <b>3</b> B <b>4</b> B <b>5</b> C <b>6</b> A and C (both needed for the point).", "<b>Part 2, 7</b> Sample: “By March, I will write a paragraph of five sentences with a reason and an example.”", "<b>Part 2, 8</b> Any correct <i>used to / now</i> pair.", "<b>Part 3</b> Score with the rubric on page 24; a 3 in every row is the target for most students."], "students who miss 2 or 6 reread the first and last sentences and underline every number and time word.") + \
     K("K–12 edition · pages 30–32", ["<b>K–2</b> It sprouts on day five; at the end the child says, “I can see that I grew.”", "<b>3–5</b> Ten seeds on a wet towel for a week; nine sprouted. Before: one envelope and no garden; now: a seed library that families share.", "<b>6–8</b> The club records one minute every Friday; members compare the first and newest recording in March. Their main finding: they could not hear change week to week, only across months."], None) + [
     P("ELPA21 INSERT", keyh), P("The insert's own two-page key (insert pages 6–7) has the answers, the listening scripts and the scoring notes.", keyb)]
col(c, M, 44, C2, H - 60 - 44, K3); e4 = col(c, M + C2 + GUT, 44, C2, H - 60 - 44, K4); vline(c, M + C2 + GUT / 2, 44, H - 56, RULE)
if e4 > 150: dark_box(c, M + C2 + GUT, 44, C2, e4 - 60, "Scoring notes", [P("Short answers earn credit for the idea plus one detail from the text. Grammar is scored only on the grammar pages; everywhere else, accept errors that do not block meaning. A student who answers in a home language first and then in English has shown the thinking; give the point and coach the English.", wbody)])
endpage(c, 26, "planner")

# ---------------- 27 EVERY CLASSROOM: ELA ----------------
runhead(c, "Every classroom · ELA standards", "For every general-education teacher")
display(c, M, H - 92, ["Every activity", "is also ELA."], size=32, color=NAVY)
sy = standfirst(c, M, H - 168, CW * .66, "Every lab in this issue also teaches the Mississippi College- and Career-Readiness Standards for English Language Arts, so a classroom teacher can use it as core instruction and an EL teacher can show the alignment in a lesson plan.")
xr = [["ACTIVITY", "PAGE", "GRADES 9–10", "GRADES 3–8 MATCH"],
      ["Reading lab: sequence and cause in an informational narrative", "9–10", "RI.9-10.1, RI.9-10.3", "RI.3.3, RI.5.3, RI.7.3"],
      ["Literary lens: character change, theme, figurative language", "15–16", "RL.9-10.2, RL.9-10.3, RL.9-10.4", "RL.3.3, RL.5.2, RL.7.2"],
      ["Listening: interview, details and main idea", "11", "SL.9-10.2", "SL.3.2, SL.5.2, SL.7.2"],
      ["Speaking: 60-second goal talk with feedback", "12", "SL.9-10.4, SL.9-10.6", "SL.3.4, SL.5.4, SL.7.4"],
      ["Grammar: will, going to, so that", "13", "L.9-10.1", "L.3.1, L.5.1, L.7.1"],
      ["Vocabulary: word families, stress, false friends", "14", "L.9-10.4, L.9-10.6", "L.3.4, L.5.4, L.7.4"],
      ["Writing: a letter to your May self", "17", "W.9-10.4, W.9-10.10", "W.3.4, W.5.4, W.7.4"],
      ["Visual literacy: reading a line graph", "18", "RST.9-10.7", "RI.4.7, RI.6.7"],
      ["Student check: explain a plan in a paragraph", "23", "W.9-10.2, W.9-10.4", "W.3.2, W.5.2, W.7.2"]]
xd = [[Paragraph(x, S("xr", "In-X" if r == 0 else ("In-S" if ci == 0 else "In-R"), 6.6 if r == 0 else 8, 8.8 if r == 0 else 10.2, white if r == 0 else INK)) for ci, x in enumerate(row)] for r, row in enumerate(xr)]
xt = Table(xd, colWidths=[CW * .42, 40, CW * .27, CW * .58 - 40 - CW * .27])
xt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), SKY2), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, MIST]), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), .5, RULE), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 6)]))
_, xth = xt.wrap(CW, 500); xt.drawOn(c, M, sy - 16 - xth); yy = sy - 16 - xth - 18
text(c, M, yy, "EIGHT WHOLE-CLASS ELA ACTIVITIES  ·  10 MINUTES OR LESS  ·  ANY SUBJECT, ANY TEXT", "In-X", 7, GOLDINK, track=1.2)
acts = [("Sample to goal", "Return one old sample; students write one <i>can</i> and one <i>can't yet</i> sentence."), ("Read the question first", "Before any reading, students read the questions and underline the task word."), ("Answer, reason, example", "Every discussion answer has three parts. Post the frame."), ("Word family wall", "Add one family a week: <i>improve, improvement, improved.</i>"), ("Slow read at 60", "Partners read a paragraph aloud at one word per click, then faster."), ("Before and after", "Students compare a paragraph from September with one from today."), ("Data sentence of the day", "Project any graph. Everyone writes: <i>The graph shows ____.</i>"), ("Dear May me", "A three-sentence version of the letter for your subject.")]
aw = (CW - 3 * 8) / 4; ah = (yy - 10 - 44 - 8) / 2
for i, (t, d) in enumerate(acts):
    ax = M + (i % 4) * (aw + 8); ay = yy - 10 - (i // 4 + 1) * ah - (i // 4) * 8
    rect(c, ax, ay, aw, ah, MIST, r=3); rect(c, ax, ay + ah - 3, aw, 3, SKY2)
    text(c, ax + 8, ay + ah - 18, str(i + 1), "Fr-X", 14, SKY2)
    col(c, ax + 8, ay + 6, aw - 16, ah - 28, [P(t, S("at", "In-B", 9.2, 11.6, NAVY, spaceAfter=3)), P(d, S("ad", "In-R", 8.8, 11.8, INK))])
endpage(c, 27, "every")

# ---------------- 28 EVERY SUBJECT ----------------
runhead(c, "Every classroom · Every subject", "One goal-and-evidence move each")
display(c, M, H - 92, ["One move", "for every subject."], size=32, color=NAVY)
sy = standfirst(c, M, H - 168, CW * .66, "English learners spend most of their day outside the EL classroom. Here is one way each subject can use the know it, aim it, show it routine in January, with the language support built in.")
subs = [("Mathematics", "The error log. Students sort last semester's mistakes by type and choose one to fix. Frame: <i>My most common error is ____. This week I will ____.</i> Evidence: the same problem type, solved correctly, on Friday."),
        ("Science", "Run the seed library's germination test as a real lab: ten seeds, a wet towel, a week, a count. Students write a claim with evidence: <i>The data show ____, so ____.</i>"),
        ("Social studies", "Before Martin Luther King Jr. Day, students read a short biography and record one goal and one strategy from the Civil Rights Movement, with <i>worked to</i> and <i>so that</i>."),
        ("English language arts", "Slow Is How Fast Happens works in any English class. Pair it with a quickwrite: a skill you learned slowly, and what helped."),
        ("Physical education & health", "A personal fitness goal with a weekly measure (laps, minutes, steps). Students say the goal in a sentence before they start: <i>Today I am going to ____.</i>"),
        ("Fine arts & music", "The metronome method from the story: one hard passage, slow and perfect, one notch at a time. Students log the tempo like Wilmer."),
        ("Career & technical education", "A six-Friday portfolio: one photo or sample of the skill each week, with a one-sentence caption using a new technical word."),
        ("World languages", "Cognate hunters: students set a goal to find and verify ten cognates and two false friends, then teach one to the class."),
        ("Special education & inclusion", "A picture goal card with three choices and a visual tracker. Co-teachers share one goal across both settings so the evidence is collected in both.")]
cw_ = (CW - 2 * GUT) / 3; sh = 116; yy = sy - 18
for i, (t, d) in enumerate(subs):
    sx_ = M + (i % 3) * (cw_ + GUT); sy_ = yy - (i // 3) * (sh + 10)
    rect(c, sx_, sy_ - sh, cw_, sh, MIST, r=3); rect(c, sx_, sy_ - sh, 4, sh, [RUST, PINE, PLUM, NAVY, SLATE, GOLDINK, SKY2, EMBER, PINE][i])
    col(c, sx_ + 12, sy_ - sh + 6, cw_ - 20, sh - 12, [P(t, S("sbt", "Fr-B", 11.5, 13.5, NAVY, spaceAfter=3)), P(d, S("sbd", "In-R", 8.7, 11.6, INK))])
yy -= 3 * (sh + 10)
dark_box(c, M, 44, CW, yy - 44, "Five moves for every teacher in January", NL(["<b>Post the language objective</b> beside the content objective, and read it aloud.", "<b>Give one sentence frame</b> for the main thing students must say or write today.", "<b>Wait five seconds</b> after a question before calling on anyone.", "<b>Let the home language in for planning</b>, then ask for the answer in English.", "<b>Say one calm sentence about the test:</b> “You are ready for this, and we will practice together.”"], S("fm", "In-R", 8.7, 11.8, white, leftIndent=13, firstLineIndent=-13, spaceAfter=2)), SKY2)
endpage(c, 28, "every")

# ---------------- 29 K–12: OVERVIEW ----------------
runhead(c, "K–12 edition · Overview", "The same routine, every grade")
display(c, M, H - 92, ["Every grade.", "Same routine."], size=34, color=NAVY)
sy = standfirst(c, M, H - 176, CW * .64, "Know it, aim it, show it works in kindergarten and in chemistry. What changes is the text, the sentence the student carries, and how much of the goal the teacher writes for them. The next three pages give each band its own reading, language target, activities and five-lesson week.")
pull(c, M + CW * .68, H - 92, CW * .32, "“A kindergartner points to a picture of the step. A senior graphs it. It is the same move.”", RUST, 12.5)
rows = [["BAND", "THE TEXT", "KNOW IT", "AIM IT", "SHOW IT (the sentence)", "GROWTH SAMPLE"],
        ["K–2", "The Little Bean (p. 30), about 110 words, read aloud", "Point to what I can do: a picture card", "Teacher offers two picture steps; child chooses", "“Now I can ____.”", "A drawing + one spoken sentence, before and after"],
        ["3–5", "The Seed Drawer (p. 31), about 210 words", "Circle what I can do on a short can-do list", "Copy one step and a date onto the card", "“Before, I ____. Now I ____.”", "Three sentences, dictated or written, every Friday"],
        ["6–8", "The Friday Recording Club (p. 32), about 260 words, article", "Compare a fall sample with a can-do list", "Write a step, a date and the evidence", "“I am going to ____ so that ____.”", "A one-minute recording + a paragraph"],
        ["9–12", "The Seed Library (p. 9), Slow Is How Fast Happens (p. 15)", "Name the gap from a dated sample", "Step, date, measure", "“By ____, I will ____. My data show ____.”", "Paragraph, letter, check (pp. 17, 23)"]]
tdata = [[Paragraph(x, S("k12", "In-X" if r == 0 else "In-R", 6.8 if r == 0 else 8, 9 if r == 0 else 10.4, white if r == 0 else INK)) for x in row] for r, row in enumerate(rows)]
kt = Table(tdata, colWidths=[40, (CW - 40) * .2, (CW - 40) * .17, (CW - 40) * .19, (CW - 40) * .22, (CW - 40) * .22])
kt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("BACKGROUND", (0, 1), (0, -1), MIST), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), .5, RULE), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("FONTNAME", (0, 1), (0, -1), "In-X")]))
_, kh = kt.wrap(CW, 400); kt.drawOn(c, M, sy - 18 - kh); yy = sy - 18 - kh - 14
OV = [P("What stays the same in every band", h2), BL(["The goal starts from real evidence, not a feeling.", "The step is something a person could watch the student do.", "The sample is the same small task every Friday, saved with the date.", "Levels and scores stay private; goals and effort can be public."]),
      P("What changes", h2), P("<b>How much the teacher does.</b> In K–2 the teacher offers two picture steps; by 6–8 students write their own; by 9–12 they measure and graph. <b>The length of the text.</b> About 110 words read aloud, then 210, 260, and the full features. <b>The sentence.</b> From <i>Now I can</i> to <i>My data show</i>."),
      P("ELPA21 grade bands", h2), P("ELPA21 reports in K, 1, 2–3, 4–5, 6–8 and 9–12. The pages here are grouped K–2, 3–5 and 6–8 for planning. Kindergarten and first grade students take the test with more teacher support; check your district's administration guidance for each grade."),
      P("Elementary and middle school teachers", h2r), P("The Elementary Newcomer Kit, the Picture Dictionary issues and Storm Studio: Elementary Edition on the hub pair with these pages.", bodyS)]
columns(c, OV, 2, yy, 44)
fill_right(c, "Start on Monday in any grade", NL(["Pull one fall sample for every student: a drawing, a sentence, a recording.", "Show it back. Ask: <i>What can you do now?</i>", "Offer two steps (K–2) or a short list (3–8). Students choose.", "Pick the Friday task and keep it the same for six weeks.", "Put the goal on the wall without levels or scores."], S("fbn2", "In-R", 8.6, 11.6, white, leftIndent=13, firstLineIndent=-13, spaceAfter=2)), EMBER)
endpage(c, 29, "k12")

# ---------------- 30 K–2 ----------------
runhead(c, "K–12 edition · Kindergarten to grade 2", "Read aloud · picture support")
display(c, M, H - 92, ["K–2: The", "Little Bean."], size=32, color=NAVY)
sy = standfirst(c, M, H - 172, CW * .62, "An original read-aloud with a repeating line, six picture words, one sentence to carry and a bean in a cup. Kindergarten: say and draw. Grades 1–2: say, draw and write the sentence.")
rect(c, M + CW * .66, sy - 2, CW * .34, H - 92 - sy + 2, NAVY, r=3)
for i in range(3): pot(c, M + CW * .70 + 20 + i * 44, sy + 6, s=1.0, sprout=.15 + .4 * i, seed=i + 9)
col(c, M + CW * .66 + 10, H - 92 - 40, CW * .34 - 20, 40, [P("THE SENTENCE TO CARRY", S("k2s", "In-X", 6.6, 9, GOLDLT)), P("“Now I can ____.”", S("k2sb", "Fr-I", 11, 13.5, white))])
K2 = [P("The read-aloud · about 110 words", h2), P("<b>The Little Bean</b>", S("k2t", "Fr-B", 12, 14, NAVY, spaceAfter=3)),
      P("Abuela gives me a bean. It is small and brown. “Plant it,” she says. I put it in a cup of dirt. I give it water. I wait. Day one: nothing. Day two: nothing. Day three: nothing. I am sad. Day five: a tiny green hook! Day seven: two leaves. Day ten: it is taller than my hand. Every day it grows a little. I cannot see it grow. But I can see that it grew. I am like my bean. Every day I learn a little English. I cannot see it. But I can see that I grew!", S("k2r", "Fr-R", 10.6, 15, INK, spaceAfter=5)),
      P("Read it twice. The second time, children say the repeating line with you: <i>Day ____: nothing.</i>", bodyS),
      P("Six picture words", h2), P("<b>bean · cup · dirt · water · leaf · grow.</b> Show a picture for each. Children say the word in any language they know, then in English. Point and say: <i>This is a ____.</i>", body),
      P("Talk about it", h2), NL(["Who gives the child the bean?", "What happens on day five?", "Why is the child sad on day three?", "What can you do now that you could not do in August? (Any answer is right.)"]),
      P("The bean in a cup", h2), P("Plant one bean per child in a clear cup so the roots show. Every Friday, children draw the bean and say one sentence: <i>Now my bean has ____.</i> Then one about themselves: <i>Now I can ____.</i>", body),
      P("Draw and write", h2), P("Fold a paper in half. Left: <i>Before</i>, a drawing of something hard. Right: <i>Now</i>, the same thing, done. Under it, the carried sentence. Grade 2: add <i>because</i>.", body),
      P("Five short lessons", h2), P("<b>1</b> Read-aloud + picture words. <b>2</b> Second read + talk questions. <b>3</b> Plant the beans; the picture goal card (two choices). <b>4</b> Draw and write. <b>5</b> Friday: draw the bean, say both sentences; first dot on the class goal wall.", body),
      P("Family note (send home)", h2p), P("<i>This week we read a story about a bean that grows a little every day. Ask your child: What can you do now? They may answer in any language.</i> (Spanish: <i>Esta semana leímos un cuento sobre un frijol que crece un poco cada día. Pregúntele a su hijo o hija: ¿Qué puedes hacer ahora? Puede contestar en cualquier idioma.</i>)", bodyS)]
columns(c, K2, 2, sy - 14, 44)
fill_right(c, "The picture goal card", [P("Fold an index card. Draw two choices on the front; the child circles one and you write the date on the back.", S("fbx", "In-R", 8.6, 11.6, white, spaceAfter=3)), P("<b>Choice A:</b> a speech bubble · <i>I will say a whole sentence.</i><br/><b>Choice B:</b> a small book · <i>I will read a little book to a friend.</i><br/><b>Choice C:</b> a pencil · <i>I will write my name and one word.</i>", S("fbx", "In-R", 8.6, 11.6, white, spaceAfter=3)), P("Each Friday the child colors one bean on the card.", S("fbx", "In-R", 8.6, 11.6, white, spaceAfter=3))], NAVY)
endpage(c, 30, "k12")

# ---------------- 31 GRADES 3–5 ----------------
runhead(c, "K–12 edition · Grades 3–5", "Before / now · a goal card")
display(c, M, H - 92, ["3–5: The Seed Drawer."], size=32, color=NAVY)
sy = standfirst(c, M, H - 132, CW * .62, "An original reading at about a fourth-grade level, a <i>before / now</i> language target, six words with a home-language column, a simple goal card and a five-lesson week.")
rect(c, M + CW * .66, sy - 2, CW * .34, H - 92 - sy + 2, PINE, r=3)
catalog(c, M + CW * .66 + 20, sy + 52, CW * .34 - 40, H - 92 - sy - 62, 4, 3, ["BEAN", "TOMATO", "OKRA", "CHILE", "SQUASH", "CORN", "PEA", "MELON", "BASIL", "ONION", "KALE", "PEPPER"])
col(c, M + CW * .66 + 10, sy + 6, CW * .34 - 20, 40, [P("THE SENTENCE TO CARRY", S("k5s", "In-X", 6.6, 9, GOLDLT)), P("“Before, I ____. Now I ____.”", S("k5sb", "Fr-I", 11, 13.5, white))])
G5 = [P("The reading · about 210 words", h2), P("<b>The Seed Drawer</b>", S("k5t", "Fr-B", 12, 14, NAVY, spaceAfter=3)),
      P("Ana Lucía had one envelope of bean seeds from her grandmother, but she had no garden. Her apartment did not have a yard. The school librarian had an idea. “Some libraries lend seeds,” he said. “You borrow seeds in the spring. You plant them. In the fall, you bring back new seeds from your plants.” Ana Lucía found an old wooden cabinet with sixty little drawers. She and her classmates labeled every drawer in English, Spanish and Vietnamese. Then they asked a question: are old seeds still alive? They put ten seeds on a wet paper towel and waited one week. Nine of the ten seeds sprouted! Before, Ana Lucía had one envelope and no garden. Now the school has a seed library, and families share seeds with each other. In October, Ana Lucía opened drawer 12 and put in a new envelope from her own beans.", S("k5r", "Fr-R", 10.2, 14.4, INK, spaceAfter=5)),
      P("Understand", h2), NL(["What was Ana Lucía's problem at the beginning?", "How did the class test the old seeds? What happened?", "Before, Ana Lucía had ____. What is true now?"]),
      P("Language target · before / now", h2), P("Find the two sentences in the reading that start with <i>Before</i> and <i>Now</i>. Ask: which word tells about the past? Which tells about today? How do you say them at home? (Spanish: <i>antes / ahora</i>.) Then each student writes a pair about English: <i>Before, I ____. Now I ____.</i>", body),
      P("Six words", h2), P("<b>borrow · return · label · sprout · seed · goal.</b> Make a three-column chart: English · my language · a picture. Read your row to a partner.", bodyS),
      P("My goal card", h2), P("Circle one: <i>I will read ____ minutes every day · I will write three sentences every Friday · I will say a complete sentence in every class.</i> Write the date you will check it. Draw six circles to fill on Fridays.", body),
      P("Five lessons", h2), P("<b>1</b> Read + Understand 1–3. <b>2</b> Before / now; the word chart. <b>3</b> The germination test with real seeds. <b>4</b> Goal card and first Friday sample. <b>5</b> Read the cards aloud; post them on the goal wall.", bodyS),
      P("Growth sample", h2r), P("The Friday three sentences are the January sample. Score them with the page-24 rubric using only the Meaning and Structure rows.", bodyS)]
columns(c, G5, 2, sy - 14, 44)
fill_right(c, "Run the seed test in class", NL(["Fold a wet paper towel into a zip bag.", "Put ten dry beans (from the grocery store) on it.", "Label the bag with names and the date.", "Check every school day; count the sprouts on day seven.", "Write: <i>Before, the seeds were ____. Now ____ seeds sprouted.</i>"], S("fbn3", "In-R", 8.6, 11.6, white, leftIndent=13, firstLineIndent=-13, spaceAfter=2)), PINE)
endpage(c, 31, "k12")

# ---------------- 32 GRADES 6–8 ----------------
runhead(c, "K–12 edition · Grades 6–8", "Going to · so that")
display(c, M, H - 92, ["6–8: The Friday", "Recording Club."], size=30, color=NAVY)
sy = standfirst(c, M, H - 172, CW * .62, "An original article about a middle school club that records one minute every Friday, the <i>going to / so that</i> target, a paragraph with evidence, a one-minute recording and a five-lesson week.")
rect(c, M + CW * .66, sy - 2, CW * .34, H - 92 - sy + 2, RUST, r=3)
px_, py_, pw_, ph2 = M + CW * .66 + CW * .17 - 34, sy + 52, 68, H - 92 - sy - 62
rect(c, px_, py_, pw_, ph2, HexColor("#2B1B14"), r=9); rect(c, px_ + 5, py_ + 10, pw_ - 10, ph2 - 20, HexColor("#F5EFE6"), r=3)
for j in range(11):
    hh = abs(math.sin(j * .9)) * (ph2 * .3) + 4; rect(c, px_ + 10 + j * 4.6, py_ + ph2 / 2 - hh / 2, 2.6, hh, RUST)
text(c, px_ + pw_ / 2, py_ + 16, "0:60", "In-B", 7, NAVY, "c")
col(c, M + CW * .66 + 10, sy + 6, CW * .34 - 20, 40, [P("THE SENTENCE TO CARRY", S("k8s", "In-X", 6.6, 9, GOLDLT)), P("“I am going to ____ so that ____.”", S("k8sb", "Fr-I", 11, 13.5, white))])
G8 = [P("The article · about 260 words", h2), P("<b>One Minute, Every Friday</b>", S("k8t", "Fr-B", 12, 14, NAVY, spaceAfter=3)),
      P("Every Friday at lunch, eleven students at one middle school sit in a quiet corner of the library, put on headphones and talk to their phones for exactly one minute. They call themselves the Friday Recording Club.<br/>The rules are simple. Each member answers the same question every week: <i>What did you learn this week?</i> Nobody stops the recording to fix a mistake, and nobody listens to old recordings until March.<br/>“The first one was terrible,” said Karina, a seventh grader who moved from Honduras last year. “I said maybe fifteen words.”<br/>The club's sponsor, an EL teacher, started the group because her students kept saying they were not improving. “They were,” she said. “They just couldn't hear it. Growth is quiet.”<br/>In March, members listen to their first recording and their newest one, back to back. Last year, every member said the same thing: they could not hear any change from one week to the next, but they could hear a big change across six months. One student counted the words in his first and last recordings. They went from 38 to 104.<br/>This year the club has a new goal. Each member is going to choose one thing to improve, such as using past tense or giving a reason, so that the March comparison shows something specific.<br/>Karina already knows hers. “I am going to say <i>because</i> in every recording,” she said, “so that people know why, not just what.”", S("k8r", "Fr-R", 9.8, 13.6, INK, spaceAfter=5)),
      P("Understand", h2), NL(["What are the club's two rules?", "Why did the sponsor start the club?", "What did members notice in March?"]),
      P("Language target · going to + so that", h2), P("Find Karina's last quote. <b>Know it:</b> how does your language say a plan? (Spanish: <i>voy a</i> + verb, almost the same.) <b>Aim it:</b> write your own <i>going to / so that</i> sentence. <b>Show it:</b> say it into a phone and save it.", bodyS),
      P("Write · a paragraph with evidence", h2), P("In 60–100 words: Why did club members only hear their growth across months? Use one quote and one number from the article.", body),
      P("Five lessons", h2), P("<b>1</b> Read + Understand. <b>2</b> Language target; error hunt from page 13. <b>3</b> Goal card; first one-minute recording. <b>4</b> Paragraph with evidence. <b>5</b> Friday recording #2; goal wall.", bodyS)]
columns(c, G8, 2, sy - 14, 44)
fill_right(c, "Recording without enough devices", [P("Use one classroom device and a sign-up sheet: each student records on a different day of the week, always the same day. Save files as <i>name-date</i> in one folder. No device at all? Partners write down the other's one-minute answer, word for word, and count the words. The count is the evidence.", S("fbx", "In-R", 8.6, 11.6, white, spaceAfter=3))], RUST)
endpage(c, 32, "k12")

# ---------------- 33 SOURCES ----------------
runhead(c, "Sources", "What we read, and how the art was made")
display(c, M, H - 92, ["Sources."], size=36, color=NAVY)
sy = standfirst(c, M, H - 136, CW, "Every passage, script, activity and illustration in this issue is original. These are the references behind the facts.")
SR = [P("[1] English language proficiency", h2), P("<b>ELPA21.</b> The English Language Proficiency Assessment for the 21st Century and its ELP Standards. Used for domain names, task-type descriptions and proficiency terms; practice in this issue is written in the style of ELPA21 task types and is not official. elpa21.org", bodyS),
      P("<b>Mississippi Department of Education.</b> English learner guidance, the statewide testing calendar and the current testing accommodations manual. Districts schedule within state windows; check mdek12.org for current documents.", bodyS),
      P("[2] Standards", h2), P("<b>Mississippi College- and Career-Readiness Standards for English Language Arts</b> (2016). Codes on page 27; please verify against the current document before using them in lesson plans.", bodyS),
      P("[3] Practice and memory", h2), P("Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., &amp; Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. <i>Psychological Bulletin, 132</i>(3), 354–380.", bodyS),
      P("Diekelmann, S., &amp; Born, J. (2010). The memory function of sleep. <i>Nature Reviews Neuroscience, 11</i>(2), 114–126.", bodyS),
      P("[4] Daylight and plants", h2), P("Daylight on page 18 is calculated from latitude with the standard sunrise equation (solar declination, a −0.833° horizon correction for refraction and the sun's disk), as used in NOAA's solar calculator; values are rounded and assume a flat horizon. Phototropism and auxin (insert listening) follow standard high school biology texts.", bodyS),
      P("[5] Dates", h2), P("Martin Luther King Jr. Day: federal holiday established in 1983, first observed in 1986, third Monday of January. International Day of Education: UN General Assembly resolution 73/25 (2018). National Mentoring Month: launched in 2002. Lunar New Year 2027: February 6. Verify local observances with families.", bodyS),
      P("[6] Art", h2), P("All illustrations are drawn in code for this issue with vector shapes: no stock photos, no real students, schools or homes, and no AI image generation. Fonts: Fraunces and Inter, both under the SIL Open Font License.", bodyS)]
col(c, M, 150, C2, sy - 16 - 150, SR[:7]); col(c, M + C2 + GUT, 150, C2, sy - 16 - 150, SR[7:]); vline(c, M + C2 + GUT / 2, 160, sy - 16, RULE)
by = 150
rect(c, M, by - 100, CW, 100, NAVY, r=3)
col(c, M + 14, by - 92, CW - 28, 86, [P("ON THE HUB THIS MONTH", S("oh", "In-X", 6.8, 9.6, GOLDLT)), Spacer(1, 4), P("<b>Dress Rehearsal</b> · the ELPT device check. <b>Teaching the ELPT</b> · the special issue and workshop. <b>Read Your Roster</b> · the ELPA21 level decoder. <b>Storm practice sets</b> · reading, writing, listening and speaking. <b>Today in EL</b> · a daily feed of articles. Every issue of this magazine, free, at radan55.github.io/everyteacher.", S("ohb", "In-R", 8.8, 12, white))])
endpage(c, 33, "planner")

# ---------------- 34 BACK COVER ----------------
rect(c, 0, 0, W, H, NIGHT); dawn(c, 0, 0, W, H, seed=71, sunx=.78, peak=(.62, .74), walkers=True)
fade(c, 0, 0, W, H, a_bottom=.92, a_top=.3)
text(c, M, H - 64, "EL PUBLISHING", "Fr-X", 26, white); text(c, M, H - 80, "JANUARY 2027  ·  THE CLOSING CHALLENGE", "In-B", 7.4, GOLD, track=2)
display(c, M, H - 150, ["Grow one", "thing."], size=46, color=white)
col(c, M, H - 258, CW * .62, 48, [P("A five-day challenge for the first full week back. One move a day; each takes less than ten minutes.", S("bc", "Fr-R", 12, 16, GOLDLT))])
days = [("MONDAY", "KNOW", "Find one thing you wrote or said in English in the fall. Write one <i>can</i> and one <i>can't yet</i> sentence."), ("TUESDAY", "AIM", "Write your goal: one domain, one step, one date. <i>By ____, I will ____.</i>"), ("WEDNESDAY", "PLAN", "Choose your Friday task. Same task, same day, every week."), ("THURSDAY", "PRACTICE", "Practice the hard part slowly, like Wilmer at 60. Then one notch faster."), ("FRIDAY", "SHOW", "Make sample number one. Save it with the date. Fill your first dot.")]
yy = H - 284
for d, m_, s_ in days:
    rect(c, M, yy - 50, CW * .66, 46, Color(1, 1, 1, alpha=.08), r=3)
    text(c, M + 10, yy - 20, d, "In-X", 7, GOLD, track=1.4); text(c, M + 10, yy - 37, m_, "Fr-B", 13, white)
    col(c, M + 100, yy - 46, CW * .66 - 110, 40, [P(s_, S("dy", "In-R", 8.6, 11.4, white))]); yy -= 54
col(c, M, 118, CW * .62, 60, [P("Growth is quiet.<br/>Write it down, and you will hear it.", S("close", "Fr-I", 14, 18, GOLDLT))])
text(c, M, 96, "MANY VOICES · ONE STORM", "In-X", 7.6, GOLD, track=2)
text(c, M, 80, "Next issue: February 2027.", "In-R", 8.4, HexColor("#C9CEEA"))
rect(c, W - M - 190, 46, 190, 150, GOLD, r=4)
text(c, W - M - 95, 176, "THE HUB", "In-X", 8, NAVYDK, "c", track=2)
col(c, W - M - 180, 56, 170, 112, [P("<b>More than 100 free resources</b> for teachers of English learners: Today in EL, Read Your Roster, Teaching the ELPT, Dress Rehearsal, Monday Moves, the Newcomer Guide in five languages, and every issue of this magazine.", S("ad", "In-R", 8.6, 11.4, NAVYDK, spaceAfter=6)), P("radan55.github.io/everyteacher", S("adu", "In-B", 9, 11, NAVYDK))])
c.showPage()
c.save()
# The January ELPA21 insert is bound in as pages 35–42 (built by tools/make-elpa21-insert-2027-01.py).
INSERT = os.path.join(ROOT, "elpa21-insert-2027-01.pdf")
if os.path.exists(INSERT):
    from pypdf import PdfReader, PdfWriter
    w_ = PdfWriter(clone_from=OUT)
    for pg_ in PdfReader(INSERT).pages: w_.add_page(pg_)
    w_.write(OUT)
print("wrote", OUT)
