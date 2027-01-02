#!/usr/bin/env python3
"""Builds agriculture.gujaratbio.com (later www.gujaratbio.com): plain HTML, no dependencies.
Edit the content_*.py files, then run: python3 build.py
Photos/videos: put files with the exact names listed in MEDIA_LIST.csv into assets/media/ and rebuild."""
import os, json, html as H, re, csv, subprocess, hashlib
from seo_overrides import SEO
from content_deepen import DEEP
from content_calc import CALC, CALC_JS  # calculators + answer sections for pages at positions 6 to 11 (Dec 2026)
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
import datetime; TODAY = datetime.date.today().isoformat()
LAUNCH = os.environ.get("TRIAL") != "1"        # live build for www.gujaratbio.com (TRIAL=1 python3 build.py for a noindex test build)
SITE = "https://www.gujaratbio.com" if LAUNCH else "https://agriculture.gujaratbio.com"
TRIAL = not LAUNCH                             # trial: every page is noindex and a trial notice shows
OLD_SITE = "https://en.gujaratbio.com"
def _cr(t, n=48):
    t = t.strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:-") + "..."
B2B = "https://b2b.gujaratbio.com"
GTM_ID = "GTM-5JDXGL2S"
META_PIXEL = "262993145477487"  # Gujarat Bio's Pixel Current Working (loaded here; the GTM base tag skips when fbq exists)
CLARITY_ID = "ny9u8r542a"  # Microsoft Clarity project "Gujarat Bio Main Site"
WA = "919978791167"; PHONE = "+91 99787 91167"; TEL = "+919978791167"; MAIL = "sales@gujaratbio.com"
NAME = "Gujarat Bio Organics Pvt. Ltd."; SHORT = "Gujarat Bio Organics"
CIN = "U24123GJ2009PTC058701"
FACTORY = "Plot No. 321, GIDC 2, Ghanghali Road, Shihor, Bhavnagar, Gujarat 364240"
REGOFF = "First Floor, 110 Shoppers Plaza, Parimal Chowk, Waghawadi Road, Bhavnagar, Gujarat 364001"
SOCIAL = ["https://www.facebook.com/gujaratbio", "https://www.youtube.com/@Gujaratbio"]
OWNER_LINE = f"This website is owned and maintained by {NAME.replace('Pvt. Ltd.', 'Private Limited')} (CIN {CIN}), Bhavnagar, Gujarat, India."
RESULTS = "Results differ from farm to farm with soil, weather, crop and management. Farmer experiences on this site are their own reports, not a promise of results."

for _f in ("content_products.py", "content_crops.py", "content_crops2.py", "content_knowledge.py", "content_series.py", "content_pages.py", "content_micro_a.py", "content_micro_b.py", "content_micro_general.py", "content_season.py", "content_dap.py", "content_mango.py", "content_impact.py", "content_topics.py"):
    exec(open(os.path.join(ROOT, _f), encoding="utf-8").read())
SERIES = ["gravitropism-and-root-growth", "auxin-master-regulator-of-growth", "seaweed-extracts-and-plant-physiology", "humic-acid-and-root-zone-development",
          "protein-hydrolysates-and-nutrient-use-efficiency", "biostimulants-for-salinity-and-drought-stress"]
GUIDES = GUIDES + SERIES_GUIDES
_GB = {g["slug"]: g for g in GUIDES}
_GB["gravitropism-and-root-growth"]["refs"] = ["Morita MT (2010). Directional gravity sensing in gravitropism. Annual Review of Plant Biology 61:705-720.",
    "Vanneste S, Friml J (2009). Auxin: a trigger for change in plant development. Cell 136:1005-1016.",
    "du Jardin P (2015). Plant biostimulants: definition, concept, main categories and regulation. Scientia Horticulturae 196:3-14."]
GUIDES = [_GB[x] for x in SERIES] + SEASON_GUIDES + [g for g in GUIDES if g["slug"] not in SERIES]
SERIES_NAME = "Plant Science Series"
for _x in SERIES: _GB[_x]["date"] = "2026-10-30"

ARTICLES = json.load(open(os.path.join(ROOT, "content_articles.json"), encoding="utf-8"))
CROP_KW = {"apple": ["apple", "root rot"], "potato": ["potato"], "banana": ["banana"], "sugarcane": ["sugarcane", "गन्न"], "cotton": ["cotton", "कपास"],
           "mango": ["mango"], "citrus": ["citrus", "lemon"], "onion": ["onion"], "coconut": ["coconut"], "paddy": ["paddy", "rice "]}
def art_crop(a):
    t = (a["h1"] + " " + a.get("old", "")).lower()
    return next((c for c, ks in CROP_KW.items() if any(k in t for k in ks)), "")
for _a in ARTICLES: _a["crop"] = _a.get("crop") or art_crop(_a)
CAT_PAGE = {"soil": ("/knowledge/soil-health", "Soil health"), "compost": ("/guides/compost-and-humic-acid", "Compost and humic acid"),
            "organic": ("/knowledge/sustainability", "Sustainable farming and the 5 Rs"), "crops": ("/crops", "Crop guides"),
            "biostimulants": ("/plant-science-series", "Plant Science Series"), "horticulture": ("/crops", "Crop guides"), "problems": ("/crop-problems", "Crop problems")}

def esc(s): return H.escape(str(s), quote=True)
def wa(msg): return f"https://wa.me/{WA}?text={quote(msg)}"
def cap(s): return s[0].upper() + s[1:]
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.7-.3-1.5-.7-2.2-1.5-.6-.5-1-1.2-1.2-1.4-.1-.2 0-.4.1-.5l.4-.4.3-.5v-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
TEL_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
def btn_wa(msg, label="WhatsApp us"): return f'<a class="btn btn-wa" href="{wa(msg)}" data-ev="click_whatsapp">{WA_SVG}{esc(label)}</a>'
def btn_call(label="Call us"): return f'<a class="btn btn-line" href="tel:{TEL}" data-ev="click_phone">{TEL_SVG}{esc(label)}</a>'
def btn_enq(label="Send enquiry", q=""): return f'<a class="btn btn-leaf" href="/enquiry{q}" data-ev="begin_quote">{esc(label)}</a>'

# ---------------------------------------------------------------- media slots
MEDIA = []  # (file, kind, description, page)
_CUR = {"page": "/"}
# Slots filled by one shared file (field videos from ganna.in), with the poster image shown before play
# 27 Dec 2026: sugarcane-farmer-field.mp4 is no longer shown: at about 37-45 s the farmer holds a bag with the old Plantonics branding.
ALIAS = {"crop-sugarcane-field-visit.mp4": "sugarcane-field-walk.mp4",
         "immunity-sugarcane-special-farmer-story.mp4": "sugarcane-field-walk.mp4", "story-sugarcane-2.mp4": "sugarcane-field-walk.mp4"}
POSTER = {"sugarcane-farmer-field.mp4": "gallery/farmer-field-poster.webp", "sugarcane-field-walk.mp4": "gallery/field-walk-poster.webp"}
SHOW_SLOTS = os.environ.get("SHOW_SLOTS") == "1"
def media(fname, desc, kind="img", cls=""):
    """A named photo/video slot. If assets/media/<fname> exists it is shown; otherwise a labelled placeholder."""
    MEDIA.append((fname, kind, desc, _CUR["page"]))
    real = ALIAS.get(fname, fname)
    path = os.path.join(ROOT, "assets", "media", real)
    if os.path.exists(path):
        if kind == "video":
            pst = f' poster="/assets/media/{POSTER[real]}"' if real in POSTER else ""
            return f'<div class="media {cls}"><video controls preload="none" playsinline{pst} src="/assets/media/{real}" aria-label="{esc(desc)}"></video></div>'
        from PIL import Image as _I
        _w, _h = _I.open(path).size
        return f'<div class="media {cls}"><img src="/assets/media/{fname}" alt="{esc(desc)}" loading="lazy" decoding="async" width="{_w}" height="{_h}"></div>'
    if not SHOW_SLOTS: return ""   # no empty photo boxes on the live site; the missing list is written to media-needed.csv
    label = "Video coming soon" if kind == "video" else "Photo coming soon"
    return f'<div class="slot {"video " if kind == "video" else ""}{cls}" role="img" aria-label="{esc(label + ": " + desc)}"><span>{label}</span><span class="fn">{esc(fname)}</span><span class="ds">{esc(desc)}</span></div>'

SITES = [("https://www.gujaratbio.com/", "www.gujaratbio.com", "Main company website: Immunity products, crop guides and farmer knowledge."),
         ("https://b2b.gujaratbio.com/", "b2b.gujaratbio.com", "Business buyers: bulk supply, private label, OEM and export of biostimulants and biofertilizers."),
         ("https://ganna.in/", "ganna.in", "Sugarcane growers, in Gujarati: Immunity Sugarcane Program, dose schedule and farmer results."),
         ("https://mangofarming.in/", "mangofarming.in", "Mango growers, in Gujarati, Hindi and English: free orchard check, month-by-month mango calendar and farmer stories.")]
GANNA = "https://ganna.in"
def ganna_box():
    u = "?utm_source=gujaratbio_farmer_site&amp;utm_medium=referral&amp;utm_campaign=sugarcane"
    return sec(f'''<div class="grid two"><div class="prose"><span class="lbadge">Gujarati website</span><h3>Sugarcane grower? Visit ganna.in</h3><p>ganna.in is our sugarcane website in Gujarati: the stage-wise Immunity Sugarcane Program, a vigha and acre dose schedule, the sugarcane knowledge centre, and results from growers in Surat and Navsari.</p>
<div class="btns"><a class="btn btn-leaf" href="{GANNA}/sugarcane-program/{u}" rel="noopener">Sugarcane Program</a><a class="btn btn-line" href="{GANNA}/sugarcane-dosage-schedule/{u}" rel="noopener">Dose schedule</a><a class="btn btn-line" href="{GANNA}/farmer-results/{u}" rel="noopener">Farmer results</a></div></div>
<div>{media("ganna-in-farmers-gallery.webp", "Farmers with Immunity products in a sugarcane field (from ganna.in)")}</div></div>''', tint=True)
MANGO = "https://mangofarming.in"
def mango_box():
    u = "?utm_source=gujaratbio_farmer_site&amp;utm_medium=referral&amp;utm_campaign=mango"
    return sec(f'''<div class="prose"><h3>Mango grower? Try the free orchard check</h3><p>mangofarming.in is our mango website in Gujarati, Hindi and English. Answer a few questions about your trees and get a per-tree plan for this month, plus a month-by-month mango calendar and stories from mango growers.</p>
<div class="btns"><a class="btn btn-leaf" href="{MANGO}/check/{u}" data-mf="1" rel="noopener">Free orchard check</a><a class="btn btn-line" href="{MANGO}/calendar/{u}" rel="noopener">Mango calendar</a></div></div>''', tint=True)
# Mango guides: free orchard check card (links to mangofarming.in/check, problem pre-selected, tracked)
_MCTA = {"/guides/mango-farming-in-india": None, "/guides/mango-diseases-and-pests": "pest", "/guides/mango-powdery-mildew": "pest",
         "/guides/mango-flowering-care": "flowering", "/guides/mango-uneven-flowering": "flowering", "/crop-problems/mango-fruit-drop": "drop", "/crop-problems/mango-alternate-bearing": "alternate"}
def mango_cta(path, pos):
    pr = _MCTA[path]; slug = path.rsplit("/", 1)[1]
    u = f"?lang=en{'&amp;p=' + pr if pr else ''}&amp;utm_source=gujaratbio_www&amp;utm_medium=guide&amp;utm_campaign=mango_guide&amp;utm_content={slug}_{pos}"
    k = f"?utm_source=gujaratbio_www&amp;utm_medium=guide&amp;utm_campaign=mango_guide&amp;utm_content={slug}_kit"
    if pos == "top":
        return f'''<div class="hook"><p class="hook-k">Free mango orchard check</p><p>Tell us your tree age and what you see in the orchard. Two minutes, no cost, and you get a plan for this month.</p><div class="btns"><a class="btn btn-leaf" href="{MANGO}/check/{u}" rel="noopener">Start the free check</a></div></div>'''
    return f'''<h2>Get a plan for your own orchard</h2><p>Every orchard is different. The free check at <a href="{MANGO}/check/{u}" rel="noopener">mangofarming.in</a> asks about your tree age, variety and what you see, then gives a plan for this month. It is also available in Gujarati and Hindi. If you want product support for the flowering and fruit set stage, see <a href="/products/immunity-mango-special">Immunity Mango Special</a> or the <a href="{MANGO}/mango-kit/{k}" rel="noopener">Immunity Mango Kit</a>, always used as per the label.</p><p>For the soil fertilizer dose by tree age from NHB, TNAU and KAU, with a calculator for your orchard, see the <a href="{MANGO}/en/mango-fertilizer/" rel="noopener">mango fertilizer schedule by tree age</a>.</p><div class="btns"><a class="btn btn-leaf" href="{MANGO}/check/{u}" rel="noopener">Start the free check</a><a class="btn btn-line" href="https://wa.me/919978791167">Ask on WhatsApp</a></div>'''
# ---- Mango conversion blocks (24 Dec 2026). Dose, price ladder and payment terms confirmed by the owner; do not change without him.
MF_CHECK = MANGO + "/check/?lang=en&amp;utm_source=gujaratbio_www&amp;utm_medium={m}&amp;utm_campaign=mango&amp;utm_content={c}"
CAL_EXPERT = "https://cal.com/gujaratbio/mango-expert-call"
MANGO_PAGES = ("/crops/mango", "/products/immunity-mango-special")
def m_wa(key, label, cls="btn btn-wa"):
    # data-wak: the message is chosen in the page language at click time (JS), with the page and campaign reference
    return f'<a class="{cls}" href="{wa(MWA[key])}" data-ev="click_whatsapp" data-wak="{key}">{WA_SVG}{esc(label)}</a>'
MWA = {"photo": "Namaste, I am sending a photo of my mango orchard. Crop: mango. Please guide me.",
       "order": "Namaste, I want Immunity Mango Special + Immunity Gold for my mango orchard. Trees: / Pack: / Village:",
       "expert": "Namaste, I have a large mango orchard and would like a time to speak with your mango expert. Trees: / Village:"}
def mango_hero(path, kind):
    med = "crop_page" if kind == "crop" else "product_page"
    if kind == "crop":
        cr = [("Crops", "/crops"), ("Mango", None)]; kick = "Mango farming guide"
        side = media("crop-mango-hero.webp", "Mango orchard in Gujarat with healthy trees and fruit")
    else:
        cr = [("Products", "/products"), ("Mango Special", None)]; kick = "Immunity Mango Special, used with Immunity Gold"
        side = '<div class="pairpics">' + pimg(PBY["immunity-mango-special"]) + pimg(PBY["immunity-gold"]) + "</div>"
    crumbs = '<div class="crumbs"><a href="/">Home</a>' + "".join(f' / <a href="{u}">{esc(n)}</a>' if u else f' / {esc(n)}' for n, u in cr) + "</div>"
    return (f'<section class="hero mhero"><div class="wrap"><div class="hero-grid"><div>{crumbs}<p class="kick">{esc(kick)}</p>'
            f'<h1>Few flowers? Fruit dropping? Understand the cause first, then decide the treatment.</h1>'
            f'<p class="lead">Mango farming is not like general farming. The right nutrition at the right stage decides the crop. Answer 5 short questions and see what may be happening in your orchard.</p>'
            f'<div class="btns mcta"><a class="btn btn-sun" href="{MF_CHECK.format(m=med, c="hero")}" data-ev="mango_check_click" data-mf="1" rel="noopener">Free orchard check — 2 minutes</a>{m_wa("photo", "Send orchard photo on WhatsApp")}</div>'
            f'<p class="trust">Gujarat Bio Organics, Bhavnagar &middot; working with farmers since 2006</p></div><div class="mside">{side}</div></div></div></section>')
def mango_proof():
    return ('<section class="sec mproof"><div class="wrap"><div class="proofcard">'
            '<video controls preload="none" playsinline poster="/assets/media/mango/divyesh-poster.webp" src="/assets/media/mango/divyesh.mp4" aria-label="Divyeshbhai, Valsad, walks through his fruiting mango orchard"></video>'
            '<div><p class="kick">In the farmer\'s own words</p><h3>Divyeshbhai, Valsad</h3><p>A walk through his fruiting mango orchard, in his own words.</p>'
            '<p class="note">The farmer\'s own experience. Results differ with soil, weather and care.</p></div></div></div></section>')
def mango_stakes():
    return sec('<div class="grid two"><div><h3>When the cause is not found</h3><ul class="ticks"><li>Flowers and young fruit can drop, and that season\'s crop is smaller.</li><li>Trees can slip into a good year, poor year cycle.</li><li>Money goes on sprays and fertilizer that the tree cannot use.</li></ul></div>'
               '<div><h3>When nutrition is managed well</h3><ul class="ticks"><li>The tree has the reserves to carry flowers and fruit through the season.</li><li>Many growers tell us they see better fruit size and quality at harvest.</li><li>A mango tree is an asset for decades, and healthy trees keep giving year after year.</li></ul></div></div>'
               '<p class="note">Many farmers never get this information, because mango farming is not like general farming. No result is guaranteed: it depends on soil, weather and care.</p>',
               "Why the cause matters this season", tint=True)
def mango_pair(kind):
    med = "crop_page" if kind == "crop" else "product_page"
    ms, gd = PBY["immunity-mango-special"], PBY["immunity-gold"]
    dose = ('<table class="packs ptab"><tbody>'
            '<tr><td>Flowering trees, or trees brought into flower</td><td><b>40 ml Mango Special + 40 ml Gold per 15 litre pump</b></td></tr>'
            '<tr><td>No flowers yet, young trees, at fruit set</td><td><b>50 ml + 50 ml per 15 litre pump</b></td></tr>'
            '<tr><td>Large tanks</td><td><b>250 ml of each in 200 litres, 500 ml in 500 litres, 1,000 ml in 1,000 litres</b></td></tr></tbody></table>')
    price = ('<table class="packs ptab"><tbody>'
             '<tr><td>500 ml + 500 ml</td><td><b>Rs 1,400 + courier</b></td></tr>'
             '<tr class="best"><td>1 litre + 1 litre</td><td><b>Rs 1,860, free delivery</b></td></tr>'
             '<tr><td>5 litre + 5 litre</td><td><b>Rs 8,150, free delivery</b></td></tr></tbody></table>')
    return sec(f'<div class="pairgrid"><div class="pp"><div class="pshot">{pimg(ms)}</div><h3>Immunity Mango Special</h3><p>{esc(ms["line"])}</p></div>'
               f'<div class="pp"><div class="pshot">{pimg(gd)}</div><h3>Immunity Gold</h3><p>{esc(gd["line"])} For mango it goes in the same pump as Mango Special.</p></div></div>'
               f'<h3>Dose, each product in the same pump</h3>{dose}'
               '<p class="note">Three spray rounds are regular. For an extraordinary crop, a fourth round may be suggested for better fruit size and quality. For young mango trees, repeat every 15 to 25 days. For trees under 1 year, ask our mango expert before you buy.</p>'
               '<p class="warn">Do not spray chlorpyrifos or cypermethrin during active flowering.</p>'
               '<p>Immunity Mango Special and Immunity Gold are gentle and safe on mango leaves, flowers and fruit.</p>'
               f'<h3>Pair prices</h3>{price}'
               '<p><b>Better value: the 1 litre pair costs only Rs 460 more than the 500 ml pair, for double the quantity, and delivery is free.</b></p>'
               '<p class="note">Payment: advance by UPI or QR, send the screenshot, then we dispatch. There is no COD, because the scheme price is for advance UPI payment. COD charges go to the courier company and benefit neither the farmer nor us.</p>'
               '<p class="note">For soil and roots, our team sometimes also suggests Immunity Granules (applied in a ring around the tree) and Immunity NPK Biofertilizer (in drenching water). With the pair, these four make the Immunity Mango Kit.</p>'
               f'<div class="btns"><a class="btn btn-sun" href="{MF_CHECK.format(m=med, c="pair")}" data-ev="mango_check_click" data-mf="1" rel="noopener">Free orchard check — 2 minutes</a>{m_wa("order", "Order on WhatsApp")}</div>'
               f'<p class="note">{RESULTS}</p>',
               "Immunity Mango Special + Immunity Gold: the mango pair", id="pair")
def mango_expert():
    return sec(f'<div class="prose"><p>Expert time is limited and the season is running. Write to us on WhatsApp first, or pick a time that suits you.</p></div><div class="btns">{m_wa("expert", "Ask for a time on WhatsApp")}<a class="btn btn-line" href="{CAL_EXPERT}" data-ev="expert_booking_click" rel="noopener">Pick a time online</a></div>',
               "Large orchard? Talk to our mango expert")
MANGO_FAQ = [("How much Immunity Mango Special and Gold do I mix?", "In a 15 litre pump: 40 ml of each when trees are flowering, and 50 ml of each when there are no flowers yet, for young trees and at fruit set. In large tanks: 250 ml of each in 200 litres, 500 ml in 500 litres and 1,000 ml in 1,000 litres."),
             ("How many spray rounds?", "Three spray rounds are regular. For an extraordinary crop a fourth round may be suggested for better fruit size and quality. For young trees, repeat every 15 to 25 days."),
             ("Can I spray during flowering?", "Immunity Mango Special and Immunity Gold are gentle on mango flowers. Do not spray chlorpyrifos or cypermethrin during active flowering. Ask us on WhatsApp before mixing with any other spray."),
             ("Which pack should I choose?", "The free orchard check works out the quantity for your pumps and rounds. The 1 litre pair costs only Rs 460 more than the 500 ml pair, for double the quantity, and delivery is free."),
             ("How do I pay, and is there COD?", "Pay in advance by UPI or QR and send the screenshot; we then dispatch. There is no COD, because the scheme price is for advance UPI payment."),
             ("My trees are under 1 year old. What should I use?", "For trees under 1 year we do not suggest a quantity or price automatically. Send a photo on WhatsApp and our mango expert will advise.")]

exec(open(os.path.join(ROOT, "content_sugarcane.py"), encoding="utf-8").read())  # sugarcane funnel blocks (27 Dec 2026)
exec(open(os.path.join(ROOT, "content_phase1.py"), encoding="utf-8").read())  # Phase 1 upgrade: trust bar, quick form, district check (31 Dec 2026)
exec(open(os.path.join(ROOT, "content_product_deep.py"), encoding="utf-8").read())  # thin product pages rebuilt in the mango pattern (29 Dec 2026)

GAL_F = [(f"field-{i:02d}", "Field visit with sugarcane growers") for i in range(1, 17)] + [
    ("field-17", "Groundnut plants pulled from the field, with pods on the roots"),
    ("field-18", "Freshly dug red potatoes in a grower's hands, in the field"),
    ("field-19", "Potato plant dug up with its tubers and roots"),
    ("field-20", "Freshly dug potatoes laid on the soil beside the plant"),
    ("field-21", "Gafar Laiya with growers in a potato field, holding up potato plants"),
    ("field-22", "Young mango fruits on a branch in an orchard"),
    ("field-23", "Mango tree carrying many fruits in an orchard"),
    ("field-24", "Large green mangoes hanging on the tree"),
    ("field-25", "Gafar Laiya with a farmer during a field visit"),
    ("field-26", "Freshly dug turmeric plant with its rhizomes")]
GAL_E = [(f"expo-{i:02d}", "Farmers at the Immunity stall at a farmer fair") for i in range(1, 15)]
def gallery(items):
    return '<div class="gal">' + "".join(f'<a href="/assets/media/gallery/{n}.webp"><img src="/assets/media/gallery/{n}-t.webp" alt="{esc(d)}" loading="lazy" width="480" height="360"></a>' for n, d in items) + "</div>"

def pimg(p, w=None):
    f = os.path.join(ROOT, "assets", "img", "products", p["slug"] + ".webp")
    if os.path.exists(f):
        src = f"/assets/img/products/{'thumb/' if w == 'thumb' else ''}{p['slug']}.webp"
        from PIL import Image as _I
        iw, ih = _I.open(os.path.join(ROOT, src.lstrip("/"))).size
        return f'<img src="{src}" alt="{esc(p["name"])} bottle" loading="lazy" decoding="async" width="{iw}" height="{ih}">'
    MEDIA.append((p["slug"] + ".webp", "img", f"Product photo of {p['name']} pack on white background (save in assets/img/products/)", _CUR["page"]))
    return f'<span class="noimg">{esc(p["slug"])}.webp</span>'

# ---------------------------------------------------------------- navigation
CRP = sorted(CROPS, key=lambda c: c["name"])
NAV = [("/", "Home", None),
       ("/crops", "Crops", [(f"/crops/{c['slug']}", c["name"]) for c in CRP]),
       ("/products", "Products", [(f"/products#{g}", t) for g, t, _ in GROUPS]),
       ("/farmer-stories", "Farmer Stories", None),
       ("/knowledge", "Knowledge", [("/micronutrients", "Micronutrients"), ("/crop-problems", "Crop problems"), ("/knowledge/soil-health", "Soil health"), ("/knowledge/soil-fertility", "Soil fertility"),
                                    ("/knowledge/sustainability", "Sustainability and the 5 Rs"), ("/guides", "Farming guides"), ("/articles", "Articles"), ("/knowledge/potato-fertilizer-schedule", "Potato fertilizer schedule"), ("/tools/fertilizer-dose-calculator", "Fertilizer dose calculator")]),
       ("/about", "About", [("/about", "About us"), ("/our-story", "Our story: since 2006"), ("/our-impact", "Our impact"), ("/quality", "Quality and approvals"), ("/factory-and-rd", "Factory and R&D"), ("/organic-fertilizer-manufacturer-gujarat", "Manufacturer in Gujarat")]),
       ("/dealers", "Dealers & Bulk", [("/dealers", "Become a dealer"), ("/bulk-buyers", "Bulk buyers"), ("/oem-private-label", "Need OEM or private label?"), ("/where-to-buy", "Where to buy")])]

def header(path):
    items = []
    for h, t, sub in NAV:
        cur = ' aria-current="page"' if (path == h or (h != "/" and path.startswith(h))) else ""
        s = ""
        if sub:
            s = f'<div class="sub{" wide" if len(sub) > 8 else ""}">' + "\n".join(f'<a href="{u}">{esc(n)}</a>' for u, n in sub) + "</div>"
        items.append(f'<div class="ni"><a href="{h}"{cur}>{t}</a>{s}</div>')
    trial = '<span class="t">Trial version of the new website.</span>' if TRIAL else "<span></span>"
    return f'''<a class="skip" href="#main">Skip to content</a><div class="strip"><div class="wrap" data-nosnippet>{trial}<span><a href="tel:{TEL}">{PHONE}</a></span></div></div>
<header class="top"><div class="wrap" data-nosnippet><a class="brand" href="/"><img src="/assets/img/brand/gbo-logo-96.webp" alt="Gujarat Bio Organics logo" width="46" height="46" fetchpriority="high"><span class="bt"><b>Gujarat Bio Organics</b><span>Working with farmers since 2006</span></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button><nav class="nav" id="nav" aria-label="Main">{"".join(items)}<a class="enq" href="/enquiry" data-ev="begin_quote">Send enquiry</a></nav></div></header>'''

