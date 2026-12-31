# Sugarcane sales funnel blocks (27 Dec 2026) for /crops/sugarcane, /products/immunity-sugarcane-special and
# /crop-problems/sugarcane-poor-germination. exec'd by build.py after the mango blocks; uses build.py helpers.
#
# ONE SOURCE FOR NUMBERS. Dose and prices below are the owner-confirmed programme for South and Central Gujarat
# (Gafar Laiya, 27 Dec 2026). ganna.in still carries the older schedule until the owner asks for it to be changed.
# PRICES: None means "not given by the owner yet": that pack then shows "price on WhatsApp" and gets no Offer markup.
SC_MRP = {"250 ml": None, "500 ml": None, "1 L": 1440, "5 L": 6700}       # Immunity Sugarcane Special, MRP in rupees
SC_PRICE = {"250 ml": None, "500 ml": None, "1 L": 940, "5 L": 4350}      # our price in rupees
SC_GRAN = dict(pack="8 kg bag", mrp=1240, price=940, offer=790)          # Immunity Granules; offer while stock lasts
SC_DELIVERY = None   # [OWNER CONFIRM]
SC_PAY = None        # [OWNER CONFIRM]
SC_BUY_URL = None    # online checkout link (Razorpay or shop), if the owner wants one  [OWNER CONFIRM]
SC_REGION = "South and Central Gujarat: Surat, Navsari, Valsad, Bharuch and Tapi"
SC_PACKS = ["250 ml", "500 ml", "1 L", "5 L"]
SC_PAGES = ("/crops/sugarcane", "/products/immunity-sugarcane-special", "/crop-problems/sugarcane-poor-germination")
# Gujarati equivalents on ganna.in (hreflang gu, and canonical of the gujaratbio.com /gu/ copies)
SC_GANNA = {"/crops/sugarcane": "https://ganna.in/", "/products/immunity-sugarcane-special": "https://ganna.in/products/immunity-sugarcane-special/",
            "/crop-problems/sugarcane-poor-germination": "https://ganna.in/blog/sugarcane-germination-gap/"}

# Dose schedule: (stage, product, per vigha, per acre, method, timing). Owner: no vigha-acre conversion on the pages.
SC_DOSE = [
    ("With every fertilizer dose", "Immunity Granules", "1 bag (8 kg)", "", "Mix evenly with your regular fertilizer",
     "Each of the 4 fertilizer doses: 4 bags per vigha in a season"),
    ("Root zone, 1st", "Immunity Sugarcane Special", "500 ml", "1 litre", "Drip fertigation or soil drench, evenly near the root zone",
     "New planting: right after planting, or as soon as possible. Ratoon: after cutting the old crop and the first irrigation"),
    ("Root zone, 2nd", "Immunity Sugarcane Special", "500 ml", "1 litre", "Drip fertigation or soil drench, evenly near the root zone", "After the 2nd fertilizer dose"),
    ("Root zone, 3rd", "Immunity Sugarcane Special", "500 ml", "1 litre", "Drip fertigation or soil drench, evenly near the root zone", "After the 3rd fertilizer dose"),
    ("Foliar sprays, 3 to 4", "Sugarcane Special + Immunity Gold", "50 ml + 50 ml per 15 litre pump", "50 ml + 50 ml per 15 litre pump; the total depends on how many pumps you use",
     "Foliar spray, early morning or late afternoon", "1st spray after 25 days, 2nd after 60 days, 3rd and 4th by crop stage and need"),
]
SC_TOTAL = ("For one acre in a season: Immunity Sugarcane Special 3 litres near the root zone, plus spray quantity by the number of pumps "
            "(50 ml Sugarcane Special + 50 ml Immunity Gold per 15 litre pump). Immunity Granules: 1 bag per vigha with each fertilizer dose.")
SC_ANSWER = ("Apply 500 ml of Immunity Sugarcane Special per vigha (1 litre per acre) near the root zone, "
             "by drip or drench, 3 times a season: right after planting (in ratoon, after cutting and the first irrigation), after the 2nd "
             "fertilizer dose and after the 3rd. Spray 50 ml Sugarcane Special + 50 ml Immunity Gold per 15 litre pump, 3 to 4 times.")
SC_HERB = ("Immunity Granules can be used with chemical fertilizers and biofertilizers. Mix Sugarcane Special and Gold with a fertilizer, "
           "pesticide or fungicide only after a jar compatibility test, and follow that product's label.")

