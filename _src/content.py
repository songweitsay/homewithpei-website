"""Shared bilingual copy for the site. Every entry is (English, Traditional Chinese).
Facts come only from the existing site. Q() adds a review note that visitors never see
unless the preview bar's "Questions" switch is on."""
import html

FORM = "https://docs.google.com/forms/d/e/1FAIpQLSf3iXsRpRAE9rNngCSEGZaNsWlZ-PfiyxAsK4KGzyacqan_Ag/viewform?usp=sf_link"
MAIL = "info@homewithpei.com"
SPOTIFY = "https://podcasters.spotify.com/pod/show/letstalkwengnkung/"


def Q(text):
    return f'<span class="q" hidden>{html.escape(text)}</span>'


# ---------- Core ----------
HERO = ("Occupational therapy and parenting support, in your home",
        "到府職能治療與親職諮詢，陪您一起走")
HERO_SUB = ("With Dr. Fan-Pei Kung, OTD, OTR/L. In English, Chinese and Taiwanese, serving the Seattle Eastside area of Washington State: Bellevue, Redmond, Kirkland and Renton.",
            "由 Dr. Fan-Pei Kung（OTD, OTR/L）提供，英、中、台文皆可，服務範圍為華盛頓州西雅圖東區：Bellevue、Redmond、Kirkland 與 Renton。")
CTA = ("Book a free 20-minute call", "預約 20 分鐘免費諮詢")
CTA_SHORT = ("Free 20-minute call", "免費諮詢 20 分鐘")
HOUSE_Q = ("Where does the day get stuck?", "一天當中，哪個時刻最容易卡住？")

STORY = [
    ("Home is where a child's learning begins. 陪 (<i>péi</i>) means to keep someone company, to be there beside them.",
     "「家」是每一個生命學習成長的發源地；「陪」，是陪在身邊、一起走。"),
    ("Dr. Kung founded Home & Pei Parenting for first- and second-generation immigrant families who are raising children between cultures, often without relatives close by.",
     "Dr. Kung 創辦「Home陪 親子教育工作室」，希望支持第一代與第二代的跨文化移民家庭。許多父母定居海外，身旁沒有家人和長輩的陪伴與協助。"),
    ("You may have all the English you need to live and work here and still find it hard to choose between Eastern and Western ideas about raising children. Dr. Kung shares cross-cultural insight and professional knowledge, so that parents can grow and learn alongside their children.",
     "即使擁有在異鄉生活和工作的語言能力，在東西方文化交融的過程中，依然會遇到觀念和思維上的差異與挑戰。Dr. Kung 分享跨文化育兒的資源與專業知識，陪伴移民家庭和孩子一起學習、一起成長。"),
]

# ---------- Everyday moments (id, place, moment, intro, items, which service) ----------
OT = ("Occupational therapy", "職能治療")
PC = ("Parenting consultation", "親職諮詢")
EITHER = ("Occupational therapy or parenting consultation. We can sort it out on the call.",
          "職能治療或親職諮詢，通話時再一起釐清。")