def footer():
    crops = "".join(f'<li><a href="/crops/{c["slug"]}">{c["name"]}</a></li>' for c in CRP[:10])
    return f'''<div class="biz"><div class="wrap"><h2>Bulk buyer, manufacturer or brand?</h2><p>Need bulk supply, OEM or private label? Our business site has grades, specifications and export terms.</p><div data-xl="1"><p>For business buyers: <a href="{B2B}/organic-fertilizer-manufacturer-india">organic fertilizer manufacturer in India</a>, <a href="{B2B}/humic-acid-manufacturer-india">humic acid manufacturer in India</a> and <a href="{B2B}/biostimulants-manufacturer-india">agricultural biostimulant suppliers</a>.</p></div>
<div class="btns"><a class="btn" href="/bulk-buyers">Bulk buyers</a><a class="btn" href="/dealers">Become a dealer</a><a class="btn" href="{B2B}/private-label-oem?utm_source=agriculture.gujaratbio.com&amp;utm_medium=referral&amp;utm_campaign=farmer_site">OEM and private label</a></div></div></div>
<footer class="foot"><div class="wrap" data-nosnippet><div class="cols">
<div><img src="/assets/img/brand/gbo-logo-96.webp" alt="" width="70" height="70" loading="lazy" style="background:#fff;border-radius:12px;padding:4px"><h2>{NAME}</h2><p>Biostimulants, biofertilizers and organic fertilizers, made in Bhavnagar, Gujarat. Working with farmers since 2006.</p>
<p>Factory: {FACTORY}<br>Office: {REGOFF}<br>CIN {CIN}</p><p><a href="tel:{TEL}">{PHONE}</a> &middot; <a href="mailto:{MAIL}">{MAIL}</a></p>
<p><a href="{SOCIAL[0]}" rel="noopener">Facebook</a> &middot; <a href="{SOCIAL[1]}" rel="noopener">YouTube</a></p></div>
<div><h2>Crops</h2><ul>{crops}<li><a href="/crops">All crops</a></li></ul></div>
<div><h2>Immunity</h2><ul>{"".join(f'<li><a href="/products#{g}">{t}</a></li>' for g, t, _ in GROUPS)}<li><a href="/where-to-buy">Where to buy</a></li><li><a href="/enquiry">Send enquiry</a></li></ul></div>
<div><h2>Company</h2><ul><li><a href="/about">About us</a></li><li><a href="/our-story">Our story</a></li><li><a href="/our-impact">Our impact</a></li><li><a href="/quality">Quality and approvals</a></li><li><a href="/farmer-stories">Farmer stories</a></li><li><a href="/knowledge">Knowledge</a></li><li><a href="/micronutrients">Micronutrients</a></li><li><a href="/plant-science-series">Plant science series</a></li><li><a href="/dealers">Dealers</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy-policy">Privacy</a></li><li><a href="/terms">Terms</a></li><li><a href="/shipping-and-returns">Shipping and returns</a></li></ul><h2>Our websites</h2><ul><li><a href="{GANNA}/" rel="noopener">ganna.in: sugarcane (Gujarati)</a></li><li><a href="{MANGO}/" rel="noopener">mangofarming.in: mango (Gujarati, Hindi, English)</a></li><li><a href="{B2B}/">b2b.gujaratbio.com: bulk, OEM, export</a></li><li><a href="/our-websites">All our websites</a></li></ul></div>
</div><p class="note" style="color:#bfb3a5;margin-top:20px">{RESULTS}</p><p class="note" style="color:#bfb3a5">{OWNER_LINE} &copy; 2026 Gujarat Bio Organics Private Limited. All rights reserved. Immunity is a brand of {SHORT}. <a href="/about#this-website">About this website</a> &middot; <a href="/our-websites">Our websites</a></p></div></footer>
<nav class="bar" aria-label="Quick contact"><a class="c" href="tel:{TEL}" data-ev="click_phone">Call</a><a class="w" href="{wa("Hello Gujarat Bio Organics, I need help with my crop.")}" data-ev="click_whatsapp">WhatsApp</a></nav>'''

def tracking():
    js = ("window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
          "(function(){var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}"
          "var eu=/^(Europe\\/|Atlantic\\/(Canary|Madeira|Azores|Faroe|Reykjavik))/.test(tz);var v=eu?'denied':'granted';"
          "gtag('consent','default',{ad_storage:v,ad_user_data:v,ad_personalization:v,analytics_storage:v});"
          "var it='';try{var q=location.search;if(/[?&]internal=1/.test(q))localStorage.setItem('gbo_internal','1');if(/[?&]internal=0/.test(q))localStorage.removeItem('gbo_internal');it=localStorage.getItem('gbo_internal')?'internal':''}catch(e){}"
          "var pt=location.pathname.split('/')[1]||'home';var p={site_section:'farmer_site',page_type:pt};if(it)p.traffic_type=it;dataLayer.push(p);"
          # stable visitor id: sent as Meta external_id from the browser and, via the lead, from the server
          "var vid='',hph='';try{vid=localStorage.getItem('gbo_vid')||'';if(!vid){vid='v.'+Date.now().toString(36)+'.'+Math.random().toString(36).slice(2,10);localStorage.setItem('gbo_vid',vid)}hph=localStorage.getItem('gbo_ph')||''}catch(e){}"
          "function px(){if(window.fbq)return;if(it||v!=='granted'){window.fbq=function(){};return}"
          "!function(f,b,e,u,n,t,s){n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=u;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
          f"var ud={{country:'in'}};if(vid)ud.external_id=vid;if(hph)ud.ph=hph;fbq('init','{META_PIXEL}',ud);var r=Date.now().toString(36)+Math.random().toString(36).slice(2,7);fbq('track','PageView',{{}},{{eventID:'pv.'+r}});setTimeout(function(){{if(window.__capf)__capf('PageView','pv.'+r)}},1200);"
          "var m=location.pathname.match(/^\\/(?:gu\\/|hi\\/)?(crops|products)\\/([a-z0-9-]+)/);if(m){var h=document.querySelector('h1');fbq('track','ViewContent',{content_type:'product',content_category:m[1]==='crops'?'crop':'product',content_ids:[m[2]],content_name:((h&&h.textContent)||m[2]).trim().slice(0,100)},{eventID:'vc.'+r});setTimeout(function(){if(window.__capf)__capf('ViewContent','vc.'+r,'','',{i:m[2],n:((h&&h.textContent)||m[2]).trim().slice(0,100),c:m[1]==='crops'?'crop':'product'})},1200)}}"
          "window.__capf=function(n,id,ch,ph,x){if(it||v!=='granted')return;try{var c=function(k){var m=document.cookie.match('(?:^|; )'+k+'=([^;]*)');return m?decodeURIComponent(m[1]):''};var j=JSON.stringify({event_name:n,event_id:id,channel:ch||'',phone:ph||'',vid:vid,fbp:c('_fbp'),fbc:c('_fbc')||localStorage.getItem('gbo_fbc')||'',path:location.pathname,cid:x&&x.i||'',cn:x&&x.n||'',cc:x&&x.c||''});if(navigator.sendBeacon)navigator.sendBeacon('/api/meta-event',new Blob([j],{type:'application/json'}));else fetch('/api/meta-event',{method:'POST',keepalive:true,headers:{'Content-Type':'application/json'},body:j})}catch(e){}};"
          "function g(){if(window.__gtm)return;window.__gtm=1;px();(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
          "var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f)})"
          f"(window,document,'script','dataLayer','{GTM_ID}');"
          # Microsoft Clarity (heatmaps + session recordings), same delayed loading; skipped for the team and where consent is needed
          f"if(v==='granted'&&!it){{(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src='https://www.clarity.ms/tag/'+i;"
          f"y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)}})(window,document,'clarity','script','{CLARITY_ID}')}}}}"
          "if(document.readyState==='complete')setTimeout(g,1);else addEventListener('load',function(){setTimeout(g,1)});"
          "['pointerdown','keydown','scroll'].forEach(function(e){addEventListener(e,g,{once:true,passive:true})})})();")
    return "<script>" + js + "</script>"

FONT = "https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Mukta:wght@400;600;700&display=swap"
CSS = re.sub(r"\s*([{};:,>])\s*", r"\1", re.sub(r"/\*.*?\*/", "", open(os.path.join(ROOT, "assets", "site.css"), encoding="utf-8").read(), flags=re.S)).replace(";}", "}")
JS = ("document.querySelector('.menu-btn')?.addEventListener('click',function(){var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)});"
      "document.addEventListener('click',function(e){var a=e.target.closest('[data-ev],a[href]');if(a&&!a.dataset.ev){var h=a.getAttribute('href')||'';if(h.indexOf('tel:')==0)a.dataset.ev='click_phone';else if(h.indexOf('mailto:')==0)a.dataset.ev='click_email';else if(h.indexOf('wa.me/')>-1)a.dataset.ev='click_whatsapp';else a=null}if(a){var s=a.closest('section,header,footer,nav');window.dataLayer=window.dataLayer||[];"
      "var ei='ct.'+Date.now().toString(36)+Math.random().toString(36).slice(2,7),cm=/^click_(whatsapp|phone|email)$/.exec(a.dataset.ev);if(cm&&window.__capf)__capf('Contact',ei,cm[1]);dataLayer.push({event:a.dataset.ev,event_id:ei,link_url:a.href||'',link_text:(a.textContent||'').trim().slice(0,80),link_location:s?(s.querySelector('h2')||{}).textContent||s.tagName.toLowerCase():'',page_path:location.pathname})}});"
      "document.querySelectorAll('video').forEach(function(v){v.addEventListener('play',function(){window.dataLayer=window.dataLayer||[];dataLayer.push({event:'video_start',video_provider:'self-hosted',video_title:v.getAttribute('aria-label')||'',video_id:(v.currentSrc||'').split('/').pop()})},{once:true})});"
      "if(document.body.dataset.nf)(window.dataLayer=window.dataLayer||[]).push({event:'page_not_found',page_path:location.pathname});"
      "var SB='https://filbmvtclfcrrvxckema.supabase.co',SK='sb_publishable_qbndsVEhemxGLYZa6P3PyQ_iDNmsmmT';"
      "function st(k,v){try{localStorage.setItem(k,v)}catch(e){}}function ld(k){try{return localStorage.getItem(k)||''}catch(e){return ''}}"
      "(function(){var q=new URLSearchParams(location.search);['utm_source','utm_medium','utm_campaign','utm_content','utm_term','gclid','fbclid'].forEach(function(k){if(q.get(k)&&!ld('gbo_'+k))st('gbo_'+k,q.get(k))});if(q.get('fbclid')){st('gbo_fbc','fb.1.'+Date.now()+'.'+q.get('fbclid'))}"
      "if(!ld('gbo_ref')&&document.referrer&&document.referrer.indexOf(location.host)<0)st('gbo_ref',document.referrer);if(!ld('gbo_landing'))st('gbo_landing',location.href)})();"
      "function save(d){var r={name:d.name,company:d.shop,phone:d.phone,country:d.location?(/india/i.test(d.location)?d.location:d.location+', India'):'',interest:d.product||d.crop,grades:d.crop,qty:d['monthly volume'],form:'Farmer site: '+(d.type||'Enquiry'),channel:'whatsapp',"
      "message:[d.message,d['current brands']?'Current brands: '+d['current brands']:''].filter(Boolean).join(' | '),raw:d,event_id:d.event_id,page:location.href,site:location.host,"
      "utm_source:ld('gbo_utm_source'),utm_medium:ld('gbo_utm_medium'),utm_campaign:ld('gbo_utm_campaign'),utm_content:ld('gbo_utm_content'),utm_term:ld('gbo_utm_term'),"
      "gclid:ld('gbo_gclid'),fbclid:ld('gbo_fbclid'),referrer:ld('gbo_ref'),landing:ld('gbo_landing')};function ck(n){var m=document.cookie.match('(?:^|; )'+n+'=([^;]*)');return m?decodeURIComponent(m[1]):''}var ga=ck('_ga').split('.');r.fbp=ck('_fbp');r.fbc=ck('_fbc')||ld('gbo_fbc');r.ga_client_id=ga.length>=4?ga[2]+'.'+ga[3]:'';try{r.timezone=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){}"
      "function post(x){return fetch(SB+'/rest/v1/leads',{method:'POST',keepalive:true,headers:{apikey:SK,'Content-Type':'application/json',Prefer:'return=minimal'},body:JSON.stringify(x)}).catch(function(){return null})}"
      "return post(r).then(function(x){if(x&&!x.ok&&x.status<500)return post({name:r.name,phone:r.phone,country:r.country,interest:r.interest,form:r.form,channel:r.channel,message:r.message,page:r.page,site:r.site})})}"
      "var F=document.getElementById('enqform');if(F){F.addEventListener('input',function(){(window.dataLayer=window.dataLayer||[]).push({event:'form_start',form_name:'farmer_site_'+((F.type&&F.type.value)||'enquiry').toLowerCase().replace(/[^a-z]+/g,'_')})},{once:true});var q=new URLSearchParams(location.search);['crop','product','type'].forEach(function(k){var v=q.get(k);if(v&&F[k])F[k].value=v});"
      "F.addEventListener('submit',function(e){e.preventDefault();var d={},fd=new FormData(F),m='Hello Gujarat Bio Organics, I am sending an enquiry from your website.';"
      "fd.forEach(function(v,k){if(v){d[k]=v;m+='\\n'+k.charAt(0).toUpperCase()+k.slice(1)+': '+v}});window.dataLayer=window.dataLayer||[];var eid='gbo-'+Date.now()+'-'+Math.random().toString(36).slice(2,8);d.event_id=eid;d.vid=ld('gbo_vid');try{var pd=String(d.phone||'').replace(/\\D/g,'');if(pd.length===10)pd='91'+pd;if(pd.length>=11&&window.crypto&&crypto.subtle)crypto.subtle.digest('SHA-256',new TextEncoder().encode(pd)).then(function(b){st('gbo_ph',Array.from(new Uint8Array(b)).map(function(x){return x.toString(16).padStart(2,'0')}).join(''))})}catch(e){}dataLayer.push({event:'generate_lead',form_name:'farmer_site_'+(d.type||'enquiry').toLowerCase().replace(/[^a-z]+/g,'_'),lead_channel:'whatsapp',enquiry_type:d.type||'',event_id:eid});"
      "var go=function(){location.href='https://wa.me/919978791167?text='+encodeURIComponent(m)};var t=setTimeout(go,1500);save(d).then(function(){clearTimeout(t);go()},function(){clearTimeout(t);go()})})}"
      "(function(){var lg=document.documentElement.lang||'en';lg=(lg==='gu'||lg==='hi')?lg:'en';var u=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'];"
      "var M={photo:{en:'Namaste, I am sending a photo of my mango orchard. Crop: mango. Please guide me.',gu:'નમસ્તે, હું મારા આંબાના બગીચાનો ફોટો મોકલું છું. પાક: કેરી. કૃપા કરીને માર્ગદર્શન આપો.',hi:'नमस्ते, मैं अपने आम के बाग की फोटो भेज रहा हूँ। फसल: आम। कृपया मार्गदर्शन करें।'},"
      "order:{en:'Namaste, I want Immunity Mango Special + Immunity Gold for my mango orchard. Trees: / Pack: / Village:',gu:'નમસ્તે, મારા આંબાના બગીચા માટે મને ઇમ્યુનિટી મેંગો સ્પેશિયલ + ઇમ્યુનિટી ગોલ્ડ જોઈએ છે. ઝાડ: / પેક: / ગામ:',hi:'नमस्ते, मुझे अपने आम के बाग के लिए इम्युनिटी मैंगो स्पेशल + इम्युनिटी गोल्ड चाहिए। पेड़: / पैक: / गाँव:'},"
      "expert:{en:'Namaste, I have a large mango orchard and would like a time to speak with your mango expert. Trees: / Village:',gu:'નમસ્તે, મારો આંબાનો મોટો બગીચો છે. તમારા કેરી નિષ્ણાત સાથે વાત કરવા માટે સમય જોઈએ છે. ઝાડ: / ગામ:',hi:'नमस्ते, मेरा आम का बड़ा बाग है। आपके आम विशेषज्ञ से बात करने के लिए समय चाहिए। पेड़: / गाँव:'}};"
      "var R={en:'Ref',gu:'સંદર્ભ',hi:'संदर्भ'}[lg];function ref(){return location.pathname+(ld('gbo_utm_source')?' • '+[ld('gbo_utm_source'),ld('gbo_utm_campaign'),ld('gbo_utm_content')].filter(Boolean).join('/'):'')}"
      "document.querySelectorAll('a[data-mf]').forEach(function(a){try{var x=new URL(a.href);x.searchParams.set('lang',lg);if(ld('gbo_utm_source')){u.forEach(function(k){var v=ld('gbo_'+k);if(v)x.searchParams.set(k,v);else x.searchParams.delete(k)});x.searchParams.set('from','gbo'+location.pathname.replace(/\\//g,'_'))}a.href=x.toString()}catch(e){}});"
      "document.querySelectorAll('a[data-wak]').forEach(function(a){var m=M[a.dataset.wak];if(m)a.href='https://wa.me/919978791167?text='+encodeURIComponent(m[lg]+'\\n'+R+': '+ref())})})();"
      "var C=document.getElementById('calc');if(C){C.addEventListener('input',calc);calc()}"
      "function calc(){var g=function(i){return Math.max(0,parseFloat(document.getElementById(i).value)||0)},N=g('cn'),P=g('cp'),K=g('ck'),A=g('ca')||1,src=document.getElementById('cs').value,o=[];"
      "var lg=document.documentElement.lang,U={gu:'યુરિયા',hi:'यूरिया'}[lg]||'Urea',B=function(n,s){return lg==='gu'?s+' kgની '+n+' થેલી':lg==='hi'?s+' kg के '+n+' बोरे':n+' bags of '+s+' kg'};"
      "if(src==='dap'){var dap=P/0.46,urea=Math.max(0,N-dap*0.18)/0.46;o=[['DAP (18-46-0)',dap,50],[U+' (46% N)',urea,45]]}else{o=[['SSP (16% P2O5)',P/0.16,50],[U+' (46% N)',N/0.46,45]]}"
      "o.push(['MOP (60% K2O)',K/0.6,50]);document.getElementById('cout').innerHTML=o.map(function(x){var kg=x[1]*A;return '<tr><td>'+x[0]+'</td><td>'+kg.toFixed(1)+' kg</td><td>'+B((kg/x[2]).toFixed(1),x[2])+'</td></tr>'}).join('')}")
JS += CALC_JS + SC_JS + P1_JS
CSS += SC_CSS + P1_CSS

ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": NAME, "legalName": "Gujarat Bio Organics Private Limited", "alternateName": ["Gujarat Bio Organics", "GBO"], "identifier": {"@type": "PropertyValue", "propertyID": "CIN", "value": CIN},
       "url": SITE + "/", "logo": SITE + "/assets/img/brand/gbo-logo.png", "foundingDate": "2009", "description": "Working with farmers since 2006; Gujarat Bio Organics Pvt. Ltd. registered 2009. Makes biostimulants, biofertilizers and organic fertilizers under the Immunity brand at its own factory in Shihor, Bhavnagar, Gujarat.", "email": MAIL, "telephone": TEL, "sameAs": SOCIAL + [B2B + "/", "https://ganna.in/", "https://mangofarming.in/"],
       "address": {"@type": "PostalAddress", "streetAddress": "Plot No. 321, GIDC 2, Ghanghali Road, Shihor", "addressLocality": "Bhavnagar", "addressRegion": "Gujarat", "postalCode": "364240", "addressCountry": "IN"},
       "brand": {"@type": "Brand", "@id": SITE + "/#brand-immunity", "name": "Immunity", "logo": SITE + "/assets/img/brand/immunity-logo.webp"}}

PAGES = []
# Page dates for Article schema (and later a visible "Last updated" line). Stored in a small ledger so a date only moves
# when the page content really changes; first seen dates come from git history. See seo-system/CLAUDE.md.
DATES_FILE = os.path.join(ROOT, "seo-system", "page-dates.json")
try: DATES = json.load(open(DATES_FILE, encoding="utf-8"))
except Exception: DATES = {}
def page_date(path, content):
    h = hashlib.sha1(content.encode("utf-8")).hexdigest()[:12]
    d = DATES.get(path)
    if d is None:
        f = "index.html" if path == "/" else path.strip("/") + "/index.html"
        log = subprocess.run(["git", "log", "--format=%cs", "--", f], cwd=ROOT, capture_output=True, text=True).stdout.split()
        d = DATES[path] = [log[-1] if log else TODAY, log[0] if log else TODAY, h]
    elif d[2] != h:
        d[1], d[2] = TODAY, h
    return d[0], d[1]
# Pages held out of Google until their claims pass QA (SEO_AUDIT.md H2). Remove a path once its text is fixed.
HOLD = {"/sugarcane-meeting"}  # 28 Oct 2026 event is over: keep the link working, noindex, out of sitemap
# 19 Dec 2026: the 6 claim-heavy articles held on 13 Nov are back in the index after their yield and income claims were reworded.
_VDATE = {}
def video_ld(body):
    """VideoObject markup for every self-hosted MP4 on the page (helps video results in Google)."""
    out = []
    for tag in re.findall(r"<video[^>]*>", body):
        g = lambda k: (re.search(k + r'="([^"]*)"', tag) or [None, None])[1]
        poster, src, desc = g("poster"), g("src"), H.unescape(g("aria-label") or "")
        if not (src and src.endswith(".mp4") and desc): continue
        if src in [o["contentUrl"].replace(SITE, "") for o in out] or not poster: continue
        if src not in _VDATE and isinstance(DATES.get("video:" + src), str):   # kept in the ledger so a shallow clone can't change it (31 Dec 2026)
            _VDATE[src] = DATES["video:" + src]
        if src not in _VDATE:
            d = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", src.lstrip("/")], cwd=ROOT, capture_output=True, text=True).stdout.strip().split("\n")[-1]
            _VDATE[src] = DATES["video:" + src] = d or "2026-11-01T00:00:00+05:30"
        out.append({"@context": "https://schema.org", "@type": "VideoObject", "name": desc[:100], "description": desc,
                    "thumbnailUrl": SITE + poster, "contentUrl": SITE + src, "uploadDate": _VDATE[src],
                    "publisher": {"@id": SITE + "/#org"}})
    return out

# Visible author and last-updated line under the H1 of reading pages (GEO: AI engines and Google look for who wrote
# a page and when; SEO_AUDIT.md H6). Two fixed strings, translated once in i18n/gu.json and hi.json; the date is
# digits only, so it needs no translation and Hindi/Gujarati pages do not drop out.
BYLINE_PREFIXES = ("/our-impact/", "/products/", "/crops/", "/guides/", "/crop-problems/", "/knowledge/", "/micronutrients/", "/plant-science-series/")
BYLINE_PAGES = {"/organic-fertilizer-manufacturer-gujarat", "/quality", "/factory-and-rd", "/our-story"}
BY_TXT = f'By <a href="/about">Gafar Laiya</a>, founder of {SHORT}'
UPD_TXT = "Last updated"
def byline(path, body, mod):
    if not (path.startswith(BYLINE_PREFIXES) or path in BYLINE_PAGES) or 'class="note byline"' in body: return body
    m = re.search(r'<!--b1end-->', body) or re.search(r'<p class="lead">.*?</p>', body, re.S)  # batch 1 pages: after the answer and its button
    if not m: return body
    bl = f'<p class="note byline"><span>{BY_TXT}</span> &middot; <span>{UPD_TXT}</span> <time datetime="{mod}">{mod}</time></p>'
    return body[:m.end()] + bl + body[m.end():]

# Entity graph (seo-system/entities.json): which crop, product and problem entities a page is about or mentions,
# read from the page's own links, so Google and AI answer engines can connect pages to the things they cover.
try: ENT = json.load(open(os.path.join(ROOT, "seo-system", "entities.json"), encoding="utf-8"))
except Exception: ENT = {"crops": {}}
def _crop_ent(slug):
    c = CBY.get(slug)
    if not c: return None
    e = {"@type": "Thing", "@id": f"{SITE}/crops/{slug}#crop", "name": c["name"], "url": f"{SITE}/crops/{slug}"}
    if ENT["crops"].get(slug): e["sameAs"] = ENT["crops"][slug]
    return e
def entity_refs(path, body):
    crops, prods, probs = [], [], []
    for h in re.findall(r'href="(/(?:crops|products|crop-problems)/[a-z0-9-]+)', body):
        kind, slug = h.split("/")[1:3]
        lst = {"crops": crops, "products": prods, "crop-problems": probs}[kind]
        if slug not in lst and h != path: lst.append(slug)
    about = None
    if path.startswith("/crops/"): about = _crop_ent(path.split("/")[2])
    elif path.startswith("/products/"):
        p = PBY.get(path.split("/")[2])
        if p:  # Product (not Thing): brand and manufacturer are Product properties. Offers only where the owner published a price (Ahrefs AI audit, 31 Dec 2026)
            about = {"@type": "Product", "@id": f"{SITE}{path}#product", "name": p["name"], "url": SITE + path, "description": p["line"], "brand": {"@id": SITE + "/#brand-immunity"}, "manufacturer": {"@id": SITE + "/#org"}, "category": "Home & Garden > Lawn & Garden > Gardening > Fertilizers"}  # Google product taxonomy (2962); group names were flagged "Invalid value in field category" in Search Console, 1 Jan 2027
            if os.path.exists(os.path.join(ROOT, "assets", "img", "products", p["slug"] + ".webp")): about["image"] = f"{SITE}/assets/img/products/{p['slug']}.webp"
            if p["slug"] == "immunity-sugarcane-special":  # owner-published prices: the offers sit on this same Product, so Google sees one complete item
                _so = sc_offer_ld()
                if _so: about["offers"] = _so[0]["offers"]
            elif offers_for(p["slug"], SITE + path): about["offers"] = offers_for(p["slug"], SITE + path)
            if "offers" not in about:  # no owner-published price: Google treats a Product without offers/review/rating as a critical error (Search Console, 2 Jan 2027), so describe it as a plain Thing
                about = {k: v for k, v in about.items() if k not in ("brand", "manufacturer", "category")}
                about["@type"] = "Thing"
    ment = [e for e in (_crop_ent(x) for x in crops[:6]) if e and (not about or e["@id"] != about.get("@id"))]
    ment += [{"@type": "Thing", "@id": f"{SITE}/products/{x}#product", "name": PBY[x]["name"], "url": f"{SITE}/products/{x}"} for x in prods[:6] if x in PBY]
    ment += [{"@type": "Thing", "name": x.replace("-", " "), "url": f"{SITE}/crop-problems/{x}"} for x in probs[:4]]
    if about is None and len(crops) == 1: about = _crop_ent(crops[0])
    if path in SEM_ENT: about, ment = SEM_ENT[path][0], SEM_ENT[path][1] + ment
    return {"about": about, "mentions": ment}
