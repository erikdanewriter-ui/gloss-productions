"""Builds the Gloss Productions static site.
Run:  python3 build.py
Every page shares one header, footer and asset set. Film pages are generated from films.json
(the asset manifest) plus the FILMS list below."""
import os, re, html, json
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, 'assets', 'img')
E = html.escape
MAN = json.load(open(os.path.join(ROOT, 'films.json')))

EMAILS = [('Erik Dane Wirsing', 'erikdanewriter@gmail.com'), ('Eric Belgau', 'ericbelgau@gmail.com')]
LINE1 = 'Attention is the first thing a film has to raise.'
LINE2 = 'Creative that gets films made, and then gets them seen.'
LINE3 = 'From the first pitch to opening night.'
SUBCOPY = ('Gloss creates the identity, pitch deck, and audiovisual pitch that bring in funding and attach cast '
           'to independent films, then builds the campaign that grows an audience through production and release.')

# Slate order, kept the same everywhere.
FILMS = [
    dict(k='sfots', t='So Far Out to Sea', g='Science fiction · Romance · Thriller', slug='so-far-out-to-sea',
         wm=('assets/films/sfots/wordmark-stacked.svg', 1911, 377),
         vimeo=('1254662747', '1252097611'), av_poster='sfots/plate-beyond',
         ds_h='Light travel time, one warm light',
         ds_b='A wordmark whose spacing widens letter by letter, as if the title were drifting apart. A palette split between the far and the near, and rules for imagery, layout, and motion that every later piece follows.',
         credits=[('Based on the novel by', 'Dane St. John'), ('Written for the screen by', 'Eric Belgau')]),
    dict(k='tmw', t='The Miracle Worker', g='Psychological thriller', slug='the-miracle-worker',
         wm=('assets/films/tmw/wordmark.svg', 715, 320),
         vimeo=('1254662947', '1251470142'), av_poster='home/hero-tmw',
         ds_h='Clinical precision, rot underneath',
         ds_b='Built where a surgeon’s obsession meets a killer’s. Cold type, rationed color, and one clean cut through the wordmark, so anything that breaks the pattern lands like a wound.',
         credits=[('Produced by', 'Paul Aniello'), ('Directed by', 'Richard Gray'), ('Written by', 'Eric Belgau')]),
    dict(k='tem', t='The Elixir Man', g='Western', slug='the-elixir-man',
         wm=('assets/films/tem/wordmark-avatar.png', 715, 443),
         vimeo=('1254662880', '1252097483'), av_poster='home/hero-tem',
         ds_h='Tintype, wheat, and oxblood',
         ds_b='A frontier identity on a warm tintype ground: wide-tracked serif capitals, wheat as the single warm light, and oxblood held back for the violence.',
         credits=[('Directed by', 'Richard Gray'), ('Written by', 'Eric Belgau'), ('Presented by', 'Yellowstone Film Ranch')]),
    dict(k='cm', t='Crazy Mountains', g='Western thriller', slug='crazy-mountains',
         wm=('assets/films/cm/wordmark-avatar.png', 664, 277),
         vimeo=('1254659842', '1254660880'), av_poster='home/hero-cm',
         ds_h='One drop, and the course of the water',
         ds_b='The identity is called Watershed. It follows the water, which was here before every camp in the story and is still moving after them, so the design never takes a side.',
         credits=[('Written by', 'Eric Belgau')]),
    dict(k='fp', t='Freeport', g='Heist thriller', slug='freeport',
         wm=('assets/films/fp/wordmark.svg', 308, 181),
         vimeo=('1254662608', '1254661383'), av_poster='home/hero-fp',
         ds_h='Every job is two jobs',
         ds_b='The identity is called The Inside Man. Each frame shows one thing plainly and lets a second meaning sit just behind it, the way every job in the film hides another.',
         credits=[('Produced by', 'Chris Taylor'), ('Produced by', 'Ryan Hamilton'), ('Written by', 'Eric Belgau')]),
    dict(k='wb', t='Wolfsbergen', g='Historical drama · Based on a true story', slug='wolfsbergen',
         wm=('assets/films/wb/wordmark.svg', 910, 86),
         vimeo=('1255963241', '1256016182'), av_poster='wb/plate-title', deck_poster='wb/plate-house', campaign='compact',
         ds_h='A war fought inside the walls',
         ds_b='The identity is called The Threshold. Everything in the film depends on one line: the door, the wall, the floorboards over a hidden room. The title stands on that line, whole and unbroken, and every frame knows which side of it it is on.',
         credits=[('Written by', 'Eric Belgau')]),
    dict(k='cr', t='CONELRAD', g='Historical drama · October 1962', slug='conelrad',
         wm=('assets/films/cr/wordmark.svg', 846, 158),
         vimeo=('1258599221', '1258599065'), av_poster='cr/plate-night', deck_poster='cr/plate-title', campaign='rich',
         ds_h='Two marks, and the silence around them',
         ds_b='A radio dial has two places that matter, 640 and 1240. The title breaks in exactly two places as well, CON, EL, RAD, and the system puts the two emergency marks in those breaks. One amber lamp in the dark, and red saved for the alarm alone.',
         credits=[('Written by', 'Dane Wirsing')]),
]
for f in FILMS:
    f['url'] = f'films/{f["slug"]}/'
    f['ground'] = MAN[f['k']]['ground']

_w = {}
def width(path):
    if path not in _w:
        _w[path] = Image.open(os.path.join(IMG, path)).size[0]
    return _w[path]

