#!/usr/bin/env python3
"""Bygger förslaget Archive Skins ur den orörda kopian.

Läser baseline/ew51u1db/{index,mobile}.html och assets/css/, skriver
baseline/ew51u1db/archive-skins/{index,mobile}.html och css/ (varm palett).
Baslinjen ändras aldrig. Kör: python3 tools/proposals/build-archive-skins.py
"""
import re, os, sys, glob, pathlib, json

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2] / 'baseline/ew51u1db')
OUT = ROOT / 'archive-skins'

# Varm palett ur 1920–30-talsreklamen: pappersytor och Lux-rött. Electrolux marinblå behålls.
PALETTE = {
    '#e1e8eb': '#eadfca', '#c3cdd4': '#d6c6aa', '#f6f6f6': '#f3ead9', '#e8e8e8': '#e7dcc8',
    '#c92c25': '#a8302b', '#ffe0de': '#f2d6bf',
    '#ffffff': '#fbf6ec', '#fff': '#fbf6ec',
}
def warm(text):
    def rep(m):
        h = m.group(0).lower()
        return PALETTE.get(h, m.group(0))
    # bara hela färgkoder: #fff följt av ett icke-hex-tecken (inte #fff6, #ffffff80)
    return re.sub(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F])', rep, text)

# 1. CSS-kopior med varm palett; relativa url() pekar tillbaka på baslinjens assets
(OUT / 'css').mkdir(parents=True, exist_ok=True)
for f in glob.glob(str(ROOT / 'assets/css/*.css')):
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'url\("\.\./', 'url("../../assets/', t)
    open(OUT / 'css' / os.path.basename(f), 'w', encoding='utf-8').write(warm(t))

PICKER = '''<div class="ax-picker" role="radiogroup" aria-labelledby="ax-picker-label">
<p class="ax-picker__label" id="ax-picker-label">Choose finish: <b id="ax-picked">Archive Skin · Luxmetoden 1926</b></p>
<div class="ax-picker__row">
<button type="button" class="ax-swatch" role="radio" aria-checked="true" data-v="lux" aria-label="Archive Skin Luxmetoden 1926"><span style="background-image:url(img/skin-luxmetoden.jpg)"></span></button>
<button type="button" class="ax-swatch" role="radio" aria-checked="false" data-v="nothing" aria-label="Archive Skin Nothing sucks like Electrolux"><span style="background-image:url(img/skin-nothing-sucks.jpg)"></span></button>
<button type="button" class="ax-swatch" role="radio" aria-checked="false" data-v="original" aria-label="Standard design, Light Denim Blue"><span style="background:#5d7487"></span></button>
</div>
<p class="ax-picker__note">Same floor washer, same price in every finish. The Archive Skin is removable. <a href="#archive-skins">About the archive</a></p>
</div>'''

NEWS = '<a class="ax-new" href="#archive-skins"><span class="ax-new__dot">New</span>Archive Skins: a century of Electrolux design, on your floor washer<span class="ax-new__arrow" aria-hidden="true">→</span></a>'

