# Sugarcane sales funnel blocks (27 Dec 2026) for /crops/sugarcane, /products/immunity-sugarcane-special and
# /crop-problems/sugarcane-poor-germination. exec'd by build.py after the mango blocks; uses build.py helpers.
#
# ONE SOURCE FOR NUMBERS. Every dose below is copied from ganna.in/sugarcane-dosage-schedule/ (the owner's
# current programme), so gujaratbio.com, ganna.in and WhatsApp replies say the same thing. Change a dose here and
# on ganna.in together, never one alone.
# PRICES: None means "not approved by the owner for the website yet": the page then shows "today's price on
# WhatsApp" and no Product/Offer markup. Fill in owner-approved rupee amounts only (ints), then rebuild.
SC_PRICE = {  # Immunity Sugarcane Special, farmer price in rupees per pack  [OWNER CONFIRM]
    "250 ml": None, "500 ml": None, "1 L": None, "5 L": None}
SC_PRICE_GOLD = {"250 ml": None, "500 ml": None, "1 L": None, "5 L": None}   # [OWNER CONFIRM]
SC_PRICE_GRAN = {"8 kg": None}                                                # [OWNER CONFIRM]
SC_DELIVERY = None   # e.g. "Free delivery on orders of Rs ___ and above; courier extra below that"  [OWNER CONFIRM]
SC_PAY = None        # e.g. "Advance by UPI or QR"  [OWNER CONFIRM]
SC_BUY_URL = None    # online checkout link (Razorpay or shop), if the owner wants one  [OWNER CONFIRM]
SC_PACKS = ["250 ml", "500 ml", "1 L", "5 L"]
SC_PAGES = ("/crops/sugarcane", "/products/immunity-sugarcane-special", "/crop-problems/sugarcane-poor-germination")
# Gujarati equivalents on ganna.in (hreflang gu, and canonical of the gujaratbio.com /gu/ copies)
SC_GANNA = {"/crops/sugarcane": "https://ganna.in/", "/products/immunity-sugarcane-special": "https://ganna.in/products/immunity-sugarcane-special/",
            "/crop-problems/sugarcane-poor-germination": "https://ganna.in/blog/sugarcane-germination-gap/"}

# Dose schedule: (stage, product, per vigha, per acre, method, timing). 1 acre = 2.5 Gujarat vigha.
SC_DOSE = [
    ("At planting", "Immunity Granules", "8–12 kg", "20–30 kg", "Apply in the furrow, in the root zone", "At planting"),
    ("Early drench", "Immunity Sugarcane Special", "0.5–0.7 litre", "1.25–1.75 litres", "Drench to the root zone with irrigation water", "After the first irrigation, or 3–4 days after herbicide"),
    ("First spray", "Sugarcane Special + Immunity Gold", "250 ml + 250 ml (4–5 pumps)", "625 ml + 625 ml (10–12 pumps)", "Foliar spray, 45–50 ml of each in a 15 litre pump", "2–4 leaf stage"),
    ("Repeat sprays", "Sugarcane Special + Immunity Gold", "Same as first spray", "Same as first spray", "Foliar spray", "Every 15–25 days, 2–3 more sprays as the crop needs"),
    ("With fertilizer doses", "Immunity Granules", "1 bag", "1 bag (as per the programme)", "With each main fertilizer dose", "As per the programme"),
]
SC_ANSWER = ("For one acre (2.5 Gujarat vigha), drench 1.25 to 1.75 litres of Immunity Sugarcane Special after the first irrigation, "
             "or 3 to 4 days after herbicide. At the 2 to 4 leaf stage, spray 625 ml Sugarcane Special with 625 ml Immunity Gold, "
             "45 to 50 ml of each per 15 litre pump, and repeat every 15 to 25 days.")
SC_HERB = "If herbicide was applied, drench 3 to 4 days after it. The programme can be used with chemical fertilizers, fungicides and pesticides; call us first about any specific tank mix."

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
    ("How much Immunity Granules per acre at planting?", "20 to 30 kg per acre (8 to 12 kg per vigha) at planting, and then 1 bag with each main fertilizer dose, as per the programme."),
    ("How long after herbicide should I drench?", "Drench Immunity Sugarcane Special 3 to 4 days after the herbicide (weedicide) application."),
    ("Can I mix it with fertilizers and pesticides?", "The programme can be used with chemical fertilizers, fungicides and pesticides. Call us before you mix it with any specific product in one tank."),
    ("Where can I buy it in Surat and Navsari?", "Immunity products are available at most co-operative societies (mandali) in Surat and Navsari districts. WhatsApp us your village and we will tell you the nearest one."),
    ("What is the price of Immunity Sugarcane Special?", "Send your pack size and village on WhatsApp and we will reply with today's price and the nearest place to buy."),
]