ROOMS = [
    ("teen", ("Teen's room", "青少年的房間"), ("Growing more independent", "學習更獨立"),
     ("Daily life asks more of teenagers, at home and out in the community.", "到了青少年階段，家裡和社區生活的要求都變多了。"),
     [("Managing time, remembering and staying organized", "時間管理、記憶與組織能力"),
      ("Getting around, buying groceries, handling money", "搭乘交通工具、採買、金錢管理"),
      ("Life skills and transition planning with your family", "與家庭一起進行生活技能與轉銜規劃")],
     (OT[0], OT[1])),
    ("bath", ("Bathroom", "浴室"), ("Toileting, washing and bath time", "如廁、清潔與洗澡"),
     ("Small daily routines, built around how your family does things.", "每天的小習慣，依照您家的方式來建立。"),
     [("Using the toilet", "如廁"), ("Bath-time routine", "洗澡的作息"), ("Grooming and personal hygiene", "梳洗與個人衛生")], OT),
    ("bedroom", ("Bedroom", "臥室"), ("Dressing and bedtime", "穿衣與睡前"),
     ("The start and the end of the day.", "一天的開始與結束。"),
     [("Getting dressed, with buttons, zippers and other fasteners", "穿脫衣物，包括鈕扣、拉鍊"),
      ("Putting on and taking off shoes and socks", "穿脫鞋襪"),
      ("Keeping track of belongings", "整理自己的物品"), ("Bedtime routine", "睡前的作息")], OT),
    ("desk", ("Desk", "書桌"), ("Writing and schoolwork", "寫字與課業"),
     ("Handwriting support in both English and Chinese.", "中文與英文的書寫都能一起練習。"),
     [("Holding a crayon or pencil, using scissors, coloring, drawing", "握筆、用剪刀、著色、畫畫"),
      ("Copying shapes; forming English letters and Chinese characters", "仿畫圖形；書寫英文字母與中文字的筆順"),
      ("Spacing, staying on the line, and writing without tiring", "字的間距、寫在格線內、書寫的持續度"),
      ("Attention, working memory and organization", "專注度、工作記憶與組織能力")], OT),
    ("living", ("Living room", "客廳"), ("Feelings and cross-cultural influences", "情緒與跨文化的影響"),
     ("Where feelings, behavior and family expectations meet.", "情緒、行為和家人的期待，常常在這裡相遇。"),
     [("Managing feelings", "情緒調節"),
      ("Sensory processing and self-regulation", "感覺處理與自我調節"),
      ("Knowing how to respond to behavior", "如何回應孩子的行為"),
      ("Parenting a highly sensitive child", "陪伴高敏感的孩子"),
      ("Raising children between cultures and languages", "跨文化與雙語的教養")], EITHER),
    ("kitchen", ("Kitchen", "餐桌"), ("Mealtimes", "用餐"),
     ("Eating together, in the way your family eats.", "用您家的方式，一起好好吃飯。"),
     [("Feeding and eating independently", "進食與自己吃飯"),
      ("Picky eating and trying new foods", "挑食，以及嘗試新的食物"),
      ("Mealtime routines that fit your family's culture", "符合家庭文化的用餐習慣")], OT),
    ("play", ("Play area", "遊戲角落"), ("Moving and playing", "活動與遊戲"),
     ("Play is how children practice, alone and together.", "孩子在遊戲裡練習，自己玩，也和別人一起玩。"),
     [("Balance, core strength and coordination", "平衡、核心肌群與協調"),
      ("Ball skills and hand-eye coordination", "玩球與手眼協調"),
      ("Taking turns and staying with a game", "輪流，並持續參與遊戲"),
      ("Playing and connecting with other children", "與同儕互動和溝通")], OT),
    ("door", ("Front door", "門口"), ("Getting out the door", "出門"),
     ("Moving from one thing to the next can be the hardest part of the day.", "從一件事換到下一件事，常常是一天當中最難的。"),
     [("Moving between activities", "活動之間的轉換"), ("Going from home to school", "從家裡到學校"),
      ("Sensory needs and adapting the surroundings to help", "感覺需求，以及調整環境來幫助孩子")], OT),
]
NOT_DX = ("These are common reasons to ask for support. The list is not a diagnosis. Not sure it fits? Tell us on the free call.",
          "這些是家長常來詢問的原因，並不是診斷。不確定是否符合？免費諮詢時告訴我們就可以。")
DOCTOR = ("If your child suddenly changes, is in pain or hurt, or loses a skill they had, call your child's doctor first. In an emergency, call 911.",
          "如果孩子突然改變、疼痛、受傷，或失去原本會的能力，請先聯絡孩子的醫師。緊急情況請撥 911。")

_DAY = ['bedroom', 'kitchen', 'door', 'desk', 'play', 'living', 'bath', 'teen']
ROOMS.sort(key=lambda r: _DAY.index(r[0]))

# ---------- How it works ----------
STEPS = [
    (("Send the form or an email", "填寫表單或寄 Email"), ("English or Chinese is fine.", "中英文皆可。")),
    (("Hear back in 24 to 48 hours", "24–48 小時內收到回覆"),
     ("We will be in touch to set up your call.",
      "我們會與您聯繫，安排諮詢時間。")),
    (("Free 20-minute call", "20 分鐘免費諮詢"),
     ("By phone or video. Share your main concern and ask questions, including about cost. The call is not an evaluation.",
      "以電話或視訊進行。您可以說明主要的擔心，也可以詢問費用等問題。諮詢並不是評估。")),
    (("First appointment", "首次會談"),
     ("A conversation about your family and culture, your child's health and development, what they do well, what is hard, and the goals you would like.",
      "談談您的家庭與文化、孩子的健康與發展、擅長與覺得困難的事，以及您希望的目標。")),
    (("Evaluation", "評估"),
     ("A look at the areas that fit your child, with input from parents, teachers and your child.",
      "依孩子的需要評估適合的項目，並納入家長、老師和孩子自己的意見。")),
    (("Sessions at home", "到府治療"),
     ("Games, books and play, in English, Chinese or Taiwanese. Each session builds on the last, with practical activities to do together in between.",
      "透過遊戲、書本和活動進行，英、中、台文皆可。每次接續上一次，並提供兩次之間可以一起做的練習。")),
]
EVAL_INTRO = ("An occupational therapy evaluation is a careful look at what your child does well and what is hard right now. It leads to goals and a plan made for your child, and it respects your family's values.",
              "職能治療評估會仔細了解孩子擅長什麼、目前覺得困難什麼，並據此訂定屬於孩子的目標與計畫，同時尊重您家庭的價值觀。")
