#!/usr/bin/env python3
"""Build elpa21-insert-2027-01.pdf — the January classroom ELPA21 insert.

An 8-page pull-out for Issue No. 5 (The Language of Growth, January 2027): ELPA21-style
practice in all four domains for grades 9-12, a two-page teacher key with listening
scripts, and a take-home family goal interview in English and Spanish.
Items and scripts live in tools/mag_2027_01_text.py, shared with the interactive edition.

Designed for a black-and-white printer: black ink, light grey tints, no floods.
Run from the repo root:  python3 tools/make-elpa21-insert-2027-01.py
"""
import os, tempfile
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, Flowable, KeepTogether)
from fontTools.ttLib import TTFont as FTFont
from fontTools.varLib import instancer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mag_2027_01_text import *
OUT = os.path.join(ROOT, "elpa21-insert-2027-01.pdf")
W, H = letter
M = 46

FD = tempfile.mkdtemp(prefix="ins01fonts")
def inst(src, name, **loc):
    f = FTFont(src); f.flavor = None
    axes = {a.axisTag: a.defaultValue for a in f["fvar"].axes}; axes.update(loc)
    p = os.path.join(FD, name + ".ttf")
    g = instancer.instantiateVariableFont(f, axes)
    for rec in g["name"].names:                      # ReportLab keys embedded fonts by name: make each instance unique
        if rec.nameID in (1, 3, 4, 6, 16): rec.string = "ELP" + name
    g.save(p); return p
FR = os.path.join(ROOT, "tools/fonts/Fraunces.ttf"); IN = os.path.join(ROOT, "tools/fonts/Inter.ttf")
FRI = os.path.join(ROOT, "fonts/fraunces-italic.woff2")
for nm, src, loc in [("Fr-X", FR, dict(wght=800, opsz=144, SOFT=0, WONK=0)), ("Fr-B", FR, dict(wght=700, opsz=36, SOFT=0, WONK=0)),
                     ("Fr-R", FR, dict(wght=400, opsz=14, SOFT=0, WONK=0)), ("Fr-I", FRI, dict(wght=500, opsz=36)),
                     ("In-R", IN, dict(wght=400)), ("In-S", IN, dict(wght=600)), ("In-B", IN, dict(wght=700)), ("In-X", IN, dict(wght=800))]:
    pdfmetrics.registerFont(TTFont(nm, inst(src, nm.replace("-", ""), **loc)))
pdfmetrics.registerFontFamily("In-R", normal="In-R", bold="In-B", italic="Fr-I", boldItalic="In-B")
pdfmetrics.registerFontFamily("Fr-R", normal="Fr-R", bold="Fr-B", italic="Fr-I", boldItalic="Fr-B")

INK = black; GREY = HexColor("#555555"); TINT = HexColor("#EDEDED"); RULE = HexColor("#9A9A9A"); MID = HexColor("#BDBDBD")

def S(name, font, size, lead, color=INK, **kw):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=lead, textColor=color, **kw)
body = S("body", "In-R", 10.6, 14.6, spaceAfter=5)
read = S("read", "Fr-R", 10.5, 14.3, spaceAfter=4)
small = S("small", "In-R", 8.8, 11.6, GREY)
q = S("q", "In-S", 10.5, 14, leftIndent=18, firstLineIndent=-18, spaceBefore=6, spaceAfter=2.5, keepWithNext=1)
opt = S("opt", "In-R", 10.3, 13.6, leftIndent=34, firstLineIndent=-16, spaceAfter=1)
optc = S("optc", "In-R", 10.3, 13.6, leftIndent=16, firstLineIndent=-16)
h1 = S("h1", "Fr-B", 21, 24, spaceAfter=2)
kick = S("kick", "In-X", 8.6, 11, GREY, spaceAfter=3)
h2 = S("h2", "In-X", 9.6, 12.5, spaceBefore=9, spaceAfter=4, keepWithNext=1)
dirs = S("dirs", "In-R", 10.2, 14, spaceAfter=6)
es = S("es", "Fr-I", 10.6, 14.4, GREY)
keyS = S("key", "In-R", 9.3, 12.6, spaceAfter=3)
keyH = S("keyH", "In-X", 8.8, 11.5, spaceBefore=7, spaceAfter=3, keepWithNext=1)
script = S("script", "Fr-R", 9.8, 13.4, leftIndent=8, spaceAfter=4)

