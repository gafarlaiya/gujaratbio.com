# Immunity range from the Punjab price list (Oct 2025) plus the 11 biofertilizer types covered by our NOC.
# No prices on the site: every product page asks for an enquiry. Product photos live in assets/img/products/<slug>.webp.
L4 = ["250 mL", "500 mL", "1 L", "5 L"]
GROUPS = [("specials", "Crop Specials", "One formula made for one crop."),
          ("allcrops", "For all crops", "General formulas for any crop."),
          ("finish", "Finishing stage", "For the last stage before harvest."),
          ("bio", "Biofertilizers", "Living microbes that feed the soil and the crop."),
          ("soil", "For soil", "Applied to the soil at planting.")]

def sp(slug, crop, name, line, made_for, story=""):
    return dict(slug=slug, group="specials", crop=crop, name=name, packs=L4, form="Liquid", line=line, made_for=made_for, story=story)

PRODUCTS = [
 sp("immunity-sugarcane-special", "sugarcane", "Immunity Sugarcane Special", "Made for sugarcane on tired soil: poor germination, gaps and uneven growth.",
    ["Poor germination and gaps", "Plants dying after germination", "Uneven growth", "Soil worn out by decades of sugarcane", "Falling yields despite new varieties"],
    "Developed with growers in South Gujarat, where much of the land has grown sugarcane for about five decades and many growers no longer broke even."),
 sp("immunity-potato-special", "potato", "Immunity Potato Special", "Made for potato growers seeing fewer, smaller tubers and rising fertilizer bills.",
    ["Fewer tubers per plant", "Small or uneven tubers", "Weak skin and quality", "More fertilizer every season"],
    "Developed with growers in Punjab and Haryana whose yields were falling while fertilizer needs kept rising."),
 sp("immunity-mango-special", "mango", "Immunity Mango Special", "Made for mango trees: decline, alternate bearing, fruit drop and small fruit.",
    ["Trees weakening or dying", "Poor flush after harvest", "Alternate bearing", "Flower and fruit drop", "Small fruit, poor quality"],
    "Several thousand mango growers across India have used it, according to our records."),
 sp("immunity-apple-special", "apple", "Immunity Apple Special", "Made for apple orchards: tree losses, low production and poor fruit quality.",
    ["Trees dying in the orchard", "Root problems", "Low production", "Small, poorly coloured fruit"],
    "Developed for growers in Himachal Pradesh and Jammu and Kashmir. Thousands of apple growers have used it, according to our records."),
 sp("immunity-banana-special", "banana", "Immunity Banana Special", "Made for banana: plant losses, weak growth and low bunch weight.",
    ["Plants dying in the field", "Weak growth", "Low bunch weight", "Poor finger quality"],
    "Developed with banana growers in Central Gujarat who faced heavy plant losses from wilt and leaf spot."),
 sp("immunity-citrus-special", "citrus", "Immunity Citrus Special", "Made for lemon, lime, orange and mosambi: dieback, fruit drop and weak trees.",
    ["Branches drying (dieback)", "Fruit drop", "Yellow leaves", "Declining trees"]),
 sp("immunity-coconut-special", "coconut", "Immunity Coconut Special", "Made for coconut palms: low nut yield, button shedding and weak palms.",
    ["Low nut yield", "Button (young nut) shedding", "Small nuts", "Weak palms"]),
 sp("immunity-cotton-special", "cotton", "Immunity Cotton Special", "Made for cotton: weak early growth, square and boll shedding.",
    ["Weak early growth", "Square and boll shedding", "Reddening of leaves", "Falling yields"]),
 sp("immunity-onion-special", "onion", "Immunity Onion Special", "Made for onion: small bulbs, uneven size and poor storage.",
    ["Small or uneven bulbs", "Weak roots", "Poor keeping quality", "Leaf tip drying"]),
 sp("immunity-pomegranate-special", "pomegranate", "Immunity Pomegranate Special", "Made for pomegranate: flower drop, fruit cracking and weak plants.",
    ["Flower and fruit drop", "Fruit cracking", "Poor fruit size and colour", "Weak plants"]),
 sp("immunity-paddy-special", "paddy", "Immunity Paddy Special", "Made for paddy: weak tillering, poor grain filling and yellowing.",
    ["Weak tillering", "Yellowing after transplanting", "Poor grain filling", "Chaffy grain"]),
 sp("immunity-maize-special", "maize", "Immunity Maize Special", "Made for maize: weak early growth, poor cob filling.",
    ["Weak early growth", "Poor cob size and filling", "Yellowing leaves", "Stress in dry spells"]),
 sp("immunity-tea-special", "tea", "Immunity Tea Special", "Made for tea gardens and other crops grown for their leaves or medicinal value: slow flush and tired bushes.",
    ["Slow new flush", "Tired, ageing bushes", "Poor leaf quality", "Acidic, worn-out soil"]),
 sp("immunity-cumin-special", "cumin", "Immunity Cumin Special", "Made for cumin: weak plants, wilt-prone fields and low seed set.",
    ["Weak, patchy plants", "Plants wilting and dying", "Low seed set", "Poor seed quality"]),
 sp("immunity-chilli-special", "chilli", "Immunity Chilli (Mirchi) Special", "Made for chilli: flower drop, leaf curl stress and small fruit.",
    ["Flower and fruit drop", "Stress from leaf curl", "Small fruit", "Short picking season"]),
 sp("immunity-mungfali-special", "groundnut", "Immunity Mungfali (Groundnut) Special", "Made for groundnut: poor pegging, few pods and empty pods.",
    ["Few pegs and pods", "Empty or small pods", "Yellowing", "Weak roots"]),
 sp("immunity-dhanya-special", "cereals", "Immunity Dhanya Special", "Made for cereal crops: wheat, bajra, jowar and similar grains.",
    ["Weak tillering", "Poor grain filling", "Yellowing", "Stress in dry spells"]),
 sp("immunity-pulses-special", "pulses", "Immunity Pulses Special", "Made for pulses: tur, moong, urad, chana and other legumes.",
    ["Flower drop", "Few pods", "Weak nodulation", "Yellowing"]),
 sp("immunity-vegetable-special", "vegetables", "Immunity Vegetable Special", "Made for vegetables: tomato, brinjal, okra, cabbage, gourds and more.",
    ["Flower and fruit drop", "Small fruit", "Short harvest period", "Weak plants"]),
 sp("immunity-fruit-special", "fruits", "Immunity Fruit Special", "Made for fruit orchards: guava, chikoo, papaya, grapes and other fruit crops.",
    ["Flower and fruit drop", "Small fruit", "Poor colour and taste", "Weak trees"]),
 dict(slug="immunity-gold", group="allcrops", crop="", name="Immunity Gold", packs=L4, form="Liquid",
      line="Our general formula for all crops: field crops, vegetables, fruit and plantation crops.",
      made_for=["Crops without their own Special", "Weak growth and poor vigour", "Stress after heat, drought or waterlogging"], story=""),
 dict(slug="immunity-eleven", group="allcrops", crop="", name="Immunity Eleven", packs=L4, form="Liquid",
      line="A formula for all crops. Ask us which crops and stages it suits.", made_for=[], story=""),
 dict(slug="immunity-spices-mix", group="allcrops", crop="", name="Immunity Spices Mix", packs=L4, form="Liquid",
      line="A formula from the Immunity range. Ask us which crops and stages it suits.", made_for=[], story=""),
 dict(slug="immunity-finisher", group="finish", crop="", name="Immunity Finisher", packs=["1 L"], form="Liquid",
      line="For the last stage of the crop. Ask us when and how to use it on your crop.", made_for=[], story=""),
 dict(slug="immunity-granules", group="soil", crop="", name="Immunity Granules", packs=["8 kg bag"], form="Granules (soil applied)",
      line="Soil-applied granules that release slowly, for soil structure and soil life.",
      made_for=["Hard, compacted soil", "Soil with little life left", "Poor root growth", "More fertilizer needed every year"], story=""),
]