# ------------------------------------------------------------------ WhatsApp
SC_STAGES = [("plant", "Planting pending"), ("planted", "Planting done"), ("irr", "First irrigation due"),
             ("herb", "Herbicide applied"), ("leaf", "2–4 leaves"), ("grown", "Grown cane or ratoon")]
def sc_msg(stage="___"):
    return f"SUGARCANE, stage: {stage}, acres: ___, village/district: ___ (source=gujaratbio.com)"
def sc_wa(key, label, cls="btn btn-wa"):
    stage = dict(SC_STAGES).get(key.replace("sc_", ""), "___")
    msg = sc_msg(stage) if key != "sc_order" else "SUGARCANE, order: Immunity Sugarcane Special, pack: ___, acres: ___, village/district: ___ (source=gujaratbio.com)"
    return f'<a class="{cls}" href="{wa(msg)}" data-ev="click_whatsapp" data-wak="{key}">{WA_SVG}{esc(label)}</a>'

def _price_txt(d, pk):
    v = d.get(pk)
    return f"Rs {v:,}" if v else None
def sc_price_known(): return all(SC_PRICE.get(p) for p in SC_PACKS)

# ------------------------------------------------------------------ blocks
def sc_hero(path, kind):
    if kind == "crop":
        cr = [("Crops", "/crops"), ("Sugarcane", None)]; h1 = "Sugarcane farming guide: Immunity dose per acre"
        side = '<div class="pairpics">' + pimg(PBY["immunity-sugarcane-special"]) + pimg(PBY["immunity-granules"]) + pimg(PBY["immunity-gold"]) + "</div>"
    else:
        cr = [("Products", "/products"), ("Sugarcane Special", None)]; h1 = "Immunity Sugarcane Special"
        side = '<div class="pairpics">' + pimg(PBY["immunity-sugarcane-special"]) + "</div>"
    crumbs = '<div class="crumbs"><a href="/">Home</a>' + "".join(f' / <a href="{u}">{esc(n)}</a>' if u else f' / {esc(n)}' for n, u in cr) + "</div>"
    pr = _price_txt(SC_PRICE, "1 L")
    price = f"1 litre: {pr}" if pr else "Packs 250 ml, 500 ml, 1 L and 5 L. Today's price on WhatsApp"
    v = SC_PROOF[0]
    return (f'<section class="hero mhero schero"><div class="wrap"><div class="hero-grid"><div>{crumbs}' +
            (f'<div class="scthumb">{pimg(PBY["immunity-sugarcane-special"])}</div>' if kind != "crop" else "") +
            f'<p class="kick">Immunity Sugarcane Programme: Sugarcane Special + Granules + Gold</p><h1>{esc(h1)}</h1><p class="lead"></p>'
            '<ul class="scdose"><li><b>20–30 kg</b><span>Granules per acre at planting</span></li>'
            '<li><b>1.25–1.75 L</b><span>Sugarcane Special per acre, first drench</span></li>'
            '<li><b>625 + 625 ml</b><span>Special + Gold per acre, each spray</span></li></ul>'
            f'<p class="scprice">{esc(price)}</p>'
            f'<p class="scproof">{esc(v["name"])}, {esc(v["place"])}: {esc(v["short"])} <span>{esc(SC_DISC)}</span></p>'
            f'<div class="btns mcta">{sc_wa("sc", "Get my dose on WhatsApp")}<a class="btn btn-line" href="#dose" data-ev="sc_dose_click">See dose &amp; price</a></div>'
            f'<p class="trust">Gujarat Bio Organics, Bhavnagar &middot; working with sugarcane growers in South Gujarat since 2006</p></div>'
            f'<div class="mside">{side}</div></div></div></section>')

def sc_answer_box():
    return (f'<div class="answer scans"><p class="scq">How much Immunity Sugarcane Special per acre?</p><p>{esc(SC_ANSWER)}</p></div>')