def P(t, st=body): return Paragraph(t, st)

def tr(t):
    """Letter-space a small-caps label."""
    return t.upper()

class Lines(Flowable):
    def __init__(self, n, gap=21, width=None): super().__init__(); self.n, self.gap, self.w = n, gap, width
    def wrap(self, aw, ah): self.aw = self.w or aw; return self.aw, self.n * self.gap + 2
    def draw(self):
        c = self.canv; c.setStrokeColor(RULE); c.setLineWidth(.6)
        for i in range(self.n): c.line(0, self.n * self.gap - (i + 1) * self.gap + 2, self.aw, self.n * self.gap - (i + 1) * self.gap + 2)

class Band(Flowable):
    """Section header: black rule, domain name, task type, time."""
    def __init__(self, domain, task, mins): super().__init__(); self.d, self.t, self.m = domain, task, mins
    def wrap(self, aw, ah): self.aw = aw; return aw, 44
    def draw(self):
        c = self.canv; c.setFillColor(INK); c.rect(0, 40, self.aw, 3, stroke=0, fill=1)
        c.setFont("Fr-X", 25); c.drawString(0, 12, self.d)
        c.setFont("In-X", 8.4); c.setFillColor(GREY); c.drawRightString(self.aw, 26, tr(self.t))
        c.setFont("In-S", 8.8); c.drawRightString(self.aw, 13, self.m)
        c.setStrokeColor(RULE); c.setLineWidth(.6); c.line(0, 3, self.aw, 3)