SECTIONS = '''
<section class="ax-section ax-band" id="archive-skins" aria-labelledby="ax-h-hero"><div class="ax-wrap ax-hero">
<img src="img/poster-luxmetoden.jpg" alt="Poster: Electrolux Archive Skins. A floor washer wearing the 1926 Luxmetoden artwork." width="884" height="1779" loading="lazy">
<div><span class="ax-tag">Archive Skins</span>
<h2 class="ax-h2" id="ax-h-hero">Today's technology. A century of building things that last.</h2>
<p class="ax-lead">Electrolux has built vacuum cleaners since the LUX 1 in 1912, and for more than a hundred years the name has stood for machines made to work hard and keep working. Archive Skins put that history on the outside: artwork from our own archive, on a floor washer built with today's technology.</p>
<div class="ax-btns"><a class="ax-btn" href="#gallery">Choose your skin</a></div>
</div></div>

<div class="ax-wrap ax-life" aria-labelledby="ax-h-life">
<h3 class="ax-life__h" id="ax-h-life">Made for everyday life at home, and for years of it</h3>
<div class="ax-life__grid">
<div><b>Replaceable battery</b>Swap the battery instead of the whole machine, and extend cleaning time when you need it.</div>
<div><b>Cleans itself</b>Two-minute self-cleaning after every use keeps the brush roll fresh and ready.</div>
<div><b>Parts and help for its whole life</b>Spare parts, accessories, manuals and support in one place when you register it with MyElectrolux.</div>
<div><b>Works alongside your robot</b>Let the robot do the daily round; use the floor washer for spills, stains and the places it can't reach.</div>
</div>
</div>
<div class="ax-wrap ax-mores">
<details class="ax-more" id="archive">
<summary>The stories behind the skins</summary>
<div class="ax-more__body">
<div class="ax-cards ax-cards--two">
<article class="ax-card"><div class="ax-card__img"><img src="img/ad-luxmetoden-1926.jpg" alt="Swedish brochure from 1926: a woman sails a Lux vacuum cleaner over the globe. Text: Luxmetoden användes över hela jorden." loading="lazy"></div>
<div class="ax-card__body"><span class="ax-card__year">Sweden · 1926</span><h3>Luxmetoden, used all over the world</h3><p>“Luxmetoden användes över hela jorden”: the Lux vacuum as a craft sailing across the globe. Even then, Electrolux sold cleaning as something modern and free.</p></div></article>
<article class="ax-card"><div class="ax-card__img"><img src="img/ad-vacuum-mobile.jpg" alt="Postcard: The Electrolux Vacuum Mobile, a car shaped like a vacuum cleaner. Text: Nothing sucks like Electrolux." loading="lazy"></div>
<div class="ax-card__body"><span class="ax-card__year">From the archive</span><h3>Nothing sucks like Electrolux</h3><p>The Electrolux Vacuum Mobile, a car built like a vacuum cleaner, and a slogan that became a classic.</p></div></article>
</div>
<div class="ax-timeline" aria-label="Timeline">
<div><b>1912</b>LUX 1, the first Lux vacuum cleaner</div>
<div><b>1919</b>Electrolux is founded</div>
<div><b>1926</b>Luxmetoden, “used all over the world”</div>
<div><b>2001</b>Trilobite, the first robot vacuum</div>
<div><b>2004</b>Ergorapido, the first cordless stick vacuum</div>
</div>
</div>
</details>

<details class="ax-more" id="skins-shop">
<summary>Skins for the Electrolux you already own</summary>
<div class="ax-more__body">
<figure class="ax-figure"><img src="img/customised-canister.jpg" alt="An Electrolux canister vacuum cleaner wearing the Nothing sucks like Electrolux skin, on a wooden floor." loading="lazy"><figcaption>The Nothing sucks like Electrolux skin on an existing Electrolux canister vacuum.</figcaption></figure>
<p class="ax-lead">You don't need a new vacuum cleaner. The skins are sold separately as large, removable sheets for Electrolux vacuum cleaners, online and in store at selected retailers.</p>
<div class="ax-shop ax-shop--two">
<div class="ax-product"><div class="ax-product__img"><img src="img/skin-luxmetoden.jpg" alt="Skin sheet with the Luxmetoden 1926 design" loading="lazy"></div><h3>Archive Skin · Luxmetoden 1926</h3><p class="ax-product__fit">Fits the 500, 700 and 900 series</p><div class="ax-product__price">50 SEK</div><a class="ax-btn" href="#" data-ax-buy>Add to basket</a><div class="ax-toast" aria-live="polite"></div></div>
<div class="ax-product"><div class="ax-product__img"><img src="img/skin-nothing-sucks.jpg" alt="Skin sheet with the Nothing sucks like Electrolux design" loading="lazy"></div><h3>Archive Skin · Nothing sucks like Electrolux</h3><p class="ax-product__fit">Fits the 500, 700 and 900 series</p><div class="ax-product__price">50 SEK</div><a class="ax-btn" href="#" data-ax-buy>Add to basket</a><div class="ax-toast" aria-live="polite"></div></div>
</div>
</div>
</details>
</div></section>
'''

