#!/usr/bin/env python3
"""Build the hub page for Issue No. 5 (el-magazine-2027-01.html) and its pictures:
img/mag-2027-01/ (cover + every page + insert pages), thumbs/el-magazine-2027-01.jpg
and share/el-magazine-2027-01.png. Uses the December page as the style template.

Run from the repo root after the PDFs:  python3 tools/make-magazine-2027-01-page.py
"""
import os, re, sys, json, tempfile
import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont as FTFont
from fontTools.varLib import instancer
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from mag_2027_01_text import ISSUE
IMG = os.path.join(ROOT, "img/mag-2027-01"); os.makedirs(IMG, exist_ok=True)

mag = pdfium.PdfDocument(os.path.join(ROOT, "el-magazine-2027-01.pdf")); NP = len(mag) - 8
def shot(pg, w): return pg.render(scale=w / pg.get_width()).to_pil().convert("RGB")
shot(mag[0], 935).save(os.path.join(IMG, "cover.jpg"), quality=84, optimize=True)
for i in range(NP): shot(mag[i], 612).save(os.path.join(IMG, f"p-{i + 1:02d}.jpg"), quality=78, optimize=True)
for i in range(8): shot(mag[NP + i], 612).save(os.path.join(IMG, f"insert-{i + 1:02d}.jpg"), quality=78, optimize=True)
shot(mag[0], 600).save(os.path.join(ROOT, "thumbs/el-magazine-2027-01.jpg"), quality=80, optimize=True)

# share card 1200x630 (drawn with Pillow: navy field, gold rule, cover on the right)
FD = tempfile.mkdtemp()
def inst(src, name, **loc):
    f = FTFont(src); axes = {a.axisTag: a.defaultValue for a in f["fvar"].axes}; axes.update(loc)
    p = os.path.join(FD, name + ".ttf"); instancer.instantiateVariableFont(f, axes).save(p); return p
frb = ImageFont.truetype(inst(os.path.join(ROOT, "tools/fonts/Fraunces.ttf"), "frb", wght=700, opsz=72, SOFT=0, WONK=0), 74)
inb = ImageFont.truetype(inst(os.path.join(ROOT, "tools/fonts/Inter.ttf"), "inb", wght=700), 24)
inr = ImageFont.truetype(inst(os.path.join(ROOT, "tools/fonts/Inter.ttf"), "inr", wght=400), 28)
card = Image.new("RGB", (1200, 630), "#141A44"); d = ImageDraw.Draw(card)
cov = shot(mag[0], 380); card.paste(cov, (1200 - 380 - 60, 630 - 480 + 0))
d.text((64, 70), "EL PUBLISHING · NO. 5 · JANUARY 2027", font=inb, fill="#C9A227")
d.text((64, 120), "The Language", font=frb, fill="white"); d.text((64, 200), "of Growth", font=frb, fill="#C9A227")
for k, line in enumerate(["The ELPT countdown, 15 lessons, a K–12 edition,", "an ELPA21 insert and a page-turning edition.", "Free for every teacher."]):
    d.text((64, 320 + k * 40), line, font=inr, fill="#C9CEEA")
d.rectangle((64, 470, 360, 474), fill="#C9A227"); d.text((64, 500), "radan55.github.io/everyteacher", font=inb, fill="white")
card.save(os.path.join(ROOT, "share/el-magazine-2027-01.png"), optimize=True)

# ---------------- the page ----------------
dec = open(os.path.join(ROOT, "el-magazine-2026-12.html"), encoding="utf-8").read()
head = dec.split("<!--B:og-->")[0]
URL = "https://radan55.github.io/everyteacher/el-magazine-2027-01.html"
DESC = ("The January 2027 issue (No. 5) of the EL Publishing English Learner Magazine, The Language of Growth: the ELPT countdown "
        "(six weeks, one domain a week), a goal routine for any class (know it, aim it, show it), original readings, a listening "
        "script, grammar of plans, fifteen lessons, ELA standards and one move for every subject, a K–12 edition and an 8-page ELPA21 insert.")