class Plant(Flowable):
    """Line drawing for Compare Pictures: a windowsill in January (A) and in March (B)."""
    def __init__(self, v, w=250, h=178): super().__init__(); self.v, self.w, self.h = v, w, h
    def wrap(self, aw, ah): return self.w, self.h
    def draw(self):
        import math
        c = self.canv; A = self.v == "A"; w, h = self.w, self.h
        c.setLineWidth(1.1); c.setStrokeColor(INK); c.setFillColor(white); c.rect(0, 0, w, h, stroke=1, fill=1)
        wx, wy, ww, wh = 18, 58, 120, 96                                                           # window
        c.rect(wx, wy, ww, wh, stroke=1, fill=0); c.line(wx + ww / 2, wy, wx + ww / 2, wy + wh); c.line(wx, wy + wh / 2, wx + ww, wy + wh / 2)
        if A:
            c.setFillColor(MID); c.circle(wx + 96, wy + 74, 9, stroke=1, fill=1); c.setFillColor(white); c.setStrokeColor(white); c.circle(wx + 100, wy + 77, 8, stroke=1, fill=1); c.setStrokeColor(INK)
            c.setFillColor(INK)
            for (x, y) in [(28, 140), (46, 120), (70, 146), (90, 112), (118, 132), (36, 92), (104, 96), (128, 74)]: c.circle(x, y, 1.4, stroke=0, fill=1)
        else:
            c.circle(wx + 30, wy + 74, 9, stroke=1, fill=0)
            for k in range(8):
                a = k * math.pi / 4; c.line(wx + 30 + 12 * math.cos(a), wy + 74 + 12 * math.sin(a), wx + 30 + 17 * math.cos(a), wy + 74 + 17 * math.sin(a))
        c.setFillColor(TINT); c.rect(0, 0, w, 56, stroke=0, fill=1); c.line(0, 56, w, 56)          # sill / table
        px, py = 78, 56                                                                            # pot
        p = c.beginPath(); p.moveTo(px - 20, py + 34); p.lineTo(px + 20, py + 34); p.lineTo(px + 14, py); p.lineTo(px - 14, py); p.close(); c.setFillColor(MID); c.drawPath(p, stroke=1, fill=1)
        stem = 22 if A else 66
        c.line(px, py + 34, px, py + 34 + stem)
        leaves = [(0.75, 1)] if A else [(0.22, -1), (0.42, 1), (0.62, -1), (0.82, 1)]
        for t, sd in leaves:
            ly = py + 34 + stem * t
            c.saveState(); c.translate(px, ly); c.rotate(20 * sd); c.setFillColor(white)
            c.ellipse(0, -4, 20, 4, stroke=1, fill=1) if sd > 0 else c.ellipse(-20, -4, 0, 4, stroke=1, fill=1)
            c.restoreState()
        if not A:                                                                                  # flower
            c.setFillColor(white)
            for k in range(5): a = k * 2 * math.pi / 5; c.circle(px + 7 * math.cos(a), py + 34 + stem + 7 * math.sin(a), 4, stroke=1, fill=1)
            c.setFillColor(MID); c.circle(px, py + 34 + stem, 3, stroke=1, fill=1)
        cx, cy = 166, 70                                                                           # calendar
        c.setFillColor(white); c.rect(cx, cy, 66, 74, stroke=1, fill=1); c.setFillColor(MID); c.rect(cx, cy + 58, 66, 16, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont("In-X", 9); c.drawCentredString(cx + 33, cy + 62, "JANUARY" if A else "MARCH")
        c.setFont("In-R", 6)
        for r in range(4):
            for q in range(5):
                n = r * 5 + q + 1; c.drawString(cx + 5 + q * 12, cy + 46 - r * 12, str(n))
        if not A:                                                                                  # open notebook
            c.setFillColor(white); c.rect(150, 14, 86, 30, stroke=1, fill=1); c.line(193, 14, 193, 44)
            for k in range(3): c.line(156, 22 + k * 7, 187, 22 + k * 7); c.line(199, 22 + k * 7, 230, 22 + k * 7)
        else:                                                                                      # seed packet
            c.setFillColor(white); c.rect(170, 14, 34, 32, stroke=1, fill=1); c.setFont("In-B", 6); c.setFillColor(INK); c.drawCentredString(187, 32, "SEEDS")
        c.setFillColor(INK); c.setFont("In-X", 10); c.drawString(8, h - 16, "PICTURE " + self.v)

class Chart(Flowable):
    """Bar chart: words read correctly in one minute, weeks 1-6 (one student, invented)."""
    DATA = [62, 68, 71, 66, 78, 84]
    def __init__(self, w=300, h=170): super().__init__(); self.w, self.h = w, h
    def wrap(self, aw, ah): return self.w, self.h
    def draw(self):
        c = self.canv; x0, y0, pw, ph = 38, 30, self.w - 48, self.h - 56
        c.setFont("In-B", 9.4); c.setFillColor(INK); c.drawString(0, self.h - 11, "Tomás's reading: words read correctly in one minute")
        c.setLineWidth(.5); c.setStrokeColor(RULE); c.setFont("In-R", 8.2)
        for v in (0, 20, 40, 60, 80, 100):
            y = y0 + ph * v / 100; c.line(x0, y, x0 + pw, y); c.setFillColor(GREY); c.drawRightString(x0 - 5, y - 3, str(v))
        c.setStrokeColor(INK); c.setLineWidth(1); c.line(x0, y0, x0 + pw, y0)
        n = len(self.DATA); bw = pw / n * .55
        for i, v in enumerate(self.DATA):
            x = x0 + pw / n * i + pw / n / 2 - bw / 2; bh = ph * v / 100
            c.setFillColor(MID); c.rect(x, y0, bw, bh, stroke=1, fill=1)
            c.setFillColor(INK); c.setFont("In-B", 9.4); c.drawCentredString(x + bw / 2, y0 + bh + 4, str(v))
            c.setFont("In-R", 8.6); c.drawCentredString(x + bw / 2, y0 - 12, f"Week {i + 1}")
        c.saveState(); c.translate(9, y0 + ph / 2); c.rotate(90); c.setFont("In-R", 8.4); c.setFillColor(GREY); c.drawCentredString(0, 0, "words"); c.restoreState()

def mc(n, stem, options):
    out = [P(f"<b>{n}.</b>&nbsp; {stem}", q)]
    cells = [P(f"<font name='In-B'>{chr(65 + i)}</font>&nbsp;&nbsp; {o}", optc) for i, o in enumerate(options)]
    longest = max(len(o) for o in options)
    cols = 4 if (longest <= 12 and len(options) == 4) else 2 if (longest <= 44 and len(options) == 4) else 1
    if cols == 1:
        out += [P(f"<font name='In-B'>{chr(65 + i)}</font>&nbsp;&nbsp; {o}", opt) for i, o in enumerate(options)]
    else:
        rows = [cells] if cols == 4 else [[cells[0], cells[1]], [cells[2], cells[3]]]
        t = Table(rows, colWidths=[(W - 2 * M - 18) / cols] * cols, hAlign="RIGHT")
        t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        out.append(t)
    return KeepTogether(out)

def box(flowables, pad=8, tint=True, width=None):
    t = Table([[flowables]], colWidths=[width or (W - 2 * M)])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), .8, INK), ("BACKGROUND", (0, 0), (-1, -1), TINT if tint else white),
                           ("LEFTPADDING", (0, 0), (-1, -1), pad + 2), ("RIGHTPADDING", (0, 0), (-1, -1), pad + 2),
                           ("TOPPADDING", (0, 0), (-1, -1), pad), ("BOTTOMPADDING", (0, 0), (-1, -1), pad)]))
    return t

