"""A Day at Home (Logo House). Run: python3 _src/build_a.py
Builds the English site at the repo root and the Chinese site in zh/."""
import os, re, urllib.parse
from content import *
from rooms import ART as ART1, fig, heart

# Kitchen wording for this design
ROOMS = [(i, place, ("Mealtime & feeding", "用餐與進食") if i == 'kitchen' else moment, *rest) for i, place, moment, *rest in ROOMS]

HERE = os.path.dirname(os.path.abspath(__file__))
ROOM = {r[0]: r for r in ROOMS}
# What the evaluation may look at for each moment, from the practice's own evaluation list
LOOK = {
    'bedroom': ("Hand strength and grasp, using both hands together, and self-care skills.", "手部力量與抓握、雙手協調，以及生活自理能力。"),
    'kitchen': ("Posture, hand skills, self-care, picky eating, and mealtime routines at home.", "姿勢、手部技巧、生活自理、挑食，以及家中的用餐習慣。"),
    'door': ("How your child moves between activities, their sensory needs, and what is expected of them at home and at school.", "孩子轉換活動的方式、感覺需求，以及家裡與學校的期待。"),
    'desk': ("Posture, pencil grasp, copying, letter formation and spacing, and note-taking.", "坐姿、握筆、仿寫、字形與間距，以及做筆記。"),
    'play': ("Ball skills, hand-eye coordination, taking turns, and visual attention.", "玩球、手眼協調、輪流，以及視覺注意力。"),
    'living': ("Sensory processing, and how your child manages feelings and follows along, with family and cross-cultural considerations in mind.", "感覺處理，以及孩子如何調節情緒與參與活動，並納入家庭與跨文化考量。"),
    'bath': ("Self-care skills and the routines and surroundings at home.", "生活自理能力，以及家中的作息與環境。"),
    'teen': ("Daily activities and expectations at home, at school and in the community.", "在家裡、學校與社區的日常活動與期待。"),
}
BASE_FONTS = 'family=Andika:wght@400;700&family=Huninn&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&family=Noto+Sans+TC:wght@400;500;700'
GA_ID = 'G-VE0SLHW97Z'
V, FONTS, ART = 'a1', BASE_FONTS, ART1
NAV = [('everyday', ('Everyday moments', '生活時刻')), ('how-it-works', ('How it works', '進行方式')),
       ('parenting', ('Parenting', '親職諮詢')), ('schools', ('Training & talks', '教育培訓講座')), ('dr-kung', ('Dr. Kung', '關於 Dr. Kung'))]
BRAND = ("Home & Pei Parenting", "Home陪 親子教育工作室")
TITLES = {
    'index': (BRAND, ("Home-based pediatric occupational therapy and parenting consultation in English, Chinese and Taiwanese, serving Bellevue, Redmond, Kirkland and Renton.", "Bellevue、Redmond、Kirkland 與 Renton，英、中、台文到府兒童職能治療與親職諮詢。")),
    'everyday': (("Everyday moments", "生活時刻"), ("Daily moments where occupational therapy or parenting support can help.", "職能治療與親職諮詢可以協助的日常時刻。")),
    'how-it-works': (("How it works", "進行方式"), ("From a free 20-minute call to sessions at home.", "從 20 分鐘免費諮詢，到府治療。")),
    'parenting': (("Parenting and school support", "親職諮詢與學校支持"), ("Parenting consultation and school support for families.", "親職諮詢與學校相關支持。")),
    'schools': (("Trainings for schools", "學校與機構培訓"), ("Workshops for schools and organizations.", "學校與機構的工作坊與培訓。")),
    'dr-kung': (("Dr. Fan-Pei Kung", "Dr. Fan-Pei Kung"), ("About Dr. Fan-Pei Kung, OTD, OTR/L.", "關於 Dr. Fan-Pei Kung（OTD, OTR/L）。")),
    'contact': (("Start here", "開始聯絡"), ("Book a free 20-minute call.", "預約 20 分鐘免費諮詢。")),
}
amp = lambda s: re.sub(r'&(?!\w+;|#)', '&amp;', s)


class P:
    def __init__(s, lang): s.l = lang; s.up = '../' if lang else ''
    def t(s, pair): return amp(pair[s.l])
    def tx(s, en, zh): return amp((en, zh)[s.l])
    def ul(s, items, cls=''): return f'<ul class="{cls}">' + ''.join(f'<li>{s.t(i)}</li>' for i in items) + '</ul>'
    def cta(s, cls='btn'): return f'<a class="{cls}" href="contact.html">{s.t(CTA)}</a>'


