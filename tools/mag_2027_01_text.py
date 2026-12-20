"""Shared text for Issue No. 5, The Language of Growth (January 2027).

Both builders read from here, so the print edition (make-magazine-2027-01.py,
make-elpa21-insert-2027-01.py) and the interactive edition
(make-magazine-2027-01-interactive.py) always say the same thing.
All passages, scripts and items are original EL Publishing classroom material.
"""

ISSUE = {
    "no": 5, "month": "January 2027", "title": "The Language of Growth",
    "slug": "el-magazine-2027-01", "tagline": "Many Voices · One Storm",
    "dek": "A new semester, the ELPA21 window ahead, and one routine that makes growth something students can see.",
}

# ---------------- reading lab (magazine pages 9–10) ----------------
SEED_TITLE = "The Seed Library on the Second Floor"
SEED_DEK = "How one envelope of bean seeds grew into a library that lends things you give back in the fall."
SEED = [
    "In January, the library at Westfield High looked the way it always looked: quiet tables, a printer that jammed on "
    "Tuesdays, and a cart of books nobody had shelved. Ana Lucía Pérez studied there every day at lunch. She had arrived "
    "from the mountains of Guatemala the summer before. She was sixteen, and there was one thing she missed even more than "
    "her friends: her grandmother's garden.",
    "Her grandmother had saved seeds her whole life. Every fall she dried the best beans, squash seeds and chiles on a tray, "
    "folded them into paper envelopes, and wrote the name and the year on each one in pencil. When Ana Lucía left, her "
    "grandmother pressed one envelope into her hand. It said <i>frijol, 2025</i>. “Plant them where you are,” she said.",
    "The problem was that Ana Lucía lived in an apartment with no yard. She asked the librarian, Mr. Okonkwo, whether the "
    "school had a garden. It did not. But he showed her an article about seed libraries: collections where people "
    "“borrow” seeds in the spring, grow the plants, and “return” new seeds from the harvest in the fall. “A library can lend "
    "more than books,” he said.",
    "Ana Lucía wrote a proposal in English with help from her EL teacher. It had three parts: what a seed library is, what "
    "it would cost, and who would run it. The cost was the hard part, until she found an old card catalog in a storage "
    "room, a wooden cabinet with sixty small drawers. The principal said she could use it, as long as every drawer was "
    "labeled clearly.",
    "The labels became the best part. Each drawer named its plant in English, Spanish and Vietnamese: <i>tomato · tomate · "
    "cà chua</i>, <i>bean · frijol · đậu</i>. Then the agriculture class asked a scientist's question: would old seeds still "
    "grow? They placed ten seeds from each envelope on a wet paper towel, waited a week, and counted. Nine of the ten "
    "beans from 2025 sprouted.",
    "Families started bringing seeds. A grandfather brought okra he had saved for thirty years. A ninth grader brought "
    "sunflower seeds from a bird feeder. The class tested them too, and not one sprouted, because they had been roasted. "
    "Everyone laughed, including the ninth grader, who wrote “ROASTED · DO NOT PLANT” on a card and taped it to the "
    "cabinet himself.",
    "In south Mississippi, many gardeners start tomato and pepper seeds indoors in late winter, so the timing worked. By "
    "March the library had lent its first two hundred packets. Ana Lucía planted her grandmother's beans in a bucket on "
    "the balcony. In October she opened drawer 12 and returned a new envelope. On the front, in pencil, she wrote: "
    "<i>frijol, 2027</i>.",
]
SEED_WORDS = "proposal, collection, borrow, return, label, sprout, harvest, donation"

# ---------------- voice studio: listening (page 11) ----------------
RADIO = [
    ("HOST", "Welcome back to <i>Neighborhood Hour</i>. My guest is Tomás, a junior who has recorded himself speaking English every Friday since September. Tomás, why Fridays?"),
    ("TOMÁS", "Because Friday is the day I'm most tired. My teacher said, if you sound better on a tired Friday, you are really better."),
    ("HOST", "What do you record?"),
    ("TOMÁS", "One minute, always the same question: What did I learn this week? I use my phone, and I don't stop, even when I make a mistake."),
    ("HOST", "How many recordings do you have?"),
    ("TOMÁS", "Seventeen."),
    ("HOST", "Have you gone back and listened to the first one?"),
    ("TOMÁS", "Last week, for the first time. It was painful. I said “um” twenty-two times. I counted. In the newest one, I said it four times. And in September I only used the present tense. Now I say things like “I used to think” and “Next week I'm going to.”"),
    ("HOST", "What surprised you most?"),
    ("TOMÁS", "That I didn't notice the change while it was happening. Every week felt the same. You only see growth when you compare two recordings that are far apart."),
    ("HOST", "What's your goal for the spring?"),
    ("TOMÁS", "To explain a science lab out loud without reading my notes. The recordings will tell me if I did it."),
    ("HOST", "Tomás, thank you. Keep recording."),
]