def bio(slug, name, what, crops, packs=None, form="Liquid or carrier-based"):
    return dict(slug=slug, group="bio", crop="", name=name, packs=packs or [], form=form, line=what, made_for=crops, story="")

PRODUCTS += [
 bio("immunity-azotobacter", "Immunity Azotobacter", "Free-living bacteria that fix nitrogen from the air for the crop.", ["Cereals, vegetables, cotton, sugarcane and most non-legume crops"]),
 bio("immunity-azospirillum", "Immunity Azospirillum", "Bacteria that fix nitrogen around the roots of grasses and cereals.", ["Paddy, maize, wheat, sugarcane, millets"]),
 bio("immunity-rhizobium", "Immunity Rhizobium", "Bacteria that form nitrogen-fixing nodules on the roots of legumes.", ["Groundnut, soybean, chana, tur, moong, urad"]),
 bio("immunity-acetobacter", "Immunity Acetobacter", "Bacteria that fix nitrogen inside sugarcane and similar crops.", ["Sugarcane, sugar beet"]),
 bio("immunity-psb", "Immunity PSB (Phosphate Solubilising Bacteria)", "Bacteria that free locked phosphorus in the soil for the crop.", ["All crops"]),
 bio("immunity-kmb", "Immunity KMB (Potash Mobilising Bacteria)", "Bacteria that make potash in the soil available to the crop.", ["All crops"]),
 bio("immunity-zsb", "Immunity ZSB (Zinc Solubilising Bacteria)", "Bacteria that free locked zinc in the soil for the crop.", ["All crops, especially paddy, wheat, maize"]),
 bio("immunity-psf", "Immunity PSF (Phosphate Solubilising Fungi)", "Fungi that free locked phosphorus in the soil for the crop.", ["All crops"]),
 bio("immunity-mycorrhiza", "Immunity Mycorrhiza", "Root fungi that extend the root system to reach more water and nutrients.", ["Fruit trees, vegetables, field crops"], ["500 mL"], "Liquid"),
 bio("immunity-npk-consortia", "Immunity NPK Consortia", "A liquid mix of nitrogen-fixing, phosphate-solubilising and potash-mobilising microbes.", ["All crops"], None, "Liquid"),
 bio("immunity-consortia", "Immunity Consortia", "A carrier-based mix of beneficial soil microbes.", ["All crops"], None, "Carrier-based"),
]