def shell(p, name, body):
    l = p.l
    title = amp(TITLES[name][0][l]); full = title if name == 'index' else f'{title} | {amp(BRAND[l])}'
    nav = ''.join(f'<li><a href="{f}.html"{" aria-current=page" if f == name else ""}>{p.t(n)}</a></li>' for f, n in NAV)
    other = (f'zh/{name}.html', '../' + name + '.html')[l]
    root = p.up
    return f'''<!doctype html>
<html lang="{('en', 'zh-Hant-TW')[l]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{amp(TITLES[name][1][l])}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{amp(TITLES[name][1][l])}">
<link rel="alternate" hreflang="{('zh-Hant-TW', 'en')[l]}" href="{other}">
<link rel="icon" href="{root}images/logo-256.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&display=swap">
<link rel="stylesheet" href="{root}style.css">
<script>
/* Google Analytics: only on the real site, so local previews are not counted */
if (/(^|\\.)homewithpei\\.com$/.test(location.hostname)) {{
  var s = document.createElement('script'); s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id={GA_ID}';
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () {{ dataLayer.push(arguments); }};
  gtag('js', new Date());
  gtag('config', '{GA_ID}', {{ allow_google_signals: false, allow_ad_personalization_signals: false }});
}}
</script>
</head>
<body class="p-{name} {V}">
<a class="skip" href="#main">{p.tx('Skip to content', '跳到主要內容')}</a>
<header class="top">
  <a class="brand" href="index.html"><img src="{root}images/logo-256.jpg" width="64" height="64" alt=""><span><b>{p.tx('Home & Pei', 'Home陪')}</b>{p.tx('Parenting', '親子教育工作室')}</span></a>
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav">{p.tx('Menu', '選單')}</button>
  <nav id="nav" aria-label="{p.tx('Main', '主選單')}"><ul>{nav}</ul></nav>
  <a class="lang" href="{other}" lang="{('zh-Hant-TW', 'en')[l]}" hreflang="{('zh-Hant-TW', 'en')[l]}">{('中文', 'English')[l]}</a>
  <a class="btn top-cta" href="contact.html">{p.t(CTA_SHORT)}</a>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <p class="foot-brand">{amp(BRAND[0])}<br><span lang="zh-Hant-TW">{BRAND[1]}</span></p>
    <p>{p.t(PLACE)}<br><a href="mailto:{MAIL}">{MAIL}</a></p>
    <p><a href="everyday.html">{p.t(NAV[0][1])}</a><a href="how-it-works.html#pay">{p.tx('Payment', '付費')}</a><a href="dr-kung.html#podcast">Podcast</a><a href="contact.html">{p.t(TITLES['contact'][0])}</a></p>
    <p class="fine">© 2026 {amp(BRAND[0])}</p>
  </div>
</footer>
<div class="stickybar"><a class="btn" href="contact.html">{p.t(CTA)}</a></div>
<script src="{root}site.js"></script>
</body>
</html>
'''


def band(p):
    return f'''<section class="band"><div class="wrap band-in"><div><h2>{p.tx('Start with a free call', '從一通免費諮詢開始')}</h2><p>{p.t(C_LEAD)}</p></div>{p.cta('btn btn-sun')}</div></section>'''


def head(p, h, lead, art=''):
    return f'<section class="ph"><div class="wrap ph-in"><div><h1>{h}</h1><p class="lead">{lead}</p></div>{art}</div></section>'


def house(p):
    roof = '<svg class="roof" viewBox="0 0 800 230" preserveAspectRatio="none" aria-hidden="true"><path d="M400 12 786 218H14Z" fill="#fff"/><path d="M14 218 400 12 786 218" fill="none" stroke="#1f448f" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>'
    chim = '<svg class="chim" viewBox="0 0 60 90" aria-hidden="true"><path d="M6 8h48v80H6z" fill="#fff" stroke="#1f448f" stroke-width="5"/><path d="M2 8h56" stroke="#1f448f" stroke-width="9" stroke-linecap="round"/><path d="M14 26h12M34 26h12M14 42h12M34 42h12M14 58h12M34 58h12" stroke="#1f448f" stroke-width="3"/></svg>'
    cells = ''.join(f'<li class="r-{i}"><a href="everyday.html#{i}">{ART[i]}<span>{p.t(place)}<small>{p.t(moment)}</small></span></a></li>' for i, place, moment, *_ in ROOMS)
    return f'<nav class="house" aria-label="{p.t(HOUSE_Q)}">{chim}{roof}<ul>{cells}</ul></nav>'


