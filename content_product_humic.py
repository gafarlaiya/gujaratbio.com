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
_HUMIC_PRICE_ROWS = [("Granules", "1 kg to 50 kg bags", "Today's price on WhatsApp"),
                     ("Granules", "700 kg and 1000 kg jumbo bags", "Bulk price on WhatsApp"),
                     ("Powder", "500 g to 25 kg", "Today's price on WhatsApp"),
                     ("Liquid", "250 ml to 35 L carboy", "Today's price on WhatsApp"),
                     ("Liquid", "200 L drum and 1000 L IBC tank", "Bulk price on WhatsApp")]
HUMIC_FAQ = [
    ("What is the price of Immunity Humic Acid?", "The price depends on the grade, the form and the pack size. Send the grade, pack size and your location on WhatsApp and our team sends today's price."),
    ("What is the price of 1 kg of humic acid?", "Our 1 kg packs come in granules and powder. Send the grade you want and your location on WhatsApp for today's price of the 1 kg pack."),
    ("What is the price of a 25 kg bag of humic acid?", "Granules and powder both come in 25 kg bags. Send the grade and your location on WhatsApp and we send today's price for the bag."),
    ("What is the price of 1 litre of liquid humic acid?", "Our liquid grades come from 250 ml up. Send the grade and your location on WhatsApp for today's price of the 1 litre pack."),
    ("Do you sell humic acid 98%?", "Our farmer packs are the FCO-approved grades listed on this page. For bulk buyers we also supply potassium humate 98% flakes; see our potassium humate page for bulk buyers."),
    ("How much humic acid should I use per acre?", "Follow the dose on the label of the grade you buy. The right amount depends on the grade, your crop, its stage and your soil. Send these on WhatsApp and our team will tell you how to use it in your field."),
    ("Which form should I choose: liquid, granules or powder?", "Granules go in the soil with your basal fertilizer. Liquid and powder go through drip, as a soil drench or as a foliar spray. Our guide on how to use humic acid explains each way."),
    ("Is Immunity Humic Acid approved?", "Our humic and fulvic grades are Schedule VI grades under the Fertiliser Control Order, covered by our Gujarat NOC."),
    ("Is humic acid a fertilizer?", "No. Humic acid is a soil helper. It does not replace NPK or organic manure, but it helps the plant get more from the fertilizer you already give."),
    ("Which is the best humic acid brand in India?", "We do not rank other brands. On any bag, check the FCO grade, whether it is potassium or sodium, and who made it. Immunity Humic Acid is made by us, with potassium, in FCO Schedule VI grades."),
    ("Is Immunity Humic Acid potassium humate or sodium humate?", "We make it with potassium, not sodium, so it does not add sodium to your soil."),
    ("What is the difference between humic acid and fulvic acid?", "Both come from humus. Humic acid has large molecules and works mostly in the soil. Fulvic acid has smaller molecules, dissolves at any pH and moves into the leaf more easily, so it suits foliar spray."),
    ("Do you deliver humic acid to my village?", "Yes. We dispatch across India from Bhavnagar by courier or transport, in 1 to 7 working days after you confirm the order, and share the tracking on WhatsApp."),
    ("How do I pay?", "Pay in advance by UPI or QR and send the screenshot on WhatsApp; we then dispatch."),
    ("Can I use it in my kitchen garden or lawn?", "Yes. The smaller packs, such as 250 ml liquid, 500 g powder and 1 kg granules, suit a kitchen garden, pots or a lawn. Follow the label dose."),
]

