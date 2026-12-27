# Calculators and extra answer sections for the pages that rank around positions 6 to 11 in Google
# (Search Console, last 3 months to 24 Dec 2026). One entry per page path:
#   calc: a small calculator (inputs, result rows); the engine is `CALC_JS` at the end of this file
#   add:  extra sections (heading, raw HTML), faq: extra questions (merged into the page FAQ), sources: links
# Rules (THIN-PAGES.md): no product doses, no promises; every number is either arithmetic or from the named source.
# Blocks are marked data-xl, so a Hindi or Gujarati page leaves a block out until it has a full translation (i18n/build_lang.py).

ACRE_M2 = 4046.86
AREA_UNITS = [("1", "Acre"), ("2.4711", "Hectare"), ("0.4", "Bigha (Gujarat, 16 guntha)"), ("0.025", "Guntha")]
AREA = [("ar", "Your land", "1"), ("au", "Unit", AREA_UNITS)]
A = "(ar*au)"  # area in acres


def pop(rs, ps, unit="cm", extra="5", what="Plants", buy="Plants to arrange (with extra for gap filling)"):
    """Plant population calculator from row and plant spacing."""
    div = "((rs/100)*(ps/100))" if unit == "cm" else "(rs*ps)"
    return {"inputs": AREA + [("rs", f"Row to row spacing ({unit})", rs), ("ps", f"Plant to plant spacing ({unit})", ps),
                              ("gx", "Extra for gap filling (%)", extra)],
            "rows": [(f"{what} per acre", [(f"{ACRE_M2}/{div}", 0, "")]),
                     (f"{what} for your land", [(f"{ACRE_M2}/{div}*{A}", 0, "")]),
                     (buy, [(f"Math.ceil({ACRE_M2}/{div}*{A}*(1+gx/100))", 0, "")])]}