head = re.sub(r"<title>.*?</title>", "<title>The Language of Growth · January 2027 · EL Publishing</title>", head)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head)
og = f'''<!--B:og-->
<link rel="canonical" href="{URL}">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "CreativeWork", "name": "The Language of Growth", "url": URL, "description": DESC, "author": {"@type": "Person", "name": "Richard A. Daniel"}, "isAccessibleForFree": True, "inLanguage": "en"}, ensure_ascii=False)}</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="EL Publishing">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="The Language of Growth · January 2027 · EL Publishing">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://radan55.github.io/everyteacher/share/el-magazine-2027-01.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<!--/B:og-->
</head>'''
TOC = [("03", "From the editor", "A second first day"), ("04–05", "The teaching feature", "Growth you can see: know it, aim it, show it, with three supports and the goal card"),
       ("06–07", "Cover story · The countdown", "Six weeks to the ELPA21 window, one domain a week, coaching notes and a tracker"), ("08", "January with care", "A goal, not a resolution, and the month's dates"),
       ("09–10", "Reading lab", "The Seed Library on the Second Floor + response"), ("11–12", "Voice studio", "Seventeen Fridays, a listening script + a 60-second goal talk"),
       ("13–14", "Language workshop", "Will, going to, so that · six words that travel"), ("15–16", "Literary lens", "Slow Is How Fast Happens + analysis"),
       ("17–18", "Writing & data", "Dear May me · the daylight comes back"), ("19–20", "Community", "The Goal Wall · family page in English and Spanish"),
       ("21–22", "Teacher desk", "A 90-minute block and fifteen lessons for January"), ("23–24", "Check & rubric", "Can you explain a plan? · the growth log"),
       ("25–26", "Answer keys", "With the next teaching move"), ("27–28", "Every classroom", "Mississippi ELA standards, eight activities, one move per subject"),
       ("29–32", "K–12 edition", "The goal routine for K–2, 3–5 and 6–8, each with an original reading"), ("33–34", "Sources · back cover", "What we read · grow one thing")]