def img(p, path, alt, sizes='100vw', lazy=True, cls=''):
    m, l = f'{path}-m.webp', f'{path}-l.webp'
    return (f'<img src="{p}assets/img/{m}" srcset="{p}assets/img/{m} {width(m)}w, {p}assets/img/{l} {width(l)}w" '
            f'sizes="{sizes}" alt="{E(alt)}"{" loading=\"lazy\" decoding=\"async\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""}>')

def zoom(p, path, alt, group, sizes='50vw', cap=None):
    c = f'<figcaption class="caption">{E(cap)}</figcaption>' if cap else ''
    return (f'<figure><button class="zoom" data-full="{p}assets/img/{path}-l.webp" data-group="{group}" data-alt="{E(alt)}" '
            f'aria-label="Enlarge: {E(alt)}">{img(p, path, alt, sizes)}</button>{c}</figure>')

def carousel(p, items, group, w='72%', sizes='(max-width:760px) 90vw, 70vw', caps=True, extra='', wm='86%'):
    figs = ''.join(
        f'<figure class="item"><button data-full="{p}assets/img/{path}-l.webp" data-group="{group}" data-alt="{E(alt)}" '
        f'aria-label="Enlarge: {E(alt)}">{img(p, path, alt, sizes)}</button>'
        + (f'<figcaption class="caption">{E(alt)}</figcaption>' if caps else '') + '</figure>'
        for path, alt in items)
    return (f'<div class="car {extra}" style="--w:{w};--wm:{wm}"><div class="track" aria-label="Gallery, use arrow keys">{figs}</div>'
            f'<div class="ctl"><span class="count"><b>01</b> / {len(items):02d}</span><span class="bar"><i></i></span>'
            f'<span class="arrows"><button data-prev aria-label="Previous">&larr;</button><button data-next aria-label="Next">&rarr;</button></span></div></div>')

def video(p, vid, title, kind, poster, lazy=True):
    return (f'<div class="vid" data-vimeo="{vid}" data-title="{E(title)}, {E(kind)}"><button aria-label="Play {E(title)}, {E(kind)}">'
            f'{img(p, poster, "", "100vw", lazy)}<span class="play"><span class="ring"></span>'
            f'<span><b>{E(kind)}</b><small class="caption">{E(title)}</small></span></span></button></div>')

# ---- No widows or orphans: tie the last two words of every heading, paragraph and caption together.
def _tie(inner):
    depth, last = 0, -1
    for i, ch in enumerate(inner):
        if ch == '<': depth += 1
        elif ch == '>': depth -= 1
        elif ch == ' ' and depth == 0: last = i
    if last == -1: return inner
    tail = re.sub(r'<[^>]+>', '', inner[last + 1:])
    if len(tail) > 18: return inner          # very long last word: leave it alone
    return inner[:last] + '&nbsp;' + inner[last + 1:]

def no_orphans(doc):
    pat = re.compile(r'(<(h1|h2|h3|p|figcaption|dd)\b[^>]*>)(.*?)(</\2>)', re.S)
    return pat.sub(lambda m: m.group(1) + _tie(m.group(3)) + m.group(4), doc)

NAV = [('Slate', 'slate/'), ('Process', 'process/'), ('About', 'about/'), ('Contact', 'contact/')]

def page(path, title, desc, body, current=None, solid=False):
    depth = len(path.split('/')) if path else 0
    p = '../' * depth
    nav = ''.join(f'<a href="{p}{u}"{" aria-current=\"page\"" if n == current else ""}>{n}</a>' for n, u in NAV)
    mnav = ''.join(f'<a href="{p}{u}">{n}</a>' for n, u in NAV)
    fmails = ''.join(f'<a href="mailto:{m}">{m}</a>' for _, m in EMAILS)
    body = body.replace('{p}', p)
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta name="theme-color" content="#0B1119">
<link rel="icon" href="{p}assets/brand/gloss-logomark-gold.svg" type="image/svg+xml">
<link rel="preload" href="{p}assets/fonts/fraunces-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/gloss.css">
</head>
<body>
<header class="hdr"{" data-solid" if solid else ""}>
  <div class="wrap">
    <a class="brand" href="{p}" aria-label="Gloss Productions, home"><img src="{p}assets/brand/gloss-logomark-gold.svg" alt="Gloss Productions" width="48" height="35"></a>
    <nav aria-label="Main">{nav}</nav>
    <button class="menu-btn" data-menu aria-label="Open menu">Menu</button>
  </div>
</header>
<div class="menu" aria-label="Menu">
  <button class="menu-btn close" data-menu style="display:block">Close</button>
  <a href="{p}">Home</a>{mnav}
  <p class="caption">{"<br>".join(m for _, m in EMAILS)}</p>
</div>
<main>
{body}
</main>
<footer class="ftr">
  <div class="wrap">
    <div class="top">
      <a href="{p}" aria-label="Gloss Productions, home"><img src="{p}assets/brand/gloss-logo-champagne.svg" alt="Gloss Productions" width="150" height="100"></a>
      <nav aria-label="Footer"><a href="{p}">Home</a>{nav.replace(' aria-current="page"', '')}</nav>
      <div class="mails">{fmails}</div>
    </div>
    <div class="bot"><span>Gloss Productions Inc.</span><span>&copy; 2026</span></div>
  </div>