CALC = {
# ------------------------------------------------------------------ DAP and fertilizer pages
"/guides/dap-token-booking-online": {
 "calc": {"title": "How many DAP bags to book: calculator",
  "intro": "Work out how many 50 kg DAP bags your land needs before you book a token, so you book once and do not travel twice.",
  "inputs": AREA + [("p", "Phosphorus (P2O5) your crop needs, kg per acre", "23"), ("pr", "Printed price per bag (₹)", "1350")],
  "rows": [("DAP needed", [(f"p/0.46*{A}", 0, "kg")]),
           ("50 kg bags to book", [(f"Math.ceil(p/0.46*{A}/50)", 0, "bags")]),
           ("Cost at the printed price", [(f"Math.ceil(p/0.46*{A}/50)*pr", 0, "₹")]),
           ("Nitrogen this DAP also gives", [(f"p/0.46*0.18*{A}", 1, "kg")])],
  "note": "One 50 kg DAP bag holds 23 kg phosphorus (P2O5) and 9 kg nitrogen. Your soil health card or agriculture office gives the phosphorus your crop needs; the token app decides how many bags it allows."},
 "add": [("Urea to book along with DAP",
  "<p>DAP already gives some nitrogen, so subtract it before you book urea. A 45 kg urea bag holds about 20.7 kg nitrogen (46% N), and each DAP bag gives 9 kg. If your crop needs 40 kg nitrogen per acre and you put one DAP bag per acre, about 31 kg nitrogen is left, which is about 67 kg urea, or one and a half bags per acre.</p>"
  "<p>For the exact kilos of urea, DAP or SSP and MOP from your soil test, use the <a href=\"/tools/fertilizer-dose-calculator\">fertilizer dose calculator</a>. If DAP is not available at all, see <a href=\"/guides/dap-shortage-what-to-use-instead\">what to use instead of DAP</a>.</p>"),
  ("Before your booking window opens",
  "<ul><li>Count the bags for the area you will really sow this season, crop by crop.</li>"
  "<li>Check that the land area in your land record matches what you farm; the app uses the record.</li>"
  "<li>Keep the mobile number linked to your Aadhaar with you, for the OTP.</li>"
  "<li>Keep the printed price ready in cash or UPI, and take a bill for every bag.</li></ul>")],
 "faq": [("How many DAP bags do I need per acre?", "Divide the phosphorus (P2O5) your soil test advises per acre by 23, because one 50 kg DAP bag gives 23 kg of phosphorus. If your crop needs 23 kg per acre, one bag per acre is enough."),
         ("Does DAP give nitrogen too?", "Yes. One 50 kg bag of DAP gives about 9 kg of nitrogen along with 23 kg of phosphorus, so you need less urea later."),
         ("How many bags can I book on one DAP token?", "That depends on your state's rule, your land record and the crop you choose. The app or portal shows the number when you enter the crop and area.")]},

"/guides/dap-shortage-what-to-use-instead": {
 "calc": {"title": "DAP replacement calculator",
  "intro": "Enter how many DAP bags you planned. See how much of each other bag gives the same phosphorus, and how to change your urea and potash.",
  "inputs": [("d", "DAP bags you planned (50 kg each)", "1")],
  "head": ["Instead of DAP", "Bags (50 kg)", "Urea change (kg)", "Potash (MOP) change (kg)"],
  "rows": [("SSP (16% P2O5)", [("d*23/0.16/50", 1, ""), ("d*9/0.46", 0, "", "s"), ("0", 0, "")]),
           ("NPK 12:32:16", [("d*23/0.32/50", 1, ""), ("(d*9-d*23/0.32*0.12)/0.46", 0, "", "s"), ("-d*23/0.32*0.16/0.6", 0, "", "s")]),
           ("NPK 10:26:26", [("d*23/0.26/50", 1, ""), ("(d*9-d*23/0.26*0.10)/0.46", 0, "", "s"), ("-d*23/0.26*0.26/0.6", 0, "", "s")]),
           ("TSP (46% P2O5)", [("d*23/0.46/50", 1, ""), ("d*9/0.46", 0, "", "s"), ("0", 0, "")]),
           ("20:20:0:13", [("d*23/0.20/50", 1, ""), ("(d*9-d*23/0.20*0.20)/0.46", 0, "", "s"), ("0", 0, "")])],
  "note": "Plus means add that much urea or MOP; minus means you can use that much less. Worked out from the grade printed on each bag: DAP 18% N and 46% P2O5, urea 46% N, MOP 60% K2O."},
 "add": [("Zincated DAP: what it is and when it helps",
  "<p>Zincated DAP is DAP with a small amount of zinc added. One company's zincated DAP, for example, is labelled 18% nitrogen, 46% phosphorus and 0.5% zinc. At 0.5%, a 50 kg bag carries about 250 grams of zinc.</p>"
  "<p>It gives the same phosphorus as plain DAP, so it does not help when DAP itself is short. It is useful where your soil test shows low zinc, which often shows up as small, pale new leaves in wheat, paddy and maize. Where zinc is very low, your agriculture office may advise zinc sulphate at sowing in place of, or as well as, zincated DAP.</p>")],
 "faq": [("What is zincated DAP?", "It is DAP with a little zinc added. One brand's label reads 18% nitrogen, 46% phosphorus and 0.5% zinc, which is about 250 grams of zinc in a 50 kg bag."),
         ("Is zincated DAP better than DAP?", "It gives the same nitrogen and phosphorus. The added zinc helps only where your soil is low in zinc, so check your soil test first."),
         ("What is the DAP dose per acre?", "It comes from your soil test. One 50 kg DAP bag gives 23 kg of phosphorus, so a crop that needs 23 kg of phosphorus per acre needs one bag per acre.")],
 "sources": [("Coromandel International: Godavari Ultra DAP (18% N, 46% P2O5, 0.5% zinc)", "https://www.coromandel.biz/godavari-ultra-dap/")]},

"/knowledge/potato-fertilizer-schedule": {
 "calc": {"title": "Potato fertilizer calculator: how much at each stage",
  "intro": "Enter the nitrogen, phosphorus and potash your soil test advises per acre. The calculator splits it into what goes in at planting and what goes in at earthing up.",
  "inputs": AREA + [("n", "Nitrogen (N), kg per acre", "75"), ("p", "Phosphorus (P2O5), kg per acre", "30"), ("k", "Potash (K2O), kg per acre", "40"),
                    ("sp", "Share of nitrogen at planting (%)", "50"), ("ps", "Phosphorus from", [("1", "DAP"), ("0", "SSP")])],
  "head": ["At planting (basal)", "Kilos for your land"],
  "rows": [("DAP", [(f"ps==1?p/0.46*{A}:0", 0, "")]),
           ("SSP", [(f"ps==0?p/0.16*{A}:0", 0, "")]),
           ("MOP (potash)", [(f"k/0.6*{A}", 0, "")]),
           ("Urea at planting", [(f"Math.max(0,n*sp/100-(ps==1?p/0.46*0.18:0))/0.46*{A}", 0, "")]),
           ("Urea at earthing up (25 to 30 days)", [(f"n*(100-sp)/100/0.46*{A}", 0, "")])],
  "note": "The starting figures are only an example within the published range for the plains; replace them with your soil test. Urea 46% N, DAP 18% N and 46% P2O5, SSP 16% P2O5, MOP 60% K2O. Urea comes in 45 kg bags, the others in 50 kg bags."},
 "add": [("How much fertilizer potato needs per acre",
  "<p>The National Horticulture Board gives these ranges per hectare. Divided by 2.47, they come to about this much per acre:</p>"
  "<div class=\"tablewrap\"><table class=\"packs\"><thead><tr><th>Region</th><th>Nitrogen (N)</th><th>Phosphorus (P2O5)</th><th>Potash (K2O)</th></tr></thead><tbody>"
  "<tr><td>Alluvial plains (north India, north Gujarat)</td><td>73 to 97 kg</td><td>24 to 36 kg</td><td>34 to 53 kg</td></tr>"
  "<tr><td>Black soils, plateau</td><td>49 to 61 kg</td><td>20 kg</td><td>20 kg</td></tr>"
  "<tr><td>Hills</td><td>40 to 61 kg</td><td>40 to 61 kg</td><td>20 to 40 kg</td></tr></tbody></table></div>"
  "<p>The board advises two-thirds of the nitrogen at planting with all the phosphorus and potash, and the rest at earthing up. Many growers use half and half. Set the share in the calculator to match the advice you follow.</p>"),
  ("Potato irrigation: how many days apart",
  "<p>The first irrigation should be light, about 5 to 7 days after planting. After that, potato needs water every 7 to 15 days, depending on the weather and the soil: sandy soil and warm weeks need the shorter gap, heavy soil and cold weeks the longer one.</p>"
  "<ul><li>Never let the ridges dry out from tuber initiation (about 35 days) onwards.</li>"
  "<li>Let the water rise only part of the way up the ridge, so the tubers do not sit in wet soil.</li>"
  "<li>Stop about 10 to 15 days before harvest, so the skins set.</li></ul>")],
 "faq": [("How much NPK does potato need per acre?", "On the alluvial plains, the published range works out to about 73 to 97 kg nitrogen, 24 to 36 kg phosphorus and 34 to 53 kg potash per acre. Your soil test decides the exact amount."),
         ("After how many days should potato be irrigated?", "Give the first light irrigation about 5 to 7 days after planting, then every 7 to 15 days depending on soil and weather."),
         ("Should potash be given in one dose or split?", "Usually all the potash goes in at planting. On light, sandy soil some growers give part of it again at earthing up.")],
 "sources": [("National Horticulture Board: potato, manures and fertilizers", "https://www.nhb.gov.in/pdf/vegetable/potato/pot007.pdf"),
             ("National Horticulture Board: potato, irrigation", "https://nhb.gov.in/pdf/vegetable/potato/pot006.pdf")]},

"/articles/mastering-neem-optimal-dosage-timing-and-application-techniques-for": {
 "calc": {"title": "Neem oil spray calculator",
  "intro": "Enter your pump size and the strength you want. See how much neem oil and soap go in each pump, and how much neem oil your field needs.",
  "inputs": [("t", "Pump (tank) size, litres", "16"), ("m", "Neem oil per litre of water, ml", "5"), ("s", "Soap or emulsifier per litre, ml", "1"),
             ("ar", "Area to spray", "1"), ("au", "Unit", AREA_UNITS), ("v", "Spray water you use per acre, litres", "150")],
  "rows": [("Neem oil in each pump", [("t*m", 0, "ml")]),
           ("Soap in each pump", [("t*s", 0, "ml")]),
           ("Pumps for your area", [(f"Math.ceil(v*{A}/t)", 0, "")]),
           ("Neem oil for your area", [(f"v*{A}*m/1000", 2, "litres")])],
  "note": "1 to 2 tablespoons of neem oil per gallon, as this article says, is about 4 to 8 ml per litre. Ready-made neem products come in different strengths (for example 300, 1500 or 10000 ppm azadirachtin), so follow the label of the bottle you bought."},
 "add": [("Neem oil dose in ml per litre",
  "<p>For plain cold-pressed neem oil, the article's 1 to 2 tablespoons per gallon works out to about 4 to 8 ml per litre of water, which is 60 to 120 ml in a 15 or 16 litre pump. Neem oil does not mix with water by itself, so add about 1 ml of liquid soap per litre and mix the oil and soap first, then add the water. Use the spray the same day.</p>"),
  ("How often, and at what time of day",
  "<ul><li><strong>How often:</strong> every 7 to 14 days. Use the shorter gap when pests are active and after rain, the longer one to keep pests away.</li>"
  "<li><strong>Time of day:</strong> early morning or late afternoon. In hot sun the spray dries too fast and can scorch leaves.</li>"
  "<li><strong>Weather:</strong> spray on a calm, dry day; rain soon after washes it off.</li>"
  "<li><strong>Coverage:</strong> wet the underside of the leaves, where aphids, whitefly and mites sit.</li></ul>"),
  ("How long neem takes to work",
  "<p>Neem works slowly. Insects stop feeding and stop growing over the next few days rather than dying at once, so judge it after about a week and keep to the gap. For a heavy attack that is already spreading fast, ask your agriculture office what to use.</p>")],
 "faq": [("How much neem oil per litre of water?", "For plain neem oil, about 4 to 8 ml per litre, with about 1 ml of liquid soap. For ready-made neem products, follow the label, because strengths differ."),
         ("How often should I spray neem oil on plants?", "Every 7 to 14 days: weekly when pests are active or after rain, every two weeks to keep them away."),
         ("What is the best time to spray neem oil?", "Early morning or late afternoon, on a calm, dry day. Avoid hot midday sun.")]},

# ------------------------------------------------------------------ potato pages
"/crops/potato": {
 "calc": {"title": "Seed potato calculator",
  "intro": "Enter your spacing and the average weight of one seed tuber. See how many tubers and how many quintals of seed you need.",
  "inputs": AREA + [("rs", "Row to row spacing (cm)", "60"), ("ps", "Tuber to tuber spacing (cm)", "20"), ("w", "Average seed tuber weight (grams)", "40")],
  "rows": [("Seed tubers per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))", 0, "")]),
           ("Seed per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))*w/100000", 1, "quintals")]),
           ("Seed for your land", [(f"{ACRE_M2}/((rs/100)*(ps/100))*w/100000*{A}", 1, "quintals")]),
           ("50 kg bags for your land", [(f"Math.ceil({ACRE_M2}/((rs/100)*(ps/100))*w/1000*{A}/50)", 0, "bags")])],
  "note": "At 60 by 20 cm, one acre holds about 33,700 seed tubers. Heavier seed tubers mean more quintals for the same number of plants."},
 "add": [("How much seed potato per acre",
  "<p>Seed is often the biggest single cost in potato, so count it before you buy. The number of tubers depends on spacing; the quintals depend on tuber size. At 60 by 20 cm, 40 gram tubers come to about 13.5 quintals per acre, and 50 gram tubers to about 17 quintals.</p>"
  "<p>Use healthy, sprouted seed of even size, so the crop comes up together. Tubers that are too small give weak plants; very large tubers raise the seed bill. See <a href=\"/crop-problems/potato-small-tubers\">why potatoes stay small</a> and the <a href=\"/knowledge/potato-fertilizer-schedule\">potato fertilizer schedule</a>.</p>")],
 "faq": [("How much seed potato is needed for one acre?", "At 60 by 20 cm spacing with 40 gram tubers, about 13.5 quintals. With larger tubers you need more; the calculator above works it out for your spacing and tuber size."),
         ("How many potato plants are there in one acre?", "At 60 cm between rows and 20 cm between tubers, about 33,700 plants per acre.")]},