# Topic entities for cluster pillars (humic acid cluster, 2 Jan 2027): what the page is about, with Wikipedia as the shared reference.
def _wk(n, w): return {"@type": "Thing", "name": n, "sameAs": f"https://en.wikipedia.org/wiki/{w}"}
SEM_ENT = {"/guides/humic-acid": (_wk("Humic acid", "Humic_substance"),
    [_wk(n, w) for n, w in [("Fulvic acid", "Fulvic_acid"), ("Humus", "Humus"), ("Leonardite", "Leonardite"), ("Lignite", "Lignite"),
     ("Cation exchange capacity", "Cation-exchange_capacity"), ("Chelation", "Chelation"), ("Soil organic matter", "Soil_organic_matter")]]),
    "/guides/humus-in-soil": (_wk("Humus", "Humus"), [_wk("Humic acid", "Humic_substance"), _wk("Compost", "Compost"), _wk("Soil organic matter", "Soil_organic_matter")]),
    "/guides/how-to-check-humic-acid-quality": (_wk("Humic acid", "Humic_substance"), [_wk("Leonardite", "Leonardite"), _wk("Lignite", "Lignite")]),
    "/guides/humic-acid-for-problem-soils": (_wk("Humic acid", "Humic_substance"), [_wk("Soil salinity", "Soil_salinity"), _wk("Alkali soil", "Alkali_soil"), _wk("Gypsum", "Gypsum")]),
    "/guides/how-to-use-humic-acid": (_wk("Humic acid", "Humic_substance"), [_wk("Fertigation", "Fertigation"), _wk("Foliar feeding", "Foliar_feeding")]),
    "/guides/humic-acid-by-crop": (_wk("Humic acid", "Humic_substance"), [])}
# Hub pages (lists of guides, crops, problems): CollectionPage + ItemList + dates, so AI engines read them as
# collections, not as articles without markup (Ahrefs AI discoverability audit, 31 Dec 2026).
HUBS = {"/crops", "/crop-problems", "/farmer-stories", "/knowledge", "/our-impact", "/articles", "/guides", "/plant-science-series"}
_GENERIC = ("read", "more", "see", "visit", "open", "watch")
def hub_ld(path, title, desc, body, pub, mod):
    seen, items = set(), []
    links = re.findall(r'<a [^>]*href="(/[a-z0-9][a-z0-9/-]*)"[^>]*>(.*?)</a>', body, re.S)
    kids = [(u, t) for u, t in links if u.startswith(path + "/")]
    for u, t in (kids or [(u, t) for u, t in links if u.split("/")[1] in ("articles", "guides", "crops", "crop-problems", "products", "knowledge", "our-impact")]):
        n = H.unescape(re.sub(r"<[^>]+>", "", t)).strip()
        if u in seen or not n or n.lower().startswith(_GENERIC): continue
        seen.add(u); items.append({"@type": "ListItem", "position": len(items) + 1, "url": SITE + u, "name": n[:110]})
        if len(items) >= 100: break
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    o = {"@context": "https://schema.org", "@type": "CollectionPage", "@id": SITE + path + "#page", "url": SITE + path,
         "name": H.unescape(re.sub(r"<[^>]+>", "", h1.group(1))).strip() if h1 else title, "description": desc,
         "datePublished": pub, "dateModified": mod, "inLanguage": "en-IN", "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#org"}}
    if items: o["mainEntity"] = {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}
    return o
# Titles with the Hindi words people type in English letters (Ahrefs: these English pages rank for them), 31 Dec 2026
R2T = {"/crops/tobacco": "Tobacco Farming (Tambaku Ki Kheti): Stages, Problems & Care",
       "/crops/potato": "Potato Farming (Aloo Ki Kheti): Stages, Problems & Care | GBO"}
def render(path, title, desc, body, schemas=None, crumbs=None, prio="0.6", lang="en", og=None):
    if path in SEO: title, desc = SEO[path]
    if path in B1T: title = B1T[path]
    if path in R2T: title = R2T[path]
    if path in B1D: desc = B1D[path]
    body, _vld = enhance(path, body)
    if path in DEEP and 'class="hook"' not in body:  # deeper content for pages that were thin (content_deepen.py)
        body, schemas = deep_inject(path, body, list(schemas or []))
    if path in CALC and 'class="calc' not in body:
        body, schemas = calc_inject(path, body, list(schemas or []))
    if path in B1: body, schemas = b1_apply(path, body, list(schemas or []))
    url = SITE + path
    ld = [ORG]  # company facts on every page, so AI answer engines see them wherever they land (SEO_AUDIT.md H4)
    if crumbs:
        items = [("Home", "/")] + crumbs
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + (u or path)} for i, (n, u) in enumerate(items)]})
    ld += schemas or []
    _pub, _mod = page_date(path, title + desc + body)
    body = byline(path, body, _mod)  # after page_date, so adding the line does not move every page's date
    for x in ld:
        if x.get("@type") == "Article" and "datePublished" not in x:
            x["datePublished"], x["dateModified"] = _pub, _mod  # SEO_AUDIT.md H3
    ld += video_ld(body) + _vld
    if not og:  # page picture for previews and AI answers: the first real photo on the page instead of the logo (Ahrefs audit, 31 Dec 2026)
        _im = [u for u in re.findall(r'<img[^>]*src="(/assets/[^"]+)"', body) if "logo" not in u and not u.endswith(".svg")]
        if _im: og = _im[0]
    for x in ld:
        if x.get("@type") == "Article" and og and str(x.get("image", "")).endswith("/gbo-logo.png"): x["image"] = SITE + og
    if path in HUBS and not any(x.get("@type") == "CollectionPage" for x in ld):
        ld.append(hub_ld(path, title, desc, body, _pub, _mod))
    _ents = entity_refs(path, body)
    for x in ld:
        if x.get("@type") in ("Article", "ItemPage"):
            if _ents["about"] and "about" not in x: x["about"] = _ents["about"]
            if _ents["mentions"] and "mentions" not in x: x["mentions"] = _ents["mentions"]
    ldh = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    if len(desc) > 160 and path not in B1D: desc = desc[:157].rsplit(" ", 1)[0].rstrip(",;:") + "..."
    robots = "noindex,follow" if TRIAL or path in HOLD else "index,follow,max-image-preview:large"
    assert len(title) <= 66 or path in B1T, (path, len(title), title)
    out = f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8">{tracking()}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{SHORT}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}{og or "/assets/img/brand/gbo-logo.png"}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1c4720"><link rel="icon" href="/assets/img/brand/gbo-logo.png" type="image/png">
<link rel="preload" href="/assets/fonts/mukta-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/baloo-2-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>{ldh}</head><body{' data-nf="1"' if path == "/404" else ""}><noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
{header(path)}<main id="main">{body}</main>{footer()}<script>{JS}</script></body></html>'''
    if path in MANGO_PAGES:
        out = out.replace(f'<a class="c" href="tel:{TEL}" data-ev="click_phone">Call</a><a class="w" href="{wa("Hello Gujarat Bio Organics, I need help with my crop.")}" data-ev="click_whatsapp">WhatsApp</a>',
                          f'<a class="c" href="{MF_CHECK.format(m="sticky", c=path.rsplit("/", 1)[1])}" data-ev="mango_check_click" data-mf="1">Free check</a><a class="w" href="{wa(MWA["photo"])}" data-ev="click_whatsapp" data-wak="photo">WhatsApp</a>')
        bm = re.search(r'<p class="note byline">.*?</p>', out, re.S)
        if bm and '<p class="trust">' in out:
            bl = bm.group(0); out = out.replace(bl, "", 1); t = out.index('<p class="trust">'); t = out.index("</p>", t) + 4; out = out[:t] + bl + out[t:]
    if path in SC_PAGES:
        out = out.replace(f'<a class="c" href="tel:{TEL}" data-ev="click_phone">Call</a><a class="w" href="{wa("Hello Gujarat Bio Organics, I need help with my crop.")}" data-ev="click_whatsapp">WhatsApp</a>',
                          f'<a class="c" href="{"#dose" if path != "/crop-problems/sugarcane-poor-germination" else "/crops/sugarcane#dose"}" data-ev="sc_dose_click">Dose &amp; price</a><a class="w" href="{wa(sc_msg())}" data-ev="click_whatsapp" data-wak="sc">WhatsApp</a>')
        bm = re.search(r'<p class="note byline">.*?</p>', out, re.S)
        if bm and '<p class="trust">' in out:
            bl = bm.group(0); out = out.replace(bl, "", 1); t = out.index('<p class="trust">'); t = out.index("</p>", t) + 4; out = out[:t] + bl + out[t:]
    if not SHOW_SLOTS:
        for _ in range(3):
            out = re.sub(r'<div class="(?:grid|media-row|gallery)[^"]*"(?: style="[^"]*")?>\s*</div>', "", out)
            out = re.sub(r'<section class="sec[^"]*"(?: id="[^"]*")?><div class="wrap">(?:<h2>[^<]*</h2>)?(?:<p class="sub">[^<]*</p>)?\s*</div></section>', "", out)
    d = ROOT if path == "/" else os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
    if path != "/404" and path not in HOLD: PAGES.append((path, prio))

def start(path): _CUR["page"] = path
def xl(h): return h.replace('<section class="sec', '<section data-xl="1" class="sec', 1)  # optional on Hindi/Gujarati pages until translated

# ---------------------------------------------------------------- building blocks
def deep_inject(path, body, schemas):
    dp = DEEP[path]
    h = (f'<div class="hook"><p class="hook-k">Reality check</p><p>{dp["hook"]}</p></div>' if dp.get("hook") else "")
    if dp.get("stats"): h += '<div class="stats">' + "".join(f'<div class="stat"><b>{esc(n)}</b><span>{esc(l)}</span></div>' for n, l in dp["stats"]) + "</div>"
    top = sec(f'<div class="prose">{h}</div>') if h else ""
    h = "".join(f"<h2>{esc(t)}</h2>" + body_of(items) for t, items in dp.get("add", []))
    if dp.get("faq"):
        h += "<h2>More questions</h2>" + faq_html(dp["faq"])
        fl = [x for x in schemas if isinstance(x, dict) and x.get("@type") == "FAQPage"]
        if fl: fl[0]["mainEntity"] = fl[0]["mainEntity"] + faq_ld(dp["faq"])["mainEntity"]
        else: schemas.append(faq_ld(dp["faq"]))
    if dp.get("sources"): h += "<h2>Sources</h2><ul>" + "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in dp["sources"]) + "</ul>"
    block = sec(f'<div class="prose">{h}</div>')
    j = body.rfind("<section")
    body = body[:j] + block + body[j:] if j > 0 else body + block
    i = body.find("</section>")
    if path.startswith("/products/") and body.find("</section>", i + 10) > 0: i = body.find("</section>", i + 10)  # after the product box
    body = body[:i + 10] + top + body[i + 10:] if i >= 0 else top + body
    return body, schemas
def calc_inject(path, body, schemas):
    """Calculator under the hero, extra answer sections and questions before the last section (content_calc.py).
    Both blocks carry data-xl: a Hindi or Gujarati page leaves out a block it has no full translation for."""
    cf = CALC[path]; c = cf.get("calc"); k = re.sub(r"[^a-z0-9]", "", path.rsplit("/", 1)[-1])[:12] or "c"
    if c:
        f = ""
        for var, label, val in c["inputs"]:
            iid = f"q{k}-{var}"
            if isinstance(val, list): ctl = f'<select id="{iid}" data-v="{var}">' + "".join(f'<option value="{o}">{esc(t)}</option>' for o, t in val) + "</select>"
            else: ctl = f'<input id="{iid}" data-v="{var}" type="number" min="0" step="any" value="{val}" inputmode="decimal">'
            f += f'<div><label for="{iid}">{esc(label)}</label>{ctl}</div>'
        th = ("<thead><tr>" + "".join(f"<th>{esc(h)}</th>" for h in c["head"]) + "</tr></thead>") if c.get("head") else ""
        rows = ""
        for lab, cells in c["rows"]:
            tds = ""
            for cell in cells:
                expr, d, unit = cell[:3]
                sg = ' data-s="1"' if len(cell) > 3 else ""
                tds += f'<td><b data-f="{esc(expr)}" data-d="{d}"{sg}>-</b></td>' + (f"<td>{esc(unit)}</td>" if unit else "")
            rows += f"<tr><td>{esc(lab)}</td>{tds}</tr>"
        tw = ('<div class="tablewrap">', '</div>') if len(c.get("head") or []) > 2 else ("", "")
        box = (f'<section class="sec tint" id="calculator" data-xl="1"><div class="wrap"><h2>{esc(c["title"])}</h2><p class="sub">{esc(c["intro"])}</p>'
               f'<div class="calc grid two" data-calc="{k}"><form class="form" onsubmit="return false">{f}</form>'
               f'<div>{tw[0]}<table class="packs calc-out">{th}<tbody>{rows}</tbody></table>{tw[1]}<p class="note">{esc(c["note"])}</p></div></div></div></section>')
        i = body.find("</section>")
        j = body.find("</section>", i + 10)
        if i >= 0 and j > 0 and 'class="hook"' in body[i:j]: i = j
        if "<!--calc-->" in body: body = body.replace("<!--calc-->", box, 1)  # page chose where the calculator goes
        else: body = body[:i + 10] + box + body[i + 10:] if i >= 0 else box + body
    h = "".join(f"<h2>{esc(t)}</h2>{x}" for t, x in cf.get("add", []))
    if cf.get("faq"):
        h += "<h2>Your questions answered</h2>" + faq_html(cf["faq"])
        fl = [x for x in schemas if isinstance(x, dict) and x.get("@type") == "FAQPage"]
        if fl: fl[0]["mainEntity"] = fl[0]["mainEntity"] + faq_ld(cf["faq"])["mainEntity"]
        else: schemas.append(faq_ld(cf["faq"]))
    if cf.get("sources"): h += "<h3>Sources</h3><ul>" + "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in cf["sources"]) + "</ul>"
    if h:
        block = f'<section class="sec" data-xl="1"><div class="wrap"><div class="prose">{h}</div></div></section>'
        j = body.rfind("<section")
        body = body[:j] + block + body[j:] if j > 0 else body + block
    if c: schemas.append({"@context": "https://schema.org", "@type": "WebApplication", "name": c["title"], "url": SITE + path + "#calculator",
                          "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}})
    return body, schemas
def hero(title, lead, crumbs=None, light=False, side=""):
    cr = ""
    if crumbs:
        cr = '<div class="crumbs"><a href="/">Home</a>' + "".join(f' / <a href="{u}">{esc(n)}</a>' if u else f' / {esc(n)}' for n, u in crumbs) + "</div>"
    inner = f'{cr}<h1>{esc(title)}</h1><p class="lead">{esc(lead)}</p>'
    if side: inner = f'<div class="hero-grid"><div>{inner}</div><div>{side}</div></div>'
    return f'<section class="hero{" light" if light else ""}"><div class="wrap">{inner}</div></section>'
def sec(inner, title=None, sub=None, tint=False, id=None):
    t = f"<h2>{esc(title)}</h2>" if title else ""
    s = f'<p class="sub">{esc(sub)}</p>' if sub else ""
    i = f' id="{id}"' if id else ""
    return f'<section class="sec{" tint" if tint else ""}"{i}><div class="wrap">{t}{s}{inner}</div></section>'
exec(open(os.path.join(ROOT, "design_v3.py"), encoding="utf-8").read())
exec(open(os.path.join(ROOT, "content_batch1.py"), encoding="utf-8").read())  # SEO edits batch 1 (owner, 28 Dec 2026)
def ul(items, cls="ticks"): return f'<ul class="{cls}">' + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>"
def _li(i):  # escape text, but keep simple <a href> links
    t = re.sub(r"&lt;a href=&quot;([^&\"]+)&quot;&gt;(.*?)&lt;/a&gt;", r'<a href="\1">\2</a>', esc(i))
    return t.replace("&lt;strong&gt;", "<strong>").replace("&lt;/strong&gt;", "</strong>")
def body_of(x):
    if isinstance(x, tuple): return x[1]
    if isinstance(x, list):  # strings become a bullet list; ("html", raw) tuples are inserted as they are
        out, cur = "", []
        for i in x + [None]:
            if isinstance(i, str): cur.append(i); continue
            if cur: out += "<ul>" + "".join(f"<li>{_li(c)}</li>" for c in cur) + "</ul>"; cur = []
            if i is not None: out += i[1]
        return out
    return f"<p>{esc(x)}</p>"
def answer(t): return f'<p class="answer">{esc(t)}</p>'
def faq_html(qs): return '<div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in qs) + "</div>"
def faq_ld(qs): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
def card(href, title, text, meta="", more="Read the full guide"):
    m = f'<div class="meta">{esc(meta)}</div>' if meta else ""
    return f'<article class="card">{m}<h3><a href="{href}">{esc(title)}</a></h3><p>{esc(text)}</p><a class="more" href="{href}">{esc(more)}</a></article>'
def pcard(p): return f'<a class="pcard" href="/products/{p["slug"]}">{pimg(p, "thumb")}<span><h3>{esc(p["name"])}</h3><p>{esc(p["line"])}</p><p class="note" style="margin-top:6px">Price on enquiry &middot; Where to buy</p></span></a>'
exec(open(os.path.join(ROOT, "content_prices.py"), encoding="utf-8").read())  # MRP per pack from the owner's price list (31 Dec 2026)
exec(open(os.path.join(ROOT, "content_phase2.py"), encoding="utf-8").read())  # Phase 2 upgrade: prices, pack tiles, video facades, language cards, mango layout, NOC PDF (31 Dec 2026)
exec(open(os.path.join(ROOT, "content_product_humic.py"), encoding="utf-8").read())  # Immunity Humic Acid product page, price on WhatsApp (owner, 2 Jan 2027)
JS += P2_JS; CSS += P2_CSS
def enquiry_box(crop="", product="", title="Send us your enquiry", topic=""):
    q = "?" + "&".join(f"{k}={quote(v)}" for k, v in (("crop", crop), ("product", product)) if v) if (crop or product) else ""
    what = product or (f"my {crop.lower()} crop" if crop else "my crop")
    msg = wa_topic(topic, crop) if topic else f"Hello Gujarat Bio Organics, I want to know about {what}."
    return sec(f'<p class="prose">Tell us your crop, the problem and your location, and send a photo if you can. Our team replies on WhatsApp or calls you with what to check, which product suits and where to buy it near you.</p>'
               f'<div class="btns">{btn_enq("Send enquiry", q)}{btn_wa(msg, "WhatsApp a photo")}{btn_call()}</div>', title, tint=True)
def wa_topic(topic, crop=""):
    """WhatsApp text that tells our team which page the farmer came from, so the reply can start from there."""
    return f"Hello Gujarat Bio Organics, I read your page on {topic}. " + (f"My crop is {crop.lower()}. " if crop else "My crop: __ ") + "I am sending a photo."
# Product and help strip near the top of informational pages (crop problems, guides, knowledge, calculator):
# the matching Immunity product plus WhatsApp and enquiry, so readers do not have to scroll to the end to ask.
# Its two lines are translated in i18n/gu.json and hi.json; any new wording here needs those entries too.
SOIL_WORDS = ("soil", "compost", "humic", "organic", "carbon", "microbial", "compact", "saline", "sodic", "alkaline", "mulch", "moisture",
              "dap", "urea", "potash", "phosph", "fertilizer", "nutrient", "salty", "degradation", "transition", "npop", "natural-farming")
def strip_products(slug, crop=None):
    """Which Immunity products a page points to: the crop's own Special, and Immunity Granules where the page is about soil."""
    out = []
    if not crop:
        for c in ("sugarcane", "mango", "potato", "citrus", "apple", "banana", "cotton", "coconut"):
            if c in slug: crop = c; break
    if crop and crop in CBY: out.append(CBY[crop]["product"])
    if crop == "sugarcane" or any(w in slug for w in SOIL_WORDS): out.append("immunity-granules")
    if not out: out.append("immunity-gold")
    return list(dict.fromkeys(x for x in out if x in PBY))[:2]
def help_strip(topic, prods, crop=""):
    q = "?" + "&".join(f"{k}={quote(v)}" for k, v in (("crop", CBY[crop]["name"] if crop in CBY else ""), ("product", PBY[prods[0]]["name"] if prods else "")) if v)
    return sec(f'<div class="grid two">{"".join(pcard(PBY[x]) for x in prods)}</div>'
               f'<div class="btns" style="margin-top:14px">{btn_wa(wa_topic(topic, CBY[crop]["name"] if crop in CBY else ""), "WhatsApp a photo")}{btn_enq("Send enquiry", q if q != "?" else "")}</div>',
               "Get the right product for your crop", "Send a photo of your crop on WhatsApp. Our team replies with what to check, which product suits and where to buy it near you.")
def article_ld(path, headline, desc, date=None):
    _d = {"datePublished": date, "dateModified": date} if date else {}
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc, "mainEntityOfPage": SITE + path, "image": SITE + "/assets/img/brand/gbo-logo.png", **_d,
            "author": {"@type": "Person", "@id": SITE + "/about#gafar-laiya", "name": "Gafar Laiya", "jobTitle": "Founder, Gujarat Bio Organics", "url": SITE + "/about", "worksFor": {"@id": SITE + "/#org"}},
            "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-IN"}
def picker():
    tiles = []
    for c in CRP:
        p = PBY[c["product"]]
        hero_f = os.path.join(ROOT, "assets", "media", f"crop-{c['slug']}-hero.webp")
        if os.path.exists(hero_f):   # a real crop photo replaces the bottle on the crop card
            card_f = os.path.join(ROOT, "assets", "media", "cards", f"crop-{c['slug']}.webp")
            if not os.path.exists(card_f) or os.path.getmtime(card_f) < os.path.getmtime(hero_f):
                from PIL import Image as _I
                os.makedirs(os.path.dirname(card_f), exist_ok=True)
                im = _I.open(hero_f).convert("RGB"); w, h = im.size; t = 3 / 4
                if h / w > t: d = int((h - w * t) / 2); im = im.crop((0, d, w, d + int(w * t)))
                else: d = int((w - h / t) / 2); im = im.crop((d, 0, d + int(h / t), h))
                im.resize((480, 360)).save(card_f, "WEBP", quality=78)
            tiles.append(f'<a class="ph" href="/crops/{c["slug"]}"><img src="/assets/media/cards/crop-{c["slug"]}.webp" alt="{esc(c["name"])} crop in the field" loading="lazy" decoding="async" width="480" height="360"><span class="tx"><b>{c["name"]}</b><span>{esc(c["hook"])}</span></span></a>')
            continue
        tiles.append(f'<a href="/crops/{c["slug"]}"><span class="tx"><b>{c["name"]}</b><span>{esc(c["hook"])}</span></span>{pimg(p, "thumb")}</a>')
    return '<div class="picker">' + "".join(tiles) + "</div>"

# ---------------------------------------------------------------- home
start("/")
home_faq = [("Who is Gujarat Bio Organics?", f"{NAME} makes biostimulants, biofertilizers and organic fertilizers at its own factory in Shihor, Bhavnagar, Gujarat. We have worked with farmers since 2006 and sell crop formulas under the Immunity brand."),
            ("Which crops does Immunity cover?", "Immunity has Specials for 20 crops, including sugarcane, potato, mango, apple, banana, citrus, cotton, onion and paddy, plus formulas for all crops, 11 biofertilizers and soil granules."),
            ("How do I buy Immunity?", "Send an enquiry on this site, WhatsApp or call us. We tell you which product suits your crop and where to buy it near you."),
            ("Can you tell me what to use on my crop?", "Yes. Send a photo, your location and the problem. Our team replies with what to check and a programme for your field.")]
specials = [p for p in PRODUCTS if p["group"] == "specials"]
home = hero("What do you grow?", f"Pick your crop. See its stages, the problems farmers face, what has worked for them and the Immunity formula made for it. From {SHORT}, a bio fertilizer, biostimulant and organic fertilizer manufacturer in Bhavnagar, Gujarat, working with farmers since 2006.")
home = home.replace("<h1>", p1_trust_bar() + f'<p class="hvalue">{P1_VALUE}</p><h1>', 1).replace("</h1>", "</h1>" + p1_home_ctas(), 1)
home = home.replace("</p></div></section>", f"</p>{picker()}</div></section>", 1)
home += sec(f'<div class="hero-grid"><div class="prose"><p>{SHORT} started in 2006 in Bhavnagar, Gujarat. For nearly 20 years we have worked on real farms: sugarcane in South Gujarat, potato in Punjab and Haryana, apple in Himachal Pradesh and Jammu and Kashmir, banana in Central Gujarat and mango across India.</p>'
            f'<p>Every Immunity formula came from a problem farmers brought to us. We make them at our own factory in Shihor, with biostimulants as our main line.</p><div class="btns"><a class="btn btn-leaf" href="/our-story">Read our story</a>{btn_enq()}</div></div>'
            f'<div>{media("home-founder-in-field.webp", "Gafar Laiya with a farmer in a crop field, both looking at the crop, natural daylight")}</div></div>', "Nearly 20 years on Indian farms")
home += sec('<div class="stats">' + "".join(f'<div class="stat"><b>{a}</b>{esc(b)}</div>' for a, b in [("2006", "Working with farmers since"), ("20", "Crops with their own Immunity Special"), ("36", "Biostimulant grades with Gujarat NOCs"), ("11", "Biofertilizer types")]) + "</div>", tint=True)
home += sec('<div class="pgrid">' + "".join(pcard(p) for p in specials[:9]) + f'</div><div class="btns"><a class="btn btn-leaf" href="/products">See all 36 Immunity products</a></div>',
            "Immunity crop formulas", "One formula made for each crop, plus formulas for all crops, biofertilizers and soil granules.")
_latest = sorted([g for g in GUIDES if g.get("date")], key=lambda g: (g["date"], g["slug"]), reverse=True)[:6]
home += sec('<div class="grid">' + "".join(card(f"/guides/{g['slug']}", g["h1"], g["desc"], "Guide") for g in _latest) + '</div><div class="btns"><a class="btn btn-leaf" href="/guides">All farming guides</a></div>',
            "Latest farming guides", "Plain answers to what farmers are asking this season, including the DAP shortage.", tint=True)
home += sec('<div class="grid">'
            + f'<div>{media("castor-nathubhai-before-2025-11-20.webp", "Castor before the Immunity treatment, 20 November 2025: small, yellowing plants on hard, dry soil")}<p><strong>Castor, before:</strong> 20 November 2025, after Cyclone Montha rain. Nathubhai, Moti Dav (Mehsana).</p></div>'
            + f'<div>{media("castor-nathubhai-after-2025-12-11.webp", "The same castor field 21 days after the Immunity treatment, 11 December 2025: dark green, even crop")}<p><strong>Castor, 21 days later:</strong> 11 December 2025. <a href="/crops/castor">Read Nathubhai\'s story</a>.</p></div>'
            + f'<div>{media("tobacco-shakilbhai-leaf-35-days.webp", "A single broad, heavy tobacco leaf at about 35 days in Shakilbhai's field")}<p><strong>Tobacco at 35 days:</strong> broad, heavy leaves. Shakilbhai, Danta (Banaskantha). <a href="/crops/tobacco">Read his story</a>.</p></div>'
            + f'</div><p class="note" style="margin-top:14px">{RESULTS}</p>', "Fresh from the field", "Before and after photos from farmers using Immunity.")
home += sec('<div class="grid">' + media("home-video-sugarcane-farmer.mp4", "Sugarcane farmer in South Gujarat talking about his crop, filmed in his field", "video")
            + media("home-video-apple-grower.mp4", "Apple grower in Himachal Pradesh walking through his orchard and talking about tree health", "video")
            + media("home-video-mango-grower.mp4", "Mango grower showing his trees and fruit, talking about flowering and fruit set", "video")
            + '</div><div class="btns"><a class="btn btn-line" href="/farmer-stories">All farmer stories</a></div>', "Farmers in their own words", "Growers tell what they faced and what changed on their farm.", tint=True)
home += sec('<div class="grid">' + "".join(card(f"/crop-problems/{p['slug']}", cap(p["h1"]), p["answer"][:140].rsplit(" ", 1)[0] + "...", CBY[p["crop"]]["name"]) for p in PROBLEMS[:6]) + "</div>",
            "Common crop problems", "What you see in the field, why it happens and what growers can do.")
home += sec('<div class="grid">' + "".join(card(f"/knowledge/{k['slug']}", k["h1"].split(":")[0], k["desc"], "Knowledge") for k in KNOW) + "</div>", "Soil, fertility and sustainable farming", tint=True)
home += sec(f'<div class="grid two"><div class="prose"><p>Shop owners and distributors: Immunity covers 20 crops with farmer-tested formulas, approvals and support. Dealer prices and margins on enquiry.</p><div class="btns"><a class="btn btn-leaf" href="/dealers">Become a dealer</a><a class="btn btn-line" href="/where-to-buy">Where to buy</a></div></div>'
            f'<div>{media("home-dealer-shop-display.webp", "Agri input shop counter with Immunity bottles on display and the shop owner")}</div></div>', "Dealers wanted")
home += sec(faq_html(home_faq), "Questions farmers ask", tint=True)
render("/", "Gujarat Bio Organics | Bio & Organic Fertilizer Manufacturer",
       "Bio and organic fertilizer manufacturer in Bhavnagar, Gujarat since 2006. Immunity crop formulas for 20 crops, biostimulants and biofertilizers. Send an enquiry.",
       home, [faq_ld(home_faq), {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": SHORT, "publisher": {"@id": SITE + "/#org"}, "copyrightHolder": {"@id": SITE + "/#org"}, "copyrightYear": 2026, "inLanguage": "en-IN"}], None, "1.0")

# Field report from a tea estate in Assam, shown on the tea guide, the product page and farmer stories.
TEA_QUOTE = ("I have just been informed from Bholaguri that the results of the organic fertiliser provided by us is very positive, increasing yield & quality of the leaf as well as rejuvenating the tea bushes.",
             "Sham Bhai", "Tea estate owner, Hukajan, Assam. Owner reported")
GAL_TEA = [("tea-01", "Workers spraying tea bushes with backpack sprayers at Bholaguri Tea Estate, Assam"),
           ("tea-02", "Ground application in section 1 at Bholaguri Tea Estate, with a bucket of granules between the tea bushes"),
           ("tea-03", "Ground application between rows of tea bushes at Bholaguri Tea Estate"),
           ("tea-04", "Immunity Tea Special bottle at the garden, with the sprayer behind it"),
           ("tea-05", "New flush on tea bushes at the estate"),
           ("tea-06", "Ground application under the tea bushes, with new flush in front")]
def quote_card(t, n, r): return f'<blockquote class="quote"><p>{esc(t)}</p><cite>{esc(n)}</cite><span class="tag">{esc(r)}</span></blockquote>'
def tea_story(gal=True):
    return sec(f'<div class="prose"><p>Section 1 of Bholaguri Tea Estate in Assam received a ground application and a foliar spray. The photos below are from the garden, September 2024. This is what the estate owner told us:</p></div>'
               + quote_card(*TEA_QUOTE)
               + '<p class="note" style="margin-top:12px">This is the owner\'s own report. It did not include measured yield or leaf-quality figures.</p>'
               + (gallery(GAL_TEA) if gal else "") + f'<p class="note" style="margin-top:14px">{RESULTS}</p>', "What a tea estate in Assam told us", tint=True, id="bholaguri")

# ---------------------------------------------------------------- crops
start("/crops")
render("/crops", "Crop Guides for 20 Crops | Gujarat Bio Organics",
       "Stage-by-stage guides for 20 crops, from sugarcane, potato, mango and apple to paddy, cotton, onion and pulses, with common problems and the Immunity formula for each.",
       hero("Crop guides", "Each guide follows the crop stage by stage, lists the problems farmers bring to us, and shows the Immunity formula made for it.", [("Crops", None)])
       + sec(picker().replace('class="picker"', 'class="picker" style="margin-top:0"')) + enquiry_box(), None, [("Crops", None)], "0.9")

for c in CROPS:
    path = f"/crops/{c['slug']}"; start(path)
    p = PBY[c["product"]]
    probs = [x for x in PROBLEMS if x["crop"] == c["slug"]]
    stages = '<ol class="stages">' + "".join(f'<li><h3>{esc(n)}</h3><div class="when">{esc(w)}</div><p>{esc(t)}</p></li>' for n, w, t in c["stages"]) + "</ol>"
    if c["slug"] == "sugarcane":  # sales funnel: dose, price and proof first; calculator after them (27 Dec 2026)
        body = sc_hero(path, "crop") + p2_lang_card(path) + xl(sc_dose_section("crop")) + xl(sc_proof_section()) + "<!--calc-->"
    elif c["slug"] == "mango": body = mango_hero(path, "crop") + p2_lang_card(path) + mango_proof()
    else: body = hero(f"{c['name']} farming guide", c["hook"], [("Crops", "/crops"), (c["name"], None)],
                side=media(f"crop-{c['slug']}-hero.webp", f"Wide photo of a healthy {c['name'].lower()} crop in the field, ideally with the farmer, in {c['where'].split(',')[0]}"))
    body += sec(answer(c["intro"]) + f'<p class="prose">Main growing areas: {esc(c["where"])}.</p>' + stages, f"{c['name']} stage by stage")
    # product box right after the intro (was mid-page), so readers see the formula and WhatsApp before the long sections
    if c["slug"] == "mango": body += mango_stakes() + mango_pair("crop") + mango_expert()
    elif c["slug"] != "sugarcane": body += sec(f'<div class="pbox"><div class="pshot">{pimg(p)}</div><div class="prose"><h3>{esc(p["name"])}</h3><p>{esc(p["line"])}</p>'
                + (f'<p>{esc(p["story"])}</p>' if p["story"] else "") + f'<p><b>Packs:</b> {esc(", ".join(p["packs"]))}</p>'
                f'<div class="btns"><a class="btn btn-leaf" href="/products/{p["slug"]}">See {esc(p["name"])}</a>{btn_enq("Send enquiry", "?crop=" + quote(c["name"]) + "&product=" + quote(p["name"]))}{btn_wa(wa_topic(c["name"].lower() + " farming", c["name"]), "WhatsApp a photo")}</div><p class="note">{RESULTS}</p></div></div>',
                f"The Immunity formula for {c['name'].lower()}")
    body += sec(f'<div class="grid two"><div><h3>Problems farmers bring to us</h3>{ul(c["problems"])}</div><div><h3>What to check first</h3>{ul(c["checks"])}</div></div>'
                + ("<h3>Read more</h3><ul>" + "".join(f'<li><a href="/crop-problems/{x["slug"]}">{esc(cap(x["h1"]))}</a></li>' for x in probs) + "</ul>" if probs else "")
                + f'<div class="grid" style="margin-top:18px">{media(f"crop-{c["slug"]}-problem-1.webp", f"Close-up photo of a common {c["name"].lower()} problem in the field (for example: {c["problems"][0].lower()})")}'
                f'{media(f"crop-{c["slug"]}-problem-2.webp", f"Close-up photo of another {c["name"].lower()} problem: {c["problems"][1].lower()}")}'
                f'{media(f"crop-{c["slug"]}-healthy.webp", f"Close-up photo of a healthy {c["name"].lower()} plant, roots or produce for comparison")}</div>',
                f"Common {c['name'].lower()} problems", tint=True)
    _mels = [e for e in ELEMENTS if c["slug"] in e["crop_links"]]
    if _mels:
        body += sec('<div class="prose"><p>Many weak-crop problems in ' + esc(c["name"].lower()) + ' trace back to a hidden nutrient shortage. These are the ones to check first:</p></div><div class="chips">' + "".join(f'<a href="/micronutrients/{e["slug"]}">{esc(e["name"].split(" (")[0])}</a>' for e in _mels) + '</div><p class="note" style="margin-top:12px"><a href="/micronutrients/deficiency-symptoms">How to read deficiency symptoms</a> &middot; <a href="/micronutrients">All micronutrients</a></p>', f"Micronutrients to watch in {c['name'].lower()}")
    if c["slug"] == "tea": body += tea_story()
    if c["slug"] != "sugarcane": body += sec('<div class="grid">' + media(f"crop-{c['slug']}-farmer-video-1.mp4", f"{c['name']} farmer talking in his field about his crop and what changed", "video")
                + media(f"crop-{c['slug']}-farmer-video-2.mp4", f"Second {c['name'].lower()} farmer story, filmed in the field", "video")
                + media(f"crop-{c['slug']}-field-visit.mp4", f"Our team on a field visit to a {c['name'].lower()} farm, checking roots and crop", "video") + "</div>", f"{c['name']} farmers in their own words", tint=True)
    carts = [a for a in ARTICLES if a["crop"] == c["slug"]]
    if c["slug"] == "potato": body += sec('<p class="prose">See the <a href="/knowledge/potato-fertilizer-schedule">potato fertilizer schedule</a>: what to apply at each stage.</p>')
    if carts:
        body += sec('<div class="grid">' + "".join((card(f"/articles/{a['slug']}", a["h1"], (a["desc"] or "")[:140], "Hindi article" if a["lang"] == "hi" else "Article") if a["lang"] != "hi" or a["slug"] not in P2_EN_SUB else card(f"/articles/{a['slug']}", a["h1"], (a["desc"] or "")[:140], "Hindi article").replace('<div class="meta">Hindi article</div>', '<span class="lbadge" lang="en">Hindi article</span>').replace("</a></h3>", f'</a></h3><p class="ensub" data-only="en">{esc(P2_EN_SUB[a["slug"]])}</p>', 1)) for a in carts) + "</div>", f"Articles on {c['name'].lower()}")
    if c["slug"] == "sugarcane": body += ganna_box() + sec(gallery(GAL_F[:8]), "From sugarcane fields")
    if c["slug"] == "mango":
        body += sec('<div class="tablewrap"><table class="packs"><thead><tr><th>Month</th><th>What the tree is doing</th><th>What growers do</th></tr></thead><tbody>'
                    '<tr><td>April to June</td><td>Fruit grows and ripens</td><td>Steady moisture; harvest mature fruit with a short stalk</td></tr>'
                    '<tr><td>June to July, after harvest</td><td>New shoots begin</td><td>Prune, clean the orchard, feed with compost or manure</td></tr>'
                    '<tr><td>August to September</td><td>New flush grows</td><td>Second feeding as advised for your soil; protect the flush</td></tr>'
                    '<tr><td>October to November</td><td>Shoots mature</td><td>Reduce water, no nitrogen, clear weeds</td></tr>'
                    '<tr><td>December to February</td><td>Panicles and flowers</td><td>Protect panicles at emergence; no spray at full bloom</td></tr>'
                    '<tr><td>February to March</td><td>Fruit set</td><td>Restart light irrigation; watch for hoppers and fruit drop</td></tr>'
                    '</tbody></table></div><p class="note">Timing shifts with location and weather. South Gujarat often flowers earlier than Saurashtra and Kutch.</p>'
                    '<ul><li><a href="/guides/mango-farming-in-india">Mango farming in India: the complete guide</a></li><li><a href="/guides/mango-flowering-care">Mango flowering care and spray schedule</a></li><li><a href="/guides/mango-uneven-flowering">Uneven mango flowering: why it happens and what to do</a></li>'
                    '<li><a href="/guides/mango-powdery-mildew">Mango powdery mildew</a></li><li><a href="/guides/mango-diseases-and-pests">Mango diseases and pests</a></li>'
                    '<li><a href="/crop-problems/mango-fruit-drop">Mango fruit drop</a></li><li><a href="/crop-problems/mango-alternate-bearing">Alternate bearing in mango</a></li></ul>', "Mango care calendar and guides")
        body += mango_box()
    _cfaq = c["faq"]
    if c["slug"] == "sugarcane":
        _cfaq = SC_FAQ + [x for x in c["faq"] if "Which Immunity product" not in x[0]]
        body += xl(sec(f'<div class="prose"><p>Related: <a href="/products/immunity-sugarcane-special">Immunity Sugarcane Special</a> &middot; <a href="/crop-problems/sugarcane-poor-germination">poor germination and gaps</a> &middot; <a href="/guides/how-to-increase-sugarcane-tillers">more tillers</a> &middot; <a href="/guides/sugarcane-ratoon-management">ratoon care</a> &middot; <a href="{GANNA}/?utm_source=gujaratbio_farmer_site&amp;utm_medium=referral&amp;utm_campaign=sugarcane" rel="noopener">ganna.in in Gujarati</a></p></div>'))
        body += xl(sec(faq_html(SC_FAQ), "Dose, price and buying questions", tint=True))
        _cfaq_vis = [x for x in c["faq"] if "Which Immunity product" not in x[0]]
        body += sec(faq_html(_cfaq_vis), f"{c['name']} questions") + enquiry_box(c["name"], p["name"])
    else: body += sec(faq_html(c["faq"]), f"{c['name']} questions", tint=not carts) + enquiry_box(c["name"], p["name"])
    title = f"{c['name']} Farming Guide: Stages, Problems & Care | GBO"
    if c["slug"] == "mango": title = "Mango Farming in India: Care Calendar, Flowering, Diseases | GBO"
    if c["slug"] == "sugarcane": title = "Sugarcane Farming: Immunity Dose per Acre, Price, Results | GBO"
    if len(title) > 66: title = f"{c['name']} Guide: Stages, Problems & Care | GBO"
    render(path, title, ("Mango farming guide for growers: month-by-month care, flowering and fruit set, powdery mildew, hoppers, fruit drop and alternate bearing." if c["slug"] == "mango" else
           "Immunity sugarcane programme for South Gujarat: Granules 1 bag per vigha with each fertilizer dose, Special 500 ml per vigha near roots, prices, farmer videos." if c["slug"] == "sugarcane" else f"{c['name']} guide for growers: stage-by-stage care, common problems, what to check, and how farmers use {p['name']} through the season."),
           body, [faq_ld(_cfaq), article_ld(path, f"{c['name']} farming guide", c["intro"])] + (sc_video_ld() if c["slug"] == "sugarcane" else []), [("Crops", "/crops"), (c["name"], None)], "0.8",
           og=(f"/assets/media/crop-{c['slug']}-hero.webp" if os.path.exists(os.path.join(ROOT, "assets", "media", f"crop-{c['slug']}-hero.webp")) else f"/assets/img/products/{p['slug']}.webp"))

# ---------------------------------------------------------------- products
start("/products")
pb = hero("Immunity products", "36 products: Specials for 20 crops, formulas for all crops, a finisher, 11 biofertilizers and soil granules. Made by Gujarat Bio Organics in Bhavnagar, Gujarat.", [("Products", None)],
          side=f'<img src="/assets/img/brand/immunity-logo.webp" alt="Immunity brand logo" style="max-width:320px;background:#fff;border-radius:16px;padding:12px">')
pb += sec('<div class="chips">' + "".join(f'<a href="#{g}">{esc(t)}</a>' for g, t, _ in GROUPS) + "</div>")
for i, (g, t, d) in enumerate(GROUPS):
    pb += sec('<div class="pgrid">' + "".join(pcard(p) for p in PRODUCTS if p["group"] == g) + (pcard(HUMIC_P) if g == "soil" else "") + "</div>", t, d, tint=bool(i % 2 == 0), id=g)
pb += enquiry_box()
render("/products", "Immunity Products: 36 Crop Formulas & Biofertilizers | GBO",
       "All Immunity products: Specials for 20 crops, Immunity Gold for all crops, Finisher, 11 biofertilizers and Immunity Granules. Pack sizes and enquiry.",
       pb, [{"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/products/{p['slug']}", "name": p["name"]} for i, p in enumerate(PRODUCTS)]}],
       [("Products", None)], "0.9")

GNAME = {g: t for g, t, _ in GROUPS}
for p in PRODUCTS:
    path = f"/products/{p['slug']}"; start(path)
    c = CBY.get(p["crop"]) if p["crop"] else None
    packs = ", ".join(p["packs"]) if p["packs"] else "Pack sizes on enquiry"
    q = "?product=" + quote(p["name"]) + ("&crop=" + quote(c["name"]) if c else "")
    crop_line = f'<p><b>Made for:</b> <a href="/crops/{c["slug"]}">{c["name"]}</a></p>' if c else f'<p><b>Range:</b> {esc(GNAME[p["group"]])}</p>'
    if p.get("also"): crop_line += f'<p><b>Also used on:</b> {esc(p["also"])}</p>'
    if p["slug"] == "immunity-mango-special":
        body = mg_hero(path) + p2_lang_card(path) + xl(mg_product_first()) + mango_pair("product") + mango_proof() + xl(mg_label_facts()) + mango_expert()
    elif p["slug"] == "immunity-sugarcane-special":  # sales funnel (27 Dec 2026)
        body = sc_hero(path, "product") + p2_lang_card(path) + xl(sc_product_first()) + xl(sc_dose_section("product")) + xl(sc_proof_section()) + xl(sc_label_facts())
    else:
      body = pd_hero(p) if (p["slug"] in PD or p["slug"] in PD_LIGHT) else hero(p["name"], p["line"], [("Products", "/products"), (p["name"].replace("Immunity ", ""), None)])
      body += sec(f'''<div class="pbox"><div class="pshot">{pimg(p)}</div><div><p><b>Form:</b> {esc(p["form"])}</p>{crop_line}<p><b>Pack sizes:</b> {esc(packs)}</p>{price_lines(p["slug"])}