EVAL_PARTS = [
    (("Conversation", "會談"), ("Family and culture, health history, developmental history, strengths, concerns and goals.", "家庭與文化、健康史、發展歷程、優勢、擔心的事與目標。")),
    (("Your child's daily schedule", "孩子的日常作息"), ("Your child's settings at home, at school and in the community, their daily activities, and what is expected of them.", "孩子在家裡、學校與社區的環境、日常活動與期待。")),
    (("Feeding skills", "進食能力"), ("Eating independently, using utensils, posture at the table, picky eating, and mealtime routines at home.", "獨立進食、使用餐具、用餐姿勢、挑食（Picky Eater），以及家中的用餐習慣。")),
    (("Daily living skills", "日常生活能力"), ("Dressing and undressing, putting on and taking off shoes and socks, and toileting.", "穿脫衣物、穿脫鞋襪、如廁。")),
    (("Fine motor and body coordination", "手部精細動作與四肢協調"), ("Posture and strength, grasp, using both hands, hand-eye coordination, ball skills, self-care.", "姿勢與力量、抓握、雙手協調、手眼協調、玩球、生活自理。")),
    (("Pre-writing skills", "前書寫能力"), ("Copying lines and shapes, holding a crayon, moving small things within the hand.", "仿畫線條與圖形、握蠟筆、手中操作小物品。")),
    (("Handwriting skills", "書寫能力"), ("Posture, pencil grasp, letter formation and spacing, copying sentences, taking notes.", "坐姿、握筆、字形與間距、抄寫句子、做筆記。")),
    (("Social play and sensory/emotional regulation skills", "社交遊戲與感覺／情緒調節能力"), ("Play, turn taking, visual attention, activity transitions, sensory processing, managing feelings.", "遊戲、輪流、視覺注意力、活動轉換、感覺處理、情緒調節。")),
]
NOT_ALL = None
OT_LIST = [("OT evaluation", "職能治療評估"), ("Home-based sessions", "到府治療"),
           ("A home program made for your child", "為孩子設計的居家練習計畫"),
           ("Changes to daily activities to make them easier", "調整日常活動，讓生活更順利"),
           ("Handwriting in English and Chinese", "中英文書寫指導")]
EARLY = ("Getting help early matters. Delays that are not addressed can become more complex as a child grows, and your involvement as a parent makes a real difference.",
         "及早協助很重要。沒有處理的發展落後，可能會隨著孩子長大而變得更複雜；而家長的參與，會帶來真正的不同。")
OT_DESC = ("Occupational therapy (OT) helps children take part in the things that fill their day: playing games, dressing, eating, writing, managing feelings, and joining in at home and school.",
           "職能治療（Occupational Therapy, OT）又稱之為作业治疗，協助孩子參與每天的生活：玩遊戲、穿衣、吃飯、寫字、調節情緒，以及在家裡和學校的各種活動。")
