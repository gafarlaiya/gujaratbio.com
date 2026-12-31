# Phase 2 website upgrade (owner's list, 31 Dec 2026). Executed from build.py right after pcard() is defined.
# Prices below are the owner's published prices (sugarcane programme 27 Dec 2026, mango pair 24 Dec 2026); do not change without him.
# Every visible line has a Gujarati and Hindi entry (i18n/srcp20261231b.json + i18n/tr/??p20261231b_01.tsv).

# ---- /products cards: "Starting from" where the owner has published a price; everything else stays on enquiry.
P2_PRICE = {
    "immunity-sugarcane-special": "Starting from Rs 940 (1 L, MRP Rs 1,440) · 5 L Rs 4,350",
    "immunity-granules": "8 kg bag Rs 940, offer Rs 790 while stock lasts (MRP Rs 1,240)",
    "immunity-mango-special": "With Immunity Gold: pair starting from Rs 1,400 + courier",
    "immunity-gold": "Mango pair with Mango Special starting from Rs 1,400 + courier",
}

def pcard(p):
    pr = P2_PRICE.get(p["slug"]) if _CUR["page"] != "/dealers" else None
    note = f'<p class="note pfrom" style="margin-top:6px">{esc(pr)}</p>' if pr else '<p class="note" style="margin-top:6px">Price on enquiry &middot; Where to buy</p>'
    return f'<a class="pcard" href="/products/{p["slug"]}">{pimg(p, "thumb")}<span><h3>{esc(p["name"])}</h3><p>{esc(p["line"])}</p>{note}</span></a>'

# ---- Products without a photo yet: a clean labelled pack tile instead of the bare file name.
_pimg_photo = pimg
def pimg(p, w=None):
    if os.path.exists(os.path.join(ROOT, "assets", "img", "products", p["slug"] + ".webp")): return _pimg_photo(p, w)
    MEDIA.append((p["slug"] + ".webp", "img", f"Product photo of {p['name']} pack on white background (save in assets/img/products/)", _CUR["page"]))
    return f'<span class="ptile" role="img" aria-label="{esc(p["name"])}"><span>{esc(p["name"])}</span></span>'

# ---- YouTube: click-to-load thumbnail instead of an iframe on page load
def sc_yt(v, lang="Gujarati video"):
    t = f'{v["name"]}, {v["place"]}'
    return (f'<figure class="yt"><button type="button" class="ytf" data-vid="{esc(v["vid"])}" data-t="{esc(t)}" aria-label="Play video: {esc(t)}">'
            f'<img src="https://i.ytimg.com/vi/{esc(v["vid"])}/hqdefault.jpg" alt="Video thumbnail: {esc(t)}" loading="lazy" decoding="async" width="480" height="360">'
            f'<span class="ytp" aria-hidden="true"></span></button><span class="lbadge">{esc(lang)}</span> '
            f'<a class="ytw" href="https://www.youtube.com/watch?v={esc(v["vid"])}" target="_blank" rel="noopener" data-ev="video_open">Watch on YouTube</a></figure>')