NOTES = '''
<section class="ax-section ax-section--paper" id="about-proposal"><div class="ax-wrap"><div class="ax-notes">
<span class="ax-tag">Note on this prototype</span>
<h2>What has changed compared with today's page</h2>
<ol>
<li><b>Warmer palette</b> taken from the 1920s–30s advertising: paper tones instead of white and Lux red for headings, while Electrolux navy stays.</li>
<li><b>Archive Skins at purchase:</b> the finish picker under the product name. Luxmetoden is the default; the standard design is still available.</li>
<li><b>Skins sold separately</b> for existing models, online and in store.</li>
<li><b>Heritage before specifications, kept short:</b> one Archive Skins section before the bundle offer and technical data; the archive stories and the skins for existing models open on demand.</li>
<li><b>The household and the product's lifetime:</b> a short row on durability, self-cleaning, spare parts and support, and how the floor washer fits next to a robot vacuum. All four points are features the product already has.</li>
<li><b>News shown in the page</b> as a small label above the product name, instead of the banner at the top.</li>
</ol>
<p>The aim is a clearer product-level identity built on Electrolux's history in vacuum cleaners. The skin images are concept images; prices and fit are assumptions in the prototype. <a href="../">Compare with the unchanged page</a>.</p>
</div></div></section>
'''

TR = json.load(open(pathlib.Path(__file__).with_name('archive-skins-en.json'), encoding='utf-8'))
def esc(t):
    return t.replace('&', '&amp;')
def translate(s):
    # längsta strängarna först, så att korta inte äter delar av långa
    for sv in sorted(TR, key=len, reverse=True):
        en = TR[sv]
        for k in {sv, esc(sv)}:
            s = re.sub(r'>(\s*)' + re.escape(k) + r'(\s*)<', lambda m: '>' + m.group(1) + esc(en) + m.group(2) + '<', s)
            s = s.replace('placeholder="' + k + '"', 'placeholder="' + esc(en) + '"')
            s = s.replace('aria-label="' + k + '"', 'aria-label="' + esc(en) + '"')
    return s

BAR_OLD = re.compile(r'Student prototype for a university report\..*?</a></div>', re.S)

def build(name, other, other_label):
    s = open(ROOT / name, encoding='utf-8').read()
    s = s.replace('href="assets/css/', 'href="css/')
    s = s.replace('"assets/', '"../assets/').replace('(assets/', '(../assets/').replace(' assets/', ' ../assets/').replace('&quot;assets/', '&quot;../assets/')
    s = warm(s)
    s = s.replace('</head>', '<link rel="stylesheet" href="archive.css"></head>', 1)
    s = translate(s)
    s = re.sub(r'<html lang="[^"]*"', '<html lang="en"', s, count=1)
    assert s.count('<div class="product-landing__title">') == 1
    s = s.replace('<div class="product-landing__title">', NEWS + '<div class="product-landing__title">', 1)
    assert s.count('</h1></div></div>') == 1
    s = s.replace('</h1></div></div>', '</h1></div></div>' + PICKER, 1)
    anchor = '<div class="soft-bundles theme-light"'
    assert s.count(anchor) == 1
    s = s.replace(anchor, SECTIONS + anchor, 1)
    s = s.replace('<footer', NOTES + '<footer', 1)
    bar = ('Student prototype (proposal: Archive Skins). Not an Electrolux website and not affiliated with Electrolux. '
           'Concept products and prices; nothing can be bought. '
           f'<a href="../" style="color:#fff;text-decoration:underline">Unchanged page</a> · '
           f'<a href="{other}" style="color:#fff;text-decoration:underline">{other_label}</a></div>')
    s, n = BAR_OLD.subn(bar, s)
    if n == 0:  # baslinjen utan banderoll (Electrolux-repot): lägg till den, plus noindex och avstängda formulär
        s = s.replace('<head>', '<head><meta name="robots" content="noindex, nofollow, noarchive">', 1)
        s = re.sub(r'<form([^>]*?)\saction="[^"]*"', r'<form\1', s)
        s = re.sub(r'<form\b', '<form onsubmit="return false"', s)
        s = re.sub(r'<input\b(?! type="button")', '<input disabled', s)
        s = s.replace('</body>', '<div role="note" style="position:fixed;left:0;right:0;bottom:0;z-index:2147483647;background:#111;color:#fff;'
                      'font:14px/1.4 system-ui,sans-serif;padding:8px 16px;text-align:center">' + bar + '</body>', 1)
    s = s.replace('</body>', '<script src="archive.js"></script></body>', 1)
    open(OUT / name, 'w', encoding='utf-8').write(s)
    print('wrote', OUT / name)

build('index.html', 'mobile.html', 'Mobile version')
build('mobile.html', './', 'Desktop version')