</footer>
<div class="lb" role="dialog" aria-modal="true" aria-label="Image viewer">
  <div class="top"><span class="count"></span><button data-lb-close>Close</button></div>
  <div class="stage"><img alt=""></div>
  <div class="bot"><button data-lb-prev>Previous</button><span class="caption cap"></span><button data-lb-next>Next</button></div>
</div>
<script src="{p}assets/js/gloss.js"></script>
</body>
</html>
'''
    doc = no_orphans(doc)
    out = os.path.join(ROOT, path, 'index.html') if path else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)
    print('wrote', out)

def contact_block(p):
    return ''.join(f'<div><p class="label">{E(n)}</p><a class="mail" href="mailto:{m}">{m}</a></div>' for n, m in EMAILS)

def slate_tile(p, f, sizes='(max-width:760px) 90vw, 46vw'):
    return (f'<a class="tile" href="{p}{f["url"]}"><div class="ph">{img(p, "slate/" + f["k"], f["t"], sizes)}</div>'
            f'<div class="cap"><span class="t">{E(f["t"])}</span><span class="g">{E(f["g"])}</span></div></a>')

def collage(p, cells):
    """Four-piece panel: one tall image, two small, one wide. cells = (img, caption, object-position, is_video)"""
    out = ''
    for n, (path, cap, pos, vid) in enumerate(cells):
        ring = '<span class="ring" aria-hidden="true"></span>' if vid else ''
        out += (f'<figure class="c c{n + 1}">' + img(p, path, cap, "(max-width:900px) 50vw, 25vw").replace('<img ', f'<img style="object-position:{pos}" ', 1) +
                f'{ring}</figure>')
    return f'<div class="collage">{out}</div>'

def film(k):
    return next(f for f in FILMS if f['k'] == k)

def close_band(p, headline):
    return f'''<section class="close-band" style="border-top:1px solid var(--line)"><div class="wrap rv">
  <p class="label gold">Contact</p>
  <h2 class="headline">{headline}</h2>
  <div class="people">{contact_block(p)}</div>
</div></section>'''

# ---------------------------------------------------------------- Home
def home():
    p = '{p}'
    has_bg = os.path.exists(os.path.join(IMG, 'home', 'hero-gloss-l.webp'))
    bg = img(p, 'home/hero-gloss', '', '100vw', lazy=False, cls='bg') if has_bg else ''
    tiles = ''.join(f'<div class="item">{slate_tile(p, f, "(max-width:760px) 86vw, 46vw")}</div>' for f in FILMS)
    # featured audiovisual pitches: one player, one tab per film
    feat = ''.join(f'<button role="tab" data-vimeo="{f["vimeo"][1]}" data-title="{E(f["t"])}" data-poster="{p}assets/img/{f["av_poster"]}-l.webp"'
                   f'{" aria-selected=\"true\"" if i == 0 else ""}>{E(f["t"])}</button>' for i, f in enumerate(FILMS))
    first = FILMS[0]
    stages = ['Design system', 'Pitch deck', 'Audiovisual pitch', 'Foundation', 'Tease', 'Reveal', 'Release']
    steps = ''.join(f'<li class="{"lit" if i >= 3 else ""}"><span class="label{" gold" if i == 3 else ""}{"" if i in (0, 3) else " blank"}">'
                    f'{"The pitch" if i == 0 else ("After funding" if i == 3 else "&nbsp;")}</span><span class="n">{s}</span></li>' for i, s in enumerate(stages))
    body = f'''
<section class="ghero{" has-bg" if has_bg else ""}" aria-label="Gloss Productions">
  {bg}
  <div class="wrap">
    <img class="logo" src="{p}assets/brand/gloss-logo-gold.svg" alt="Gloss Productions" width="520" height="348">
    <h1 class="display">{LINE2}</h1>
    <p class="lead">{SUBCOPY}</p>
    <div class="acts"><a class="link" href="{p}slate/">The slate</a><a class="link" href="{p}process/">Process</a></div>
  </div>
</section>