def page_deco(c, doc):
    c.saveState(); n = doc.page
    c.setFont("In-X", 7.6); c.setFillColor(GREY)
    c.drawString(M, H - 30, "EL PUBLISHING  ·  THE JANUARY ELPA21 INSERT  ·  GRADES 9–12")
    label = "TEACHER KEY · DO NOT COPY FOR STUDENTS" if n in (6, 7) else "Name ______________________________   Date ____________"
    c.setFont("In-B" if n in (6, 7) else "In-R", 8.2 if n in (6, 7) else 9); c.drawRightString(W - M, H - 30, label)
    c.setStrokeColor(RULE); c.setLineWidth(.5); c.line(M, 36, W - M, 36)
    c.setFont("In-R", 7.6); c.drawString(M, 24, "ELPA21-style classroom practice written by EL Publishing. These are not released test items.  ·  radan55.github.io/everyteacher")
    c.setFont("In-B", 9); c.setFillColor(INK); c.drawRightString(W - M, 24, f"{n} / 8")
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=M, rightMargin=M, topMargin=46, bottomMargin=44,
                      title="The January ELPA21 Insert · Grades 9–12", author="Richard A. Daniel, M.Ed. · EL Publishing",
                      subject="ELPA21-style classroom practice in four domains, themed to The Language of Growth (January 2027)")
doc.addPageTemplates(PageTemplate(id="p", frames=[Frame(M, 44, W - 2 * M, H - 44 - 46, leftPadding=0, rightPadding=0, topPadding=4, bottomPadding=0)], onPage=page_deco))
F = []

L_ = "ABCD"
def ans(a): return " and ".join(L_[i] for i in a)

# ---------------- page 1: cover + plan + Reading A ----------------
F += [P("SPECIAL CLASSROOM INSERT · JANUARY 2027 · PULL OUT AND COPY", kick),
      P("The January ELPA21 Insert", S("cov", "Fr-X", 34, 36, spaceAfter=4)),
      P("Four domains in five short sessions for the first weeks of the countdown, on the theme of this month's issue: <i>the language of growth.</i>", S("dek", "Fr-R", 13.2, 18, spaceAfter=10))]
plan = [[P("<b>SESSION</b>", small), P("<b>DOMAIN</b>", small), P("<b>TASK TYPE</b>", small), P("<b>PAGE</b>", small), P("<b>MIN</b>", small)],
        ["1", "Reading", "Short paragraph · Informational passage", "1–2", "20"],
        ["2", "Listening", "Announcement · Conversation · Short lecture", "3", "15"],
        ["3", "Writing", "Editing · Reply to a classmate · Build a claim", "4", "25"],
        ["4", "Speaking", "Compare pictures · A visual and a claim", "5", "15"],
        ["5", "Home", "Family goal interview, then report back", "8", "10"]]