# ---------------- literary lens (pages 15–16) ----------------
STORY_TITLE = "Slow Is How Fast Happens"
STORY_DEK = "Original fiction: a trumpet, a metronome, and eight measures that would not behave."
STORY = [
    ("1", "Measures 33 to 40 were the problem. Everything else in the march Wilmer could play. But those eight measures were "
          "a staircase of sixteenth notes that ran up and down so fast that his fingers tripped over each other, and every "
          "time he reached measure 37 the whole thing fell apart, like a stack of plates."),
    ("", "“Again,” said Mr. Delacroix, and the band played it again, and again Wilmer's part fell down the stairs. The winter "
         "concert was three weeks away."),
    ("", "After rehearsal Mr. Delacroix waved him over. He did not look angry. He held out a small black metronome. “What "
         "speed is the march?” he asked."),
    ("", "“One hundred twelve,” Wilmer said."),
    ("", "Mr. Delacroix turned the dial to 60. “Play measures 33 to 40 at this speed. Perfectly. Every note. When you can do "
         "it three times in a row with no mistakes, move the dial up one notch. Not two. One.”"),
    ("", "“Sixty is too slow,” Wilmer said. “It sounds like a funeral.”"),
    ("", "“Slow is how fast happens,” said Mr. Delacroix."),
    ("2", "That night, in the practice room, Wilmer set the metronome to 60 and felt ridiculous. Each note sat in the air long "
          "enough to hear whether it was right. Several were not. At 60 he could hear that he had been pressing the third "
          "valve a hair too late in measure 37 for weeks. At full speed, the mistake had been hiding inside the noise."),
    ("", "His grandmother had a saying for this. When he was small and rushed to tie his shoes, she would say, <i>Despacio se "
         "va lejos.</i> Slowly, you go far. He had always thought it was something grandmothers said to keep children from "
         "running in the kitchen."),
    ("", "By Friday he was at 72. The following Wednesday, 88. Some days the dial did not move at all, and on one bad Monday "
         "he had to move it back down, which felt like losing. He wrote the number in pencil on the corner of his music "
         "every day, so the page became a column of small, stubborn numbers."),
    ("3", "Something strange happened in English class that same month. Wilmer had been in the United States for a year and "
          "a half, and when he spoke in class he talked fast, to get it over with, so nobody could catch his mistakes. Ms. "
          "Haddad asked him to explain his answer about the reading, and he started fast, out of habit, and then he heard "
          "himself. He slowed down. He said each word as if it were a note at 60. He said “although” in the right place. "
          "Ms. Haddad nodded and wrote something on her clipboard, and he realized she had understood all of it."),
    ("", "By the week of the concert, the numbers on the corner of his page read 60, 72, 88, 100, 104, 108. On the morning "
         "of the dress rehearsal, he wrote 112."),
    ("4", "On the night of the concert, the auditorium smelled like floor wax and someone's perfume. When the band reached "
          "measure 33, Wilmer did not think about the stairs. He thought about the practice room and the slow, patient click "
          "of the metronome. His fingers went up and down the staircase and did not trip."),
    ("", "Afterward, in the hallway, a freshman trumpet player with a cracked case caught his sleeve. “How did you get "
         "measure 37?” she asked. “I can't get it. It falls apart every time.”"),
    ("", "Wilmer thought about it. Then he reached into his case and held out the small black metronome."),
    ("", "“Start at sixty,” he said."),
]