<section class="section tight">
  <div class="wrap chapters">
    <article class="chapter rv">
      {collage(p, [("home/m-pilar", "Character portrait", "50% 25%", False), ("home/m-cecelia", "Character portrait", "78% 30%", False), ("home/hero-cm", "Audiovisual pitch", "55% 50%", True), ("home/m-discovery", "Story plate", "50% 55%", False)])}
      <hr class="beam">
      <p class="label">The pitch</p>
      <h2 class="sub">Funding and attachment</h2>
      <p class="body">The pieces that put a film in front of investors, producers, and talent before it exists. Each is approved before the next begins.</p>
      <ul><li>Design system <span>The film’s identity</span></li><li>Pitch deck <span>PDF, PowerPoint, animated</span></li><li>Audiovisual pitch <span>Narrated and scored</span></li></ul>
    </article>
    <article class="chapter rv">
      {collage(p, [("home/m-elk", "Campaign portrait", "64% 30%", False), ("home/m-lens", "Campaign image", "60% 50%", False), ("home/m-joseph", "Campaign image", "68% 40%", False), ("home/m-freeport", "Campaign image", "50% 60%", False)])}
      <hr class="beam">
      <p class="label">The campaign</p>
      <h2 class="sub">Anticipation through release</h2>
      <p class="body">Once the money is in, the campaign keeps the film in view while it shoots, and carries that interest into its release.</p>
      <ul><li>Foundation <span>Social profiles and templates</span></li><li>Tease <span>Poster, posts, in-world pieces</span></li><li>Reveal <span>The film’s website</span></li><li>Release <span>Press kit and trade ads</span></li></ul>
    </article>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="rv sect-hd">
      <div><p class="label">Audiovisual pitches</p><h2 class="headline">Stories that travel without the filmmakers in the room</h2></div>
    </div>
    <div class="feat rv">
      <div class="vid" data-vimeo="{first["vimeo"][1]}" data-title="{E(first["t"])}, Audiovisual pitch" id="feat-player"><button aria-label="Play {E(first["t"])}, Audiovisual pitch">
        {img(p, first["av_poster"], "", "100vw")}<span class="play"><span class="ring"></span><span><b>Audiovisual pitch</b><small class="caption">{E(first["t"])}</small></span></span></button></div>
      <div class="tabs" role="tablist" aria-label="Choose a film">{feat}</div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="rv sect-hd">
      <div><p class="label">Slate</p><h2 class="headline">Every film, its own world</h2></div>
      <a class="link" href="{p}slate/">The slate</a>
    </div>
    <div class="car slate bleed rv"><div class="track">{tiles}</div>
      <div class="ctl"><span class="count"><b>01</b> / {len(FILMS):02d}</span><span class="bar"><i></i></span><span class="arrows"><button data-prev aria-label="Previous">&larr;</button><button data-next aria-label="Next">&rarr;</button></span></div></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="split rv" style="margin-bottom:56px">
      <div><p class="label">Process</p></div>
      <div><h2 class="headline">{LINE3}</h2><p class="lead" style="margin-top:26px">Gloss starts with a treatment or synopsis, a character or cast list, and the names and titles of the people behind the film.</p></div>
    </div>
    <ol class="steps rv">{steps}</ol>
    <div style="margin-top:48px" class="rv"><a class="link" href="{p}process/">How Gloss works</a></div>
  </div>
</section>
{close_band(p, LINE1)}
'''
    page('', 'Gloss Productions', SUBCOPY, body)

# ---------------------------------------------------------------- Slate
def slate():
    p = '{p}'
    body = f'''
<section class="intro"><div class="wrap">
  <p class="label gold">Slate</p>
  <h1 class="display">Every film, its own world</h1>
  <p class="lead">No two films share a wordmark, a palette, or a typeface. Each is built from scratch, then carried from the first pitch through its release campaign.</p>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="tiles">{"".join(f'<div class="rv">{slate_tile(p, f)}</div>' for f in FILMS)}</div>
</div></section>'''
    page('slate', 'Slate · Gloss Productions', 'The Gloss Productions slate: each film with its own identity, pitch, and campaign.', body, 'Slate', solid=True)

# ---------------------------------------------------------------- Process
def process():
    p = '{p}'
    def st(label, title, text, ph, src, ok=None):
        okh = f'<span class="ok">{ok}</span>' if ok else ''
        return (f'<div class="st rv"><p class="label">{label}</p><a class="ph" href="{p}{film(src)["url"]}">{img(p, ph, "", "(max-width:900px) 90vw, 25vw")}</a>'
                f'<h3 class="sub">{title}</h3><p>{text}</p></div>')
    pitch = (st('Stage one', 'Design system', 'The film’s identity: wordmark and lockups, type, color, imagery, layout, motion, and voice. Every later piece is built from it.', 'cm/ds-thumb', 'cm')
             + st('Stage two', 'Pitch deck', 'The logline, story, characters, world, comparable films, and team, built strictly from the design system. Delivered as PDF, PowerPoint, and an animated version.', 'fp/deck/03', 'fp')
             + st('Stage three', 'Audiovisual pitch', 'Three to seven minutes. The deck in motion, with voiceover narration and an original composed score.', 'home/hero-tem', 'tem'))
    camp = (st('Phase one', 'Foundation', 'The film’s public presence: social profiles, avatars, banners, highlight covers, and post templates.', 'tmw/found/youtube', 'tmw')
            + st('Phase two', 'Tease', 'First looks: a teaser poster, story-beat posts, and in-world pieces made as if they came from inside the film.', 'cm/tease/post-2', 'cm')
            + st('Phase three', 'Reveal', 'The film’s own website, with its story, characters, world, and trailer.', 'tem/reveal/hero', 'tem')
            + st('Phase four', 'Release', 'The press kit and trade advertising that carry the film into its release.', 'fp/release/mockup', 'fp'))
    body = f'''
<section class="intro"><div class="wrap">
  <p class="label gold">Process</p>
  <h1 class="display">{LINE3}</h1>
  <p class="lead">{SUBCOPY}</p>
</div></section>

<section class="section tight" style="padding-top:0"><div class="wrap">
  <div class="start rv">
    <div><p class="label gold">To begin</p></div>
    <div class="need"><p class="caption">One</p><p class="sub">A treatment or synopsis</p></div>
    <div class="need"><p class="caption">Two</p><p class="sub">A character or cast list</p></div>
    <div class="need"><p class="caption">Three</p><p class="sub">Stakeholder names and titles</p></div>
  </div>
</div></section>

