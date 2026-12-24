# Builds the new dark site (ChatGPT Phase 01-02 design + our game content).
# Source pages: /home/claude/ph2 (ChatGPT package). Output: site root of allianceworld-site.
# Legal pages (privacy, impressum, rules, delete, 404) keep their own light style.css.
import re, html, os

SRC = '/home/claude/ph2/'
SRC12 = '/home/claude/ph12/'   # ChatGPT final package (phases I–XII): ecosystem pages, css/js
OUT = '/home/claude/allianceworld-site/'

NAV = [('index.html', 'Игра'), ('guide.html', 'Гайд'), ('universe.html', 'Вселенная'),
       ('testers.html', 'Первопроходцам'), ('careers.html', 'Команда'),
       ('ecosystem.html', 'Экосистема'), ('roadmap.html', 'Путь проекта')]
TG = 'https://t.me/allianceworldtest'
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLScFJkQgWE5XupT2EdN178QsHhDpLkZlN4v0nq2LDnOc5IZodw/viewform'


def header(cur):
    links = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == cur else '', t) for h, t in NAV)
    return ('<a class="skip" href="#main">К содержанию</a><header class="top"><div class="topinner">'
            '<a class="brand" href="index.html"><img src="img/aw_logo_s.png" alt="Alliance World" class="brandlogo"><span class="brandname">ALLIANCE WORLD <b>GAME</b></span></a>'
            '<button class="menu" aria-controls="nav" aria-expanded="false">Меню</button>'
            '<nav class="nav" id="nav" aria-label="Основное меню">' + links + '</nav>'
            '<a class="btn small" href="testers.html#join">Играть</a></div></header>')


FOOTER = ('<footer class="footer"><div class="wrap"><div>© 2026 Alliance World Game<br>PlatformaBüro, Berlin</div>'
          '<div class="footerlinks"><a href="guide.html">Гайд</a><a href="ecosystem.html">Экосистема</a><a href="publishing.html">Книги</a><a href="studios.html">Сериал</a><a href="events.html">События</a><a href="foundation.html">Миссия</a><a href="inclusion.html">Доступная работа</a><a href="partners.html">Партнёрам</a><a href="press.html">Медиацентр</a><a href="rules.html">Правила</a>'
          '<a href="privacy.html">Datenschutz</a><a href="impressum.html">Impressum</a>'
          '<a href="delete.html">Удалить аккаунт</a>'
          '<a href="mailto:infoportalberlin@gmail.com">infoportalberlin@gmail.com</a></div></div></footer>')


def page(cur, title, desc, body):
    return ('<!doctype html><html lang="ru"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<meta name="description" content="%s"><meta name="theme-color" content="#07101b">'
            '<title>%s</title><link rel="icon" href="img/favicon.png"><link rel="stylesheet" href="aw.css">'
            '<script defer src="aw.js"></script></head><body>%s<main id="main">%s</main>%s</body></html>'
            ) % (html.escape(desc), html.escape(title), header(cur), body, FOOTER)


def main_of(f):
    s = open(SRC + f).read()
    return re.search(r'<main id="main">(.*)</main>', s, re.S).group(1)


def fix(s):
    s = s.replace('assets/', 'aw/').replace('.png', '.webp')
    s = s.replace('https://allianceworldgame.com/testers.html', 'testers.html#join')
    s = s.replace('Alliance World ·', 'Alliance World Game ·')
    return s


def vid(k, cap):
    return ('<figure class="clip"><video src="clips/AW_JOURNEY_%s.mp4" poster="img/p_%s.jpg" controls muted '
            'playsinline preload="none"></video><figcaption>%s</figcaption></figure>') % (k, k, cap)


def face(n, name, role):
    return '<div class="face"><img src="img/h_%s.jpg" alt="%s"><b>%s</b><span>%s</span></div>' % (n, name, name, role)


# ---------------- index: the game first, then the project ----------------
idx_main = main_of('index.html')
secs = re.findall(r'<section class="[^"]*".*?</section>', idx_main, re.S)
divisions, metrics, mission, cta = secs[2], secs[3], secs[4], secs[5]
divisions = divisions.replace('<h2>Одна вселенная. Девять направлений.</h2>',
                              '<p class="eyebrow">Больше, чем игра</p><h2>Одна вселенная. Девять направлений.</h2>')
cta = cta.replace('community.html', 'careers.html')

