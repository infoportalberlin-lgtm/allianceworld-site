# Builds the new dark site (ChatGPT Phase 01-02 design + our game content).
# Source pages: /home/claude/ph2 (ChatGPT package). Output: site root of allianceworld-site.
# Legal pages (privacy, impressum, rules, delete, 404) keep their own light style.css.
import re, html, os

SRC = '/home/claude/ph2/'
OUT = '/home/claude/allianceworld-site/'

NAV = [('index.html', 'Игра'), ('guide.html', 'Гайд'), ('universe.html', 'Вселенная'),
       ('testers.html', 'Первопроходцам'), ('careers.html', 'Команда'),
       ('foundation.html', 'Миссия'), ('roadmap.html', 'Путь проекта')]
TG = 'https://t.me/allianceworldtest'


def header(cur):
    links = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == cur else '', t) for h, t in NAV)
    return ('<a class="skip" href="#main">К содержанию</a><header class="top"><div class="topinner">'
            '<a class="brand" href="index.html"><img src="img/logo_silver.png" alt="Alliance World" class="brandlogo"><span class="brandname">ALLIANCE WORLD <b>GAME</b></span></a>'
            '<button class="menu" aria-controls="nav" aria-expanded="false">Меню</button>'
            '<nav class="nav" id="nav" aria-label="Основное меню">' + links + '</nav>'
            '<a class="btn small" href="testers.html#join">Играть</a></div></header>')


FOOTER = ('<footer class="footer"><div class="wrap"><div>© 2026 Alliance World Game<br>PlatformaBüro, Berlin</div>'
          '<div class="footerlinks"><a href="guide.html">Гайд</a><a href="rules.html">Правила</a>'
          '<a href="privacy.html">Datenschutz</a><a href="impressum.html">Impressum</a>'
          '<a href="delete.html">Удалить аккаунт</a><a href="' + TG + '">Telegram</a>'
          '<a href="mailto:infoportalberlin@gmail.com">infoportalberlin@gmail.com</a></div></div></footer>')