# ---- Language routing: English / ગુજરાતી / हिन्दी, with our Gujarati sugarcane and mango sites
P2_LANG = {
    "/crops/sugarcane": [("English", None, "You are reading this page"), ("ગુજરાતી", GANNA + "/?utm_source=gujaratbio_www&amp;utm_medium=lang_card&amp;utm_campaign=sugarcane", "ganna.in, our Gujarati sugarcane website"), ("हिन्दी", "/hi/crops/sugarcane", "This page in Hindi")],
    "/products/immunity-sugarcane-special": [("English", None, "You are reading this page"), ("ગુજરાતી", GANNA + "/products/immunity-sugarcane-special/?utm_source=gujaratbio_www&amp;utm_medium=lang_card&amp;utm_campaign=sugarcane", "ganna.in, our Gujarati sugarcane website"), ("हिन्दी", "/hi/products/immunity-sugarcane-special", "This page in Hindi")],
    "/crops/mango": [("English", None, "You are reading this page"), ("ગુજરાતી", MANGO + "/?utm_source=gujaratbio_www&amp;utm_medium=lang_card&amp;utm_campaign=mango", "mangofarming.in, our mango website in Gujarati"), ("हिन्दी", MANGO + "/hi/?utm_source=gujaratbio_www&amp;utm_medium=lang_card&amp;utm_campaign=mango", "mangofarming.in in Hindi")],
    "/products/immunity-mango-special": [("English", None, "You are reading this page"), ("ગુજરાતી", MANGO + "/mango-kit/?utm_source=gujaratbio_www&amp;utm_medium=lang_card&amp;utm_campaign=mango", "mangofarming.in, our mango website in Gujarati"), ("हिन्दी", MANGO + "/hi/?utm_source=gujaratbio_www&amp;utm_medium=lang_card&amp;utm_campaign=mango", "mangofarming.in in Hindi")],
}
def p2_lang_card(path):
    rows = P2_LANG.get(path)
    if not rows: return ""
    items = ""
    for lab, href, note in rows:
        if href: items += f'<a class="lcard" href="{href}" data-ev="language_switch"{" rel=\"noopener\"" if href.startswith("http") else ""}><b>{lab}</b><span>{esc(note)}</span></a>'
        else: items += f'<span class="lcard on" aria-current="true"><b>{lab}</b><span>{esc(note)}</span></span>'
    return f'<section class="sec lsec" data-only="en"><div class="wrap"><p class="lh">Read in your language</p><div class="lcards">{items}</div></div></section>'

# ---- Mango Special product page, in the sugarcane product layout
MG_PAIRS = [("500 ml + 500 ml", "Rs 1,400 + courier"), ("1 L + 1 L", "Rs 1,860, free delivery"), ("5 L + 5 L", "Rs 8,150, free delivery")]
MG_PAY = None   # same strip as everywhere (P1_PAY)

def mg_hero(path):
    crumbs = '<div class="crumbs"><a href="/">Home</a> / <a href="/products">Products</a> / Mango Special</div>'
    side = '<div class="pairpics">' + pimg(PBY["immunity-mango-special"]) + pimg(PBY["immunity-gold"]) + "</div>"
    return (f'<section class="hero mhero schero"><div class="wrap"><div class="hero-grid"><div>{crumbs}'
            f'<div class="scthumb">{pimg(PBY["immunity-mango-special"])}</div>{p1_trust_bar()}'
            '<p class="kick">Immunity Mango Special, used with Immunity Gold</p><h1>Immunity Mango Special</h1>'
            '<ul class="scdose"><li><b>40 + 40 ml</b><span>Mango Special + Gold per 15 litre pump on flowering trees</span></li>'
            '<li><b>50 + 50 ml</b><span>Per 15 litre pump: no flowers yet, young trees, fruit set</span></li>'
            '<li><b>3 rounds</b><span>Regular; a 4th may be suggested for an extraordinary crop</span></li></ul>'
            '<p class="scprice">Mango Special + Gold pair starting from Rs 1,400 + courier</p>'
            '<p class="scproof">Divyeshbhai, Valsad: a walk through his fruiting mango orchard, in his own words. <span>The farmer\'s own experience. Results differ with soil, weather and care.</span></p>'
            f'<div class="btns mcta"><a class="btn btn-sun" href="{MF_CHECK.format(m="product_page", c="hero")}" data-ev="mango_check_click" data-mf="1" rel="noopener">Free orchard check — 2 minutes</a>{m_wa("photo", "Send orchard photo on WhatsApp")}</div>'
            '<p class="trust">Gujarat Bio Organics, Bhavnagar &middot; working with farmers since 2006</p></div>'
            f'<div class="mside">{side}</div></div></div></section>')