<p><b>Price:</b> send an enquiry or call us for the price.</p>
<div class="btns">{btn_enq("Send enquiry for price", q)}{btn_call("Call for price")}{btn_wa(f"Hello Gujarat Bio Organics, please send the price of {p['name']}. Pack size: / Location:", "Ask price on WhatsApp")}<a class="btn btn-line" href="/where-to-buy">Where to buy</a></div></div></div>''', id="buy")
    left = f'<div><h3>{"Made for" if p["group"] != "bio" else "Suits"}</h3>{ul(p["made_for"])}</div>' if p["made_for"] else ""
    story = f'<div class="prose"><h3>How it was developed</h3><p>{esc(p["story"])}</p></div>' if p["story"] else f'<div class="prose"><h3>Ask us</h3><p>Send your crop, its stage and your location, and our team will tell you how {esc(p["name"])} fits your programme.</p></div>'
    _deep = p["slug"] in PD
    if _deep: body += '<!--pd-proof-->' + pd_stakes(p) + pd_signs(p)
    body += sec(f'<div class="grid two">{left}{story}</div>', "Who it is for", tint=not _deep)
    if _deep: body += pd_moments(p) + pd_schedule(p) + pd_mistakes(p) + pd_isnot(p) + (pd_big(p) if PD[p["slug"]].get("big") else "")
    elif p["slug"] in PD_LIGHT: body += pd_schedule(p) + pd_isnot(p)
    if p["slug"] not in ("immunity-mango-special", "immunity-sugarcane-special") and not _deep: body += sec(f'<div class="prose"><p>The right amount and timing depend on your crop, its stage and your soil. Every pack carries the label dose. Send us your crop, stage and location and our team will send a schedule for your field.</p></div><div class="btns">{btn_wa(f"Hello Gujarat Bio Organics, please send the schedule for {p['name']}. Crop: / Stage: / Location:", "Get a schedule on WhatsApp")}</div>', "How to use it")
    if p["slug"] == "immunity-tea-special": body += tea_story(gal=False)
    if _deep and not SHOW_SLOTS:  # keep the photo and video wish-list (MEDIA_LIST.csv) without showing an empty section
        media(f"{p['slug']}-farmer-story.mp4", f"Farmer who used {p['name']} talking in his field about his crop", "video"); media(f"{p['slug']}-how-to-apply.mp4", f"Short video showing how {p['name']} is mixed and applied in the field", "video"); media(f"{p['slug']}-label.webp", f"Clear photo of the back label of {p['name']} showing composition and directions")
    if (p["slug"] not in ("immunity-mango-special", "immunity-sugarcane-special") and not _deep) or SHOW_SLOTS: body += sec('<div class="grid">' + media(f"{p['slug']}-farmer-story.mp4", f"Farmer who used {p['name']} talking in his field about his crop", "video")
                + media(f"{p['slug']}-how-to-apply.mp4", f"Short video showing how {p['name']} is mixed and applied in the field", "video")
                + media(f"{p['slug']}-label.webp", f"Clear photo of the back label of {p['name']} showing composition and directions") + f'</div><p class="note" style="margin-top:14px">{RESULTS}</p>', "Farmer videos and label", tint=True)
    pfaq = [(f"What is {p['name']}?", f"{p['line']} It is made by {NAME} in Bhavnagar, Gujarat."),
            (f"What pack sizes does {p['name']} come in?", packs + "."),
            (f"What is the price of {p['name']}?", "Prices are shared on enquiry, together with the nearest place to buy. Send an enquiry or WhatsApp us."),
            ("How much should I use?", "The dose depends on crop, stage and soil. Follow the label, or ask us for a schedule for your field.")]
    if _deep: pfaq = PD[p["slug"]]["faq"] + pfaq
    if p["slug"] in ("immunity-sugarcane-special", "immunity-granules", "immunity-gold"): body += ganna_box()
    if p["slug"] == "immunity-mango-special":
        body += mango_box(); pfaq = MANGO_FAQ + [x for x in pfaq if (x[0].startswith("What is ") and "price" not in x[0]) or x[0].startswith("What pack")]
    if p["slug"] == "immunity-sugarcane-special":
        pfaq = [x for x in pfaq if (x[0].startswith("What is ") and "price" not in x[0]) or x[0].startswith("What pack")]
        body += xl(sec(faq_html(SC_FAQ), "Dose, price and buying questions"))
    _pr = [x for x in PROBLEMS if c and x["crop"] == c["slug"]]
    if _pr: body += sec('<div class="grid">' + "".join(card(f"/crop-problems/{x['slug']}", cap(x["h1"]), x["desc"], CBY[x["crop"]]["name"]) for x in _pr) + "</div>", "Crop problems", tint=True)
    body += sec(faq_html(pfaq), "Questions") + enquiry_box(c["name"] if c else "", p["name"])
    _sib = [x for x in PRODUCTS if x["group"] == p["group"] and x["slug"] != p["slug"]]
    if _sib:  # other products in the same group: every product page gets links from its siblings (Ahrefs audit, 31 Dec 2026)
        _sh = {"specials": "Other crop Specials", "allcrops": "Other formulas for all crops", "bio": "Other biofertilizers"}.get(p["group"], "Other Immunity products")
        body += xl(sec('<p class="prose">' + " &middot; ".join(f'<a href="/products/{x["slug"]}">{esc(x["name"])}</a>' for x in _sib) + "</p>", _sh))
    prod_ld = {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "description": p["line"], "brand": {"@type": "Brand", "name": "Immunity"},
               "manufacturer": {"@id": SITE + "/#org"}, "category": "Home & Garden > Lawn & Garden > Gardening > Fertilizers"}
    if os.path.exists(os.path.join(ROOT, "assets", "img", "products", p["slug"] + ".webp")): prod_ld["image"] = f"{SITE}/assets/img/products/{p['slug']}.webp"
    kind = "Biofertilizer" if p["group"] == "bio" else "Organic Fertilizer"
    t = f"{p['name']} {kind} | Gujarat Bio Organics"
    # Keep titles short enough that Google and SEO tools do not flag them (max 65).
    if len(t) > 65: t = f"{p['name']} {kind} | GBO"
    if len(t) > 65: t = f"{p['name']} | Gujarat Bio Organics"
    if len(t) > 65: t = f"{p['name']} | GBO"
    _og = f"/assets/img/products/{p['slug']}.webp" if os.path.exists(os.path.join(ROOT, "assets", "img", "products", p["slug"] + ".webp")) else None
    # No Product markup: prices are on enquiry and there are no public reviews, so Google would flag an invalid Product item
    # (missing offers / review / aggregateRating). FAQ and breadcrumb markup stay.
    if p["slug"] == "immunity-sugarcane-special": t = "Immunity Sugarcane Special: Dose per Acre, Packs, Price | GBO"
    _ip = {"@context": "https://schema.org", "@type": "ItemPage", "url": SITE + path, "name": p["name"], "inLanguage": "en-IN", "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#org"}}
    _pd = f"{p['line']} Pack sizes, who it is for, how farmers use it, and how to send an enquiry on WhatsApp."
    _xld = []
    if p["slug"] == "immunity-sugarcane-special":
        _pd = "Immunity Sugarcane Special: 500 ml per vigha near the roots 3 times, 50 ml + 50 ml Gold per pump. 1 L Rs 940 (MRP Rs 1,440), 5 L Rs 4,350 (MRP Rs 6,700)."
        pfaq = pfaq + SC_FAQ; _xld = sc_video_ld()  # offers now ride on the ItemPage's Product (entity_refs)
    render(path, t, _pd, body, [faq_ld(pfaq), _ip] + _xld, [("Products", "/products"), (p["name"], None)], "0.8", og=_og)

humic_product_page()

# ---------------------------------------------------------------- farmer stories
start("/farmer-stories")
stories = [("Last year I did 3 times re-transplanting of my sugarcane crop.", "Jagdish Bhai", "Sugarcane grower, on the problem he faced before working with us"),
           ("Reported a single sugarcane of 4.5 kg from his field, shown in his Facebook video.", "Dharmesh Patel", "Sugarcane grower, South Gujarat. Farmer reported"),
           TEA_QUOTE]
sq = '<div class="grid two">' + "".join(f'<blockquote class="quote"><p>{esc(t)}</p><cite>{esc(n)}</cite><span class="tag">{esc(r)}</span></blockquote>' for t, n, r in stories) + "</div>"
fs = hero("Farmer stories", "Growers tell, in their own words, what they faced and what changed on their farm.", [("Farmer stories", None)])
fs += sec('<div class="chips">' + "".join(f'<a href="#{c["slug"]}">{c["name"]}</a>' for c in CROPS[:10]) + '<a href="#tea">Tea</a></div>' + sq + f'<p class="note" style="margin-top:16px">{RESULTS}</p>', "What farmers told us")
for i, c in enumerate(CROPS[:10]):
    fs += sec('<div class="grid">' + media(f"story-{c['slug']}-1.mp4", f"{c['name']} farmer story 1: farmer in his field, name and village on screen", "video")
              + media(f"story-{c['slug']}-2.mp4", f"{c['name']} farmer story 2", "video") + media(f"story-{c['slug']}-photo.webp", f"Photo of a {c['name'].lower()} farmer with his crop or harvest") + "</div>",
              f"{c['name']} growers", tint=(i % 2 == 0), id=c["slug"])
fs += sec(gallery(GAL_TEA), "Tea growers", "Bholaguri Tea Estate, Assam: ground application and foliar spray in section 1.", id="tea")
fs += sec(gallery(GAL_F) , "Field visits", "Our team with growers in their fields.") + sec(gallery(GAL_E), "At farmer fairs", "Farmers at the Immunity stall.", tint=True) + ganna_box()
fs += sec(f'<p class="prose">Have you used Immunity on your farm? Send us your story and photos on WhatsApp. With your permission, we will share it to help other farmers.</p><div class="btns">{btn_wa("Hello Gujarat Bio Organics, I want to share my farm story.", "Share your story")}</div>', "Share your story")
render("/farmer-stories", "Farmer Stories and Videos | Gujarat Bio Organics", "Sugarcane, potato, mango, apple, banana and other growers tell what they faced on their farms and what changed. Videos and farmer reports.",
       fs, None, [("Farmer stories", None)], "0.8")

# ---------------------------------------------------------------- knowledge
start("/knowledge")
kn = hero("Agriculture knowledge", "Plain answers on soil, crops and sustainable farming, from nearly 20 years in the field.", [("Knowledge", None)])
kn += sec('<div class="grid">' + "".join(card(f"/knowledge/{k['slug']}", k["h1"].split(":")[0], k["desc"], "Pillar guide") for k in KNOW) + "</div>", "Soil and sustainability")
kn += sec('<div class="grid two">' + card("/tools/fertilizer-dose-calculator", "Fertilizer dose calculator", "Turn your soil test N, P and K into bags of urea, DAP or SSP and MOP.", "Tool", "Open calculator") + card("/knowledge/potato-fertilizer-schedule", "Potato fertilizer schedule", "What to apply at each stage of the potato crop.", "Schedule") + "</div>", "Tools and schedules", tint=True)
kn += sec('<div class="grid two">' + card("/micronutrients", "Micronutrients and trace elements", "What zinc, boron, iron, calcium, magnesium, sulphur and other nutrients do, how to read deficiency signs and how to correct them.", "Knowledge hub", "Open the guide") + card("/micronutrients/deficiency-symptoms", "Read the leaves: deficiency symptom guide", "Old leaves or new, pattern and colour: which nutrient each sign points to.", "Guide") + "</div>", "Micronutrients")
kn += sec('<div class="grid">' + "".join(card(f"/crop-problems/{x['slug']}", cap(x["h1"]), x["desc"], CBY[x["crop"]]["name"]) for x in PROBLEMS) + "</div>", "Crop problems", tint=True)
kn += sec('<div class="grid">' + "".join(card(f"/guides/{g['slug']}", g["h1"], g["desc"], "Guide") for g in GUIDES) + '</div><div class="btns"><a class="btn btn-leaf" href="/plant-science-series">Plant Science Series</a><a class="btn btn-line" href="/articles">All articles</a></div>', "Farming guides", "New: the Plant Science Series, six guides on roots, hormones and biostimulant science by Gafar Laiya.")
render("/knowledge", "Agriculture Knowledge: Soil, Crops, Sustainability | GBO", "Guides on soil health, soil fertility, sustainable farming and the 5 Rs, crop problems and practical farming topics from Gujarat Bio Organics.",
       kn, None, [("Knowledge", None)], "0.8")

def article_page(path, basename, baseurl, x, crop=None, hero_media=None):
    start(path)
    body = hero(cap(x["h1"]), x["desc"], [(basename, baseurl), (_cr(x["h1"].split(":")[0]), None)], light=True)
    dp = DEEP.get(path, {})
    inner = (f'<div class="hook"><p class="hook-k">Reality check</p><p>{dp["hook"]}</p></div>' if dp.get("hook") else "") + answer(x["answer"])
    if path in SC_PAGES:  # direct answer first, then the reality check (27 Dec 2026)
        inner = answer(x["answer"]) + (f'<div class="hook"><p class="hook-k">Reality check</p><p>{dp["hook"]}</p></div>' if dp.get("hook") else "")
    if path in _MCTA: inner += mango_cta(path, "top")
    if dp.get("stats"): inner += '<div class="stats">' + "".join(f'<div class="stat"><b>{esc(n)}</b><span>{esc(l)}</span></div>' for n, l in dp["stats"]) + "</div>"
    _topic = _cr(x["h1"].split(":")[0], 80).lower()
    body += sec(f'<div class="prose">{inner}</div>') + help_strip(_topic, x["prods"] if x.get("prods") is not None else strip_products(x["slug"], crop), crop or "")
    inner = ""
    if x["slug"] in SERIES and path.startswith("/guides/"):
        _n = SERIES.index(x["slug"]) + 1
        inner += f'<p class="note"><strong>Part {_n} of {len(SERIES)}</strong> in the <a href="/plant-science-series">{SERIES_NAME}</a> by Gafar Laiya: plant physiology and biostimulant science, in plain language. Published 30 October 2026.</p>'
    for fn, ds in (hero_media or []): inner += media(fn, ds)
    _secs = [f"<h2>{esc(h)}</h2>" + body_of(items) for h, items in x["sections"] + dp.get("add", [])]
    if path in SC_PAGES and len(_secs) > 2: _secs.insert(2, '<div data-xl="1">' + sc_mid() + "</div>")  # product and dose box mid-page
    inner += "".join(_secs)
    if dp.get("sources"): inner += "<h2>Sources</h2><ul>" + "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in dp["sources"]) + "</ul>"
    if "__IMG__" in inner:
        inner = inner.replace("__IMG__", media("gravitropism-root-stages.webp", "Illustration of a germinating seed, a seedling and a vegetative plant, showing the root growing down and the shoot growing up at each stage", cls="diagram") + '<p class="note">Illustration of the first three crop stages: the root grows down (positive gravitropism) and the shoot grows up (negative gravitropism).</p>')
    if crop:
        c = CBY[crop]; p = PBY[c["product"]]
        inner += f'<p>See the full <a href="/crops/{crop}">{c["name"].lower()} guide</a> and <a href="/products/{p["slug"]}">{p["name"]}</a>.</p>'
    if path in _MCTA: inner += mango_cta(path, "end")
    inner += f'<p class="note">Written by Gafar Laiya, founder of {SHORT}, working with farmers since 2006. {RESULTS}</p>'
    _fq = x["faq"] + dp.get("faq", [])
    body += sec(f'<div class="prose">{inner}</div>') + (xl(sc_proof_section(3)) if path in SC_PAGES else "") + sec(faq_html(_fq), "Questions", tint=True) + x.get("extra", "") + (ganna_box() if crop == "sugarcane" else mango_box() if crop == "mango" else "") + enquiry_box(CBY[crop]["name"] if crop else "", topic=_topic)
    render(path, x["title"] if len(x["title"]) <= 66 else x["title"][:66], x["desc"], body, [faq_ld(_fq), article_ld(path, x["h1"], x["desc"], x.get("date"))] + (sc_video_ld() if path in SC_PAGES else []),
           [(basename, baseurl), (_cr(x["h1"].split(":")[0]), None)], "0.7")

_BL = {"gravitropism-and-root-growth": ["what-is-a-biostimulant", "fco-schedule-vi-biostimulants"],
       "auxin-master-regulator-of-growth": ["what-is-a-biostimulant", "kappaphycus-vs-ascophyllum-vs-sargassum"],
       "seaweed-extracts-and-plant-physiology": ["seaweed-extract-uses-in-agriculture", "kappaphycus-vs-ascophyllum-vs-sargassum"],
       "humic-acid-and-root-zone-development": ["humic-acid-uses-in-agriculture", "humic-acid-vs-fulvic-acid", "potassium-humate-vs-humic-acid"],
       "protein-hydrolysates-and-nutrient-use-efficiency": ["protein-hydrolysate-vs-amino-acid", "biostimulant-vs-fertilizer-vs-biofertilizer"],
       "biostimulants-for-salinity-and-drought-stress": ["what-is-a-biostimulant", "fco-schedule-vi-biostimulants"]}
_BLT = {"what-is-a-biostimulant": "What is a biostimulant?", "fco-schedule-vi-biostimulants": "FCO Schedule VI biostimulants in India", "kappaphycus-vs-ascophyllum-vs-sargassum": "Kappaphycus vs Ascophyllum vs Sargassum",
        "seaweed-extract-uses-in-agriculture": "Seaweed extract uses in agriculture", "humic-acid-uses-in-agriculture": "Humic acid uses in agriculture", "humic-acid-vs-fulvic-acid": "Humic acid vs fulvic acid",
        "potassium-humate-vs-humic-acid": "Potassium humate vs humic acid", "protein-hydrolysate-vs-amino-acid": "Protein hydrolysate vs amino acid", "biostimulant-vs-fertilizer-vs-biofertilizer": "Biostimulant vs fertilizer vs biofertilizer"}
_BLM = {"humic-acid-and-root-zone-development": f' | <a href="{B2B}/humic-acid-manufacturer-india">Humic acid manufacturer in India</a>',
        "seaweed-extracts-and-plant-physiology": f' | <a href="{B2B}/seaweed-extract-manufacturer-india">Seaweed extract manufacturer in India</a>',
        "protein-hydrolysates-and-nutrient-use-efficiency": f' | <a href="{B2B}/amino-acid-protein-hydrolysate-manufacturer-india">Amino acid and protein hydrolysate manufacturer in India</a>'}
def _bl(slug):
    items = "".join(f'<li><a href="{B2B}/{("" if k.startswith("fco-") else "resources/")}{k}">{_BLT[k]}</a></li>' for k in _BL[slug])
    return f'<h3 style="margin-top:1.4rem">For business buyers and formulators</h3><p class="note">Technical notes on our business site (b2b.gujaratbio.com), for manufacturers, importers and brand owners:</p><ul>{items}</ul><p class="note"><a href="{B2B}/biostimulants-manufacturer-india">Biostimulant manufacturer in India: bulk, private label and export</a>{_BLM.get(slug, "")}</p>'

for g in GUIDES:
    if g["slug"] in SERIES:
        _n = SERIES.index(g["slug"]); _g = _GB
        _nav = []
        if _n > 0: _nav.append(card(f"/guides/{SERIES[_n-1]}", _g[SERIES[_n-1]]["h1"], _g[SERIES[_n-1]]["desc"], f"Previous: Part {_n}", "Read the previous part"))
        if _n < len(SERIES) - 1: _nav.append(card(f"/guides/{SERIES[_n+1]}", _g[SERIES[_n+1]]["h1"], _g[SERIES[_n+1]]["desc"], f"Next: Part {_n+2}", "Read the next part"))
        _refs = "<ol>" + "".join(f"<li>{esc(r)}</li>" for r in g.get("refs", [])) + "</ol>" if g.get("refs") else ""
        g["extra"] = (sec(_refs + '<p class="note">These are starting points for readers who want to look at the research. Findings differ between crops, products and conditions.</p>', "Further reading") if _refs else "") + \
            sec('<div class="grid two">' + "".join(_nav) + f'</div><p class="note" style="margin-top:1rem"><a href="/plant-science-series">See all six parts of the {SERIES_NAME}</a>.</p>' + _bl(g["slug"]), "Continue the series", tint=True)

KCAT = {"soil-health": "soil", "soil-fertility": "soil", "sustainability": "organic", "potato-fertilizer-schedule": ""}
for k in KNOW:
    rel = [a for a in ARTICLES if a["cat"] == KCAT.get(k["slug"])][:6] if KCAT.get(k["slug"]) else [a for a in ARTICLES if a["crop"] == "potato"]
    k["extra"] = sec('<div class="grid">' + "".join(card(f"/articles/{a['slug']}", a["h1"], (a["desc"] or "")[:140], "Article") for a in rel) + "</div>", "Related articles") if rel else ""
    article_page(f"/knowledge/{k['slug']}", "Knowledge", "/knowledge", k, hero_media=k["media"])
start("/crop-problems")
render("/crop-problems", "Crop Problems: Causes, Signs and What to Do | GBO",
       "Plain guides to common crop problems: apple root rot, mango fruit drop and alternate bearing, sugarcane poor germination, small potatoes and citrus dieback.",
       hero("Crop problems", "What you see in the field, why it happens, and what growers can do.", [("Knowledge", "/knowledge"), ("Crop problems", None)])
       + sec('<div class="grid">' + "".join(card(f"/crop-problems/{x['slug']}", cap(x["h1"]), x["answer"][:150].rsplit(" ", 1)[0] + "...", CBY[x["crop"]]["name"]) for x in PROBLEMS) + "</div>")
       + enquiry_box(), None, [("Knowledge", "/knowledge"), ("Crop problems", None)], "0.8")
for x in PROBLEMS: article_page(f"/crop-problems/{x['slug']}", "Crop problems", "/crop-problems", x, x["crop"], [(f"problem-{x['slug']}.webp", f"Clear field photo showing {x['h1'].split(':')[0].lower()}")])
exec(open(os.path.join(ROOT, "micro_build.py"), encoding="utf-8").read())
exec(open(os.path.join(ROOT, "topics_build.py"), encoding="utf-8").read())  # topic hubs (content_topics.py)
start("/guides")
render("/guides", "Farming Guides: Biostimulants, Compost, Soil Tests | GBO",
       "Plain farming guides from Gujarat Bio Organics: biostimulants, tired soil, compost and humic acid, and how to take a soil sample.",
       hero("Farming guides", "Plain answers to the questions farmers ask us most.", [("Knowledge", "/knowledge"), ("Guides", None)]) + sec('<p class="answer">New: the <a href="/plant-science-series">Plant Science Series</a>, six guides on roots, plant hormones and biostimulant science by Gafar Laiya.</p>')
       + TOPIC_CHIPS + sec('<div class="grid">' + "".join(card(f"/guides/{g['slug']}", g["h1"], g["desc"], "Guide") for g in GUIDES) + "</div>") + enquiry_box(), None, [("Knowledge", "/knowledge"), ("Guides", None)], "0.7")
_B2BL = {  # topic guides -> matching business pages on b2b (keyword anchors, one short block)
    "which-biofertilizers-to-use": [("biofertilisers-manufacturer-india", "Biofertiliser manufacturer in India: bulk, private label and export"), ("resources/types-of-biofertilizers", "Types of biofertilizers and what each one does")],
    "compost-and-humic-acid": [("humic-acid-manufacturer-india", "Humic acid manufacturer in India: powder, granules and liquid"), ("resources/humic-acid-uses-in-agriculture", "Humic acid uses in agriculture")],
    "humic-acid-and-root-zone-development": [("humic-acid-manufacturer-india", "Humic acid manufacturer in India: powder, granules and liquid")],
    "seaweed-extracts-and-plant-physiology": [("seaweed-extract-manufacturer-india", "Seaweed extract manufacturer in India: liquid, powder and granules")],
    "protein-hydrolysates-and-nutrient-use-efficiency": [("amino-acid-protein-hydrolysate-manufacturer-india", "Amino acid and protein hydrolysate manufacturer in India")],
    "organic-alternative-to-dap": [("organic-fertilizer-manufacturer-india", "Organic fertilizer manufacturer in India")],
    "dap-shortage-what-to-use-instead": [("organic-fertilizer-manufacturer-india", "Organic fertilizer manufacturer in India")],
    "farming-without-dap": [("organic-fertilizer-manufacturer-india", "Organic fertilizer manufacturer in India")],
}
for g in GUIDES:
    _l = _B2BL.get(g["slug"])
    if _l and "For business buyers" not in g.get("extra", "") and "Business buyers" not in g.get("extra", ""):
        g["extra"] = g.get("extra", "") + sec('<p class="note">For manufacturers, importers, dealers and brand owners, our business site has the matching pages:</p><ul>' + "".join(f'<li><a href="{B2B}/{k}">{t}</a></li>' for k, t in _l) + "</ul>", "For business buyers", tint=True)
for g in GUIDES: article_page(f"/guides/{g['slug']}", "Guides", "/guides", g)

start("/plant-science-series")
_hub = hero(SERIES_NAME, "Six plain-language guides on how plants grow and how biostimulants fit in, written by Gafar Laiya.", [("Knowledge", "/knowledge"), (SERIES_NAME, None)], light=True)
_hub += sec('<div class="prose"><p class="answer">Good farming advice starts with understanding the plant. This series explains the science behind root growth, plant hormones, seaweed extracts, humic substances, protein hydrolysates and stress tolerance, and then turns it into what a grower can check and do in the field.</p>'
            '<p>Each part is written to be accurate and honest: what the research reports, what it does not show, and what to test on your own farm. We do not promise yields. We want growers, students, advisers and buyers to understand biostimulants well enough to judge any product, including ours.</p></div>')
_hub += sec('<div class="grid">' + "".join(card(f"/guides/{x}", _GB[x]["h1"], _GB[x]["desc"], f"Part {i+1} of {len(SERIES)}", "Read this part") for i, x in enumerate(SERIES)) + "</div>", "The six parts", tint=True)
_hub += sec(f'<div class="prose"><p class="note">Written by Gafar Laiya, founder of {SHORT}, working with farmers since 2006. {RESULTS}</p>'
            '<p>Have a question the series does not answer? <a href="/enquiry">Send us your crop, stage and what you see</a>. Related: <a href="/guides/what-are-biostimulants">what are biostimulants</a>, <a href="/guides/compost-and-humic-acid">compost and humic acid</a>.</p></div>')
render("/plant-science-series", "Plant Science Series: Roots, Auxin, Biostimulants | GBO", "Six plain guides by Gafar Laiya on plant physiology and biostimulant science: gravitropism, auxin, seaweed extracts, humic acid, protein hydrolysates, salinity and drought.",
       _hub, [{"@context": "https://schema.org", "@type": "ItemList", "name": SERIES_NAME, "itemListElement": [{"@type": "ListItem", "position": i+1, "url": SITE + f"/guides/{x}", "name": _GB[x]["h1"]} for i, x in enumerate(SERIES)]}],
       [("Knowledge", "/knowledge"), (SERIES_NAME, None)], "0.8")

# ---------------------------------------------------------------- tools: fertilizer dose calculator
start("/tools/fertilizer-dose-calculator")
cf = f"""<form class="form" id="calc" onsubmit="return false">
<div><label for="cn">Nitrogen (N) needed, kg per acre</label><input id="cn" type="number" min="0" step="any" value="50" inputmode="decimal"></div>
<div><label for="cp">Phosphorus (P2O5) needed, kg per acre</label><input id="cp" type="number" min="0" step="any" value="25" inputmode="decimal"></div>
<div><label for="ck">Potash (K2O) needed, kg per acre</label><input id="ck" type="number" min="0" step="any" value="25" inputmode="decimal"></div>
<div><label for="ca">Area in acres</label><input id="ca" type="number" min="0" step="any" value="1" inputmode="decimal"></div>
<div><label for="cs">Phosphorus source</label><select id="cs"><option value="dap">DAP</option><option value="ssp">SSP</option></select></div></form>
<table class="packs" style="max-width:620px;margin-top:18px"><thead><tr><th>Fertilizer</th><th>Total</th><th>Bags</th></tr></thead><tbody id="cout"></tbody></table>
<p class="note">Fertilizer bags: urea 45 kg, DAP, SSP and MOP 50 kg. Nutrient contents used: urea 46% N; DAP 18% N and 46% P2O5; SSP 16% P2O5; MOP 60% K2O.</p>"""
ct = hero("Fertilizer dose calculator", "Turn your soil test recommendation (kg of N, P and K per acre) into kilos and bags of urea, DAP or SSP, and MOP.", [("Knowledge", "/knowledge"), ("Fertilizer dose calculator", None)], light=True)
ct += sec(f'<div class="grid two"><div>{cf}</div><div class="prose"><h3>How to use it</h3><ol><li>Take the N, P2O5 and K2O recommendation from your soil test report or soil health card.</li><li>Enter the amounts per acre and your area.</li><li>Choose DAP or SSP for phosphorus. With DAP, the nitrogen it supplies is subtracted from the urea.</li></ol>'
          f'<p>This calculator only converts nutrients into fertilizer weights. It does not decide how much your crop needs; that comes from a soil test and your crop stage. <a href="/guides/how-to-take-a-soil-sample">How to take a soil sample</a>.</p></div></div>')
ct += sec('<p class="prose">Growing sugarcane? Read the <a href="/crops/sugarcane">sugarcane farming guide</a> and <a href="/guides/sugarcane-ratoon-management">sugarcane ratoon management</a>.</p>'
          + f'<div class="grid two" style="margin-top:14px">{pcard(PBY["immunity-sugarcane-special"])}{pcard(PBY["immunity-granules"])}</div>'
          + f'<div class="btns" style="margin-top:14px">{btn_wa("Hello Gujarat Bio Organics, I used your fertilizer dose calculator. My crop: __ Area: __ acres. I am sending my soil test report.", "WhatsApp a photo")}{btn_enq("Send enquiry")}</div>',
          "Get the right product for your crop", "Send a photo of your crop on WhatsApp. Our team replies with what to check, which product suits and where to buy it near you.")
ct += sec('<div class="prose"><p>Each row shows how much of the fertilizer supplies 10 kg of the nutrient on one acre. Multiply by your soil test figure: for 25 kg P2O5 per acre, that is about 54 kg DAP or about 156 kg SSP.</p></div>'
          '<table class="packs" style="max-width:720px"><thead><tr><th>Fertilizer</th><th>Nutrient content</th><th>Fertilizer for 10 kg nutrient per acre</th><th>Also supplies</th></tr></thead><tbody>'
          '<tr><td>Urea</td><td>46% N</td><td>about 22 kg</td><td>None</td></tr>'
          '<tr><td>DAP</td><td>46% P2O5</td><td>about 22 kg</td><td>about 4 kg N</td></tr>'
          '<tr><td>SSP</td><td>16% P2O5</td><td>about 62 kg</td><td>Sulphur and calcium</td></tr>'
          '<tr><td>MOP</td><td>60% K2O</td><td>about 17 kg</td><td>None</td></tr></tbody></table>'
          '<p class="note">How much nitrogen, phosphorus and potash a crop needs per acre comes from your soil test and crop stage, not from this table.</p>', "SSP, DAP, MOP and urea dose per acre: quick conversion")
ct += enquiry_box(title="Want a programme for your crop?")
render("/tools/fertilizer-dose-calculator", "Fertilizer Dose Calculator: Urea, DAP, SSP, MOP Bags | GBO",
       "Free fertilizer dose calculator: convert your soil test N, P and K per acre into kilos and bags of urea, DAP or SSP, and MOP for your area.",
       ct, [{"@context": "https://schema.org", "@type": "WebApplication", "name": "Fertilizer dose calculator", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}}],
       [("Knowledge", "/knowledge"), ("Fertilizer dose calculator", None)], "0.6")

# ---------------------------------------------------------------- articles (moved from the old website)
ACAT = [("biostimulants", "Seaweed, humic, amino and other biostimulants"), ("horticulture", "Fruit, vegetable and plantation crops"), ("problems", "Crop problems and symptoms"),
        ("soil", "Soil health"), ("compost", "Compost"), ("crops", "Crop guides"), ("organic", "Organic and sustainable farming")]
ARTICLES.sort(key=lambda a: a.get("date", "2000-01-01"), reverse=True)   # newest first
def _inline(x):  # escape, then allow [text](url) links and **bold**
    x = esc(x)
    x = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", x)
    return re.sub(r"\[([^\]]+)\]\(((?:https?://|/)[^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + ("" if m.group(2).startswith("/") else ' rel="noopener" target="_blank"') + f">{m.group(1)}</a>", x)
def _table(b):
    rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in b.strip().split("\n") if not re.fullmatch(r"\|?[\s:|-]+\|?", r.strip())]
    return '<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{_inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table></div>"
def md_html(t):
    out, ul_open = [], False
    for b in t.split("\n\n"):
        b = b.strip()
        if b.startswith("- "):
            if not ul_open: out.append("<ul>"); ul_open = True
            for li in b.split("\n- "): out.append(f"<li>{_inline(li.lstrip('- '))}</li>")
            continue
        if ul_open: out.append("</ul>"); ul_open = False
        m = re.match(r"^(#{2,4}) (.*)", b)
        if m: lvl = min(len(m.group(1)), 3); out.append(f"<h{lvl}>{esc(m.group(2))}</h{lvl}>")
        elif b.startswith("|"): out.append(_table(b))
        else: out.append(f"<p>{_inline(b)}</p>")
    if ul_open: out.append("</ul>")
    return "".join(out)
TOPIC_HUB = {
 "organic": dict(
   title="Organic Farming: Start Here, Guides and Articles | GBO",
   desc="Learn what organic farming is and is not: the IFOAM principles, India's NPOP standard, conversion, compost, soil and pest management, with articles and guides.",
   h1="Organic and sustainable farming", lead="What organic farming is, what it is not, and how to move towards it step by step.",
   intro_h="Organic farming is more than 'no chemicals'",
   intro="Organic farming looks after the health of soil, plants, animals, people and the environment together. It combines tradition, innovation and science, and it is guided by four principles: health, ecology, fairness and care. Avoiding synthetic fertilizers and pesticides is part of it, but the aim is a living soil and a fair, healthy farm system. This section brings together our guides and articles on the meaning of organic farming, the rules, compost and soil, and the practical steps from one test plot to a whole farm.",
   start=[("/guides/what-is-organic-farming", "What is organic farming?", "The definition, the four principles, what it is not and what India's standard says about inputs."),
          ("/guides/organic-vs-natural-farming", "Organic vs natural farming", "Inputs, certification, conversion period and markets side by side."),
          ("/guides/how-to-start-composting", "How to start composting", "The base of an organic farm: materials, moisture, turning and when compost is ready."),
          ("/guides/biological-pest-and-disease-control", "Biological pest and disease control", "Prevention first, then the biological tools that fit it."),
          ("/guides/reduce-chemical-fertilizer-without-yield-loss", "Reduce chemical fertilizer step by step", "Test, cut what is not needed, build organic matter, and change one plot first."),
          *TOPIC_ORG_HUB_ADD]),
 "soil": dict(
   title="Soil Health: Start Here, Guides and Articles | GBO",
   desc="Soil health for Indian farmers: how to take a soil sample, organic matter, soil life, hard soil, locked phosphorus and compost, with guides and articles.",
   h1="Soil health", lead="Healthy soil is the base of every crop and of organic farming. Start with a soil test, then build organic matter and soil life.",
   intro_h="Why soil comes first",
   intro="A crop can only use what the soil can hold, release and carry to the roots. Organic matter, soil life, structure and a balanced supply of nutrients decide that, which is why soil care is the first step in organic farming and in reducing chemical fertilizer. This section collects our guides and articles on soil sampling and testing, compost and humic substances, soil microbes, hard and compacted soil, and locked phosphorus.",
   start=[("/guides/how-to-take-a-soil-sample", "How to take a soil sample", "A correct sample is the first step to a useful soil test."),
          ("/guides/soil-microbial-activity", "Soil microbial activity", "The living side of soil and what keeps it active."),
          ("/guides/compost-and-humic-acid", "Compost and humic acid", "How organic matter and humic substances work together."),
          ("/guides/hard-compact-soil", "Hard and compact soil", "Why soil hardens and how to loosen it over time."),
          ("/guides/free-locked-phosphorus-in-soil", "Free locked phosphorus in soil", "Why phosphorus applied year after year can stay locked in the soil."),
          ("/guides/what-is-organic-farming", "What is organic farming?", "How soil health sits at the centre of the organic principles.")]),
}
start("/articles")
ah = hero("Articles", f"{len(ARTICLES)} articles on soil, compost, crops and sustainable farming by Gafar Laiya and the Gujarat Bio Organics team, in English and Hindi.", [("Knowledge", "/knowledge"), ("Articles", None)])
ah += sec('<div class="chips">' + "".join(f'<a href="#{c}">{esc(t)}</a>' for c, t in ACAT) + '</div>')
def _acard(a): return card(f"/articles/{a['slug']}", a["h1"], (a["desc"] or a["body"][:150])[:160], "Hindi" if a["lang"] == "hi" else "English")
for i, (c, t) in enumerate(ACAT):
    items = [a for a in ARTICLES if a["cat"] == c]
    if not items: continue
    more = f'<div class="btns"><a class="btn btn-line" href="/articles/topic/{c}">All {len(items)} articles: {esc(t.lower())}</a></div>' if len(items) > 12 else ""
    ah += sec('<div class="grid">' + "".join(_acard(a) for a in items[:12]) + "</div>" + more, t, tint=(i % 2 == 0), id=c)
    if len(items) > 12:
        start(f"/articles/topic/{c}")
        ti = TOPIC_HUB.get(c)
        start_here = ""
        if ti:
            start_here = (sec("<p class=\"prose\">" + ti["intro"] + "</p>", ti["intro_h"]) +
                          sec('<div class="grid">' + "".join(card(u, n, d, "Start here") for u, n, d in ti["start"]) + "</div>", "Start here", tint=True))
        render(f"/articles/topic/{c}", ti["title"] if ti else f"{t} | Articles | GBO"[:66], ti["desc"] if ti else f"All Gujarat Bio Organics articles on {t.lower()}, newest first.",
               hero(ti["h1"] if ti else t, ti["lead"] if ti else f"{len(items)} articles, newest first.", [("Articles", "/articles"), (t, None)]) + start_here + sec('<div class="grid">' + "".join(_acard(a) for a in items) + "</div>", f"All {len(items)} articles, newest first" if ti else None),
               None, [("Articles", "/articles"), (t, None)], "0.7" if ti else "0.5")
        start("/articles")
render("/articles", "Farming Articles: Soil, Compost, Crops, Organic | GBO", "Articles on soil health, composting, crop problems and sustainable farming from Gujarat Bio Organics, in English and Hindi.",
       ah, None, [("Knowledge", "/knowledge"), ("Articles", None)], "0.7")
# Farmer stories come only from the owner's sheet (GBO Farmer Stories), and only with his "Ready to publish" and the farmer's agreement.
STORIES = [x for x in json.load(open(os.path.join(ROOT, "content_farmer_stories.json"), encoding="utf-8")) if x.get("status") == "Ready to publish" and x.get("consent") == "Yes"]
def _stories_html(crop):
    items = [x for x in STORIES if crop and x["crop"] == crop][:2]
    if not items: return ""
    return "<h2>What farmers told us</h2>" + "".join(f'<blockquote class="quote"><p>{esc(x["quote"])}</p><cite>{esc(x["name"])}</cite><span class="tag">{esc(x["place"])}</span></blockquote>' for x in items) + "<p class=\"note\">One farmer's experience, not a promise; results vary with soil, water, weather and management.</p>"
def _product_box(a):
    b = a["product_box"]; p = PBY[b["product"]]
    return (f'<h2>Where Immunity fits</h2><div class="quote"><p><strong><a href="/products/{p["slug"]}">{esc(p["name"])}</a></strong></p><p>Made for:</p><ul class="ticks">' + "".join(f"<li>{esc(m)}</li>" for m in p["made_for"])
            + f'</ul><p>The right amount and timing depend on your crop, its stage and your soil. Every pack carries the label dose.</p><p>{esc(b["note"])}</p><p class="note">Made at our own plant at GIDC Shihor, Bhavnagar. We have worked with farmers since 2006.</p></div>')
def _art_body(a):
    if not a.get("product_box"): return md_html(a["body"]) + _stories_html(a["crop"] if a.get("answer") else "")
    main, _, last = a["body"].rstrip().rpartition("\n\n")   # the last block is the piece's one call to action, so the box goes just above it
    return md_html(main) + _product_box(a) + _stories_html(a["product_box"].get("story_crop") or a["crop"]) + md_html(last)
# "In short" answers for the busiest articles that had none, restating only what each article itself says (31 Dec 2026).
# Kept apart from the article's "answer" field so no other block (such as farmer stories) switches on.
IN_SHORT = {
    "mastering-neem-optimal-dosage-timing-and-application-techniques-for": "Neem works mainly through azadirachtin, which stops pests from feeding and disrupts their growth and breeding. It is used as a foliar spray or a soil drench. Spraying in the morning lets it dry on the leaves; in hot areas, evening spraying keeps it from evaporating fast.",
    "traditional-wisdom-meets-modern-science-rediscovering-ancient-organic-practices": "Traditional Indian farming kept soil fertile with crop rotation, intercropping (such as legumes with cereals) and organic matter like compost and green manure. Modern agronomy research is now studying why these practices work.",
    "maximizing-potato-tuber-production-understanding-causes-and-solutions": "How many tubers a potato plant sets depends on its health: a balanced supply of nitrogen, phosphorus, potassium and micronutrients, enough water, and pest control. Too much fertilizer can also upset the nutrient balance, and mulching helps keep soil moisture and temperature right for tubers.",
}
for a in ARTICLES:
    path = f"/articles/{a['slug']}"; start(path)
    # Read next: the next 3 articles in the same topic, wrapping round, so every article
    # gets links from its neighbours and none is left with a single link (Ahrefs audit, 31 Dec 2026).
    _same = [x for x in ARTICLES if x["cat"] == a["cat"]]
    _i = _same.index(a); _ring = _same[_i + 1:] + _same[:_i]
    rel = _ring[:3]
    if a["crop"] and a["crop"] in CBY:
        _c = CBY[a["crop"]]; _p = PBY[_c["product"]]
        see = f'<p class="answer">See also: <a href="/crops/{_c["slug"]}">{_c["name"]} guide</a> and <a href="/products/{_p["slug"]}">{esc(_p["name"])}</a>.</p>'
    else:
        _u, _t = CAT_PAGE[a["cat"]]; see = f'<p class="answer">See also: <a href="{_u}">{_t}</a> and <a href="/products">the Immunity range</a>.</p>'
    body = hero(a["h1"], a["desc"] or "", [("Articles", "/articles"), (_cr(a["h1"]), None)], light=True)
    _ans = f'<p class="answer">{esc(a["answer"])}</p>' if a.get("answer") else (f'<p class="answer"><b>In short:</b> {esc(IN_SHORT[a["slug"]])}</p>' if a["slug"] in IN_SHORT else "")
    _dt = f'<p class="note">Updated {esc(a["date"])}</p>' if a.get("date") else ""
    _src = ('<h2>Sources</h2><ul>' + "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in a["sources"]) + "</ul>") if a.get("sources") else ""
    _fig = (f'<figure class="art-fig"><img src="{esc(a["image"])}" alt="{esc(a.get("image_alt") or a["h1"])}" width="1200" height="675" loading="eager"><figcaption>Illustration</figcaption></figure>') if a.get("image") else ""
    body += sec(f'<div class="prose">{_fig}{_ans}{_dt}{see}{_art_body(a)}{_src}<p class="note">By Gafar Laiya, founder of {SHORT}, working with farmers since 2006. {RESULTS}</p></div>')
    if a.get("faq"): body += sec(faq_html(a["faq"]), "Questions farmers ask")
    body += sec('<div class="grid">' + "".join(card(f"/articles/{x['slug']}", x["h1"], (x["desc"] or "")[:140], "Read next") for x in rel) + "</div>", "Read next", tint=True) + enquiry_box()
    t = a["title"] if len(a["title"]) <= 66 else a["title"][:63].rsplit(" ", 1)[0] + "..."
    _ld = [article_ld(path, a["h1"], a["desc"] or a["h1"], a.get("date"))] + ([faq_ld(a["faq"])] if a.get("faq") else [])
    render(path, t, (a["desc"] or a["h1"])[:160], body, _ld, [("Articles", "/articles"), (_cr(a["h1"]), None)], "0.6", a["lang"], og=a.get("image"))

# ---------------------------------------------------------------- about / story / impact / quality / factory
start("/about")
about = hero("About Gujarat Bio Organics", "Working with farmers since 2006. Biostimulants, biofertilizers and organic fertilizers, made in Bhavnagar, Gujarat.", [("About", None)],
             side=media("about-factory-front.webp", "Front of our factory in Shihor, Bhavnagar with the company name board"))
about += sec(f'''<div class="prose"><p>{SHORT} is an organic fertilizer and bio fertilizer manufacturer in Gujarat, and one of the fertilizer manufacturing companies of Bhavnagar district, with its own factory in Shihor.</p><p>{SHORT} started in 2006 in Bhavnagar, Gujarat. From the beginning the work has been on real farms: walking fields with growers, finding out why a crop was failing, and building formulas that solve those problems.</p>
<p>That work led to the Immunity range: Specials for 20 crops, formulas for all crops, 11 biofertilizers and soil granules.</p>
<h2>What we make</h2>{ul(["Biostimulants, our main line: humic and fulvic acid, seaweed extracts, amino acids and protein hydrolysates", "Biofertilizers: nitrogen fixers, phosphate, potash and zinc solubilisers, mycorrhiza and consortia", "Organic fertilizers and the Immunity crop formulas"])}
<h2>How we make it</h2><p>Everything is made at our own factory in Shihor, Bhavnagar. Nearly 20 years of field work have taught us which raw materials work. We extract them in-house without harsh chemicals, very high pH or heat, because the helpful substances in humus and seaweed are fragile.</p>
<h2>What we believe</h2><p>We want to make farming free of hazardous chemicals and make sustainable food growing easier for the generations to come.</p>
<h2>Founder</h2><p>Gafar Laiya founded {SHORT} and leads its product development and farmer programmes. He writes many of the guides on this site.</p>
<h2>Company details</h2><p>{NAME}<br>Factory: {FACTORY}<br>Registered office: {REGOFF}<br>CIN {CIN}</p>
<h2 id="this-website">About this website</h2><p>{OWNER_LINE} The content is written by Gafar Laiya, founder, and the Gujarat Bio Organics team from our field work with farmers since 2006. Crop guides give general guidance; farmer experiences are their own reports. If you see a mistake, write to <a href="mailto:{MAIL}">{MAIL}</a> and we will correct it. See also <a href="/our-websites">our other websites</a>, <a href="/terms">terms</a> and <a href="/privacy-policy">privacy policy</a>.</p>
<h2>More about us</h2>{"".join(f'<p><a href="{u}">{t}</a>: {d}</p>' for u, t, d in [("/quality", "Quality and approvals", "NOCs for 36 biostimulant grades and 11 biofertilizer types, and how we check every batch."), ("/factory-and-rd", "Factory and R&amp;D", "how and where our products are made."), ("/organic-fertilizer-manufacturer-gujarat", "Organic fertilizer manufacturer in Gujarat", "who we are, what we make and who we supply."), ("/bulk-buyers", "Bulk buyers", "supply for FPOs, plantations and farm companies."), ("/contact", "Contact", "phone, WhatsApp, email and addresses.")])}</div>''')
about += sec('<div class="grid">' + media("about-founder-portrait.webp", "Portrait of Gafar Laiya, founder, in the field or at the factory") + media("about-team-group.webp", "Group photo of the Gujarat Bio Organics team at the factory")
             + media("about-company-video.mp4", "Two-minute company video: our story, factory and farmers", "video") + '</div><div class="btns"><a class="btn btn-leaf" href="/our-story">Our story since 2006</a><a class="btn btn-line" href="/our-impact">Our impact</a></div>', "Meet us", tint=True)
render("/about", "About Gujarat Bio Organics: Fertilizer Company in Gujarat", "Gujarat Bio Organics has worked with farmers since 2006 and makes biostimulants, biofertilizers and organic fertilizers at its own factory in Shihor, Bhavnagar, Gujarat.",
       about, [ORG], [("About", None)], "0.8")

start("/our-story")
tl = '<ol class="timeline">' + "".join(f'<li><div class="yr">{esc(y)}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></li>' for y, t, d in STORY) + "</ol>"
st = hero("Our story: nearly 20 years on Indian farms", "From one company in Bhavnagar in 2006 to an Immunity range for 20 crops, every step came from a problem farmers brought to us.", [("About", "/about"), ("Our story", None)])
st += sec(f'<div class="hero-grid"><div>{tl}</div><div>{media("story-2006-early-days.webp", "Old photo from the early years: first products, first factory or first field visits")}{media("story-field-work-collage.webp", "Collage of field visits across crops and states over the years")}</div></div>', "The journey")
st += sec('<div class="grid">' + media("story-video-20-years.mp4", "Video: 20 years in the field, told by Gafar Laiya with old photos and farmer clips", "video")
          + media("story-sugarcane-south-gujarat.webp", "Photo from the sugarcane work in South Gujarat") + media("story-apple-himachal.webp", "Photo from the apple orchards in Himachal Pradesh") + "</div>", "Moments from the field", tint=True)
st += sec(gallery(GAL_F[8:] + GAL_E[:8]), "From the field and farmer fairs")
st += enquiry_box(title="Talk to us")
render("/our-story", "Our Story Since 2006 | Gujarat Bio Organics", "Gujarat Bio Organics' journey since 2006: from field work with sugarcane, apple, potato, mango and banana growers to the Immunity range for 20 crops.",
       st, [article_ld("/our-story", "Our Story Since 2006 | Gujarat Bio Organics", "Gujarat Bio Organics' journey since 2006: from field work with sugarcane, apple, potato, mango and banana growers to the Immunity range for 20 crops.")], [("About", "/about"), ("Our story", None)], "0.7")

REACH_TBL = T(["Region", "Crops we serve"], [
    ["Gujarat and Madhya Pradesh", "Cotton, groundnut, castor, cumin, coriander, mustard, wheat, paddy, sugarcane, potato, onion, garlic, chilli, vegetables, elephant foot yam (suran), mango, sapota (chikoo), guava, lemon and coconut"],
    ["Maharashtra and Karnataka", "Pomegranate, banana, chilli and grapes"],
    ["Andhra Pradesh and Telangana", "Cotton, chilli and banana"],
    ["Punjab and Haryana", "Potato, paddy, wheat, sugarcane and peas"],
    ["Rajasthan and Haryana", "Citrus and cotton"],
    ["Himachal Pradesh", "Apple, peas and tomato"],
    ["Jammu and Kashmir", "Apple"],
    ["Assam and Darjeeling", "Tea"],
    ["Tamil Nadu, Karnataka and Kerala", "Banana, coconut and cardamom"]])
start("/our-impact")
im = hero("Our impact", "Healthier soil. Fewer hazardous chemicals. More food from the same land.", [("About", "/about"), ("Our impact", None)],
          side=media("impact-hero-healthy-field.webp", "Wide photo of a thriving field with the farmer family, showing healthy crop and soil"))
im += sec(f'''<div class="prose"><p>Since 2006, Gujarat Bio Organics has worked with farmers from Kashmir to Kanyakumari: from the apple orchards of Himachal Pradesh and Kashmir to the tea estates of Assam and West Bengal, and from the mango orchards of Gujarat to the banana, coconut and cardamom farms of the south.</p>
<div class="btns">{btn_wa("નમસ્તે, મારે આંબાના પાક વિશે માહિતી જોઈએ છે.", "Mango grower? WhatsApp us")}<a class="btn btn-leaf" href="{MANGO}/check/?utm_source=gujaratbio_www&amp;utm_medium=impact&amp;utm_campaign=mango_check" rel="noopener">Free mango orchard check</a><a class="btn btn-line" href="{B2B}/?utm_source=gujaratbio_www&amp;utm_medium=impact&amp;utm_campaign=b2b">Bulk, OEM and export</a></div></div>''')
im += sec('<div class="stats">' + "".join(f'<div class="stat"><b>{a}</b>{esc(b)}</div>' for a, b in [("2006", "Working with farmers since"), ("20", "Crops served by the Immunity range"), ("Lakhs", "Farmers served across India"), ("5,000+", "Farmer testimonials"), ("Kashmir to Kanyakumari", "From apple orchards to coconut and cardamom farms")]) + "</div>")
im += sec(f'''<div class="prose"><div class="hook"><p class="hook-k">What we believe</p><p>{esc(IMPACT_BELIEF)}</p><p class="note">Gafar Laiya, founder, {SHORT}</p></div>
<h2>Why we started</h2><p>When our founder, Gafar Laiya, started nearly 20 years ago, it was with one idea: a world where every human being gets sufficient food, free from hazardous chemical residues, and where the farmer gets good yields without harming the soil, nature, the environment or biodiversity.</p>
<p>Every living organism has the right to co-exist. The ill effects of climate change must not take away our food and our life.</p>
<p>That is why Immunity products are made without hazardous chemicals that could harm soil, animals, aquatic life or the environment. They are made to protect soil life, structure and texture, and to help farmers lower their dependence on chemicals year by year.</p></div>''')
im += sec('''<div class="grid two"><div class="prose"><h3>Eliminate hunger</h3><p>Food security starts with soil. By rebuilding soil life and helping crops use nutrients well, farmers can keep producing food from the same land, season after season.</p></div>
<div class="prose"><h3>Healthier soil</h3><p>Every Immunity formula is made to work with living soil, from root to fruit. Our biofertilizers add helpful microbes and our granules improve soil structure.</p></div>
<div class="prose"><h3>Fewer hazardous chemicals</h3><p>Our mission is to make farming free of hazardous chemicals. Healthier crops on healthier soil need less rescue spraying.</p></div>
<div class="prose"><h3>Farmers' income</h3><p>Many of our formulas came from growers who were no longer breaking even. Our work is judged by whether the farm pays, as farmers themselves report.</p></div></div>''', "What we work for", tint=True)
IMPACT_VOICES = [("Has used Immunity Mango Special and Immunity Gold in his orchard for 15 years, and his income from it has grown year after year.", "Salim Bhai Juma", "Mango grower, Gir Gadhada, Gujarat. Reported to us"),
                 ("Kept urea at about 2 to 2.5 bags where farmers around her might use 3 or 4, using Immunity Granules, Sugarcane Special and Gold. Her leaves were still green at harvest.", "Falguniben Patel", "Sugarcane grower, Nani Chovisi, Navsari. Farmer reported"),
                 TEA_QUOTE]
