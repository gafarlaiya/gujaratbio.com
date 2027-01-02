# Topical authority hubs (Dec 2026): eight topics Gafar wants GBO to own.
# Wave 1 guides are in content_topics_bio/_bst/_org/_hort.py. Hub pages are built by topics_build.py at /topics/<slug>.
# Organic farming keeps its existing hub at /articles/topic/organic; natural farming is added to its "Start here" list in build.py.
for _f in ("content_topics_bio.py", "content_topics_bst.py", "content_topics_org.py", "content_topics_hort.py", "content_topics_w2.py", "content_topics_humic.py"):
    exec(open(os.path.join(ROOT, _f), encoding="utf-8").read())
TOPIC_GUIDES = TOPIC_BIO + TOPIC_BST + TOPIC_ORG + TOPIC_CROP + TOPIC_HORT + TOPIC_W2 + TOPIC_HUMIC

# hub slug -> (name in a sentence, hub page data). "start" = (url, title, text) cards, in reading order.
TOPICS = {
 "biofertilizers": dict(name="biofertilizers",
   title="Biofertilizers: Start Here, Types, Uses and Guides | GBO",
   desc="Everything on biofertilizers for Indian farmers: what they are, Azotobacter, Rhizobium, mycorrhiza, PSB, KMB and ZSB, liquid vs carrier, how to apply, and which to use for your crop.",
   h1="Biofertilizers", lead="Living microbes that fix nitrogen and free the phosphorus, potash and zinc already in your soil. Start with the basics, then the type you need.",
   intro_h="What this section covers",
   intro="Biofertilizers carry living bacteria or fungi that work around the roots. They fix nitrogen from the air or release nutrients the soil holds but the crop cannot reach. They work slowly, only in a living soil with organic matter and moisture, and they support a balanced feeding programme rather than replace it. These guides explain each type, which crops it suits, how to apply it without killing the microbes, and what it cannot do.",
   start=[("/guides/biofertilizers", "Biofertilizer: what it is and how to use it", "The main types, how to apply them, and why they fail."),
          ("/guides/azotobacter-biofertilizer", "Azotobacter", "Free-living nitrogen fixer for non-legume crops."),
          ("/guides/rhizobium-biofertilizer", "Rhizobium", "Nodules on legumes, seed treatment and how to check nodules."),
          ("/guides/mycorrhiza-vam-biofertilizer", "Mycorrhiza (VAM)", "Root fungi for water and phosphorus, and the crops that do not host them."),
          ("/guides/psb-kmb-zsb-biofertilizers", "PSB, KMB and ZSB", "Freeing phosphorus, potash and zinc already in your soil."),
          ("/guides/liquid-biofertilizer-and-how-to-apply", "Liquid vs carrier, consortia and how to apply", "Seed, root dip, soil and drip, and what not to mix."),
          ("/guides/which-biofertilizers-to-use", "Which biofertilizers to use, crop by crop", "A table for each crop."),
          ("/guides/biofertilizers-what-they-can-and-cannot-do", "What biofertilizers can and cannot do", "An honest look at the limits.")],
   more=[("/products", "Immunity biofertilizers: all 11 types"), ("https://b2b.gujaratbio.com/resources/types-of-biofertilizers", "Types of biofertilizers (business site)"),
         ("https://b2b.gujaratbio.com/biofertilisers-manufacturer-india", "Biofertilizer manufacturer in India: bulk and private label")]),
 "biostimulants": dict(name="biostimulants",
   title="Biostimulants: Start Here, Types, Uses and Guides | GBO",
   desc="Biostimulants for Indian farmers: what they are, seaweed, humic and fulvic acid, amino acids, how they differ from growth regulators, when to use them, and the plant science behind them.",
   h1="Biostimulants", lead="Products that help the plant use nutrients better and cope with stress. What each type does, when it helps, and what it cannot do.",
   intro_h="What this section covers",
   intro="A biostimulant is not a fertilizer and not a pesticide. Seaweed extracts, humic and fulvic acids, amino acids and other biostimulants support roots, flowering, fruit set and stress tolerance, and in India they are regulated under Schedule VI of the Fertiliser (Control) Order. These guides explain each type in plain words, how they differ from plant growth regulators, and the plant science behind them in our six-part Plant Science Series.",
   start=[("/guides/what-are-biostimulants", "Biostimulants for crops", "How to use them, the types and the rules in India."),
          ("/guides/humic-acid", "Humic acid", "What it does, the types, what 98% means and why sodium matters."),
          ("/guides/seaweed-fertilizer", "Seaweed fertilizer", "What seaweed extract does, the types, and when to apply."),
          ("/guides/fulvic-acid-uses", "Fulvic acid uses", "Carrying micronutrients, foliar and drip, and how it differs from humic acid."),
          ("/guides/amino-acid-fertilizer", "Amino acid fertilizer", "Plant vs animal source, and when to spray."),
          ("/guides/biostimulant-vs-plant-growth-regulator", "Biostimulant vs plant growth regulator", "Why paclobutrazol and GA3 are not biostimulants."),
          ("/guides/humic-acid-and-root-zone-development", "Humic acid and the root zone", "How humic substances support roots."),
          ("/guides/seaweed-extracts-and-plant-physiology", "Seaweed extracts and plant physiology", "The science, in plain language."),
          ("/plant-science-series", "The Plant Science Series", "Six guides on roots, hormones and biostimulant science.")],
   more=[("/articles/when-to-spray-seaweed-extract", "When to spray seaweed extract, stage by stage"), ("https://b2b.gujaratbio.com/resources/what-is-a-biostimulant", "Biostimulant meaning and FCO categories (business site)"),
         ("https://b2b.gujaratbio.com/biostimulants-manufacturer-india", "Biostimulant manufacturer in India: bulk, private label and export")]),
 "organic-fertilizer": dict(name="organic fertilizer",
   title="Organic Fertilizer: Start Here, Types, Compost and Guides | GBO",
   desc="Organic fertilizer for Indian farmers: types, FYM, compost and vermicompost, PROM, what organic manures really supply, how to apply them, and how to cut chemical fertilizer step by step.",
   h1="Organic fertilizer", lead="Manures, compost, vermicompost and organic formulas that feed the soil as well as the crop.",
   intro_h="What this section covers",
   intro="Organic fertilizer carries fewer nutrients than chemical fertilizer, and releases them slowly, but it feeds soil life, raises organic carbon and improves the soil's structure and water holding. Most farms do best with organic fertilizer as the base and a smaller, targeted dose of other nutrients on top. These guides cover the types, how to make compost and vermicompost, PROM as a phosphorus source, what manures really supply, and how to use them.",
   start=[("/guides/organic-fertilizer", "Organic fertilizer: types and how to use it", "FYM, compost, vermicompost, oil cakes, FOM and PROM."),
          ("/guides/vermicompost", "Vermicompost", "How to make it, use it and judge its quality."),
          ("/guides/prom-phosphate-rich-organic-manure", "PROM", "Rock phosphate composted with organic matter."),
          ("/guides/what-organic-manures-supply-fym-compost-vermicompost", "What organic manures actually supply", "Published nutrient values and their limits."),
          ("/guides/how-to-start-composting", "How to start composting", "Pit, heap or bin, step by step."),
          ("/guides/compost-and-humic-acid", "Compost and humic acid", "Why they work better together."),
          ("/guides/organic-alternative-to-dap", "The organic alternative to DAP", "Feeding the crop when DAP is short."),
          ("/guides/reduce-chemical-fertilizer-without-yield-loss", "Reduce chemical fertilizer without losing yield", "Step by step.")],
   more=[("/products", "Immunity organic fertilizers"), ("https://b2b.gujaratbio.com/organic-fertilizer-manufacturer-india", "Organic fertilizer manufacturer in India (business site)")]),
 "crop-nutrition": dict(name="crop-specific fertilizers",
   title="Crop-Specific Fertilizers: Start Here, Crop by Crop | GBO",
   desc="Crop-specific fertilizers and nutrition for Indian crops: what each crop needs at each stage, fertilizer for mango, banana, coconut, potato and more, and the Immunity Special for each crop.",
   h1="Crop-specific fertilizers", lead="Every crop needs a different balance at a different time. Find your crop.",
   intro_h="What this section covers",
   intro="Banana needs a lot of potash, pulses need little nitrogen, and mango must not get heavy nitrogen before flowering. A crop-specific programme puts the right balance at the right stage, on top of organic manure and a soil test. These guides explain what each crop needs and when, and the Immunity Special made for it.",
   start=[("/guides/crop-specific-fertilizers", "Crop-specific fertilizer: what it is", "How it differs from a general fertilizer, and how to choose."),
          ("/guides/fertilizer-for-mango-tree", "Fertilizer for mango trees", "What, when and how by tree age."),
          ("/guides/fertilizer-for-banana", "Fertilizer for banana", "Stage-wise needs and how to apply."),
          ("/guides/fertilizer-for-coconut-tree", "Fertilizer for coconut trees", "Potash, magnesium, boron and button shedding."),
          ("/knowledge/potato-fertilizer-schedule", "Potato fertilizer schedule", "By days, planting to harvest."),
          ("/guides/how-much-do-crops-remove-nutrients-per-tonne", "Nutrients removed per tonne", "How much each crop takes from the soil."),
          ("/micronutrients", "Micronutrients", "Zinc, boron, iron and the rest, crop by crop."),
          ("/crops", "Crop guides", "Stages, problems and care for 20 crops.")],
   more=[("/products", "The Immunity Specials for each crop"), ("https://b2b.gujaratbio.com/crop-specific-fertilizers", "Crop-specific fertilizers in bulk (business site)")]),
 "granules": dict(name="soil granules",
   title="Soil Granules and Zyme Granules: Start Here | GBO",
   desc="Soil-applied granules for Indian farmers: what soil granules and soil conditioners do, zyme granules explained, humic and seaweed granules, how to apply them and what to check on the bag.",
   h1="Soil granules and zyme granules", lead="Granules and conditioners that work in the soil around the roots. What they carry, when to apply them, and how to judge a bag.",
   intro_h="What this section covers",
   intro="Soil granules are applied at sowing, planting or earthing up and release slowly into the root zone. Many carry humic acid, seaweed or organic matter rather than nutrients; zyme granules are a shop name for this kind of product. These guides explain the types, how they differ from powders and liquids, how to apply them and what to check before buying.",
   start=[("/guides/granular-fertilizer-and-soil-conditioner", "Soil granules and soil conditioners", "Types, uses and how to apply."),
          ("/guides/zyme-granules", "Zyme granules", "What is inside, how farmers use them, and the 2025 rules."),
          ("/products/immunity-granules", "Immunity Granules", "Our soil-applied granules for hard soil and weak roots."),
          ("/guides/hard-compact-soil", "Hard, compact soil", "Why it happens and how to fix it."),
          ("/guides/organic-alternative-to-dap", "The organic alternative to DAP", "Granules, crop Specials and Gold together.")],
   more=[("https://b2b.gujaratbio.com/granular-biostimulants-manufacturer-india", "Granular biostimulants manufacturer (business site)"), ("https://b2b.gujaratbio.com/zyme-granules-manufacturer", "Zyme granules manufacturer (business site)")]),
 "horticulture": dict(name="horticulture",
   title="Horticulture: Start Here, Orchards, Nutrition and Drip | GBO",
   desc="Horticulture for Indian growers: fruit, vegetable and plantation crops, orchard care through the year, nutrition by stage, fertigation, high density planting and crop guides.",
   h1="Horticulture", lead="Fruits, vegetables, plantation crops and spices: care through the year, nutrition by stage, and water.",
   intro_h="What this section covers",
   intro="Horticulture earns more per acre than most field crops, but it needs more care: the right nutrition at each stage, steady water, pruning and pest management, on a soil that stays healthy for decades. These guides cover the orchard year, nutrition for fruit and plantation crops, fertigation and high-density planting, with our crop guides for mango, banana, citrus, pomegranate, apple and coconut.",
   start=[("/guides/horticulture-in-india", "Horticulture in India", "The crops, the orchard year and nutrition that pays."),
          ("/guides/fertigation", "Fertigation", "Fertilizer through drip, step by step."),
          ("/guides/high-density-kesar-mango", "High-density Kesar mango", "Spacing, pruning and planning."),
          ("/guides/fertilizer-for-mango-tree", "Fertilizer for mango trees", "What, when and how by tree age."),
          ("/guides/fertilizer-for-banana", "Fertilizer for banana", "Stage-wise needs."),
          ("/crops/fruits", "Fruit orchards", "Stages, problems and care."),
          ("/crops/vegetables", "Vegetables", "Stages, problems and care."),
          ("/micronutrients/guides/micronutrients-for-fruit-size-quality-brix", "Micronutrients for fruit size and quality", "Size, firmness and brix.")],
   more=[("/crops", "All crop guides"), ("https://b2b.gujaratbio.com/crops", "Crop programmes in bulk (business site)")]),
}
# Natural farming joins the existing organic farming hub (/articles/topic/organic) rather than a new one.
TOPIC_ORG_HUB_ADD = [("/guides/natural-farming", "Natural farming", "Jeevamrut, mulching, mixed crops and how to start on one plot."),
                     ("/guides/jeevamrut", "Jeevamrut", "How to make it, how to apply it, and what it does not supply."),
                     ("/guides/organic-farming-schemes-india", "Organic and natural farming schemes", "PKVY, the National Mission on Natural Farming, and how to join."),
                     ("/guides/benefits-of-organic-farming", "Benefits of organic farming", "For the soil, the farmer and the food, and the trade-offs.")]