def p2_ship_strip(pay=None):
    rows = P1_SHIP + ([pay] if pay else ([P1_PAY] if P1_PAY else []))
    return '<ul class="ship">' + "".join(f"<li><b>{esc(k)}:</b> {esc(v)}</li>" for k, v in rows) + "</ul>"

def mg_product_first():
    opts = "".join(f'<label><input type="radio" name="mgpack" value="{esc(pk)}"{" checked" if i == 1 else ""}><span>{esc(pk)} &middot; {esc(pr)}</span></label>' for i, (pk, pr) in enumerate(MG_PAIRS))
    return sec(f'<h3>Choose a pair</h3><div class="scpacks" role="radiogroup" aria-label="Pack size">{opts}</div>'
               '<p><b>Better value:</b> the 1 litre pair costs only Rs 460 more than the 500 ml pair, for double the quantity, and delivery is free.</p>'
               '<p><b>Not sure how much you need?</b> The free orchard check works out the quantity for your trees, pumps and rounds.</p>'
               f'<div class="p1buy"><div><div class="btns">{m_wa("order", "Order on WhatsApp")}{btn_call()}<a class="btn btn-line" href="#pair">Dose table</a></div>{p2_ship_strip(MG_PAY)}</div>'
               f'<div>{p1_quick_form("products-mango-special", "Get a call back")}</div></div>')

def mg_label_facts():
    p = PBY["immunity-mango-special"]
    return sec('<table class="packs ptab"><tbody>'
               f'<tr><td>Form</td><td>{esc(p["form"])}</td></tr><tr><td>Packs</td><td>500 ml, 1 L, 5 L</td></tr>'
               + (f'<tr><td>MRP</td><td>{mrp_text("immunity-mango-special")}</td></tr>' if mrp_text("immunity-mango-special") else "") +
               f'<tr><td>Category</td><td>{esc(P2_GRADE.get("immunity-mango-special") or "Biostimulant under the Fertiliser Control Order; the Schedule VI grade is printed on the pack label")}</td></tr>'
               '<tr><td>Batch, expiry, storage</td><td>Read the label on your pack before use</td></tr>'
               f'<tr><td>Made by</td><td>{esc(NAME)}, Shihor, Bhavnagar, Gujarat</td></tr>'
               '<tr><td>Used with</td><td><a href="/products/immunity-gold">Immunity Gold</a>, in the same pump</td></tr>'
               '</tbody></table><p class="note">Designed to support the tree through flowering, fruit set and fruit growth. It is not a pesticide and does not cure disease. No result is guaranteed.</p>', "Label facts", tint=True)

# FCO Schedule VI grade printed on each label: only from the owner. None = not confirmed yet.
P2_GRADE = {"immunity-sugarcane-special": None, "immunity-mango-special": None, "immunity-gold": None}

# ---- /crops/sugarcane: English subtitles for non-English article cards
P2_EN_SUB = {"sugarcane-planting-nutrition-hindi": "In English: Nutrition at sugarcane planting, why it matters and what to do"}