game = '''<section class="hero" style="--hero:url(aw/home.webp)"><div class="wrap"><div class="hero-copy">
<img class="herologo" src="img/aw_logo.webp" alt="Alliance World Game"><p class="eyebrow">Мы создаём новые миры</p><h1>Новая планета ждёт тебя</h1>
<p>Земля осталась позади. Сквозь чёрную дыру твой шаттл вышел к Nodus — живой и древней планете, полной тайн и опасностей. Освой её, собери альянс, пройди испытания легенды и открой путь в новые миры.</p>
<div class="actions"><a class="btn" href="testers.html#join">Стать первопроходцем</a><a class="btn secondary" href="guide.html">Гайд по прохождению</a></div></div></div></section>

<section class="section"><div class="wrap"><p class="eyebrow">Мобильная стратегия для Android · открытый тест</p><h2>Мир, который ты проходишь сам</h2>
<div class="feature"><img src="aw/universe.webp" alt="Шаттл у кольца Nodus"><div>
<p>Nodus устроен как кольца: от дикого внешнего края к загадочному сердцу планеты. Каждое кольцо — новые земли, новые враги и новые тайны. Ты начинаешь с разбитого шаттла, а дойти можешь до Брамы Тишины — врат в следующий мир.</p>
<p>История игры идёт по книгам саги «Хроники Последнего Солнца»: ты не читаешь её — ты проживаешь её сам, глава за главой. А за первым миром тебя ждут новые серверы, новые планеты и новые испытания.</p></div></div></div></section>

<section class="section alt"><div class="wrap"><h2>Разбуди их — по одному лицу за раз</h2>
<div class="feature"><div><p>В Клинике 12 капсул, в каждой по 10 человек. Каждая открывается отдельно: ты видишь лицо, слышишь первые слова и встречаешь нового человека в колонии.</p>
<p>Каждые 10 спасённых — <b>+1% к добыче</b> всей колонии. Первым просыпается Эйден, командир Стражи. Потом — братья, врач Вера, инженер Тара и другие.</p></div>
<img src="aw/founders.webp" alt="Спасённые колонисты у купола"></div>
<div class="clips">''' + vid('CH02', 'Братья просыпаются вместе') + vid('WVERA', 'Вера, врач колонии') + vid('WTARA', 'Тара запускает двигатели') + vid('CH03', 'Колония просыпается') + vid('CH04', 'Первый союз с соседями') + '''</div></div></section>

<section class="section"><div class="wrap"><h2>Твои люди — твои герои</h2><p class="intro">Каждого спасённого ты узнаешь по имени. По пути к отряду присоединятся герои Колец Nodus.</p>
<div class="faces">''' + face('aiden', 'Эйден', 'Командир Стражи') + face('noah', 'Ноа', 'Разведчик, 13 лет') + face('vera', 'Вера', 'Врач колонии') + face('tara', 'Тара', 'Инженер') + face('nora', 'Нора Вал', 'Целительница · гл. 11') + face('mira', 'Мира Сол', 'Стрелок · гл. 20') + face('gordey', 'Гордей', 'Защитник · гл. 24') + face('lilya', 'Лиля', 'Поддержка · гл. 27') + '''</div>
<div class="clips">''' + vid('CH11', 'Нора Вал приходит из тумана') + vid('CH18', 'Картограф и карта звёзд') + vid('CH20', 'Мира Сол') + vid('CH24', 'Гордей держит ворота') + vid('CH27', 'Музыкальная шкатулка Лили') + '''</div></div></section>

<section class="section alt"><div class="wrap"><h2>Решения капитана</h2><div class="feature"><img src="img/storm.jpg" alt="Буря над колонией"><div>
<p>В конце девяти глав ты делаешь выбор — и сразу видишь, к чему он привёл. Буря: закрыть щитом теплицу или казармы? Соседи просят еды: поделиться или сохранить запасы? Ноа просится в разведку — взять его или оставить с Верой?</p>
<p>Правильного ответа нет. Каждый путь даёт свою награду, а твоя колония становится не похожей на чужие.</p></div></div></div></section>

<section class="section"><div class="wrap"><h2>Кольца Nodus — 32 главы по первым трём книгам саги</h2><p class="intro">Сервер I — путь от края планеты к её центру. Каждая глава заканчивается сундуком, коротким роликом и шагом истории.</p>
<div class="timeline">
<div class="step"><span class="stepnum">I</span><div><h3>Часть I · Падение · главы 1–8</h3><p>Авария, Клиника, первые соседи, метеоритный дождь, красный туман.</p></div></div>
<div class="step"><span class="stepnum">II</span><div><h3>Часть II · Война за кольца · главы 9–15</h3><p>Осада, Камень Отклика, Академия и Сад Вариантов.</p></div></div>
<div class="step"><span class="stepnum">III</span><div><h3>Часть III · Тайны Nodus · главы 16–24</h3><p>Зал Предков, Турнир Отклика, Брама Тишины, южная дорога.</p></div></div>
<div class="step"><span class="stepnum">IV</span><div><h3>Часть IV · Переход · главы 25–32</h3><p>Ткач, Семь арок, наследие колонии — и Брама открывается.</p></div></div></div>
<div class="clips">''' + vid('BOOK1', 'Падение позади') + vid('BOOK2', 'Шторм над куполом') + vid('BOOK3', 'Пробуждение кольца') + vid('BOOK4', 'Маяки всех колоний') + '''</div>
<div class="notice"><p>Ролики в игре короткие — несколько секунд после твоего действия, их всегда можно пропустить. Полная история-сериал выходит на YouTube.</p></div>
<h3 style="margin-top:34px">Сервер II — Первая Пристань</h3><p class="sub" style="font-size:16px;max-width:780px">Игра не заканчивается на первом сервере. Через Браму Тишины можно пройти одному — пройдя все 32 главы — или альянсом из 20 игроков, со своей землёй и стартовым бонусом. На новый сервер переходят ник и имя альянса; трофеи и медали остаются с тобой.</p>
</div></section>
'''
index = page('index.html', 'Alliance World Game — новая планета, новые миры',
             'Мобильная стратегия для Android: освой планету Nodus, пройди 32 главы саги, собери альянс и открой путь в новые миры.',
             game + fix(divisions) + fix(metrics) + fix(mission) + fix(cta))