plan = [r if i == 0 else [P(x, S("pl", "In-R", 9.6, 12.4)) for x in r] for i, r in enumerate(plan)]
t = Table(plan, colWidths=[52, 70, 290, 50, 58])
t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, 0), .9, INK), ("LINEBELOW", (0, 1), (-1, -1), .4, RULE), ("BACKGROUND", (0, 0), (-1, 0), TINT),
                       ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
F += [t, Spacer(1, 12), Band("Reading", "Part A · Short paragraph", "about 6 minutes"),
      P("Read the paragraph. Then choose the best answer to each question.", dirs),
      box([P(INS_A_TEXT, S("rb", "Fr-R", 11.6, 16.4))])]
F += [mc(i + 1, stem, opts) for i, (stem, opts, _) in enumerate(INS_A)] + [PageBreak()]

# ---------------- page 2: Reading B ----------------
F += [Band("Reading", "Part B · Informational passage", "about 14 minutes"),
      P("Read the passage. Then answer questions 4–8.", dirs),
      P(INS_B_TITLE, S("rt", "Fr-B", 15, 18, spaceAfter=5))]
F += [P(f"<b>{i + 1}</b>&nbsp;&nbsp;{t_}", read) for i, t_ in enumerate(INS_B)]
F += [mc(i + 4, stem, opts) for i, (stem, opts, _) in enumerate(INS_B_Q)]
F += [P("<b>8.</b>&nbsp; Explain why forgetting a little can be useful, according to the passage. Use one detail from the passage. (2 points)", q), Lines(3, 17), PageBreak()]

# ---------------- page 3: Listening ----------------
F += [Band("Listening", "Three recordings · your teacher reads each one twice", "about 15 minutes"),
      P("Listen carefully. You may take notes in the box. Then choose the best answer. You will not see the words your teacher reads.", dirs),
      box([P("MY NOTES", S("nl", "In-X", 8, 10, GREY)), Spacer(1, 30)], tint=False, pad=4)]
heads = ["RECORDING 1 · A SCHOOL ANNOUNCEMENT", "RECORDING 2 · A CONVERSATION BETWEEN TWO STUDENTS", "RECORDING 3 · A SCIENCE TEACHER EXPLAINS"]
for r in range(3):
    F.append(P(heads[r], h2))
    F += [mc(k + 1, INS_L_Q[k][0], INS_L_Q[k][1]) for k in (2 * r, 2 * r + 1)]
F += [Spacer(1, 8), box([P("<b>Listening tip.</b> Read the question before your teacher reads the recording. Listen for the reason the speaker is talking, not every word.", S("lt", "In-R", 9.8, 13.4))]), PageBreak()]

# ---------------- page 4: Writing ----------------
F += [Band("Writing", "Editing · Reply to a classmate · Build a claim", "about 25 minutes"),
      P("PART A · CHOOSE THE BEST WAY TO WRITE THE UNDERLINED PART", h2)]
rows = []
for i, (stem, os_, _) in enumerate(INS_EDIT):
    rows.append([P(f"<b>{i + 1}.</b>&nbsp; {stem}", S("eq", "In-S", 10.2, 13.4)),
                 P("&nbsp;&nbsp; ".join(f"<font name='In-B'>{chr(65 + j)}</font> {o}" for j, o in enumerate(os_)), S("eo", "In-R", 10, 13.6))])
