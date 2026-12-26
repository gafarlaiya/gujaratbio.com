# Topical authority, wave 1 (Dec 2026): organic fertilizer and crop-specific fertilizer clusters on www, for farmers.
# Nutrient numbers for manures live on /guides/what-organic-manures-supply-fym-compost-vermicompost (cited there); link, do not repeat.
# Crop pages give the stage-wise logic and the Immunity Special for the crop, never a dose: doses come from the team on WhatsApp.
_WAO = '<a href="https://wa.me/919978791167">WhatsApp +91 99787 91167</a>'
_TO = lambda rows, head: ('<div class="tablewrap"><table class="packs"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
                          + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

TOPIC_ORG = [
 dict(slug="organic-fertilizer", date="2026-12-26", topic="organic-fertilizer",
      prods=["immunity-granules", "immunity-gold"],
      title="Organic Fertilizer: Types, Uses and How to Apply on Crops",
      h1="Organic fertilizer: the main types, what each supplies, and how to use it on your crop",
      desc="Organic fertilizers explained for farmers: FYM, compost, vermicompost, oil cakes, PROM and FCO organic manures, liquid organic fertilizers, how much nutrient they really carry, and how to build a programme with them.",
      answer="An organic fertilizer is a fertilizer made from plant or animal matter, such as farmyard manure, compost, vermicompost, oil cakes or fermented organic manure. It carries smaller amounts of nitrogen, phosphorus and potash than chemical fertilizer and releases them slowly, but it also feeds soil life, builds organic carbon and improves the soil's structure and water holding. Most farms do best with organic fertilizer as the base and a smaller, targeted dose of other nutrients on top.",
      sections=[
       ("What counts as an organic fertilizer", [
         ("html", _TO([
           ["Farmyard manure (FYM)", "Cow and buffalo dung with bedding, rotted in a heap or pit", "The base manure of Indian farms; low in nutrients, rich in organic matter"],
           ["Compost", "Crop residues, weeds and dung decomposed together", "Feeds soil life and builds organic carbon. See <a href=\"/guides/how-to-start-composting\">how to start composting</a>"],
           ["Vermicompost", "Organic waste digested by earthworms", "Fine, even and easy to apply. See <a href=\"/guides/vermicompost\">vermicompost guide</a>"],
           ["Oil cakes", "Neem, castor, groundnut, mustard and other cakes left after oil extraction", "More nitrogen than manure; neem cake is also used against some soil pests"],
           ["Poultry and goat manure", "Droppings with litter", "Richer in nutrients than FYM; must be well rotted"],
           ["Fermented organic manure (FOM) and liquid FOM", "Organic matter fermented in biogas plants or tanks", "Listed in the Fertiliser (Control) Order with its own standard"],
           ["PROM", "Rock phosphate composted with organic matter", "A phosphorus source for organic programmes. See <a href=\"/guides/prom-phosphate-rich-organic-manure\">PROM explained</a>"],
           ["Green manure", "Crops such as dhaincha or sunn hemp ploughed in", "Adds organic matter and, for legumes, nitrogen"],
           ["Crop-specific organic formulas", "Blended organic products made for one crop", "For example the <a href=\"/products\">Immunity Specials</a>"]],
           ["Type", "What it is", "Why farmers use it"]) +
          '<p class="note">For business buyers, the FCO organic fertilizer types and their specifications are on our business site: <a href="https://b2b.gujaratbio.com/organic-fertilizer-manufacturer-india">organic fertilizer manufacturer in India</a>.</p>')]),
       ("How much nutrient is really in organic fertilizer", [
         ("html", "<p>Less than most people think, and it varies a lot. Farmyard manure carries well under 1% nitrogen, vermicompost around 1 to 2%, and poultry manure and oil cakes a few percent. Only part of that becomes available to the first crop; the rest is released over later seasons. The published values, with their sources and limits, are in <a href=\"/guides/what-organic-manures-supply-fym-compost-vermicompost\">what FYM, compost, vermicompost and poultry manure actually supply</a>.</p>"
                  "<p>That is not a weakness. The real value of organic fertilizer is what it does to the soil: it feeds soil microbes, raises organic carbon, loosens hard soil, helps the soil hold water and nutrients, and unlocks nutrients already there. See <a href=\"/guides/soil-organic-carbon-why-low-how-to-raise\">why soil organic carbon is low and how to raise it</a>.</p>")]),
       ("Organic fertilizer vs chemical fertilizer", [
         ("html", _TO([
           ["Nutrient content", "Low, mixed, slow release", "High, one or a few nutrients, fast"],
           ["Effect on soil", "Builds organic matter and soil life", "None on organic matter; heavy, unbalanced use can harm soil life"],
           ["Speed", "Slow; builds over seasons", "Fast; within days"],
           ["Risk of loss", "Lower", "Higher: urea and DAP losses to air, water and locking"],
           ["Best use", "The base of the programme", "Targeted top-up where a soil test shows a need"]],
           ["", "Organic fertilizer", "Chemical fertilizer"]) +
          "<p>It is not a choice of one or the other for most farms. The path most farmers take is to build the soil with organic fertilizer and cut chemical fertilizer step by step. See <a href=\"/guides/reduce-chemical-fertilizer-without-yield-loss\">how to reduce chemical fertilizer without reducing yield</a> and <a href=\"/guides/organic-alternative-to-dap\">the organic alternative to DAP</a>.</p>")]),
       ("How to apply organic fertilizer", [
         "<strong>Use it well rotted:</strong> fresh dung and raw poultry manure heat up, burn roots and bring weeds and pests.",
         "<strong>Basal application:</strong> spread and mix into the soil before sowing or planting, or place in the furrow or planting pit.",
         "<strong>Fruit trees:</strong> in a ring at the edge of the canopy, where the feeder roots are, after harvest or before the rains, then irrigate.",
         "<strong>With biofertilizers:</strong> mix biofertilizers into compost or FYM and keep it moist in shade overnight before applying. See <a href=\"/guides/biofertilizers\">biofertilizer guide</a>.",
         "<strong>Liquid organic fertilizers:</strong> through drip or as a drench, filtered so they do not block the emitters. See <a href=\"/guides/fertigation\">fertigation guide</a>.",
         "<strong>Every season:</strong> organic matter is used up by soil life, so it has to be added again each year."]),
       ("Organic fertilizer for organic farming", [
         ("html", "<p>Organic fertilizer is also used on farms that are not organic. If you want to sell as certified organic, every input must be allowed under India's organic standard. Check <a href=\"/guides/npop-allowed-restricted-prohibited-inputs\">the NPOP list of permitted, restricted and prohibited inputs</a> and <a href=\"/guides/converting-to-organic-farming-transition-years\">the conversion years</a>.</p>")]),
       ("Organic fertilizers from Gujarat Bio Organics", [
         ("html", f"<p>The <a href=\"/products\">Immunity range</a> includes organic fertilizers made for one crop each, the general <a href=\"/products/immunity-gold\">Immunity Gold</a>, and soil-applied <a href=\"/products/immunity-granules\">Immunity Granules</a>. Farmer experiences with them are on our <a href=\"/farmer-stories\">farmer stories</a> page, in the farmers' own words. Send your crop, area and soil test on {_WAO} and our team will suggest a programme.</p>")]),
      ],
      faq=[("What is organic fertilizer?", "A fertilizer made from plant or animal matter, such as FYM, compost, vermicompost, oil cakes or fermented organic manure. It feeds the soil as well as the crop."),
           ("What are the types of organic fertilizer?", "FYM, compost, vermicompost, oil cakes, poultry and goat manure, fermented organic manure and liquid FOM, PROM, green manure, and crop-specific organic formulas."),
           ("Is organic fertilizer better than chemical fertilizer?", "They do different jobs. Organic fertilizer builds the soil and releases nutrients slowly; chemical fertilizer supplies a lot of one nutrient fast. Most farms do best with organic as the base and targeted chemical top-ups."),
           ("How much NPK does organic fertilizer have?", "Usually a few percent at most, and it varies by source. FYM has well under 1% nitrogen. See our guide to what organic manures supply."),
           ("When should organic fertilizer be applied?", "Before sowing or planting, mixed into the soil or placed in the furrow or pit. For fruit trees, after harvest or before the rains, at the edge of the canopy."),
           ("Can organic fertilizer be used with biofertilizer?", "Yes. Mixing biofertilizers into compost or FYM before applying is one of the best ways to use them."),
           ("What is liquid organic fertilizer?", "An organic fertilizer in liquid form, such as liquid fermented organic manure or plant-based liquids, used through drip or as a drench.")]),

 dict(slug="vermicompost", date="2026-12-26", topic="organic-fertilizer",
      prods=["immunity-granules", "immunity-consortia"],
      title="Vermicompost: How to Make It, Uses and How to Apply on Crops",
      h1="Vermicompost: how to make it on the farm, how to use it, and how to judge quality",
      desc="Vermicompost step by step: which earthworms, bed size, what to feed, moisture and shade, when it is ready, how to harvest and store it, how to apply it to crops, and how to check bought vermicompost.",
      answer="Vermicompost is organic waste that earthworms have eaten and turned into fine, dark, crumbly manure. To make it, build a shaded bed of partly decomposed dung and crop waste, add composting earthworms such as Eisenia fetida or Eudrilus eugeniae, keep it as damp as a squeezed sponge, and harvest in about two to three months. It is applied to the soil before sowing, in the planting pit, or around fruit trees, and works best with biofertilizers.",
      sections=[
       ("Why vermicompost is valued", [
         ("html", "<p>Earthworms grind and digest organic matter, and the microbes in their gut break it down further. What comes out is even, fine and stable, with a pleasant earthy smell, and rich in microbial life. It is easier to handle and spread than FYM and breaks down evenly in the soil.</p>"
                  "<p>Like all organic manures, it carries a modest amount of nutrients: published values put its nitrogen at around 1 to 2%. Its main value is organic matter and soil life. See <a href=\"/guides/what-organic-manures-supply-fym-compost-vermicompost\">what organic manures supply</a>.</p>")]),
       ("Which earthworms to use", [
         "<strong>Eisenia fetida (red wiggler):</strong> the most common composting worm; breeds fast.",
         "<strong>Eudrilus eugeniae (African night crawler):</strong> large, fast, suits warm humid conditions.",
         "<strong>Perionyx excavatus:</strong> an Indian species used in many parts of the country.",
         "Field earthworms that burrow deep are not composting worms. Buy composting worms from a known vermicompost unit, KVK or agricultural university."]),
       ("How to make vermicompost, step by step", [
         ("html", "<ol><li><strong>Place:</strong> a shaded, raised spot with drainage, away from ants and waterlogging. A shed, a thatched roof or the shade of trees will do.</li>"
                  "<li><strong>Bed:</strong> a ground bed, a brick tank or a ready-made vermi-bed. A width of about one metre lets you reach the middle; length as needed; depth about 45 to 60 cm.</li>"
                  "<li><strong>Base layer:</strong> a few centimetres of coarse material such as sugarcane trash, coconut husk or straw for drainage and air.</li>"
                  "<li><strong>Feed:</strong> cow dung and chopped crop waste, leaves or vegetable waste. Let fresh dung and green waste partly decompose for two to three weeks first, so the heat does not kill the worms.</li>"
                  "<li><strong>Worms:</strong> release them on the surface; they move down by themselves.</li>"
                  "<li><strong>Cover:</strong> gunny bags or dry straw to keep the bed dark and moist.</li>"
                  "<li><strong>Water:</strong> keep the bed as damp as a wrung-out sponge, never dripping. Sprinkle water as needed; check daily in summer.</li>"
                  "<li><strong>Wait:</strong> in about 45 to 90 days, depending on season and material, the top turns into dark, granular vermicompost.</li></ol>")]),
       ("How to tell it is ready, and how to harvest", [
         "The material is dark brown to black, crumbly and even, with an earthy smell. You cannot see the original waste.",
         "Stop watering a few days before harvest. The worms move down to the moist layer.",
         "Remove the top layer, make small heaps in light, and the worms move to the bottom of each heap. Collect the vermicompost from the top.",
         "Sieve it to remove worms, cocoons and undigested pieces, and put those back in the next bed.",
         "Store in a shaded place in bags, slightly moist. Do not let it dry to dust or sit in the sun."]),
       ("Common problems", [
         ("html", _TO([
           ["Worms dying or leaving", "Too hot, too wet or too dry; fresh dung heating up", "Shade, correct moisture, partly decomposed feed only"],
           ["Bad smell", "Too wet, not enough air, too much green waste", "Add dry material, loosen the bed, improve drainage"],
           ["Ants", "Bed too dry", "Keep moist; put the bed legs in water"],
           ["Slow process", "Cold weather, low worm numbers, coarse feed", "Chop the feed, add more worms, cover in winter"],
           ["Birds, rats, frogs", "Open beds", "Cover with mesh or gunny"]],
           ["Problem", "Usual cause", "What to do"]))]),
       ("How to apply vermicompost to crops", [
         "<strong>Field crops and vegetables:</strong> spread and mix into the soil before sowing or transplanting, or place in the furrow.",
         "<strong>Nursery:</strong> mix into the nursery soil, pro-tray media or poly bags.",
         "<strong>Fruit trees:</strong> in the planting pit for new trees; for bearing trees, in a ring at the edge of the canopy after harvest or before the rains, then irrigate.",
         "<strong>With biofertilizers:</strong> mix <a href=\"/guides/biofertilizers\">biofertilizers</a> into vermicompost and keep it moist in shade overnight before applying.",
         "Every season, because soil life uses organic matter up."]),
       ("Buying vermicompost: what to check", [
         "Dark, fine and crumbly, with no bad smell and no visible raw dung or waste.",
         "Not dusty dry and not wet and sticky.",
         "Free from soil, stones, plastic and glass, which some sellers mix in to add weight.",
         "Bagged vermicompost sold as a fertilizer in India must meet the standard set in the Fertiliser (Control) Order. Ask for a test report for large lots.",
         f"For bulk organic fertilizers for dealers and brands, see <a href=\"https://b2b.gujaratbio.com/organic-fertilizer-manufacturer-india\">organic fertilizer manufacturer in India</a>. Farmers can ask us on {_WAO}."]),
      ],
      faq=[("What is vermicompost?", "Organic waste eaten and digested by composting earthworms, turned into fine, dark, crumbly manure rich in organic matter and microbial life."),
           ("Which earthworm is best for vermicompost?", "Composting species such as Eisenia fetida, Eudrilus eugeniae and Perionyx excavatus. Deep-burrowing field earthworms are not suitable."),
           ("How long does vermicompost take?", "Usually about 45 to 90 days, depending on the season, the feed and the number of worms."),
           ("How much moisture does a vermicompost bed need?", "Enough to feel like a squeezed sponge: damp, not dripping. Check daily in summer."),
           ("Is vermicompost better than FYM?", "It is finer, more even and easier to apply, and often a little richer in nitrogen. Both mainly build organic matter and soil life."),
           ("When should vermicompost be applied?", "Before sowing or transplanting, in nursery media, in the planting pit for trees, and around bearing trees after harvest or before the rains."),
           ("Can vermicompost be mixed with biofertilizers?", "Yes, and it is one of the best carriers for them. Keep the mix moist in shade overnight before applying.")]),

 dict(slug="prom-phosphate-rich-organic-manure", date="2026-12-26", topic="organic-fertilizer",
      prods=["immunity-psb", "immunity-granules"],
      title="PROM Fertilizer: Phosphate Rich Organic Manure Explained",
      h1="PROM (phosphate rich organic manure): what it is, how it is made and how to use it",
      desc="PROM is rock phosphate composted with organic matter so crops can use its phosphorus. What it is, how it differs from DAP and SSP, which soils it suits, how to apply it, and how to make it on the farm.",
      answer="PROM, phosphate rich organic manure, is made by composting finely ground rock phosphate with organic matter such as dung, crop residues or pressmud. The acids formed during composting release part of the rock phosphate's phosphorus, so the crop can use it slowly. It is a phosphorus source for organic and low-chemical programmes, works best on neutral to acid soils with good moisture, and is listed with its own standard in the Fertiliser (Control) Order.",
      sections=[
       ("Why PROM exists", [
         ("html", "<p>India imports most of its phosphate fertilizer and the raw material to make it, and DAP is often short. Rock phosphate, the mineral that DAP is made from, is mined in India too, but on its own it dissolves very slowly, especially in alkaline soils. Composting it with organic matter changes that. During composting, microbes produce organic acids that attack the rock phosphate and release part of its phosphorus in forms plants can use. The result is a manure that supplies phosphorus slowly and also adds organic matter.</p>"
                  "<p>For the bigger picture, see <a href=\"/guides/dap-shortage-what-to-use-instead\">what to use instead of DAP</a> and <a href=\"/guides/free-locked-phosphorus-in-soil\">how to free the phosphorus already locked in your soil</a>.</p>")]),
       ("PROM vs DAP vs SSP", [
         ("html", _TO([
           ["What it is", "Rock phosphate composted with organic matter", "Factory-made ammonium phosphate", "Rock phosphate treated with sulphuric acid"],
           ["Phosphorus release", "Slow, over the season and beyond", "Fast, but much of it locks up in soil", "Fast"],
           ["Other nutrients", "Organic matter, small amounts of others", "Nitrogen", "Sulphur and calcium"],
           ["Allowed in organic farming", "Yes, as a manure from permitted materials", "No", "No"],
           ["Best on", "Neutral to acid soils with moisture", "All soils", "All soils; sulphur-hungry crops such as oilseeds"]],
           ["", "PROM", "DAP", "SSP"]))]),
       ("Which soils and crops suit PROM", [
         "Neutral and acid soils, where rock phosphate dissolves best.",
         "Long-duration crops such as sugarcane, fruit trees and plantation crops, which can use a slow supply.",
         "Pulses and oilseeds, as part of a programme with Rhizobium and PSB.",
         "Organic farms that need a permitted phosphorus source.",
         "On strongly alkaline and calcareous soils, PROM releases less. Combine it with organic matter and <a href=\"/guides/psb-kmb-zsb-biofertilizers\">phosphate solubilising bacteria</a>, and see <a href=\"/guides/high-ph-soil-alkaline-calcareous\">high pH soil</a>."]),
       ("How to apply PROM", [
         "As a basal application before sowing or planting, mixed into the soil or placed in the furrow, because phosphorus moves very little in soil and must be near the roots.",
         "In the planting pit for fruit trees, and in a ring under the canopy for bearing trees.",
         "Together with PSB, mixed in and kept moist overnight, to release more phosphorus.",
         "Follow the label dose and your soil test. PROM is slow, so plan it a season ahead rather than to rescue a standing crop."]),
       ("Making PROM on the farm", [
         ("html", "<p>Farmers and cooperatives make PROM by mixing finely ground rock phosphate into a compost heap of dung, crop residues or pressmud as the heap is built, keeping it moist and turning it as for ordinary compost. The compost process takes a few months. Ask your KVK or agricultural university for the local method and the ratio they recommend for your material. Bagged PROM sold as a fertilizer must meet the FCO standard for it.</p>"
                  f"<p>Basics of making compost: <a href=\"/guides/how-to-start-composting\">how to start composting</a>. For a phosphorus plan for your crop, send your soil test on {_WAO}. More on all organic types in our <a href=\"/guides/organic-fertilizer\">organic fertilizer guide</a>.</p>")]),
      ],
      faq=[("What is PROM fertilizer?", "Phosphate rich organic manure: finely ground rock phosphate composted with organic matter so that part of its phosphorus becomes available to crops slowly."),
           ("Is PROM a substitute for DAP?", "Partly. It supplies phosphorus slowly and adds organic matter, but it releases less, more slowly, than DAP. It works best as part of a programme with PSB and good organic matter."),
           ("Can PROM be used in alkaline soil?", "It releases less phosphorus in alkaline and calcareous soils. Use it with organic matter and PSB there, and do not rely on it alone."),
           ("Is PROM allowed in organic farming?", "PROM made from permitted materials is used on organic farms as a phosphorus source. Check your certifier's rules."),
           ("When should PROM be applied?", "As a basal application before sowing or planting, close to the root zone, because phosphorus hardly moves in soil."),
           ("Is PROM covered by the FCO?", "Yes. Phosphate rich organic manure is listed in the Fertiliser (Control) Order with its own standard.")]),
]

TOPIC_CROP = [
 dict(slug="fertilizer-for-coconut-tree", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-coconut-special", "immunity-granules"],
      title="Fertilizer for Coconut Tree: What, When and How to Apply",
      h1="Fertilizer for coconut trees: what a palm needs, when to apply, and how to stop button shedding",
      desc="What fertilizer a coconut palm needs: why potash matters most, organic manure, magnesium and boron, how to apply in the basin, the best months, and the link between nutrition and button shedding.",
      answer="A bearing coconut palm needs potash most of all, then nitrogen, with less phosphorus, plus organic manure every year and magnesium and boron where the soil is short. Apply in a circular basin 1.5 to 2 metres from the trunk, where the feeder roots are, in two splits: at the start of the monsoon and after it, with irrigation in dry areas. Poor nutrition is one of the main reasons for button shedding and small nuts.",
      sections=[
       ("What a coconut palm needs, and why", [
         ("html", _TO([
           ["Potash (K)", "The largest need of a bearing palm: nut number, nut size, copra and tolerance to drought and disease", "Yellowing and drying of older leaves from the tips, small nuts, button shedding"],
           ["Nitrogen (N)", "Leaf growth and new spathes", "Pale, short leaves; fewer bunches"],
           ["Phosphorus (P)", "Roots and early growth", "Slow growth in young palms"],
           ["Magnesium (Mg)", "Green leaves; often short in sandy and laterite soils", "Older leaves yellow, with the centre of the leaflet still green"],
           ["Boron (B)", "Healthy spear leaves and nut set", "Crinkled, bunched or hooked new leaves; nut fall"],
           ["Organic manure", "Soil life, water holding and steady supply", "Hard, dry basin soil, weak roots"]],
           ["Nutrient", "What it does in coconut", "Signs of shortage"]) +
          '<p class="note">More on the leaf signs: <a href="/micronutrients/magnesium/magnesium-deficiency-symptoms-in-crops">magnesium deficiency</a>, <a href="/micronutrients/boron/boron-deficiency-symptoms-in-crops">boron deficiency</a>.</p>')]),
       ("When to apply", [
         "<strong>Rainfed palms:</strong> in two splits, the first with the onset of the monsoon and the second after the main rains, when the soil is still moist.",
         "<strong>Irrigated palms:</strong> in two or more splits through the year, with irrigation, avoiding the hottest weeks.",
         "<strong>Organic manure:</strong> once a year, with the first split, so it has time to work through the season.",
         "<strong>Young palms:</strong> start in the first year at a small rate and raise it year by year until full bearing, as your local recommendation says.",
         "Your state agricultural university and ICAR-CPCRI publish a per-palm recommendation for your region; use it with a soil test."]),
       ("How to apply fertilizer to a coconut palm", [
         ("html", "<ol><li>Open a circular basin around the palm at a radius of about 1.5 to 2 metres from the trunk, where most active feeder roots are.</li>"
                  "<li>Spread the organic manure first, then the fertilizers, evenly in the basin.</li>"
                  "<li>Cover lightly with soil, or mulch with husks or coconut leaves.</li>"
                  "<li>Irrigate, or apply when the soil is moist after rain.</li>"
                  "<li>Do not dump fertilizer against the trunk; the roots there are mainly anchor roots.</li></ol>"
                  "<p>Burying husks in trenches between rows keeps moisture in sandy soils for years. A green manure or cover crop in the basin also helps.</p>")]),
       ("Button shedding and small nuts: start with nutrition and water", [
         "Low potash and boron are common causes of button and immature nut fall.",
         "Drought in the months before flowering and during nut development causes heavy shedding.",
         "Poor pollination in very hot or very wet weather, and pests such as the coconut mite and bugs, add to it.",
         "Waterlogging and salty soil weaken roots.",
         "Our coconut page covers the whole picture: <a href=\"/crops/coconut\">coconut farming: care, button shedding and nut yield</a>."]),
       ("The coconut programme from Gujarat Bio Organics", [
         ("html", f"<p><a href=\"/products/immunity-coconut-special\">Immunity Coconut Special</a> is our organic formula made for coconut, used in the basin with water and as part of a yearly programme, with <a href=\"/products/immunity-granules\">Immunity Granules</a> in the basin where the soil is hard. Results differ from garden to garden. Send the age of your palms, their number and your irrigation on {_WAO} for a schedule. For dealers and plantations: <a href=\"https://b2b.gujaratbio.com/crops/coconut\">coconut fertilizer and biostimulant programme</a>. More crops in our <a href=\"/guides/crop-specific-fertilizers\">crop-specific fertilizer guide</a>.</p>")]),
      ],
      faq=[("Which fertilizer is best for coconut trees?", "One that gives enough potash, with nitrogen, some phosphorus, magnesium and boron where the soil is short, on top of organic manure every year. Follow your local recommendation and a soil test."),
           ("When should coconut trees be fertilized?", "In two splits: at the start of the monsoon and after the main rains for rainfed palms; in two or more splits with irrigation for irrigated palms."),
           ("Where should fertilizer be applied to a coconut tree?", "In a circular basin about 1.5 to 2 metres from the trunk, covered lightly and irrigated."),
           ("Why are my coconut buttons falling?", "Common causes are low potash and boron, drought before and during nut development, poor pollination, pests such as the coconut mite, and weak roots in waterlogged or salty soil."),
           ("Is common salt good for coconut trees?", "Coconut tolerates some salt and old practice used it on some soils, but salt is not a fertilizer and can harm soil and young palms. Use potash and organic manure instead."),
           ("How much organic manure does a coconut palm need?", "A good basketful or more of well-rotted manure or compost every year in the basin is common practice; follow your local recommendation.")]),

 dict(slug="fertilizer-for-mango-tree", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-mango-special", "immunity-granules"],
      title="Fertilizer for Mango Tree: What, When and How by Tree Age",
      h1="Fertilizer for mango trees: what to give, when to give it, and how it changes with tree age",
      desc="Mango tree nutrition through the year: the main feed after harvest, why heavy nitrogen before flowering backfires, potash and calcium for fruit, zinc and boron, how to apply under the canopy, and young vs bearing trees.",
      answer="A bearing mango tree gets its main feed soon after harvest, with organic manure, so it can grow a healthy new flush that matures before winter. Nitrogen is kept away from the months before flowering, because it pushes leaves instead of flowers. Potash and calcium support fruit growth and quality, and zinc and boron support flowering and fruit set. Fertilizer goes in a ring at the edge of the canopy, not against the trunk.",
      sections=[
       ("The mango year and what the tree needs at each stage", [
         ("html", _TO([
           ["After harvest (June to August in most of India)", "New flush, roots, recovery", "Main feed: organic manure with N, P and K; pruning of dead and crowded wood"],
           ["Flush maturing (September to November)", "Shoots must harden", "No heavy nitrogen; steady soil moisture, then a dry spell before flowering"],
           ["Flowering (December to February)", "Flower panicles, pollination", "Boron and zinc as needed; protect against hoppers and powdery mildew"],
           ["Fruit set and growth (February to May)", "Cell division, fruit size", "Potash, calcium, water at regular intervals"],
           ["Before harvest", "Fruit quality", "Avoid excess nitrogen; steady water"]],
           ["Stage", "What the tree is doing", "Nutrition focus"]) +
          '<p class="note">Months shift by region and variety. Kesar in Saurashtra flowers earlier than Alphonso in Konkan. Flowering care in detail: <a href="/guides/mango-flowering-care">mango flowering spray schedule and care</a>.</p>')]),
       ("Why heavy nitrogen before flowering backfires", [
         ("html", "<p>Mango flowers on mature shoots after a cool, dry spell. Urea or other heavy nitrogen in the months before flowering pushes a fresh flush of leaves, which does not have time to mature, and the tree flowers less or unevenly. That is one reason for <a href=\"/guides/mango-uneven-flowering\">uneven flowering</a> and for <a href=\"/crop-problems/mango-alternate-bearing\">alternate bearing</a>. Give the main nitrogen soon after harvest instead.</p>")]),
       ("Young trees and bearing trees", [
         "<strong>First years:</strong> small doses several times a year to build the frame, with organic manure in the basin. Raise the amount year by year as the canopy grows.",
         "<strong>From about the fifth year:</strong> move to the bearing-tree pattern, with the main feed after harvest.",
         "<strong>Old trees:</strong> often low in organic matter and micronutrients after decades; rebuild the soil under the canopy first.",
         "<strong>High-density orchards:</strong> need more frequent, smaller feeds, often through drip. See <a href=\"/guides/high-density-kesar-mango\">high-density Kesar mango</a> and <a href=\"/guides/fertigation\">fertigation</a>.",
         "Your state agricultural university publishes per-tree recommendations by age for your region; use them with a soil and leaf test."]),
       ("How to apply fertilizer to a mango tree", [
         ("html", "<ol><li>Make a ring trench or basin at the edge of the canopy, the drip line, where most feeder roots are. On young trees this is close to the trunk; on big trees it can be several metres out.</li>"
                  "<li>Put organic manure or compost in first, then fertilizers, and mix with soil.</li>"
                  "<li>Cover and irrigate, or apply when the soil is moist after the first rains.</li>"
                  "<li>Mulch the basin with dry leaves or straw to keep moisture in.</li></ol>")]),
       ("Zinc, boron and calcium in mango", [
         "Zinc shortage gives small, narrow, bunched leaves and poor flowering; common on alkaline soils.",
         "Boron supports pollen and fruit set; shortage shows as poor set and malformed or cracked fruit. The dose window is narrow. See <a href=\"/micronutrients/boron/boron-flowering-fruit-set\">boron for flowering and fruit set</a>.",
         "Calcium supports firm fruit and keeps internal disorders such as spongy tissue down.",
         "For fruit that falls early: <a href=\"/crop-problems/mango-fruit-drop\">mango fruit drop</a>."]),
       ("The mango programme from Gujarat Bio Organics", [
         ("html", f"<p><a href=\"/products/immunity-mango-special\">Immunity Mango Special</a> is our organic formula made for mango, used with water in the basin and as part of a stage-wise programme, with <a href=\"/products/immunity-granules\">Immunity Granules</a> in the basin where the soil is hard. Results differ from orchard to orchard. Send the age and number of your trees, the variety and your irrigation on {_WAO} for a schedule. More on mango: <a href=\"/crops/mango\">mango care calendar</a>, <a href=\"/guides/mango-farming-in-india\">mango farming in India</a>. For dealers and orchard companies: <a href=\"https://b2b.gujaratbio.com/crops/mango\">mango fertilizer and biostimulant programme</a>. More crops in our <a href=\"/guides/crop-specific-fertilizers\">crop-specific fertilizer guide</a>.</p>")]),
      ],
      faq=[("When should fertilizer be given to mango trees?", "The main feed soon after harvest, with organic manure, so the new flush matures before winter. Avoid heavy nitrogen in the months before flowering."),
           ("Which fertilizer is best for mango flowering?", "Flowering depends first on a mature shoot and a cool, dry spell. Nutrition supports it: no heavy nitrogen before flowering, and boron and zinc where the tree is short."),
           ("Where should fertilizer be put for a mango tree?", "In a ring at the edge of the canopy, where the feeder roots are, mixed with soil and irrigated. Not against the trunk."),
           ("Can urea be given to mango before flowering?", "It is best avoided. Heavy nitrogen then pushes new leaves instead of flowers."),
           ("How much fertilizer does a young mango tree need?", "Small amounts several times a year, rising with tree age. Use your state agricultural university's per-age recommendation and ask our team for the Immunity schedule."),
           ("Why is my mango tree not flowering?", "Common reasons are a flush that did not mature, a warm and wet winter, heavy nitrogen before flowering, alternate bearing and very old, crowded trees.")]),

 dict(slug="fertilizer-for-banana", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-banana-special", "immunity-granules"],
      title="Fertilizer for Banana: Stage-Wise Schedule and How to Apply",
      h1="Fertilizer for banana: what the plant needs at each stage, and how to apply it",
      desc="Banana is one of the hungriest crops, above all for potash. What it needs from planting to bunch filling, why splits matter, drip vs soil application, organic manure, micronutrients, and common mistakes.",
      answer="Banana is one of the hungriest crops, and it needs potash most of all, then nitrogen, with less phosphorus. Feed it in many small splits from about a month after planting until the bunch shoots, because the plant takes up most of its nutrients in the vegetative months. Give organic manure at planting, keep potash going through bunch development, and use drip where you can. Calcium, magnesium, zinc and boron matter too.",
      sections=[
       ("Why banana needs so much", [
         ("html", "<p>A banana plant builds a large pseudostem, broad leaves and a heavy bunch in about a year. All of it comes from the soil in that time. Potash is the biggest need: it moves sugars into the fruit, fills the fingers and helps the plant handle wind and drought. Nitrogen builds the leaves that feed the bunch. Phosphorus supports roots early.</p>"
                  "<p>Most nutrients are taken up before the bunch appears. A plant that was underfed in its vegetative months cannot make up for it later, which is why many farmers see small bunches even after heavy feeding at the end. See <a href=\"/articles/understanding-the-factors-affecting-banana-yield-nutrition-gaps-and\">low banana yield: nutrition gaps and other causes</a>.</p>")]),
       ("Stage-wise nutrition", [
         ("html", _TO([
           ["Planting", "Roots establish", "Organic manure in the pit or furrow; phosphorus near the roots; biofertilizers mixed into the manure"],
           ["1 to 4 months", "Leaf and pseudostem growth", "Nitrogen and potash in frequent splits; steady water"],
           ["4 to 6 months (floral initiation inside)", "The plant decides bunch size", "Potash and nitrogen; magnesium and micronutrients; no stress"],
           ["Shooting (flowering)", "Bunch emerges", "Potash continues; boron for finger set"],
           ["Bunch filling", "Fingers fill", "Potash for finger size and quality; water without gaps"]],
           ["Stage", "What the plant is doing", "Nutrition focus"]) +
          '<p class="note">Durations change with variety (Grand Naine, Robusta, local types), season and region. Use your state agricultural university\'s schedule for the amounts, with a soil test.</p>')]),
       ("Drip or soil application", [
         "<strong>Drip (fertigation):</strong> the best way for banana. Small weekly doses reach the roots with the water and losses are low. See <a href=\"/guides/fertigation\">fertigation guide</a>.",
         "<strong>Soil application:</strong> in a ring around the plant, 30 to 45 cm from the pseudostem, covered and irrigated, in monthly or more frequent splits.",
         "<strong>Organic manure:</strong> at planting in the pit or furrow, and again around the plant in later months.",
         "<strong>Biofertilizers:</strong> Azospirillum, PSB, KMB and mycorrhiza mixed into the manure at planting. See <a href=\"/guides/biofertilizers\">biofertilizer guide</a>."]),
       ("Micronutrients and common deficiencies", [
         "Magnesium: yellow bands near the leaf edge on older leaves; common with heavy potash. See <a href=\"/micronutrients/magnesium/potash-magnesium-calcium-balance\">potash, magnesium and calcium balance</a>.",
         "Zinc: narrow, small, pale new leaves.",
         "Boron: deformed leaves and poorly filled, curved fingers.",
         "Calcium: weak new leaves and poor fruit quality on light soils.",
         "Iron: pale new leaves on alkaline and calcareous soils."]),
       ("Common mistakes", [
         "Giving most of the fertilizer late, after the bunch has shown.",
         "Too few splits, so much of the urea and potash is lost.",
         "Heavy potash with no magnesium, causing magnesium shortage.",
         "Skipping organic manure, so the soil gets harder and holds less water every year.",
         "Water gaps in summer, which waste the fertilizer already given."]),
       ("The banana programme from Gujarat Bio Organics", [
         ("html", f"<p><a href=\"/products/immunity-banana-special\">Immunity Banana Special</a> is our organic formula made for banana, used with water or drip as part of a stage-wise programme, with <a href=\"/products/immunity-granules\">Immunity Granules</a> at planting. Results differ from farm to farm. Send your variety, planting month, area and irrigation on {_WAO} for a schedule. More on banana: <a href=\"/crops/banana\">banana farming guide</a>. For dealers and large growers: <a href=\"https://b2b.gujaratbio.com/crops/banana\">banana fertilizer and biostimulant programme</a>. More crops in our <a href=\"/guides/crop-specific-fertilizers\">crop-specific fertilizer guide</a>.</p>")]),
      ],
      faq=[("Which fertilizer is best for banana?", "A programme rich in potash, with nitrogen and some phosphorus, organic manure at planting, and magnesium, zinc and boron where needed, given in many splits."),
           ("When should fertilizer be given to banana?", "From about a month after planting, in frequent splits through the vegetative months, continuing potash through bunch filling."),
           ("Why are my banana bunches small?", "Common causes are underfeeding in the first five or six months, too little potash, water stress, poor soil and pests or diseases. Feeding late cannot make up for an early gap."),
           ("Is drip better for banana fertilizer?", "Yes. Fertigation gives small, frequent doses with the water and reduces losses."),
           ("How far from the plant should banana fertilizer go?", "In a ring about 30 to 45 cm from the pseudostem, covered and irrigated."),
           ("Does banana need magnesium?", "Yes, especially where heavy potash is used. Shortage shows as yellow bands on older leaves.")]),

 dict(slug="crop-specific-fertilizers", date="2026-12-26", topic="crop-nutrition",
      prods=["immunity-gold", "immunity-granules"],
      title="Crop-Specific Fertilizer: What It Is and How to Choose One",
      h1="Crop-specific fertilizer: what it is, how it differs from a general fertilizer, and how to choose",
      desc="Why one formula does not suit every crop, what a crop-specific fertilizer is, how it differs from customised fertilizers under the FCO, and the 20 Immunity Specials, each made for one crop or crop group.",
      answer="A crop-specific fertilizer is a formula made for the needs of one crop at its key stages, instead of one general product for every crop. Banana needs a lot of potash, pulses need little nitrogen but enough phosphorus and molybdenum, and mango must not get heavy nitrogen before flowering. A crop-specific programme puts the right balance at the right stage. It still sits on top of organic manure and a soil test.",
      sections=[
       ("Why one formula does not suit every crop", [
         ("html", '<div class="tablewrap"><table class="packs"><thead><tr><th>Crop</th><th>What sets it apart</th><th>Guide</th></tr></thead><tbody>'
                  '<tr><td>Banana</td><td>Very high potash need; most uptake before the bunch shows</td><td><a href="/guides/fertilizer-for-banana">Fertilizer for banana</a></td></tr>'
                  '<tr><td>Coconut</td><td>Potash first; magnesium and boron for nut set</td><td><a href="/guides/fertilizer-for-coconut-tree">Fertilizer for coconut tree</a></td></tr>'
                  '<tr><td>Mango</td><td>Main feed after harvest; no heavy nitrogen before flowering</td><td><a href="/guides/fertilizer-for-mango-tree">Fertilizer for mango tree</a></td></tr>'
                  '<tr><td>Potato</td><td>Short, fast crop; potash and phosphorus for tubers</td><td><a href="/knowledge/potato-fertilizer-schedule">Potato fertilizer schedule</a></td></tr>'
                  '<tr><td>Sugarcane</td><td>Long crop; tillering and grand growth stages</td><td><a href="/crops/sugarcane">Sugarcane guide</a></td></tr>'
                  '<tr><td>Pulses and groundnut</td><td>Little nitrogen; Rhizobium, phosphorus, sulphur, molybdenum</td><td><a href="/guides/rhizobium-biofertilizer">Rhizobium</a></td></tr>'
                  '<tr><td>Oilseeds</td><td>Sulphur for oil content</td><td><a href="/micronutrients/sulphur/sulphur-oilseeds-pulses">Sulphur for oilseeds</a></td></tr>'
                  '<tr><td>Chilli, tomato and vegetables</td><td>Calcium and boron for fruit; frequent small feeds</td><td><a href="/crops/vegetables">Vegetables guide</a></td></tr>'
                  "</tbody></table></div>"
                  "<p>Crops also remove very different amounts of each nutrient per tonne of produce. See <a href=\"/guides/how-much-do-crops-remove-nutrients-per-tonne\">how much nutrient a crop removes per tonne</a>.</p>")]),
       ("Crop-specific organic formulas vs customised fertilizers", [
         ("html", "<p>The words are used loosely, so it helps to separate two things. In India, <strong>customised fertilizers</strong> are chemical NPK and micronutrient blends made for a crop and region, a separate category in the Fertiliser (Control) Order made only by licensed manufacturers. <strong>Crop-specific organic formulas</strong>, such as the Immunity Specials, are organic products made for the stages and problems of one crop, used with the farm's own manure and, where needed, a smaller dose of chemical fertilizer.</p>")]),
       ("How to choose a crop-specific programme", [
         "Start with a soil test, so you know what your soil already has. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.",
         "Check that the product names your crop and tells you which stages it is for.",
         "Look at the whole season, not one spray: basal, vegetative, flowering and fruit or grain fill.",
         "Keep organic manure as the base; no formula replaces soil organic matter.",
         "Ask for farmer experiences on your own crop and in your own region, and read them as what that farmer saw, not as a promise.",
         "Compare cost per acre for the season, not price per bottle."]),
       ("The Immunity Specials: one formula for each crop", [
         ("html", "<p>Gujarat Bio Organics makes 20 Immunity Specials, organic formulas each made for one crop or crop group, from <a href=\"/products/immunity-mango-special\">Mango Special</a>, <a href=\"/products/immunity-banana-special\">Banana Special</a> and <a href=\"/products/immunity-coconut-special\">Coconut Special</a> to <a href=\"/products/immunity-sugarcane-special\">Sugarcane Special</a>, <a href=\"/products/immunity-potato-special\">Potato Special</a>, <a href=\"/products/immunity-cotton-special\">Cotton Special</a> and <a href=\"/products/immunity-apple-special\">Apple Special</a>. For any crop there is the general <a href=\"/products/immunity-gold\">Immunity Gold</a>, and <a href=\"/products/immunity-granules\">Immunity Granules</a> for the soil. See <a href=\"/products\">all Immunity products</a> and the <a href=\"/crops\">crop guides</a>.</p>"
                  f"<p>Send your crop, area, sowing or planting month and soil test on {_WAO} for a stage-wise schedule. For dealers and brands: <a href=\"https://b2b.gujaratbio.com/crop-specific-fertilizers\">crop-specific fertilizers in bulk</a>.</p>")]),
      ],
      faq=[("What is a crop-specific fertilizer?", "A formula made for the needs of one crop at its key stages, instead of one general product for every crop."),
           ("Is a crop-specific fertilizer better than a general one?", "It matches the crop's balance and timing better. It still works on top of organic manure and a soil test."),
           ("What is the difference between customised fertilizer and crop-specific fertilizer?", "Customised fertilizers are chemical NPK and micronutrient blends, a separate FCO category. Crop-specific organic formulas such as the Immunity Specials are organic products made for one crop."),
           ("Which crops have an Immunity Special?", "20 crops and crop groups, including mango, banana, coconut, sugarcane, potato, cotton, apple, citrus, pomegranate, onion, chilli, cumin, groundnut, paddy, maize, tea, pulses and vegetables."),
           ("Can I use a crop-specific fertilizer on another crop?", "Some formulas suit related crops, for example Mango Special on chikoo and guava. Ask our team before using a formula on a crop it was not made for.")]),
]
