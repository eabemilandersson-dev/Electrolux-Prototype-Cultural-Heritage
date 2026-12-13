#!/usr/bin/env python3
"""Bygger förslaget Archive Skins ur den orörda kopian.

Läser baseline/ew51u1db/{index,mobile}.html och assets/css/, skriver
baseline/ew51u1db/archive-skins/{index,mobile}.html och css/ (varm palett).
Baslinjen ändras aldrig. Kör: python3 tools/proposals/build-archive-skins.py
"""
import re, os, sys, glob, pathlib

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2] / 'baseline/ew51u1db')
OUT = ROOT / 'archive-skins'

# Varm palett ur 1920–30-talsreklamen: papper, bläckbrunt, skogsgrönt, Lux-rött.
PALETTE = {
    '#0a2354': '#2f4a3a',  # primär marinblå -> skogsgrön (knappar, sidfot)
    '#03183f': '#2b211b',  # text -> bläckbrun
    '#3d5275': '#6b5547', '#233a64': '#3f4f42', '#2e58ba': '#9a4a2a',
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
<p class="ax-picker__label" id="ax-picker-label">Välj utförande: <b id="ax-picked">Archive Skin · Luxmetoden 1926</b> <span class="ax-tag">Nyhet</span></p>
<div class="ax-picker__row">
<button type="button" class="ax-swatch" role="radio" aria-checked="false" data-v="original" aria-label="Original, Light Denim Blue"><span style="background:#5d7487"></span></button>
<button type="button" class="ax-swatch" role="radio" aria-checked="true" data-v="lux" aria-label="Archive Skin Luxmetoden 1926"><span style="background-image:url(img/skin-luxmetoden.jpg)"></span></button>
<button type="button" class="ax-swatch" role="radio" aria-checked="false" data-v="mobile" aria-label="Archive Skin Vacuum Mobile"><span style="background-image:url(img/skin-vacuum-mobile.jpg)"></span></button>
<button type="button" class="ax-swatch" role="radio" aria-checked="false" data-v="creaz" aria-label="Archive Skin Le ultime creazioni"><span style="background-image:url(img/skin-le-ultime-creazioni.jpg)"></span></button>
</div>
<p class="ax-picker__note">Samma golvtvätt i alla utföranden. Archive Skin +299 SEK, avtagbar. <a href="#archive-skins">Läs om arkivet</a></p>
</div>'''

SECTIONS = '''
<section class="ax-section" id="archive-skins" aria-labelledby="ax-h-hero"><div class="ax-wrap ax-hero">
<img src="img/poster-archive-skins.jpg" alt="Affisch: Electrolux Archive Skins. En golvtvätt klädd i 1926 års Luxmetoden-affisch, med Electrolux fabrik i bakgrunden." width="884" height="1779" loading="lazy">
<div><span class="ax-tag">Archive Skins</span>
<h2 class="ax-h2" id="ax-h-hero">Modern teknik inuti. Över 100 år av design utanpå.</h2>
<p class="ax-lead">Electrolux har gjort dammsugare sedan LUX 1 kom 1912, sju år innan företaget grundades. Med Archive Skins får 500 Wet Golvtvätt en avtagbar dekor ur vårt eget arkiv: affischer och broschyrer från 1920- och 30-talen. Samma golvtvätt och samma garanti, men en som inte ser ut som alla andra.</p>
<ul class="ax-list">
<li>Välj dekor när du köper, eller köp ett skin till den Electrolux du redan har.</li>
<li>Avtagbar och utbytbar. Byt motiv när du vill, utan att röra tekniken.</li>
<li>Originalutförandet i Light Denim Blue finns kvar.</li>
</ul>
<div class="ax-btns"><a class="ax-btn" href="#gallery">Välj din dekor</a><a class="ax-btn ax-btn--ghost" href="#skins-shop">Skins till befintliga modeller</a></div>
</div></div></section>

<section class="ax-section ax-section--paper" id="arkivet" aria-labelledby="ax-h-arkiv"><div class="ax-wrap">
<span class="ax-tag">Ur arkivet</span>
<h2 class="ax-h2" id="ax-h-arkiv">Motiven bakom dekorerna</h2>
<p class="ax-lead">Varje Archive Skin bygger på en riktig reklam ur Electrolux historia. Dekoren är ett sätt att visa att tekniken du köper i dag har en lång rad föregångare.</p>
<div class="ax-cards">
<article class="ax-card"><div class="ax-card__img"><img src="img/ad-luxmetoden-1926.jpg" alt="Broschyr från 1926: en kvinna seglar på en Lux-dammsugare över jordklotet. Text: Luxmetoden användes över hela jorden." loading="lazy"></div>
<div class="ax-card__body"><span class="ax-card__year">Sverige · 1926</span><h3>Luxmetoden användes över hela jorden</h3><p>Lux-dammsugaren som en farkost som seglar över världen. Redan då sålde Electrolux städning som något modernt och fritt.</p></div></article>
<article class="ax-card"><div class="ax-card__img"><img src="img/ad-vacuum-mobile.jpg" alt="Vykort: The Electrolux Vacuum Mobile, en bil formad som en dammsugare. Text: Nothing sucks like Electrolux." loading="lazy"></div>
<div class="ax-card__body"><span class="ax-card__year">Arkivet</span><h3>The Electrolux Vacuum Mobile</h3><p>En bil byggd som en dammsugare och en slogan som blivit klassisk: <i>Nothing sucks like Electrolux</i>.</p></div></article>
<article class="ax-card"><div class="ax-card__img"><img src="img/ad-le-ultime-creazioni.jpg" alt="Italiensk broschyr: Le sue ultime creazioni, med kylskåp, dammsugaren Rivelazione och en golvpolerare." loading="lazy"></div>
<div class="ax-card__body"><span class="ax-card__year">Italien · arkivet</span><h3>Le sue ultime creazioni</h3><p>Dammsugaren ”Rivelazione”, kallad ”non plus ultra”, i en italiensk broschyr bredvid kylskåp och golvpolerare.</p></div></article>
</div>
<div class="ax-timeline" aria-label="Tidslinje">
<div><b>1912</b>LUX 1, den första dammsugaren</div>
<div><b>1919</b>Electrolux grundas</div>
<div><b>1926</b>Luxmetoden ”över hela jorden”</div>
<div><b>2001</b>Trilobite, den första robotdammsugaren</div>
<div><b>2004</b>Ergorapido, den första skaftdammsugaren</div>
<div class="ax-future"><b>2027</b>Archive Skins</div>
</div>
</div></section>

<section class="ax-section" id="skins-shop" aria-labelledby="ax-h-shop"><div class="ax-wrap">
<span class="ax-tag">Skins separat</span>
<h2 class="ax-h2" id="ax-h-shop">Ge din nuvarande Electrolux en ny historia</h2>
<p class="ax-lead">Du behöver inte köpa en ny dammsugare. Skinsen säljs också separat i stora, avtagbara ark som passar våra skaftdammsugare.</p>
<div class="ax-shop">
<div class="ax-product"><div class="ax-product__img"><img src="img/skin-luxmetoden.jpg" alt="Skin-ark med motivet Luxmetoden 1926" loading="lazy"></div><h3>Archive Skin · Luxmetoden 1926</h3><p class="ax-product__fit">Passar 500-, 700- och 900-serien</p><div class="ax-product__price">349 SEK</div><a class="ax-btn" href="#" data-ax-buy>Lägg i varukorg</a><div class="ax-toast" aria-live="polite"></div></div>
<div class="ax-product"><div class="ax-product__img"><img src="img/skin-vacuum-mobile.jpg" alt="Skin-ark med motivet Vacuum Mobile" loading="lazy"></div><h3>Archive Skin · Vacuum Mobile</h3><p class="ax-product__fit">Passar 500-, 700- och 900-serien</p><div class="ax-product__price">349 SEK</div><a class="ax-btn" href="#" data-ax-buy>Lägg i varukorg</a><div class="ax-toast" aria-live="polite"></div></div>
<div class="ax-product"><div class="ax-product__img"><img src="img/skin-le-ultime-creazioni.jpg" alt="Skin-ark med motivet Le ultime creazioni" loading="lazy"></div><h3>Archive Skin · Le ultime creazioni</h3><p class="ax-product__fit">Passar 500-, 700- och 900-serien</p><div class="ax-product__price">349 SEK</div><a class="ax-btn" href="#" data-ax-buy>Lägg i varukorg</a><div class="ax-toast" aria-live="polite"></div></div>
</div>
<p class="ax-retail">Finns också hos utvalda återförsäljare i butik.</p>
</div></section>

<section class="ax-section ax-section--green" id="kampanj" aria-labelledby="ax-h-kampanj"><div class="ax-wrap ax-campaign">
<div><span class="ax-tag" style="color:#f0c9a8">Kampanj</span>
<h2 class="ax-h2" id="ax-h-kampanj">Vilken del av arkivet är din?</h2>
<p class="ax-quote">”Nothing sucks like Electrolux.”</p>
<p class="ax-lead">I kampanjen får varje modell en egen affisch i arkivets stil, och du kan skapa din egen ur valfritt motiv. Dela din med #MittElectroluxArkiv.</p>
<div class="ax-btns" style="margin-top:22px"><a class="ax-btn" href="#skins-shop">Hitta ditt motiv</a></div>
</div>
<div class="ax-campaign__imgs"><img src="img/poster-archive-skins.jpg" alt="Kampanjaffisch Archive Skins" loading="lazy"><img src="img/ad-luxmetoden-1926.jpg" alt="Originalbroschyren Luxmetoden 1926" loading="lazy"></div>
</div></section>
'''

NOTES = '''
<section class="ax-section ax-section--paper" id="om-forslaget"><div class="ax-wrap"><div class="ax-notes">
<span class="ax-tag">Anteckning till prototypen</span>
<h2>Vad som ändrats jämfört med dagens sida</h2>
<ol>
<li><b>Varmare palett</b> hämtad ur 1920–30-talsreklamen: papperston, bläckbrunt, skogsgrönt och Lux-rött i stället för marinblått och vitt.</li>
<li><b>Archive Skins vid köp:</b> utförandeväljaren under produktnamnet. Originalutförandet finns kvar.</li>
<li><b>Skins separat</b> till befintliga modeller, på webben och hos återförsäljare.</li>
<li><b>Arv före specifikationer:</b> arkivet och berättelsen kommer före paketerbjudande och tekniska data.</li>
<li><b>Kampanjen</b> (AI-genererade affischer i arkivets stil) får en egen plats på produktsidan.</li>
</ol>
<p>Syftet är en tydligare identitet på produktnivå, byggd på Electrolux historia inom dammsugare. Bilderna med skin är konceptbilder, och priser, passform och kampanjnamn är antaganden i prototypen. <a href="../">Jämför med den oförändrade sidan</a>.</p>
</div></div></section>
'''

BAR_OLD = re.compile(r'Student prototype for a university report\..*?</a></div>', re.S)

def build(name, other, other_label):
    s = open(ROOT / name, encoding='utf-8').read()
    s = s.replace('href="assets/css/', 'href="css/')
    s = s.replace('"assets/', '"../assets/').replace('(assets/', '(../assets/').replace(' assets/', ' ../assets/').replace('&quot;assets/', '&quot;../assets/')
    s = warm(s)
    s = s.replace('</head>', '<link rel="stylesheet" href="archive.css"></head>', 1)
    s = s.replace('<span class="_promo-banner__body_ry77o_75">Släpp loss kreativiteten!</span>',
                  '<span class="_promo-banner__body_ry77o_75">Nyhet: Archive Skins</span>', 1)
    s = s.replace('href="https://www.electrolux.se/promotions/" target="_self" rel="noreferrer" data-gtm-id="activity_top-header_promo-banner_link"',
                  'href="#archive-skins" data-gtm-id="activity_top-header_promo-banner_link"', 1)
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