toc = "".join(f"<li><b>{a}</b><div><strong>{b}</strong><span>{c}</span></div></li>" for a, b, c in TOC)
ins_titles = ["Cover, plan and Reading A", "Reading B", "Listening", "Writing", "Speaking", "Teacher key", "Teacher key, continued", "Family goal interview"]
ins = "".join(f'<a href="el-magazine-2027-01.pdf#page={NP + i + 1}" target="_blank" rel="noopener"><img src="img/mag-2027-01/insert-{i + 1:02d}.jpg" alt="Insert page {i + 1}: {t}" loading="lazy" width="612" height="792"><span>{i + 1}</span></a>' for i, t in enumerate(ins_titles))
pgs = "".join(f'<a href="el-magazine-2027-01.pdf#page={i + 1}" target="_blank" rel="noopener"><img src="img/mag-2027-01/p-{i + 1:02d}.jpg" alt="Page {i + 1}" loading="lazy" width="612" height="792"><span>{i + 1}</span></a>' for i in range(NP))
body = f'''
<body>
<header>
  <div class="head-in">
    <div>
      <p class="brand"><a href="index.html">EL PUBLISHING</a> · THE ENGLISH LEARNER MAGAZINE · JANUARY 2027 · NO. 5</p>
      <h1>The language of <em>growth</em></h1>
      <p class="tag">A new semester is a second first day. The January issue turns growth into something students can see, and lays out the six weeks before the ELPA21 window one domain at a time.</p>
      <div class="chips"><span>34 pages + 8-page insert</span><span>Grades K–12</span><span>15 lessons</span><span>Every classroom</span><span>Page-turning edition</span><span>Free PDF</span></div>
      <div class="hbtns"><a class="btn" href="el-magazine-2027-01-interactive.html">Open the page-turning edition</a><a class="btn ghost" href="el-magazine-2027-01.pdf" target="_blank" rel="noopener">Read the PDF</a><a class="btn ghost" href="#insert">ELPA21 insert</a></div>
    </div>
    <div class="cover"><a href="el-magazine-2027-01-interactive.html"><img src="img/mag-2027-01/cover.jpg" alt="Cover of issue No. 5: a trail zigzags up a dark mountain to a gold flag at sunrise, with the title The language of growth" width="935" height="1210"></a></div>
  </div>
</header>
<main>
<div class="wrap">
  <p class="lead">A goal that starts from a feeling has nowhere to go. A goal that starts from a sample does. This issue is built on one routine: know where you stand in one language domain, aim at one next step with a date, and show the evidence every Friday. The cover story runs the same idea through the six weeks before the ELPA21 window.</p>
  <div class="three">
    <div class="a"><b>Know it</b>Where am I now, in this domain?</div>
    <div class="r"><b>Aim it</b>What is my one next step, and by when?</div>
    <div class="c"><b>Show it</b>What proves I took it?</div>
  </div>

  <p class="pk">New this month</p>
  <h2>The page-turning edition.</h2>
  <p class="deck">Every page of the issue in a book you turn with a tap, a swipe or the arrow keys, on a phone, a Chromebook or the classroom board. Tap the contents to jump. Then the gold buttons on the pages come alive: hear the readings and the interview read aloud, take the student check and the ELPA21-style insert with instant feedback, fill in a goal card that stays on the device, set your test date for the countdown, and find the day length for any date. No account, nothing to install, and nothing typed leaves the device.</p>
  <p><a class="btn" href="el-magazine-2027-01-interactive.html">Open the page-turning edition</a></p>

  <p class="pk" id="contents">In this issue</p>
  <h2>The January edit.</h2>
  <p class="deck">Features, original readings and classroom plans for grades 9–12, pages for every teacher in the building, and a K–12 edition. Page numbers match the PDF.</p>
  <ol class="toc">{toc}</ol>

  <p class="pk">How teachers use it</p>
  <h2>Four ways in.</h2>
  <div class="use">
    <div><h3>Teach the countdown</h3><p>Pages 6–7 and 21–22 give a six-week domain plan, a 90-minute block that stays the same every day, and fifteen lessons for the weeks of January 4, 11 and 19.</p></div>
    <div><h3>Pull one lab</h3><p>The Reading lab, Voice studio, Language workshop and Literary lens are two pages each, with Emerging and Progressing supports side by side.</p></div>
    <div><h3>Share it with the building</h3><p>Pages 27–28 match every activity to the Mississippi ELA standards and give one goal-and-evidence move for every subject, from math to CTE.</p></div>
    <div><h3>Teach K–8 too</h3><p>Pages 29–32 run the routine for K–2, 3–5 and 6–8, each with an original reading, a sentence to carry and a five-lesson week.</p></div>
  </div>
  <div class="callout"><b>Independent classroom edition</b><p>Original passages, scripts, activities and art (drawn in code, so no real students or schools appear). Students answer in a notebook or on separate paper. Emerging and Progressing are planning labels, not fixed descriptions of ability. Not an official ELPA21 publication; practice is written in the style of ELPA21 task types.</p></div>

  <p class="pk" id="insert">Special insert</p>
  <h2>The January ELPA21 insert.</h2>
  <p class="deck">An eight-page pull-out for grades 9–12: ELPA21-style practice in all four domains, in five short sessions for the first weeks of the countdown. It is bound into the issue as pages {NP + 1}–{NP + 8} and is also a separate file. It prints clean on a black-and-white printer.</p>
  <div class="use">
    <div><h3>Reading</h3><p>A short paragraph and an informational passage, “Why Cramming Fails,” with eight questions including a select-two and a written answer.</p></div>
    <div><h3>Listening</h3><p>An announcement, a conversation and a short science lecture. You read each script twice from the key; students see only the questions.</p></div>
    <div><h3>Writing and speaking</h3><p>Editing, a reply to a classmate and a claim; then compare two pictures and judge two claims against a chart, with a partner check.</p></div>
    <div><h3>Key and home page</h3><p>Answers, scripts and scoring guides on pages 6–7, and a family goal interview in English and Spanish with a six-Friday tracker on page 8.</p></div>
  </div>
  <div class="pages">{ins}</div>
  <p style="margin-top:18px"><a class="btn" href="elpa21-insert-2027-01.pdf" target="_blank" rel="noopener">Download the insert (PDF)</a> <a class="btn ghost" href="el-magazine-2027-01.pdf#page={NP + 1}" target="_blank" rel="noopener">Open it in the issue, page {NP + 1}</a></p>
  <div class="callout"><b>Classroom practice, not a test</b><p>The tasks follow ELPA21 task types, but the points are classroom points, not ELPA21 scale scores or proficiency levels. These are original items, not released test items.</p></div>

  <p class="pk">Browse</p>
  <h2>Every page.</h2>
  <p class="deck">Tap a page to open it in the PDF.</p>
  <div class="pages">{pgs}</div>
  <p style="margin-top:18px"><a class="btn" href="el-magazine-2027-01.pdf" target="_blank" rel="noopener">Download the PDF</a> <a class="btn ghost" href="el-magazine-2026-12.html">The December issue</a> <a class="btn ghost" href="series-magazines.html">Every issue</a></p>
</div>
</main>
<footer><div class="wrap">EL Publishing · The English Learner Magazine · January 2027 · <a href="index.html">Back to the hub</a></div></footer>
<script src="hub-chrome.js" defer></script>
</body>
</html>
'''
open(os.path.join(ROOT, "el-magazine-2027-01.html"), "w", encoding="utf-8").write(head + og + body)
print("wrote el-magazine-2027-01.html,", NP, "pages + insert")