"/crop-problems/potato-small-tubers": {
 "calc": {"title": "Potato dig test: estimate your yield",
  "intro": "Dig 5 to 10 plants from different parts of the field. Count the tubers and weigh them, then enter the averages here.",
  "inputs": AREA + [("rs", "Row to row spacing (cm)", "60"), ("ps", "Plant to plant spacing (cm)", "20"), ("tp", "Tubers per plant (average)", "6"), ("tw", "Average tuber weight (grams)", "50")],
  "rows": [("Plants per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))", 0, "")]),
           ("Estimated yield per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))*tp*tw/100000", 0, "quintals")]),
           ("Estimated yield for your land", [(f"{ACRE_M2}/((rs/100)*(ps/100))*tp*tw/100000*{A}", 0, "quintals")])],
  "note": "This assumes every spot in the field has a plant. Missing plants lower the real yield, so count gaps in a few rows too. Dig again after two weeks to see how fast the tubers are growing."},
 "add": [("Will small potatoes get bigger?",
  "<p>Yes, as long as the leaves stay green and healthy. Tubers keep filling while the plant can make food, so most of the weight is added in the bulking weeks. Growth stops when the leaves die from blight or frost, when the crop runs short of water, or when the haulms are cut.</p>"
  "<p>That is why a dig test two weeks apart tells you more than one dig: if the average tuber weight is still rising, protect the leaves and keep the water even. If it has stopped and the leaves are yellowing, the crop is close to its final size.</p>")],
 "faq": [("Do small potatoes get bigger if left in the ground?", "Only while the leaves are green. Once the haulms die or are cut, tubers stop growing; they only harden their skin."),
         ("How can I estimate potato yield before harvest?", "Dig 5 to 10 plants from different spots, count and weigh the tubers, and multiply the average weight per plant by the number of plants per acre. The calculator above does it for you.")]},

"/articles/potato-bulking-stage-water-and-care": {
 "calc": {"title": "Irrigation water and pump time calculator",
  "intro": "Enter how deep you want to wet the field and how much your pump gives. See the litres needed and how long to run the pump.",
  "inputs": AREA + [("dp", "Water depth for one irrigation (mm)", "25"), ("f", "Pump output (litres per minute)", "600")],
  "rows": [("Water for one irrigation", [(f"{ACRE_M2}*dp*{A}", 0, "litres")]),
           ("Pump running time", [(f"{ACRE_M2}*dp*{A}/f/60", 1, "hours")])],
  "note": "1 mm of water on one acre is about 4,047 litres. To measure your pump, time how long it takes to fill a 200 litre drum: 200 divided by the seconds, times 60, gives litres per minute."},
 "add": [("Measure your pump once, then irrigate by the clock",
  "<p>In the bulking weeks the aim is even moisture, not big floods. Measure your pump's output once with a drum and a watch, decide how deep you want to wet the ridges, and run the pump for the time the calculator shows. Light, regular irrigations keep tubers growing without waterlogging the ridge.</p>"
  "<p>On drip, check that every dripper works; a blocked line leaves a strip of dry ridges and small tubers.</p>")],
 "faq": [("How many litres of water does one acre need for one irrigation?", "About 4,047 litres for every millimetre of water. A light 25 mm irrigation is about 1 lakh litres per acre.")]},