# Farmer proof: only what the farmer says in his or her own video on our YouTube channel (transcripts read 27 Dec 2026).
SC_PROOF = [
    dict(name="Vishalkumar Satishbhai Patel", place="Ashtagam, Navsari", variety="707", vid="8Kqtrdanllk",
         said="About 90 to 92 tonnes from his plot, which he counts as about 45 tonnes per vigha. He used Immunity Sugarcane Special, Immunity Gold and Immunity Granules, would recommend them to other farmers, and puts his cost for the whole year at about Rs 14,600.",
         short="says his 707 cane came to about 45 tonnes per vigha this time."),
    dict(name="Falguniben Patel", place="Nani Chovisi, Navsari (Gandevi sugar factory)", variety="86002", vid="6lyzRwnubrQ",
         said="Planted 1 October 2025; the factory's first cutting began on her field on 24 October 2026. She feels the crop is better than other years, with longer canes of about 35 to 40 internodes, leaves still green at cutting, about 2 to 2.5 bags of urea instead of the usual 3 to 4, and a slightly lower cost. The factory weight was still awaited.",
         short="says she used 2 to 2.5 bags of urea instead of the usual 3 to 4, and the crop stayed green."),
    dict(name="Satishbhai Naranbhai Patel", place="Butvada, Ambika taluka, Surat", variety="13072", vid="ZL_T3ZDfqZM",
         said="Planted 1 October. Drenched 4 to 5 days after planting, gave three fertilizer doses as per the Gujarat Bio Organics schedule and two sprays. The cane has grown taller than him, and he says he feels he got a very good result.",
         short="followed the full schedule from planting and says he feels the result is very good."),
]
SC_DISC = "One farmer's own experience, not a promise. Results vary with soil, water, variety, weather and management."

SC_FAQ = [
    ("How much Immunity Sugarcane Special per acre?", SC_ANSWER),
    ("How much Immunity Granules per acre?", "1 bag (8 kg) per vigha with every fertilizer dose, mixed evenly with your regular fertilizer. With 4 fertilizer doses that is 4 bags per vigha in a season. Granules can be used with chemical fertilizers and biofertilizers."),
    ("When do I apply Sugarcane Special near the root zone?", "Three times a season, 500 ml per vigha each time, by drip fertigation or soil drench, evenly near the root zone. New planting: right after planting, or as soon as possible. Ratoon: after cutting the old crop and the first irrigation. Then after the 2nd and after the 3rd fertilizer dose."),
    ("When should I spray Sugarcane Special and Gold?", "Mix 50 ml Sugarcane Special and 50 ml Immunity Gold in each 15 litre pump. Give 3 to 4 sprays a season: the 1st after 25 days, the 2nd after 60 days, and the 3rd and 4th by crop stage and need. Spray early in the morning or late in the afternoon."),
    ("Can I mix it with fertilizers and pesticides?", SC_HERB),
    ("Where can I buy it in Surat and Navsari?", "Immunity products are available at most co-operative societies (mandali) in Surat and Navsari districts. WhatsApp us your village and we will tell you the nearest one."),
    ("What is the price of Immunity Sugarcane Special?", "1 litre: MRP Rs 1,440, our price Rs 940. 5 litres: MRP Rs 6,700, our price Rs 4,350. For 250 ml and 500 ml packs, WhatsApp us for the price."),
]

# ------------------------------------------------------------------ WhatsApp
SC_STAGES = [("plant", "Planting pending"), ("planted", "Planting done"), ("ratoon", "Ratoon: cut and first irrigation done"),
             ("fert2", "2nd fertilizer dose"), ("fert3", "3rd fertilizer dose"), ("spray", "Spray due (25 or 60 days)")]
def sc_msg(stage="___"):
    return f"SUGARCANE, stage: {stage}, acres: ___, village/district: ___ (source=gujaratbio.com)"
def sc_wa(key, label, cls="btn btn-wa"):
    stage = dict(SC_STAGES).get(key.replace("sc_", ""), "___")
    msg = sc_msg(stage) if key != "sc_order" else "SUGARCANE, order: Immunity Sugarcane Special, pack: ___, acres: ___, village/district: ___ (source=gujaratbio.com)"
    return f'<a class="{cls}" href="{wa(msg)}" data-ev="click_whatsapp" data-wak="{key}">{WA_SVG}{esc(label)}</a>'

def _price_txt(d, pk):
    v = d.get(pk)
    return f"Rs {v:,}" if v else None