def sc_dose_table():
    rows = "".join(f"<tr><td>{esc(s)}</td><td>{esc(p)}</td><td>{esc(v)}</td><td>{esc(a)}</td><td>{esc(m)}</td><td>{esc(t)}</td></tr>" for s, p, v, a, m, t in SC_DOSE)
    return ('<div class="tablewrap"><table class="packs sctab"><thead><tr><th>Stage</th><th>Product</th><th>Per vigha</th><th>Per acre</th><th>Method</th><th>Timing</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="note">1 acre = 2.5 Gujarat vigha. {esc(SC_HERB)}</p>')

def sc_stage_chips():
    return ('<p class="scq2">What stage is your sugarcane at? One tap opens WhatsApp with your stage typed in.</p><div class="chips scchips">'
            + "".join(sc_wa("sc_" + k, n, "chip") for k, n in SC_STAGES) + "</div>")

def sc_price_block():
    rows = ""
    for pk in SC_PACKS:
        t = _price_txt(SC_PRICE, pk) or "Today's price on WhatsApp"
        rows += f"<tr><td>{esc(pk)}</td><td><b>{esc(t)}</b></td></tr>"
    prog = ('<p><b>Full programme for one acre</b> (worked out from the dose table): about 3.1 to 4.25 litres of Sugarcane Special, '
            '1.9 to 2.5 litres of Immunity Gold, and 20 to 30 kg of Granules at planting plus 1 bag with each main fertilizer dose.</p>')
    deliv = f"<p>{esc(SC_DELIVERY)}</p>" if SC_DELIVERY else ""
    pay = f'<p class="note">{esc(SC_PAY)}</p>' if SC_PAY else ""
    buy = f'<a class="btn btn-sun" href="{esc(SC_BUY_URL)}" data-ev="add_to_cart" rel="noopener">Buy online</a>' if SC_BUY_URL else ""
    return (f'<h3>Immunity Sugarcane Special: packs and price</h3><table class="packs ptab"><tbody>{rows}</tbody></table>{prog}'
            '<p>Available at most co-operative societies (mandali) in Surat and Navsari districts. WhatsApp us your village for the nearest one.</p>'
            f'{deliv}{pay}<div class="btns">{buy}{sc_wa("sc_order", "Order on WhatsApp")}{btn_call()}</div>')