# ---- /quality: NOC grade list summary (PDF + on-page preview). Grade names as published on b2b.gujaratbio.com.
NOC_GRADES = [
    ("Humic and fulvic", "Humic acid 5%", "Powder"), ("Humic and fulvic", "Potassium humate 49%", "Powder"),
    ("Humic and fulvic", "Humate and fulvates 22%", "Liquid"), ("Humic and fulvic", "Humates 12.5%", "Liquid"),
    ("Humic and fulvic", "Humic acid 51%", "Granular"), ("Humic and fulvic", "Humic acid 1.5%", "Granules"),
    ("Humic and fulvic", "Humic and fulvic acid 25.05%", "Liquid"), ("Humic and fulvic", "Humic and fulvic acid 76%", "Powder"),
    ("Seaweed extract", "Ascophyllum nodosum 15%", "Liquid"), ("Seaweed extract", "Ascophyllum nodosum 7%", "Liquid"),
    ("Seaweed extract", "Kappaphycus alvarezii 24%", "Liquid"), ("Seaweed extract", "Kappaphycus alvarezii 9.5%", "Liquid"),
    ("Seaweed extract", "Kappaphycus alvarezii 7.2%", "Liquid"), ("Seaweed extract", "Sargassum tenerrimum 10%", "Liquid"),
    ("Seaweed extract", "Sargassum tenerrimum 2%", "Granular"), ("Seaweed extract", "Kappaphycus alvarezii + Sargassum swartzii (1:1)", "Liquid"),
    ("Seaweed extract", "Spirulina 10%", "Liquid"), ("Botanical extract", "Adhatoda vasica", "Powder"),
    ("Botanical extract", "Adhatoda vasica extract 2%", "Liquid"), ("Blend", "Humic acid + amino acid + vitamins + bio-chemicals", "Powder"),
    ("Blend", "Seaweed + algal extract", "Liquid"), ("Blend", "Seaweed + humic and fulvic acid + amino acids + vitamins", "Liquid"),
    ("Blend", "Humic acid + seaweed extract", "Liquid"), ("Blend", "Humic acid + seaweed extract", "Powder"),
    ("Blend", "Humic acid + seaweed extract", "Granules"), ("Blend", "Botanical extract + seaweed extract", "Liquid"),
    ("Protein and amino acid", "Protein hydrolysate, animal source 36.04%", "Liquid"),
    ("Protein and amino acid", "Protein hydrolysate, plant source 25%", "Liquid, granule or powder"),
    ("Protein and amino acid", "Protein hydrolysate, plant source 16.9%", "Liquid, granule or powder"),
    ("Protein and amino acid", "Protein hydrolysate, plant source 1.5%", "Liquid, granule or powder"),
    ("Protein and amino acid", "Protein hydrolysate, plant source 27%", "Liquid, granule or powder"),
    ("Protein and amino acid", "Amino acid 5%", "Liquid, granule or powder"), ("Protein and amino acid", "Amino acid 10%", "Liquid, granule or powder"),
    ("Protein and amino acid", "Amino acid 20%", "Liquid, granule or powder"), ("Protein and amino acid", "Vinasse residue (glutamic acid 18%)", "Liquid"),
    ("Bio-chemical", "2-Bromo-(1H)-indole-3-carboxaldehyde 1 ppm", "Liquid"),
]
NOC_BIOS = ["Azotobacter", "Azospirillum", "Rhizobium", "Acetobacter", "Phosphate solubilising bacteria (PSB)", "Potash mobilising bacteria (KMB)",
            "Zinc solubilising bacteria (ZSB)", "Phosphate solubilising fungi (PSF)", "Mycorrhizal biofertilisers", "Liquid consortia", "Carrier-based consortia"]
assert len(NOC_GRADES) == 36 and len(NOC_BIOS) == 11
NOC_PDF = "/assets/docs/gujarat-bio-organics-noc-grade-list.pdf"

def p2_noc_section():
    rows = "".join(f"<tr><td>{i}</td><td>{esc(n)}</td><td>{esc(g)}</td><td>{esc(f)}</td></tr>" for i, (g, n, f) in enumerate(NOC_GRADES, 1))
    bios = "".join(f"<li>{esc(b)}</li>" for b in NOC_BIOS)
    return xl(sec('<div class="prose"><p>A one-page summary of the 36 biostimulant grades listed in Schedule VI of the Fertiliser Control Order and the 11 biofertilizer types '
                  'covered by the No Objection Certificates the Directorate of Agriculture, Government of Gujarat has issued to Gujarat Bio Organics. '
                  'Grade names are as written in Schedule VI.</p></div>'
                  f'<div class="btns"><a class="btn btn-leaf" href="{NOC_PDF}" data-ev="file_download" target="_blank" rel="noopener">View or download the PDF</a>'
                  f'{btn_wa("Hello Gujarat Bio Organics, please send a copy of the NOC for this grade. Grade: / Company:", "Ask for a copy of an NOC")}</div>'
                  f'<details class="noc"><summary>See the 36 biostimulant grades on this page</summary><div class="tablewrap"><table class="packs"><thead><tr><th>#</th><th>Schedule VI grade</th><th>Group</th><th>Form</th></tr></thead><tbody>{rows}</tbody></table></div></details>'
                  f'<details class="noc"><summary>See the 11 biofertilizer types</summary><ul class="ticks">{bios}</ul></details>'
                  '<p class="note">This is our own summary, not a copy of the certificates. Business buyers can ask for a copy of the NOC for a grade.</p>',
                  "NOC grade list summary", id="noc"))