open(OUT + 'index.html', 'w').write(index)

# ---------------- guide: our text in the new frame ----------------
g = open(OUT + 'tools/guide_src.html').read()
gm = re.search(r'<main>(.*)</main>', g, re.S).group(1)
gm = gm.replace('img/clinic_hall.jpg', 'aw/founders.webp').replace('<ol class="steps">', '<ol class="steps">').replace('<figure class="story">', '<div class="feature gfeat">').replace('</div></figure>', '</div></div>')
guide = ('<section class="hero small" style="--hero:url(aw/worlds.webp)"><div class="wrap"><div class="hero-copy">'
         '<p class="eyebrow">Гайд первопроходца</p><h1>Как пройти Кольца Nodus</h1>'
         '<p>От разбитого шаттла до Брамы Тишины: первые 15 минут по шагам, спасение всех 120, главы, решения и ремонт шаттла.</p>'
         '</div></div></section><section class="section guide"><div class="wrap">' + gm + '</div></section>')
guide = re.sub(r'<h1>[^<]*</h1>\s*<p class="lead">.*?</p>', '', guide, count=1, flags=re.S)
open(OUT + 'guide.html', 'w').write(page('guide.html', 'Гайд — как пройти Кольца Nodus · Alliance World Game',
                                         'Гайд по прохождению Alliance World Game: первые шаги на Nodus, колонисты, главы, решения капитана, ремонт шаттла.', guide))

# ---------------- testers: Founders program + our real instructions ----------------
t = fix(main_of('testers.html'))
t = re.sub(r'<section[^>]*>(?:(?!</section>).)*(?:portal|achievements)\.html.*?</section>', '', t, flags=re.S)
join = '''<section class="section alt" id="join"><div class="wrap"><h2>Как стать первопроходцем</h2>
<div class="timeline">
<div class="step"><span class="stepnum">1</span><div><h3>Заполни анкету</h3><p>Пара минут: имя, Gmail от Google Play и чем тебе хочется заняться — играть, искать ошибки, предлагать идеи или войти в команду.</p></div></div>
<div class="step"><span class="stepnum">2</span><div><h3>Получи приглашение</h3><p>Мы пришлём ссылку на твой Gmail. Открой её и нажми «Стать тестировщиком».</p></div></div>
<div class="step"><span class="stepnum">3</span><div><h3>Установи игру и проснись на Nodus</h3><p>По той же ссылке установи Alliance World Game из Google Play — и 120 человек начнут ждать именно тебя.</p></div></div>
</div><div class="actions" style="margin-top:28px"><a class="btn" href="''' + FORM + '''" target="_blank" rel="noopener">Заполнить анкету</a></div></div></section>'''
t = re.sub(r'<section[^>]*>(?:(?!</section>).)*Получить приглашение.*?</section>', '', t, count=1, flags=re.S)
t = re.sub(r'<a class="btn" href="testers.html#join">([^<]*)</a>', r'<a class="btn" href="#join">\1</a>', t)
t = t.replace('<section class="section', join + '<section class="section', 1) if 'id="join"' not in t else t
open(OUT + 'testers.html', 'w').write(page('testers.html', 'Первопроходцам — Alliance World Game',
                                           'Программа первопроходцев Alliance World Game: как попасть в тест, награды и признание.', t))

# ---------------- careers: real contact instead of a local draft ----------------
c = fix(main_of('careers.html'))
c = re.sub(r'<section[^>]*>(?:(?!</section>).)*apply\.html.*?</section>', '', c, flags=re.S)
c = re.sub(r'<form class="form" id="career-form".*?</form>', '''<div class="form"><h3>Как попасть в команду</h3>
<p>В команду приходят из игры: сначала стань первопроходцем, пройди первые главы и почувствуй этот мир. В анкете отметь «Хочу в команду проекта» и расскажи, что ты умеешь, — мы свяжемся с тобой.</p>
<div class="actions"><a class="btn" href="''' + FORM + '''" target="_blank" rel="noopener">Заполнить анкету</a></div></div>''', c, flags=re.S)
open(OUT + 'careers.html', 'w').write(page('careers.html', 'Команда — Alliance World Game',
                                           'Направления команды Alliance World Game и путь от игрока к создателю.', c))