PAY = [
    ("Pay by cash, check or Zelle.", "可用現金、支票或 Zelle 付費。"),
    ("Insurance: Premera Blue Cross and Regence.", "保險：Premera Blue Cross 與 Regence。"),
    ("If you use out-of-network benefits, we can give you a superbill (an itemized receipt) to send to your plan. Your plan decides whether it pays.",
     "若您使用非合約（out-of-network）保險福利，我們可提供費用明細（superbill）供您向保險公司申請，是否給付由保險公司決定。"),
    ("We will go over fees and payment with you when we meet.", "費用與付款方式會在會談時與您說明。"),
]
FAQ = [
    (("Is it occupational therapy or parenting consultation?", "該選職能治療，還是親職諮詢？"),
     ("If your question is about your child's skills in daily life, start with occupational therapy. If it is about how you respond, guide or plan as a parent, start with parenting consultation. Not sure? Say so on the form and we will sort it out on the call.",
      "如果是孩子日常生活中的能力，可以先從職能治療開始；如果是家長您本身想了解如何回應、引導或規劃，可以先看親職諮詢。不確定也沒關係，在表單註明，通話時再一起釐清。")),
    (("Where do sessions take place?", "在哪裡進行？"),
     ("In your home, where your child is most comfortable, and in the community. We serve the Seattle Eastside area of Washington State: Bellevue, Redmond, Kirkland and Renton. By appointment only.",
      "在孩子最自在的家裡，以及社區環境。服務範圍為華盛頓州西雅圖東區：Bellevue、Redmond、Kirkland 與 Renton。採預約制。")),
    (("Can sessions be in Chinese?", "可以用中文進行嗎？"),
     ("Yes. Sessions can be in English, Chinese or Taiwanese, or a mix.", "可以。英文、中文、台文，或混合使用都可以。")),
    (("What happens in a session?", "治療中會做什麼？"),
     ("It follows your child's needs and interests. It may include using scissors, coloring and handling small objects; copying and writing; turn-taking games; practice with dressing, hygiene and organizing; and routines such as bedtime, bath and meals.",
      "依孩子的需要和興趣而定，可能包括使用剪刀、著色和操作小物品；仿畫與書寫；輪流的遊戲；穿衣、衛生與整理的練習；以及睡前、洗澡和用餐等作息。")),
    (("What is our part as parents?", "家長需要做什麼？"),
     ("Family is part of the work. You will get practical activities to do with your child between sessions, with ongoing guidance.",
      "家庭的參與非常重要。您會得到兩次之間可以和孩子一起做的練習，以及持續的指導。")),
    (("How do I pay?", "如何付費？"), (" ".join(p[0] for p in PAY), "".join(p[1] for p in PAY))),
]

# ---------- Parenting + school support ----------
PC_DESC = ("Time to talk through your child's development or behavior, or the pull between two cultures, and to plan what to try at home. Dr. Kung is also a certified Positive Discipline Parent Educator.",
           "給您一段時間，談談孩子的發展、行為，或兩種文化之間的拉扯，並一起想想在家可以怎麼做。Dr. Kung 也是一位正向教養（Positive Discipline）認證家長講師。")
PC_GROUPS = [
    (("At home", "在家裡"), [("First-time parents", "新手父母"), ("Parenting consultation and coaching", "教養諮詢與輔導"),
                           ("Behavior coaching", "行為輔導"), ("Highly sensitive children", "高敏感孩子"),
                           ("Families whose child needs more support", "孩子需要更多支持的家庭"),
                           ("Reviewing your child's Individualized Education Program (IEP) or Individualized Family Service Plan (IFSP)", "檢視孩子的個別化教育計畫（IEP）或個別化家庭服務計畫（IFSP）")]),
    (("Between cultures", "兩種文化之間"), [("Cross-cultural parenting", "跨文化教養"), ("Bilingual education (Chinese/English)", "中英雙語教育諮詢")]),
]
PC_LIMIT = ("This is parenting education. It is not mental health treatment, a medical diagnosis or legal advice.",
            "這是親職教育，並不是心理治療、醫療診斷或法律建議。")
SCH_DESC = ("Help with understanding special education and getting ready for school meetings.", "協助您了解特殊教育，並為學校會議做準備。")
SCH_LIST = [
    (("Special education consultation", "特殊教育諮詢"), ("Making sense of services and choices, including the IEP or IFSP.", "了解有哪些服務與選擇，包括 IEP 或 IFSP。")),
    (("Observation and recommendations", "觀察與建議"), ("In the community, or at school if the school agrees.", "在社區進行；到校觀察須經學校同意。")),
    (("Independent Educational Evaluation (IEE)", "獨立教育評估（IEE）"),
     ("An evaluation by someone who does not work for your child's school district. Ask your district for its rules first.",
      "由不受孩子所屬學區僱用的專業人員所做的評估。請先向學區索取相關規定。")),
]
SCH_NOTE = ("Dr. Kung also works with students in Seattle-area public schools, and this practice is separate from that work. Please tell us your school district first.",
            "Dr. Kung 同時在西雅圖地區的公立學校服務學生，本工作室與學校工作各自獨立。詢問時請先告訴我們孩子所屬的學區。")