t = Table(rows, colWidths=[262, 258]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), .4, RULE), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
F += [t, P("PART B · REPLY TO A CLASSMATE", h2),
      box([P("<b>From:</b> Maya &nbsp;&nbsp; <b>Subject:</b> Poster about practicing English", S("em", "In-R", 9.6, 13)),
           P("Hi! I'm making a poster about how students in our class practice English. What do you do to practice? When do you do it? Do you think it helps? Thanks! — Maya", S("em2", "Fr-R", 11, 15))], pad=6),
      Spacer(1, 4), P("Write a reply to Maya. Answer <b>all three</b> of her questions. Write at least five sentences.", dirs), Lines(5, 19),
      P("PART C · BUILD A CLAIM", h2),
      P("<b>Question:</b> Is it better to practice English a little every day, or a lot on the weekend?", S("cq", "In-R", 10.6, 14, spaceAfter=3)),
      P("<b>Note 1:</b> Research shows people remember more when practice is spread over several days. &nbsp; <b>Note 2:</b> Many students have more free time on weekends.", S("cn", "In-R", 9.8, 13.2, spaceAfter=4)),
      P("Write a paragraph. State your claim, give one reason, support it with one of the notes or your own experience, and end with a closing sentence.", dirs),
      P("<i>You may begin:</i> &nbsp;I believe it is better to ______ because ______. For example, ______. That is why ______.", S("fr", "In-R", 9.6, 13, GREY, spaceAfter=3)),
      Lines(5, 19), PageBreak()]

# ---------------- page 5: Speaking ----------------
F += [Band("Speaking", "Compare pictures · A visual and a claim", "about 15 minutes · work with a partner"),
      P("PART A · COMPARE PICTURES", h2),
      P("Look at Picture A and Picture B. Tell your partner what is <b>the same</b> and what is <b>different</b>. Speak for 45 seconds. Name at least four differences.", dirs)]
pics = Table([[Plant("A"), Plant("B")]], colWidths=[260, 260]); pics.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("ALIGN", (1, 0), (1, 0), "RIGHT")]))
F += [pics, Spacer(1, 5),
      P("<i>You may say:</i> &nbsp;Both pictures show ______. &nbsp;In Picture A ______, but in Picture B ______. &nbsp;Another difference is ______. &nbsp;Between January and March, ______.", S("fr2", "In-R", 9.8, 13.6, GREY, spaceAfter=2)),
      P("PART B · A VISUAL AND A CLAIM", h2),
      P("Study the chart. Then read the two claims. For each claim, tell your partner whether the chart <b>supports</b> it or <b>does not support</b> it. Use numbers from the chart.", dirs)]
claims = [P("<b>Leo says:</b> “Tomás read faster every single week.”", S("cl", "Fr-R", 11, 15, spaceAfter=8)),
          P("<b>Ana says:</b> “In week 6, Tomás read about 20 more words in one minute than in week 1.”", S("cl2", "Fr-R", 11, 15, spaceAfter=10)),
          P("<i>You may say:</i> The chart (supports / does not support) the claim because in week ___ he read ___ words and in week ___ he read ___ words.", S("fr3", "In-R", 9.6, 13.2, GREY))]
t = Table([[Chart(), claims]], colWidths=[312, 208]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (1, 0), (1, 0), 14)]))
F += [t, Spacer(1, 6), P("PARTNER CHECK · CIRCLE ONE NUMBER IN EACH ROW", h2)]
rub = [["My partner…", "Not yet", "Some", "Yes"], ["answered every part of the task", "1", "2", "3"], ["used details from the pictures or numbers from the chart", "1", "2", "3"],
       ["spoke in complete sentences", "1", "2", "3"], ["was easy to understand", "1", "2", "3"]]
t = Table([[P(c_, S("rb2", "In-B" if i == 0 else "In-R", 9.6, 12.4)) for c_ in r] for i, r in enumerate(rub)], colWidths=[340, 60, 60, 60])
t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .5, RULE), ("BACKGROUND", (0, 0), (-1, 0), TINT), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
F += [t, PageBreak()]