for f, title, desc in [('universe.html', 'Вселенная — Alliance World Game', 'История вселенной Alliance World Game: от последнего солнца к новым мирам.'),
                       ('foundation.html', 'Миссия — Alliance World Game', 'Социальная миссия Alliance World Game: доступная работа и инклюзивная занятость.'),
                       ('roadmap.html', 'Путь проекта — Alliance World Game', 'Дорожная карта Alliance World Game: от первого теста к новой вселенной.')]:
    m = fix(main_of(f))
    open(OUT + f, 'w').write(page(f, title, desc, m))

# ---------------- ecosystem pages (final package I–XII) ----------------
REMAP = {'academy.html': 'careers.html', 'community.html': 'testers.html#join', 'media.html': 'press.html', 'journal.html': 'roadmap.html',
         'global-community.html': 'global.html', 'dashboard.html': 'testers.html#join', 'workspace.html': 'ecosystem.html',
         'apply.html': 'careers.html', 'feedback.html': 'testers.html#join', 'achievements.html': 'testers.html', 'portal.html': 'testers.html',
         'community-calendar.html': 'events.html', 'en.html': 'index.html'}
CONTACT = '''<section class="section"><div class="wrap"><h2>%s</h2><p class="intro">%s</p>
<div class="actions"><a class="btn" href="mailto:infoportalberlin@gmail.com?subject=%s">Написать нам</a><a class="btn secondary" href="''' + FORM + '''" target="_blank" rel="noopener">Анкета первопроходца</a></div></div></section>'''
ECO = [('ecosystem.html', 'Экосистема — Alliance World Game', 'Одна вселенная, много возможностей: игра, книги, сериал, события и сообщество Alliance World Game.', None),
       ('publishing.html', 'Книги — Alliance World Game', 'Литературная вселенная Alliance World Game: сага «Хроники Последнего Солнца».', None),
       ('studios.html', 'Сериал и анимация — Alliance World Game', 'Сериал, анимация и ролики по саге Alliance World Game.', None),
       ('events.html', 'События — Alliance World Game', 'Игровые, онлайн и живые события вселенной Alliance World Game.', ('Предложить событие', 'Есть идея турнира, встречи или творческого конкурса? Напиши нам — обсудим.', 'Событие')),
       ('global.html', 'Международное сообщество — Alliance World Game', 'Международное сообщество Alliance World Game: языки, регионы, общие события.', ('Предложить инициативу в своём регионе', 'Хочешь собрать игроков своей страны или помочь с переводом? Напиши нам.', 'Регион')),
       ('hubs.html', 'Штаб-квартиры — Alliance World Game', 'Мечта о живых штаб-квартирах Alliance World Game: место для игр, творчества и встреч.', None),
       ('inclusion.html', 'Доступная работа — Alliance World Game', 'Доступная работа в Alliance World Game, в том числе для людей с инвалидностью.', None),
       ('partners.html', 'Партнёрам — Alliance World Game', 'Сотрудничество с Alliance World Game: технологии, издательства, образование, сообщества.', ('Предложить сотрудничество', 'Расскажи, кто ты и что хочешь создать вместе с нами, — ответим лично.', 'Сотрудничество')),
       ('press.html', 'Медиацентр — Alliance World Game', 'Пресс-кит Alliance World Game: описание проекта и визуальные материалы.', None)]
DROP = ['вымышл', 'Числа и условия не', 'Позиции не обозначают', 'не карта действующих', 'Статус: концепция публикации', 'не обещая действующих офисов',
        'Нет заявленных дат, площадок', 'Иллюстрация — концепт', 'Это материалы предварительной презентации']
for f, title, desc, contact in ECO:
    m = open(SRC12 + f).read()
    m = re.search(r'<main id="main">(.*)</main>', m, re.S).group(1)
    m = re.sub(r'<section[^>]*>(?:(?!</section>).)*?Рабочий кабинет.*?</section>', '', m, flags=re.S)
    if contact:
        m = re.sub(r'<section[^>]*>(?:(?!</section>).)*?<form class="form draft-form".*?</section>', CONTACT % contact, m, count=1, flags=re.S)
    m = re.sub(r'<form class="form draft-form".*?</form>', '', m, flags=re.S)
    for a, b in REMAP.items():
        m = m.replace('href="%s' % a, 'href="%s' % b)
    m = m.replace('https://allianceworldgame.com/testers.html', 'testers.html#join')
    for k in DROP:
        m = re.sub(r'<(p|aside)[^>]*>(?:(?!</\1>).)*?%s.*?</\1>' % re.escape(k), '', m, flags=re.S)
        m = re.sub(r'(?<=[>.]) ?[^<>.]*%s[^<>.]*\.' % re.escape(k), '', m)
    m = re.sub(r'<div class="actions"><a class="btn" href="launch-ru.html">.*?</div>', '', m, flags=re.S)
    m = fix(m).replace('Alliance World Games', 'Alliance World Game').replace('Alliance World Ecosystem', 'Экосистема Alliance World Game')
    m = re.sub(r'Alliance World(?! Game)', 'Alliance World Game', m)
    open(OUT + f, 'w').write(page(f, title, desc, m))