# ---------- Trainings ----------
TR_DESC = ("Dr. Kung has spoken at local schools and organizations, and offers trainings and parenting education seminars for school staff, parents and fellow professionals.",
           "Dr. Kung 曾受邀到本地學校與機構演講，並為學校教職員、家長與專業人員提供培訓與親職教育講座。")
TR_CLASS = [("Classroom management, preschool to grade 12", "班級經營（學前至高中）"), ("Bilingual education", "雙語教育"),
            ("Understanding and supporting behavior in class", "理解與支持孩子在教室的行為")]
TR_FAM = [("Cross-cultural parenting", "跨文化教養"), ("Child development", "兒童發展"),
          ("Sensory-based strategies for feelings and behavior, at home and school", "以感覺為基礎的情緒與行為策略（家庭與學校）")]
TR_SEND = [("Your school or group", "您的學校或單位"), ("The topic you have in mind", "想邀請的主題"), ("Who will attend, and about how many", "對象與大約人數"),
           ("English or Chinese", "中文或英文"), ("Possible dates", "可能的日期")]
TR_WHY = [("Trains and consults with teachers in local schools", "為本地學校提供教師培訓與專業諮詢"),
          ("Supervises fieldwork for graduate students from local universities", "督導本地大學研究生的臨床實習"),
          ("Works with students in Seattle-area public schools", "在西雅圖地區公立學校服務學生"),
          ("School and community experience in Taiwan and the United States", "具台灣與美國的學校及社區經驗")]

# ---------- Dr. Kung ----------
BIO_LEAD = ("Occupational therapist and educator, with more than 20 years of clinical experience working with children and families in Taiwan and the United States.",
            "職能治療師與教育工作者，在台灣與美國從事兒童與家庭臨床服務超過 20 年。")
CREDS = [
    (("Training", "學歷"), ("Bachelor's degree in occupational therapy, Taiwan; master's and doctoral degrees from Tufts University, USA", "台灣職能治療學士學位；美國 Tufts University 碩士與博士")),
    (("Certified", "認證"), ("Nationally certified occupational therapist in the United States and in Taiwan", "美國國家認證職能治療師；台灣國家認證職能治療師")),
    (("School role", "學校資格"), ("Certified Washington State Educational Staff Associate", "華盛頓州認證教育專業人員（ESA）")),
    (("Parenting", "親職教育"), ("Positive Discipline Parent Educator, certified through the Positive Discipline Association", "Positive Discipline Association 認證家長講師")),
    (("Languages", "語言"), ("Sessions in English, Chinese and Taiwanese", "以英、中、台文提供服務")),
]
DR_NOTE = ("Her \"Dr.\" is a doctorate in occupational therapy (OTD).", "「Dr.」指職能治療博士（OTD）。")
BIO = [
    ("Dr. Kung has worked in mental health hospitals, rehabilitation centers, sensory-focused clinics, schools, home-based early intervention programs and private practice. Her experience runs from premature infants to K-12 students, and includes life skills and transition planning with teens and their families.",
     "Dr. Kung 曾在精神專科醫院、復健中心、感覺統合相關診所、學校、到府早期療育及私人執業等場域工作。經驗涵蓋早產兒到 K-12（幼兒園至高中）學生，也包括青少年與家庭的生活技能和轉銜規劃。"),
    ("She currently works with students in Seattle-area public schools, including children with cerebral palsy, brain injury, autism, ADHD, learning disabilities such as dyslexia, sensory processing differences, genetic conditions, anxiety, and other developmental disabilities.",
     "她目前在西雅圖地區公立學校服務學生，包括腦性麻痺、腦傷、自閉症、ADHD、學習障礙（如閱讀障礙）、感覺處理差異、遺傳疾病、焦慮，以及其他發展障礙的孩子。"),
    ("She also teaches parents, consults with and trains teachers, and supervises fieldwork for graduate students from local universities.",
     "她也投入親職教育、為老師提供諮詢與培訓，並督導本地大學研究生的臨床實習。"),
]
APPROACH = [
    ("I come to your home, because that is where your child is most comfortable. I ask about your family's culture and values and plan with them in mind.",
     "我到您家裡進行，因為那是孩子最自在的地方。我會了解您家庭的文化與價值觀，並在規劃時一併考量。"),
    ("Goals come from an evaluation. Sessions use games, books and play, and each one builds on the last. I also look at how a task or a setting could change, so that more of daily life works for your child.",
     "目標來自評估。每次透過遊戲、書本和活動進行，一次接續一次。我也會看看活動或環境可以怎麼調整，讓孩子的日常更順利。"),
    ("You are part of the work. I give you practical things to do together between visits.",
     "家長是重要的一員。我會提供兩次之間可以一起做的實用活動。"),
]
MISSION = ("The practice offers cross-cultural consultation for bilingual and trilingual immigrant families, training workshops for bilingual teachers and parents, and occupational therapy for neurodivergent children and their families.",
           "本工作室為雙語與三語移民家庭提供跨文化諮詢，為雙語教師與家長提供培訓工作坊，並為神經多樣性孩子與家庭提供職能治療。")