def acts(p):
    return f'''<p class="acts">{p.cta()}<a class="more" href="schools.html">{p.tx('Education, training and talks', '教育培訓講座')}</a></p>'''


def hero1(p):
    return f'''<section class="hero"><div class="wrap hero-in">
  <div class="hero-t"><h1>{p.t(HERO)}</h1><p class="lead">{p.t(HERO_SUB)}</p>{acts(p)}</div>
  <div class="hero-h"><h2>{p.t(HOUSE_Q)}</h2>{house(p)}</div>
</div></section>'''


def creds(p):
    return '<dl class="creds">' + ''.join(f'<div><dt>{p.t(a)}</dt><dd>{p.t(b)}</dd></div>' for a, b in CREDS) + '</dl>'


def pg_index(p):
    steps = ''.join(f'<li><b>{p.t(a)}</b></li>' for a, _ in STEPS)
    services = [(OT, OT_DESC, 'how-it-works.html', ('How it works', '進行方式')), (PC, PC_DESC, 'parenting.html', ('About parenting consultation', '了解親職諮詢')),
                (('School support', '學校相關支持'), SCH_DESC, 'parenting.html#school', ('About school support', '了解學校相關支持'))]
    sv = ''.join(f'<div><h3>{p.t(a)}</h3><p>{p.t(b)}</p><a class="more" href="{h}">{p.t(c)}</a></div>' for a, b, h, c in services)
    return hero1(p) + f'''<section class="sec"><div class="wrap kung"><img src="{p.up}images/dr-kung.jpg" width="500" height="500" alt="Dr. Fan-Pei Kung"><div><h2>Dr. Fan-Pei Kung, OTD, OTR/L</h2><p class="lead">{p.t(BIO_LEAD)}</p>{creds(p)}<a class="more" href="dr-kung.html">{p.tx('More about Dr. Kung', '更多關於 Dr. Kung')}</a></div></div></section>
<section class="sec sky"><div class="wrap"><h2>{p.tx('Three kinds of help', '三種協助')}</h2><div class="three">{sv}</div></div></section>
<section class="sec"><div class="wrap"><h2>{p.tx('What happens next', '接下來會怎麼進行')}</h2><ol class="path">{steps}</ol><a class="more" href="how-it-works.html">{p.tx('See each step', '看每一步的說明')}</a></div></section>
<section class="sec pei"><div class="wrap pei-in"><svg class="balloon" viewBox="0 0 120 190" aria-hidden="true"><path d="M60 92c10 28-18 40-6 92" fill="none" stroke="#14233f" stroke-width="2.5" stroke-linecap="round"/>{heart(60, 48, 2.8)}</svg><div><h2>{p.tx('Why 陪?', '為什麼叫「陪」？')}</h2>{''.join(f'<p>{p.t(s)}</p>' for s in STORY[:2])}<a class="more" href="dr-kung.html#story">{p.tx('Read the story', '閱讀完整緣起')}</a></div></div></section>
{band(p)}'''


def moment(p, room, tag='section'):
    i, pl, mo, intro, items, svc = room
    page = 'parenting.html' if i == 'living' else 'how-it-works.html'
    return f'''<section class="moment" id="{i}"><div class="wrap moment-in"><div class="m-art">{ART[i]}</div><div><p class="place">{p.t(pl)}</p><h2>{p.t(mo)}</h2><p>{p.t(intro)}</p><div class="m-cols"><div><h3>{p.tx('What we may work on', '可能會一起努力的方向')}</h3>{p.ul(items, 'ticks')}</div><div><h3>{p.tx('What an evaluation may look at', '評估可能會看')}</h3><p>{p.t(LOOK[i])}</p></div></div><p class="svc"><b>{p.tx('Start with', '可以從這裡開始')}</b> {p.t(svc)}</p><p class="m-act"><a class="more" href="contact.html">{p.tx('Ask about this', '詢問這個狀況')}</a><a class="more" href="{page}">{p.tx('How it works', '了解進行方式') if page != 'parenting.html' else p.tx('About parenting consultation', '了解親職諮詢')}</a></p></div></div></section>'''