# ---------------- 404 ----------------
nf = ('<section class="hero small" style="--hero:url(aw/worlds.webp)"><div class="wrap"><div class="hero-copy">'
      '<p class="eyebrow">Сбой навигации</p><h1>Здесь пока только туман</h1><p>Такой страницы нет. Вернись к шаттлу и выбери новый курс.</p>'
      '<div class="actions"><a class="btn" href="index.html">На главную</a><a class="btn secondary" href="guide.html">Гайд</a></div></div></div></section>')
open(OUT + '404.html', 'w').write(page('', 'Страница не найдена — Alliance World Game', 'Такой страницы нет.', nf).replace('href="aw.css"', 'href="/aw.css"').replace('src="aw.js"', 'src="/aw.js"').replace('src="img/', 'src="/img/').replace('href="img/', 'href="/img/').replace('url(aw/', 'url(/aw/'))
# legal pages keep their light style; the internal tester group is never linked publicly
for f in ['rules.html', 'delete.html', 'impressum.html', 'privacy.html']:
    t = open(OUT + f).read().replace('<a href="https://t.me/allianceworldtest">Telegram</a>', '')
    open(OUT + f, 'w').write(t)

# ---------------- css / js ----------------
css = open(SRC12 + 'style.css').read().replace('--gold:#b9c7d0','--gold:#d6e0e6').replace('#b9c7d0','#b9c7d0').replace('assets/', 'aw/').replace('.png', '.webp')
css += '''
.btn.secondary{background:#0b1a26cc;border-color:#b9c7d0;color:#e9f1f3}.btn.secondary:hover{background:#163042;color:#fff}.eyebrow{color:var(--cyan)!important}.brandlogo{height:56px;width:auto;margin:-8px 0}.brand{gap:14px}.brandname{font-size:15px;letter-spacing:3px;font-weight:800;background:linear-gradient(180deg,#ffffff,#c3d0d8 55%,#8fa3b0);-webkit-background-clip:text;background-clip:text;color:transparent}.brandname b{color:var(--cyan);-webkit-text-fill-color:var(--cyan)}.herologo{width:min(400px,80vw);margin:-40px 0 0 -40px}.hero.small{min-height:min(440px,60vh)}
.clips{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin:30px 0 8px}.clip{margin:0}
.clip video{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:6px;border:1px solid #b9c7d034;background:#0d1e2b;display:block}
.clip figcaption{font-size:13px;color:var(--muted);margin-top:6px}
.faces{display:grid;grid-template-columns:repeat(8,1fr);gap:12px;margin:10px 0}
.face{background:linear-gradient(145deg,#102431,#0c1925);border:1px solid #b9c7d034;border-radius:6px;overflow:hidden;text-align:center;padding-bottom:10px}
.face img{width:100%;aspect-ratio:1;object-fit:cover}.face b{display:block;margin-top:8px;font-size:15px}.face span{font-size:12px;color:var(--muted)}
.guide h2{font-size:clamp(26px,3vw,36px);margin-top:42px}.guide p,.guide li{color:var(--muted)}.guide b{color:var(--text)}
.guide table{border-collapse:collapse;width:100%;margin:12px 0}.guide th,.guide td{border-bottom:1px solid var(--line);padding:10px;text-align:left}.guide th{color:var(--gold)}
.steps{counter-reset:s;list-style:none;padding:0;max-width:900px}.steps li{counter-increment:s;border:1px solid #b9c7d030;background:#0e202e;border-radius:5px;padding:14px 18px 14px 66px;margin:10px 0;position:relative}
.steps li::before{content:counter(s);position:absolute;left:16px;top:14px;width:34px;height:34px;border:1px solid var(--gold);border-radius:50%;color:var(--cyan);font-weight:750;display:grid;place-items:center}
.note{border-left:3px solid var(--gold);background:#15232b;padding:15px 19px;color:#e3ddcf;margin:22px 0}
.gfeat{margin:40px 0}.gfeat img{width:100%;border-radius:6px;border:1px solid #b9c7d040}
@media(max-width:950px){.faces{grid-template-columns:repeat(4,1fr)}.clips{grid-template-columns:repeat(3,1fr)}}
@media(max-width:620px){.clips{grid-template-columns:repeat(2,1fr)}.brand{font-size:11px;letter-spacing:1px}}
'''
open(OUT + 'aw.css', 'w').write(css)
js = open(SRC12 + 'site.js').read()
_a = js.index("document.addEventListener('DOMContentLoaded',()=>{\n const tasks")
_b = js.index("document.addEventListener('DOMContentLoaded',()=>{\n document.querySelectorAll('[data-switcher]')")
js = js[:_a] + js[_b:]  # menu + filters + switcher/copy; no local task lists or draft forms
open(OUT + 'aw.js', 'w').write(js)
print('built')

