# Immunity Humic Acid product page (2 Jan 2027). Owner chose "Price on WhatsApp": no price figures on this page.
# Forms, grades and pack sizes are the owner's own (1 Jan 2027). Dose stays "follow the label". Do not change without the owner.
HUMIC_P = dict(slug="immunity-humic-acid", group="soil", crop="", name="Immunity Humic Acid",
               line="Humic acid in liquid, granules and powder, in our FCO-approved grades. Ask today's price on WhatsApp.")
_HB = "https://b2b.gujaratbio.com"
_HUMIC_GRADES = [
    ("Liquid", ["Humates 12.5%", "Humates and fulvates 22%", "Humic and fulvic acid 25.05%"], "Drip, soil drench, foliar spray"),
    ("Granules", ["Humic acid 1.5% granules", "Humic acid 51% granular"], "With basal fertilizer, broadcasting"),
    ("Powder", ["Humic acid 5% powder", "Potassium humate 49% powder", "Humic and fulvic acid 76% powder"], "Dissolve for drip, soil drench, foliar spray"),
]
_HUMIC_LABELS = [("immunity-humates-12-5-liquid", "Humates 12.5% liquid"), ("immunity-humates-and-fulvates-22-liquid", "Humates and fulvates 22% liquid"),
                 ("immunity-humic-and-fulvic-acid-25-05-liquid", "Humic and fulvic acid 25.05% liquid"), ("immunity-humic-acid-1-5-granules", "Humic acid 1.5% granules"),
                 ("immunity-humic-acid-51-granular", "Humic acid 51% granular"), ("immunity-humic-acid-5-powder", "Humic acid 5% powder"),
                 ("immunity-potassium-humate-49-powder", "Potassium humate 49% powder"), ("immunity-humic-and-fulvic-acid-76-powder", "Humic and fulvic acid 76% powder")]
_HUMIC_PACKS = [("Granules", "1 kg to 50 kg bags, plus 700 kg and 1000 kg jumbo bags"),
                ("Powder", "500 g to 25 kg"),
                ("Liquid", "250 ml to 200 L drum, plus 35 L carboy and 1000 L IBC tank")]
HUMIC_FAQ = [
    ("What is the price of Immunity Humic Acid?", "The price depends on the grade, the form and the pack size. Send the grade, pack size and your location on WhatsApp and our team sends today's price."),
    ("What is the price of 1 kg of humic acid?", "Our 1 kg packs come in granules and powder. Send the grade you want and your location on WhatsApp for today's price of the 1 kg pack."),
    ("What is the price of a 25 kg bag of humic acid?", "Granules and powder both come in 25 kg bags. Send the grade and your location on WhatsApp and we send today's price for the bag."),
    ("What is the price of 1 litre of liquid humic acid?", "Our liquid grades come from 250 ml up. Send the grade and your location on WhatsApp for today's price of the 1 litre pack."),
    ("Do you sell humic acid 98%?", "Our farmer packs are the FCO-approved grades listed on this page. For bulk buyers we also supply potassium humate 98% flakes; see our potassium humate page for bulk buyers."),
    ("How much humic acid should I use per acre?", "Follow the dose on the label of the grade you buy. The right amount depends on the grade, your crop, its stage and your soil. Send these on WhatsApp and our team will tell you how to use it in your field."),
    ("Which form should I choose: liquid, granules or powder?", "Granules go in the soil with your basal fertilizer. Liquid and powder go through drip, as a soil drench or as a foliar spray. Our guide on how to use humic acid explains each way."),
    ("Is Immunity Humic Acid approved?", "Our humic and fulvic grades are Schedule VI grades under the Fertiliser Control Order, covered by our Gujarat NOC."),
    ("Can I use it in my kitchen garden or lawn?", "Yes. The smaller packs, such as 250 ml liquid, 500 g powder and 1 kg granules, suit a kitchen garden, pots or a lawn. Follow the label dose."),
]