def pg_everyday(p):
    rooms = ROOMS
    jump = ''.join(f'<li><a href="#{i}">{p.t(pl)}</a></li>' for i, pl, mo, *_ in rooms)
    secs = ''.join(moment(p, r) for r in rooms)
    return (head(p, p.t(HOUSE_Q), p.t(NOT_DX)) + f'<nav class="jump" aria-label="{p.tx("Moments", "時刻")}"><ul class="wrap">{jump}</ul></nav>' + secs
            + f'<section class="sec"><div class="wrap"><h2>{p.tx("Not sure where to start?", "不知道從哪裡開始？")}</h2><p>{p.t(FAQ[0][1])}</p><p>{p.t(EARLY)}</p></div></section>' + band(p))


def pg_how(p):
    steps = ''.join(f'<li><h3>{p.t(a)}</h3><p>{p.t(b)}</p></li>' for a, b in STEPS)
    parts = ''.join(f'<div><dt>{p.t(a)}</dt><dd>{p.t(b)}</dd></div>' for a, b in EVAL_PARTS)
    faq = ''.join(f'<details><summary>{p.t(a)}</summary><p>{p.t(b)}</p></details>' for a, b in FAQ[:-1])
    return head(p, p.tx('How it works', '進行方式'), p.t(OT_DESC)) + f'''
<section class="sec"><div class="wrap"><ol class="steps">{steps}</ol></div></section>
<section class="sec sky"><div class="wrap two"><div><h2>{p.tx('What an evaluation covers', '評估包含什麼')}</h2><p>{p.t(EVAL_INTRO)}</p></div><dl class="parts">{parts}</dl></div></section>
<section class="sec"><div class="wrap two"><div><h2>{p.tx('Occupational therapy services', '職能治療服務')}</h2>{p.ul(OT_LIST, 'ticks')}<p>{p.t(EARLY)}</p></div><div id="pay" class="pay"><h2>{p.tx('Paying for services', '付費方式')}</h2>{''.join(f'<p>{p.t(x)}</p>' for x in PAY)}</div></div></section>
<section class="sec" id="faq"><div class="wrap narrow"><h2>{p.tx('Questions parents ask', '家長常見問題')}</h2>{faq}</div></section>''' + band(p)


def pg_parenting(p):
    gr = ''.join(f'<div><h3>{p.t(a)}</h3>{p.ul(b, "ticks")}</div>' for a, b in PC_GROUPS)
    sc = ''.join(f'<div><dt>{p.t(a)}</dt><dd>{p.t(b)}</dd></div>' for a, b in SCH_LIST)
    return head(p, p.t(PC), p.t(PC_DESC), f'<div class="ph-art">{ART["living"]}</div>') + f'''
<section class="sec"><div class="wrap"><div class="two">{gr}</div><p class="note">{p.t(PC_LIMIT)}</p></div></section>
<section class="sec sky" id="school"><div class="wrap two"><div><h2>{p.tx('School support for families', '學校相關支持')}</h2><p>{p.t(SCH_DESC)}</p><p class="note">{p.t(SCH_NOTE)}</p></div><dl class="parts">{sc}</dl></div></section>''' + band(p)


def pg_schools(p):
    body = urllib.parse.quote('School or group: \nTopic: \nAudience and size: \nLanguage: \nPossible dates: \n')
    mail = f'mailto:{MAIL}?subject={urllib.parse.quote("Training inquiry")}&amp;body={body}'
    return head(p, p.tx('Trainings for schools and organizations', '學校與機構培訓'), p.t(TR_DESC)) + f'''
<section class="sec"><div class="wrap two"><div><h2>{p.tx('For classrooms', '教室')}</h2>{p.ul(TR_CLASS, 'rows')}</div><div><h2>{p.tx('For families', '家庭')}</h2>{p.ul(TR_FAM, 'rows')}</div></div></section>
<section class="sec sky"><div class="wrap two"><div><h2>{p.tx('About the speaker', '關於講者')}</h2><p><b>Dr. Fan-Pei Kung, OTD, OTR/L.</b> {p.t(BIO_LEAD)}</p>{p.ul(TR_WHY, 'ticks')}</div><div class="pay"><h2>{p.tx('Tell us', '請告訴我們')}</h2>{p.ul(TR_SEND, 'ticks')}<p><a class="btn" href="{mail}">{p.tx('Email about a training', '寄信詢問培訓')}</a></p><p>{MAIL}</p></div></div></section>'''


def eps(p, lst):
    return '<ul class="eps">' + ''.join(f'<li><a href="{EP}{u}" target="_blank" rel="noopener"><span>EP. {n}</span> <b lang="zh-Hant-TW">{t}</b>' + (f' <em>{g[0]}</em>' if not p.l else '') + '</a></li>' for n, t, u, g in lst) + '</ul>'