def sc_price_known(): return any(SC_PRICE.get(p) for p in SC_PACKS)
def sc_price_line():
    return " · ".join(f"{pk}: MRP Rs {SC_MRP[pk]:,}, our price Rs {SC_PRICE[pk]:,}" for pk in SC_PACKS if SC_PRICE.get(pk) and SC_MRP.get(pk))

# ------------------------------------------------------------------ blocks
def sc_hero(path, kind):
    if kind == "crop":
        cr = [("Crops", "/crops"), ("Sugarcane", None)]; h1 = "Sugarcane farming guide: Immunity dose per acre"
        side = '<div class="pairpics">' + pimg(PBY["immunity-sugarcane-special"]) + pimg(PBY["immunity-granules"]) + pimg(PBY["immunity-gold"]) + "</div>"
    else:
        cr = [("Products", "/products"), ("Sugarcane Special", None)]; h1 = "Immunity Sugarcane Special"
        side = '<div class="pairpics">' + pimg(PBY["immunity-sugarcane-special"]) + "</div>"
    crumbs = '<div class="crumbs"><a href="/">Home</a>' + "".join(f' / <a href="{u}">{esc(n)}</a>' if u else f' / {esc(n)}' for n, u in cr) + "</div>"
    price = sc_price_line() or "Packs 250 ml, 500 ml, 1 L and 5 L"
    v = SC_PROOF[0]
    return (f'<section class="hero mhero schero"><div class="wrap"><div class="hero-grid"><div>{crumbs}' +
            (f'<div class="scthumb">{pimg(PBY["immunity-sugarcane-special"])}</div>' if kind != "crop" else "") +
            p1_trust_bar() +
            f'<p class="kick">Immunity Sugarcane Programme: Sugarcane Special + Granules + Gold</p><h1>{esc(h1)}</h1><p class="lead"></p>'
            '<ul class="scdose"><li><b>1 bag (8 kg)</b><span>Granules per vigha with every fertilizer dose</span></li>'
            '<li><b>500 ml</b><span>Sugarcane Special per vigha near the roots, 3 times</span></li>'
            '<li><b>50 + 50 ml</b><span>Special + Gold per 15 litre pump, 3 to 4 sprays</span></li></ul>'
            f'<p class="scprice">Sugarcane Special {esc(price)}</p>'
            f'<p class="scproof">{esc(v["name"])}, {esc(v["place"])}: {esc(v["short"])} <span>{esc(SC_DISC)}</span></p>'
            f'<div class="btns mcta">{sc_wa("sc", "Get my dose on WhatsApp")}<a class="btn btn-line" href="#dose" data-ev="sc_dose_click">See dose &amp; price</a></div>'
            f'<p class="trust">Gujarat Bio Organics, Bhavnagar &middot; working with sugarcane growers in South Gujarat since 2006</p></div>'
            f'<div class="mside">{side}</div></div></div></section>')

def sc_answer_box():
    return (f'<div class="answer scans"><p class="scq">How much Immunity Sugarcane Special per acre?</p><p>{esc(SC_ANSWER)}</p></div>')

def sc_dose_table():
    rows = "".join(f"<tr><td>{esc(s)}</td><td>{esc(p)}</td><td>{esc(v)}</td><td>{esc(a)}</td><td>{esc(m)}</td><td>{esc(t)}</td></tr>" for s, p, v, a, m, t in SC_DOSE)
    return ('<div class="tablewrap"><table class="packs sctab"><thead><tr><th>Stage</th><th>Product</th><th>Per vigha</th><th>Per acre</th><th>Method</th><th>Timing</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="note">Programme for {esc(SC_REGION)}. {esc(SC_HERB)}</p>')

def sc_stage_chips():
    return ('<p class="scq2">What stage is your sugarcane at? One tap opens WhatsApp with your stage typed in.</p><div class="chips scchips">'
            + "".join(sc_wa("sc_" + k, n, "chip") for k, n in SC_STAGES) + "</div>")

