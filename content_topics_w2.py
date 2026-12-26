# Topical authority, wave 2 (Dec 2026): organic farming (jeevamrut, schemes, benefits), crop fertilizers (papaya, tomato, citrus,
# dragon fruit), horticulture (polyhouse, high density, fruit trees by age) and biostimulants by crop stage, on www for farmers.
# No product doses and no promised results. Scheme figures are from PIB (Nov 2024, Aug 2025) and the MIDH Operational Guidelines 2025.
_WAH = '<a href="https://wa.me/919978791167">WhatsApp +91 99787 91167</a>'
_TH = lambda rows, head: ('<div class="tablewrap"><table class="packs"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
                          + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

TOPIC_W2 = [
 # ---------------- organic farming ----------------
 dict(slug="jeevamrut", date="2026-12-26", topic="organic-farming",
      prods=["immunity-granules", "immunity-gold"],
      title="Jeevamrut: How to Make It, How to Use It, and Its Limits",
      h1="Jeevamrut: how to make it on the farm, how to apply it, and what it can and cannot do",
      desc="Jeevamrut step by step for farmers: the ingredients most trainers teach, how long to ferment it, how to give it with irrigation or as a spray, ghanjeevamrut, common mistakes, and what jeevamrut does not supply.",
      answer="Jeevamrut is a fermented liquid made on the farm from fresh desi cow dung, cow urine, jaggery, pulse flour, a handful of soil from the farm and water. Kept in shade and stirred twice a day, it ferments in a few days and is then given with irrigation water or sprayed. It multiplies soil microbes and feeds soil life; it supplies very little nitrogen, phosphorus or potash, so it works best on soil that also gets compost, mulch and crop residue.",
      sections=[
       ("What jeevamrut is for", [
         ("html", "<p>Jeevamrut is the main input of natural farming. The dung and urine bring microbes, the jaggery and pulse flour feed them, and the farm soil adds the local microbes already adapted to that field. After fermentation the liquid is full of active bacteria and fungi. Given to the soil, it is meant to wake up soil life so that organic matter breaks down and nutrients cycle faster.</p>"
                  "<p>It is one part of a system. Natural farming also relies on mulching, mixed crops and soil that holds both air and moisture. See <a href=\"/guides/natural-farming\">natural farming in India</a>.</p>")]),
       ("The recipe most trainers teach", [
         ("html", _TH([
           ["Water", "200 litres", "In a plastic drum or cement tank, in shade"],
           ["Fresh desi cow dung", "About 10 kg", "Fresh, not dried"],
           ["Cow urine", "About 5 to 10 litres", "From the same cows if possible"],
           ["Jaggery", "About 1 to 2 kg", "Old jaggery is fine; some use sugarcane juice"],
           ["Pulse flour", "About 1 to 2 kg", "Gram, tur, moong or any pulse"],
           ["Soil", "A handful", "From the bund or under a big tree on your own farm"]],
           ["Ingredient", "For one drum", "Notes"]) +
          "<p>These are the amounts most natural farming trainers teach for one acre's dose. Ratios differ a little between states and trainers, so follow the method of your KVK or state natural farming programme.</p>")]),
       ("How to make it, step by step", [
         "Put the water in the drum and add the dung and urine. Mix well with a stick.",
         "Dissolve the jaggery and pulse flour in a bucket of water and add it to the drum.",
         "Add the handful of farm soil and stir again.",
         "Cover the drum with a gunny bag, not an airtight lid, and keep it in shade.",
         "Stir clockwise for a minute or two in the morning and evening.",
         "In about 2 to 7 days, depending on the weather, it is ready: it bubbles a little and has a sour, fermented smell, not a rotten one.",
         "Use it within about a week of it being ready. Make a fresh batch rather than keep an old one."]),
       ("How to apply jeevamrut", [
         "<strong>With irrigation:</strong> let it flow into the water channel slowly as the field is irrigated, so it spreads with the water. This is the most common way.",
         "<strong>Drip:</strong> filter it through cloth twice first. Many farmers prefer to drench it near the plants instead, because it can block emitters.",
         "<strong>Spray:</strong> filtered and diluted in water, in the cool of the morning or evening.",
         "<strong>Trees:</strong> pour it in the ring at the edge of the canopy on moist soil.",
         "Most programmes give it once or twice a month through the season. It works best where the soil is covered with mulch and kept moist."]),
       ("Ghanjeevamrut: the dry form", [
         "Ghanjeevamrut is made by mixing dung with jaggery, pulse flour and soil, sprinkling cow urine, and drying it in shade.",
         "It is broadcast or placed in the soil at sowing, and keeps much longer than liquid jeevamrut.",
         "Beejamrut, a related preparation, is used for seed treatment. See <a href=\"/guides/natural-farming\">natural farming</a> for the full set of preparations."]),
       ("Common mistakes", [
         "Using dried or old dung, which has few live microbes.",
         "Keeping the drum in the sun or sealing it airtight.",
         "Using it weeks after it is ready.",
         "Mixing it with chemical fertilizer, fungicide or copper in the same tank, which kills the microbes.",
         "Giving it to bare, dry, hard soil and expecting results without mulch, organic matter and moisture."]),
       ("What jeevamrut does not supply", [
         ("html", "<p>Jeevamrut supports soil life; it is not a full feed. The nitrogen, phosphorus and potash in a drum are small compared with what a crop removes. A tired soil with low organic matter needs compost, residue and time as well. See <a href=\"/guides/what-organic-manures-supply-fym-compost-vermicompost\">what organic manures actually supply</a> and <a href=\"/guides/organic-vs-conventional-yields-what-studies-find\">what studies find on yields</a>.</p>"
                  "<p>Some farmers who move away from chemicals also use biofertilizers such as <a href=\"/products/immunity-consortia\">Immunity Consortia</a> mixed into compost during the change. Strict natural farming keeps bought inputs to a minimum, so choose what fits your goal. Questions on your crop: " + _WAH + ".</p>")]),
      ],
      faq=[("What is jeevamrut?", "A fermented liquid made from fresh desi cow dung, cow urine, jaggery, pulse flour, farm soil and water, used to multiply soil microbes in natural farming."),
           ("How many days does jeevamrut take to ferment?", "Usually about 2 to 7 days in shade, stirred twice a day, depending on the weather."),
           ("How long can jeevamrut be kept?", "Use it within about a week of it being ready. Make a fresh batch rather than keep an old one."),
           ("How is jeevamrut applied?", "Most often with irrigation water flowing into the field. It can also be sprayed after filtering, or poured in the ring around trees."),
           ("Can jeevamrut be given through drip?", "Only after careful filtering, because it can block emitters. Many farmers drench it near the plants instead."),
           ("Does jeevamrut replace fertilizer?", "No. It supports soil life but supplies few nutrients. It works best with compost, mulch and crop residue.")]),

 dict(slug="organic-farming-schemes-india", date="2026-12-26", topic="organic-farming",
      prods=["immunity-gold", "immunity-granules"],
      title="Organic and Natural Farming Schemes in India: PKVY, NMNF",
      h1="Government schemes for organic and natural farming in India: PKVY, the National Mission on Natural Farming and more",
      desc="The main central schemes that support organic and natural farming: PKVY and its Rs 31,500 per hectare over three years, the National Mission on Natural Farming, PGS-India certification, MOVCDC for the North East, and how farmers join.",
      answer="The two main central schemes are Paramparagat Krishi Vikas Yojana (PKVY), which supports organic farming in clusters with Rs 31,500 per hectare over three years, and the National Mission on Natural Farming, approved in November 2024, which trains farmers and sets up natural farming clusters and bio-input resource centres. The North East has its own organic mission. Farmers join through their state agriculture department, usually as a group or cluster, so the first step is the district agriculture office or ATMA.",
      sections=[
       ("The schemes at a glance", [
         ("html", _TH([
           ["Paramparagat Krishi Vikas Yojana (PKVY)", "Organic farming in clusters, with PGS-India certification and market links", "Rs 31,500 per hectare over three years (PIB factsheet, August 2025)"],
           ["National Mission on Natural Farming (NMNF)", "Natural farming: training, clusters, bio-input resource centres, Krishi Sakhis", "Rs 2,481 crore approved on 25 November 2024 for 2025-26"],
           ["Mission Organic Value Chain Development for North Eastern Region (MOVCDC-NER)", "Organic value chains in the North Eastern states", "Through the state departments of the North East"],
           ["State schemes", "Many states add their own support for organic and natural farming", "Ask your district agriculture office"]],
           ["Scheme", "What it supports", "Support"]))]),
       ("PKVY: organic farming in clusters", [
         "PKVY started in 2015-16 and works through clusters of farmers who convert together.",
         "Support is Rs 31,500 per hectare over three years, for inputs, training, certification and marketing.",
         "Produce is certified under PGS-India, the Participatory Guarantee System, where farmer groups and local councils check each other instead of a paid outside certifier. See <a href=\"/guides/organic-certification-india-npop-pgs-jaivik-bharat\">organic certification in India: NPOP, PGS and Jaivik Bharat</a>.",
         "A PIB factsheet of August 2025 counted 52,289 clusters and about 14.99 lakh hectares covered since the scheme began.",
         "Funding is shared between the Centre and the state, so the details on the ground differ from state to state."]),
       ("National Mission on Natural Farming", [
         "Approved by the Union Cabinet on 25 November 2024, with an outlay of Rs 2,481 crore up to 2025-26.",
         "It aims to start natural farming on 7.5 lakh hectares in 15,000 clusters and reach 1 crore farmers.",
         "It plans 10,000 bio-input resource centres where farmers can buy ready preparations such as jeevamrut, and 30,000 Krishi Sakhis to train and support farmers.",
         "About 2,000 model farms are planned at KVKs, agricultural universities and on farmers' fields.",
         ("html", "<p>Details and guidelines are on the <a href=\"https://naturalfarming.dac.gov.in/\" rel=\"noopener\" target=\"_blank\">National Mission on Natural Farming portal</a>. For the method itself, see <a href=\"/guides/natural-farming\">natural farming</a> and <a href=\"/guides/jeevamrut\">jeevamrut</a>.</p>")]),
       ("How a farmer joins", [
         "Talk to your district agriculture office, the ATMA office or your KVK and ask which organic or natural farming cluster is open in your area this year.",
         "Most support goes through groups, so it helps to join with neighbouring farmers whose fields are close together.",
         "Keep your land records, Aadhaar, bank details and a soil test ready.",
         "Keep a farm diary of inputs from the first season. Certification needs records.",
         "Amounts and rules change. Check what is open now rather than relying on old figures."]),
       ("Before you convert", [
         ("html", "<p>A scheme helps with cost, but the farm still has to go through the change. Yields can dip in the first seasons on soil used to heavy chemicals, and certification takes a conversion period. Read <a href=\"/guides/converting-to-organic-farming-transition-years\">converting to organic farming: the transition years</a> and <a href=\"/guides/npop-allowed-restricted-prohibited-inputs\">the permitted, restricted and prohibited inputs</a> before you sign up.</p>"
                  "<p>If you want help planning the change on your crop, send your crop, area and soil test on " + _WAH + ". More in our <a href=\"/articles/topic/organic\">organic farming guides</a>.</p>")]),
      ],
      faq=[("What is PKVY?", "Paramparagat Krishi Vikas Yojana, the central scheme that supports organic farming in clusters, with PGS-India certification and market links."),
           ("How much does PKVY give per hectare?", "Rs 31,500 per hectare over three years, according to a PIB factsheet of August 2025."),
           ("What is the National Mission on Natural Farming?", "A central scheme approved on 25 November 2024 with Rs 2,481 crore to train farmers and start natural farming on 7.5 lakh hectares in 15,000 clusters."),
           ("How can I join an organic farming scheme?", "Ask your district agriculture office, ATMA or KVK which cluster is open in your area. Most support goes through farmer groups."),
           ("What is PGS-India?", "The Participatory Guarantee System, a group-based organic certification where farmers and local councils check each other. It is the certification used under PKVY."),
           ("Is there a scheme for natural farming in Gujarat?", "Gujarat runs its own natural farming programmes alongside the national mission. Ask your district agriculture office or ATMA what is open this year.")]),

 dict(slug="benefits-of-organic-farming", date="2026-12-26", topic="organic-farming",
      prods=["immunity-gold", "immunity-granules"],
      title="Benefits of Organic Farming, and the Trade-Offs to Plan For",
      h1="Benefits of organic farming: what it does for the soil, the farmer and the food, and what it costs",
      desc="The real benefits of organic farming for Indian farmers: soil organic carbon, soil life and water holding, lower input bills, residue-free produce and markets, and the honest trade-offs in yield, labour and the conversion years.",
      answer="Organic farming builds the soil: more organic carbon, more soil life, better structure and water holding. It cuts the money spent on chemical fertilizer and pesticides, keeps pesticide residues out of the food and away from the family who farm, and can open better-paying markets. The trade-offs are real too: yields can dip in the first seasons, more labour goes into compost and pest prevention, and certification takes time. Most farms gain most by changing step by step.",
      sections=[
       ("Benefits for the soil", [
         "<strong>More organic carbon:</strong> compost, manure, mulch and residue raise soil organic carbon over the years. See <a href=\"/guides/soil-organic-carbon-why-low-how-to-raise\">why soil organic carbon is low and how to raise it</a>.",
         "<strong>More soil life:</strong> earthworms, fungi and bacteria return when the soil is fed and covered. See <a href=\"/guides/soil-microbial-activity\">soil microbial activity</a>.",
         "<strong>Better structure:</strong> soil that crumbles, takes in water and lets roots go deep. See <a href=\"/guides/hard-compact-soil\">hard, compact soil</a>.",
         "<strong>Holds more water:</strong> organic matter acts like a sponge, which matters most in dry spells.",
         "<strong>Less erosion and runoff</strong> where the soil stays covered."]),
       ("Benefits for the farmer", [
         "<strong>Lower input bills:</strong> less money on chemical fertilizer and pesticides, with more made on the farm.",
         "<strong>Less exposure to pesticides</strong> for the family and workers who spray.",
         "<strong>Steadier soil over time:</strong> fields that do not need more fertilizer every year for the same crop. See <a href=\"/guides/why-yields-fall-on-old-land\">why yields fall on old land</a>.",
         "<strong>Markets:</strong> certified organic produce and export can pay more, where a buyer and certification are in place. See <a href=\"/guides/organic-certification-india-npop-pgs-jaivik-bharat\">organic certification in India</a>.",
         "<strong>Support:</strong> government schemes help with the cost of converting. See <a href=\"/guides/organic-farming-schemes-india\">organic and natural farming schemes</a>."]),
       ("Benefits for the food and the land", [
         "Food without synthetic pesticide residues.",
         "More birds, pollinators and natural enemies of pests on the farm.",
         "Less nitrate washing into wells and rivers.",
         ("html", "<p>At Gujarat Bio Organics we believe every person should have clean, healthy, residue-free food, and that we must hand fertile soil to the next generation. Read <a href=\"/our-impact\">our impact</a>.</p>")]),
       ("The trade-offs to plan for", [
         ("html", _TH([
           ["Yield", "Can dip in the first seasons on soil used to heavy chemicals, then recover as the soil improves", "<a href=\"/guides/organic-vs-conventional-yields-what-studies-find\">What studies find on yields</a>"],
           ["Labour", "More work making compost, mulching and preventing pests", "<a href=\"/guides/how-to-start-composting\">How to start composting</a>"],
           ["Conversion", "Certified organic needs a conversion period and records", "<a href=\"/guides/converting-to-organic-farming-transition-years\">The transition years</a>"],
           ["Pests", "Fewer quick fixes; prevention matters more", "<a href=\"/guides/biological-pest-and-disease-control\">Biological pest control</a>"],
           ["Market", "A premium needs a buyer and certification", "<a href=\"/guides/organic-food-labels-india-fssai-rules\">Organic food labels in India</a>"]],
           ["Trade-off", "What it means", "Read more"]) +
          "<p>Many of the common fears are myths, and some are real. See <a href=\"/guides/organic-farming-myths\">organic farming myths</a>.</p>")]),
       ("The way most farmers start", [
         ("html", "<p>Start on one plot, build organic matter, cut chemical fertilizer step by step, and compare cost and yield with the next plot at harvest. See <a href=\"/guides/reduce-chemical-fertilizer-without-yield-loss\">reduce chemical fertilizer without losing yield</a>. Our organic formulas, such as <a href=\"/products/immunity-gold\">Immunity Gold</a> and the Immunity Special for each crop, are used by farmers during the change; their experiences are on our <a href=\"/farmer-stories\">farmer stories</a> page in their own words. Ask us on " + _WAH + ".</p>")]),
      ],
      faq=[("What are the benefits of organic farming?", "More soil organic carbon and soil life, better structure and water holding, lower input bills, less pesticide exposure, residue-free food and access to organic markets."),
           ("Does organic farming reduce yield?", "Yields can dip in the first seasons on soil used to heavy chemicals and recover as the soil improves. Results vary by crop and farm."),
           ("Is organic farming profitable?", "It can be, through lower input costs and better prices, but a premium needs a buyer and certification. Plan the market before you convert."),
           ("How does organic farming help the soil?", "It feeds soil life with organic matter, raises organic carbon, and improves structure and water holding over the years."),
           ("What are the disadvantages of organic farming?", "More labour, a possible yield dip in the first seasons, a conversion period for certification, and fewer quick fixes for pests."),
           ("How should a farmer start organic farming?", "On one plot, with a soil test, compost and mulch, cutting chemical fertilizer step by step and comparing with the next plot.")]),

 # ---------------- crop-specific fertilizers ----------------
 dict(slug="fertilizer-for-papaya", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-fruit-special", "immunity-granules"],
      title="Fertilizer for Papaya: What, When and How to Apply",
      h1="Fertilizer for papaya: what the plant needs, how often to feed it, and why boron matters",
      desc="Papaya nutrition for farmers: a fast, hungry crop that needs nitrogen and potash in frequent splits, organic manure in the pit, boron and calcium for fruit, drip and drainage, and the common mistakes.",
      answer="Papaya grows fast and fruits continuously, so it needs regular feeding in small splits, usually every month or two from about a month after planting, rather than one or two big doses. Nitrogen builds the plant, potash fills and sweetens the fruit, and boron and calcium prevent deformed and cracked fruit. Organic manure goes in the pit at planting and around the plant later. Papaya hates standing water, so drainage matters as much as fertilizer.",
      sections=[
       ("What papaya needs, and why", [
         ("html", _TH([
           ["Nitrogen (N)", "Leaf and stem growth that carries the fruit", "Pale leaves, thin stem, slow growth"],
           ["Phosphorus (P)", "Roots at planting", "Slow start"],
           ["Potash (K)", "Fruit size, sweetness and keeping quality", "Small, less sweet fruit; weak plants"],
           ["Boron (B)", "Normal fruit set and shape", "Bumpy, deformed fruit; latex oozing from the fruit; fruit drop"],
           ["Calcium (Ca)", "Firm fruit and strong cells", "Soft fruit, poor keeping"],
           ["Organic manure", "Soil life, water holding, steady supply", "Hard soil, weak roots"]],
           ["Nutrient", "What it does in papaya", "Signs of shortage"]) +
          "<p>Boron shortage in papaya is common and shows as bumpy, deformed fruit. See <a href=\"/micronutrients/boron/boron-deficiency-symptoms-in-crops\">boron deficiency symptoms</a>.</p>")]),
       ("When to feed", [
         "<strong>At planting:</strong> well-rotted manure or compost mixed into the pit soil, with biofertilizers mixed into the manure.",
         "<strong>From about a month after planting:</strong> small doses every month or two, in a ring around the plant, then irrigate.",
         "<strong>From flowering onwards:</strong> keep potash going, and boron where the soil is short, because flowering and fruiting continue for many months.",
         "Use your state agricultural university's per-plant schedule for the amounts, with a soil test. Drip lets you give smaller doses more often. See <a href=\"/guides/fertigation\">fertigation</a>."]),
       ("How to apply", [
         "In a ring about 30 cm from the stem for young plants, moving out as the plant grows.",
         "Mix lightly into the topsoil, cover and irrigate.",
         "Mulch the basin to keep moisture and cool the soil.",
         "Never let water stand around the stem. Plant on raised beds or ridges in heavy soil."]),
       ("Common problems that are not nutrition", [
         "Papaya ring spot and leaf curl are virus diseases spread by insects. Fertilizer does not cure them; healthy seedlings, insect control and removing sick plants do.",
         "Collar rot and root rot come with waterlogging.",
         "Too few male or hermaphrodite plants in the field means poor fruit set.",
         "Seek your KVK's advice for these, and keep the plants well fed so they can carry their fruit."]),
       ("The papaya programme from Gujarat Bio Organics", [
         ("html", "<p><a href=\"/products/immunity-fruit-special\">Immunity Fruit Special</a> is our organic formula for fruit crops, used with water or drip as part of a stage-wise programme, with <a href=\"/products/immunity-granules\">Immunity Granules</a> in the pit or basin where the soil is hard. Results differ from farm to farm. Send your variety, planting month, area and irrigation on " + _WAH + " for a schedule. More crops in our <a href=\"/guides/crop-specific-fertilizers\">crop-specific fertilizer guide</a>.</p>")]),
      ],
      faq=[("Which fertilizer is best for papaya?", "A programme with regular nitrogen and potash in small splits, organic manure at planting, and boron and calcium where the soil is short."),
           ("How often should papaya be fertilized?", "Usually every month or two from about a month after planting, in small doses, because papaya grows and fruits continuously."),
           ("Why is my papaya fruit deformed?", "Boron shortage is a common cause of bumpy, deformed fruit with latex oozing. Virus disease and poor pollination can also deform fruit."),
           ("Does papaya need potash?", "Yes. Potash supports fruit size, sweetness and keeping quality, and it is needed through the fruiting months."),
           ("Can papaya be grown with drip fertigation?", "Yes. Drip lets you give small, frequent doses, which suits papaya well."),
           ("How do I protect papaya from waterlogging?", "Plant on raised beds or ridges in heavy soil and never let water stand around the stem.")]),

 dict(slug="fertilizer-for-tomato", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-vegetable-special", "immunity-granules"],
      title="Fertilizer for Tomato: Stage-Wise Schedule and Fruit Problems",
      h1="Fertilizer for tomato: what the crop needs at each stage, and how to stop blossom end rot and cracking",
      desc="Tomato nutrition for farmers: organic manure and phosphorus at transplanting, nitrogen for growth, potash and calcium for fruit, boron for flowers, drip fertigation, and the nutrition causes of blossom end rot, cracking and flower drop.",
      answer="Tomato needs a good base of organic manure with phosphorus at transplanting, steady nitrogen for growth, and more potash and calcium from flowering onwards for firm, well-coloured fruit. Boron supports flowering and fruit set. Give it in small, frequent splits, ideally through drip, and keep watering even. Blossom end rot and fruit cracking are often caused by calcium not reaching the fruit and uneven watering more than by a lack of fertilizer.",
      sections=[
       ("Stage-wise nutrition", [
         ("html", _TH([
           ["Transplanting", "Roots establish", "Organic manure in the bed; phosphorus near the roots; biofertilizers in the manure"],
           ["Vegetative (first month)", "Leaves and stems", "Nitrogen in small splits; steady water"],
           ["Flowering", "Flowers and fruit set", "Boron and calcium; avoid excess nitrogen"],
           ["Fruit development", "Fruit size and colour", "Potash and calcium; even watering"],
           ["Harvesting (many pickings)", "New fruit keeps setting", "Keep potash and calcium going between pickings"]],
           ["Stage", "What the crop is doing", "Nutrition focus"]) +
          "<p>Amounts depend on the variety (hybrid or open-pollinated), season and soil. Use your state agricultural university's schedule with a soil test. See <a href=\"/guides/hybrid-and-high-yield-crops-nutrient-demand\">hybrid and high-yield crops: nutrient demand</a>.</p>")]),
       ("Blossom end rot, cracking and flower drop", [
         "<strong>Blossom end rot:</strong> a dark, sunken patch at the bottom of the fruit. It comes from calcium not reaching the fruit, usually because of uneven watering, heat or too much nitrogen, even when soil calcium is fine.",
         "<strong>Fruit cracking:</strong> often after a dry spell followed by heavy watering or rain; keep watering even and potash adequate.",
         "<strong>Flower drop:</strong> heat above about 35°C, cold nights, too much nitrogen, or boron shortage. See <a href=\"/guides/flower-drop-before-fruit-set\">why flowers drop before fruit set</a>.",
         "<strong>Uneven colour (blotchy ripening):</strong> often linked to low potash and very hot sun on the fruit.",
         "More on calcium and boron: <a href=\"/micronutrients/guides/micronutrients-for-fruit-size-quality-brix\">micronutrients for fruit size and quality</a>."]),
       ("Drip and fertigation", [
         "Drip with mulch is the best system for tomato: small weekly doses, even moisture and fewer leaf diseases.",
         "Give calcium nitrate on a separate day from phosphate and sulphate fertilizers. See <a href=\"/guides/fertigation\">fertigation</a>.",
         "Without drip, give fertilizer in a band beside the row, cover and irrigate."]),
       ("Mistakes that cost fruit", [
         "Heavy urea after flowering: big leaves, fewer fruit, more pests.",
         "Long gaps between irrigations in fruiting.",
         "No organic manure in the bed, so the soil holds less water.",
         "Spraying calcium only after the fruit already shows rot; calcium has to reach young fruit."]),
       ("The vegetable programme from Gujarat Bio Organics", [
         ("html", "<p><a href=\"/products/immunity-vegetable-special\">Immunity Vegetable Special</a> is our organic formula for vegetables, used with water or drip as part of a stage-wise programme, with <a href=\"/products/immunity-granules\">Immunity Granules</a> in the beds at transplanting. Results differ from farm to farm. Send your variety, transplanting date, area and irrigation on " + _WAH + ". More on vegetables: <a href=\"/crops/vegetables\">vegetable guide</a>. More crops in our <a href=\"/guides/crop-specific-fertilizers\">crop-specific fertilizer guide</a>.</p>")]),
      ],
      faq=[("Which fertilizer is best for tomato?", "A programme with organic manure and phosphorus at transplanting, nitrogen for early growth, and potash, calcium and boron from flowering onwards."),
           ("What causes blossom end rot in tomato?", "Calcium not reaching the young fruit, usually because of uneven watering, heat or too much nitrogen."),
           ("Why are my tomato fruits cracking?", "Most often uneven watering, such as a dry spell followed by heavy irrigation or rain. Keep moisture even and potash adequate."),
           ("Why do tomato flowers drop?", "Heat, cold nights, too much nitrogen and boron shortage are common causes."),
           ("When should potash be given to tomato?", "From flowering onwards and through the picking months, for fruit size, colour and firmness."),
           ("Is drip good for tomato?", "Yes. Drip with mulch gives even moisture and small, frequent doses of fertilizer.")]),

 dict(slug="fertilizer-for-citrus", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-citrus-special", "immunity-granules"],
      title="Fertilizer for Citrus: Lemon, Mosambi, Orange and Kinnow",
      h1="Fertilizer for citrus trees: lemon, mosambi, orange and kinnow, what to give and when",
      desc="Citrus nutrition for farmers: organic manure and NPK by tree age, zinc, iron and manganese on alkaline soils, feeding around the bahar, how to apply in the basin without hurting roots, and links to citrus dieback.",
      answer="Citrus trees need organic manure every year, nitrogen in splits, potash for fruit quality, and phosphorus mainly when young. On the alkaline and calcareous soils common in western India, zinc, iron and manganese shortages are frequent and show as small, mottled or yellow leaves. Time the main feed with the flowering season (bahar) you take, apply in a ring at the edge of the canopy without deep digging near the trunk, and never let water stand at the collar.",
      sections=[
       ("What citrus needs", [
         ("html", _TH([
           ["Nitrogen (N)", "Leaves and new flush that carries flowers", "Pale yellow-green leaves"],
           ["Potash (K)", "Fruit size, juice and peel quality", "Small fruit, thin peel, poor keeping"],
           ["Zinc (Zn)", "Normal leaf size and new growth", "Small, narrow, mottled leaves ('little leaf')"],
           ["Iron (Fe)", "Green colour in new leaves", "New leaves yellow with green veins, on calcareous soil"],
           ["Manganese (Mn)", "Leaf colour and growth", "Faint mottling between veins"],
           ["Organic manure", "Soil life, water holding, root health", "Weak roots, dieback"]],
           ["Nutrient", "What it does in citrus", "Signs of shortage"]) +
          "<p>See <a href=\"/micronutrients/zinc/zinc-deficiency-symptoms-in-crops\">zinc deficiency</a> and <a href=\"/micronutrients/iron/iron-chlorosis-calcareous-soil\">iron chlorosis in calcareous soil</a>.</p>")]),
       ("Feeding around the bahar", [
         "Citrus growers in India take a flowering season by giving the tree a rest and then irrigating: ambia bahar (spring flowering), mrig bahar (monsoon flowering) or hasta bahar (autumn flowering).",
         "Give the main feed with organic manure when the rest ends and irrigation restarts, so the tree flushes and flowers well.",
         "Give a second split after fruit set, with potash for fruit development.",
         "Do not feed heavy nitrogen during the rest period; it breaks the rest and gives leaves instead of flowers.",
         "Your state agricultural university publishes per-tree amounts by age for your bahar and region; use them with a soil and leaf test."]),
       ("How to apply without hurting the roots", [
         "In a ring at the edge of the canopy, where the feeder roots are, not against the trunk.",
         "Mix lightly into the top few centimetres. Deep digging near the trunk cuts roots and opens the way to root rot.",
         "Use a double ring basin so irrigation water does not touch the trunk; water at the collar invites gummosis.",
         "Mulch the basin and irrigate after feeding."]),
       ("When the problem is not fertilizer", [
         ("html", "<p>Branches drying from the tips, gum oozing from the bark and trees declining year after year usually point to root rot, waterlogging, salty water or pests rather than a simple nutrient shortage. See <a href=\"/crop-problems/citrus-dieback\">citrus dieback</a> and <a href=\"/guides/salty-borewell-water-for-crops\">salty borewell water</a>. Our citrus page has the full calendar: <a href=\"/crops/citrus\">citrus farming</a>.</p>")]),
       ("The citrus programme from Gujarat Bio Organics", [
         ("html", "<p><a href=\"/products/immunity-citrus-special\">Immunity Citrus Special</a> is our organic formula made for lemon, mosambi, orange and kinnow, used in the basin with water and as part of a programme around your bahar, with <a href=\"/products/immunity-granules\">Immunity Granules</a> where the soil is hard. Results differ from orchard to orchard. Send the crop, tree age and number, your bahar and irrigation on " + _WAH + " for a schedule. More crops in our <a href=\"/guides/crop-specific-fertilizers\">crop-specific fertilizer guide</a>.</p>")]),
      ],
      faq=[("Which fertilizer is best for lemon trees?", "Organic manure every year, nitrogen in splits, potash for fruit, and zinc, iron and manganese where the soil is alkaline."),
           ("When should citrus trees be fertilized?", "The main feed when the rest ends and irrigation restarts for your bahar, and a second split after fruit set."),
           ("Why are my lemon leaves small and yellow?", "Often zinc or iron shortage, common on alkaline and calcareous soils. Root problems from waterlogging can look similar."),
           ("Where should fertilizer be applied to citrus?", "In a ring at the edge of the canopy, mixed lightly into the topsoil, with the trunk kept dry."),
           ("Can urea be given during the bahar rest?", "It is best avoided. Heavy nitrogen breaks the rest and gives leaves instead of flowers."),
           ("What causes citrus dieback?", "Usually root rot, waterlogging, salty water or pests, sometimes together with poor nutrition.")]),

 dict(slug="dragon-fruit-farming", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-fruit-special", "immunity-granules"],
      title="Dragon Fruit Farming in India: Planting, Care and Nutrition",
      h1="Dragon fruit farming in India: planting on posts, care through the year, and nutrition",
      desc="Dragon fruit for Indian farmers: a climbing cactus grown on posts, well-drained soil, organic manure, modest nitrogen and more potash for fruiting, pruning, night flowering and hand pollination, and what to avoid.",
      answer="Dragon fruit is a climbing cactus grown on concrete posts with a ring at the top, in well-drained soil that never waterlogs. It needs plenty of organic manure, modest nitrogen for new shoots, and more potash and calcium in the fruiting months. It flowers at night in flushes through the warm, wet months, and fruits about a month after flowering. Good drainage, pruning to keep hanging shoots, and steady feeding in small doses matter more than heavy fertilizer.",
      sections=[
       ("Why farmers are planting it", [
         "It tolerates heat and dry spells and uses little water once established.",
         "It starts fruiting from the second year and keeps bearing for many years.",
         "It suits light, sandy and stony soils where other fruits struggle, as long as drainage is good.",
         "Markets are still developing in many areas, so plan where you will sell before planting a large area."]),
       ("Planting", [
         "Concrete or stone posts with a ring or frame at the top, so the shoots hang down and fruit.",
         "Several cuttings around each post, planted into raised mounds with organic manure.",
         "Well-drained soil; dragon fruit rots quickly in standing water.",
         "Some shade in the first months in very hot areas."]),
       ("Nutrition through the year", [
         ("html", _TH([
           ["Establishment (first year)", "Shoots climb the post", "Organic manure in the mound; small, frequent nitrogen; steady moisture"],
           ["Before flowering", "Shoots mature", "Less nitrogen; organic manure and potash"],
           ["Flowering and fruiting (warm, wet months)", "Night flowers, fruit in about a month", "Potash, calcium and magnesium; boron where short"],
           ["After the season", "Rest and pruning", "Organic manure; prune old and crowded shoots"]],
           ["Stage", "What the plant does", "Nutrition focus"]) +
          "<p>Too much nitrogen gives soft, green shoots that rot and flower less. Organic manure around the post every year is the base. Use local recommendations for amounts, with a soil test.</p>")]),
       ("Flowering, pollination and pruning", [
         "Flowers open at night and close by morning. Some varieties set fruit on their own; others need hand pollination at night or early morning.",
         "Prune shoots that grow upwards or inside the frame, and keep the hanging ones that will fruit.",
         "Remove damaged and diseased shoots, which spread stem rot."]),
       ("Feeding dragon fruit with Gujarat Bio Organics", [
         ("html", "<p><a href=\"/products/immunity-fruit-special\">Immunity Fruit Special</a> is our organic formula for fruit crops, used with water around the post as part of a seasonal programme, with <a href=\"/products/immunity-granules\">Immunity Granules</a> in the mound. Results differ from farm to farm. Send your plant age, number of posts and irrigation on " + _WAH + ". More in <a href=\"/guides/horticulture-in-india\">horticulture in India</a> and our <a href=\"/guides/crop-specific-fertilizers\">crop-specific fertilizer guide</a>.</p>")]),
      ],
      faq=[("Is dragon fruit farming profitable in India?", "It can be, because it bears for many years on poor soils with little water, but markets are still developing. Plan where you will sell before planting."),
           ("Which fertilizer is best for dragon fruit?", "Plenty of organic manure, modest nitrogen for new shoots, and more potash and calcium in the fruiting months."),
           ("When does dragon fruit flower in India?", "In flushes through the warm, wet months, with flowers opening at night and fruit ready about a month later."),
           ("Does dragon fruit need hand pollination?", "Some varieties set fruit on their own; others need hand pollination at night or early morning."),
           ("Why is my dragon fruit rotting?", "Usually waterlogging or too much nitrogen. Dragon fruit needs well-drained soil and modest feeding."),
           ("How many years does dragon fruit take to fruit?", "It usually starts fruiting from the second year after planting.")]),

 # ---------------- horticulture ----------------
 dict(slug="polyhouse-farming", date="2026-12-26", topic="horticulture",
      prods=["immunity-vegetable-special", "immunity-gold"],
      title="Polyhouse Farming in India: Types, Crops, Cost and Subsidy",
      h1="Polyhouse farming in India: the types, the crops that pay, the running costs and the subsidy",
      desc="Polyhouse and protected cultivation for Indian farmers: naturally ventilated polyhouses, shade net and insect net houses, crops such as capsicum, cucumber and gerbera, fertigation, soil sickness and salt build-up, and the MIDH 2025 cost norms.",
      answer="A polyhouse is a frame covered with UV-stabilised plastic that protects a crop from rain, heat, wind and many pests, so high-value vegetables and flowers can be grown for longer seasons. Most Indian polyhouses are naturally ventilated; shade net and insect net houses are cheaper options. Success depends on training, drip fertigation, clean seedlings and keeping the soil healthy. Under the MIDH guidelines of 2025, the government supports 50% of the cost norm for a naturally ventilated polyhouse, up to 2,500 square metres per farmer.",
      sections=[
       ("Types of protected cultivation", [
         ("html", _TH([
           ["Naturally ventilated polyhouse", "Plastic roof, side and roof vents, often insect net on the sides", "Capsicum, cucumber, tomato, gerbera, rose"],
           ["Fan-and-pad greenhouse", "Cooling with fans and wet pads", "High-value flowers and nurseries; high running cost"],
           ["Shade net house", "Shade net cuts sun and heat", "Leafy vegetables, nurseries, some flowers"],
           ["Insect net house", "Fine net keeps insects out", "Vegetables where virus-carrying insects are a problem"],
           ["Low tunnels and plastic mulch", "Low cost cover in the open field", "Early vegetables, melons"]],
           ["Type", "What it is", "Common crops"]))]),
       ("The crops that pay", [
         "Coloured capsicum, seedless cucumber and tomato are the most common vegetables.",
         "Gerbera, rose and carnation are the main flowers, where there is a flower market nearby.",
         "Vegetable seedling nurseries pay well where farmers buy seedlings.",
         "Choose the crop by your market first. A polyhouse crop needs a buyer at a better price than the open field."]),
       ("Nutrition and water inside a polyhouse", [
         "Drip fertigation is essential: small daily or weekly doses of water-soluble fertilizers by crop stage. See <a href=\"/guides/fertigation\">fertigation</a>.",
         "Calcium and boron matter for fruit quality in capsicum and tomato. See <a href=\"/guides/fertilizer-for-tomato\">fertilizer for tomato</a>.",
         "Rain does not wash the soil inside, so salts from fertilizer and borewell water build up. Check soil EC every season and flush with good water when needed. See <a href=\"/guides/salty-borewell-water-for-crops\">salty borewell water</a>.",
         "Add organic matter to the beds every crop, and use biofertilizers to keep soil life going."]),
       ("Soil sickness, nematodes and pests", [
         "Growing the same crop in the same beds year after year builds up nematodes, root rots and wilts.",
         "Rotate crop families, add organic matter, and solarise or treat the beds between crops as your KVK or horticulture department advises.",
         "Keep doors closed, use double doors and sticky traps, and remove infected plants early.",
         "See <a href=\"/guides/biological-pest-and-disease-control\">biological pest and disease control</a>."]),
       ("Cost and subsidy", [
         ("html", _TH([
           ["Naturally ventilated polyhouse, tubular structure", "Rs 1,200 per sq m up to 500 sq m; Rs 1,050 up to 1,008 sq m; Rs 1,000 up to 2,500 sq m", "50%", "2,500 sq m"],
           ["Naturally ventilated polyhouse, bamboo structure", "Rs 450 per sq m", "50%", "2,500 sq m"],
           ["Shade net house, tubular structure", "Rs 710 per sq m", "50%", "2,500 sq m"],
           ["Plastic mulching", "Rs 40,000 per hectare", "50%", "2 hectares"]],
           ["Item", "Cost norm", "Assistance", "Maximum per farmer"]) +
          "<p>Source: MIDH Operational Guidelines 2025 (dated 31 December 2024). Norms are 15% higher in the North Eastern and Himalayan states and some other areas, and many states add their own top-up. Ask your district horticulture office what is open this year, and get training before you build. The real cost includes the plastic, which needs replacing every few years, labour, seedlings and fertigation.</p>")]),
       ("Feeding polyhouse crops with Gujarat Bio Organics", [
         ("html", "<p>Our liquid formulas, such as <a href=\"/products/immunity-vegetable-special\">Immunity Vegetable Special</a> and <a href=\"/products/immunity-npk-consortia\">Immunity NPK Consortia</a>, can go through drip in a polyhouse as part of a fertigation programme. Send your crop, area and drip system on " + _WAH + ". More in <a href=\"/guides/horticulture-in-india\">horticulture in India</a>.</p>")]),
      ],
      faq=[("What is polyhouse farming?", "Growing crops under a frame covered with UV-stabilised plastic, which protects them from rain, heat, wind and many pests."),
           ("Which crops are best for a polyhouse?", "Coloured capsicum, seedless cucumber, tomato, gerbera and rose are the most common. Choose by your market."),
           ("How much subsidy is there for a polyhouse?", "Under the MIDH guidelines of 2025, 50% of the cost norm, up to 2,500 square metres per farmer. States may add more."),
           ("What is the cost of a polyhouse per square metre?", "The MIDH 2025 cost norm for a naturally ventilated tubular polyhouse is Rs 1,000 to Rs 1,200 per square metre, depending on size."),
           ("Why do polyhouse yields fall after a few years?", "Salt build-up, nematodes and root diseases in the beds. Check soil EC, flush salts, rotate crops and add organic matter."),
           ("Is a shade net house cheaper than a polyhouse?", "Yes. The MIDH 2025 cost norm for a tubular shade net house is Rs 710 per square metre.")]),

 dict(slug="high-density-planting", date="2026-12-26", topic="horticulture",
      prods=["immunity-fruit-special", "immunity-gold"],
      title="High-Density Planting of Fruit Trees: How It Works",
      h1="High-density planting of fruit trees: how it works, which crops suit it, and what it needs",
      desc="High-density and meadow orchards for Indian farmers: more trees per acre with closer spacing, dwarfing varieties and rootstocks, pruning to keep trees small, drip and fertigation, earlier yields, and the costs and risks.",
      answer="High-density planting puts more fruit trees per acre at closer spacing and keeps each tree small by pruning, dwarfing varieties or rootstocks. It gives fruit earlier and more per acre in the first years, and the fruit is easier to spray and pick. It also costs more to plant, needs pruning every year, drip irrigation and frequent small feeds, and fails if the trees are allowed to grow big. Mango, guava, apple, citrus and pomegranate are the main crops grown this way in India.",
      sections=[
       ("How it differs from a traditional orchard", [
         ("html", _TH([
           ["Trees per acre", "Few, widely spaced", "Many, closely spaced"],
           ["Tree size", "Large, allowed to grow", "Small, kept by pruning"],
           ["First good crop", "After many years", "Earlier"],
           ["Irrigation", "Basin or flood", "Drip"],
           ["Feeding", "Once or twice a year", "Small, frequent doses, often by fertigation"],
           ["Planting cost", "Lower", "Higher: more plants, drip, more labour"]],
           ["", "Traditional", "High density"]))]),
       ("Crops grown at high density in India", [
         "<strong>Mango:</strong> with varieties and pruning that keep the canopy small. See <a href=\"/guides/high-density-kesar-mango\">high-density Kesar mango</a>.",
         "<strong>Guava:</strong> meadow orchards with very close spacing and heavy pruning.",
         "<strong>Apple:</strong> on dwarfing rootstocks with trellis support. See <a href=\"/crops/apple\">apple</a>.",
         "<strong>Citrus and pomegranate:</strong> closer spacing with canopy management. See <a href=\"/crops/citrus\">citrus</a> and <a href=\"/crops/pomegranate\">pomegranate</a>.",
         "Spacing, variety and rootstock are specific to each crop and region. Take them from your state agricultural university or horticulture department."]),
       ("What high density needs", [
         "<strong>Pruning every year:</strong> the whole system depends on keeping trees small and open to light. A missed year is hard to recover.",
         "<strong>Drip and fertigation:</strong> more trees share the same soil, so water and nutrients go in small, frequent doses. See <a href=\"/guides/fertigation\">fertigation</a>.",
         "<strong>Organic matter:</strong> roots are crowded, so the soil under the rows needs compost and mulch every year.",
         "<strong>Micronutrients:</strong> zinc and boron run short faster when cropping is heavy. See <a href=\"/micronutrients/guides/micronutrients-for-fruit-size-quality-brix\">micronutrients for fruit quality</a>.",
         "<strong>Pest watch:</strong> a closed canopy holds humidity; keep it open and spray on time."]),
       ("Risks to weigh", [
         "Higher money at planting, before the first crop.",
         "Skilled pruning labour every year.",
         "Weaker results on poor soil or with salty water.",
         "Converting an old orchard is not the same thing; old trees can be rejuvenated by heavy pruning, but that is a separate practice.",
         ("html", "<p>Support for new orchards and drip is available through MIDH and state horticulture departments. See <a href=\"/guides/horticulture-in-india\">horticulture in India</a>.</p>")]),
       ("Feeding high-density orchards with Gujarat Bio Organics", [
         ("html", "<p>Our liquid formulas, such as <a href=\"/products/immunity-fruit-special\">Immunity Fruit Special</a>, your crop's Immunity Special and <a href=\"/products/immunity-npk-consortia\">Immunity NPK Consortia</a>, go through drip as part of a stage-wise programme. Send your crop, spacing, tree age and drip system on " + _WAH + ". See also <a href=\"/guides/fruit-tree-fertilizer-by-age\">fruit tree fertilizer by age</a>.</p>")]),
      ],
      faq=[("What is high-density planting?", "Growing more fruit trees per acre at closer spacing and keeping each tree small by pruning, dwarfing varieties or rootstocks."),
           ("Which fruit crops suit high-density planting?", "Mango, guava, apple, citrus and pomegranate are the main ones in India."),
           ("What are the advantages of high-density planting?", "Earlier fruit, more fruit per acre in the first years, and smaller trees that are easier to spray and pick."),
           ("What are the disadvantages of high-density planting?", "Higher planting cost, pruning every year, and the need for drip and frequent feeding."),
           ("How should a high-density orchard be fertilized?", "In small, frequent doses through drip, with organic matter under the rows every year and micronutrients where short."),
           ("What spacing should I use?", "It depends on the crop, variety and region. Take it from your state agricultural university or horticulture department.")]),

 dict(slug="fruit-tree-fertilizer-by-age", date="2026-12-26", topic="horticulture",
      prods=["immunity-fruit-special", "immunity-granules"],
      title="Fruit Tree Fertilizer by Age: Young, Bearing and Old Trees",
      h1="Fruit tree fertilizer by age: how feeding changes from the planting pit to a bearing tree and an old orchard",
      desc="How fruit tree nutrition changes with age: the planting pit, young trees building their frame, the first crops, full bearing trees and old orchards, where to apply as the canopy grows, and why leaf tests matter for bearing trees.",
      answer="A fruit tree's needs grow with its canopy. In the planting pit it needs organic manure and phosphorus for roots; young trees need small, frequent doses to build their frame; from the first crops the amounts rise each year and potash becomes more important; full bearing trees are fed around harvest and fruit set by crop stage; and old trees usually need their soil rebuilt first. The feeding ring moves outward with the edge of the canopy every year.",
      sections=[
       ("Feeding at each age", [
         ("html", _TH([
           ["Planting pit", "Roots establish", "Well-rotted manure or compost in the pit soil; phosphorus; biofertilizers and mycorrhiza in the manure"],
           ["Young trees (frame building)", "Branches and canopy", "Small doses several times a year, mostly nitrogen with organic manure; close to the trunk"],
           ["First crops", "Starts bearing", "Amounts rise each year; potash increases; feed by stage, not just by date"],
           ["Full bearing", "Heavy crops every year", "Main feed around harvest with organic manure; potash and calcium for fruit; micronutrients by leaf test"],
           ["Old trees", "Declining, crowded", "Rebuild soil under the canopy; prune; micronutrients; check roots and water"]],
           ["Age", "What the tree is doing", "Feeding focus"]) +
          "<p>Your state agricultural university publishes per-tree amounts by age for each fruit crop. Use them with a soil test, and add a leaf test once trees are bearing.</p>")]),
       ("Where to put the fertilizer as the tree grows", [
         "Feeder roots spread to the edge of the canopy and beyond. Apply in a ring at the drip line, not against the trunk.",
         "For young trees, the ring is close to the trunk; widen it every year as the canopy spreads.",
         "On drip, add drippers or move laterals outward as trees grow.",
         "Mix lightly into the topsoil, cover, irrigate and mulch."]),
       ("Crop by crop", [
         ("html", "<p>Each fruit has its own timing: mango is fed after harvest and kept off nitrogen before flowering; citrus is fed around its bahar; banana and papaya are fed continuously. See <a href=\"/guides/fertilizer-for-mango-tree\">fertilizer for mango</a>, <a href=\"/guides/fertilizer-for-citrus\">fertilizer for citrus</a>, <a href=\"/guides/fertilizer-for-coconut-tree\">fertilizer for coconut</a>, <a href=\"/guides/fertilizer-for-banana\">fertilizer for banana</a> and <a href=\"/guides/fertilizer-for-papaya\">fertilizer for papaya</a>.</p>")]),
       ("Common mistakes", [
         "Giving a young tree the same dose as a bearing tree, which can burn roots.",
         "Dumping fertilizer at the trunk year after year.",
         "Feeding a bearing tree only chemical fertilizer, so the soil under the canopy wears out.",
         "Feeding an old, declining tree more and more without checking roots, water and soil. See <a href=\"/crop-problems/citrus-dieback\">dieback</a> and <a href=\"/crop-problems/mango-alternate-bearing\">alternate bearing</a>."]),
       ("Fruit programmes from Gujarat Bio Organics", [
         ("html", "<p><a href=\"/products/immunity-fruit-special\">Immunity Fruit Special</a> and the Immunity Special for each main fruit crop are used as part of a programme that changes with tree age, with <a href=\"/products/immunity-granules\">Immunity Granules</a> in the pit or basin. Results differ from orchard to orchard. Send your crop, tree age, number of trees and irrigation on " + _WAH + ". More in <a href=\"/guides/horticulture-in-india\">horticulture in India</a>.</p>")]),
      ],
      faq=[("How much fertilizer does a young fruit tree need?", "Small amounts several times a year, rising with age. Use your state agricultural university's per-tree schedule for your crop."),
           ("Where should fertilizer be applied to a fruit tree?", "In a ring at the edge of the canopy, which moves outward each year as the tree grows."),
           ("What should go in the planting pit?", "Well-rotted manure or compost, phosphorus for roots, and biofertilizers or mycorrhiza mixed into the manure."),
           ("When does a fruit tree need more potash?", "From its first crops onwards, and most during fruit development."),
           ("Why should bearing trees have a leaf test?", "It shows micronutrient shortages, such as zinc and boron, before they cost a crop."),
           ("How do I feed an old fruit tree?", "Rebuild the soil under the canopy with organic matter, prune, check roots and water, and correct micronutrients.")]),

 # ---------------- biostimulants ----------------
 dict(slug="biostimulants-by-crop-stage", date="2026-12-26", topic="biostimulants",
      prods=["immunity-gold", "immunity-granules"],
      title="Biostimulants by Crop Stage: Which One, When and Why",
      h1="Biostimulants by crop stage: which type helps at sowing, growth, flowering, fruit set and stress",
      desc="A stage-by-stage guide to biostimulants for farmers: humic acid and biofertilizers at sowing, seaweed and amino acids at transplanting and stress, seaweed with boron and calcium at flowering, potash support at fruit filling, and what not to expect.",
      answer="Each type of biostimulant fits a stage. Humic acid and biofertilizers suit sowing and planting, when roots are forming. Seaweed extract and amino acids suit transplanting, flowering, fruit set and recovery from stress such as heat, cold or a damaging spray. Fulvic acid helps carry micronutrients in sprays and drip. Late in the season, the aim is fruit or grain filling and quality. No biostimulant replaces fertilizer, water or pest control; it helps a crop use them.",
      sections=[
       ("Stage by stage", [
         ("html", _TH([
           ["Sowing or planting", "Roots and soil life", "Humic acid, biofertilizers, mycorrhiza", "<a href=\"/guides/humic-acid-and-root-zone-development\">Humic acid and roots</a>"],
           ["Transplanting", "New roots, less shock", "Seaweed extract and amino acids", "<a href=\"/guides/seaweed-fertilizer\">Seaweed fertilizer</a>"],
           ["Vegetative growth", "Healthy leaves, nutrient uptake", "Fulvic acid with micronutrients; amino acids", "<a href=\"/guides/fulvic-acid-uses\">Fulvic acid uses</a>"],
           ["Before and at flowering", "Even flowering, pollen", "Seaweed extract, with boron where short", "<a href=\"/articles/when-to-spray-seaweed-extract\">When to spray seaweed</a>"],
           ["Fruit set", "Holding the set", "Seaweed extract, amino acids, with calcium where needed", "<a href=\"/guides/flower-drop-before-fruit-set\">Flower drop</a>"],
           ["Fruit or grain filling", "Size, sugar, quality", "Amino acids and seaweed with a balanced potash supply", "<a href=\"/guides/amino-acid-fertilizer\">Amino acid fertilizer</a>"],
           ["Stress at any stage", "Recovery from heat, cold, drought, salt, hail or spray damage", "Amino acids, seaweed extract", "<a href=\"/guides/biostimulants-for-salinity-and-drought-stress\">Biostimulants for stress</a>"]],
           ["Stage", "What the crop needs", "Biostimulant types that fit", "Read more"]))]),
       ("How to use them well", [
         "Spray in the cool of the morning or evening, on a crop that is not wilting.",
         "Before a known stress is often better than after: spray before a cold spell or heat wave.",
         "Follow the label dose. More is not better.",
         "Do a jar test before mixing with fungicides, insecticides or micronutrients.",
         "Through drip, inject in the middle of the irrigation run. See <a href=\"/guides/fertigation\">fertigation</a>."]),
       ("What biostimulants cannot do", [
         "Replace nitrogen, phosphorus or potash.",
         "Make a tree flower when the conditions for flowering are missing. See <a href=\"/guides/biostimulant-vs-plant-growth-regulator\">biostimulant vs growth regulator</a>.",
         "Cure a disease or kill a pest.",
         "Fix a soil problem such as salinity or waterlogging.",
         "Give the same result on every farm. Results differ with soil, weather and management."]),
       ("Stage-wise programmes from Gujarat Bio Organics", [
         ("html", "<p>Our crop formulas, such as <a href=\"/products/immunity-gold\">Immunity Gold</a> for any crop, the Immunity Special for each crop, and <a href=\"/products/immunity-finisher\">Immunity Finisher</a> for the last stage, are made to be used by stage. Send your crop and its stage on " + _WAH + " and our team will tell you which product fits now. More in <a href=\"/guides/what-are-biostimulants\">biostimulants for crops</a>.</p>")]),
      ],
      faq=[("Which biostimulant should be used at sowing?", "Humic acid and biofertilizers, which support root growth and soil life."),
           ("Which biostimulant helps flowering?", "Seaweed extract is the most used at flowering, with boron where the soil is short."),
           ("Which biostimulant helps after frost or heat?", "Amino acids and seaweed extract help crops recover from stress, and work best sprayed before the stress if possible."),
           ("Can biostimulants be used at every stage?", "Yes, but the type should match the stage. Follow the label and do not expect them to replace fertilizer."),
           ("Can biostimulants be mixed with pesticides?", "Often yes, but do a jar test first and follow both labels."),
           ("Do biostimulants increase yield?", "They can help a crop use nutrients and handle stress, but results differ from farm to farm and are not guaranteed.")]),
]