"/guides/potato-early-blight-vs-late-blight": {
 "calc": {"title": "Spray mix calculator for blight sprays",
  "intro": "Enter your area, the spray water you use per acre and the dose on the label of the product your agriculture office advised. See how many pumps you need and how much product to buy.",
  "inputs": AREA + [("v", "Spray water per acre, litres", "150"), ("t", "Pump size, litres", "16"), ("g", "Label dose per litre (grams or ml)", "2")],
  "rows": [("Pumps for your land", [(f"Math.ceil(v*{A}/t)", 0, "")]),
           ("Product in each pump", [("g*t", 0, "g or ml")]),
           ("Product for your land", [(f"g*v*{A}/1000", 2, "kg or litres")])],
  "note": "Always use the dose printed on the label and wear gloves and a mask. Spray before a foggy spell, not after it."},
 "add": [("Early blight and late blight in Hindi",
  "<p>In Hindi, early blight is <strong>agheti jhulsa</strong> (अगेती झुलसा) and late blight is <strong>pachheti jhulsa</strong> (पछेती झुलसा). Whatever the name, the signs are the same: dry ringed spots on old leaves for early blight, and dark wet patches with white mould for late blight.</p>"),
  ("Same field, both diseases",
  "<p>A field can have both at once: early blight on the old, stressed lower leaves and late blight spreading in the canopy after foggy nights. If you see dark, wet patches anywhere, treat it as late blight first, because it moves much faster.</p>")],
 "faq": [("What is early blight of potato called in Hindi?", "Agheti jhulsa (अगेती झुलसा). Late blight is pachheti jhulsa (पछेती झुलसा)."),
         ("Can early blight and late blight occur together?", "Yes. Early blight often sits on older lower leaves while late blight spreads after cool, foggy nights. Act on late blight first.")]},

# ------------------------------------------------------------------ crop pages
"/crops/tobacco": {
 "calc": {"title": "Tobacco plants per acre calculator", "intro": "Enter your spacing to see how many plants fit in your field and how many nursery seedlings to raise.",
  **pop("90", "90", extra="10", buy="Seedlings to raise (with extra for gap filling)"),
  "note": "Change the spacing to the one you use; your variety and soil decide it."},
 "add": [("Tobacco farming in Gujarat",
  "<p>Gujarat grows about 89% of India's bidi tobacco area, mostly in middle Gujarat: Anand, Kheda and Vadodara, with smaller areas in Panchmahal and Dahod. The bidi tobacco season runs roughly from August to April. An ICAR status paper puts India's average bidi tobacco yield at about 2,460 kg per hectare, or about 10 quintals per acre.</p>"
  "<p>In Hindi, tobacco farming is <strong>tambaku ki kheti</strong> (तंबाकू की खेती); in Gujarati, <strong>tamaku</strong> (તમાકુ).</p>"),
  ("Why plant count matters in tobacco",
  "<p>Leaf weight per acre comes from the number of plants and the size of each leaf. Gaps from seedlings that die after transplanting are lost yield for the whole season, so raise extra seedlings and fill gaps within the first two weeks.</p>")],
 "faq": [("Which districts of Gujarat grow tobacco?", "Mainly Anand, Kheda and Vadodara in middle Gujarat, with smaller areas in Panchmahal and Dahod."),
         ("How many tobacco plants are there in one acre?", "At 90 by 90 cm, about 5,000 plants. At closer spacing there are more; use the calculator above with your spacing."),
         ("What is the average yield of bidi tobacco?", "An ICAR status paper puts it at about 2,460 kg per hectare, which is about 10 quintals per acre. Good fields give more.")],
 "sources": [("ICAR: Status paper on Indian bidi tobacco", "https://krishi.icar.gov.in/jspui/bitstream/123456789/76531/1/Status%20Paper%20-%20Indian%20Bidi%20Tobacco.pdf")]},

"/crops/pomegranate": {
 "calc": {"title": "Pomegranate plants per acre calculator", "intro": "Enter your spacing in metres to see how many plants you need.",
  **pop("4.5", "3", unit="m"), "note": "At 4.5 by 3 metres one acre holds about 300 plants."},
 "add": [("Why so many pomegranate flowers fall: male and fertile flowers",
  "<p>A pomegranate plant carries two kinds of flowers. Bell-shaped flowers, narrow at the base, are functionally male: they drop without setting fruit. Vase-shaped flowers, with a broad, swollen base, are the fertile ones that become fruit. Male flowers can be more than 60 to 70% of all flowers, depending on the variety and season.</p>"
  "<p>So heavy flower drop is not always a problem. Before you spray, pick 20 fallen flowers and look at the base. If most are bell-shaped, the drop is normal. If many vase-shaped flowers or small fruits are falling, look for water stress, thrips or a nutrient gap.</p>"),
  ("The three bahars",
  "<p>Growers choose one flowering season (bahar) per year: <strong>Ambe bahar</strong> with flowering around January and February, <strong>Mrig bahar</strong> around June and July, and <strong>Hasta bahar</strong> around September and October. Water and care follow the bahar you choose, so the plant rests before it.</p>")],
 "faq": [("Why are my pomegranate flowers falling?", "Most falling flowers are usually bell-shaped male flowers, which never set fruit. If vase-shaped flowers or small fruits fall, check for water stress, pests or a nutrient gap."),
         ("How do I tell male and female pomegranate flowers apart?", "Male flowers are bell-shaped with a narrow base. Fertile flowers are vase-shaped with a broad, swollen base that becomes the fruit."),
         ("How many pomegranate plants per acre?", "At 4.5 by 3 metres, about 300 plants per acre.")],
 "sources": [("Wetzstein and others, floral biology of pomegranate, University of Georgia", "https://crec.ifas.ufl.edu/media/crecifasufledu/extension/pomegranates/pdf/JASHS_Pom_Floral_Biology-Wetzstein_UGA.pdf")]},