def sc_price_block(kind="crop"):
    rows = ""
    for pk in SC_PACKS:
        if SC_PRICE.get(pk):
            rows += f"<tr><td>Sugarcane Special {esc(pk)}</td><td>MRP Rs {SC_MRP[pk]:,}</td><td><b>Rs {SC_PRICE[pk]:,}</b></td></tr>"
        else:
            rows += f"<tr><td>Sugarcane Special {esc(pk)}</td><td>-</td><td>Price on WhatsApp</td></tr>"
    g = SC_GRAN
    rows += (f"<tr><td>Immunity Granules {esc(g['pack'])}</td><td>MRP Rs {g['mrp']:,}</td>"
             f"<td><b>Rs {g['price']:,}</b>; offer Rs {g['offer']:,} while stock lasts</td></tr>")
    rows += "<tr><td>Immunity Gold</td><td>-</td><td>Price on WhatsApp</td></tr>"
    prog = f'<p><b>Full programme for one acre:</b> {esc(SC_TOTAL)}</p>'
    deliv = f"<p>{esc(SC_DELIVERY)}</p>" if SC_DELIVERY else ""
    pay = f'<p class="note">{esc(SC_PAY)}</p>' if SC_PAY else ""
    buy = f'<a class="btn btn-sun" href="{esc(SC_BUY_URL)}" data-ev="add_to_cart" rel="noopener">Buy online</a>' if SC_BUY_URL else ""
    return ('<h3>Packs and price</h3><div class="tablewrap"><table class="packs ptab"><thead><tr><th>Pack</th><th>MRP</th><th>Our price</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>{prog}'
            '<p>Available at most co-operative societies (mandali) in Surat and Navsari districts. WhatsApp us your village for the nearest one.</p>'
            f'{deliv}{pay}<div class="p1buy"><div><div class="btns">{buy}{sc_wa("sc_order", "Order on WhatsApp")}{btn_call()}</div>' + (p1_ship_strip() if kind == "crop" else "") + '</div>'
            + (f'<div>{p1_quick_form("crops-sugarcane", "Get a call back")}</div>' if kind == "crop" else "") + '</div>')

def sc_dose_section(kind):
    return sec(sc_answer_box() + sc_dose_table() + sc_stage_chips() + sc_price_block(kind) + f'<p class="note">{RESULTS}</p>',
               "Dose per acre, stage by stage, and price", id="dose")

def sc_yt(v):
    return (f'<figure class="yt"><div class="yt-f"><iframe loading="lazy" src="https://www.youtube.com/embed/{v["vid"]}?rel=0" title="{esc(v["name"])}, {esc(v["place"])}" '
            'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div></figure>')
def sc_proof_section(n=3):
    cards = ""
    for v in SC_PROOF[:n]:
        cards += (f'<div class="sccard">{sc_yt(v)}<h3>{esc(v["name"])}</h3><p class="scmeta">{esc(v["place"])} &middot; variety {esc(v["variety"])}</p>'
                  f'<p><b>In the video:</b> {esc(v["said"])}</p><p class="note">{esc(SC_DISC)}</p></div>')
    return sec(f'<div class="scproofs">{cards}</div>', "Sugarcane farmers in their own words", "From our YouTube channel: what each farmer says in his or her own field.", tint=True, id="farmers")

def sc_mid():
    """Compact product and dose box for the middle of the germination page."""
    return ('<div class="scmid"><p class="scq">From planting: the Immunity programme</p><ul>'
            '<li>Immunity Granules <b>1 bag (8 kg) per vigha</b> with every fertilizer dose, mixed evenly with your regular fertilizer.</li>'
            '<li>Immunity Sugarcane Special <b>500 ml per vigha</b> near the root zone, by drip or drench, right after planting or as soon as possible.</li></ul>'
            f'<div class="btns">{sc_wa("sc_planted", "WhatsApp my stage")}<a class="btn btn-line" href="/crops/sugarcane#dose">Full dose table and price</a></div>'
            f'<p class="note">{RESULTS}</p></div>')

def sc_video_ld():
    return [{"@context": "https://schema.org", "@type": "VideoObject", "name": f'{v["name"]}, {v["place"]}: sugarcane {v["variety"]}', "description": v["said"] + " " + SC_DISC,
             "thumbnailUrl": f"https://i.ytimg.com/vi/{v['vid']}/hqdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{v['vid']}",
             "uploadDate": {"8Kqtrdanllk": "2026-09-03", "6lyzRwnubrQ": "2026-10-24", "ZL_T3ZDfqZM": "2026-02-12"}[v["vid"]] + "T09:00:00+05:30",
             "transcript": v["said"], "inLanguage": "gu", "publisher": {"@id": SITE + "/#org"}} for v in SC_PROOF]