<section class="section tight"><div class="wrap">
  <div class="split rv" style="margin-bottom:72px"><div><p class="label">Chapter one · The pitch</p></div>
    <div><h2 class="headline">Funding and attachment</h2><p class="lead" style="margin-top:24px">Each piece is approved before the next begins, so the deck and the audiovisual pitch inherit an identity the filmmakers have already signed off.</p></div></div>
  <div class="flow" style="--n:3">{pitch}</div>

  <div class="hinge rv"><div class="c"><p class="label gold">The turn</p><p class="headline">Funding</p><span class="caption">The campaign begins once the money is in</span></div></div>

  <div class="split rv" style="margin-bottom:72px"><div><p class="label gold">Chapter two · The campaign</p></div>
    <div><h2 class="headline">Anticipation through release</h2><p class="lead" style="margin-top:24px">The campaign keeps the energy of the film alive while it shoots, then turns that interest into an audience.</p></div></div>
  <div class="flow lit" style="--n:4">{camp}</div>
</div></section>

<section class="section"><div class="wrap rv">
  <p class="label">See it in full</p>
  <h2 class="headline" style="max-width:16em">Every stage, film by film</h2>
  <div style="margin-top:36px"><a class="link" href="{p}slate/">The slate</a></div>
</div></section>
{close_band(p, "Send a treatment, a cast list, and the names behind the film.")}'''
    page('process', 'Process · Gloss Productions', 'How Gloss Productions works, from the first pitch to opening night.', body, 'Process', solid=True)

# ---------------------------------------------------------------- About
def about():
    p = '{p}'
    who = [('Independent producers', 'A complete pitch package and a campaign, all built on one identity for the film.'),
           ('Investors', 'A clear view of the story, the world, the characters, and the team before committing.'),
           ('Casting agents', 'Character portraits and story context that show each role inside the world of the film.'),
           ('Actors', 'A sense of the film’s tone, look, and ambition before the first conversation.')]
    body = f'''
<section class="intro"><div class="wrap">
  <p class="label gold">About</p>
  <h1 class="display">{LINE2}</h1>
  <p class="lead">{SUBCOPY}</p>
</div></section>
<section class="section tight" style="padding-top:0"><div class="wrap">
  <div class="split rv" style="margin-bottom:56px"><div><p class="label">Who it is for</p></div><div><h2 class="headline">Everyone a film has to persuade</h2></div></div>
  <div class="who rv">{"".join(f'<div><p class="sub">{a}</p><p>{b}</p></div>' for a, b in who)}</div>
</div></section>
<section class="section"><div class="wrap split rv">
  <div><p class="label">How each film is built</p></div>
  <div>
    <h2 class="headline">Every film gets its own identity</h2>
    <p class="lead" style="margin-top:26px">No two films on the slate share a wordmark, a palette, or a typeface. Gloss stays in the background: its mark appears once in a film’s package, on the closing card.</p>
    <div style="margin-top:36px"><a class="link" href="{p}slate/">The slate</a></div>
  </div>
</div></section>'''
    page('about', 'About · Gloss Productions', SUBCOPY, body, 'About', solid=True)

# ---------------------------------------------------------------- Contact
def contact():
    p = '{p}'
    body = f'''
<section class="intro" style="min-height:100svh"><div class="wrap">
  <p class="label gold">Contact</p>
  <h1 class="display">{LINE1}</h1>
  <p class="lead">To start, Gloss needs a treatment or synopsis, a character or cast list, and the names and titles of the people behind the film.</p>
  <div class="people" style="margin-top:64px">{contact_block(p)}</div>
</div></section>'''
    page('contact', 'Contact · Gloss Productions', 'Contact Gloss Productions.', body, 'Contact', solid=True)

# ---------------------------------------------------------------- Film pages
def rich_campaign(p, f, m, g):
    k = f['k']
    iw = ''.join(f'<figure class="iw">{zoom(p, a, b, "tease", "(max-width:760px) 46vw, 24vw")}<figcaption class="caption">{E(b)}</figcaption></figure>' for a, b in m['iw'])
    gif = lambda s: f'<figure class="gif"><img src="{p}assets/media/{k}/banner-{s}.gif" width="{s.split("x")[0]}" height="{s.split("x")[1]}" alt="Animated web banner, {s}" loading="lazy"><figcaption class="caption">{s}</figcaption></figure>'
    banners = f'<div class="gcol">{gif("970x250")}{gif("728x90")}{gif("300x250")}</div><div class="gcol tall">{gif("300x600")}</div>'
    return f'''<section id="foundation" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Foundation</p><h2 class="headline">A home for the film online</h2></div>
    <p class="body">Key art, the social profile kit, and post templates: channel banners and headers, highlight covers, and ready-to-use templates for announcements, characters, quotes, and countdowns.</p></div>
  <div class="poster-set rv">
    {zoom(p, f"{k}/found/keyart-v", "Key art · Vertical", "found", "(max-width:760px) 90vw, 40vw", "Key art · Vertical")}
    <div>{zoom(p, f"{k}/found/keyart", "Key art · Horizontal, textless", "found", "(max-width:760px) 90vw, 50vw", "Key art · Horizontal, textless")}
      <div style="margin-top:clamp(12px,1.4vw,24px)">{zoom(p, f"{k}/found/youtube", "YouTube channel banner", "found", "(max-width:760px) 90vw, 50vw", "YouTube channel banner")}</div></div>
  </div>
  <div class="grid g2 rv" style="margin-top:clamp(12px,1.4vw,24px)">{zoom(p, f"{k}/found/x", "X header", "found", "(max-width:760px) 90vw, 45vw", "X header")}{zoom(p, f"{k}/found/fb", "Facebook cover", "found", "(max-width:760px) 90vw, 45vw", "Facebook cover")}</div>
  <div class="sublabel rv"><p class="label">Highlight covers</p></div>
  <div class="grid g5 rv">{g(m["hl"], "found", "(max-width:900px) 45vw, 18vw")}</div>
  <div class="sublabel rv"><p class="label">Post templates</p></div>
  <div class="grid g4 rv">{g(m["tpl"], "found", "(max-width:900px) 45vw, 23vw")}</div>