"/crops/sugarcane": {
 "calc": {"title": "Sugarcane yield estimate: count canes in your field",
  "intro": "Count the millable canes in 10 metres of row at three or four spots, weigh a few canes, and enter the averages.",
  "inputs": AREA + [("rs", "Row to row spacing (cm)", "120"), ("c", "Millable canes in 10 metres of row", "100"), ("w", "Average weight of one cane (kg)", "1"),
                    ("pr", "Price your factory pays per tonne (₹)", "3500")],
  "rows": [("Canes per acre", [(f"c/10*{ACRE_M2}/(rs/100)", 0, "")]),
           ("Estimated yield per acre", [(f"c/10*{ACRE_M2}/(rs/100)*w/1000", 1, "tonnes")]),
           ("Estimated yield for your land", [(f"c/10*{ACRE_M2}/(rs/100)*w/1000*{A}", 1, "tonnes")]),
           ("Estimated value for your land", [(f"c/10*{ACRE_M2}/(rs/100)*w/1000*{A}*pr", 0, "₹")])],
  "note": "Count only canes that will be cut, not late tillers. Weigh at least five canes after removing tops and leaves."},
 "add": [("Sugarcane in Hindi and Gujarati",
  "<p>Sugarcane is <strong>ganna</strong> (गन्ना) in Hindi and <strong>sherdi</strong> (શેરડી) in Gujarati. Its botanical name is <em>Saccharum officinarum</em>. It is a long-duration commercial crop: it is planted from pieces of cane (setts), stays in the field for about a year or more, and can be kept for one or more ratoon crops after the first harvest.</p>"),
  ("Tillers in sugarcane",
  "<p>After the buds sprout, each mother shoot sends out side shoots called tillers, mostly in the second to fourth month after planting. Not every tiller becomes a cane: the late, shaded ones die off as the crop closes. Final yield depends on how many tillers survive to be millable canes, and how heavy each one gets.</p>"
  "<ul><li>Even germination and gap filling give an even stand of tillers.</li><li>Earthing up after tillering stops late, weak tillers.</li><li>Water stress in the tillering months cuts the cane count for the whole crop.</li></ul>")],
 "faq": [("What is sugarcane called in Hindi and Gujarati?", "Ganna (गन्ना) in Hindi and sherdi (શેરડી) in Gujarati."),
         ("Which type of crop is sugarcane?", "A long-duration commercial (cash) crop. It is planted from setts, stays about a year or more, and can give ratoon crops."),
         ("How can I estimate my sugarcane yield before harvest?", "Count millable canes in 10 metres of row at a few spots, weigh a few canes, and multiply. The calculator above does the arithmetic.")]},

"/crops/cumin": {
 "calc": {"title": "Cumin (jeera) seed and yield calculator",
  "intro": "See how much seed your land needs and what your expected yield comes to.",
  "inputs": AREA + [("sr", "Seed rate (kg per hectare)", "12"), ("y", "Expected yield (quintals per hectare)", "7")],
  "rows": [("Seed per acre", [("sr/2.4711", 1, "kg")]),
           ("Seed for your land", [(f"sr/2.4711*{A}", 1, "kg")]),
           ("Expected yield for your land", [(f"y/2.4711*{A}", 1, "quintals")])],
  "note": "The Spices Board gives a seed rate of 10 to 12 kg per hectare, and average yields of about 5 to 7 quintals per hectare for the main varieties."},
 "add": [("Jeera sowing time, seed rate and spacing",
  "<ul><li><strong>Sowing:</strong> in November, in the cool weather; late sowing pushes flowering into riskier weather.</li>"
  "<li><strong>Seed rate:</strong> 10 to 12 kg per hectare, about 4 to 5 kg per acre.</li>"
  "<li><strong>Spacing:</strong> rows 25 cm apart, plants about 10 cm apart, seed no deeper than 1.5 cm.</li>"
  "<li><strong>Water:</strong> usually 4 to 6 light irrigations in the season.</li></ul>"),
  ("Jeera harvesting time",
  "<p>Gujarat Cumin-2 matures in about 100 days and Gujarat Cumin-1 in 105 to 110 days; some Rajasthan varieties take 120 to 140 days. A crop sown in mid-November is usually harvested from late February into March. Harvest when the plants and seeds turn yellowish brown, and dry the seed to 8 to 9% moisture before storing it.</p>"),
  ("Cumin yield per acre",
  "<p>The Spices Board lists average yields of about 5 to 7 quintals per hectare for the main varieties, which is about 2 to 2.8 quintals per acre. Weather at flowering moves this more than anything else.</p>")],
 "faq": [("What is the seed rate of cumin per hectare?", "10 to 12 kg per hectare, which is about 4 to 5 kg per acre."),
         ("When is jeera harvested?", "About 100 to 110 days after sowing for the Gujarat varieties, so a mid-November crop is usually harvested from late February into March."),
         ("What is the yield of cumin per acre?", "The Spices Board lists about 5 to 7 quintals per hectare for the main varieties, about 2 to 2.8 quintals per acre.")],
 "sources": [("Spices Board India: cultivation practices for cumin", "https://www.indianspices.com/sites/default/files/cultivation_practices-CUMIN-1.pdf")]},

"/crops/castor": {
 "calc": {"title": "Castor (erandi) plants and seed calculator",
  "intro": "Enter your spacing and seed details to see how many plants fit in your field and how much seed to buy.",
  "inputs": AREA + [("rs", "Row to row spacing (cm)", "120"), ("ps", "Plant to plant spacing (cm)", "60"), ("hw", "Weight of 100 seeds (grams)", "30"), ("gm", "Germination (%)", "85")],
  "rows": [("Plants per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))", 0, "")]),
           ("Seed per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))*hw/100/1000/(gm/100)", 1, "kg")]),
           ("Seed for your land", [(f"{ACRE_M2}/((rs/100)*(ps/100))*hw/100/1000/(gm/100)*{A}", 1, "kg")])],
  "note": "Weigh 100 seeds from your own packet; hybrid seed size differs. The germination figure is printed on certified seed bags."},
 "add": [("Erandi in English: castor",
  "<p>Erandi (एरंडी, एरंड) is <strong>castor</strong> in English; in Gujarati it is <strong>divela</strong> (દિવેલા). Its botanical name is <em>Ricinus communis</em>. It is grown for its seed, which is crushed for castor oil, used in medicines, lubricants, paints and many industrial products. Gujarat grows most of India's castor.</p>"
  "<p>The seed is poisonous to eat because it contains ricin. Keep seed and cake away from children and animals.</p>")],
 "faq": [("What is erandi called in English?", "Castor. In Gujarati it is divela, and its botanical name is Ricinus communis."),
         ("Are castor seeds poisonous?", "Yes. The seeds contain ricin and should never be eaten. Keep seed and castor cake away from children and animals."),
         ("How many castor plants per acre?", "At 120 by 60 cm, about 5,600 plants per acre. Use the calculator above for your own spacing.")]},