def humic_product_page():
    path = "/products/immunity-humic-acid"; start(path); p = HUMIC_P
    q = "?product=" + quote(p["name"])
    wa_msg = "Hello Gujarat Bio Organics, please send today's price of Immunity Humic Acid. Grade: / Pack size: / Location:"
    body = hero("Immunity Humic Acid: price, packs and grades", "Humic acid from Gujarat Bio Organics in liquid, granules and powder, made at our own plant in Shihor, Bhavnagar. Send the grade and pack size on WhatsApp for today's price.",
                [("Products", "/products"), ("Humic Acid", None)])
    packs = "".join(f"<p><b>{esc(f)}:</b> {esc(s)}</p>" for f, s in _HUMIC_PACKS)
    body += sec(f'''<div class="pbox"><div class="pshot">{pimg(p)}</div><div><p><b>Forms:</b> Liquid, granules and powder</p><p><b>Range:</b> For soil</p>{packs}
<p><b>Price:</b> on WhatsApp. Send the grade, pack size and your location, and our team sends today's price.</p>
<div class="btns">{btn_wa(wa_msg, "Ask price on WhatsApp")}{btn_call("Call for price")}{btn_enq("Send enquiry for price", q)}<a class="btn btn-line" href="/where-to-buy">Where to buy</a></div></div></div>''', id="buy")
    body += sec(answer("Immunity Humic Acid is humic acid made by Gujarat Bio Organics at our own plant in Shihor, Bhavnagar, from leonardite, with potassium. It helps soil hold water and nutrients near the roots, keeps micronutrients such as zinc and iron available, and supports root growth. It is a soil helper, not a fertilizer by itself."), "What Immunity Humic Acid is")
    prow = "".join(f"<tr><td>{esc(f)}</td><td>{esc(pk)}</td><td>{esc(pr)}</td></tr>" for f, pk, pr in _HUMIC_PRICE_ROWS)
    body += sec('<p class="prose">We send today\'s price for every pack on WhatsApp, because it changes with the grade, the pack and where it has to go. Tell us the form, the grade, the pack size and your village or city.</p>'
                f'<div class="tablewrap"><table class="packs"><thead><tr><th>Form</th><th>Packs</th><th>Price</th></tr></thead><tbody>{prow}</tbody></table></div>'
                f'<div class="btns">{btn_wa(wa_msg, "Ask today\'s price on WhatsApp")}</div>', "Humic acid price by pack", tint=True)
    body += sec('<div class="prose"><p>Pick the form by how you will give it to the crop.</p><ul>'
                '<li><strong>Granules</strong> (Humic acid 1.5% granules, Humic acid 51% granular): mix with your basal fertilizer at sowing or planting, or broadcast them. Slow and easy to handle.</li>'
                '<li><strong>Water-soluble powder</strong> (Humic acid 5% powder, Potassium humate 49% powder, Humic and fulvic acid 76% powder): dissolve it for drip, soil drench or foliar spray.</li>'
                '<li><strong>Liquid</strong> (Humates 12.5%, Humates and fulvates 22%, Humic and fulvic acid 25.05%): easy to measure, for drip and foliar spray.</li>'
                '<li><strong>Humic and fulvic acid together</strong>: for foliar spray and drip. The fulvic part moves into the leaf more easily. See <a href="/guides/fulvic-acid-uses">fulvic acid uses</a>.</li>'
                '</ul><p>Not sure which one fits? Send your crop, its stage and how you irrigate on WhatsApp, and our team will tell you which grade to take.</p></div>',
                "Liquid, granules or powder: which one to buy")
    body += sec('<div class="prose"><p>Many bags in the market say humic acid 98% or super potassium humate 98%. The number alone tells you little. Often it is solubility, how much of the powder dissolves, not how much humic acid is inside. A liquid with a lower number can carry more usable humic acid per rupee than a cheap 98% flake.</p>'
                '<p>The real question is how much sodium is in it. Humic acid made with caustic soda is sodium humate: it is cheaper to make, and repeated use adds sodium to your soil. We make Immunity Humic Acid with potassium, not sodium.</p>'
                '<p>When you compare any two bags, ask for the FCO grade on the label, the potassium and sodium figures, and the test method. Our guide on <a href="/guides/how-to-check-humic-acid-quality">how to check humic acid quality</a> gives seven simple checks, including one you can do with a glass of water at home.</p></div>',
                "Humic acid 98%: what to compare instead", tint=True)
    body += sec('<div class="prose"><p>Many brands sell humic acid in India, and many of them do not make it themselves. They buy humic acid in bulk and pack it under their own name. So the name on the bag tells you less than where the humic acid came from and how it was made.</p>'
                '<p>Most humic acid in the market comes from one of two sources:</p><ul>'
                '<li><strong>Cheap imported flakes and powder</strong>, often from China. Much of it is sodium humate, made with caustic soda, and it is often sold with a big number such as 98% on the bag.</li>'
                '<li><strong>Potassium-based grades made in India</strong> under FCO Schedule VI. The label names the grade, for example potassium humate 49% powder.</li>'
                '</ul><p>Whatever the brand, check these on the bag before you buy:</p><ul>'
                '<li>The FCO Schedule VI grade printed on the label.</li>'
                '<li>Potassium or sodium: ask for the potassium (K2O) and sodium (Na) figures.</li>'
                '<li>Who made it: "manufactured by" with a factory address, or only "marketed by". If it only says marketed by, ask who makes it.</li>'
                '<li>A batch number and an expiry date.</li>'
                f'</ul><p>Gujarat Bio Organics also makes humic acid in bulk for other companies to pack under their own brand. If you are a brand or a dealer, see our <a href="{_HB}/humic-acid-manufacturer-india">bulk humic acid</a> page.</p></div>',
                "Comparing humic acid brands in the market")
    body += sec('<div class="prose"><ul>'
                '<li><strong>Soil structure:</strong> it helps soil particles form crumbs, so hard or over-cropped soil lets in more air and water.</li>'
                '<li><strong>Nutrients near the roots:</strong> it holds nutrients so less is washed away, and the fertilizer you already apply goes further.</li>'
                '<li><strong>Micronutrients:</strong> it binds zinc and iron in a form roots can take up, even in high-pH soil.</li>'
                '<li><strong>Root growth:</strong> it supports early root development at sowing and transplanting.</li>'
                '<li><strong>Soil life:</strong> it gives soil microbes a better home, especially with compost or manure.</li>'
                '</ul><p>Results depend on your soil, crop, water and practice. Read the full guide: <a href="/guides/humic-acid">humic acid for plants</a>.</p></div>',
                "What humic acid does for plants and soil")
    body += sec('<div class="prose"><p>Humic acid does not replace NPK or organic manure. It helps the plant get more from them. Farmers usually give granules with the basal dose and again with later fertilizer doses, or run liquid and powder grades through drip during active growth.</p>'
                '<p>On tired, hard or low-organic-matter soil, use it every season along with compost or organic manure. Always follow the label dose of the grade you buy.</p></div>',
                "Using humic acid with your fertilizer", tint=True)
    body += sec('<div class="prose"><p>Farmers use Immunity Humic Acid in sugarcane, wheat, cotton, potato, paddy, vegetables, groundnut, fruit trees and coconut. When to give it is different in each crop. Our guide <a href="/guides/humic-acid-by-crop">humic acid by crop</a> gives the stages for each one, and <a href="/guides/humic-acid-for-problem-soils">humic acid for problem soils</a> covers saline, sodic, sandy, clay and high-pH soil.</p></div>',
                "Humic acid for your crop")
    body += sec('<div class="prose"><p>The smaller packs, such as 250 ml liquid, 500 g powder and 1 kg granules, suit a kitchen garden, pots, a terrace garden or a lawn. Mix granules into the soil with compost, or dissolve powder or liquid in the watering can. Follow the label dose, and water after you apply it.</p></div>',
                "For kitchen garden, pots and lawn", tint=True)
    body += sec('<div class="prose"><ol>'
                '<li>Send the form, grade, pack size and your village or city on WhatsApp.</li>'
                '<li>Our team sends today\'s price and the delivery details.</li>'
                '<li>Pay in advance by UPI or QR and send the screenshot.</li>'
                '<li>We dispatch in 1 to 7 working days, by courier or transport, across India from Bhavnagar, and share the tracking on WhatsApp.</li>'
                '</ol><p>You can also check <a href="/where-to-buy">where to buy</a> near you.</p></div>',
                "How to buy humic acid online")
    body += sec('<div class="prose"><p>A trader cannot tell you how a batch was made. We can, because we make it. Gujarat Bio Organics has worked with farmers since 2006; the company was registered in 2009. We make humic products at our own plant in Shihor, Bhavnagar, from leonardite, with potassium, by a mild process without harsh chemicals, very high pH or heat. Our eight humic and fulvic grades are Schedule VI grades under our Gujarat NOC. See our <a href="/quality">quality and approvals</a>.</p></div>',
                "Why buy from the maker", tint=True)
    rows = "".join(f"<tr><td>{esc(f)}</td><td>{esc(', '.join(g))}</td><td>{esc(u)}</td></tr>" for f, g, u in _HUMIC_GRADES)
    body += sec('<p class="prose">All eight are Schedule VI grades under the Fertiliser Control Order, covered by our Gujarat NOC.</p>'
                f'<div class="tablewrap"><table class="packs"><thead><tr><th>Form</th><th>Grades</th><th>How it is used</th></tr></thead><tbody>{rows}</tbody></table></div>',
                "Our humic acid grades")
    imgs = "".join(f'<img alt="Immunity Humic Acid {esc(n)} label" decoding="async" height="600" loading="lazy" src="/assets/img/products/humic/{s}.webp" style="width:100%;height:auto;border-radius:12px" width="600">' for s, n in _HUMIC_LABELS)
    body += sec(f'<div class="humic-labels" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px">{imgs}</div>', "Labels of each grade", tint=True)
    body += sec('<div class="prose"><p>Humic acid prices in the market vary a lot, and a low price on a bag does not tell you what is inside. These are the things that decide the price of a humic product:</p>'
                '<ul><li>The grade: how much humic and fulvic acid the product has, as written on the label.</li>'
                '<li>The form: liquid, granules or powder.</li>'
                '<li>The pack size, from a small garden pack to a jumbo bag or IBC tank.</li>'
                '<li>Whether it is made with potassium or with sodium.</li>'
                '<li>Where it has to be delivered.</li></ul>'
                '<p>Before you buy any humic acid, read our guide on <a href="/guides/how-to-check-humic-acid-quality">how to check humic acid quality</a>.</p></div>',
                "What decides the price of humic acid")
    body += sec('<div class="prose"><p>Follow the dose on the label of the grade you buy. The right amount and timing depend on your crop, its stage and your soil. '
                'Send us your crop, stage and location on WhatsApp and our team will tell you how to use it in your field.</p>'
                '<p>Read <a href="/guides/how-to-use-humic-acid">how to use humic acid</a> for soil, drip, spray and seed use, and <a href="/guides/humic-acid-by-crop">humic acid by crop</a> for when it fits in each crop.</p></div>',
                "How to use it", tint=True)
    body += sec(f'<div class="prose"><p>Buying in bulk, for your own brand or for export? See our <a href="{_HB}/humic-acid-manufacturer-india">humic acid manufacturer</a> page and our <a href="{_HB}/potassium-humate-manufacturer-india">potassium humate</a> page for bulk buyers.</p></div>',
                "Bulk and export")
    body += sec(faq_html(HUMIC_FAQ), "Questions")
    body += xl(sec('<p class="prose">' + " &middot; ".join(f'<a href="{u}">{esc(n)}</a>' for u, n in _HG) + "</p>", "Our humic acid guides", tint=True))
    body += enquiry_box("", p["name"])
    _ip = {"@context": "https://schema.org", "@type": "ItemPage", "url": SITE + path, "name": p["name"], "inLanguage": "en-IN", "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#org"}}
    render(path, "Humic Acid Price: Immunity Humic Acid Packs and Grades | GBO",
           "Immunity Humic Acid in liquid, granules and powder, in FCO-approved grades. Packs from 250 ml and 500 g up to 1000 L IBC. Ask today's price on WhatsApp.",
           body, [faq_ld(HUMIC_FAQ), _ip], [("Products", "/products"), (p["name"], None)], "0.8",
           og="/assets/img/products/humic/immunity-humic-acid-51-granular.webp")