# ---------- Podcast ----------
POD_NAME = "Let's Talk with Weng &amp; Kung 真先孔後來談心"
POD = ("A clinical psychologist, Dr. Weng (Ph.D.), and an occupational therapist, Dr. Kung (OTD), both born and raised in Taiwan, talk about mental health, studying abroad, marriage, parenting, work, and life between cultures.",
       "臨床心理師 Dr. Weng（Ph.D.）與職能治療師 Dr. Kung（OTD）都在台灣出生長大，一起聊心理健康、留學、婚姻、育兒、職場與跨文化生活。")
POD_REST = ("The last episode came out in October 2024, and all past episodes are still on Spotify. Mostly in Chinese.",
            "最後一集於 2024 年 10 月播出，過去的節目仍可在 Spotify 收聽。節目以中文為主。")
POD_DISC = ("The show is general information. It is not care or advice for your own situation.", "節目內容為一般資訊，並不是針對個人情況的治療或建議。")
EP = "https://podcasters.spotify.com/pod/show/letstalkwengnkung/episodes/"
EP_FAM = [("35", "注意力知多少？", "EP-35-e2bqf0p", ("Attention", "")), ("36", "跟著旅遊達人解鎖家庭旅遊的舒服訣竅", "EP--36-e2d9cle", ("Family travel", "")),
          ("42", "開箱美國大學生活囉！", "EP--42-e2jn4of", ("College life in the US", ""))]
EP_SELF = [("37", "新年『心』計畫：就從接納自己開始", "EP--37-e2ecafk", ("Accepting yourself", "")),
           ("38", "助人工作者身份以外：非主流族群的自我認同歷程", "EP--38-e2fdn30", ("Identity outside the mainstream", "")),
           ("39", "親密關係中的情感與溝通", "EP--39-e2h6shb", ("Feelings and communication in relationships", "")),
           ("40", "以功夫為軸，串起單車咖啡的人生哲學", "EP--40-e2iq65j", ("Kung fu, cycling and coffee", "")),
           ("41", "破解親密關係中的心理操縱", "EP--41-e2j83e5", ("Manipulation in relationships", "")),
           ("34", "當一個藝術創作者成為藝術治療師", "EP--34-e2aid23", ("From artist to art therapist", "")),
           ("43", "近況分享及節目公告", "EP--43-e2p5vjv", ("An update from the hosts", ""))]

# ---------- Contact ----------
C_LEAD = ("The first call is free and takes 20 minutes. Write in English or Chinese.", "第一次諮詢免費，約 20 分鐘。中英文皆可。")
C_HAVE = [("Your name, phone and email", "您的姓名、電話與 Email"), ("Your child's age", "孩子的年齡"),
          ("The service you are asking about", "想詢問的服務"), ("A short description of what you need", "簡短說明您的需求")]
C_SKIP = ("Please leave out your child's full name or birthday, diagnoses, medical or school records, and insurance or ID numbers. We can talk about those later.",
          "請不要填寫孩子的全名或生日、診斷、醫療或學校紀錄，以及保險或證件號碼，這些之後再談即可。")
C_EX = ("\"My son is 6. Dressing and writing are hard at home. I would like to ask about occupational therapy.\"", "「我的兒子 6 歲，在家穿衣和寫字都有些困難，想詢問職能治療。」")
C_EMERG = ("The form is not for emergencies. If someone may be in danger, call 911. In a mental health crisis, call or text 988.",
           "緊急情況請勿使用表單。若有人可能有危險，請撥 911；若為心理危機，可撥打或傳簡訊至 988。")
C_OPEN = ("Open the form", "開啟表單")
C_NEWTAB = ("Google Forms, opens in a new tab", "Google 表單，將開啟新分頁")
PLACE = ("Service area: Bellevue, Redmond, Kirkland and Renton, Washington. By appointment only. In-home services available.", "服務地點：華盛頓州 Bellevue、Redmond、Kirkland 與 Renton。採預約制，提供到府服務。")
