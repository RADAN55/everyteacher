#!/usr/bin/env python3
"""The questions people actually ask, and the answers.

Ported from the personal site and retargeted at this hub: every link that can
point at a resource here points at a relative path, so the answers stay correct
when the catalog moves. Add one here and run tools/build.py.

  who    teachers | coordinators | students | families
  q      the question, in the words someone would type it
  a      the answer. Say the thing, then say where to go — not the reverse.
  links  (label, href) pairs. Keep it to two.
"""

WHO = [
    ("teachers", "Teachers"),
    ("coordinators", "Coordinators & admin"),
    ("students", "Students"),
    ("families", "Families · Familias"),
]

Q = [
 ("teachers",
  "Is there something new to read about teaching ELs today?",
  "Yes — Today in EL updates every morning: three picks chosen from the day's feed, each with a "
  "take and one move to try tomorrow, and underneath the last thirty days of English-learner "
  "pedagogy and good education writing from thirteen sources, searchable, with Mississippi "
  "mentions flagged.",
  [("Today in EL: the Daily Feed", "today-in-el.html"),
   ("EL Tech Radar", "tech-radar.html")]),

 ("teachers",
  "A family who speaks no English is at the front desk. What does the office do?",
  "Enroll today — no Social Security number, no immigration questions, no delay for missing "
  "records — and give the Home Language Survey in the family's language. The Front Office Kit "
  "is the whole procedure for the counter: an “I speak…” board in fourteen languages, the "
  "survey in six, twenty phrases with Spanish audio, the clock for the screener and parent "
  "notice, and the interpreter request form.",
  [("The Front Office Kit", "front-office-kit.html"),
   ("Your Guide to School in the U.S.", "newcomer-guide.html")]),

 ("coordinators",
  "How does a counselor evaluate a foreign transcript and schedule a newcomer?",
  "Place by what the student knows, support by how much English they have. The Counselor's "
  "EL Desk walks the transcript line by line (grade-span crosswalks for ten systems, course "
  "equivalents) and prints the credit evaluation, lays out placement by level, the diploma "
  "endorsements and state tests, the Seal of Biliteracy, and a four-year plan for the "
  "seventeen-year-old Level 1, with bilingual scripts for the family meeting.",
  [("The Counselor's EL Desk", "counselor-desk.html"),
   ("Graduation Roadmap for Newcomers", "graduation-roadmap.html")]),

 ("teachers",
  "My student has been an EL for six years and is still Writing 2. What do I do?",
  "That is a long-term English learner — fluent in the hallway, stuck in academic reading and "
  "writing — and the fix is explicit: twelve weeks on the academic register, one feature a "
  "week, taught on the student's own content reading. The Long-Term EL Clinic finds them on "
  "your roster, runs a thirty-minute diagnostic, gives the twelve weeks and tracks them.",
  [("The Long-Term EL Clinic", "ltel-clinic.html"),
   ("Storm Sentence Lab", "https://radan55.github.io/Stormsentencelab/")]),

 ("teachers",
  "I have a parent conference with a Spanish-speaking family. What do I say?",
  "What the child knows first; then the four English levels in one sentence each; then one "
  "thing the family can do at home in Spanish. The Family Conference Kit has the interpreter "
  "checklist, the fifteen-minute script in both languages with audio, the report card "
  "explained, six questions for the family to ask, and a builder that prints the bilingual "
  "take-home summary.",
  [("The Family Conference Kit", "family-conference-kit.html"),
   ("The English Test, Explained for Families", "elpt-family-guide.html")]),

 ("teachers",
  "I have English learners in my class and no EL training. What do I do in tomorrow's lesson?",
  "Five things: teach a few key words first, post sentence starters, seat each English learner "
  "with a partner, make the reading easier, and check each student with one question. The EL "
  "Lesson Planner writes all five for your own standard and your own students in about a "
  "minute — tap, no typing — and tells you why each one helps. Extras are one step each, and "
  "the last step prints one complete plan.",
  [("EL Lesson Planner", "el-lesson-planner.html"),
   ("Read Your Roster", "read-your-roster.html")]),

 ("teachers",
  "How do I grade an English learner fairly — can I take off points for grammar?",
  "Not on a content assignment: grade the content, mark one language feature separately. "
  "Grade It Fair does it with your own materials — paste a rubric and it splits content from "
  "language with a lane-fair expectation for each; paste a quiz and it flags the language that "
  "gets in the way and writes the four-lane version with a fair answer per lane; score one "
  "piece of work with the two apart.",
  [("Grade It Fair", "grade-it-fair.html"),
   ("Read Your Roster", "read-your-roster.html")]),

 ("teachers",
  "Where are the short answers to the questions content teachers always ask about ELs?",
  "Straight Answers: forty of them — grammar points, Google Translate on the test, why he is "
  "still an EL after three years, honors and AP, what to say to the parent, what the law "
  "actually requires of you — each in about a hundred words, with the rule and the tool. "
  "Searchable and printable.",
  [("Straight Answers", "straight-answers.html"),
   ("For Content Teachers", "content-teachers.html")]),

 ("teachers",
  "My roster says ELPT Level 2 next to a student's name. What does that mean for my class?",
  "A level is a measure of English, not of ability, and the four domain numbers matter more "
  "than the one overall. Read Your Roster decodes them: tap Listening, Speaking, Reading and "
  "Writing and it tells you what the student can do in your biology or algebra class right now, "
  "which assessment formats are a fair measure of content and which still measure English, the "
  "accommodations Mississippi allows on MAAP for that profile, and three moves for tomorrow. "
  "Paste the whole roster to see the class by lane and which domain to plan around.",
  [("Read Your Roster: the ELPA21 Level Decoder", "read-your-roster.html"),
   ("EL Accommodations Quick Cards", "accommodations-cards.html")]),

 ("teachers",
  "I have an English learner in my class and I don't teach English. Where do I start?",
  "Post a language goal next to your content objective, give one sentence frame, and "
  "let the student talk before writing. Those three moves cost about two minutes a "
  "lesson and change what the student can produce. If you only do one thing this week, "
  "sit the twelve-minute simulation first — it is faster than being told.",
  [("Sheltered: 12 minutes as an EL", "sheltered.html"),
   ("The EL Field Guide", "https://radan55.github.io/el-field-guide/")]),

 ("teachers",
  "I don't speak Spanish. How do I use my students' Spanish without translating my whole class?",
  "You don't translate; you let students think and talk in any language and write in English. "
  "Using Spanish in the Content Classroom is a 40-page guide for teachers who speak no Spanish: "
  "the cognates already in your textbook (and the false friends), Talk → Plan → Write, "
  "Preview-View-Review, a phrase bank, fair assessment, and a sample lesson for Algebra I, "
  "Biology, U.S. History and English II. Cognate Hunt lights up the words your Spanish "
  "speakers already know in any reading you paste.",
  [("Using Spanish in the Content Classroom", "using-spanish-content-classroom.html"),
   ("Cognate Hunt", "cognate-hunt.html")]),

 ("teachers",
  "Can our faculty learn enough Spanish to greet students and call home, without hiring a trainer?",
  "Yes — in ninety minutes, led by whoever is willing. Spanish for Teachers is a workshop any "
  "teacher can run from the page: five pronunciation rules, students' names said right, the "
  "directions a class hears every day, encouragement, the fifteen things students say to a "
  "teacher, and a two-minute good-news call home. Every phrase plays in a Spanish voice, each "
  "round has a timer and a projector mode, and the packet prints. It is survival Spanish for the "
  "classroom, not fluency, and it says so.",
  [("Spanish for Teachers: a 90-Minute Workshop", "spanish-for-teachers.html"),
   ("Spanish for Teachers: the 6-Module Course", "spanish-course/"),
   ("Teacher Handout Folder: Using Spanish", "using-spanish-handouts.html")]),

 ("teachers",
  "Is there a full Spanish course for teachers, not just a one-time workshop?",
  "Yes — six modules, self-paced, about an hour each. Spanish for Teachers: the Course goes from "
  "names and greetings through classroom directions, praise and check-ins, academic language "
  "and the family call. Every phrase plays in a Spanish voice, the practice checks itself, each "
  "module ends with a quiz and a desk cheat sheet, and the whole thing ends with role-play "
  "stations and a certificate. A 64-page workbook with the answer key prints as PDF or Word.",
  [("Spanish for Teachers: the 6-Module Course", "spanish-course/"),
   ("Spanish for Teachers: a 90-Minute Workshop", "spanish-for-teachers.html")]),

 ("teachers",
  "Is there a one-page version of the Using Spanish guide I can print for my department?",
  "Yes — a folder of ten. The Teacher Handout Folder has a cognate list for each subject "
  "with the false friends, a Spanish phrase bank with how to say each line, sentence frames "
  "by ELPA21 level, a newcomer first-week checklist, a good-news family call script, and "
  "a do's-and-don'ts page. Print the one you need or hand the whole PDF to a PLC.",
  [("Teacher Handout Folder: Using Spanish", "using-spanish-handouts.html"),
   ("Using Spanish in the Content Classroom", "using-spanish-content-classroom.html")]),

 ("teachers",
  "My ELs read the passage twice and still miss the question. What is the simplest fix?",
  "Have them read the question first. Read the Question First is a three-step move — spot "
  "the key words, say what you need to find, read and prove it — on one bilingual poster, "
  "with a question-word key and a worked example. The ELPA21 Question Types Guide shows "
  "the item shapes they will meet on the test.",
  [("Read the Question First", "read-the-question-first.html"),
   ("ELPA21 Question Types Guide", "elpa-question-types-guide.html")]),

 ("teachers",
  "What do ELPA21 levels 1–5 actually mean for my classroom?",
  "Levels 1–2 need visuals, frames and the home language as a bridge. Levels 3–4 can "
  "handle grade-level text once the vocabulary is pre-taught. A student at Level 4 in "
  "all four domains exits the program. The Can-Do checklist is the plainest version of "
  "this — eighty statements a student scores themselves.",
  [("My English Can-Do Checklist", "can-do-checklist.html"),
   ("The ELPT, explained", "elpt-family-guide.html")]),

 ("teachers",
  "Can I grade an English learner the same way as everyone else?",
  "Grade the content, and grade it against the accommodations written in the student's "
  "Language Service Plan. Read-aloud, extra time, a word-to-word glossary — if it is on "
  "the plan it is not optional. Give language feedback separately, on one pattern at a "
  "time, so the grade still tells the truth about your subject.",
  [("EL Accommodations Quick Cards", "accommodations-cards.html"),
   ("LSP Builder", "lsp-builder.html")]),

 ("teachers",
  "Where can I get a 45-minute PD on English learners for my department?",
  "Two that need no facilitator. \"Every Teacher Is a Language Teacher\" is a self-paced "
  "module with sections for general-education, special-education and administrative "
  "staff. Sheltered runs a whole faculty through twelve minutes as an EL and lands "
  "harder — budget twenty-five minutes for the room.",
  [("Every Teacher Is a Language Teacher",
    "https://radan55.github.io/everyteacherisalanguageteacher/"),
   ("Sheltered", "sheltered.html")]),

 ("teachers",
  "I need tomorrow's lesson scaffolded and I have one planning period.",
  "Paste what you already teach into the EL Assistants and get it back in four lanes, "
  "or give EL Bridge a Mississippi standard and let it build the lesson, a leveled text "
  "or MAAP-style items. Both run on whichever AI you already have, and neither asks for "
  "a student name.",
  [("EL Assistants", "el-assistants.html"), ("EL Bridge Mississippi", "el-bridge.html")]),

 ("teachers",
  "Which tech tools are worth my time right now?",
  "Six verified this month, all free and Chromebook-ready, with a classroom use named "
  "for each lane and a watch list for what is not ready. One more is added every "
  "Tuesday, so it is worth a look at the start of a unit rather than once a year.",
  [("EL Tech Radar", "tech-radar.html")]),

 ("teachers",
  "What's actually new in EL teaching this year — and what's just a trend?",
  "Eight ideas shaping the year, each tagged by how strong the evidence behind it is, "
  "with the sources attached: Science of Reading \"yes AND,\" what does and does not "
  "transfer across languages, Key Language Uses, time-boxed newcomer programs, "
  "co-teaching, teacher-in-the-loop AI, and Mississippi's four-domain exit rule.",
  [("Field Notes", "field-notes.html")]),

 ("coordinators",
  "What has to be in a student's folder to survive an MDE monitoring visit?",
  "Home Language Survey, the screener and every annual ELPT score, a current Language "
  "Service Plan with measurable goals in all four domains, parent notification letters "
  "in a language the family reads, and four years of monitoring after exit. The "
  "self-audit walks all thirty-three items and prints what is missing.",
  [("EL Program Self-Audit", "el-audit.html"),
   ("EL Program Compliance Calendar", "el-compliance-calendar.html")]),

 ("coordinators",
  "How does EL progress count in the Mississippi accountability model?",
  "The §15 EL Progress component is worth 5 percent of the model and is computed from "
  "the ELPT overall scale score against a five-year trajectory to proficiency. A "
  "student can gain a level and still miss their target, which is why growth has to be "
  "read against years in program rather than against last year alone.",
  [("EL Outcomes Dashboard", "el-outcomes.html"),
   ("Evaluate Your Own EL Program", "el-evaluate.html")]),

 ("coordinators",
  "How do I know whether our EL program is actually working?",
  "Ask it as six questions, in order, and answer each one from your own data: who is in "
  "the program, are they learning English, are they getting the same education as "
  "everyone else, and what is causing the gap. That is the method a consulting firm "
  "sells. It is written out here so your own team can run it.",
  [("Evaluate Your Own EL Program", "el-evaluate.html"),
   ("For district leaders", "leaders.html")]),

 ("coordinators",
  "Is there a ready-made year plan for a combined Emerging + Progressing block?",
  "One theme calendar, two language lanes: eight units mapped week by week with grammar "
  "ladders, ELP and MS CCRS codes, writing products, ELPA21 mirror tasks, a 90-minute "
  "block template and an assessment calendar built back from the ELPT window.",
  [("36-Week EL Curriculum",
    "https://radan55.github.io/RichardDaniel/curriculum-36/"),
   ("36-Week Language Functions",
    "https://radan55.github.io/RichardDaniel/language-functions/")]),

 ("students",
  "Where can I practice the ELPA21 listening test?",
  "ELPA21 Listening Practice works like the real listening items: you hear a direction, a "
  "sentence or a short talk, then tap the picture or move the card that matches. Slow the "
  "voice down, turn on the words, and try again until you get it.",
  [("ELPA21 Listening Practice · Set 1", "elpa21-listening/"),
   ("ELPA21 Listening Practice · Set 2", "elpa21-listening-2/"),
   ("English On Your Own", "english-on-your-own.html")]),

 ("students",
  "Why can't I stop scrolling, and what can I do about it?",
  "Because the app is built to hold you: a feed with no end, a red badge that pulls you "
  "back, and a reward you can never predict. Your Attention Is for Sale lets you feel all "
  "three for sixty seconds, then read why they work and practice the test questions that "
  "go with the text. English with Spanish under every line; it reads aloud.",
  [("Your Attention Is for Sale", "https://radan55.github.io/Stormattention/"),
   ("English On Your Own", "english-on-your-own.html")]),

 ("students",
  "How can I practice for the English test on my own?",
  "English On Your Own is built to the real ELPA21 blueprint for grades 9–12 — all "
  "twenty-two task types plus a sixty-item practice form that gives you a level for "
  "each skill. It records your speaking and checks what you actually said. Directions "
  "come in six languages. No account, no teacher needed.",
  [("English On Your Own", "english-on-your-own.html"),
   ("ELPA21 Reading Studio", "https://radan55.github.io/elpa21-reading-studio/")]),

 ("students",
  "I just arrived. What do I need to know about school here?",
  "Start with the guide — how school works, enrolling, a school day, grades and "
  "graduation, your rights, and a sixty-word glossary, with English beside Spanish, "
  "Vietnamese, Arabic, Chinese or Haitian Creole. Then point your Chromebook camera at "
  "the room and learn the words that are already around you.",
  [("Your Guide to School in the U.S.", "newcomer-guide.html"),
   ("Storm Lens", "storm-lens/")]),

 ("students",
  "How do I stop my students from writing run-on sentences?",
  "Storm Sentence Lab is a run-on clinic for grades 9–12. Students tap the seam where the "
  "second idea begins, choose one of four fixes (period, comma + FANBOYS, semicolon, "
  "subordinator) and hear why it fits, then paste their own paragraph into a checker. Six "
  "grammar stations, a 60-second Sentence Surgery game, a Daily Dose for 180 days and a "
  "student-controlled English/Spanish toggle. The Coach Lab tab gives the teacher six "
  "ten-minute mini-lessons, Level 3 to Level 4 model pairs and a printable anchor chart.",
  [("Storm Sentence Lab", 'https://radan55.github.io/Stormsentencelab/'),
   ("Storm Grammar Calisthenics", "grammar-calisthenics/")]),

 ("classroom",
  "Where can I find materials in my student's home language?",
  "Bilingual Resources, K-12 is a searchable directory of 229 entries for English, math, "
  "history and science at every school level. Each entry says what is actually in the "
  "student's language, what it costs and one way to use it tomorrow. Spanish is covered "
  "level by level, and a separate tab lists resources in Arabic, Vietnamese, Chinese and "
  "Haitian Creole. For a family that arrived this week, start with the school guide.",
  [("Bilingual Resources, K-12", 'https://radan55.github.io/stormelresourcelist-/'),
   ("Your Guide to School in the U.S.", "newcomer-guide.html")]),

 ("classroom",
  "How can my department get better at the reading and writing in our own subject?",
  "The Teacher Literacy Lab has three tools that work together. Text X-Ray marks what makes "
  "your own textbook hard for English learners and turns a passage into a student handout. "
  "Juicy Sentence Studio gives every course (Biology I, U.S. History, Algebra I, English II) "
  "one hard sentence a week for 36 weeks, unpacked in ten minutes, in English and Spanish. "
  "The Teacher Writes Too is a 12-session PLC where teachers write under the conditions "
  "their students face, with a facilitator kit and certificate.",
  [("The Teacher Literacy Lab", "literacy-lab/"),
   ("Monday Moves", "monday-moves.html")]),

 ("elteacher",
  "How do I teach phonics to a student who cannot read English yet?",
  "Storm Phonics Lab puts three tools in one place. Start with the Easy Guide to Teaching "
  "Phonics, a ten-minute read on what to teach in order and the 15-minute daily lesson. "
  "Then open Phonics Coach, which teaches one lesson aloud for each of 187 school days. For "
  "a teenager learning to read from the beginning, use Storm Readers: 120 lessons in eight "
  "stages with a voice coach and 48 decodable readers written for grades 9-12.",
  [("Storm Phonics Lab", 'https://radan55.github.io/stormphonicslab/'),
   ("My First 100 Words at School", "first-100-words.html")]),

 ("elteacher",
  "How do I prepare my students for the ELPT this spring?",
  "Teaching the ELPT is a page-turning special issue with one feature per domain: what the "
  "Reading, Writing, Listening and Speaking items actually ask, a daily routine you can run "
  "with a live timer, six skills taught explicitly, four lanes of support, and the four test "
  "moves students need before the window. A coach reads each page aloud, and the toolkit page "
  "puts all sixteen test moves on the wall.",
  [("Teaching the ELPT · Special Issue", "teaching-the-elpt.html"),
   ("ELPA21 Reading Studio", "https://radan55.github.io/elpa21-reading-studio/")]),

 ("classroom",
  "Is there a new issue of the EL Publishing magazine?",
  "Yes: The Language of Belonging, the November 2026 issue, is out. Twenty-six pages for "
  "grades 9–12 built around belonging through contribution: a teaching feature with three "
  "lanes of support, a reading lab, voice studio, language workshop and literary lens, "
  "community pages, a 15-lesson November plan, an original check and the teacher keys. "
  "Free PDF, every page previewed on the hub.",
  [("The Language of Growth · January 2027", "el-magazine-2027-01.html"),
   ("The Language of Home · December 2026", "el-magazine-2026-12.html"),
   ("The Language of Belonging · November 2026", "el-magazine-2026-11.html"),
   ("Every Teacher · Issue No. 1 · Fall 2026", "https://radan55.github.io/everyteachermagazineeditionone/"),
   ("Teaching the ELPT · Special Issue", "teaching-the-elpt.html"),
   ("The Field Atlas · October 2026", "https://radan55.github.io/elpa21speaking01/october/")]),

 ("students",
  "How can I practice English grammar a little every day?",
  "Storm Grammar Calisthenics is a daily fifteen-minute workout led by a bilingual coach: "
  "one grammar move a week for thirty-six weeks, with a Spanish bridge, reps for both the "
  "Emerging and Progressing lanes, a quick write and three exit checks. Sentence Lab is the "
  "printable packet that goes with it.",
  [("Storm Grammar Calisthenics", "grammar-calisthenics/"),
   ("Sentence Lab", "sentence-lab.html")]),

 ("students",
  "Is there something to read that was written for students like me?",
  "Many Voices is a magazine for multilingual high-school students. The Mississippi EL "
  "Library has 187 leveled readables across five volumes. And Sentence Lab puts sixteen "
  "grammar features in real school scenes, with a Newcomer lane and a Progressing lane "
  "on every page.",
  [("Many Voices", "https://radan55.github.io/elstudentmagazine01/"),
   ("Sentence Lab", "sentence-lab.html")]),

 ("families",
  "¿Mi hijo tiene que salir de sus clases regulares para recibir apoyo de inglés? / "
  "Does my child have to leave regular classes for English support?",
  "No. Los servicios de inglés se suman a las clases regulares; nunca reemplazan "
  "matemáticas, ciencias ni historia. Usted puede pedir el plan de servicios de su hijo "
  "en cualquier momento. — No. English services are added to regular classes; they never "
  "replace math, science or history. You may ask for your child's service plan at any "
  "time.",
  [("El examen de inglés, explicado", "elpt-family-guide.html"),
   ("Guía de la escuela en EE. UU.", "newcomer-guide.html")]),

 ("families",
  "¿Cómo puedo ayudar en casa si no hablo inglés? / "
  "How can I help at home if I don't speak English?",
  "Lea con su hijo en español, hable de la escuela en español y pídale que le explique "
  "lo que aprendió. Un español fuerte acelera el inglés. — Read with your child in your "
  "language, talk about school in your language, and ask them to explain what they "
  "learned. A strong first language speeds English up; it does not slow it down.",
  [("Camino a la graduación", "graduation-roadmap.html"),
   ("Mis primeras 100 palabras", "first-100-words.html")]),
]