def p2_make_noc_pdf():
    """Write the NOC summary PDF with reportlab (only if missing or older than this file)."""
    out = os.path.join(ROOT, NOC_PDF.lstrip("/"))
    src = os.path.join(ROOT, "content_phase2.py")
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src): return
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ss = getSampleStyleSheet(); sm = ParagraphStyle("sm", parent=ss["Normal"], fontSize=8, leading=10)
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=36, rightMargin=36, topMargin=34, bottomMargin=34,
                            title="Gujarat Bio Organics: NOC grade list summary", author="Gujarat Bio Organics Pvt. Ltd.")
    el = [Paragraph("<b>Gujarat Bio Organics Pvt. Ltd.</b>: NOC grade list summary", ss["Title"]),
          Paragraph("Biostimulant grades listed in Schedule VI of the Fertiliser Control Order, and biofertilizer types, covered by the No Objection "
                    "Certificates issued to Gujarat Bio Organics Pvt. Ltd. by the Directorate of Agriculture, Government of Gujarat. "
                    "This is the company's own summary, not a copy of the certificates. A copy of the NOC for a grade is available on request.", sm), Spacer(1, 8)]
    data = [["#", "Schedule VI grade", "Group", "Form"]] + [[str(i), Paragraph(n, sm), Paragraph(g, sm), Paragraph(f, sm)] for i, (g, n, f) in enumerate(NOC_GRADES, 1)]
    t = Table(data, colWidths=[22, 270, 120, 110], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2f6b2f")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                           ("FONTSIZE", (0, 0), (-1, -1), 8), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c6d1bb")),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f6ef")]), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    el += [Paragraph("<b>36 biostimulant grades</b>", ss["Heading3"]), t, Spacer(1, 6),
           Paragraph("<b>11 biofertilizer types:</b> " + ", ".join(NOC_BIOS) + ".", sm), Spacer(1, 10),
           Paragraph("Factory: Plot No. 321, GIDC 2, Ghanghali Road, Shihor, Bhavnagar, Gujarat 364240. Office: First Floor, 110 Shoppers Plaza, Parimal Chowk, "
                     "Waghawadi Road, Bhavnagar, Gujarat 364001. CIN U24123GJ2009PTC058701. +91 99787 91167, sales@gujaratbio.com, www.gujaratbio.com, b2b.gujaratbio.com", sm)]
    doc.build(el)