def sc_offer_ld():
    """Product + Offer markup for the packs that have an owner-given price."""
    if not sc_price_known(): return []
    p = PBY["immunity-sugarcane-special"]
    return [{"@context": "https://schema.org", "@type": "Product", "@id": f"{SITE}/products/{p['slug']}#product", "name": p["name"], "description": p["line"], "brand": {"@type": "Brand", "name": "Immunity"},
             "manufacturer": {"@id": SITE + "/#org"}, "image": f"{SITE}/assets/img/products/{p['slug']}.webp",
             "offers": [{"@type": "Offer", "name": pk, "price": str(SC_PRICE[pk]), "priceCurrency": "INR", "availability": "https://schema.org/InStock",
                         "priceSpecification": [{"@type": "UnitPriceSpecification", "price": str(SC_PRICE[pk]), "priceCurrency": "INR"},
                                                {"@type": "UnitPriceSpecification", "priceType": "https://schema.org/ListPrice", "price": str(SC_MRP[pk]), "priceCurrency": "INR"}],
                         "url": SITE + "/products/immunity-sugarcane-special", "seller": {"@id": SITE + "/#org"}} for pk in SC_PACKS if SC_PRICE.get(pk)]}]

def sc_product_first():
    """Product page first screen under the hero: pack selector with price, coverage, where to buy, order. The dose lives once, in #dose."""
    def lab(pk):
        if SC_PRICE.get(pk): return f'{esc(pk)} &middot; Rs {SC_PRICE[pk]:,} <s>MRP Rs {SC_MRP[pk]:,}</s>'
        return f'{esc(pk)} &middot; price on WhatsApp'
    opts = "".join(f'<label><input type="radio" name="scpack" value="{esc(pk)}"{" checked" if pk == "1 L" else ""}><span>{lab(pk)}</span></label>' for pk in SC_PACKS)
    return sec(f'<h3>Choose a pack</h3><div class="scpacks" role="radiogroup" aria-label="Pack size">{opts}</div>'
               '<p><b>Coverage:</b> 1 litre is enough for one root-zone application on 1 acre (500 ml per vigha). '
               'One acre needs 3 litres for the 3 root-zone applications in a season, so a 5 litre pack covers them with 2 litres left for sprays at 50 ml per pump.</p>'
               + (f"<p><b>Delivery:</b> {esc(SC_DELIVERY)}</p>" if SC_DELIVERY else '<p><b>Where to get it:</b> most co-operative societies (mandali) in Surat and Navsari districts, or order on WhatsApp.</p>')
               + f'<div class="p1buy"><div><div class="btns">{sc_wa("sc_order", "Order on WhatsApp")}{btn_call()}<a class="btn btn-line" href="#dose">Dose table</a></div>{p1_ship_strip()}</div>'
               f'<div>{p1_quick_form("products-sugarcane-special", "Get a call back")}</div></div>')

def sc_label_facts():
    p = PBY["immunity-sugarcane-special"]
    return sec('<table class="packs ptab"><tbody>'
               f'<tr><td>Form</td><td>{esc(p["form"])}</td></tr><tr><td>Packs</td><td>{esc(", ".join(p["packs"]))}</td></tr>'
               f'<tr><td>Category</td><td>{esc(P2_GRADE.get("immunity-sugarcane-special") or "Biostimulant under the Fertiliser Control Order; the Schedule VI grade is printed on the pack label")}</td></tr>'
               '<tr><td>Batch, expiry, storage</td><td>Read the label on your pack before use</td></tr>'
               f'<tr><td>Made by</td><td>{esc(NAME)}, Shihor, Bhavnagar, Gujarat</td></tr>'
               '<tr><td>Used with</td><td><a href="/products/immunity-granules">Immunity Granules</a> and <a href="/products/immunity-gold">Immunity Gold</a></td></tr>'
               '</tbody></table><p class="note">Designed to support germination, root growth and even crop growth in sugarcane. It is not a pesticide and does not cure disease. No result is guaranteed.</p>', "Label facts", tint=True)