im += sec('<div class="grid">' + "".join(quote_card(*v) for v in IMPACT_VOICES) + "</div>"
          + '<div class="grid">' + media("impact-before-after-soil.webp", "Before and after photo of the same field or soil after a season of soil care") + media("impact-farmer-family.webp", "Farmer family with their harvest")
          + media("impact-video.mp4", "Short video on soil health and food security, with farmers speaking", "video") + f'</div><p class="note" style="margin-top:14px">{RESULTS} More in <a href="/farmer-stories">farmer stories</a>.</p>', "Impact on the ground")
im += sec(f'<p class="prose">{esc("Since 2006, lakhs of farmers from Kashmir to Kanyakumari have used Immunity products on almost every crop: from the mango farms around Somnath to the apple orchards of Himachal Pradesh and Kashmir, the tea estates of Assam and Darjeeling, and the banana, coconut and cardamom farms of Tamil Nadu, Karnataka and Kerala.")}</p>' + body_of([REACH_TBL]), "Farmers we serve", id="reach", tint=True)
im += sec('<div class="grid">' + "".join(card(f"/our-impact/{x['slug']}", x["card"], x["desc"], "Our impact", "Read more") for x in IMPACT) + "</div>", "Our work, topic by topic")
im += sec('''<div class="prose"><p>The market for organic inputs, biofertilizers and biostimulants is crowded, and many cheap powders are sold with little behind them in the field. What matters is what happens on the farm: protecting soil, the environment and human health, and lowering chemical dependence year after year while the soil gets more fertile.</p>
<p>Immunity products are built for the field. Many farmers have stayed with them for years, in some orchards for 15 years and more. Before you buy any biostimulant, ask which Schedule VI grade it is and for proof of approval; ours are on <a href="/quality">quality and approvals</a>.</p></div>''', "Why farmers stay with Immunity", tint=True)
im += sec(f'''<div class="grid two"><div class="prose"><h3>Farmers</h3><p>WhatsApp or call {PHONE}. Mango growers can also try the <a href="{MANGO}/check/?utm_source=gujaratbio_www&amp;utm_medium=impact&amp;utm_campaign=mango_check" rel="noopener">free mango orchard check</a>.</p><div class="btns">{btn_wa("Hello Gujarat Bio Organics, I need help with my crop.")}{btn_call()}</div></div>
<div class="prose"><h3>Business buyers</h3><p>For private label, bulk, OEM and export supply, see <a href="{B2B}/?utm_source=gujaratbio_www&amp;utm_medium=impact&amp;utm_campaign=b2b">b2b.gujaratbio.com</a>. Genuine business buyers can ask for free samples; the buyer pays the freight.</p><div class="btns">{btn_wa("Hello, I am a business buyer interested in bulk, private label, OEM or export supply.", "WhatsApp for bulk orders")}</div></div></div>''', "Talk to us")
im += sec('<div class="grid">' + "".join(card(f"/knowledge/{k['slug']}", k["h1"].split(":")[0], k["desc"], "Read", "Read the full guide") for k in KNOW) + "</div>", "Learn more", tint=True)
render("/our-impact", "Our Impact: Soil Health, Food Security, Fewer Chemicals | GBO", "How Gujarat Bio Organics works for healthier soil, fewer hazardous chemicals, better farm income and food security.",
       im, None, [("About", "/about"), ("Our impact", None)], "0.6")