P2_CSS = (".ptile{width:96px;height:160px;border-radius:10px;background:linear-gradient(160deg,#2f6b2f,#1f4a1f);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:6px;gap:4px;flex:none}"
          ".ptile span{font-family:'Baloo 2',sans-serif;font-weight:700;font-size:.85rem;line-height:1.15}.ptile:before{content:'';width:34px;height:6px;border-radius:3px;background:#f6dfa4;margin-bottom:6px}"
          ".pshot .ptile{width:160px;height:260px}.pshot .ptile span{font-size:1.1rem}"
          ".pfrom{font-weight:700;color:var(--leafd)}"
          ".yt{position:relative}.ytf{display:block;position:relative;width:100%;aspect-ratio:16/9;border:0;padding:0;border-radius:10px;overflow:hidden;cursor:pointer;background:#000}"
          ".ytf img{width:100%;height:100%;object-fit:cover;display:block}.ytp{position:absolute;left:50%;top:50%;width:68px;height:48px;margin:-24px 0 0 -34px;border-radius:12px;background:#e00}"
          ".ytp:after{content:'';position:absolute;left:27px;top:14px;border-style:solid;border-width:10px 0 10px 18px;border-color:transparent transparent transparent #fff}"
          ".ytf:focus-visible{outline:3px solid var(--leafd)}.yt iframe{width:100%;aspect-ratio:16/9;border:0;border-radius:10px;display:block}"
          ".ytw{font-size:.82rem;font-weight:700;margin-left:8px;color:var(--leafd)}.lbadge{display:inline-block;width:fit-content;justify-self:start;align-self:flex-start;background:var(--turl);color:var(--leafd);border:1px solid var(--leaf);border-radius:999px;padding:1px 10px;font-size:.78rem;font-weight:700;margin:8px 0 0}"
          ".card .lbadge{margin:0 0 6px}.card .ensub{font-size:.9rem;color:var(--ink2);margin:-4px 0 6px}"
          ".lsec{padding:14px 0}.lh{font-weight:700;margin:0 0 8px}.lcards{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}"
          ".lcard{display:block;border:2px solid var(--line);border-radius:12px;padding:10px 12px;text-decoration:none;color:var(--ink);background:#fff}"
          ".lcard b{display:block;font-size:1.1rem}.lcard span{font-size:.85rem;color:var(--ink2)}.lcard.on{border-color:var(--leaf);background:var(--turl)}a.lcard:hover{border-color:var(--leafd)}"
          "details.noc{margin:12px 0;border:1px solid var(--line);border-radius:10px;padding:8px 12px;background:#fff}details.noc summary{cursor:pointer;font-weight:700}"
          "#gbo-dbg{position:fixed;left:8px;right:8px;bottom:70px;z-index:9999;max-height:45vh;overflow:auto;background:#111;color:#0f0;font:12px/1.35 monospace;padding:8px;border-radius:8px;opacity:.95}"
          "@media(max-width:720px){.lsec{padding:10px 0}.lcards{gap:6px}.lcard{padding:6px 8px;border-radius:10px}.lcard b{font-size:.98rem}.lcard span{font-size:.7rem;line-height:1.2;display:block}}")