SC_JS = ("(function(){var lg=document.documentElement.lang||'en';lg=(lg==='gu'||lg==='hi')?lg:'en';"
         "var S={plant:['Planting pending','રોપણી બાકી','रोपाई बाकी'],planted:['Planting done','રોપણી થઈ ગઈ','रोपाई हो गई'],ratoon:['Ratoon: cut and first irrigation done','ખૂંટ: કાપણી અને પ્રથમ પિયત થઈ ગયું','पेड़ी: कटाई और पहली सिंचाई हो गई'],"
         "fert2:['2nd fertilizer dose','ખાતરનો 2જો ડોઝ','खाद की दूसरी खुराक'],fert3:['3rd fertilizer dose','ખાતરનો 3જો ડોઝ','खाद की तीसरी खुराक'],spray:['Spray due (25 or 60 days)','છંટકાવનો સમય (25 કે 60 દિવસ)','छिड़काव का समय (25 या 60 दिन)']};"
         "var i={en:0,gu:1,hi:2}[lg],pack='1 L';"
         "function msg(k){var st=k.slice(3);if(k==='sc_order')return ['SUGARCANE, order: Immunity Sugarcane Special, pack: '+pack+', acres: ___, village/district: ___','શેરડી, ઓર્ડર: ઇમ્યુનિટી શુગરકેન સ્પેશિયલ, પેક: '+pack+', એકર: ___, ગામ/જિલ્લો: ___','गन्ना, ऑर्डर: इम्युनिटी शुगरकेन स्पेशल, पैक: '+pack+', एकड़: ___, गाँव/जिला: ___'][i];"
         "var s=S[st]?S[st][i]:'___';return ['SUGARCANE, stage: '+s+', acres: ___, village/district: ___','શેરડી, સ્ટેજ: '+s+', એકર: ___, ગામ/જિલ્લો: ___','गन्ना, स्टेज: '+s+', एकड़: ___, गाँव/जिला: ___'][i]}"
         "function set(){document.querySelectorAll('a[data-wak^=\"sc\"]').forEach(function(a){a.href='https://wa.me/919978791167?text='+encodeURIComponent(msg(a.dataset.wak)+'\\nsource=gujaratbio.com'+location.pathname+(localStorage.getItem('gbo_utm_source')?' utm='+[localStorage.getItem('gbo_utm_source'),localStorage.getItem('gbo_utm_campaign')].filter(Boolean).join('/'):''))})}"
         "try{set()}catch(e){}document.querySelectorAll('input[name=scpack]').forEach(function(r){r.addEventListener('change',function(){pack=r.value;try{set()}catch(e){}})})})();")

SC_CSS = (".schero .scdose{list-style:none;padding:0;margin:4px 0 10px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px}"
          ".schero .scdose li{background:rgba(255,255,255,.12);border-radius:10px;padding:8px 10px}.schero .scdose b{display:block;font-family:'Baloo 2',sans-serif;font-size:1.25rem;line-height:1.1;color:#f6dfa4}"
          ".schero .scdose span{font-size:.82rem;line-height:1.25;display:block}.schero .scprice{margin:0 0 6px;font-weight:700}"
          ".schero .scproof{margin:0 0 12px;font-size:.95rem}.schero .scproof span{display:block;font-size:.8rem;opacity:.85}"
          ".scq{font-weight:700;margin:0 0 6px}.scq2{font-weight:700;margin:18px 0 8px}.scchips a.chip{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;text-decoration:none;font-weight:600;color:var(--ink)}"
          ".scproofs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.sccard{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:12px}.sccard h3{margin:10px 0 2px}.scmeta{margin:0 0 8px;color:var(--ink2);font-size:.92rem}"
          ".scmid{border:2px solid var(--leaf);border-radius:var(--r);padding:14px 16px;margin:18px 0;background:#fff}"
          ".scpacks{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}.scpacks label{cursor:pointer}.scpacks input{position:absolute;opacity:0}"
          ".scpacks s{font-weight:400;opacity:.7;margin-left:4px}.scpacks span{display:inline-block;border:2px solid var(--line);border-radius:10px;padding:8px 14px;font-weight:700}.scpacks input:checked+span{border-color:var(--leaf);background:var(--turl)}"
          ".scpacks input:focus-visible+span{outline:2px solid var(--leafd)}"
          ".scthumb{display:none}@media(max-width:820px){.scproofs{grid-template-columns:1fr}}"
          "@media(max-width:720px){.schero .scdose{gap:6px}.schero .scdose li{padding:6px 7px}.schero .scdose b{font-size:1.02rem}.schero .scdose span{font-size:.74rem}"
          ".schero .scproof{font-size:.86rem;margin-bottom:10px}.schero .mside{display:none}.schero .trust{display:none}"
          ".scthumb{display:block;float:right;width:64px;margin:0 0 6px 10px}.scthumb img{width:64px;height:auto;max-height:150px;object-fit:contain;background:#fff;border-radius:8px}}")
