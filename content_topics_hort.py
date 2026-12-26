# Topical authority, wave 1 (Dec 2026): soil granules, zyme granules, natural farming, horticulture and fertigation on www, for farmers.
# The b2b site covers granules and zyme for buyers (granular-biostimulants-manufacturer-india, zyme-granules-manufacturer, resources/what-are-zyme-granules).
# No doses and no promised results.
_WAH = '<a href="https://wa.me/919978791167">WhatsApp +91 99787 91167</a>'
_TH = lambda rows, head: ('<div class="tablewrap"><table class="packs"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
                          + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

TOPIC_HORT = [
 dict(slug="granular-fertilizer-and-soil-conditioner", date="2026-12-26", topic="granules",
      prods=["immunity-granules", "immunity-gold"],
      title="Soil Granules and Soil Conditioners: Types, Uses, How to Apply",
      h1="Soil granules and soil conditioners: what they do, the main types, and how to apply them",
      desc="What soil-applied granules and soil conditioners do: humic, seaweed and organic granules, gypsum, compost and more, granules vs powder vs liquid, when to apply at sowing, earthing up or in tree basins, and what to check.",
      answer="Soil granules are small pellets broadcast or placed in the soil, usually at sowing, planting or earthing up, that release their contents slowly into the root zone. Some carry nutrients; many carry humic acid, seaweed extract or organic matter to improve the soil and support roots. A soil conditioner is anything applied mainly to improve the soil itself: its structure, water holding, salt balance or life. Organic matter is the base; granules and conditioners work on top of it.",
      sections=[
       ("What soil granules and soil conditioners are for", [
         "Hard, compact soil that crusts and cracks, where roots cannot spread. See <a href=\"/guides/hard-compact-soil\">hard, compact soil</a>.",
         "Soil with little organic matter and weak soil life. See <a href=\"/guides/soil-microbial-activity\">soil microbial activity</a>.",
         "Poor root growth and weak early crop stand.",
         "Fields that need more fertilizer every year for the same yield. See <a href=\"/guides/why-yields-fall-on-old-land\">why yields fall on old land</a>.",
         "Sodic soil with high sodium, where gypsum is the main conditioner. See <a href=\"/guides/sodic-soil-gypsum-reclamation\">sodic soil and gypsum</a>.",
         "Sandy soil that holds little water."]),
       ("The main types", [
         ("html", _TH([
           ["Humic acid granules", "Humic substances on a carrier", "Root zone, soil structure, nutrient holding", "<a href=\"https://b2b.gujaratbio.com/humic-acid-granules-manufacturer-india\">Humic granules</a>"],
           ["Seaweed granules", "Seaweed extract on a carrier", "Roots and early growth", "<a href=\"/guides/seaweed-fertilizer\">Seaweed fertilizer</a>"],
           ["Zyme granules", "A shop name for granules with seaweed, humic or protein hydrolysate", "Broadcast with fertilizer", "<a href=\"/guides/zyme-granules\">Zyme granules explained</a>"],
           ["Organic granules", "Pelleted manure, compost or organic formulas", "Organic matter and soil life", "<a href=\"/guides/organic-fertilizer\">Organic fertilizer</a>"],
           ["Gypsum", "Calcium sulphate", "Sodic soil, calcium and sulphur", "<a href=\"/guides/sodic-soil-gypsum-reclamation\">Sodic soil and gypsum</a>"],
           ["Compost and vermicompost", "Decomposed organic matter", "The base conditioner for every soil", "<a href=\"/guides/vermicompost\">Vermicompost</a>"],
           ["Granular fertilizers", "NPK or single nutrients in granule form", "Nutrient supply; some are slow release", "<a href=\"https://b2b.gujaratbio.com/slow-release-fertilizer\">Slow-release granules</a>"]],
           ["Type", "What it carries", "Main use", "More"]))]),
       ("Granules, powder or liquid?", [
         ("html", _TH([
           ["How applied", "Broadcast, in the furrow, in the tree basin", "Mixed with soil or compost, or dissolved", "Drip, drench, spray"],
           ["Speed", "Slow, steady release", "Medium", "Fast"],
           ["Handling", "Easy to spread by hand or with fertilizer", "Dusty; can cake", "Easy through drip"],
           ["Best for", "Basal application, earthing up, orchards without drip", "Compost mixes", "Drip-irrigated crops, quick support at a stage"]],
           ["", "Granules", "Powder", "Liquid"]) +
          "<p>Many programmes use both: granules in the soil at the start, and liquids at key stages. For buyers choosing a form to sell, see <a href=\"https://b2b.gujaratbio.com/resources/liquid-vs-powder-vs-granule-biostimulants\">liquid vs powder vs granule biostimulants</a>.</p>")]),
       ("How to apply soil granules", [
         "<strong>At sowing or planting:</strong> broadcast with the basal fertilizer and mix into the top soil, or place in the furrow.",
         "<strong>At earthing up or top dressing:</strong> sugarcane, potato, maize, cotton and vegetables.",
         "<strong>Fruit trees:</strong> in a ring at the edge of the canopy, mixed with compost, then irrigated.",
         "<strong>Always irrigate after:</strong> granules need moisture to release into the root zone.",
         "Follow the label dose. More is not better, and a granule never replaces organic manure."]),
       ("What to check before you buy", [
         "What exactly the granule carries, and how much, printed on the bag.",
         "For biostimulant granules: an FCO Schedule VI listed grade. For fertilizer granules: the FCO grade.",
         "The carrier: some granules are mostly clay or sand with very little active content.",
         "Cost per acre at the label dose, not price per bag.",
         "Farmer experiences on your crop, read as what that farmer saw, not a promise."]),
       ("Immunity Granules", [
         ("html", f"<p><a href=\"/products/immunity-granules\">Immunity Granules</a> are our soil-applied granules that release slowly, made for hard, compacted soil, weak soil life and poor roots. Farmers use them at sowing, at planting, in the furrow or in tree basins, as the soil part of the Immunity programme with their crop's Special. Read how farmers used them without DAP in <a href=\"/guides/organic-alternative-to-dap\">the organic alternative to DAP</a>, in their own words. Send your crop and area on {_WAH}.</p>")]),
      ],
      faq=[("What are soil granules?", "Small pellets applied to the soil at sowing, planting or earthing up that release their contents slowly into the root zone. Many carry humic acid, seaweed or organic matter rather than nutrients."),
           ("What is a soil conditioner?", "Anything applied mainly to improve the soil itself: its structure, water holding, salt balance or life. Compost, gypsum and humic products are common examples."),
           ("Are granules better than liquid?", "They do different jobs. Granules release slowly in the soil; liquids act faster and suit drip and sprays. Many programmes use both."),
           ("When should soil granules be applied?", "At sowing or planting with basal fertilizer, at earthing up, or in the tree basin, always followed by irrigation."),
           ("Can granules replace organic manure?", "No. Organic manure is the base of soil health; granules and conditioners work on top of it."),
           ("Which soil conditioner is used for sodic soil?", "Gypsum is the main one, together with organic matter and good drainage.")]),

 dict(slug="zyme-granules", date="2026-12-26", topic="granules",
      prods=["immunity-granules", "immunity-gold"],
      title="Zyme Granules: What They Are, Uses, and What to Check",
      h1="Zyme granules: what they are, how farmers use them, and what to check on the bag",
      desc="Zyme granules explained for farmers: what is inside (usually seaweed, humic or protein hydrolysate on a carrier), how they are used with basal fertilizer and at earthing up, the 2025 biostimulant rules, and how to judge a bag.",
      answer="Zyme granules are soil-applied granules that carry a biostimulant, usually seaweed extract, humic acid or protein hydrolysate, on a granular carrier. Farmers broadcast them with basal fertilizer or at earthing up, then irrigate, to support roots and soil. 'Zyme' is a trade word used in shops, not a product category in the law, so what is inside differs from bag to bag. Since June 2025 a biostimulant sold in India must be a grade listed in FCO Schedule VI, so read the grade printed on the bag.",
      sections=[
       ("What is inside zyme granules", [
         ("html", "<p>The name suggests enzymes, but most zyme granules are not enzyme products. They are a carrier, often a clay mineral such as bentonite or a similar granule, coated or mixed with an active ingredient. The common actives are seaweed extract, humic acid, protein hydrolysate or amino acids, or a mix. Some brands add micronutrients. The amount of active ingredient can be large or very small.</p>"
                  "<p>That is why two bags called zyme granules can do very different things. The active ingredient and its percentage matter, not the name.</p>")]),
       ("How farmers use them", [
         "Broadcast with basal fertilizer at sowing or planting, and mixed into the topsoil.",
         "At earthing up or top dressing in sugarcane, potato, maize, cotton, groundnut and vegetables.",
         "In the beds of vegetables and in the basins of fruit trees and plantation crops.",
         "Always irrigate after applying, so the material moves into the root zone.",
         "Follow the label dose. Ask the seller what the dose per acre is for that grade, because concentration varies."]),
       ("The 2025 rules, in plain words", [
         ("html", "<p>Biostimulants in India come under Schedule VI of the Fertiliser (Control) Order. During the provisional period many products were sold without being listed. That period has ended: since June 2025, only the biostimulant grades written into Schedule VI can be made and sold. A bag of zyme granules sold as a biostimulant should therefore state a listed grade, such as a seaweed extract or humic acid grade, with its percentage.</p>"
                  "<p>For dealers and brands, the detail is on our business site: <a href=\"https://b2b.gujaratbio.com/resources/what-are-zyme-granules\">what zyme granules are, for distributors</a>, <a href=\"https://b2b.gujaratbio.com/fco-schedule-vi-biostimulants\">FCO Schedule VI biostimulants</a> and <a href=\"https://b2b.gujaratbio.com/resources/provisional-biostimulant-registration-ended-options\">what changed when provisional registration ended</a>.</p>")]),
       ("Zyme vs humic vs seaweed granules", [
         ("html", _TH([
           ["Zyme granules", "A shop name; contents vary", "Read the grade on the bag"],
           ["Humic acid granules", "Humic substances", "Soil structure and root zone; see <a href=\"/guides/humic-acid-and-root-zone-development\">humic acid and the root zone</a>"],
           ["Seaweed granules", "Seaweed extract", "Roots and early growth; see <a href=\"/guides/seaweed-fertilizer\">seaweed fertilizer</a>"],
           ["Organic granules", "Manure, compost or organic formulas", "Organic matter and soil life; see <a href=\"/guides/organic-fertilizer\">organic fertilizer</a>"]],
           ["Granule", "What it carries", "What to expect"]) +
          "<p>For the wider picture of soil-applied products, read <a href=\"/guides/granular-fertilizer-and-soil-conditioner\">soil granules and soil conditioners</a>. Buyers comparing the two most common actives can read <a href=\"https://b2b.gujaratbio.com/resources/humic-vs-seaweed-granules\">humic vs seaweed granules</a>.</p>")]),
       ("How to judge a bag of zyme granules", [
         "The active ingredient and its percentage are printed clearly, with an FCO Schedule VI grade.",
         "The manufacturer's name and address, batch number and dates are on the bag.",
         "The granules are even and not dusty; they break down in water over time.",
         "The price matches the content: very cheap granules are often mostly carrier.",
         "Compare cost per acre at the label dose, not price per bag.",
         "Be careful of claims of a fixed yield increase. A biostimulant supports the crop; results differ from field to field."]),
       ("Granules from Gujarat Bio Organics", [
         ("html", f"<p>For farmers, <a href=\"/products/immunity-granules\">Immunity Granules</a> are our soil-applied granules for hard soil, weak soil life and poor roots. For dealers and brands who want to sell granules under their own name, we make humic and seaweed granular grades: <a href=\"https://b2b.gujaratbio.com/zyme-granules-manufacturer\">zyme granules manufacturer</a> and <a href=\"https://b2b.gujaratbio.com/private-label-zyme-granules\">private label zyme granules</a>. Farmers can ask us on {_WAH}.</p>")]),
      ],
      faq=[("What are zyme granules?", "Soil-applied granules that carry a biostimulant, usually seaweed extract, humic acid or protein hydrolysate, on a granular carrier."),
           ("What is the use of zyme granules?", "They are broadcast with basal fertilizer or at earthing up and irrigated in, to support root growth and soil condition."),
           ("Are zyme granules a fertilizer?", "They are sold as biostimulants, not nutrient fertilizers. In India they must be a grade listed in FCO Schedule VI."),
           ("Do zyme granules contain enzymes?", "Most do not, despite the name. Read the active ingredient printed on the bag."),
           ("What is the dose of zyme granules per acre?", "It depends on the grade and its concentration. Follow the label, and ask the seller for the dose of that grade."),
           ("Which is better, zyme or humic granules?", "Compare what each bag actually carries and its percentage. A humic acid granule of a listed grade tells you what you are buying.")]),

 dict(slug="natural-farming", date="2026-12-26", topic="organic-farming",
      prods=["immunity-granules", "immunity-consortia"],
      title="Natural Farming in India: Methods, Inputs and How to Start",
      h1="Natural farming in India: the methods, the on-farm inputs, and how to start on one plot",
      desc="What natural farming is: jeevamrut, beejamrut, ghanjeevamrut, mulching, mixed cropping and plant-based pest sprays, the National Mission on Natural Farming, how it differs from organic farming, and a sensible way to start.",
      answer="Natural farming is a way of farming without synthetic fertilizers or pesticides that relies mainly on inputs made on the farm: preparations of cow dung and urine such as jeevamrut and beejamrut, mulching to keep the soil covered, mixed and cover crops, and plant-based pest sprays. Its aim is to revive soil life and cut what the farmer buys. The government promotes it through the National Mission on Natural Farming. Most farmers start on one plot and expand what works.",
      sections=[
       ("Where natural farming comes from", [
         ("html", "<p>Natural farming in India grew out of what Subhash Palekar called zero budget natural farming, and draws on older Indian practices. States such as Andhra Pradesh, Himachal Pradesh and Gujarat have run large programmes for it. In November 2024 the Union Cabinet approved the National Mission on Natural Farming, a central scheme to train farmers and set up natural farming clusters and bio-input resource centres. Details and the latest guidelines are on the <a href=\"https://naturalfarming.dac.gov.in/\" rel=\"noopener\" target=\"_blank\">National Mission on Natural Farming portal</a>.</p>")]),
       ("The main practices", [
         ("html", _TH([
           ["Jeevamrut", "Fermented mix of cow dung, cow urine, jaggery, pulse flour and a handful of soil from the farm", "Feeds and multiplies soil microbes; given with irrigation or sprayed"],
           ["Ghanjeevamrut", "A solid, dried form of jeevamrut", "Applied to soil at sowing"],
           ["Beejamrut", "Seed treatment made from cow dung, cow urine, lime and soil", "Protects seed and seedlings"],
           ["Mulching (acchadana)", "Covering the soil with crop residue, straw or a live cover crop", "Keeps moisture, cools the soil, feeds soil life, holds back weeds"],
           ["Soil air and moisture (whapasa)", "Irrigating so the soil holds both air and moisture, not flooding", "Roots and microbes need both"],
           ["Mixed and cover crops", "Legumes and other crops grown together or between rows", "Diversity, nitrogen from legumes, less pest pressure"],
           ["Plant-based pest sprays", "Preparations such as neemastra, brahmastra and agniastra from neem and other plant leaves", "Pest management without synthetic pesticides"]],
           ["Practice", "What it is", "Why it is used"]) +
          '<p class="note">Recipes and ratios differ between trainers and states. Learn them from your KVK, the state natural farming programme or an experienced natural farmer near you.</p>')]),
       ("Natural farming vs organic farming", [
         ("html", "<p>Both avoid synthetic chemicals and both build the soil. The main differences are in inputs and certification: organic farming allows bought, approved organic inputs and can be certified after a conversion period, while natural farming relies on on-farm preparations and is usually not certified in the same way. The full side-by-side comparison is in <a href=\"/guides/organic-vs-natural-farming\">organic farming vs natural farming</a>. For organic farming basics: <a href=\"/guides/what-is-organic-farming\">what is organic farming</a>.</p>")]),
       ("What to expect in the first seasons", [
         "Yields can dip in the first seasons on soils that have had heavy chemical use, and recover as organic matter and soil life build up. See <a href=\"/guides/organic-vs-conventional-yields-what-studies-find\">what studies find on yields</a>.",
         "Input cost usually falls, but labour for making preparations and mulching goes up.",
         "A desi cow or access to fresh dung and urine is needed for the standard preparations.",
         "Mulch material must be found every season; crop residue should not be burnt.",
         "Markets: natural farming produce is mostly sold locally and directly unless a recognised group scheme is in place."]),
       ("A sensible way to start", [
         ("html", "<ol><li>Take a soil test so you have a starting point. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.</li>"
                  "<li>Choose one plot and one crop you know well. Keep the rest of the farm as it is for now.</li>"
                  "<li>Stop burning residue and start mulching on that plot.</li>"
                  "<li>Learn to make jeevamrut and beejamrut from a trainer, and keep records of what you apply and when.</li>"
                  "<li>Add a legume as an intercrop or cover crop.</li>"
                  "<li>Compare cost and yield with the next plot at harvest, and expand what worked.</li></ol>"
                  "<p>Many farmers moving away from chemicals use biofertilizers and soil-applied organic products during the change, especially on tired soil. Strict natural farming keeps bought inputs to a minimum, so decide what fits your goal. See <a href=\"/guides/reduce-chemical-fertilizer-without-yield-loss\">reducing chemical fertilizer step by step</a>, <a href=\"/guides/biofertilizers\">biofertilizers</a> and <a href=\"/guides/biological-pest-and-disease-control\">biological pest and disease control</a>.</p>"
                  f"<p>If you want help planning the change on your crop, send your crop, area and soil test on {_WAH}. More on this topic: <a href=\"/articles/topic/organic\">organic and sustainable farming</a>.</p>")]),
      ],
      faq=[("What is natural farming?", "Farming without synthetic fertilizers or pesticides that relies mainly on on-farm inputs such as jeevamrut and beejamrut, mulching, mixed cropping and plant-based pest sprays."),
           ("What is jeevamrut?", "A fermented mix of cow dung, cow urine, jaggery, pulse flour and farm soil that multiplies soil microbes. It is given with irrigation or sprayed."),
           ("Is natural farming the same as organic farming?", "No. Both avoid synthetic chemicals, but organic farming allows approved bought inputs and can be certified, while natural farming relies on on-farm preparations."),
           ("Does natural farming reduce yield?", "Yields can dip in the first seasons on soils used to heavy chemicals, and recover as the soil improves. Start on one plot and compare."),
           ("What is the National Mission on Natural Farming?", "A central government scheme approved in November 2024 to train farmers and promote natural farming through clusters and bio-input resource centres."),
           ("Can I use biofertilizers in natural farming?", "Strict natural farming keeps bought inputs to a minimum, but many farmers use biofertilizers during the change from chemical farming.")]),

 dict(slug="horticulture-in-india", date="2026-12-26", topic="horticulture",
      prods=["immunity-fruit-special", "immunity-vegetable-special"],
      title="Horticulture in India: Crops, Orchard Care and Nutrition",
      h1="Horticulture in India: the crops, orchard care through the year, and nutrition that pays",
      desc="Horticulture explained for growers: what counts as a horticulture crop, India's main fruit, vegetable, plantation and spice crops, orchard care through the year, nutrition, water, high density, and where to get support.",
      answer="Horticulture is the growing of fruits, vegetables, flowers, plantation crops such as coconut and tea, spices, and medicinal and aromatic plants. In India it produces more than foodgrains by weight and earns more per acre, but it also needs more care: the right nutrition at each stage, steady water, pruning and pest management. Healthy soil and stage-wise feeding are what make an orchard or vegetable crop pay year after year.",
      sections=[
       ("What counts as horticulture", [
         ("html", _TH([
           ["Fruits", "Mango, banana, citrus, pomegranate, guava, grapes, papaya, apple, chikoo", "<a href=\"/crops/fruits\">Fruit orchards</a>"],
           ["Vegetables", "Potato, onion, tomato, chilli, brinjal, cucurbits, leafy vegetables", "<a href=\"/crops/vegetables\">Vegetables</a>"],
           ["Plantation crops", "Coconut, tea, coffee, arecanut, cashew", "<a href=\"/crops/coconut\">Coconut</a>, <a href=\"/crops/tea\">Tea</a>"],
           ["Spices", "Cumin, coriander, chilli, turmeric, ginger, black pepper", "<a href=\"/crops/cumin\">Cumin</a>, <a href=\"/crops/chilli\">Chilli</a>"],
           ["Flowers", "Rose, marigold, jasmine, chrysanthemum", ""],
           ["Medicinal and aromatic plants", "Ashwagandha, aloe vera, lemongrass, mint", ""]],
           ["Group", "Examples", "Our guides"]))]),
       ("Why horticulture matters in India", [
         ("html", "<p>India is the world's second largest producer of fruits and vegetables, after China, and its horticulture output has been larger than its foodgrain output for more than a decade. For a farm family, a well-run orchard or vegetable crop earns much more per acre than most field crops. It also carries more risk: a missed flowering, a bad fruit set or a disease outbreak can cost a whole season.</p>")]),
       ("The orchard year: what to do when", [
         ("html", _TH([
           ["After harvest", "Prune dead, crowded and diseased wood; main feed with organic manure; repair basins"],
           ["New growth", "Steady water; watch for pests on young leaves; micronutrients if leaves show signs"],
           ["Before flowering", "Hold back excess nitrogen; let shoots mature; a dry spell where the crop needs it"],
           ["Flowering and fruit set", "Protect pollinators; boron and calcium where short; pest and disease watch"],
           ["Fruit growth", "Potash and calcium; regular water without big gaps; mulch"],
           ["Before harvest", "Avoid excess nitrogen; plan picking, grading and market"]],
           ["Stage", "Main jobs"]) +
          '<p class="note">Each crop has its own calendar. See <a href="/crops/mango">mango</a>, <a href="/crops/banana">banana</a>, <a href="/crops/citrus">citrus</a>, <a href="/crops/pomegranate">pomegranate</a>, <a href="/crops/apple">apple</a> and <a href="/crops/coconut">coconut</a>.</p>')]),
       ("Nutrition for horticulture crops", [
         "<strong>Organic matter first:</strong> orchards stay on the same soil for decades, and the soil under the canopy wears out. See <a href=\"/guides/organic-fertilizer\">organic fertilizer</a> and <a href=\"/guides/vermicompost\">vermicompost</a>.",
         "<strong>Feed by stage, not by calendar alone:</strong> see <a href=\"/guides/fertilizer-for-mango-tree\">fertilizer for mango</a>, <a href=\"/guides/fertilizer-for-banana\">fertilizer for banana</a> and <a href=\"/guides/fertilizer-for-coconut-tree\">fertilizer for coconut</a>.",
         "<strong>Potash and calcium for fruit:</strong> size, firmness and keeping quality. See <a href=\"/micronutrients/guides/micronutrients-for-fruit-size-quality-brix\">micronutrients for fruit size, quality and brix</a>.",
         "<strong>Micronutrients:</strong> zinc and boron are short in many orchards, especially on alkaline soils. See <a href=\"/micronutrients/deficiency-symptoms\">micronutrient deficiency symptoms</a>.",
         "<strong>Biofertilizers and mycorrhiza:</strong> in the planting pit and the root zone. See <a href=\"/guides/mycorrhiza-vam-biofertilizer\">mycorrhiza</a>.",
         "<strong>Biostimulants at key stages:</strong> flowering, fruit set and stress. See <a href=\"/guides/what-are-biostimulants\">biostimulants for crops</a>."]),
       ("Water, drip and high density", [
         "Drip saves water and lets you feed in small, frequent doses. See <a href=\"/guides/fertigation\">fertigation</a>.",
         "High-density planting puts more trees per acre and needs pruning, drip and careful feeding. See <a href=\"/guides/high-density-kesar-mango\">high-density Kesar mango</a>.",
         "Salty borewell water hurts fruit trees badly. See <a href=\"/guides/salty-borewell-water-for-crops\">salty borewell water</a>.",
         "Mulch the basin to keep moisture and cool the soil. See <a href=\"/guides/soil-temperature-mulching\">soil temperature and mulching</a>."]),
       ("Support for horticulture growers", [
         ("html", "<p>The Mission for Integrated Development of Horticulture (MIDH), the National Horticulture Board and state horticulture departments support new orchards, drip, protected cultivation, nurseries and post-harvest units. Rules and amounts change, so ask your district horticulture office or KVK what is open this year.</p>"
                  f"<p>For your own orchard or vegetable crop, send the crop, age, area and what you see on {_WAH}. Our <a href=\"/products/immunity-fruit-special\">Immunity Fruit Special</a>, <a href=\"/products/immunity-vegetable-special\">Vegetable Special</a> and the Special for each main fruit crop are part of stage-wise programmes. For dealers and orchard companies: <a href=\"https://b2b.gujaratbio.com/crops\">crop programmes in bulk</a>.</p>")]),
      ],
      faq=[("What is horticulture?", "The growing of fruits, vegetables, flowers, plantation crops, spices, and medicinal and aromatic plants."),
           ("What are horticulture crops?", "Fruits such as mango and banana, vegetables such as potato and onion, plantation crops such as coconut and tea, spices such as cumin and chilli, flowers, and medicinal and aromatic plants."),
           ("Is horticulture more profitable than field crops?", "It usually earns more per acre, but needs more care and carries more risk at flowering, fruit set and harvest."),
           ("What is the most important input for an orchard?", "Healthy soil with organic matter, then stage-wise nutrition, steady water and timely pruning and pest management."),
           ("Which scheme supports horticulture in India?", "The Mission for Integrated Development of Horticulture (MIDH), the National Horticulture Board and state horticulture departments. Ask your district horticulture office what is open this year."),
           ("What is high-density planting?", "Planting more trees per acre with closer spacing, managed with pruning, drip and careful feeding.")]),

 dict(slug="fertigation", date="2026-12-26", topic="horticulture",
      prods=["immunity-gold", "immunity-npk-consortia"],
      title="Fertigation: How to Give Fertilizer Through Drip, Step by Step",
      h1="Fertigation: how to give fertilizer through drip irrigation, step by step",
      desc="Fertigation explained: the equipment (venturi, tank, pump), which fertilizers dissolve and which must not be mixed, how to plan doses by stage, how to run a cycle, cleaning the line, and using organic liquids and biofertilizers through drip.",
      answer="Fertigation means giving fertilizer dissolved in irrigation water, usually through drip. It puts small, frequent doses right at the roots, so the crop uses more and less is lost. You need a way to inject (a venturi, a fertilizer tank or an injector pump), fully water-soluble fertilizers, a filter, and a plan by crop stage. Never mix calcium with phosphate or sulphate in the same tank, inject in the middle of the irrigation cycle, and flush the line after.",
      sections=[
       ("Why fertigation pays", [
         "Nutrients go where the active roots are, with the water.",
         "Small weekly doses match what the crop takes up at each stage.",
         "Less nitrogen is lost to the air or washed below the roots.",
         "Less labour than spreading fertilizer by hand.",
         "It suits banana, sugarcane, vegetables, fruit orchards, cotton and other drip-irrigated crops. See <a href=\"/guides/fertilizer-for-banana\">fertilizer for banana</a>."]),
       ("The equipment", [
         ("html", _TH([
           ["Venturi injector", "Low cost, no power; suction from pressure difference", "Small and medium farms"],
           ["Fertilizer tank (by-pass)", "Simple; concentration falls as the tank empties", "Orchards with steady flow"],
           ["Injector or dosing pump", "Exact rate; costs more", "Large farms, polyhouses"],
           ["Filters", "Screen or disc filter after the injection point; sand filter for dirty water", "Every system"],
           ["Non-return valve", "Stops fertilizer flowing back to the water source", "Every system"]],
           ["Part", "What to know", "Suits"]))]),
       ("Which fertilizers can go through drip", [
         "Fully water-soluble grades: urea, white MOP (potassium chloride), potassium nitrate (13:0:45), mono ammonium phosphate (12:61:0), mono potassium phosphate (0:52:34), 19:19:19 and similar NPK grades, calcium nitrate, magnesium sulphate, potassium sulphate (0:0:50), chelated micronutrients.",
         "Not for drip: ordinary DAP, SSP and granular NPK that leave residue, and red MOP unless it fully dissolves.",
         "<strong>Never mix in one tank:</strong> calcium nitrate with phosphates or sulphates. They form a solid that blocks the emitters. Give calcium on a separate day or from a separate tank.",
         "Do a jar test with your own water before mixing anything new.",
         "For buyers, water-soluble and special grades: <a href=\"https://b2b.gujaratbio.com/water-soluble-fertilizer-special-grades\">water soluble fertilizer special grades</a>."]),
       ("Planning by crop stage", [
         ("html", "<p>Split the season's nutrient plan into weekly doses that follow the crop. Early growth needs more phosphorus and some nitrogen; vegetative growth needs more nitrogen and potash; flowering and fruit growth need more potash and calcium. Your state agricultural university and the drip company publish stage-wise fertigation schedules for many crops; use them with a soil test. See <a href=\"/guides/hybrid-and-high-yield-crops-nutrient-demand\">hybrid and high-yield crops: right nutrient, form and time</a>.</p>")]),
       ("How to run a fertigation cycle", [
         ("html", "<ol><li>Start the drip with clean water until the whole line is under pressure and all emitters drip evenly.</li>"
                  "<li>Dissolve the fertilizer fully in a bucket or tank; let any residue settle and use only the clear solution.</li>"
                  "<li>Inject in the middle part of the irrigation run, not at the start or the very end.</li>"
                  "<li>Keep running clean water for at least 15 to 20 minutes after injection to push the fertilizer out of the line.</li>"
                  "<li>Check the emitters at the far end of the line now and then to see that they still drip evenly.</li></ol>")]),
       ("Keeping the line clean", [
         "Flush the laterals by opening the end caps regularly.",
         "Clean the filters often, more in fertigation season.",
         "Where hard water or fertilizer leaves white deposits, the drip company can advise an acid treatment; never mix acid with chlorine, and keep it away from biofertilizer runs.",
         "Salty water and fertigation together can raise salt in the root zone. See <a href=\"/guides/salty-borewell-water-for-crops\">salty borewell water</a>."]),
       ("Organic liquids and biofertilizers through drip", [
         "Liquid organic products and biostimulants must be fully filtered so they do not block emitters.",
         "Give biofertilizers in a separate run with no acid, chlorine, copper or chemical fertilizer in the same cycle. See <a href=\"/guides/liquid-biofertilizer-and-how-to-apply\">liquid biofertilizer and how to apply</a>.",
         "Jeevamrut and similar preparations need careful filtering; many farmers give them by drench instead.",
         f"Our liquid formulas, such as <a href=\"/products/immunity-gold\">Immunity Gold</a>, the Immunity Special for each crop and <a href=\"/products/immunity-npk-consortia\">Immunity NPK Consortia</a>, can go through drip. Ask our team on {_WAH} for a schedule with your crop and drip system. More on orchards: <a href=\"/guides/horticulture-in-india\">horticulture in India</a>."]),
      ],
      faq=[("What is fertigation?", "Giving fertilizer dissolved in irrigation water, usually through drip, so that small, frequent doses reach the roots."),
           ("Which fertilizers are used in fertigation?", "Fully water-soluble grades such as urea, white MOP, potassium nitrate, MAP, MKP, 19:19:19, calcium nitrate, magnesium sulphate, potassium sulphate and chelated micronutrients."),
           ("Can DAP be used in drip?", "Ordinary DAP is not recommended because it can leave residue and block emitters. Use water-soluble phosphate grades instead."),
           ("Can calcium nitrate be mixed with other fertilizers?", "Not with phosphates or sulphates in the same tank, because they form a solid that blocks the emitters. Give calcium separately."),
           ("When should fertilizer be injected in a drip cycle?", "In the middle part of the run, after the line is under pressure, followed by at least 15 to 20 minutes of clean water."),
           ("Can biofertilizers be given through drip?", "Yes, liquid biofertilizers can, in a separate run with no acid, chlorine, copper or chemical fertilizer in the same cycle.")]),
]