# ---------------- final copy edits (player-facing Russian, «ты») ----------------
FIXES = {
 'index.html': [
  ('Разбуди их — по одному лицу за раз', 'Твоя колония'),
  ('В Клинике 12 капсул, в каждой по 10 человек. Каждая открывается отдельно: ты видишь лицо, слышишь первые слова и встречаешь нового человека в колонии.', 'После крушения твои люди спят в капсулах, и ты будишь их одного за другим. Каждый проснувшийся — это новое лицо, своя история и новые руки для колонии, которую вы строите вместе на чужой планете.'),
  ('Каждого спасённого ты узнаешь по имени. По пути к отряду присоединятся герои Колец Nodus.', 'У каждого спасённого есть имя и своя история. А в пути к тебе присоединятся легендарные герои Колец Nodus.'),
  ('Каждая глава заканчивается сундуком, коротким роликом и шагом истории.', 'В конце каждой главы тебя ждёт сундук с наградой и короткий ролик: что произошло и куда ведёт дорога дальше.'),
  ('а твоя колония становится не похожей на чужие.', 'а твоя колония не похожа ни на одну другую.'),
  ('Игра не заканчивается на первом сервере. Через Браму Тишины можно пройти одному — пройдя все 32 главы — или альянсом из 20 игроков, со своей землёй и стартовым бонусом. На новый сервер переходят ник и имя альянса; трофеи и медали остаются с тобой.',
   'Игра не заканчивается на первом сервере. Через Браму Тишины можно уйти в одиночку, завершив все 32 главы, или вместе с альянсом из 20 капитанов — тогда на новом сервере вас ждёт своя земля и стартовый бонус. Ты ничего не теряешь: всё, что накоплено, едет с тобой в Сундуке перехода — ресурсы и кристаллы целиком, а снаряжение можно разобрать на материалы для нового. Имя, альянс, трофеи и артефакты остаются с тобой навсегда.'),
 ],
 'testers.html': [
  ('Пара минут: имя, Gmail от Google Play и чем тебе хочется заняться — играть, искать ошибки, предлагать идеи или войти в команду.', 'Это займёт пару минут: имя, Gmail, к которому привязан Google Play, и чем тебе интересно заниматься — играть, искать ошибки, предлагать идеи или войти в команду.'),
  ('<h3>Установи игру и проснись на Nodus</h3>', '<h3>Установи игру</h3>'),
  ('По той же ссылке установи Alliance World Game из Google Play — и 120 человек начнут ждать именно тебя.', 'Установи Alliance World Game из Google Play по той же ссылке — и твоя история на Nodus начнётся.'),
  ('Станьте участником первого внешнего тестирования Alliance World. Помогите создать игру, в которую хочется возвращаться.', 'Стань одним из первых, кто ступит на Nodus. Помоги нам создать игру, в которую хочется возвращаться.'),
  ('Облик, статус, состав сундука и критерии выдачи утверждаются перед запуском. Покупки не требуются. Памятный подарок по действующим условиям тестирования сохраняется.', 'Окончательный состав наград мы объявим перед запуском игры. Покупки для этого не нужны.'),
  ('Статусы — проектная система признания добровольного вклада, не трудовые должности.', 'Так мы отмечаем тех, кто помогает этому миру расти.'),
  ('Следуйте актуальным условиям официального закрытого теста. Для исследования удержания нам особенно полезна честная обратная связь; играйте в удобном темпе.', 'Нет, играй в своём темпе. Но чем чаще ты заходишь и делишься впечатлениями, тем сильнее помогаешь игре.'),
  ('Да, можно подать заявку. При наличии позиции команда рассмотрит кандидатуру отдельно. Участие в тесте не гарантирует трудоустройство.', 'Да. Отметь в анкете «Хочу в команду проекта» и расскажи о себе — мы свяжемся с тобой, когда появится подходящее место.'),
  ('Нет, участие в тестировании не требует игровых покупок.', 'Нет, всё бесплатно.'),
  ('Нужно ли покупать что-либо?', 'Нужно ли что-то покупать?'),
  ('Готовы открыть новый мир?', 'Готов открыть новый мир?'),
  ('Перейдите к действующей инструкции. Мы не меняли систему регистрации.', 'Заполни анкету — и приглашение придёт на твой Gmail.'),
  ('>Перейти к инструкции<', '>Заполнить анкету<'),
 ],
 'careers.html': [
  ('Пока формируется команда, можно подготовить локальный черновик. Официальный приём заявок будет подключён отдельно.', ''),
  ('Познакомьтесь с историей, сыграйте в Alliance World и расскажите, что хотите создать вместе с нами.', 'Познакомься с историей, сыграй в Alliance World Game и расскажи, что хочешь создавать вместе с нами.'),
  ('Начните с нашего мира', 'Начни с нашего мира'),
  ('>Подготовить заявку<', '>Заполнить анкету<'),
  ('Игровой уровень и покупки не являются условиями отбора.', 'Важны не уровень и не покупки, а желание создавать этот мир вместе с нами.'),
 ],
 'foundation.html': [
  ('Социальная инициатива Alliance World<', 'Социальная инициатива Alliance World Game<'),
  ('Alliance World Foundation — планируемая социальная инициатива.', 'Фонд Alliance World Game — наша цель на будущее.'),
 ],
 'careers.html#2': [],
 'guide.html': [
  ('От разбитого шаттла до Брамы Тишины: первые 15 минут по шагам, спасение всех 120, главы, решения и ремонт шаттла.', 'Всё, что нужно знать в начале пути: первые шаги на Nodus, как разбудить колонистов, главы, решения капитана и ремонт шаттла.'),
  ('<h2>Спаси всех 120</h2>', '<h2>Разбуди всех колонистов</h2>'),
 ],
}
for f, pairs in FIXES.items():
    if '#' in f: continue
    s = open(OUT + f).read()
    for a, b in pairs:
        if a not in s: print('MISSING', f, a[:50])
        s = s.replace(a, b)
    s = s.replace('<h2>Подготовить заявку</h2><p class="intro"></p>', '')
    open(OUT + f, 'w').write(s)