# ---------------- student check (page 23) ----------------
CHECK_TEXT = (
    "My name is Daniela, and this semester I am going to improve my writing. In the fall I used to write very short answers, "
    "usually one sentence. My teacher showed me my September writing sample, and it had only eleven words. My goal is to "
    "write a paragraph of at least five sentences with one reason and one example. Every Friday I will write for ten minutes "
    "and count my sentences. I am also going to use the word <i>because</i> in every paragraph so that my reader knows my "
    "reason. By March, I want my paragraph to be strong enough to explain a science lab. If I miss a Friday, I will write "
    "on Monday instead."
)
CHECK_MC = [
    ("What is Daniela's goal?", ["to read more books in English", "to write a paragraph of at least five sentences with a reason and an example", "to finish her science lab early", "to write only on Fridays"], [1], "Her goal is stated in the fourth sentence."),
    ("Which sentence shows her evidence from the past?", ["“My teacher showed me my September writing sample, and it had only eleven words.”", "“Every Friday I will write for ten minutes.”", "“By March, I want my paragraph to be strong enough to explain a science lab.”", "“If I miss a Friday, I will write on Monday instead.”"], [0], "Evidence is something she can check: the September sample with eleven words."),
    ("Why does Daniela plan to use <i>because</i>?", ["Her teacher requires it in every sentence.", "So that her reader knows her reason.", "It makes the paragraph longer.", "It is the only connector she knows."], [1], "The text says “so that my reader knows my reason.”"),
    ("Which phrase tells about a past habit that stopped?", ["“I am going to improve”", "“I used to write very short answers”", "“I will write for ten minutes”", "“I want my paragraph”"], [1], "<i>used to</i> + verb = a past habit."),
    ("What will Daniela do if she misses a Friday?", ["skip that week", "write twice the next Friday", "write on Monday instead", "ask her teacher for help"], [2], "Last sentence."),
    ("Which <b>two</b> things will Daniela measure? Choose <b>two</b>.", ["the number of sentences she writes", "how many books she reads", "whether she uses <i>because</i>", "her score on the ELPA21"], [0, 2], "She counts sentences and uses <i>because</i> in every paragraph."),
]