"/crops/chilli": {
 "calc": {"title": "Chilli (mirchi) plants and nursery seed calculator",
  "intro": "Enter your spacing and seed details to see how many seedlings you need and how much seed to sow in the nursery.",
  "inputs": AREA + [("rs", "Row to row spacing (cm)", "60"), ("ps", "Plant to plant spacing (cm)", "45"), ("sg", "Seeds per gram (from the packet)", "150"),
                    ("gm", "Germination (%)", "70"), ("gx", "Extra seedlings for gap filling (%)", "20")],
  "rows": [("Plants per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))", 0, "")]),
           ("Seedlings for your land", [(f"Math.ceil({ACRE_M2}/((rs/100)*(ps/100))*{A}*(1+gx/100))", 0, "")]),
           ("Nursery seed for your land", [(f"{ACRE_M2}/((rs/100)*(ps/100))*{A}*(1+gx/100)/(gm/100)/sg", 0, "grams")])],
  "note": "Hybrid seed is costly, so count it before you sow. Seed packets list germination; seeds per gram differ by variety."},
 "add": [("How many days chilli takes to give fruit",
  "<p>Chilli seedlings are usually ready to transplant at about 35 to 45 days in the nursery. After transplanting, plants start flowering in about a month, and the first green chillies are usually picked roughly 60 to 75 days after transplanting, depending on the variety and the weather. Red, dry chillies take longer. The days printed on your seed packet are the best guide for your variety.</p>"),
  ("Mirchi ka paudha: a healthy plant",
  "<p>A healthy chilli plant has dark green leaves that lie flat, many side branches and flowers at every branch joint. Curled, puckered leaves point to leaf curl or sucking pests; flowers that drop in hot, dry wind point to water stress. See the problems on this page before you spray.</p>")],
 "faq": [("In how many days does a chilli plant give fruit?", "Usually the first green chillies are picked about 60 to 75 days after transplanting, depending on the variety. Check the days on your seed packet."),
         ("How many chilli plants are there in one acre?", "At 60 by 45 cm, about 15,000 plants per acre.")]},

"/crops/banana": {
 "calc": {"title": "Banana plants per acre calculator", "intro": "Enter your spacing in metres to see how many plants or tissue culture plants you need.",
  **pop("1.8", "1.8", unit="m"), "note": "At 1.8 by 1.8 metres one acre holds about 1,250 plants."},
 "add": [("Banana spacing and plants per acre",
  "<div class=\"tablewrap\"><table class=\"packs\"><thead><tr><th>Spacing</th><th>Plants per hectare</th><th>Plants per acre</th></tr></thead><tbody>"
  "<tr><td>1.5 x 1.5 m (dwarf Cavendish)</td><td>about 4,440</td><td>about 1,800</td></tr>"
  "<tr><td>1.8 x 1.8 m (Robusta, Nendran)</td><td>about 3,080</td><td>about 1,250</td></tr>"
  "<tr><td>2.1 x 2.1 m (tall varieties)</td><td>about 2,260</td><td>about 915</td></tr>"
  "<tr><td>Paired rows 1.2 x 1.2 x 2.0 m</td><td>about 5,200</td><td>about 2,100</td></tr></tbody></table></div>"
  "<p>Spacings and plants per hectare as given by Tamil Nadu Agricultural University; per acre is divided by 2.47.</p>"),
  ("Banana cultivation period",
  "<p>Bunches are usually ready 12 to 15 months after planting, depending on the variety, the season and care. A bunch matures about 100 to 150 days after the flower comes out. With tissue culture plants, the crop comes up evenly, so most bunches are harvested in a shorter window.</p>")],
 "faq": [("How long does banana take from planting to harvest?", "Usually 12 to 15 months. The bunch itself matures about 100 to 150 days after flowering."),
         ("How many banana plants per acre?", "At 1.8 by 1.8 metres about 1,250; at 1.5 by 1.5 metres about 1,800; with paired rows about 2,100.")],
 "sources": [("Tamil Nadu Agricultural University: banana", "https://agritech.tnau.ac.in/horticulture/horti_fruits_banana.html")]},

"/crops/onion": {
 "calc": {"title": "Onion plants per acre calculator", "intro": "Enter your spacing to see how many seedlings you need to transplant.",
  **pop("15", "10", extra="10", buy="Seedlings to raise (with extra)"),
  "note": "The National Horticulture Board gives 15 by 10 cm for kharif and 10 by 10 cm for rabi transplanting."},
 "add": [("Best soil for onions",
  "<p>Onion does best in loose, well-drained loam or sandy loam with plenty of organic matter. Bulbs stay small and misshapen in hard, heavy clay, and rot where water stands. Raised beds help on heavy soil. Mix well-rotted manure in before transplanting, and avoid fresh manure, which brings soil pests.</p>"),
  ("How often to water onions",
  "<ul><li>Irrigate right after transplanting, so the seedlings settle.</li>"
  "<li>After that, water lightly and often; onion roots are shallow, so the top few inches must stay moist, especially while bulbs swell.</li>"
  "<li>Do not flood the field; standing water rots the bulbs.</li>"
  "<li>Stop watering when the tops start to bend and fall over, so the necks close and bulbs store well.</li></ul>")],
 "faq": [("Which soil is best for onion?", "Loose, well-drained loam or sandy loam with organic matter. Heavy clay and waterlogged soil give small or rotting bulbs."),
         ("How often should onions be watered?", "Lightly and often, keeping the top soil moist while bulbs grow. Stop when the tops fall over before harvest."),
         ("How many onion plants per acre?", "At 15 by 10 cm about 2.7 lakh plants per acre; at 10 by 10 cm about 4 lakh.")],
 "sources": [("National Horticulture Board: onion, planting", "https://nhb.gov.in/pdf/vegetable/onion/oni010.pdf")]},

"/crops/mango": {
 "calc": {"title": "Mango trees per acre calculator", "intro": "Enter your spacing in metres and the layout to see how many trees fit in your land.",
  "inputs": AREA + [("rs", "Row to row spacing (m)", "10"), ("ps", "Tree to tree spacing (m)", "10"), ("ly", "Layout", [("1", "Square or rectangle"), ("1.155", "Triangle (hexagonal)")])],
  "rows": [("Trees per acre", [(f"{ACRE_M2}/(rs*ps)*ly", 0, "")]),
           ("Trees for your land", [(f"{ACRE_M2}/(rs*ps)*ly*{A}", 0, "")])],
  "note": "The triangle layout fits about 15% more trees at the same distance between trees."},
 "add": [("How many mango trees per acre",
  "<p>Traditional orchards are planted wide, such as 10 by 10 metres, which is about 40 trees per acre. High-density blocks use closer spacing such as 5 by 5 metres, about 160 trees per acre, and need regular pruning so light reaches every tree. Closer planting gives more fruit in the early years; wider planting suits large, long-lived trees with less pruning.</p>")],
 "faq": [("How many mango trees can be planted in one acre?", "About 40 at 10 by 10 metres, about 70 at 7.5 by 7.5 metres and about 160 at 5 by 5 metres in high-density planting.")]},