def page(cur, title, desc, body):
    return ('<!doctype html><html lang="ru"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<meta name="description" content="%s"><meta name="theme-color" content="#07101b">'
            '<title>%s</title><link rel="icon" href="img/logo_silver.png"><link rel="stylesheet" href="aw.css">'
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
<img class="herologo" src="img/logo_silver.png" alt="Alliance World Game"><p class="eyebrow">Мы создаём новые миры</p><h1>120 человек ждут тебя</h1>
<p>Они спят в капсулах. Аварийного запаса им хватит на 72 часа. Только ты можешь их разбудить — построить Клинику, сварить реагент и открыть капсулы одну за другой.</p>
<div class="actions"><a class="btn" href="testers.html#join">Стать первопроходцем</a><a class="btn secondary" href="guide.html">Гайд по прохождению</a></div></div></div></section>

<section class="section"><div class="wrap"><p class="eyebrow">Мобильная стратегия для Android · открытый тест</p><h2>Ты капитан разбитого шаттла</h2>
<div class="feature"><img src="aw/universe.webp" alt="Шаттл у кольца Nodus"><div>
<p>Чёрная дыра выбросила колонистский шаттл на внешнее кольцо планеты Nodus. Корпус расколот, вокруг туман и чужие твари. Первым тебя находит Ржавчик, ремонтный робот: «Капитан! Капитан, вы меня слышите? Мы живы».</p>
<p>Спасай людей, отстраивай колонию, собирай героев и веди их через 32 главы Колец Nodus к Браме Тишины — и дальше, на Сервер II.</p></div></div></div></section>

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

<section class="section"><div class="wrap"><h2>Кольца Nodus — 32 главы, 4 книги</h2><p class="intro">Сервер I — путь от края планеты к её центру. Каждая глава заканчивается сундуком, коротким роликом и шагом истории.</p>
<div class="timeline">
<div class="step"><span class="stepnum">I</span><div><h3>Падение · главы 1–8</h3><p>Авария, Клиника, первые соседи, метеоритный дождь, красный туман.</p></div></div>
<div class="step"><span class="stepnum">II</span><div><h3>Война за кольца · главы 9–15</h3><p>Осада, Камень Отклика, Академия и Сад Вариантов.</p></div></div>
<div class="step"><span class="stepnum">III</span><div><h3>Сердце Nodus · главы 16–24</h3><p>Зал Предков, Турнир Отклика, Брама Тишины, южная дорога.</p></div></div>
<div class="step"><span class="stepnum">IV</span><div><h3>Переход · главы 25–32</h3><p>Ткач, Семь арок, наследие колонии — и Брама открывается.</p></div></div></div>
<div class="clips">''' + vid('BOOK1', 'Книга I пройдена') + vid('BOOK2', 'Шторм над куполом') + vid('BOOK3', 'Пробуждение кольца') + vid('BOOK4', 'Маяки всех колоний') + '''</div>
<div class="notice"><p>Ролики в игре короткие — несколько секунд после твоего действия, их всегда можно пропустить. Полная история-сериал выходит на YouTube.</p></div>
<h3 style="margin-top:34px">Сервер II — Первая Пристань</h3><p class="sub" style="font-size:16px;max-width:780px">Игра не заканчивается на первом сервере. Через Браму Тишины можно пройти одному — пройдя все 32 главы — или альянсом из 20 игроков, со своей землёй и стартовым бонусом. На новый сервер переходят ник и имя альянса; трофеи и медали остаются с тобой.</p>
</div></section>
'''
index = page('index.html', 'Alliance World Game — спаси 120 человек на планете Nodus',
             'Мобильная стратегия для Android: разбитый шаттл, 120 человек в капсулах, 32 главы Колец Nodus, герои и альянсы.',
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
                                         'Гайд по прохождению Alliance World Game: первые шаги, спасение 120 человек, главы, решения, ремонт шаттла.', guide))

# ---------------- testers: Founders program + our real instructions ----------------
t = fix(main_of('testers.html'))
t = re.sub(r'<section[^>]*>(?:(?!</section>).)*(?:portal|achievements)\.html.*?</section>', '', t, flags=re.S)
join = '''<section class="section alt" id="join"><div class="wrap"><h2>Как стать первопроходцем</h2>
<div class="timeline">
<div class="step"><span class="stepnum">1</span><div><h3>Напиши в Telegram-группу</h3><p>Зайди в <a class="inline-link" href="''' + TG + '''">группу первопроходцев</a> и напиши свою почту Gmail — ту, что в Google Play на твоём телефоне. Почту лучше отправить личным сообщением администратору, а не в общий чат.</p></div></div>
<div class="step"><span class="stepnum">2</span><div><h3>Получи приглашение</h3><p>Тебе пришлют ссылку. Открой её и нажми «Стать тестировщиком».</p></div></div>
<div class="step"><span class="stepnum">3</span><div><h3>Установи игру</h3><p>По той же ссылке установи Alliance World Game из Google Play.</p></div></div>
<div class="step"><span class="stepnum">4</span><div><h3>Играй и рассказывай</h3><p>Не удаляй игру и заходи хотя бы ненадолго каждый день. Ошибку или идею отправляй через «Поддержку» в игре или в группу: скриншот, что делал(а), что ожидал(а), модель телефона и версия игры (Настройки).</p></div></div>
</div></div></section>'''
t = re.sub(r'<a class="btn" href="testers.html#join">([^<]*)</a>', r'<a class="btn" href="#join">\1</a>', t)
t = t.replace('<section class="section', join + '<section class="section', 1) if 'id="join"' not in t else t
open(OUT + 'testers.html', 'w').write(page('testers.html', 'Первопроходцам — Alliance World Game',
                                           'Программа первопроходцев Alliance World Game: как попасть в тест, награды и признание.', t))

# ---------------- careers: real contact instead of a local draft ----------------
c = fix(main_of('careers.html'))
c = re.sub(r'<section[^>]*>(?:(?!</section>).)*apply\.html.*?</section>', '', c, flags=re.S)
c = re.sub(r'<form class="form" id="career-form".*?</form>', '''<div class="form"><h3>Как подать заявку</h3>
<p>В команду приходят из игры. Напиши на <a class="inline-link" href="mailto:infoportalberlin@gmail.com?subject=Alliance%20World%20Game%20—%20в%20команду">infoportalberlin@gmail.com</a> с темой «В команду» и укажи:</p>
<ul class="sub" style="font-size:15px"><li>имя или псевдоним и ник в игре;</li><li>до какой главы Колец Nodus ты дошёл(ла);</li><li>направление и что ты уже умеешь (ссылка на портфолио, если есть);</li><li>страна и часовой пояс.</li></ul>
<p class="sub">Документы, пароли и личные данные сверх этого не присылай. Письма хранятся только для отбора в команду; удалить их можно в любой момент по запросу на тот же адрес.</p></div>''', c, flags=re.S)
open(OUT + 'careers.html', 'w').write(page('careers.html', 'Команда — Alliance World Game',
                                           'Направления команды Alliance World Game и путь от игрока к создателю.', c))

for f, title, desc in [('universe.html', 'Вселенная — Alliance World Game', 'История вселенной Alliance World Game: от последнего солнца к новым мирам.'),
                       ('foundation.html', 'Миссия — Alliance World Game', 'Социальная миссия Alliance World Game: доступная работа и инклюзивная занятость.'),
                       ('roadmap.html', 'Путь проекта — Alliance World Game', 'Дорожная карта Alliance World Game: от первого теста к новой вселенной.')]:
    m = fix(main_of(f))
    open(OUT + f, 'w').write(page(f, title, desc, m))

# ---------------- css / js ----------------
css = open(SRC + 'style.css').read().replace('--gold:#b9c7d0','--gold:#d6e0e6').replace('#b9c7d0','#b9c7d0').replace('assets/', 'aw/').replace('.png', '.webp')
css += '''
.btn.secondary{background:#0b1a26cc;border-color:#b9c7d0;color:#e9f1f3}.btn.secondary:hover{background:#163042;color:#fff}.eyebrow{color:var(--cyan)!important}.brandlogo{height:46px;width:auto;filter:drop-shadow(0 0 10px #69e4e640)}.brand{gap:14px}.brandname{font-size:15px;letter-spacing:3px;font-weight:800;background:linear-gradient(180deg,#ffffff,#c3d0d8 55%,#8fa3b0);-webkit-background-clip:text;background-clip:text;color:transparent}.brandname b{color:var(--cyan);-webkit-text-fill-color:var(--cyan)}.herologo{width:min(380px,78vw);margin:0 0 18px -6px;filter:drop-shadow(0 6px 24px #000a) drop-shadow(0 0 18px #69e4e633)}.hero.small{min-height:min(440px,60vh)}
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
js = open(SRC + 'site.js').read()
js = js.split("document.addEventListener('DOMContentLoaded',()=>{\n const tasks")[0]  # keep menu + filters only
open(OUT + 'aw.js', 'w').write(js)
print('built')
