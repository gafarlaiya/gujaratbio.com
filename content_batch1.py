# SEO edits batch 1 (owner's own brief, 28 Dec 2026). Only these 8 pages; no new pages.
# Each page: a direct answer in the first lines under the H1, with a WhatsApp button and its own prefill next to it.
# Doses, prices and claims here are the owner's own words or already on the page; do not change them without him.
import re as _re1

B1_POTATO_PDF = "/assets/docs/potato-fertilizer-schedule-gujarat-bio-organics.pdf"

def _b1_link(href, text): return f'<a href="{href}">{esc(text)}</a>'

B1 = {
 "/guides/mango-flowering-care": dict(
   answer="Do not water mango trees before flowering. At flowering, mix Immunity Mango Special 40 ml + Immunity Gold 40 ml per 15-litre pump, about 3 spray rounds.",
   wa_label="WhatsApp an orchard photo", wa_msg="કેરી — ફૂલ આવ્યું છે",
   links=[("/products/immunity-mango-special", "Mango Special dose and price")],
   stage_box=("What to spray at each flowering stage", [
       "November to December, before panicles: usually no spray is needed.",
       "Panicle emergence: protect from hoppers and powdery mildew.",
       "Cloudy, humid or drizzly spell: protect panicles from blossom blight (anthracnose).",
       "2 to 3 weeks later, before flowers open: a second round only if hoppers or mildew are present.",
       "Full bloom: no sprays.",
       "Pea stage: borax, as in the government IPM package, and water at regular intervals."]),
   price="500 ml pair Rs 1,400 + courier · 1 litre pair Rs 1,860, free delivery"),
 "/knowledge/potato-fertilizer-schedule": dict(
   answer="Give the basal dose at sowing, nitrogen at earthing up (25 to 30 days after planting), and potash at tuber initiation (35 to 50 days) and bulking (50 to 80 days). The calculator below turns your soil-test figures into bags per acre.",
   wa_label="WhatsApp a photo of your potato crop", wa_msg="Namaste, I grow potato. Please guide me on the fertilizer schedule. I am sending a photo of my crop.",
   links=[("/crop-problems/potato-small-tubers", "how to increase potato tuber size"), (B1_POTATO_PDF, "Printable potato fertilizer schedule (PDF)")],
   # Hindi page only (data-only="hi"): the two questions Hindi growers type, answered from this page's own FAQ
   hi_only=[("When to apply potash in potato?", "The full potash is usually given as the basal dose at planting. On light, sandy soils some growers split it and give part again at earthing up. Your soil test decides the amount."),
            ("When to apply urea in potato?", "A common practice is half the nitrogen at planting and the rest at earthing up, about 25 to 30 days after planting. Follow your soil test advice for the amount.")]),
 "/crop-problems/citrus-dieback": dict(
   answer="Citrus dieback, where branches dry from the tip, is caused by the fungus Colletotrichum gloeosporioides, Phytophthora root rot, greening, or zinc and iron deficiency. Alkaline and salty soils make it worse.",
   wa_label="WhatsApp a photo of the branch", wa_msg="Namaste, my citrus branches are drying from the tip. I am sending a photo of the branch."),
 "/crop-problems/potato-small-tubers": dict(
   answer="The number of potato tubers is decided at tuber initiation (about 5 to 8 weeks after planting) and their size during bulking (the next 6 to 8 weeks). At initiation, avoid dry soil, heat or a big push of nitrogen; during bulking, avoid water stress and leaf loss, because healthy leaves fill the tubers.",
   wa_label="WhatsApp a photo of your potatoes", wa_msg="Namaste, my potatoes are small or too few. I am sending a photo of the plants."),
 "/tools/fertilizer-dose-calculator": dict(
   answer="Enter the N, P2O5 and K2O your soil test advises per acre, and the calculator gives kilos and bags of urea, DAP or SSP, and MOP. Bags: urea 45 kg; DAP, SSP and MOP 50 kg.",
   wa_label="WhatsApp your soil test report", wa_msg="Namaste, I want help with the fertilizer dose for my crop. Crop: __ Area: __ acres. I am sending my soil test report.",
   faq=[("How much DAP per acre?", "About 22 kg of DAP (46% P2O5) supplies 10 kg of P2O5 on one acre, and also gives about 4 kg of nitrogen. Multiply by your soil test figure: for 25 kg P2O5 per acre, that is about 54 kg DAP."),
        ("MOP dose per acre?", "About 17 kg of MOP (60% K2O) supplies 10 kg of K2O on one acre. Multiply by the potash figure in your soil test report."),
        ("SSP dose per acre?", "About 62 kg of SSP (16% P2O5) supplies 10 kg of P2O5 on one acre, and also gives sulphur and calcium. For 25 kg P2O5 per acre, that is about 156 kg SSP.")]),
 "/crops/chilli": dict(
   answer="Mirch ki kheti is won in the nursery, weeks before the first flower: raise healthy, virus-free seedlings. Thrips and whiteflies carry leaf curl, and once a plant is curled it rarely bears well again.",
   wa_label="WhatsApp a photo", wa_msg="Namaste, I grow chilli (mirchi). I am sending a photo of my plants.",
   top_h2="Mirch ki kheti kaise karein?",
   top_p="Chilli is picked over a long season, so the plant must keep flowering and fruiting for months. Start with healthy seedlings, free of virus. Strong branches in the first 1 to 2 months after transplanting carry more fruit later. Stress at flowering causes flower drop, and steady feeding keeps the plant bearing through picking.",
   move_watch=True),
 "/guides/dap-shortage-what-to-use-instead": dict(
   answer="About 3 bags of SSP, 1.5 bags of NPK 12:32:16, 1.8 bags of NPK 10:26:26 or 1 bag of TSP give the phosphorus of one 50 kg DAP bag. With SSP or TSP, add about 20 kg of urea for the nitrogen DAP would have given.",
   wa_label="WhatsApp a photo of your crop", wa_msg="Namaste, DAP is not available near me. Please guide me on what to use. Crop: __",
   links=[("/guides/organic-alternative-to-dap", "DAP alternative")]),
 "/guides/organic-alternative-to-dap": dict(
   answer="No organic product carries 23 kg of phosphorus in a bag the way DAP does. An organic programme helps the crop use the phosphorus already in your soil, with Immunity Granules at sowing, your crop's Immunity Special through water or drip, and Immunity Gold as a spray.",
   wa_label="WhatsApp a photo of your crop", wa_msg="Namaste, I want an organic plan instead of DAP. Crop: __",
   links=[("/guides/dap-shortage-what-to-use-instead", "DAP shortage")]),
}
# Owner's exact titles and meta (some are longer than the usual 66 / 160 character limit on purpose)
B1T = {"/guides/mango-flowering-care": "Mango Flowering Spray Schedule (Kesar): What to Spray and When, Nov to Fruit Set",
       "/knowledge/potato-fertilizer-schedule": "Potato Fertilizer Schedule per Acre, by Days: Planting to Harvest",
       "/guides/dap-shortage-what-to-use-instead": "How Many Bags of SSP or 12:32:16 Equal One DAP Bag? DAP Shortage Calculator"}