def pg_dr(p):
    nw = p.tx('opens in a new tab', '開啟新分頁')
    return f'''<section class="ph"><div class="wrap kung"><img src="{p.up}images/dr-kung.jpg" width="500" height="500" alt="Dr. Fan-Pei Kung"><div><h1>Dr. Fan-Pei Kung, OTD, OTR/L</h1><p class="lead">{p.t(BIO_LEAD)}</p>{creds(p)}<p class="fine">{p.t(DR_NOTE)}</p></div></div></section>
<section class="sec"><div class="wrap two"><div><h2>{p.tx('Experience', '經歷')}</h2>{''.join(f'<p>{p.t(x)}</p>' for x in BIO)}</div><div><h2>{p.tx('How I work', '我的治療理念')}</h2>{''.join(f'<p>{p.t(x)}</p>' for x in APPROACH)}</div></div></section>
<section class="sec sky" id="story"><div class="wrap two"><div><h2>{p.tx('The story of 陪', '緣起')}</h2>{''.join(f'<p>{p.t(x)}</p>' for x in STORY)}</div><div><h2>{p.tx('Mission', '宗旨')}</h2><p>{p.t(MISSION)}</p><p class="acro" lang="en"><b>H</b>olistic <b>O</b>ptimistic <b>M</b>indful <b>E</b>mpowering</p></div></div></section>
<section class="sec" id="podcast"><div class="wrap pod"><img src="{p.up}images/podcast-600.jpg" width="600" height="600" alt="{POD_NAME}"><div><h2>{POD_NAME}</h2><p>{p.t(POD)}</p><p class="note">{p.t(POD_REST)}</p><h3>{p.tx('Good ones to start with', '推薦收聽')}</h3>{eps(p, EP_FAM)}<details><summary>{p.tx('More episodes', '更多集數')}</summary>{eps(p, EP_SELF)}</details><p><a class="more" href="{SPOTIFY}" target="_blank" rel="noopener">{p.tx('All episodes on Spotify', '在 Spotify 收聽全部')} <span class="vh">({nw})</span></a></p><p class="fine">{p.t(POD_DISC)}</p></div></div></section>''' + band(p)


def pg_contact(p):
    steps = ''.join(f'<li><b>{p.t(a)}</b><br>{p.t(b)}</li>' for a, b in STEPS[1:3])
    return head(p, p.t(CTA), p.t(C_LEAD), f'<div class="ph-art">{ART["door"]}</div>') + f'''
<section class="sec"><div class="wrap two"><div><h2>{p.tx('What the form asks', '表單會詢問')}</h2>{p.ul(C_HAVE, 'ticks')}<p class="ex"><b>{p.tx('For example', '例如')}</b><br>{p.t(C_EX)}</p><p><a class="btn" href="{FORM}" target="_blank" rel="noopener">{p.t(C_OPEN)}</a></p><p class="fine">{p.t(C_NEWTAB)}</p><p>{p.tx('Prefer email?', '想用 Email？')} <a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h2>{p.tx('Then', '接下來')}</h2><ol class="then">{steps}</ol><p class="note">{p.t(C_EMERG)}</p><p>{p.t(PLACE)}</p></div></div></section>'''


PAGES = {'index': pg_index, 'everyday': pg_everyday, 'how-it-works': pg_how, 'parenting': pg_parenting, 'schools': pg_schools, 'dr-kung': pg_dr, 'contact': pg_contact}
base = open(os.path.join(HERE, 'a-base.css'), encoding='utf8').read()
if True:
    out = os.path.join(HERE, '..')
    for l, d in ((0, out), (1, os.path.join(out, 'zh'))):
        os.makedirs(d, exist_ok=True)
        for n, f in PAGES.items():
            p = P(l)
            open(os.path.join(d, n + '.html'), 'w', encoding='utf8').write(shell(p, n, f(p)))
    extra = os.path.join(HERE, V + '.css')
    css = base + ('\n\n' + open(extra, encoding='utf8').read() if os.path.exists(extra) else '')
    open(os.path.join(out, 'style.css'), 'w', encoding='utf8').write(css)
    js = open(os.path.join(HERE, 'a-site.js'), encoding='utf8').read()
    open(os.path.join(out, 'site.js'), 'w', encoding='utf8').write(js)
    print(V, 'built')