def sc_dose_section(kind):
    return sec(sc_answer_box() + sc_dose_table() + sc_stage_chips() + sc_price_block() + f'<p class="note">{RESULTS}</p>',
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
    return ('<div class="scmid"><p class="scq">At planting: the Immunity programme</p><ul>'
            '<li>Immunity Granules <b>8–12 kg per vigha</b> (20–30 kg per acre) in the furrow at planting.</li>'
            '<li>Immunity Sugarcane Special <b>0.5–0.7 litre per vigha</b> (1.25–1.75 litres per acre) as a drench after the first irrigation, or 3–4 days after herbicide.</li></ul>'
            f'<div class="btns">{sc_wa("sc_planted", "WhatsApp my stage")}<a class="btn btn-line" href="/crops/sugarcane#dose">Full dose table and price</a></div>'
            f'<p class="note">{RESULTS}</p></div>')

def sc_video_ld():
    return [{"@context": "https://schema.org", "@type": "VideoObject", "name": f'{v["name"]}, {v["place"]}: sugarcane {v["variety"]}', "description": v["said"] + " " + SC_DISC,
             "thumbnailUrl": f"https://i.ytimg.com/vi/{v['vid']}/hqdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{v['vid']}",
             "uploadDate": {"8Kqtrdanllk": "2026-09-03", "6lyzRwnubrQ": "2026-10-24", "ZL_T3ZDfqZM": "2026-02-12"}[v["vid"]] + "T09:00:00+05:30",
             "transcript": v["said"], "inLanguage": "gu", "publisher": {"@id": SITE + "/#org"}} for v in SC_PROOF]

def sc_offer_ld():
    """Product + Offer markup only when every pack has an owner-approved price."""
    if not sc_price_known(): return []
    p = PBY["immunity-sugarcane-special"]
    return [{"@context": "https://schema.org", "@type": "Product", "name": p["name"], "description": p["line"], "brand": {"@type": "Brand", "name": "Immunity"},
             "manufacturer": {"@id": SITE + "/#org"}, "image": f"{SITE}/assets/img/products/{p['slug']}.webp",
             "offers": [{"@type": "Offer", "name": pk, "price": str(SC_PRICE[pk]), "priceCurrency": "INR", "availability": "https://schema.org/InStock",
                         "url": SITE + "/products/immunity-sugarcane-special", "seller": {"@id": SITE + "/#org"}} for pk in SC_PACKS]}]

def sc_product_first():
    """Product page first screen under the hero: pack selector, coverage, dose summary, delivery, order."""
    opts = "".join(f'<label><input type="radio" name="scpack" value="{esc(pk)}"{" checked" if pk == "1 L" else ""}><span>{esc(pk)}'
                   + (f' &middot; {esc(_price_txt(SC_PRICE, pk))}' if _price_txt(SC_PRICE, pk) else "") + "</span></label>" for pk in SC_PACKS)
    return sec(f'<div class="grid two"><div><h3>Choose a pack</h3><div class="scpacks" role="radiogroup" aria-label="Pack size">{opts}</div>'
               + ("" if sc_price_known() else "<p>Today's price for each pack on WhatsApp.</p>") +
               '<p><b>Coverage:</b> 1 litre covers the first drench on about 1.4 to 2 vigha (0.6 to 0.8 acre). One acre needs about 3.1 to 4.25 litres for the full programme of one drench and 3 to 4 sprays.</p>'
               + (f"<p><b>Delivery:</b> {esc(SC_DELIVERY)}</p>" if SC_DELIVERY else '<p><b>Where to get it:</b> most co-operative societies (mandali) in Surat and Navsari districts, or order on WhatsApp.</p>')
               + f'<div class="btns">{sc_wa("sc_order", "Order on WhatsApp")}<a class="btn btn-line" href="#dose">Dose table</a></div></div>'
               f'<div><h3>Dose in short</h3>{sc_answer_box()}<p class="note">{esc(SC_HERB)}</p></div></div>')

def sc_label_facts():
    p = PBY["immunity-sugarcane-special"]
    return sec('<table class="packs ptab"><tbody>'
               f'<tr><td>Form</td><td>{esc(p["form"])}</td></tr><tr><td>Packs</td><td>{esc(", ".join(p["packs"]))}</td></tr>'
               '<tr><td>Composition</td><td>As printed on the pack label</td></tr>'
               '<tr><td>Batch, expiry, storage</td><td>Read the label on your pack before use</td></tr>'
               f'<tr><td>Made by</td><td>{esc(NAME)}, Shihor, Bhavnagar, Gujarat</td></tr>'
               '<tr><td>Used with</td><td><a href="/products/immunity-granules">Immunity Granules</a> and <a href="/products/immunity-gold">Immunity Gold</a></td></tr>'
               '</tbody></table>', "Label facts", tint=True)

SC_JS = ("(function(){var lg=document.documentElement.lang||'en';lg=(lg==='gu'||lg==='hi')?lg:'en';"
         "var S={plant:['Planting pending','રોપણી બાકી','रोपाई बाकी'],planted:['Planting done','રોપણી થઈ ગઈ','रोपाई हो गई'],irr:['First irrigation due','પ્રથમ પિયત બાકી','पहली सिंचाई बाकी'],"
         "herb:['Herbicide applied','ઘાસ મારવાની દવા આપી','खरपतवारनाशी डाला'],leaf:['2–4 leaves','2–4 પાન','2–4 पत्ते'],grown:['Grown cane or ratoon','મોટી શેરડી અથવા ખૂંટ','बड़ा गन्ना या पेड़ी']};"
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
          ".scpacks span{display:inline-block;border:2px solid var(--line);border-radius:10px;padding:8px 14px;font-weight:700}.scpacks input:checked+span{border-color:var(--leaf);background:var(--turl)}"
          ".scpacks input:focus-visible+span{outline:2px solid var(--leafd)}"
          ".scthumb{display:none}@media(max-width:820px){.scproofs{grid-template-columns:1fr}}"
          "@media(max-width:720px){.schero .scdose{gap:6px}.schero .scdose li{padding:6px 7px}.schero .scdose b{font-size:1.02rem}.schero .scdose span{font-size:.74rem}"
          ".schero .scproof{font-size:.86rem;margin-bottom:10px}.schero .mside{display:none}.schero .trust{display:none}"
          ".scthumb{display:block;float:right;width:64px;margin:0 0 6px 10px}.scthumb img{width:64px;height:auto;max-height:150px;object-fit:contain;background:#fff;border-radius:8px}}")