# ---------------- ELPA21-style insert (pages 35–42) ----------------
INS_A_TEXT = (
    "Every January, Mr. Ruiz gives his students a blank index card and one question: What is one thing you want to be able "
    "to do in English by May? Students write their answer, sign the card, and seal it in an envelope. He does not read the "
    "cards. In May he hands the envelopes back, and students open them in class. Some students laugh because their goal "
    "now seems small. Others are surprised to discover that they reached a goal without noticing. Mr. Ruiz says the "
    "envelopes are the most popular lesson of the year, even though he never sees what is inside."
)
INS_A = [
    ("What do students write on the index card?", ["a list of words they do not know", "one thing they want to do in English by May", "a letter to Mr. Ruiz", "their grades from the fall"], [1]),
    ("Which word could replace <u>discover</u> in the paragraph?", ["forget", "find out", "explain", "decide"], [1]),
    ("Why is it surprising that the lesson is popular?", ["Students do not like writing.", "Mr. Ruiz never reads the cards.", "The cards are opened in January.", "Students must buy the envelopes."], [1]),
]
INS_B_TITLE = "Why Cramming Fails"
INS_B = [
    "Many students study the night before a test, sometimes for hours. Scientists call this <i>massed practice</i>, and "
    "it can feel effective. The material seems familiar the next morning. A week later, however, much of it is gone.",
    "A different method works better over time. In <i>spaced practice</i>, a student studies the same material in "
    "shorter sessions spread over several days. Research going back more than a century has found that people remember "
    "more when practice is spaced out, even when the total study time is the same.",
    "One reason is that forgetting a little is useful. When a student returns to material after a day or two and has to "
    "work to remember it, the effort strengthens the memory. Sleep helps too. While we sleep, the brain replays and "
    "organizes what we learned during the day.",
    "For a language learner, this means ten minutes of English practice every day is likely to do more than one long "
    "session on the weekend. The method is slower to feel good, but faster to work.",
]
INS_B_Q = [
    ("What is the main idea of the passage?", ["Students should never study the night before a test.", "Spaced practice helps people remember more over time than cramming.", "Sleep is more important than studying.", "Language learners should study only on weekends."], [1]),
    ("According to the passage, what happens a week after massed practice?", ["The student remembers everything.", "Much of the material is forgotten.", "The student feels more tired.", "The material becomes easier to read."], [1]),
    ("Which <b>two</b> reasons does the passage give for why spaced practice works? Choose <b>two</b>. (2 points)", ["The effort of remembering strengthens the memory.", "Shorter sessions are more fun.", "Sleep helps the brain organize what was learned.", "Teachers give fewer tests."], [0, 2]),
    ("What does the author mean by “slower to feel good, but faster to work”?", ["Spaced practice takes more total hours.", "Spaced practice feels less effective at first but gives better results.", "Cramming is faster and better.", "Students feel good when they study slowly."], [1]),
]
INS_L = [
    ("ANNOUNCEMENT", [("SPEAKER", "Good morning, Westfield. The seed library on the second floor opens next Tuesday. You can borrow up to three packets of seeds at a time. Bring your student ID, and fill out a short card so we know what you planted. In the fall, please return seeds from your harvest. Questions? See Mr. Okonkwo in the library.")]),
    ("CONVERSATION", [("MAYA", "Are you studying for the vocabulary quiz tonight?"), ("LEO", "I was going to study for two hours tonight."), ("MAYA", "Two hours? The quiz is on Friday. Why not do twenty minutes a day?"), ("LEO", "Because I always forget until Thursday."), ("MAYA", "Then put a reminder on your phone. I'll quiz you at lunch on Wednesday."), ("LEO", "Okay. Twenty minutes today, and lunch on Wednesday.")]),
    ("SHORT LECTURE", [("TEACHER", "Today we're looking at why plants on a windowsill lean toward the glass. Plants contain a chemical called auxin that helps cells grow longer. When light comes from one side, auxin collects on the shady side of the stem. The cells on the shady side grow longer than the cells on the sunny side, so the stem bends toward the light. Scientists call this phototropism. If you turn the pot around, the plant will slowly bend back toward the window.")]),
]
INS_L_Q = [
    ("Where is the seed library?", ["in the cafeteria", "on the second floor", "in the agriculture room", "in the front office"], [1]),
    ("What must students bring to borrow seeds?", ["a packet of seeds", "their student ID", "a note from home", "a flowerpot"], [1]),
    ("What does Leo plan to do at first?", ["study for two hours the night before", "skip the quiz", "study with Maya every day", "ask the teacher for more time"], [0]),
    ("What do Leo and Maya agree on at the end?", ["two hours on Thursday", "twenty minutes today and a quiz at lunch on Wednesday", "studying together after school", "no studying until Friday"], [1]),
    ("Why does a stem bend toward the light?", ["Light pushes the stem.", "Cells on the shady side grow longer.", "The plant needs water.", "Cells on the sunny side grow longer."], [1]),
    ("What happens if you turn the pot around?", ["The plant stops growing.", "The plant bends back toward the window.", "The auxin disappears.", "The leaves fall off."], [1]),
]
INS_EDIT = [
    ("Last year I <u>use to</u> study only on weekends.", ["used to", "using to", "am used", "(no change)"], [0]),
    ("This semester I <u>going to</u> practice every day.", ["will going to", "am going to", "go to", "(no change)"], [1]),
    ("I write in my journal <u>because</u> it helps me remember new words.", ["so", "but", "although", "(no change)"], [3]),
    ("By March, I <u>will to explain</u> a lab without notes.", ["will explaining", "will explain", "explain will", "(no change)"], [1]),
]

# ---------------- the goal card (interactive + page 5) ----------------
GOAL_FIELDS = [
    ("domain", "The domain I'm growing", "Listening, Speaking, Reading or Writing"),
    ("know", "Know it · where I am now", "Right now I can ____, but I can't yet ____."),
    ("aim", "Aim it · my next step", "By ____, I will be able to ____."),
    ("plan", "My plan", "Every ____, I will ____ for ____ minutes."),
    ("show", "Show it · my evidence", "I will know I grew when ____."),
]

# ---------------- the countdown (pages 6–7) ----------------
COUNTDOWN = [
    ("6", "Get ready", "Device, headset and format", "Run the Dress Rehearsal stations: headset, microphone, typing without spell-check, scrolling and highlighting, flag-and-review. Every student hears their own recorded voice once."),
    ("5", "Listening", "Hear it twice, note it once", "Teach a three-box note grid (who · what · why). Students listen to a two-minute talk twice and answer from notes, not memory."),
    ("4", "Reading", "Read the question first", "Students read every question before the passage, underline the task word (main idea, detail, infer), then read with a purpose."),
    ("3", "Writing", "Plan, write, check", "Two-minute plan, ten-minute draft, two-minute check for capitals, verb tense and one connector. Type it, because the test is typed."),
    ("2", "Speaking", "Answer, reason, example", "Practice the three-part spoken answer into a headset. Play back. Count the parts. Aim for complete sentences over speed."),
    ("1", "Rest and review", "Confidence week", "Light review, one practice of each task type, an early night before test days, and a calm word from every teacher who sees them."),
]
