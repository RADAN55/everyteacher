#!/usr/bin/env python3
"""Build el-magazine-2027-01-interactive.html — the page-turning online edition of
Issue No. 5, The Language of Growth (January 2027).

One self-contained file: every page of the print PDF (pictures embedded), page-turn
animation, swipe and keyboard, tap-to-jump contents, and interactive layers that read
from tools/mag_2027_01_text.py (the same text as the print edition): listen-along
readings with a phone-safe synthesized voice, ELPA21-style practice with instant
feedback, the goal card (saved on the device), the countdown and a daylight finder.
No accounts, no AI, no outside requests: it works offline and on district Chromebooks.

Run from the repo root after the PDF:  python3 tools/make-magazine-2027-01-interactive.py [--out FILE]
Needs pypdfium2 and Pillow.
"""
import base64, io, json, os, re, sys
import pypdfium2 as pdfium

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from mag_2027_01_text import *

PDF = os.path.join(ROOT, "el-magazine-2027-01.pdf")
OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(ROOT, "el-magazine-2027-01-interactive.html")
WIDTH = 900; QUALITY = 62

doc = pdfium.PdfDocument(PDF)
pages = []
for i in range(len(doc)):
    im = doc[i].render(scale=WIDTH / doc[i].get_width()).to_pil().convert("RGB")
    b = io.BytesIO(); im.save(b, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    pages.append("data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode())
N = len(pages)

def plain(t): return re.sub(r"<[^>]+>", "", t).replace("&nbsp;", " ").replace("&amp;", "&")

# ---- tap targets on the contents page (PDF points -> % of the page) ----
PW, PH = 612.0, 792.0
def box(x, ytop, w, h, go, label): return {"x": x / PW * 100, "y": (PH - ytop) / PH * 100, "w": w / PW * 100, "h": h / PH * 100, "go": go, "label": label}
HOT = {2: []}
M, GUT = 44, 14; C2 = (PW - 2 * M - GUT) / 2; tw = (PW - 2 * M - 30) / 4; ty = PH - 118
for i, (pg, lab) in enumerate([(4, "Growth you can see"), (6, "The countdown"), (9, "The Seed Library"), (15, "Slow Is How Fast Happens")]):
    HOT[2].append(box(M + i * (tw + 10), ty, tw, 156, pg, lab))
left = [3, 4, 6, 8, 9, 11, 13, 15, 17]; right = [19, 21, 23, 25, 27, 29, 33, 34, 35]
for col, lst in ((M, left), (M + C2 + GUT, right)):
    for k, pg in enumerate(lst):
        ly = (ty - 184) - 22 - k * 38
        HOT[2].append(box(col, ly + 14, C2, 38, pg, f"Go to page {pg}"))

words = [("goal", "meta", "something you are working to do or reach"), ("progress", "progreso", "movement toward a goal (noun); to move forward (verb)"),
         ("improve", "mejorar", "to become better, or to make something better"), ("evidence", "evidencia", "facts or examples that show something is true"),
         ("strategy", "estrategia", "a plan or method for reaching a goal"), ("achieve", "lograr", "to succeed in doing something after effort")]

DATA = {
    "issue": ISSUE, "n": N, "pdf": ISSUE["slug"] + ".pdf", "hot": HOT,
    "seed": {"title": SEED_TITLE, "dek": SEED_DEK, "paras": SEED},
    "radio": RADIO,
    "story": {"title": STORY_TITLE, "paras": [t for _, t in STORY]},
    "check": {"text": CHECK_TEXT, "items": [{"stem": s, "opts": o, "ans": a, "why": w} for s, o, a, w in CHECK_MC]},
    "insA": {"text": INS_A_TEXT, "items": [{"stem": s, "opts": o, "ans": a} for s, o, a in INS_A]},
    "insB": {"title": INS_B_TITLE, "paras": INS_B, "items": [{"stem": s, "opts": o, "ans": a} for s, o, a in INS_B_Q]},
    "insL": [{"head": h, "lines": l} for h, l in INS_L], "insLQ": [{"stem": s, "opts": o, "ans": a} for s, o, a in INS_L_Q],
    "edit": [{"stem": s, "opts": o, "ans": a} for s, o, a in INS_EDIT],
    "goal": GOAL_FIELDS, "countdown": COUNTDOWN, "words": words,
}
# which activities appear on which pages (print page numbers)
ACTS = [
    ("goal", "My goal card", "Fill it in, keep it on this device, print it.", [4, 5, 19]),
    ("countdown", "My countdown", "Enter your first test day; see this week's focus.", [6, 7, 22]),
    ("seed", "Listen: The Seed Library", "The reading lab, read aloud with the text highlighted.", [9, 10]),
    ("radio", "Listen: Seventeen Fridays", "The interview in two voices. Hide the words for a real listening test.", [11]),
    ("words", "Six words that travel", "Flip the cards; hear each word.", [14]),
    ("story", "Listen: Slow Is How Fast Happens", "The story, read aloud.", [15, 16]),
    ("daylight", "Daylight finder", "How long is the day in Laurel on any date?", [18]),
    ("check", "Student check: Can you explain a plan?", "Six questions with instant feedback.", [23]),
    ("insA", "Insert · Reading A", "Short paragraph, three questions.", [35]),
    ("insB", "Insert · Reading B", "Why Cramming Fails, four questions.", [36]),
    ("insL", "Insert · Listening", "Three recordings, six questions. Words hidden.", [37]),
    ("edit", "Insert · Editing", "Four sentences to fix.", [38]),
]
DATA["acts"] = [{"id": a, "title": t, "desc": d, "pages": p} for a, t, d, p in ACTS]

font = base64.b64encode(open(os.path.join(ROOT, "fonts/fraunces.woff2"), "rb").read()).decode()
html = open(os.path.join(HERE, "magazine-interactive-2027-01.template.html"), encoding="utf-8").read()
html = html.replace("__FONT__", font).replace("__DATA__", json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")) \
           .replace("__PAGES__", json.dumps(pages)).replace("__TITLE__", f"{ISSUE['title']} · {ISSUE['month']} · EL Publishing")
open(OUT, "w", encoding="utf-8").write(html)
print("wrote", OUT, f"{os.path.getsize(OUT) / 1e6:.1f} MB,", N, "pages")