"/crops/coconut": {
 "calc": {"title": "Coconut palms per acre calculator", "intro": "Enter your spacing in metres and the layout to see how many palms or seedlings you need.",
  "inputs": AREA + [("sp", "Spacing between palms (m)", "7.5"), ("ly", "Layout", [("1", "Square"), ("1.155", "Triangle")]), ("gx", "Extra seedlings for gap filling (%)", "5")],
  "rows": [("Palms per acre", [(f"{ACRE_M2}/(sp*sp)*ly", 0, "")]),
           ("Palms for your land", [(f"{ACRE_M2}/(sp*sp)*ly*{A}", 0, "")]),
           ("Seedlings to buy", [(f"Math.ceil({ACRE_M2}/(sp*sp)*ly*{A}*(1+gx/100))", 0, "")])],
  "note": "Tamil Nadu Agricultural University advises 7.5 by 7.5 metres, which is 175 palms per hectare or about 71 per acre."},
 "add": [("How many years a coconut tree takes to give fruit",
  "<ul><li><strong>Dwarf varieties:</strong> about 3 to 4 years from planting to first flowering.</li>"
  "<li><strong>Hybrids:</strong> about 4 to 5 years to bearing.</li>"
  "<li><strong>Tall varieties:</strong> later; one tall variety released by CPCRI flowers about 67 months, or 5 and a half years, after planting.</li></ul>"
  "<p>Improved varieties then give roughly 80 to 130 nuts per palm per year, depending on the variety and care. Good feeding and water in the first years bring the first bunch sooner.</p>")],
 "faq": [("How many years does a coconut tree take to give fruit?", "Dwarf varieties about 3 to 4 years, hybrids about 4 to 5 years, and tall varieties about 5 to 6 years or more."),
         ("How many coconut palms per acre?", "At 7.5 by 7.5 metres in a square, about 71 palms per acre. In a triangle at the same distance, about 83.")],
 "sources": [("ICAR-CPCRI: coconut varieties", "https://cpcri.icar.gov.in/page/article/Coconut_Varieties"),
             ("Tamil Nadu Agricultural University: coconut spacing and planting", "https://agritech.tnau.ac.in/horticulture/horti_pcrops_coconut_spacing.html")]},

"/crops/vegetables": {
 "calc": {"title": "Vegetable plants and seed calculator",
  "intro": "Enter the spacing and seed details from your seed packet to see how many plants and how much seed you need.",
  "inputs": AREA + [("rs", "Row to row spacing (cm)", "60"), ("ps", "Plant to plant spacing (cm)", "45"), ("sg", "Seeds per gram (from the packet)", "250"),
                    ("gm", "Germination (%)", "75"), ("gx", "Extra for gap filling (%)", "15")],
  "rows": [("Plants per acre", [(f"{ACRE_M2}/((rs/100)*(ps/100))", 0, "")]),
           ("Plants for your land", [(f"Math.ceil({ACRE_M2}/((rs/100)*(ps/100))*{A}*(1+gx/100))", 0, "")]),
           ("Seed for your land", [(f"{ACRE_M2}/((rs/100)*(ps/100))*{A}*(1+gx/100)/(gm/100)/sg", 0, "grams")])],
  "note": "For crops sown straight in the field, add more for birds and poor emergence."},
 "add": [("Plants per acre at common spacings",
  "<div class=\"tablewrap\"><table class=\"packs\"><thead><tr><th>Spacing</th><th>Plants per acre</th></tr></thead><tbody>"
  "<tr><td>45 x 30 cm</td><td>about 30,000</td></tr><tr><td>45 x 45 cm</td><td>about 20,000</td></tr>"
  "<tr><td>60 x 45 cm</td><td>about 15,000</td></tr><tr><td>75 x 60 cm</td><td>about 9,000</td></tr>"
  "<tr><td>90 x 60 cm</td><td>about 7,500</td></tr></tbody></table></div>"),
  ("Vegetable farming by season in Gujarat",
  "<ul><li><strong>Kharif (June to October):</strong> okra, chilli, brinjal, cluster bean and gourds.</li>"
  "<li><strong>Rabi (October to February):</strong> cabbage, cauliflower, tomato, onion, potato, peas, carrot and leafy vegetables.</li>"
  "<li><strong>Summer (February to June):</strong> okra, cucumber, gourds, watermelon and cluster bean, with assured water.</li></ul>"
  "<p>Growing two or three vegetables with different seasons spreads your income and your risk through the year.</p>")],
 "faq": [("How do I calculate plants per acre for vegetables?", "Divide 4,047 square metres by the area each plant takes (row spacing times plant spacing, in metres). At 60 by 45 cm that is about 15,000 plants."),
         ("Which vegetables can be grown in rabi in Gujarat?", "Cabbage, cauliflower, tomato, onion, potato, peas, carrot and leafy vegetables do well in the cool season.")]},