</div></section>

<section id="tease" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Tease</p><h2 class="headline">First looks</h2></div>
    <p class="body">A set of teaser posters, story-beat social promos, and in-world pieces made as if they came from inside the station: a 1962 newspaper ad, a KWHV radio card, the transmitter log, and a repair tag.</p></div>
  <div class="grid g4 rv">{g(m["tposters"], "tease", "(max-width:900px) 45vw, 23vw")}</div>
  <div class="sublabel rv"><p class="label">Social promos</p></div>
  <div class="grid g3 rv">{g(m["posts"], "tease", "(max-width:900px) 45vw, 30vw")}</div>
</div>
<div class="band" style="margin-top:clamp(48px,6vw,88px)"><div class="wrap">
  <div class="sublabel rv" style="margin-top:0"><p class="label">In-world pieces</p><span class="caption">Printed props from KWHV</span></div>
  <div class="paper four rv">{iw}</div>
</div></div></section>

<section id="reveal" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Reveal</p><h2 class="headline">The poster, the faces, and the film’s own website</h2></div>
    <p class="body">The official one-sheet, a character poster for each of the principals, a swipe-to-tune carousel, and a complete website design for the film, desktop and mobile.</p></div>
  <div class="poster-set rv">
    {zoom(p, f"{k}/reveal/poster", "Official poster", "reveal", "(max-width:760px) 90vw, 42vw", "Official poster")}
    <div class="grid g2">{g(m["chars"][:4], "reveal", "(max-width:760px) 45vw, 24vw")}</div>
  </div>
  <div class="grid g4 rv" style="margin-top:clamp(12px,1.4vw,24px)">{g(m["chars"][4:], "reveal", "(max-width:900px) 45vw, 23vw")}</div>
  <div class="sublabel rv"><p class="label">Character posters</p><span class="caption">The full set, in a row</span></div>
  <div class="rv">{zoom(p, f"{k}/reveal/charrow", "Character posters in a row", "reveal", "100vw")}</div>
  <div class="sublabel rv"><p class="label">Swipe to tune</p><span class="caption">A seven-card Instagram carousel</span></div>
  <div class="rv">{carousel(p, m["swipe"], "reveal", "26%", "(max-width:760px) 70vw, 26vw", extra="bleed", wm="70%")}</div>
  <div class="sublabel rv"><p class="label">The film’s own website</p></div>
  <div class="pair rv">
    {zoom(p, f"{k}/reveal/hero", "Website · Desktop hero", "reveal", "(max-width:760px) 90vw, 70vw", "Desktop")}
    <div class="phone">{zoom(p, f"{k}/reveal/mobile", "Website · Mobile first screen", "reveal", "(max-width:760px) 60vw, 22vw", "Mobile")}</div>
  </div>
  <div class="rv" style="margin-top:clamp(20px,2.4vw,40px)">{carousel(p, m["reveal"], "reveal", "56%", "(max-width:760px) 90vw, 55vw", extra="bleed strip")}</div>
</div></section>

<section id="release" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Release</p><h2 class="headline">On the page, on the road, and on the air</h2></div>
    <p class="body">A full-page trade ad, roadside billboards, a day-by-day countdown through the thirteen days of the crisis, a radio spot, animated web banners, and the press kit.</p></div>
  <div class="rv">{zoom(p, f"{k}/release/mockup", "Trade ad in a magazine spread", "release", "100vw", "Trade ad · Magazine spread")}</div>
  <div class="sublabel rv"><p class="label">Billboards</p></div>
  <div class="rv">{carousel(p, m["bill"], "release", "56%", "(max-width:760px) 90vw, 55vw", extra="bleed strip")}</div>
  <div class="sublabel rv"><p class="label">Thirteen days</p><span class="caption">One post for each day of the crisis</span></div>
  <div class="rv">{carousel(p, m["days"], "release", "24%", "(max-width:760px) 70vw, 24vw", extra="bleed", wm="70%")}</div>
  <div class="audio rv">
    <div><p class="label">Radio spot</p><p class="sub">“Dead air”</p><p class="caption">Thirty seconds</p></div>
    <audio controls preload="none" src="{p}assets/media/{k}/radio-spot-dead-air.mp3">Your browser cannot play this audio.</audio>
  </div>
  <div class="sublabel rv"><p class="label">Animated web banners</p></div>
  <div class="gifs rv">{banners}</div>
  <div class="sublabel rv"><p class="label">Trade ad and press kit</p><span class="caption">Select any page to enlarge</span></div>
  <div class="rv">{carousel(p, [(f"{k}/release/tradead", "Trade ad · Full page")] + m["epk"], "release", "30%", "(max-width:760px) 70vw, 30vw", extra="bleed", wm="72%")}</div>
</div></section>
'''

def compact_campaign(p, f, m, g):
    k = f['k']
    return f'''<section id="tease" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Tease</p><h2 class="headline">First looks</h2></div>
    <p class="body">Social promos built from the story’s strongest beats, each made for both the feed and full-screen stories.</p></div>
  <div class="sublabel rv" style="margin-top:0"><p class="label">Feed</p></div>
  <div class="grid g4 rv">{g(m["feed"], "tease", "(max-width:900px) 45vw, 23vw")}</div>
  <div class="sublabel rv"><p class="label">Stories</p></div>
  <div class="grid g4 rv">{g(m["story"], "tease", "(max-width:900px) 45vw, 23vw")}</div>