for _ip in IMPACT:
    _p = f"/our-impact/{_ip['slug']}"
    start(_p)
    _b = hero(_ip["h1"], _ip["lead"], [("About", "/about"), ("Our impact", "/our-impact"), (_cr(_ip["card"]), None)])
    _h = answer(_ip["answer"]) + "".join(f"<h2>{esc(t)}</h2>" + body_of(items) for t, items in _ip["sections"])
    if _ip["voice"]: _h += "<h2>In a farmer's words</h2>" + _ip["voice"]
    _h += f'<p class="note">{RESULTS}</p>'
    _h += "<h2>Sources</h2><ul>" + "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in _ip["sources"]) + "</ul>"
    _b += sec(f'<div class="prose">{_h}</div>')
    _b += sec(faq_html(_ip["faq"]), "Questions people ask", tint=True)
    _b += sec('<div class="grid">' + "".join(card(f"/our-impact/{x['slug']}", x["card"], x["desc"], "Our impact", "Read more") for x in IMPACT if x is not _ip) + "</div>", "More on our impact")
    _b += sec(f'<div class="prose">{_WA}<div class="btns">{btn_wa("Hello, I read your Our impact page and have a question about my crop.", "Send a photo on WhatsApp")}<a class="btn btn-line" href="/our-impact">Back to Our impact</a></div></div>', tint=True)
    render(_p, _ip["title"], _ip["desc"], _b, [article_ld(_p, _ip["h1"], _ip["desc"], "2026-12-22"), faq_ld(_ip["faq"])],
           [("About", "/about"), ("Our impact", "/our-impact"), (_cr(_ip["card"]), None)], "0.6")

start("/quality")
quality = hero("Quality and approvals", "How we make and check our products, and the approvals we hold.", [("About", "/about"), ("Quality", None)], light=True)
quality += sec(f'''<div class="prose">{answer("The Directorate of Agriculture, Government of Gujarat has issued No Objection Certificates to Gujarat Bio Organics for 36 biostimulant grades listed in Schedule VI of the Fertiliser Control Order and 11 biofertilizer types.")}
<h2>Why approvals matter</h2><p>Since June 2025 only biostimulants listed in Schedule VI of the Fertiliser Control Order can be sold in India. Before you buy any biostimulant, ask the seller which Schedule VI grade it is and for proof of approval.</p>
<h2>How we check quality</h2>{ul(["Raw materials chosen from nearly 20 years of field experience", "Made at our own factory in Shihor, Bhavnagar", "In-house quality control on every batch", "Third-party testing available for bulk buyers"])}
{media("quality-lab-testing.webp", "Photo of our quality control lab with a technician testing a sample")}
<p>Full grade lists and specifications are on our <a href="{B2B}/quality-compliance">business site</a>.</p></div>''')
p2_make_noc_pdf(); quality += p2_noc_section()
render("/quality", "Quality and Approvals | Gujarat Bio Organics", "Gujarat Bio Organics holds NOCs from the Directorate of Agriculture, Gujarat for 36 Schedule VI biostimulant grades and 11 biofertilizer types. How we check quality.",
       quality, None, [("About", "/about"), ("Quality", None)], "0.6")

start("/factory-and-rd")
fr = hero("Factory and R&D", "Everything we sell is made at our own factory in Shihor, Bhavnagar, Gujarat.", [("About", "/about"), ("Factory and R&D", None)],
          side=media("factory-aerial.webp", "Aerial or wide photo of the factory in Shihor"))
fr += sec(f'''<div class="grid two"><div class="prose"><h3>Our factory</h3><p>Liquid and granular production, packing from 250 mL bottles to bulk, and dispatch across India and abroad. Address: {FACTORY}.</p></div>
<div class="prose"><h3>Research and development</h3><p>Formulas are developed from field problems and tested on farms before they reach the market. Extraction is done in-house without harsh chemicals, very high pH or heat.</p></div></div>''')
fr += sec('<div class="grid">' + media("factory-liquid-line.webp", "Liquid production and bottling line") + media("factory-granules-line.webp", "Granule production line")
          + media("factory-rd-lab.webp", "R&D lab with formulation work in progress") + media("factory-packing-dispatch.webp", "Packing and dispatch area with Immunity cartons")
          + media("factory-raw-materials.webp", "Raw material store (seaweed, humus) ready for extraction") + media("factory-tour.mp4", "Two-minute factory tour video", "video") + "</div>", "Inside the factory", tint=True)