P2_JS = (
 # YouTube facade: load the player only when the farmer taps
 "document.addEventListener('click',function(e){var b=e.target.closest('.ytf');if(!b)return;var f=document.createElement('iframe');"
 "f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.vid+'?autoplay=1&rel=0';f.title=b.dataset.t||'Video';f.allow='accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; web-share';"
 "f.setAttribute('allowfullscreen','');f.referrerPolicy='strict-origin-when-cross-origin';b.replaceWith(f);"
 "(window.dataLayer=window.dataLayer||[]).push({event:'video_start',video_provider:'youtube',video_title:b.dataset.t||'',video_id:b.dataset.vid})});"
 # WhatsApp: add the page and crop to every message that does not already carry a reference
 "(function(){var lg=document.documentElement.lang;lg=(lg==='gu'||lg==='hi')?lg:'en';var P={en:'Page',gu:'પેજ',hi:'पेज'}[lg],C={en:'Crop',gu:'પાક',hi:'फसल'}[lg];"
 "var pa=location.pathname.replace(/^\\/(gu|hi)(?=\\/)/,''),m=pa.match(/^\\/(?:crops|crop-problems)\\/([a-z-]+)/)||pa.match(/^\\/products\\/immunity-([a-z]+)-special/),crop=m?m[1].split('-')[0]:'';"
 "document.addEventListener('click',function(e){var a=e.target.closest('a[href*=\"wa.me/\"]');if(!a||a.dataset.wak||a.dataset.dc)return;try{var u=new URL(a.href),t=u.searchParams.get('text')||'';"
 "if(/source=|Ref|સંદર્ભ|संदर्भ|Page:|પેજ:|पेज:/.test(t))return;t+=(t?'\\n':'')+P+': '+location.pathname+(crop&&t.toLowerCase().indexOf(crop)<0?'\\n'+C+': '+crop:'');u.searchParams.set('text',t);a.href=u.toString()}catch(x){}},true)})();"
 # ?gbo_debug=1: show the analytics events and the GA4 hits on screen (for testing)
 "(function(){if(location.search.indexOf('gbo_debug=1')<0)return;var d=document.createElement('div');d.id='gbo-dbg';d.textContent='GBO analytics test panel (?gbo_debug=1)';document.body.appendChild(d);"
 "function ln(s){var p=document.createElement('div');p.textContent=new Date().toTimeString().slice(0,8)+'  '+s;d.appendChild(p);d.scrollTop=1e6}"
 "window.dataLayer=window.dataLayer||[];var op=dataLayer.push;dataLayer.push=function(o){try{if(o&&o.event&&!/^gtm\\./.test(o.event))ln('dataLayer event: '+o.event+(o.form_name?' form_name='+o.form_name:'')+(o.link_url?' link='+String(o.link_url).slice(0,60):''))}catch(x){}return op.apply(dataLayer,arguments)};"
 "try{new PerformanceObserver(function(l){l.getEntries().forEach(function(en){if(/google-analytics\\.com\\/g\\/collect|\\/g\\/collect\\?/.test(en.name)){var q=new URL(en.name).searchParams;ln('GA4 hit sent: '+(q.get('en')||'?')+' to '+(q.get('tid')||'')+(q.get('ep.form_name')?' form_name='+q.get('ep.form_name'):''))}})}).observe({type:'resource',buffered:true})}catch(x){}"
 "document.addEventListener('click',function(e){var a=e.target.closest('a[href^=\"tel:\"],a[href*=\"wa.me/\"]');if(a&&location.search.indexOf('gbo_debug=1')>-1){e.preventDefault();ln('Click captured (link not opened in test mode): '+a.getAttribute('href').slice(0,40))}},true)})();"
)

# ---- Every other YouTube block on the site ("Watch: from the field"): same click-to-load thumbnail
def _yt_lang(t):
    if re.search("[\u0A80-\u0AFF]", t): return "Gujarati video"
    if re.search("[\u0900-\u097F]", t): return "Hindi video"
    return ""
def video_block(path):
    vs = VIDEOS.get(path, [])[:2]
    if not vs: return "", []
    figs = ""
    for v in vs:
        lg = _yt_lang(v[3])
        figs += (f'<figure class="yt"><button type="button" class="ytf" data-vid="{esc(v[0])}" data-t="{esc(v[3])}" aria-label="{esc(v[3])}">'
                 f'<img src="https://i.ytimg.com/vi/{esc(v[0])}/hqdefault.jpg" alt="" loading="lazy" decoding="async" width="480" height="360"><span class="ytp" aria-hidden="true"></span></button>'
                 f'<figcaption>{esc(v[3])}</figcaption>' + (f'<span class="lbadge">{lg}</span> ' if lg else "")
                 + f'<a class="ytw" href="https://www.youtube.com/watch?v={esc(v[0])}" target="_blank" rel="noopener" data-ev="video_open">Watch on YouTube</a></figure>')
    html = sec(f'<div class="vgrid">{figs}</div><p class="note">From our YouTube channel. Farmers describe their own fields; results differ with soil, weather and care.</p>', "Watch: from the field", id="watch")
    ld = [{"@context": "https://schema.org", "@type": "VideoObject", "name": v[3][:100], "description": f"{v[3]}. A video from the Gujarat Bio Organics YouTube channel.",
           "thumbnailUrl": f"https://i.ytimg.com/vi/{v[0]}/hqdefault.jpg", "uploadDate": v[1] + "T09:00:00+05:30", "duration": v[2],
           "embedUrl": f"https://www.youtube.com/embed/{v[0]}", "publisher": {"@id": SITE + "/#org"}} for v in vs]
    return html, ld