</div></section>

<section id="reveal" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Reveal</p><h2 class="headline">The poster and the film’s own website</h2></div>
    <p class="body">The official one-sheet, and a complete website design for the film, desktop and mobile: hero, logline, teaser player, story, principal cast, and the true story behind it.</p></div>
  <div class="poster-set rv">
    {zoom(p, f"{k}/poster", "Official poster", "reveal", "(max-width:760px) 90vw, 42vw", "Official poster")}
    <div>{zoom(p, f"{k}/reveal/hero", "Website · Desktop hero", "reveal", "(max-width:760px) 90vw, 48vw", "Website · Desktop")}
      <div style="max-width:46%;margin-top:clamp(12px,1.4vw,24px)">{zoom(p, f"{k}/reveal/mobile", "Website · Mobile first screen", "reveal", "(max-width:760px) 45vw, 22vw", "Website · Mobile")}</div></div>
  </div>
  <div class="sublabel rv"><p class="label">Inside the site</p></div>
  <div class="rv">{carousel(p, m["reveal"], "reveal", "56%", "(max-width:760px) 90vw, 55vw", extra="bleed strip")}</div>
</div></section>
'''

def film_page(i):
    f = FILMS[i]; k = f['k']; m = MAN[k]; p = '{p}'; T = f['t']
    nxt = FILMS[(i + 1) % len(FILMS)]
    g = lambda items, grp, s='25vw', caps=True: ''.join(zoom(p, a, b, grp, s, b if caps else None) for a, b in items)
    ds = ''.join(f'<img src="{p}assets/img/{path}" width="{w}" height="{h}" alt="{E(T)} design system, part {n + 1}" loading="lazy" decoding="async">'
                 for n, (path, (w, h)) in enumerate(m['ds']))
    yt = f'{k}/found/youtube'
    deck_poster = f.get('deck_poster', yt)
    if f.get('campaign') == 'rich':
        camp_nav = '<a href="#foundation">Foundation</a><a href="#tease">Tease</a><a href="#reveal">Reveal</a><a href="#release">Release</a>'
        camp = rich_campaign(p, f, m, g)
    elif f.get('campaign') == 'compact':
        camp_nav = '<a href="#tease">Tease</a><a href="#reveal">Reveal</a>'
        camp = compact_campaign(p, f, m, g)
    else:
        camp_nav = '<a href="#foundation">Foundation</a><a href="#tease">Tease</a><a href="#reveal">Reveal</a><a href="#release">Release</a>'
        iw = ''.join(f'<figure class="iw">{zoom(p, a, b, "tease", "(max-width:760px) 46vw, 28vw")}<figcaption class="caption">{E(b)}</figcaption></figure>' for a, b in m['iw'])
        camp = f'''<section id="foundation" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Foundation</p><h2 class="headline">A home for the film online</h2></div>
    <p class="body">The social profile kit and post templates: channel banners, avatars, highlight covers, and ready-to-use templates for announcements, characters, quotes, and countdowns.</p></div>
  <div class="rv">{zoom(p, yt, "YouTube channel banner", "found", "100vw", "YouTube channel banner")}</div>
  <div class="sublabel rv"><p class="label">Highlight covers</p></div>
  <div class="grid g5 rv">{g(m["hl"], "found", "(max-width:900px) 45vw, 18vw")}</div>
  <div class="sublabel rv"><p class="label">Post templates</p></div>
  <div class="grid g4 rv">{g(m["tpl"], "found", "(max-width:900px) 45vw, 23vw")}</div>
</div></section>

<section id="tease" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Tease</p><h2 class="headline">First looks</h2></div>
    <p class="body">A teaser poster, story-beat posts, and in-world pieces made as if they came from inside the film.</p></div>
  <div class="poster-set rv">
    {zoom(p, f"{k}/tease/poster", "Teaser poster", "tease", "(max-width:760px) 90vw, 42vw", "Teaser poster")}
    <div class="grid g2">{g(m["posts"], "tease", "(max-width:760px) 45vw, 24vw")}</div>
  </div>
</div>
<div class="band" style="margin-top:clamp(48px,6vw,88px)"><div class="wrap">
  <div class="sublabel rv" style="margin-top:0"><p class="label">In-world pieces</p><span class="caption">Printed props and their social versions</span></div>
  <div class="paper rv">{iw}</div>
</div></div></section>

<section id="reveal" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Reveal</p><h2 class="headline">The film’s own website</h2></div>
    <p class="body">A complete website design for the film, desktop and mobile: hero, logline, teaser player, story, principal cast, the world of the film, and an updates sign-up.</p></div>
  <div class="pair rv">
    {zoom(p, f"{k}/reveal/hero", "Website · Desktop hero", "reveal", "(max-width:760px) 90vw, 70vw", "Desktop")}
    <div class="phone">{zoom(p, f"{k}/reveal/mobile", "Website · Mobile first screen", "reveal", "(max-width:760px) 60vw, 22vw", "Mobile")}</div>
  </div>
  <div class="sublabel rv"><p class="label">Inside the site</p></div>
  <div class="rv">{carousel(p, m["reveal"], "reveal", "56%", "(max-width:760px) 90vw, 55vw", extra="bleed strip")}</div>
</div></section>