B1D = {"/guides/organic-alternative-to-dap": "What can stand in for DAP: Immunity Granules at sowing, your crop's Immunity Special through water or drip, and Immunity Gold as a spray. Crop plans for this rabi."}

def b1_apply(path, body, schemas):
    c = B1[path]
    links = "".join(f'<p class="b1-link">{_b1_link(h, t)}</p>' for h, t in c.get("links", []))
    lead = f'<p class="lead b1-answer">{esc(c["answer"])}</p><div class="btns b1-cta">{btn_wa(c["wa_msg"], c["wa_label"])}</div>{links}<!--b1end-->'
    body = _re1.sub(r'<p class="lead">.*?</p>', lambda m: lead, body, count=1, flags=_re1.S)
    top = ""
    if c.get("stage_box"):
        h, items = c["stage_box"]
        top += f'<h2>{esc(h)}</h2><ul>' + "".join(f"<li>{esc(x)}</li>" for x in items) + "</ul>"
    if c.get("top_h2"):
        top += f'<h2>{esc(c["top_h2"])}</h2><p>{esc(c["top_p"])}</p>'
    if c.get("move_watch"):
        m = _re1.search(r'<section class="sec" id="watch">.*?</section>', body, _re1.S)
        if m:
            body = body.replace(m.group(0), "", 1)
            w = _re1.search(r'<div class="wrap">(.*)</div></section>$', m.group(0), _re1.S).group(1)
            top += w
    if c.get("hi_only"):
        hi = "".join(f"<h2>{esc(q)}</h2><p>{esc(a)}</p>" for q, a in c["hi_only"])
        body = _b1_after_hero(body, f'<section class="sec" data-only="hi"><div class="wrap"><div class="prose">{hi}</div></div></section>')
    if top: body = _b1_after_hero(body, f'<section class="sec" id="b1-top"><div class="wrap"><div class="prose">{top}</div></div></section>')
    if c.get("price"):  # owner: no "Price on enquiry" on this page; show the pair prices
        body = body.replace("Price on enquiry &middot; Where to buy", esc(c["price"])).replace("Price on enquiry · Where to buy", esc(c["price"]))
    if path == "/tools/fertilizer-dose-calculator":  # cards -> one link to the crop list
        body = _re1.sub(r'<div class="grid two" style="margin-top:14px">(?:<a class="pcard".*?</a>)+</div>',
                        lambda m: '<p style="margin-top:14px"><a class="btn btn-leaf" href="/crops">Pick your crop for a full programme</a></p>', body, count=1, flags=_re1.S)
    if c.get("faq"):
        qa = "".join(f"<h2>{esc(q)}</h2><p>{esc(a)}</p>" for q, a in c["faq"])
        blk = sec(f'<div class="prose">{qa}</div>')
        i = body.find("<h2>Want a programme for your crop?</h2>")
        j = body.rfind("<section", 0, i) if i > 0 else -1
        body = body[:j] + blk + body[j:] if j > 0 else body + blk
        fl = [x for x in schemas if isinstance(x, dict) and x.get("@type") == "FAQPage"]
        if fl: fl[0]["mainEntity"] = fl[0]["mainEntity"] + faq_ld(c["faq"])["mainEntity"]
        else: schemas.append(faq_ld(c["faq"]))
    return body, schemas

def _b1_after_hero(body, html):
    i = body.find("</section>")
    return body[:i + 10] + html + body[i + 10:] if i >= 0 else html + body