# ---------------- pages 6-7: teacher key ----------------
sc = lambda lines: P("<br/>".join(f"<b>{who.title()}:</b> {txt}" for who, txt in lines) if len(lines) > 1 else lines[0][1], script)
F += [Band("Teacher key", "Answers · scoring · listening scripts", "pages 6–7"),
      P("READING · PAGES 1–2", keyH),
      P(" &nbsp;·&nbsp; ".join([f"<b>{i + 1}</b> {ans(a)}" for i, (_, _, a) in enumerate(INS_A)] + [f"<b>{i + 4}</b> {ans(a)}" + (" (1 point each)" if len(a) > 1 else "") for i, (_, _, a) in enumerate(INS_B_Q)]), keyS),
      P("<b>8</b> (2 points) A full answer explains that when a student has to work to remember material after a day or two, <i>the effort strengthens the memory</i>. 1 point for a partial idea. Sample: “Forgetting a little is useful because when you try hard to remember again, the memory gets stronger.”", keyS),
      P("<b>Reading total: 10 points.</b> Language focus: contrast (<i>however, but</i>), cause (<i>one reason is</i>), and the paired phrase <i>slower to feel good, but faster to work</i>.", keyS),
      P("LISTENING · PAGE 3", keyH),
      P(" &nbsp;·&nbsp; ".join(f"<b>{i + 1}</b> {ans(a)}" for i, (_, _, a) in enumerate(INS_L_Q)) + " &nbsp;·&nbsp; <b>Listening total: 6 points.</b>", keyS),
      P("Read each script twice at a natural pace, with a short pause between readings. Give students a moment to read the questions first. For Recording 2, change your voice or ask a student to read one part.", keyS)]
for k, (head, lines) in enumerate(INS_L):
    F += [P(f"Script {k + 1} · {head.title()}", S(f"sh{k}", "In-B", 9.4, 12.4, spaceBefore=4, spaceAfter=2)), sc(lines)]
F += [PageBreak(), Band("Teacher key", "Writing · speaking · using the scores", "continued"),
      P("WRITING · PAGE 4", keyH),
      P("<b>Part A:</b> " + " &nbsp;·&nbsp; ".join(f"{i + 1} {ans(a)} ({o[a[0]]})" for i, (_, o, a) in enumerate(INS_EDIT)) + ". &nbsp; 1 point each.", keyS),
      P("<b>Part B, reply to a classmate (0–3).</b> 3: answers all three questions (how, when, whether it helps) in connected sentences; errors do not block meaning. 2: answers two questions, or all three in very short sentences. 1: on topic, but only one question answered or meaning often unclear. 0: blank, copied, or off topic.", keyS),
      P("<b>Part C, build a claim (0–3).</b> 3: clear claim, a reason, support from a note or experience, and a closing sentence. 2: claim and reason, but support or closing is missing. 1: an opinion with no reason, or a reason with no clear claim. 0: blank, copied, or off topic. Either side can earn full credit; Note 1 connects to the Reading B passage.", keyS),
      P("<b>Writing total: 10 points.</b> Sample claim: “I believe it is better to practice a little every day because the brain remembers more when practice is spread out. For example, I study ten new words each night, and I remember them on Friday. That is why daily practice works better than one long weekend.”", keyS),
      P("SPEAKING · PAGE 5", keyH),
      P("<b>Part A, differences:</b> January calendar in A, March in B · moon and frost in A, sun in B · a tiny sprout with one leaf in A, a tall plant with four leaves and a flower in B · a seed packet in A, an open notebook in B. <b>The same:</b> the window, the pot, the table, a calendar on the wall.", keyS),
      P("<b>Part B:</b> Leo's claim is <b>not supported</b>: Tomás read 71 words in week 3 and only 66 in week 4. Ana's claim is <b>supported</b>: 84 − 62 = 22 words, about 20.", keyS),
      P("<b>Scoring (0–3 for each part).</b> 3: completes the task with relevant detail in connected sentences; easy to understand. 2: completes most of the task; some short or halting answers. 1: a few words or phrases on topic. 0: no response or not in English. Listen to four or five students each session; the partner check covers the rest.", keyS),
      P("The chart data are invented for classroom practice.", small),
      P("USING THE SCORES", keyH),
      P("These tasks follow ELPA21 task types, but the points are classroom points, not ELPA21 scale scores or proficiency levels. Use them to choose the focus for the rest of the countdown:", keyS)]