fr += sec(f'<p class="prose">Bulk, OEM and private label buyers can see grades and specifications on our <a href="{B2B}/manufacturing-facility">business site</a>.</p>')
render("/factory-and-rd", "Factory and R&D in Shihor, Bhavnagar | Gujarat Bio Organics", "Gujarat Bio Organics makes all its products at its own factory in Shihor, Bhavnagar, Gujarat, with in-house R&D and quality control.",
       fr, None, [("About", "/about"), ("Factory and R&D", None)], "0.6")

start("/organic-fertilizer-manufacturer-gujarat")
GM_FAQ = [("Is Gujarat Bio Organics a manufacturer or a trader?", "We are a manufacturer. Every Immunity product is made at our own factory in Shihor, Bhavnagar, Gujarat, by the same team that visits farms."),
          ("Where is your factory?", FACTORY + ". Bulk, OEM and dealer partners can ask to visit; contact us to arrange a time."),
          ("Which approvals do you hold?", "The Directorate of Agriculture, Government of Gujarat has issued No Objection Certificates to Gujarat Bio Organics for 36 Schedule VI biostimulant grades and 11 biofertilizer types."),
          ("Do you supply outside Gujarat?", "Yes. We dispatch across India and abroad. Farmers can order on WhatsApp, and dealers and bulk buyers can write to us directly."),
          ("Do you do OEM or private label manufacturing?", "Yes. Brands and formulators can ask for OEM and private label supply; see the OEM and private label page for how to start."),
          ("What is Immunity?", "Immunity is the brand under which Gujarat Bio Organics sells its products: crop special formulas, Immunity Gold, Immunity Granules and 11 biofertilizer types."),
          ("Do you make biofertilizers?", "Yes. We make 11 biofertilizer types, including Azotobacter, Azospirillum, Rhizobium, Acetobacter, PSB, KMB, ZSB, PSF, mycorrhiza and two consortia."),
          ("Is there a minimum order for bulk buyers?", "No. Our business site lists bulk supply with no minimum order. Our plant makes 100 KL of liquids and 2,500 t of solid products a month.")]
gm = hero("Organic fertilizer manufacturer in Gujarat", "Gujarat Bio Organics Private Limited makes organic fertilizers, biofertilizers and biostimulants at its own factory in Shihor, Bhavnagar, and supplies farmers, dealers and bulk buyers across India.", [("About", "/about"), ("Organic fertilizer manufacturer in Gujarat", None)], light=True)
gm += sec(f'''<div class="prose">{answer("Gujarat Bio Organics is an organic fertilizer, biofertilizer and biostimulant manufacturer in Bhavnagar, Gujarat. We have worked with farmers since 2006, make every product at our own factory in Shihor, and hold No Objection Certificates from the Directorate of Agriculture, Government of Gujarat for 36 Schedule VI biostimulant grades and 11 biofertilizer types.")}</div>''')
gm += sec('<div class="grid">' + "".join(f'<article class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></article>' for a, b in [
    ("Since 2006", "working with farmers in Gujarat and across India"),
    ("36 + 11", "approved biostimulant grades and biofertilizer types"),
    ("100 KL a month", "liquid production capacity"),
    ("2,500 t a month", "solid and granule production capacity")]) + "</div>", "Our factory in numbers", tint=True)
gm += sec(f'''<div class="grid two"><div class="prose"><h3>What we make</h3>{ul(["Immunity crop formulas for field crops, vegetables, fruit and plantation crops", "Immunity Granules for the soil", "Seaweed, humic acid and amino acid biostimulants", "Biofertilizers", "Pack sizes from 250 mL bottles to bulk"])}
<div class="btns"><a class="btn btn-leaf" href="/products">See all products</a><a class="btn btn-line" href="/crops">Crop guides</a></div></div>
<div class="prose"><h3>Who we supply</h3>{ul(["Farmers, directly on WhatsApp", "Agri input dealers", "FPOs, plantations, farm companies and sugar factories", "Brands and formulators for OEM and private label"])}
<div class="btns"><a class="btn btn-leaf" href="/dealers">Become a dealer</a><a class="btn btn-line" href="/bulk-buyers">Bulk buyers</a><a class="btn btn-line" href="/oem-private-label">OEM and private label</a></div></div></div>''', "What we make and who we supply")
_GM_CROP = [p for p in PRODUCTS if p.get("crop")]
_GM_BIO = [p for p in PRODUCTS if p["slug"] in ("immunity-azotobacter", "immunity-azospirillum", "immunity-rhizobium", "immunity-acetobacter", "immunity-psb", "immunity-kmb", "immunity-zsb", "immunity-psf", "immunity-mycorrhiza", "immunity-npk-consortia", "immunity-consortia")]
gm += sec(f'''<div class="prose"><p>Immunity is our brand. We make a crop special formula for each of the crops below, made around the problems growers of that crop bring to us. Each product page says what the formula is for and how to order.</p>
<ul>{"".join(f'<li><a href="/products/{p["slug"]}">{esc(p["name"])}</a></li>' for p in _GM_CROP)}</ul>
<p>For any crop there is <a href="/products/immunity-gold">Immunity Gold</a>, our general organic formula, and <a href="/products/immunity-granules">Immunity Granules</a> for the soil.</p>
<h3>Our 11 biofertilizer types</h3>
<ul>{"".join(f'<li><a href="/products/{p["slug"]}">{esc(p["name"])}</a></li>' for p in _GM_BIO)}</ul>
<p>Not sure which one fits your field? Read <a href="/guides/which-biofertilizers-to-use">which biofertilizers to use</a>.</p></div>''', "Our products by crop")
gm += sec('''<div class="prose"><p>We have made everything we sell at our own factory in Shihor since we started. That lets us control what goes into each batch.</p>
<ul class="checks"><li>Seaweed and humic substances are extracted in-house by a mild process, without harsh chemicals, very high pH or heat.</li><li>Liquid capacity is 100 KL a month and solid and granule capacity is 2,500 t a month, so dealer and bulk orders come from the same line as farmer packs.</li><li>The same team that makes the formulas walks farmers' fields, so problems we see in the field go back into the formulas.</li></ul>
<p>See <a href="/factory-and-rd">factory and R&amp;D</a> for the plant and <a href="/quality">quality and approvals</a> for the NOCs and batch checks.</p></div>''', "How we make our products", tint=True)
gm += sec(f'''<div class="prose"><p>From Bhavnagar we supply growers in Gujarat and Madhya Pradesh, Maharashtra and Karnataka, Andhra Pradesh and Telangana, Punjab, Haryana and Rajasthan, Himachal Pradesh and Jammu and Kashmir. <a href="/our-story">Our story</a> lists the crops we work on in each region.</p>
<p>For bulk, export and OEM buyers, our business site has the details: <a href="{B2B}/bulk-supply">bulk supply with no minimum order</a>, <a href="{B2B}/export">export on FOB and CIF terms from Gujarat ports</a> and <a href="{B2B}/biostimulants-manufacturer-india">our 36 biostimulant grades</a>.</p>
<p>Vishalkumar Satishbhai Patel of Ashtagam, Navsari, grows 707 sugarcane. In his own words, his harvest went from 30 to 35 t to 45 t per vigha, with lower chemical spend. This is one farmer's experience, not a promise; results vary with soil, water, weather and management. More in <a href="/farmer-stories">farmer stories</a>.</p></div>''', "Where we supply")
gm += sec(f'''<div class="prose"><p>Our address: {FACTORY}.</p>
<p>Since June 2025 only biostimulants listed in Schedule VI of the Fertiliser Control Order can be sold in India. Before you buy from any company, ask which Schedule VI grade the product is and ask for proof of approval. Read how we check every batch on our <a href="/quality">quality and approvals</a> page, and see how and where we make our products on <a href="/factory-and-rd">factory and R&amp;D</a>.</p>
<div class="btns"><a class="btn btn-wa" href="{wa("Hello, I would like to know about Gujarat Bio Organics products.")}">{WA_SVG}Message us on WhatsApp</a><a class="btn btn-line" href="/contact">Contact and visit</a></div></div>''', "Where we are", tint=True)
gm += sec(faq_html(GM_FAQ), "Questions about us")
render("/organic-fertilizer-manufacturer-gujarat", "Organic Fertilizer Manufacturer in Gujarat | Gujarat Bio Organics", "Gujarat Bio Organics makes organic fertilizer, biofertilizer and biostimulants at its own factory in Shihor, Bhavnagar. NOCs for 36 grades. Since 2006.",
       gm, [faq_ld(GM_FAQ)], [("About", "/about"), ("Organic fertilizer manufacturer in Gujarat", None)], "0.8")

# ---------------------------------------------------------------- dealers & bulk
start("/dealers")
dl = hero("Become an Immunity dealer", "Sell a range farmers ask for: Immunity formulas for 20 crops, biofertilizers and soil granules, from a manufacturer working with farmers since 2006.", [("Dealers & Bulk", None)],
          side=media("dealer-hero-shop.webp", "Agri input shop with Immunity bottles on the shelf and the dealer at the counter"))