def humic_product_page():
    path = "/products/immunity-humic-acid"; start(path); p = HUMIC_P
    q = "?product=" + quote(p["name"])
    wa_msg = "Hello Gujarat Bio Organics, please send today's price of Immunity Humic Acid. Grade: / Pack size: / Location:"
    body = hero(p["name"], "Humic acid from Gujarat Bio Organics in liquid, granules and powder, made at our own plant in Shihor, Bhavnagar. Send the grade and pack size on WhatsApp for today's price.",
                [("Products", "/products"), ("Humic Acid", None)])
    packs = "".join(f"<p><b>{esc(f)}:</b> {esc(s)}</p>" for f, s in _HUMIC_PACKS)
    body += sec(f'''<div class="pbox"><div class="pshot">{pimg(p)}</div><div><p><b>Forms:</b> Liquid, granules and powder</p><p><b>Range:</b> For soil</p>{packs}
<p><b>Price:</b> on WhatsApp. Send the grade, pack size and your location, and our team sends today's price.</p>
<div class="btns">{btn_wa(wa_msg, "Ask price on WhatsApp")}{btn_call("Call for price")}{btn_enq("Send enquiry for price", q)}<a class="btn btn-line" href="/where-to-buy">Where to buy</a></div></div></div>''', id="buy")
    rows = "".join(f"<tr><td>{esc(f)}</td><td>{esc(', '.join(g))}</td><td>{esc(u)}</td></tr>" for f, g, u in _HUMIC_GRADES)
    body += sec('<p class="prose">All eight are Schedule VI grades under the Fertiliser Control Order, covered by our Gujarat NOC.</p>'
                f'<div class="tablewrap"><table class="packs"><thead><tr><th>Form</th><th>Grades</th><th>How it is used</th></tr></thead><tbody>{rows}</tbody></table></div>',
                "Our humic acid grades", tint=True)
    imgs = "".join(f'<img alt="Immunity Humic Acid {esc(n)} label" decoding="async" height="600" loading="lazy" src="/assets/img/products/humic/{s}.webp" style="width:100%;height:auto;border-radius:12px" width="600">' for s, n in _HUMIC_LABELS)
    body += sec(f'<div class="humic-labels" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px">{imgs}</div>', "Labels of each grade")
    body += sec('<div class="prose"><p>Humic acid prices in the market vary a lot, and a low price on a bag does not tell you what is inside. These are the things that decide the price of a humic product:</p>'
                '<ul><li>The grade: how much humic and fulvic acid the product has, as written on the label.</li>'
                '<li>The form: liquid, granules or powder.</li>'
                '<li>The pack size, from a small garden pack to a jumbo bag or IBC tank.</li>'
                '<li>Whether it is made with potassium or with sodium.</li>'
                '<li>Where it has to be delivered.</li></ul>'
                '<p>Before you buy any humic acid, read our guide on <a href="/guides/how-to-check-humic-acid-quality">how to check humic acid quality</a>.</p></div>',
                "What decides the price of humic acid", tint=True)
    body += sec('<div class="prose"><p>Follow the dose on the label of the grade you buy. The right amount and timing depend on your crop, its stage and your soil. '
                'Send us your crop, stage and location on WhatsApp and our team will tell you how to use it in your field.</p>'
                '<p>Read <a href="/guides/how-to-use-humic-acid">how to use humic acid</a> for soil, drip, spray and seed use, and <a href="/guides/humic-acid-by-crop">humic acid by crop</a> for when it fits in each crop.</p></div>',
                "How to use it")
    body += sec(f'<div class="prose"><p>Buying in bulk, for your own brand or for export? See our <a href="{_HB}/humic-acid-manufacturer-india">humic acid manufacturer</a> page and our <a href="{_HB}/potassium-humate-manufacturer-india">potassium humate</a> page for bulk buyers.</p></div>',
                "Bulk and export", tint=True)
    body += sec(faq_html(HUMIC_FAQ), "Questions")
    body += xl(sec('<p class="prose">' + " &middot; ".join(f'<a href="{u}">{esc(n)}</a>' for u, n in _HG) + "</p>", "Our humic acid guides", tint=True))
    body += enquiry_box("", p["name"])
    _ip = {"@context": "https://schema.org", "@type": "ItemPage", "url": SITE + path, "name": p["name"], "inLanguage": "en-IN", "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#org"}}
    render(path, "Immunity Humic Acid: Price, Packs and Grades | GBO",
           "Immunity Humic Acid in liquid, granules and powder, in FCO-approved grades. Packs from 250 ml and 500 g up to 1000 L IBC. Ask today's price on WhatsApp.",
           body, [faq_ld(HUMIC_FAQ), _ip], [("Products", "/products"), (p["name"], None)], "0.8",
           og="/assets/img/products/humic/immunity-humic-acid-51-granular.webp")