<section id="release" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Release</p><h2 class="headline">Ready for the press</h2></div>
    <p class="body">A full-page trade ad and a press kit with fact sheet, synopsis, story, characters, the world of the film, filmmakers, and stills.</p></div>
  <div class="rv">{zoom(p, f"{k}/release/mockup", "Trade ad in a magazine spread", "release", "100vw", "Trade ad · Magazine spread")}</div>
  <div class="sublabel rv"><p class="label">Trade ad and press kit</p><span class="caption">Select any page to enlarge</span></div>
  <div class="rv">{carousel(p, [(f"{k}/release/tradead", "Trade ad · Full page")] + m["epk"], "release", "30%", "(max-width:760px) 70vw, 30vw", extra="bleed", wm="72%")}</div>
</div></section>

'''
    wmsrc, ww, wh = f['wm']
    body = f'''
<section class="ftitle" style="--film-ground:{f["ground"]}" aria-label="{E(T)}">
  <div class="mark"><img src="{p}{wmsrc}" alt="{E(T)}" width="{ww}" height="{wh}"></div>
  <p class="label">{E(f["g"])}</p>
</section>

<nav class="subnav" aria-label="On this page"><div class="wrap">
  <span class="grp">The pitch</span><a href="#design-system">Design system</a><a href="#pitch-deck">Pitch deck</a><a href="#audiovisual-pitch">Audiovisual pitch</a>
  <span class="sep"></span>
  <span class="grp">The campaign</span>{camp_nav}
</div></nav>

<div id="pitch" class="chapline"><div class="wrap"><p class="label gold">Chapter one · The pitch</p><span></span></div></div>

<section id="design-system" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Design system</p><h2 class="headline">{f["ds_h"]}</h2></div>
    <p class="body">{f["ds_b"]}</p></div>
  <div class="dsview rv"><div class="scroller" tabindex="0" aria-label="{E(T)} design system guide, scroll to read">{ds}</div><p class="caption hint">Scroll inside the guide to read it top to bottom</p></div>
</div></section>

<section id="pitch-deck" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Pitch deck</p><h2 class="headline">The story, told to win the room</h2></div>
    <p class="body">Built strictly from the design system: the logline, the story, the characters, the world of the film, and the team. Delivered as PDF, PowerPoint, and the animated version below.</p></div>
  <div class="rv">{video(p, f["vimeo"][0], T, "Animated pitch deck", deck_poster)}</div>
  <div class="sublabel rv"><p class="label">The slides</p><span class="caption">Select any slide to enlarge</span></div>
  <div class="rv">{carousel(p, m["deck"], "deck", "58%", "(max-width:760px) 90vw, 56vw", extra="bleed")}</div>
</div></section>

<section id="audiovisual-pitch" class="part"><div class="wrap">
  <div class="hd rv"><div><p class="label">Audiovisual pitch</p><h2 class="headline">The pitch, given a voice</h2></div>
    <p class="body">The deck becomes a short film: slow movement through the plates, a narrator reading the story and introducing the characters, and an original score.</p></div>
  <div class="rv">{video(p, f["vimeo"][1], T, "Audiovisual pitch", f["av_poster"])}</div>
</div></section>

<div class="wrap"><div class="hinge rv"><div class="c"><p class="label gold">The turn</p><p class="headline">Funding</p><span class="caption">The campaign begins once the money is in</span></div></div></div>

<div id="campaign" class="chapline"><div class="wrap"><p class="label gold">Chapter two · The campaign</p><span></span></div></div>

{camp}
<section class="section" style="border-top:1px solid var(--line)"><div class="wrap">
  <a class="next rv" href="{p}{nxt["url"]}">
    <div><p class="label">Next on the slate</p><h2 class="headline" style="margin-top:18px"><i>{E(nxt["t"])}</i></h2><p class="caption" style="margin-top:12px">{E(nxt["g"])}</p><span class="link" style="margin-top:28px">View the work</span></div>
    <div class="ph">{img(p, "slate/" + nxt["k"], nxt["t"], "(max-width:760px) 90vw, 55vw")}</div>
  </a>
</div></section>'''
    page(f'films/{f["slug"]}', f'{T} · Gloss Productions',
         f'The identity, pitch deck, audiovisual pitch, and campaign Gloss Productions created for {T}.', body)

def referenced():
    """Every asset file the pages use, so unused images can be cleared out."""
    used = set()
    for dp, _, fs in os.walk(ROOT):
        for fn in fs:
            if fn == 'index.html':
                for u in re.findall(r'assets/[^"\s,)]+', open(os.path.join(dp, fn), encoding='utf-8').read()):
                    used.add(os.path.normpath(u))
    used |= {os.path.normpath(u) for u in re.findall(r'assets/[^"\s,)]+', open(os.path.join(ROOT, 'assets/css/gloss.css')).read().replace('../', 'assets/'))}
    return used

if __name__ == '__main__':
    home(); slate(); process(); about(); contact()
    for i in range(len(FILMS)): film_page(i)
    open(os.path.join(ROOT, '.nojekyll'), 'w').close()
    used = referenced()
    stale = [os.path.relpath(os.path.join(dp, fn), ROOT) for dp, _, fs in os.walk(os.path.join(ROOT, 'assets'))
             for fn in fs if os.path.normpath(os.path.relpath(os.path.join(dp, fn), ROOT)) not in used]
    open(os.path.join(ROOT, 'unused.txt'), 'w').write('\n'.join(sorted(stale)))
    print('unused assets:', len(stale))