dl += sec('<div class="grid">' + "".join(f'<article class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for t, d in DEALER_WANTS) + "</div>", "What you get as a dealer")
dl += sec('<div class="pgrid">' + "".join(pcard(p) for p in specials[:6]) + '</div><div class="btns"><a class="btn btn-line" href="/products">See the full range</a></div>', "The range you will sell", "Pack sizes from 250 mL to 5 L; granules in 8 kg bags.", tint=True)
dform = f'''<form class="form" id="enqform"><input type="hidden" name="type" value="Dealer enquiry">
<div><label for="d1">Your name</label><input id="d1" name="name" required autocomplete="name"></div>
<div><label for="d2">Shop or company name</label><input id="d2" name="shop" required></div>
<div><label for="d3">District and state</label><input id="d3" name="location" required></div>
<div><label for="d4">Phone or WhatsApp</label><input id="d4" name="phone" required inputmode="tel" autocomplete="tel"></div>
<div><label for="d5">Brands you sell now</label><input id="d5" name="current brands"></div>
<div><label for="d6">Expected monthly purchase</label><select id="d6" name="monthly volume"><option value="">Choose</option><option>Up to 50 litres</option><option>50 to 200 litres</option><option>200 to 1000 litres</option><option>More than 1000 litres</option></select></div>
<div><button class="btn btn-wa" type="submit">{WA_SVG}Send dealer enquiry on WhatsApp</button></div></form>'''
dl += sec(dform + '<p class="note">Your details are saved for our team and open in WhatsApp so you can check them before sending. See our <a href="/privacy-policy">privacy policy</a>.</p>', "Apply to become a dealer")
dl += sec('<p class="prose">Buying for an FPO, plantation or farm company instead? See <a href="/bulk-buyers">bulk buyers</a>.</p>')
dl += sec(faq_html([("What margin do dealers get?", "Dealer prices and margins are shared on enquiry and depend on volume and area."),
                    ("Is there a minimum order?", "Tell us your expected monthly purchase and we will suggest a starting order."),
                    ("Do you support dealers with marketing?", "Ask us about posters, crop leaflets, farmer videos and field demonstrations for your area.")]), "Dealer questions", tint=True)
render("/dealers", "Become an Immunity Dealer | Gujarat Bio Organics", "Become a dealer for Immunity crop formulas, biofertilizers and soil granules from Gujarat Bio Organics. Range, approvals, support and dealer enquiry.",
       dl, None, [("Dealers & Bulk", None)], "0.8")

start("/bulk-buyers")
bb = hero("Bulk buyers", "Farm companies, FPOs, plantations, government buyers and large growers: buy Immunity and our biostimulants in bulk, direct from the factory.", [("Dealers & Bulk", "/dealers"), ("Bulk buyers", None)], light=True)
bb += sec(f'''<div class="grid two"><div class="prose"><h3>Who buys in bulk</h3>{ul(["Farmer producer organisations (FPOs) and cooperatives", "Plantations, orchards and farm companies", "Sugar factories for their growers", "Government and institutional buyers", "Large growers"])}</div>
<div class="prose"><h3>What we offer</h3>{ul(["Direct factory supply, dispatch usually within a week", "Pack sizes from 1 L to 5 L, and larger packs on request", "Crop programmes and field support for your growers", "Third-party testing on request"])}</div></div>''')
bb += sec(f'<div class="grid two"><div class="prose"><h3>Manufacturer, formulator or brand?</h3><p>Need raw biostimulants, OEM manufacturing or your own private-label brand? See grades, specifications and export terms on our business site.</p><div class="btns"><a class="btn btn-leaf" href="{B2B}/bulk-supply">Bulk supply on the business site</a><a class="btn btn-line" href="/oem-private-label">OEM and private label</a></div></div>{media("bulk-dispatch-truck.webp", "Truck being loaded with Immunity cartons at the factory")}</div>', tint=True)
bb += enquiry_box(title="Send a bulk enquiry")
render("/bulk-buyers", "Bulk Buyers: FPOs, Plantations, Farm Companies | GBO", "Buy Immunity crop formulas and biostimulants in bulk direct from the factory: FPOs, plantations, sugar factories, farm companies and institutions.",
       bb, None, [("Dealers & Bulk", "/dealers"), ("Bulk buyers", None)], "0.7")

start("/oem-private-label")
op = hero("Need OEM or private label?", "We manufacture biostimulants and biofertilizers under your brand, at our factory in Shihor, Bhavnagar.", [("Dealers & Bulk", "/dealers"), ("OEM and private label", None)], light=True)
op += sec(f'''<div class="prose"><p>Brands, distributors and importers use Gujarat Bio Organics to make products under their own name: we formulate, manufacture, fill and label, and you sell.</p>
{ul(["36 biostimulant grades and 11 biofertilizer types covered by Gujarat NOCs", "Liquid, powder and granule formats", "Packs from 250 mL bottles to 1000 L IBC tanks", "Export by sea from Indian ports"])}
<p>Full details, grades and specifications are on our business site.</p><div class="btns"><a class="btn btn-leaf" href="{B2B}/private-label-oem">Private label and OEM details</a>{btn_enq("Send enquiry", "?type=OEM")}</div></div>''')
render("/oem-private-label", "OEM and Private Label Fertilizer Manufacturing | GBO", "Need OEM manufacturing or a private-label biostimulant or biofertilizer brand? Gujarat Bio Organics manufactures under your brand in Bhavnagar, Gujarat.",
       op, None, [("Dealers & Bulk", "/dealers"), ("OEM and private label", None)], "0.6")

start("/where-to-buy")
wb = hero("Where to buy Immunity", "Ask us for the nearest dealer, or order direct. We deliver across India.", [("Dealers & Bulk", "/dealers"), ("Where to buy", None)], light=True)
wb = wb.replace('<div class="wrap">', '<div class="wrap"><div class="wtb-grid"><div>', 1).replace("</p></div></section>", f"</p>{p1_district_check().replace(p1_ship_strip(), '', 1)}<div class=\"ordrow wtb-ord\">{btn_wa('Hello Gujarat Bio Organics, I want to order Immunity. District: / Village: / Crop: / Product and pack:', 'Order on WhatsApp')}{p1_ship_strip()}</div></div><div>{p1_quick_form('where-to-buy')}</div></div></div></section>", 1)
wb += sec(f'''<ol class="stages"><li><h3>Tell us your location and crop</h3><p>Send an enquiry, WhatsApp or call with your village, district, crop and the product you want.</p></li>
<li><h3>We point you to a dealer near you</h3><p>If there is an Immunity dealer near you, we share their details.</p></li>
<li><h3>Or order direct</h3><p>Where there is no dealer, we supply direct and deliver by courier or transport.</p></li></ol>
<div class="btns">{btn_enq("Find where to buy", "?type=Where+to+buy")}{btn_wa("Hello Gujarat Bio Organics, where can I buy Immunity near me? Village/District: / Crop: / Product:", "Ask on WhatsApp")}{btn_call()}</div>''')
render("/where-to-buy", "Where to Buy Immunity Near You | Gujarat Bio Organics", "Find the nearest Immunity dealer or order direct from Gujarat Bio Organics on WhatsApp or phone. Delivery across India from Bhavnagar, Gujarat.",
       wb, None, [("Dealers & Bulk", "/dealers"), ("Where to buy", None)], "0.7")

# ---------------------------------------------------------------- enquiry, contact
start("/enquiry")
copts = "".join(f"<option>{esc(c['name'])}</option>" for c in CRP) + "<option>Other</option>"
popts = "".join(f"<option>{esc(p['name'])}</option>" for p in PRODUCTS) + "<option>Not sure</option>"
eform = f'''<form class="form" id="enqform">
<div><label for="e0">I am a</label><select id="e0" name="type"><option>Farmer</option><option>Dealer enquiry</option><option>Bulk buyer</option><option value="OEM">OEM or private label</option><option>Where to buy</option></select></div>
<div><label for="e1">Your name</label><input id="e1" name="name" required autocomplete="name"></div>
<div><label for="e2">Phone or WhatsApp</label><input id="e2" name="phone" required inputmode="tel" autocomplete="tel"></div>
<div><label for="e3">Village, district and state</label><input id="e3" name="location" required></div>
<div><label for="e4">Crop</label><select id="e4" name="crop"><option value="">Choose</option>{copts}</select></div>
<div><label for="e5">Product (if you know)</label><select id="e5" name="product"><option value="">Choose</option>{popts}</select></div>
<div><label for="e6">Problem or question</label><textarea id="e6" name="message" rows="4" placeholder="What do you see in the field? Crop age, area in acres..."></textarea></div>
<div><button class="btn btn-wa" type="submit">{WA_SVG}Send enquiry on WhatsApp</button></div></form>'''
en = hero("Send an enquiry", "Tell us your crop, the problem and where you are. Our team replies on WhatsApp or calls you back.", [("Enquiry", None)], light=True)
en += sec(f'<div class="grid two"><div>{eform}<p class="note">Your enquiry is saved for our team and opens in WhatsApp so you can check it, add a crop photo and send. Prefer to talk? Call {PHONE}. See our <a href="/privacy-policy">privacy policy</a> and <a href="/terms">terms</a>.</p></div>'
          f'<div class="prose"><h3>What happens next</h3><ol class="stages"><li><h3>We read your enquiry</h3><p>Our team looks at your crop, problem and photo.</p></li><li><h3>We call or reply</h3><p>We tell you what to check and which product suits.</p></li><li><h3>You get a schedule</h3><p>A programme for your crop stage, and where to buy near you.</p></li></ol></div></div>')
render("/enquiry", "Send an Enquiry | Gujarat Bio Organics", "Send your crop, problem and location to Gujarat Bio Organics. Our team replies on WhatsApp or by phone with advice, product and where to buy.",
       en, None, [("Enquiry", None)], "0.7")

start("/contact")
contact = hero("Contact us", "Questions about your crop, dealership or an order? We reply on WhatsApp and by phone.", [("Contact", None)], light=True)
contact += sec(f'''<div class="grid two"><div><h2>Farmers, dealers and orders</h2><p>WhatsApp or call: <a href="tel:{TEL}">{PHONE}</a><br>Email: <a href="mailto:{MAIL}">{MAIL}</a></p><div class="btns">{btn_enq()}{btn_wa("Hello Gujarat Bio Organics, I have a question.")}{btn_call()}</div>
<h2>Bulk, OEM and export</h2><p><a href="{B2B}/contact">Business site contact page</a>.</p>
<h2>Manufacturer in Gujarat</h2><p>We make organic fertilizer, biofertilizer and biostimulants at our own factory in Shihor, Bhavnagar. Read <a href="/organic-fertilizer-manufacturer-gujarat">who we are and what we make</a>, see our <a href="/factory-and-rd">factory and R&amp;D</a> and <a href="/quality">approvals</a>, or go to the business site for <a href="{B2B}/biostimulants-manufacturer-india">biostimulant</a> and <a href="{B2B}/manufacturing-facility">manufacturing facility</a> details and <a href="/bulk-buyers">bulk supply</a>.</p></div>
<div><h2>Visit us</h2><p class="note">{OWNER_LINE}</p><p><b>Factory</b><br>{FACTORY}</p><p><b>Registered office</b><br>{REGOFF}</p><p>{NAME}<br>CIN {CIN}</p></div></div>''')
render("/contact", "Contact Gujarat Bio Organics | WhatsApp, Phone, Address", "Contact Gujarat Bio Organics on WhatsApp or phone (+91 99787 91167), email sales@gujaratbio.com, or visit our factory in Shihor, Bhavnagar, Gujarat.",
       contact, None, [("Contact", None)], "0.7")

# ---------------------------------------------------------------- event: sugarcane harvest meeting (booking page, Gujarati)
EV_KEY = "sugarcane-harvest-2026-10-28"
EV_MAP = "https://maps.app.goo.gl/5P9fgnkZU6PUS7Zw9"  # exact farm pin shared by Gafar, 26 Oct
start("/sugarcane-meeting")
_ev_ld = {"@context": "https://schema.org", "@type": "Event", "name": "Sugarcane harvest meeting at Falguniben Patel's farm",
          "startDate": "2026-10-28T10:30:00+05:30", "endDate": "2026-10-28T14:30:00+05:30",
          "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
          "location": {"@type": "Place", "name": "Falguniben Patel's farm, Nani Chovisi",
                       "address": {"@type": "PostalAddress", "streetAddress": "Beside Swaminarayan Temple, near Navsari Grid, Nani Chovisi", "addressLocality": "Navsari", "addressRegion": "Gujarat", "addressCountry": "IN"}},
          "description": "Field meeting for sugarcane farmers: see the harvest at Falguniben Patel's farm, hear her experience, questions and answers with the Gujarat Bio Organics team, lunch together. Booking required.",
          "organizer": {"@id": SITE + "/#org"}, "inLanguage": "gu"}
_ev_css = ('<style>.evtop{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.evchip{background:#fff;color:var(--leafd);border-radius:99px;padding:6px 14px;font-weight:700}'
           '.seats{display:inline-block;background:var(--tur);color:var(--ink);border-radius:10px;padding:8px 14px;font-weight:800;margin-top:14px}'
           '.evbox{background:#fff;border:1px solid #d8e2cf;border-radius:14px;padding:20px;max-width:620px}'
           '.ticket{border:2px dashed var(--leaf);border-radius:14px;padding:20px;background:#f6faf2;max-width:620px}'
           '.ticket .no{font:800 2.2rem "Baloo 2",sans-serif;color:var(--leafd);letter-spacing:.04em}'
           '.ticket dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:12px 0}.ticket dt{color:var(--ink2)}.ticket dd{margin:0;font-weight:700}'
           '.everr{color:#b3261e;font-weight:700;min-height:1.2em}.two-col{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:560px){.two-col{grid-template-columns:1fr}}</style>')
_ev_form = f'''<div id="evbook" class="evbox"><form id="evform" class="form" novalidate>
<div><label for="ev_name">તમારું નામ</label><input id="ev_name" name="name" required autocomplete="name" maxlength="80"></div>
<div><label for="ev_phone">મોબાઈલ નંબર (WhatsApp)</label><input id="ev_phone" name="phone" required inputmode="numeric" autocomplete="tel" maxlength="14" placeholder="98xxxxxxxx"></div>
<div class="two-col"><div><label for="ev_village">ગામ</label><input id="ev_village" name="village" required maxlength="60"></div>
<div><label for="ev_taluka">તાલુકો</label><input id="ev_taluka" name="taluka" maxlength="60"></div></div>
<div><div><label for="ev_district">જિલ્લો</label><select id="ev_district" name="district"><option value="Navsari">નવસારી</option><option value="Surat">સુરત</option><option value="Tapi">તાપી</option><option value="Valsad">વલસાડ</option><option value="Bharuch">ભરૂચ</option><option value="Narmada">નર્મદા</option><option value="Dang">ડાંગ</option><option value="">બીજો જિલ્લો</option></select></div>
</div>
<div><label for="ev_area">શેરડી કેટલા વીઘામાં છે? (મરજિયાત)</label><input id="ev_area" name="acreage" inputmode="decimal" maxlength="10" placeholder="જેમ કે 10"></div>
<p class="everr" id="everr" role="alert"></p>
<button class="btn btn-leaf" type="submit" id="evbtn">મારી જગ્યા બુક કરો</button>
<p class="note">બુકિંગ પછી તરત બુકિંગ નંબર મળશે. મીટિંગમાં એ નંબર બતાવવાનો રહેશે.</p></form></div>
<div id="evdone" class="ticket" hidden></div>'''
_ev_js = r'''<script>(function(){
var SB='https://filbmvtclfcrrvxckema.supabase.co',SK='sb_publishable_qbndsVEhemxGLYZa6P3PyQ_iDNmsmmT',EV='__EV__',MAP='__MAP__',PAGE=location.origin+location.pathname;
var F=document.getElementById('evform'),E=document.getElementById('everr'),D=document.getElementById('evdone'),S=document.getElementById('seats');
function ld(k){try{return localStorage.getItem(k)||''}catch(e){return ''}}function st(k,v){try{localStorage.setItem(k,v)}catch(e){}}
(function(){var q=new URLSearchParams(location.search);['utm_source','utm_medium','utm_campaign','utm_content','fbclid','gclid'].forEach(function(k){if(q.get(k)&&!ld('gbo_'+k))st('gbo_'+k,q.get(k))})})();
function rpc(fn,body){return fetch(SB+'/rest/v1/rpc/'+fn,{method:'POST',headers:{apikey:SK,'Content-Type':'application/json'},body:JSON.stringify(body)})}
function seats(){rpc('event_status',{p_event:EV}).then(function(r){return r.ok?r.json():null}).then(function(s){if(!s||!S)return;
  if(!s.open){S.textContent='બુકિંગ બંધ થઈ ગયું છે';F.hidden=true;return}
  if(s.left<=0){S.textContent='બધી જગ્યા ભરાઈ ગઈ છે';full();return}
  S.textContent='બાકી જગ્યા: '+s.left+' / '+s.capacity}).catch(function(){})}
function full(){F.hidden=true;D.hidden=false;D.innerHTML='<h3>બધી 100 જગ્યા ભરાઈ ગઈ છે</h3><p>આગલી મીટિંગની જાણ મેળવવા WhatsApp કરો.</p><a class="btn btn-wa" href="https://wa.me/919978791167?text='+encodeURIComponent('નમસ્તે, શેરડી હાર્વેસ્ટિંગ મીટિંગની જગ્યા ભરાઈ ગઈ છે. આગલી મીટિંગ થાય તો મને જણાવજો.')+'">WhatsApp કરો</a>'}
function esc(v){return String(v==null?'':v).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function ics(b){var t='BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//Gujarat Bio Organics//EN\r\nBEGIN:VEVENT\r\nUID:'+b.no+'@gujaratbio.com\r\nDTSTAMP:20261026T000000Z\r\nDTSTART:20261028T050000Z\r\nDTEND:20261028T090000Z\r\nSUMMARY:Sugarcane harvest meeting (booking '+b.no+')\r\nLOCATION:Falguniben Patel farm, Nani Chovisi, beside Swaminarayan Temple, near Navsari Grid\r\nDESCRIPTION:Booking '+b.no+'. Lunch together.\r\nEND:VEVENT\r\nEND:VCALENDAR';return 'data:text/calendar;charset=utf-8,'+encodeURIComponent(t)}
function show(b){F.hidden=true;D.hidden=false;var wa='નમસ્તે, મેં 28 ઓક્ટોબરની શેરડી હાર્વેસ્ટિંગ મીટિંગ માટે બુકિંગ કર્યું છે.\nબુકિંગ નંબર: '+b.no+'\nનામ: '+b.name+'\nમને લોકેશન મોકલજો.';
  var share='ફાલ્ગુનીબેન પટેલના ખેતર પર શેરડી હાર્વેસ્ટિંગ મીટિંગ, બુધવાર 28 ઓક્ટોબર સવારે 10:30, સાથે ભોજન. બુકિંગ ફરજિયાત, ફક્ત 100 જગ્યા: '+PAGE;
  D.innerHTML='<p style="font-weight:800;font-size:1.25rem;margin:0">✅ તમારું બુકિંગ પાક્કું થયું'+(b.already?' (પહેલેથી બુક છે)':'')+'</p><p style="margin:.4rem 0 0">બુકિંગ નંબર</p><div class="no">'+esc(b.no)+'</div>'
   +'<dl><dt>નામ</dt><dd>'+esc(b.name)+'</dd><dt>વ્યક્તિ</dt><dd>1</dd><dt>તારીખ</dt><dd>બુધવાર, 28 ઓક્ટોબર 2026, સવારે 10:30</dd><dt>સ્થળ</dt><dd>ફાલ્ગુનીબેન પટેલનું ખેતર, નાની ચોવીસી, નવસારી ગ્રીડ પાસે, સ્વામિનારાયણ મંદિરની બાજુમાં</dd></dl>'
   +'<p>આ સ્ક્રીનનો ફોટો પાડી રાખો અને મીટિંગમાં બુકિંગ નંબર બતાવજો.</p><div class="btns">'
   +'<a class="btn btn-wa" data-ev="click_whatsapp" href="https://wa.me/919978791167?text='+encodeURIComponent(wa)+'">WhatsApp પર કન્ફર્મેશન મેળવો</a>'
   +'<a class="btn btn-line" href="'+MAP+'" target="_blank" rel="noopener">નકશો ખોલો</a>'
   +'<a class="btn btn-line" href="https://wa.me/?text='+encodeURIComponent(share)+'">મિત્રને આમંત્રણ મોકલો</a>'
   +'<button type="button" class="btn btn-leaf" id="evpass">પાસ ડાઉનલોડ કરો</button>'
   +'<a class="btn btn-line" download="sugarcane-meeting.ics" href="'+ics(b)+'">કેલેન્ડરમાં ઉમેરો</a></div>';
  var pb=document.getElementById('evpass');if(pb)pb.onclick=function(){pass(b)};
  D.scrollIntoView({behavior:'smooth',block:'start'})}
function pass(b){var c=document.createElement('canvas'),W=900,H=1300;c.width=W;c.height=H;var x=c.getContext('2d');
  x.fillStyle='#ffffff';x.fillRect(0,0,W,H);x.fillStyle='#1c4720';x.fillRect(0,0,W,230);x.fillStyle='#fff';x.textAlign='center';
  x.font='700 46px "Baloo 2","Noto Sans Gujarati",sans-serif';x.fillText('શેરડી હાર્વેસ્ટિંગ મીટિંગ',W/2,105);x.font='600 32px "Mukta","Noto Sans Gujarati",sans-serif';x.fillText('પ્રવેશ પાસ',W/2,170);
  x.strokeStyle='#2f7a3a';x.setLineDash([14,10]);x.lineWidth=4;x.strokeRect(40,270,W-80,H-330);x.setLineDash([]);
  x.fillStyle='#555';x.font='30px "Mukta","Noto Sans Gujarati",sans-serif';x.fillText('બુકિંગ નંબર',W/2,350);x.fillStyle='#1c4720';x.font='800 110px "Baloo 2",sans-serif';x.fillText(b.no,W/2,470);
  x.fillStyle='#1d241f';x.font='700 44px "Mukta","Noto Sans Gujarati",sans-serif';x.fillText(b.name,W/2,570);x.font='30px "Mukta","Noto Sans Gujarati",sans-serif';x.fillStyle='#555';x.fillText('1 વ્યક્તિ',W/2,620);
  x.fillStyle='#1d241f';x.font='700 36px "Mukta","Noto Sans Gujarati",sans-serif';x.fillText('બુધવાર, 28 ઓક્ટોબર 2026',W/2,720);x.fillText('સવારે 10:30',W/2,775);
  x.font='32px "Mukta","Noto Sans Gujarati",sans-serif';['ફાલ્ગુનીબેન પટેલનું ખેતર, નાની ચોવીસી','નવસારી ગ્રીડ પાસે,','સ્વામિનારાયણ મંદિરની બાજુમાં'].forEach(function(t,i){x.fillText(t,W/2,870+i*48)});
  x.fillStyle='#2f7a3a';x.font='600 30px "Mukta","Noto Sans Gujarati",sans-serif';x.fillText('સાથે ભોજન',W/2,1060);x.fillStyle='#555';x.font='26px "Mukta","Noto Sans Gujarati",sans-serif';x.fillText('આ પાસ મીટિંગમાં બતાવજો. એક પાસ પર એક વ્યક્તિ.',W/2,1130);x.fillText('ગુજરાત બાયો ઓર્ગેનિક્સ, 99787 91167',W/2,1180);
  var a=document.createElement('a');a.download='pass-'+b.no+'.png';a.href=c.toDataURL('image/png');document.body.appendChild(a);a.click();a.remove()}
var saved=ld('gbo_ev_'+EV);if(saved){try{show(JSON.parse(saved))}catch(e){}}
seats();
F.addEventListener('submit',function(e){e.preventDefault();E.textContent='';
  var v=function(n){return (F[n].value||'').trim()},ph=v('phone').replace(/\D/g,'').slice(-10);
  if(v('name').length<2){E.textContent='કૃપા કરી તમારું નામ લખો.';return}
  if(!/^[6-9]\d{9}$/.test(ph)){E.textContent='કૃપા કરી સાચો 10 આંકડાનો મોબાઈલ નંબર લખો.';return}
  if(!v('village')){E.textContent='કૃપા કરી તમારું ગામ લખો.';return}
  var btn=document.getElementById('evbtn');btn.disabled=true;btn.textContent='બુક થઈ રહ્યું છે...';
  var src={page:location.href,referrer:document.referrer,landing:ld('gbo_landing')||location.href,utm_source:ld('gbo_utm_source'),utm_medium:ld('gbo_utm_medium'),utm_campaign:ld('gbo_utm_campaign'),utm_content:ld('gbo_utm_content'),fbclid:ld('gbo_fbclid'),gclid:ld('gbo_gclid')};
  var area=v('acreage')?v('acreage')+' vingha':'';
  var done=function(b){st('gbo_ev_'+EV,JSON.stringify(b));(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',form_name:'event_booking',event_id:'ev-'+b.no+'-'+ph});show(b)};
  rpc('book_event',{p_event:EV,p_name:v('name'),p_phone:ph,p_village:v('village'),p_taluka:v('taluka'),p_district:F.district.value,p_people:1,p_acreage:area,p_src:src})
  .then(function(r){if(r.status===404)throw {fallback:1};return r.json()})
  .then(function(j){if(j&&j.ok){done({no:j.booking_no,name:j.name||v('name'),people:j.people,already:j.already});return}
    var why={full:'માફ કરશો, જગ્યા ભરાઈ ગઈ છે.',closed:'બુકિંગ બંધ થઈ ગયું છે.',phone:'કૃપા કરી સાચો મોબાઈલ નંબર લખો.',name:'કૃપા કરી તમારું નામ લખો.'}[j&&j.reason]||'બુકિંગ થયું નહીં, ફરી પ્રયત્ન કરો અથવા WhatsApp કરો: 99787 91167';
    E.textContent=why;if(j&&j.reason==='full'&&!j.left)full()})
  .catch(function(x){
    if(x&&x.fallback){var no='HM-'+ph.slice(-4);fetch(SB+'/rest/v1/leads',{method:'POST',headers:{apikey:SK,'Content-Type':'application/json',Prefer:'return=minimal'},body:JSON.stringify({name:v('name'),phone:'+91'+ph,country:'Gujarat, India',interest:'Sugarcane harvest meeting',qty:'1 person',form:'Event: Sugarcane harvest meeting 28 Oct (booking '+no+')',channel:'website',site:location.host,message:'Booking '+no+' for 1 person (harvest meeting 28 Oct)',village:v('village'),taluka:v('taluka'),district:F.district.value,crop:'Sugarcane',acreage:area||null,page:location.href,utm_source:src.utm_source||null,utm_campaign:src.utm_campaign||null,fbclid:src.fbclid||null})})
      .then(function(r){if(!r.ok)throw 0;done({no:no,name:v('name'),people:'1'})}).catch(function(){E.textContent='બુકિંગ થયું નહીં. કૃપા કરી WhatsApp કરો: 99787 91167'})}
    else E.textContent='ઇન્ટરનેટ ધીમું છે. ફરી પ્રયત્ન કરો અથવા WhatsApp કરો: 99787 91167'})
  .finally(function(){btn.disabled=false;btn.textContent='મારી જગ્યા બુક કરો'})});
})();</script>'''.replace("__EV__", EV_KEY).replace("__MAP__", EV_MAP)
_ev_body = _ev_css + f'''<section class="hero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / શેરડી હાર્વેસ્ટિંગ મીટિંગ</div>
<h1>શેરડી હાર્વેસ્ટિંગ મીટિંગ, ફાલ્ગુનીબેન પટેલના ખેતર પર</h1>
<p class="lead">રાસાયણિક ખાતર તો આજે દરેક ખેડૂત વાપરે જ છે, અને દર વર્ષે તેનો ખર્ચ વધતો જ જાય છે. પણ શું એ પ્રમાણે ઉત્પાદન વધે છે?</p><p class="lead">ફાલ્ગુનીબેને હિંમત કરી: યુરિયા, DAP અને પોટાશ ઘટાડ્યા અને ઈમ્યુનિટી શુગરકેન સ્પેશિયલ અપનાવ્યું. આજે તેમના ખેતરમાં કાપણી ચાલુ છે. શું બદલાયું, એ જાતે આવીને જુઓ અને તેમના જ મોઢે સાંભળો.</p>
<div class="evtop"><span class="evchip">બુધવાર, 28 ઓક્ટોબર 2026</span><span class="evchip">સવારે 10:30</span><span class="evchip">નાની ચોવીસી, નવસારી</span><span class="evchip">સાથે ભોજન</span></div>
<div class="seats" id="seats">બુકિંગ ફરજિયાત, ફક્ત 100 જગ્યા. એક બુકિંગમાં એક જ વ્યક્તિ.</div>
<div class="btns" style="margin-top:16px"><a class="btn btn-wa" href="#book">જગ્યા બુક કરો</a></div></div></section>
''' + sec('<ul class="ticks"><li><b>ખેતરમાં ઊભી શેરડી અને ચાલુ કાપણી:</b> શેરડીની જાડાઈ, લંબાઈ અને ઘેર જાતે નજરે જુઓ.</li><li><b>ફાલ્ગુનીબેનનો અનુભવ, તેમના જ શબ્દોમાં:</b> ખાતર ઘટાડતી વખતે શું ડર હતો, શું કર્યું, અને તેમના ખેતરમાં શું બદલાયું.</li><li><b>શેરડીનો ખરેખર કેવો પાક લઈ શકાય?</b> જમીન સાચવીને, ખર્ચ કાબૂમાં રાખીને સારો પાક કેવી રીતે લેવાય, એ ખેતરમાં ઊભા રહીને સમજો.</li><li><b>તમારા ખેતર માટે પ્રશ્નોત્તરી:</b> ગુજરાત બાયો ઓર્ગેનિક્સની ટીમ સાથે તમારી જમીન અને શેરડી વિશે સીધી વાત.</li><li><b>બધા ખેડૂતો સાથે બપોરનું ભોજન.</b> </li></ul>', "મીટિંગમાં તમે શું જોશો અને જાણશો") \
  + sec(f'<div class="evbox"><p style="margin:0;font-weight:700">ફાલ્ગુનીબેન પટેલનું ખેતર</p><p style="margin:.3rem 0 .8rem">નાની ચોવીસી, નવસારી ગ્રીડ પાસે, સ્વામિનારાયણ મંદિરની બાજુમાં, નવસારી</p>'
        f'<a class="btn btn-line" href="{EV_MAP}" target="_blank" rel="noopener">Google નકશામાં જુઓ</a></div>', "ક્યાં?", tint=True) \
  + sec(_ev_form, "તમારી જગ્યા બુક કરો", "જગ્યા અને ભોજન મર્યાદિત છે, એટલે બુકિંગ ફરજિયાત છે. એક બુકિંગમાં એક જ વ્યક્તિ. સાથે કોઈ આવવાના હોય તો તેમના મોબાઈલ નંબરથી અલગ બુકિંગ કરો.", id="book") \
  + sec(f'<p class="prose">કોઈ પ્રશ્ન હોય તો WhatsApp અથવા ફોન કરો.</p><div class="btns">{btn_wa("નમસ્તે, શેરડી હાર્વેસ્ટિંગ મીટિંગ વિશે પૂછવું છે.", "WhatsApp કરો")}{btn_call("ફોન કરો")}</div>', "પ્રશ્ન છે?", tint=True) \
  + _ev_js
render("/sugarcane-meeting", "શેરડી હાર્વેસ્ટિંગ મીટિંગ, 28 ઓક્ટોબર, નવસારી | બુકિંગ",
       "ફાલ્ગુનીબેન પટેલના ખેતર પર શેરડી હાર્વેસ્ટિંગ મીટિંગ: બુધવાર 28 ઓક્ટોબર 2026, સવારે 10:30, નાની ચોવીસી, નવસારી. સાથે ભોજન. બુકિંગ ફરજિયાત, ફક્ત 100 જગ્યા.",
       _ev_body, [_ev_ld], [("શેરડી હાર્વેસ્ટિંગ મીટિંગ", None)], "0.8", lang="gu")

# ---------------------------------------------------------------- legal (drafts: confirm before online payments go live)
def legal(path, title, h, inner):
    start(path)
    render(path, title, f"{h} for {NAME}, Bhavnagar, Gujarat: what applies when you use gujaratbio.com, contact us or order Immunity products.", hero(h, NAME, [(h, None)], light=True) + sec(f'<div class="prose">{inner}</div>'), None, [(h, None)], "0.2")
legal("/shipping-and-returns", "Shipping and Returns | Gujarat Bio Organics", "Shipping and returns", f'''<h2>Shipping</h2><p>Orders are processed and dispatched within 1 to 7 working days from order confirmation, by courier, transport agency or another suitable carrier. Tracking details are shared on WhatsApp or email.</p>
<h2>Damaged or wrong items</h2><p>If your order arrives damaged, leaking or wrong, send photos of the pack and parcel on WhatsApp ({PHONE}) or to {MAIL} within 48 hours of delivery. We will replace the item or refund it after checking.</p>
<h2>Cancellations</h2><p>You can cancel an order before dispatch by contacting us. Once dispatched, an order cannot be cancelled.</p>
<h2>Refunds</h2><p>Approved refunds are paid to the original payment method within 7 working days.</p><h2>Contact</h2><p>{NAME}, {REGOFF}. {PHONE}, {MAIL}.</p>''')
legal("/terms", "Terms of Use and Sale | Gujarat Bio Organics", "Terms of use and sale", f'''<p>These terms apply to this website and to orders placed with {NAME} ("we").</p><h2>Website owner</h2><p>{OWNER_LINE} Registered office: {REGOFF}. Factory: {FACTORY}.</p>
<h2>Products and advice</h2><p>Product information and crop guides on this site are general guidance. Results depend on soil, weather, crop and management and are not guaranteed. Always follow the label.</p>
<h2>Orders and prices</h2><p>Prices are shared on enquiry, are in Indian rupees and may change. Taxes and delivery charges are confirmed before payment.</p>
<h2>Shipping, cancellation and refunds</h2><p>See <a href="/shipping-and-returns">shipping and returns</a>.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of India. Courts in Bhavnagar, Gujarat have jurisdiction.</p><h2>Contact</h2><p>{NAME}, {REGOFF}. {PHONE}, {MAIL}. CIN {CIN}.</p>''')
legal("/privacy-policy", "Privacy Policy | Gujarat Bio Organics", "Privacy policy", f'''<p>This page explains what {NAME} collects when you use this website or contact us.</p>
<h2>What we collect</h2><ul><li>What you send us on WhatsApp, phone, email or forms: name, phone, location, crop, photos and order details.</li><li>Order and delivery details needed to deliver your order.</li><li>If you allow it, Google Analytics records how the site is used (pages viewed, device, approximate location).</li></ul>
<h2>Why</h2><p>To answer your questions, deliver orders, send crop advice you ask for, and improve the site. We do not sell your details.</p>
<h2>Your choices</h2><p>You can ask us to show, correct or delete your details, or to stop messaging you: write to {MAIL} or message us on WhatsApp. We aim to follow India's Digital Personal Data Protection Act, 2023.</p><h2>Contact</h2><p>{NAME}, {REGOFF}.</p>''')

start("/our-websites")
ow = hero("Our websites", f"All websites owned and maintained by {NAME.replace('Pvt. Ltd.', 'Private Limited')}.", [("Our websites", None)], light=True)
ow += sec('<div class="grid">' + "".join(f'<article class="card"><h3><a href="{u}" rel="noopener">{esc(n)}</a></h3><p>{esc(d)}</p><a class="more" href="{u}" rel="noopener">Visit</a></article>' for u, n, d in SITES) + "</div>"
          + f'<p class="prose" style="margin-top:20px">{OWNER_LINE} Registered office: {REGOFF}. If you find a website using our name or the Immunity brand that is not listed here, please tell us at <a href="mailto:{MAIL}">{MAIL}</a>.</p>')
render("/our-websites", "Our Websites | Gujarat Bio Organics", "All websites owned and maintained by Gujarat Bio Organics Private Limited: main site, business site for bulk and OEM buyers, and ganna.in for sugarcane growers.",
       ow, [{"@context": "https://schema.org", "@type": "ItemList", "name": "Websites of Gujarat Bio Organics", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": u, "name": n} for i, (u, n, d) in enumerate(SITES)]}], [("Our websites", None)], "0.3")

# ---------------------------------------------------------------- 404, sitemap, robots, llms.txt, media list, redirects
start("/404")
render("/404", "Page not found | Gujarat Bio Organics", "This page was not found.", hero("Page not found", "The page you wanted is not here. Pick your crop or see our products.") + sec(picker().replace('class="picker"', 'class="picker" style="margin-top:0"')))
os.replace(os.path.join(ROOT, "404", "index.html"), os.path.join(ROOT, "404.html")); os.rmdir(os.path.join(ROOT, "404"))
for old in ("how-to-buy",):  # remove pages from the first build
    d = os.path.join(ROOT, old)
    if os.path.isdir(d): import shutil; shutil.rmtree(d)

def _lastmod(p):
    # Real last-change date from the page-dates ledger (translated pages use their English page's date).
    # Falls back to today only for pages the ledger has not seen yet.
    base = p
    for pre in ("/gu", "/hi"):
        if p == pre or p.startswith(pre + "/"):
            base = p[len(pre):] or "/"
    e = DATES.get(p) or DATES.get(base)
    return e[1] if e else TODAY

open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{_lastmod(p)}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES) + "</urlset>\n")
os.makedirs(os.path.dirname(DATES_FILE), exist_ok=True)
json.dump(DATES, open(DATES_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
BOTS = ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Applebot-Extended", "CCBot"]
open(os.path.join(ROOT, "robots.txt"), "w").write("".join(f"User-agent: {b}\nDisallow: /api/\nAllow: /\n\n" for b in BOTS) + f"User-agent: *\nDisallow: /api/\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(f"""# {NAME}
> Farmer website of {NAME}, Bhavnagar, Gujarat, India. Working with farmers since 2006; Gujarat Bio Organics Pvt. Ltd. registered 2009. Makes biostimulants (main line), biofertilizers and organic fertilizers; sells the Immunity range (Specials for 20 crops, formulas for all crops, 11 biofertilizers, soil granules). Business buyers: {B2B}

- Factory: {FACTORY}
- Phone / WhatsApp: {PHONE}; email: {MAIL}
- Approvals: NOCs from the Directorate of Agriculture, Government of Gujarat for 36 Schedule VI biostimulant grades and 11 biofertilizer types.
- Published prices: MRP per pack on each product page (from the owner's price list); our prices for Immunity Sugarcane Special and Immunity Granules (in the sugarcane section below); the mango pair of Immunity Mango Special + Immunity Gold starting from Rs 1,400 + courier. Selling prices, and biofertilizers other than Mycorrhiza: on enquiry or on WhatsApp.
- Founder and main author of the guides: Gafar Laiya (https://www.gujaratbio.com/about).
- Farmer results quoted on this site are individual farmers' own experiences, not promises; results vary with soil, water, weather and management.
- {OWNER_LINE}
- This file was last generated on {TODAY}.
- Related websites of the same company: https://b2b.gujaratbio.com (bulk, OEM, export), https://ganna.in (sugarcane, Gujarati), https://mangofarming.in (mango growers: free orchard check).

## Sugarcane: Immunity Sugarcane Programme (owner-confirmed 27 Dec 2026, South and Central Gujarat)
- Programme: Immunity Sugarcane Special + Immunity Granules + Immunity Gold. Pages: {SITE}/crops/sugarcane#dose and {SITE}/products/immunity-sugarcane-special
""" + "".join(f"- {st}: {pr}, {va} per vigha" + (f", {ac} per acre" if ac else "") + f"; {me}; " + ("4 bags per vigha in a season, one bag with each of the 4 fertilizer doses" if ti.startswith("Each of the 4 fertilizer doses") else ti) + ".\n" for st, pr, va, ac, me, ti in SC_DOSE) + f"- {SC_HERB}\n- {SC_TOTAL}\n- Prices: Immunity Sugarcane Special {sc_price_line()}; Immunity Granules 8 kg bag MRP Rs 1,240, our price Rs 940, offer Rs 790 while stock lasts; 250 ml and 500 ml packs and Immunity Gold: price on WhatsApp {PHONE}. Available at most co-operative societies in Surat and Navsari districts.\n" + f"- Farmer experiences (their own words, not promises): " + "; ".join(f"{v['name']}, {v['place']}, variety {v['variety']}: {v['short']}" for v in SC_PROOF) + "\n" + """
## Immunity products
""" + "".join(f"- [{p['name']}]({SITE}/products/{p['slug']}): {p['line']}\n" for p in PRODUCTS) + "\n## Crop guides\n" +
    "".join(f"- [{c['name']}]({SITE}/crops/{c['slug']}): {c['hook']}\n" for c in CRP) + "\n## Knowledge\n" +
    "".join(f"- [{k['h1']}]({SITE}/knowledge/{k['slug']})\n" for k in KNOW) +
    "".join(f"- [{x['title']}]({SITE}/crop-problems/{x['slug']})\n" for x in PROBLEMS) +
    "".join(f"- [{g['title']}]({SITE}/guides/{g['slug']})\n" for g in GUIDES) +
    f"\n## Key pages\n- [Where to buy Immunity]({SITE}/where-to-buy): district check, dealers and direct dispatch\n- [Quality and approvals]({SITE}/quality): NOC grade list and how batches are checked\n- [Products and published prices]({SITE}/products)\n- [Farmer stories]({SITE}/farmer-stories)\n- [Articles]({SITE}/articles)\n" +
    "".join(f"- [{u.strip('/').split('/')[-1].replace('-', ' ').capitalize()} topic hub]({SITE}{u})\n" for u in sorted(p for p, _ in PAGES if p.startswith("/topics/") and p.count("/") == 2)))

seen = set()
with open(os.path.join(ROOT, "MEDIA_LIST.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["file name", "type", "what to shoot", "first used on page", "status"])
    for fn, kind, desc, page in MEDIA:
        if fn in seen: continue
        seen.add(fn)
        here = os.path.exists(os.path.join(ROOT, "assets", "media", ALIAS.get(fn, fn))) or os.path.exists(os.path.join(ROOT, "assets", "img", "products", fn))
        w.writerow([fn, "video (MP4)" if kind == "video" else "photo (JPG/WEBP)", desc, SITE + page, "received" if here else "needed"])

exec(open(os.path.join(ROOT, "redirects_map.py"), encoding="utf-8").read())
# live build: switch on old-URL redirects and send every other host name (gujaratbio.com, agriculture.) to www
if LAUNCH:
    import shutil; shutil.copy(os.path.join(ROOT, "redirects-at-launch.json"), os.path.join(ROOT, "redirects.json"))
    # host redirects are left to Hostinger (domain settings); doing them here caused a redirect loop behind Hostinger's proxy
    if os.path.exists(os.path.join(ROOT, "host.json")): os.remove(os.path.join(ROOT, "host.json"))
else:
    json.dump({}, open(os.path.join(ROOT, "redirects.json"), "w"))
    if os.path.exists(os.path.join(ROOT, "host.json")): os.remove(os.path.join(ROOT, "host.json"))
# Knowledge file for the WhatsApp AI agent (products + crop guides), read from /agent-kb.txt.
_G = {g[0]: g[1] for g in GROUPS}
_kb = ["## PRODUCTS (Immunity brand). Use exact names. No prices. Pack sizes as listed."]
for _p in PRODUCTS:
    _kb.append(f"- {_p['name']} [{_G.get(_p['group'], _p['group'])}{', crop: ' + _p['crop'] if _p.get('crop') else ''}] {_p.get('form', '')}; packs: {', '.join(_p.get('packs', []))}. {_p['line']} Made for: {'; '.join(_p.get('made_for', []))}." + (f" Background: {_p['story']}" if _p.get('story') else ""))
_kb.append("\n## CROP GUIDES (general agronomy; stages and common problems)")
for _c in CROPS:
    _st = " | ".join(f"{s[0]} ({s[1]}): {s[2]}" for s in _c.get('stages', []))
    _kb.append(f"### {_c['name']} (grown in: {_c.get('where', '')}; product: {_c.get('product', '')})\n{_c.get('intro', '')}\nStages: {_st}\nCommon problems: {'; '.join(_c.get('problems', []))}\nWhat to check: {'; '.join(_c.get('checks', []))}")
open(os.path.join(ROOT, "agent-kb.txt"), "w", encoding="utf8").write("\n".join(_kb))
print(f"built {len(PAGES)} pages, {len(seen)} media slots")
# Gujarati and Hindi versions (built from the English pages above with i18n/<lang>.json)
import runpy; runpy.run_path(os.path.join(ROOT, "i18n", "build_lang.py"))
runpy.run_path(os.path.join(ROOT, "i18n", "linkify.py"))  # first-mention internal links, after translation (31 Dec 2026)