# A short "More on this topic" block at the end of every wave 1 guide: hub first, then the other guides in the hub.
for _g in TOPIC_GUIDES:
    _t = _g.get("topic")
    if _t in TOPICS:
        _hub = TOPICS[_t]
        _links = [f'<a href="/topics/{_t}">All our guides on {_hub["name"]}</a>'] + [f'<a href="{u}">{n}</a>' for u, n, d in _hub["start"] if u != f"/guides/{_g['slug']}"][:5]
    elif _t == "organic-farming":
        _links = ['<a href="/articles/topic/organic">All our guides on organic and natural farming</a>', '<a href="/guides/what-is-organic-farming">What is organic farming?</a>',
                  '<a href="/guides/organic-vs-natural-farming">Organic vs natural farming</a>', '<a href="/guides/converting-to-organic-farming-transition-years">Converting to organic farming</a>']
    else: continue
    _g["sections"] = _g["sections"] + [("More on this topic", _links)]

# Wave 2 guides join the end of their hubs' "Start here" lists (wave 1 guides keep their "More on this topic" links).
TOPICS["crop-nutrition"]["start"][5:5] = [("/guides/fertilizer-for-citrus", "Fertilizer for citrus", "Lemon, mosambi, orange and kinnow, around the bahar."),
    ("/guides/fertilizer-for-papaya", "Fertilizer for papaya", "Frequent splits, potash, and boron for fruit shape."),
    ("/guides/fertilizer-for-tomato", "Fertilizer for tomato", "Stage-wise needs, blossom end rot and cracking."),
    ("/guides/dragon-fruit-farming", "Dragon fruit farming", "Posts, drainage and feeding through the year.")]
TOPICS["horticulture"]["start"][5:5] = [("/guides/fruit-tree-fertilizer-by-age", "Fruit tree fertilizer by age", "From the planting pit to old trees."),
    ("/guides/high-density-planting", "High-density planting", "More trees per acre, pruning and drip."),
    ("/guides/polyhouse-farming", "Polyhouse farming", "Types, crops, fertigation and the 2025 subsidy norms.")]
TOPICS["biostimulants"]["start"][5:5] = [("/guides/biostimulants-by-crop-stage", "Biostimulants by crop stage", "Which type helps at sowing, flowering, fruit set and stress.")]
# Humic acid spoke guides (2 Jan 2027) join the biostimulants hub; humus also joins the organic fertilizer hub.
TOPICS["biostimulants"]["more"] = [(u, n) for u, n in _HG[1:]] + TOPICS["biostimulants"]["more"]
TOPICS["organic-fertilizer"]["more"] = [("/guides/humus-in-soil", "Humus in soil: what it is and how to build it")] + TOPICS["organic-fertilizer"]["more"]


SEASON_GUIDES = TOPIC_GUIDES + SEASON_GUIDES