use = [["If the weak spot is…", "Try this before the window", "On the hub"],
       ["Reading 6, 7 or 8 (evidence)", "Underline the sentence that proves each answer before choosing.", "Storm Reading Sets"],
       ["Listening 5–6 (academic talk)", "Two-column notes: term on the left, meaning on the right.", "Storm Listening Sets"],
       ["Writing B or C below 2", "Number the parts of the task, then check each one off.", "Storm Writing Sets"],
       ["Speaking: short answers", "Answer, reason, example, said into a headset and played back.", "Storm Speaking Sets · Dress Rehearsal"]]
t = Table([[P(c_, S("u", "In-B" if i == 0 else "In-R", 9, 12)) for c_ in r] for i, r in enumerate(use)], colWidths=[150, 232, 138])
t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .5, RULE), ("BACKGROUND", (0, 0), (-1, 0), TINT), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
F += [t, Spacer(1, 6),
      P("<b>Four lanes.</b> Newcomer: Reading A and Listening 1–2 only, with a partner who shares the home language; speaking frames may be answered in single words. Emerging: all tasks, with the frames. Progressing: all tasks, frames covered. Challenge: after Reading B, design a two-week spaced-practice plan for one class and explain it with evidence from the passage.", keyS),
      PageBreak()]

# ---------------- page 8: take-home ----------------
F += [Band("Home", "Family goal interview · Entrevista familiar sobre metas", "10 minutes at home · report back in class"),
      P("Ask an adult at home these five questions, in <b>any language</b>. Write short notes in any language. In class, you will report in English.", dirs),
      P("Hazle estas cinco preguntas a un adulto en casa, en <b>cualquier idioma</b>. Escribe notas breves en cualquier idioma. En clase, vas a contarlo en inglés.", es), Spacer(1, 6)]
iv = [("What is something you learned that took a long time?", "¿Qué aprendiste que te tomó mucho tiempo?"),
      ("How did you practice?", "¿Cómo practicabas?"),
      ("What did you do when you wanted to give up?", "¿Qué hacías cuando querías rendirte?"),
      ("What is one goal you have this year?", "¿Cuál es una meta que tienes este año?"),
      ("What is one goal you hope I reach this semester?", "¿Qué meta esperas que yo logre este semestre?")]
rows = [[P(f"<b>{i + 1}.</b>&nbsp; {a}<br/><font name='Fr-I' color='#555555'>{b}</font>", S("iq", "In-R", 10.2, 14)), Lines(2, 19)] for i, (a, b) in enumerate(iv)]
t = Table(rows, colWidths=[250, 270]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), .4, RULE), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7), ("LEFTPADDING", (0, 0), (0, -1), 0)]))
F += [t, Spacer(1, 8), P("REPORT BACK · SPEAK FOR 45 SECONDS", h2),
      box([P("I interviewed my ______. &nbsp;(He / She / They) learned ______, and it took ______. &nbsp;To practice, (he / she / they) ______. "
             "&nbsp;This semester, (he / she / they) hopes I will ______. &nbsp;My own goal is ______.", S("rf", "Fr-R", 11.4, 17))], pad=9),
      Spacer(1, 8), P("MY SIX FRIDAYS · FILL ONE CIRCLE AFTER EACH SAMPLE", h2)]
fr = Table([[P(f"<para alignment='center'><font size='22'>○</font><br/>Friday {i + 1}<br/>____ / ____</para>", S("frd", "In-R", 9, 12)) for i in range(6)]], colWidths=[(W - 2 * M) / 6] * 6)
fr.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), .8, INK), ("INNERGRID", (0, 0), (-1, -1), .4, RULE), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
F += [fr, Spacer(1, 8),
      P("<b>To the family:</b> This interview is practice for your student's English test, which comes soon. Your home language helps. Please answer in the language you know best.", S("fam", "In-R", 9.8, 13.6)),
      P("<b>A la familia:</b> Esta entrevista es práctica para el examen de inglés de su estudiante, que se acerca. El idioma del hogar ayuda. Por favor, responda en el idioma que mejor domina.", S("fam2", "Fr-I", 10.2, 14, GREY, spaceBefore=3))]

doc.build(F)
print("wrote", OUT)