print('copy fixed')

# ---------------- copy for the ecosystem pages: Russian, «ты», no paperwork tone ----------------
ALL = [('>Global Hubs<', '>Штаб-квартиры<'), ('>Publishing<', '>Книги<'), ('>Studios<', '>Сериал и анимация<'), ('>Events<', '>События<'),
       ('>Media<', '>Медиацентр<'), ('>Inclusion<', '>Доступная работа<'), ('Alliance World Game Academy', 'Академия'),
       ('Alliance World Game Publishing', 'Книги вселенной'), ('Alliance World Game Studios', 'Сериал и анимация'), ('Alliance World Game Events', 'События'),
       ('Alliance World Game Global Hubs', 'Штаб-квартиры'), ('Alliance World Game Partnerships', 'Партнёрство'), ('Alliance World Game Media', 'Медиацентр'),
       ('Alliance World Game · доступные возможности', 'Доступная работа'), ('Скачать PNG', 'Скачать'),
       ('>Подготовить анкету<', '>Заполнить анкету<'), ('>Подготовить заявку<', '>Заполнить анкету<'), ('>Черновик заявки<', '>Заполнить анкету<')]
EF = {
 'ecosystem.html': [('Начинаем с мобильной стратегии и первого тестового сообщества. Дальше — литературная, творческая и социальная экосистема.', 'Всё начинается с игры и первых первопроходцев. Вокруг неё растут книги, сериал, события и сообщество — одна вселенная, в которой каждый найдёт своё место.'),
                    ('>Открыть структуру<', '>Смотреть направления<'), ('>Первый тест<', '>Стать первопроходцем<'),
                    ('Первый игровой мир и внешнее тестирование.', 'Первый мир — Кольца Nodus — уже открыт для первопроходцев.'),
                    ('Первопроходцы, альянсы и развитие.', 'Первопроходцы, альянсы и друзья по всему миру.'),
                    ('Концепция обучения и наставничества.', 'Обучение и наставничество для тех, кто хочет создавать игры вместе с нами.'),
                    ('Будущие региональные пространства.', 'Живые места встреч игроков — наша мечта.'),
                    ('Доступные возможности для профессионалов.', 'Работа, доступная каждому, где бы ты ни жил.'),
                    ('Как развивать проект последовательно', 'Шаг за шагом'),
                    ('Игровая стабильность и опыт первых участников.', 'Первопроходцы проходят первый мир вместе с нами.'),
                    ('Подтверждённые роли, процессы, доступные условия.', 'Лучшие игроки становятся частью команды.'),
                    ('Литературные и медийные публикации по мере готовности.', 'Книги, сериал и новые истории.'),
                    ('Партнёрские связи, образование, встречи и сообщества.', 'Игроки и партнёры из разных стран.'),
                    ('Только после появления ресурсов и подтверждения жизнеспособности.', 'Настоящие штаб-квартиры, где можно встретиться вживую.'),
                    ('Выберите, как вы хотите участвовать: играть, тестировать, создавать или предложить сотрудничество.', 'Выбери, с чего начать: играть, создавать вместе с нами или предложить сотрудничество.')],
 'publishing.html': [('Литературная вселенная — сердце проекта. Долгосрочный замысел включает 57 книг; первая история ведёт к Серебряному плато.', 'Сага «Хроники Последнего Солнца» — сердце нашей вселенной: 57 книг о людях, которые потеряли Землю и нашли новый мир. Первые книги — это то, что ты проживаешь в игре на Кольцах Nodus.'),
                     ('>Литературный портал<', '>Читать о саге<'), ('Хроники последнего солнца · Книга I', 'Хроники Последнего Солнца · Книга I «Падение сквозь чёрную дыру»'),
                     ('57 книг — долгосрочная концепция.', '57 книг в семи сезонах.'), ('Названия и даты остальных томов публикуются после редакционного утверждения.', 'О выходе новых книг расскажем в новостях.'),
                     ('Доступность зависит от подготовки произведений и прав.', ''), ('Публикации будут проверяться на соответствие канону.', ''),
                     ('Точные даты появятся после согласования программы.', ''), ('Литература, сценарии, переводы и редактура — возможные творческие направления.', 'Литература, сценарии, переводы, редактура — напиши, что тебе близко.')],
 'studios.html': [('Семь сезонов — долгосрочная концепция.', 'Впереди семь сезонов.'), ('Публикация только после согласования готового материала.', 'Новая серия выходит на YouTube и в нашем канале.'),
                  ('Оригинальный звук, музыка и озвучивание с подтверждёнными правами.', 'Своя музыка, звук и озвучка.'),
                  ('Ищем интерес к будущим творческим направлениям, не объявляем открытых вакансий без подтверждения.', 'Рисуешь, монтируешь, пишешь музыку? Расскажи о себе — творческая команда растёт вместе с проектом.')],
 'events.html': [('Будущий календарь', 'Какие бывают события'), ('Даты и правила будут опубликованы после утверждения.', 'Даты объявим в новостях.')],
 'global.html': [('География будущего сообщества', 'Игроки со всего мира'), ('Кандидаты на роли координаторов и переводчиков могут описать интересы.', 'Ищем координаторов и переводчиков.'),
                 ('Планируются связи по мере появления участников и ресурсов.', ''), ('Направления заполнятся по итогам реального интереса игроков.', ''),
                 ('Будущие ответственные за культурные и организационные связи.', 'Люди, которые объединяют игроков своей страны.')],
 'hubs.html': [('План региональных творческих пространств для встреч, работы и культурных событий. Первым шагом остаётся онлайн-сообщество.', 'Мы мечтаем о живых штаб-квартирах, где игроки встречаются, творят и работают вместе. Начинаем с онлайн-сообщества — а дальше будем строить их шаг за шагом.'),
               ('Только после утверждения бюджета, договоров и команды.', 'Первая настоящая штаб-квартира.'),
               ('Мы рассматриваем инициативы; работающие штабы пока не объявлены.', 'Хочешь собрать игроков в своём городе или знаешь подходящее место? Напиши нам.')],
 'inclusion.html': [('Не собираем медицинские сведения для предварительного интереса.', 'Мы не спрашиваем о диагнозах.'),
                    ('Цель проекта — 1000 рабочих мест в перспективе, но это не число доступных вакансий. Фонд и программа находятся в концепции.', 'Наша цель — 1000 рабочих мест и собственный фонд онлайн-работы для людей с инвалидностью. Мы идём к ней вместе с игроками.')],
 'partners.html': [('Предварительный диалог о долгосрочных проектах при наличии подтверждённых данных.', 'Долгосрочные проекты вокруг вселенной.')],
 'press.html': [('Медиацентр для редакторов, создателей контента и будущих информационных партнёров.', 'Всё для журналистов, блогеров и авторов: описание проекта и картинки.'),
                ('Alliance World Game — разрабатываемая мобильная стратегия и концепция международной творческой вселенной. Первая игра посвящена выживанию колонии на чужой планете. Команда готовится развивать проект через тестирование и обратную связь игроков.',
                 'Alliance World Game — мобильная стратегия для Android по саге «Хроники Последнего Солнца». Земля погибла, колонисты прошли сквозь чёрную дыру и оказались на живой планете Nodus. Игрок осваивает её кольцо за кольцом, собирает альянс и открывает путь в новые миры.'),
                ('Подготовьте предложение о публикации или совместном проекте.', 'Напиши нам — ответим лично.')],
}
for f in EF:
    s = open(OUT + f).read()
    for a, b in ALL + EF[f]:
        s = s.replace(a, b)
    s = s.replace('<p class="switch-detail"></p>', '').replace('<p></p>', '')
    open(OUT + f, 'w').write(s)
print('eco copy fixed')

# ---------------- index: «nine directions» in Russian, linked to the ecosystem pages ----------------
s = open(OUT + 'index.html').read()
for en, ru, href in [('Games', 'Игры', 'guide.html'), ('Publishing', 'Книги', 'publishing.html'), ('Studios', 'Сериал и анимация', 'studios.html'),
                     ('Technology', 'Технологии', 'careers.html'), ('Media', 'Медиа', 'press.html'), ('Community', 'Сообщество', 'testers.html'),
                     ('Academy', 'Академия', 'careers.html'), ('Global Hubs', 'Штаб-квартиры', 'hubs.html'), ('Foundation', 'Фонд', 'foundation.html')]:
    s = s.replace('<h3>%s</h3>' % en, '<h3><a href="%s">%s</a></h3>' % (href, ru))
s = s.replace('От первой игры к международной творческой экосистеме. Некоторые направления находятся в концепции и будут открываться по мере готовности.',
              'От первой игры — к целой вселенной. Новые направления открываются по мере того, как растёт наше сообщество. <a href="ecosystem.html">Вся экосистема →</a>')
open(OUT + 'index.html', 'w').write(s)
print('index directions fixed')