def soilp(slug, name, line, made_for, form, extra, kind=""):
    return dict(slug=slug, group="soil", crop="", name=name, packs=[], form=form, line=line, made_for=made_for, story="", extra=extra, kind=kind)
_TBC = '<span class="note">To be confirmed</span>'
def _spec(rows):
    return '<div class="tablewrap"><table class="packs"><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</tbody></table></div>"
PRODUCTS += [
 soilp("humic-acid", "Humic Acid", "Humic acid for soil and root-zone use, from Gujarat Bio Organics. Pack sizes and grades on enquiry.",
       ["Tired, low-organic-matter soil", "Drip-irrigated orchards and vegetables", "Fields where nutrients wash out or lock up"], "Ask for the grade and form you need",
       '<p>Humic acid is the dark, stable part of decayed organic matter. It helps soil hold nutrients and water and supports root growth. It is not a fertilizer. Read <a href="/guides/humic-acid">humic acid for plants</a> before you buy, and <a href="/guides/fulvic-acid">humic vs fulvic acid</a> if you use drip or leaf spray.</p>'
       + _spec([("Forms", _TBC), ("Humic acid content and test method", _TBC), ("Potassium or sodium humate", _TBC), ("Pack sizes, including 1 kg", _TBC), ("pH, moisture and ash", _TBC), ("Lab report for each batch", "On request")])
       + '<p class="note">Looking for 98% humic acid or a price per kilo? Prices and grades are shared on enquiry. Ask which test method the percentage is based on, and ask for the lab report. For bulk, private label or export, see our business site: <a href="https://b2b.gujaratbio.com/humic-acid-manufacturer-india">humic acid manufacturer in India</a>.</p>', kind="Soil Conditioner"),
 soilp("vermicompost", "Vermicompost", "Vermicompost from Gujarat Bio Organics: a soil-building organic manure made with earthworms. New product line; packs and specifications are being finalised.",
       ["Field crops, vegetables and orchards as a basal manure", "Nursery beds, pots and kitchen gardens", "Soil low in organic matter"], "Organic manure",
       '<p>Vermicompost is made when earthworms digest farm and organic waste. It is usually finer and more even than farmyard manure and adds organic matter and some nutrients to the soil. It is not a quick-acting fertilizer. Read <a href="/guides/organic-fertilizer">organic fertilizer for plants</a> to see where it fits.</p>'
       + _spec([("Pack sizes", _TBC), ("Moisture, pH and organic carbon", _TBC), ("Nitrogen, phosphorus and potash content", _TBC), ("Raw material used", _TBC), ("FCO compliance", "Organic fertilizers sold in India must meet the Fertiliser (Control) Order standards; we will state ours here once confirmed")])
       + '<p class="note">This is a new product line. We have not yet published pack sizes, specifications or prices, and we will not guess them. Send an enquiry and our team will tell you what is available.</p>', kind="Organic Manure"),
 soilp("biochar-carbon-powder", "Biochar (Carbon Powder)", "Biochar carbon powder from Gujarat Bio Organics: finely ground charcoal made from biomass, used as a soil amendment. New product line; specifications are being finalised.",
       ["Sandy or low-carbon soil", "Compost making and potting mixes", "Orchards and nurseries"], "Powder",
       '<p>Biochar is charcoal made by heating plant material with very little oxygen (pyrolysis). Ground to a powder, it is mixed into soil or compost. It adds stable carbon and a porous structure that can hold water and nutrients and give microbes a place to live. It is not a fertilizer. Best results come when it is mixed with compost or manure, not applied alone, and effects depend on the biomass, the temperature it was made at, the soil and the crop.</p>'
       + _spec([("Raw material (biomass)", _TBC), ("Particle size", _TBC), ("pH, moisture and electrical conductivity", _TBC), ("Organic carbon content", _TBC), ("Heavy metal test", _TBC), ("Pack sizes", _TBC), ("FCO compliance", "India has reported adding biochar standards to the Fertiliser (Control) Order in 2026; we will state our compliance here once confirmed")])
       + '<p class="note">This is a new product line. We have not yet published specifications, pack sizes or prices, and we will not guess them. Send an enquiry and our team will tell you what is available.</p>', kind="Soil Amendment"),
 soilp("charcoal", "Agricultural Charcoal", "Charcoal for agriculture and horticulture from Gujarat Bio Organics: for soil, compost and potting use. New product line; specifications are being finalised.",
       ["Compost heaps and potting mixes", "Nurseries and orchards", "Soil conditioning with compost"], "Lump or crushed",
       '<p>Charcoal for farm and garden use is wood or crop residue heated with little air. It is used crushed in compost and potting mixes and mixed into soil with manure. Fine, well-made charcoal used as a soil amendment is called biochar; see <a href="/products/biochar-carbon-powder">biochar carbon powder</a>. Charcoal is not a fertilizer.</p>'
       + _spec([("Raw material", _TBC), ("Sizes and grades", _TBC), ("Moisture and ash", _TBC), ("Pack sizes", _TBC), ("Intended use", "Agriculture and horticulture; tell us if you need another use")])
       + '<p class="note">This is a new product line. We have not yet published specifications, pack sizes or prices, and we will not guess them. Send an enquiry and our team will tell you what is available.</p>', kind="for Soil and Compost"),
]
PBY = {p["slug"]: p for p in PRODUCTS}
assert len(PRODUCTS) == 40, len(PRODUCTS)

# Other crops each formula is also used on (from Gujarat Bio Organics' field use)
ALSO = {"immunity-mango-special": "Chikoo (sapota), guava and similar fruit trees",
        "immunity-citrus-special": "Lemon, lime, orange, mosambi, malta and kinnow",
        "immunity-dhanya-special": "Wheat, bajra (pearl millet), jowar (sorghum) and other cereals"}
for _s, _t in ALSO.items(): PBY[_s]["also"] = _t