"/guides/mango-flowering-care": {
 "add": [
  ("Best biostimulant for mango flowering: what to use, and when",
   "<p>No biostimulant can make a mango tree flower on its own. Flowers come from mature shoots and a cool, dry spell in winter. What a biostimulant can do is help a ready tree use that window well: humic products before flowering for roots and soil, and seaweed or amino acid products at panicle emergence and fruit set, when cold, fog and heat stress the tree. So the best biostimulant is the one that matches the stage your orchard is at.</p>"
   + '<div class="tablewrap"><table class="packs"><thead><tr><th>Stage</th><th>What the tree needs</th><th>Biostimulant that fits</th><th>What it does not replace</th></tr></thead><tbody><tr><td>After harvest to October</td><td>New shoots that grow and mature, and active roots</td><td>Humic or fulvic acid through the soil or drip; amino acids after pruning</td><td>Pruning, balanced feeding, irrigation</td></tr><tr><td>November to December, before panicles</td><td>Mature shoots, no new leaves, roots alive in dry soil</td><td>Usually nothing. Avoid any product that carries nitrogen</td><td>Holding back water and nitrogen</td></tr><tr><td>Panicle emergence</td><td>Panicles that grow evenly through cold nights, fog and mist</td><td>Seaweed extract, amino acids</td><td>Hopper and powdery mildew protection</td></tr><tr><td>Full bloom</td><td>Pollination by bees and flies</td><td>No sprays</td><td>Nothing</td></tr><tr><td>Fruit set to pea size</td><td>Holding young fruit through heat and wind</td><td>Seaweed extract, amino acids</td><td>Light, regular irrigation</td></tr></tbody></table></div>'),
  ("Biostimulant, growth regulator or fertiliser?",
   "<p>In India, biostimulants are their own category under Schedule VI of the Fertiliser Control Order: seaweed extracts, humic and fulvic acids, protein hydrolysates and amino acids, and plant extracts. The best-known flowering products are not biostimulants.</p>"
   "<ul><li><strong>Paclobutrazol</strong> is a plant growth regulator. It slows leafy growth so the tree flowers (see the section on paclobutrazol above).</li>"
   "<li><strong>Potassium nitrate</strong> is a fertiliser salt, used mostly in warm tropical areas to bring on bloom.</li>"
   "<li><strong>Boron and zinc</strong> are micronutrients. Use them only where a soil or leaf test shows a shortage.</li></ul>"
   "<p>Each does a different job. A bottle that promises more flowers without saying what is inside is a warning sign.</p>"),
  ("How to choose a biostimulant for mango flowering",
   "<ol><li><strong>Read the label.</strong> It should name the ingredient and its Schedule VI grade, for example a seaweed extract or potassium humate with its percentage.</li>"
   "<li><strong>Pick the type for the stage</strong>, using the table above.</li>"
   "<li><strong>For humic products, ask for potassium humate, not sodium humate.</strong> Sodium added again and again harms the soil. Read <a href=\"https://b2b.gujaratbio.com/resources/sodium-humate-fco-risk-for-biostimulant-brands\">why sodium humate is a risk</a>.</li>"
   "<li><strong>Ask whether it mixes</strong> with your hopper and mildew round. Do a jar test first and follow both labels.</li>"
   "<li><strong>Try it on a few trees first.</strong> Spray some trees, leave some in the same row unsprayed, and compare panicles and fruit set. Mango has on and off years, so judge over more than one season.</li></ol>"
   "<p>Our <a href=\"/products/immunity-mango-special\">Immunity Mango Special</a> is made for mango trees. Send a photo of your panicles on WhatsApp at 9978791167 and our team will tell you which stage your orchard is at and what suits it. Results differ by orchard, variety, weather and care. Farmers' results with any product are their own experiences, not promises.</p>")],
 "faq": [
  ("Which is the best biostimulant for mango flowering?", "There is no single best one. Seaweed extract is the most used at panicle emergence and fruit set, and humic products work best before flowering, through the roots and soil. Choose by the stage your orchard is at."),
  ("Can a biostimulant make my mango tree flower?", "No. Flowering needs mature shoots and a cool, dry spell. A biostimulant can help a ready tree flower evenly and hold its flowers through cold, fog and heat."),
  ("Is paclobutrazol a biostimulant?", "No. Paclobutrazol is a plant growth regulator. Biostimulants in India are a separate category under Schedule VI of the Fertiliser Control Order."),
  ("When should I spray seaweed extract on mango?", "At panicle emergence and again at fruit set. Do not spray at full bloom, because bees and flies need the flowers.")]},

"/crop-problems/mango-fruit-drop": {
 "calc": {"title": "Mango fruit drop counter",
  "intro": "Tag a few panicles at pea stage and count the fruits. Count again a week or two later and enter both counts here.",
  "inputs": [("pn", "Panicles tagged", "20"), ("f1", "Fruits on them at the first count", "80"), ("f2", "Fruits on them now", "30")],
  "rows": [("Fruits per panicle now", [("f2/pn", 1, "")]),
           ("Fruits kept since the first count", [("f2/f1*100", 0, "%")]),
           ("Fruits dropped since the first count", [("(f1-f2)/f1*100", 0, "%")])],
  "note": "Tag panicles on all four sides of a few trees. Compare trees that get different water or care; the difference tells you more than one number."},
 "add": [("How to count fruit drop in your orchard",
  "<ul><li>At pea stage, tie a coloured thread on 20 panicles spread over four or five trees, on all sides.</li>"
  "<li>Count the fruits on those panicles and write the number down.</li>"
  "<li>Count again after 7 to 15 days, and once more at marble stage.</li>"
  "<li>If a well-watered tree keeps clearly more fruit than a dry one, water is your problem; if all trees drop the same and hoppers are present, look at pests.</li></ul>"
  "<p>Most panicles end with only a few fruits each, and much of the early drop is natural. Counting tells you whether your drop is normal or worse than in your neighbour's orchard.</p>")],
 "faq": [("How many mangoes per panicle is normal?", "A panicle has hundreds of flowers but usually keeps only a few fruits to harvest. Compare your count with well-cared trees nearby rather than with the number of flowers.")]},
}

XLQ = {q for v in CALC.values() for q, a in v.get("faq", [])}

# Engine: one small script for every calculator on the site. Inputs carry data-v (a variable name), results carry
# data-f (an arithmetic formula over those names) and data-d (decimals); data-s="1" shows a + sign.
CALC_JS = ("document.querySelectorAll('.calc').forEach(function(c){var I=c.querySelectorAll('[data-v]'),O=c.querySelectorAll('[data-f]'),u=0;"
           "function run(){var n=[],v=[];I.forEach(function(i){n.push(i.dataset.v);v.push(parseFloat(i.value)||0)});"
           "O.forEach(function(o){var r;try{r=Function.apply(null,n.concat('return '+o.dataset.f)).apply(null,v)}catch(e){}"
           "o.textContent=(typeof r=='number'&&isFinite(r))?(o.dataset.s&&r>0.5?'+':'')+Math.round(r*Math.pow(10,+(o.dataset.d||0)))/Math.pow(10,+(o.dataset.d||0)):'-';"
           "if(o.textContent!='-')o.textContent=o.textContent.replace(/^([+-]?)(\\d+)/,function(m,s,d){return s+(+d).toLocaleString('en-IN')})})}"
           "function ev(){run();if(!u){u=1;(window.dataLayer=window.dataLayer||[]).push({event:'calculator_use',calculator:c.dataset.calc||''})}}"
           "var dn=0;c.addEventListener('input',ev);c.addEventListener('change',function(){ev();if(u&&!dn){dn=1;(window.dataLayer=window.dataLayer||[]).push({event:'calculator_complete',calculator:c.dataset.calc||'',page_path:location.pathname})}});run()});")
