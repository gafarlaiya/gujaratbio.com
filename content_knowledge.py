# Crop problem pages and farming guides. Plain language, no doses, no promises.
PROBLEMS = [
 dict(slug="apple-root-rot", crop="apple", title="Apple Root Rot: Causes, Signs and What to Do",
      h1="Apple root rot: causes, signs and what to do",
      desc="Why apple trees get root and collar rot, how to recognise it early, and the orchard practices that lower the risk. For growers in Himachal Pradesh and Jammu and Kashmir.",
      answer="Apple root rot is caused by soil fungi that attack roots in wet, poorly drained soil. Trees show weak growth, yellow leaves and small fruit, then die over one or two seasons. Better drainage, healthy soil and early action lower the losses.",
      sections=[("What you see", ["Leaves turn pale or yellow and fall early.", "New shoots are short; the tree looks tired.", "Fruit is small and colours poorly.", "Bark at the collar (soil level) is dark, soft or cracked.", "Roots are brown and soft instead of white and firm."]),
                ("Why it happens", ["Water standing around the trunk after rain or irrigation.", "Heavy soil with little air.", "Old orchard soil with few helpful soil organisms left.", "Wounds on roots and collar from tools or pests.", "Trees already weak from heavy cropping or stress."]),
                ("What growers can do", ["Make sure water drains away from trunks; open drains in low spots.", "Keep the collar clear of soil, mulch and weeds.", "Avoid wounding roots and the collar.", "Build soil organic matter so helpful organisms return.", "Get badly affected trees checked by an expert; follow their advice on treatment.", "Remove dead trees and roots before replanting."])],
      faq=[("Can a tree with root rot recover?", "Trees caught early, with part of the root system still healthy, can recover if drainage and soil are fixed. Trees with most roots gone rarely do."),
           ("Is root rot the same as collar rot?", "They are related. Collar rot attacks the trunk at soil level, root rot attacks the roots. Both are favoured by wet soil."),
           ("Where does Immunity Apple Special fit?", "It supports roots and soil life as part of orchard care. It is not a fungicide; disease control follows an expert's advice.")]),
 dict(slug="mango-fruit-drop", crop="mango", title="Mango Fruit Drop: Why It Happens and How to Reduce It",
      h1="Mango flower and fruit drop: why it happens",
      desc="Why mango trees drop flowers and young fruit, which drop is natural, and the orchard care that reduces heavy losses.",
      answer="Some fruit drop in mango is natural: a tree sets far more fruit than it can carry. Heavy drop follows stress, such as dry soil, hot winds, pests like hoppers, or a tree low on stored food. Steady water and nutrition through fruit set reduce it.",
      sections=[("Natural drop and problem drop", ["A mango panicle carries hundreds of flowers but keeps only a few fruits; most of the drop in the first weeks is normal.", "Problem drop is when most young fruit falls, or fruit keeps falling at marble size and later."]),
                ("Common causes", ["Dry soil during fruit set and growth.", "Hot, dry winds.", "Hoppers, mealybugs and other pests on the panicles.", "Poor pollination in cloudy or rainy weather.", "A tree weak from a heavy crop last year."]),
                ("What growers can do", ["Keep soil moisture steady from fruit set onward; avoid sudden heavy watering after a dry spell.", "Watch panicles for hoppers and act early.", "Feed the tree after harvest so it has reserves for next season.", "Mulch the basin to hold moisture."])],
      faq=[("When should I water mango trees during fruiting?", "Once fruit has set, light and regular watering is better than none or very heavy watering. Your local horticulture office can advise for your soil."),
           ("Does alternate bearing cause fruit drop?", "In the off year the tree has fewer reserves, so it holds less fruit. Good care after harvest helps both problems.")]),
 dict(slug="mango-alternate-bearing", crop="mango", title="Mango Alternate Bearing: Why Trees Fruit Every Other Year",
      h1="Mango alternate bearing: why trees fruit every other year",
      desc="Why mango trees give a heavy crop one year and a poor crop the next, and the orchard care that evens out bearing.",
      answer="A mango tree that carries a heavy crop uses up its stored food and makes little new growth, so it flowers poorly the next year. Feeding after harvest, timely pruning and steady nutrition help the tree make new shoots every year.",
      sections=[("How the cycle works", ["Fruit grows on shoots that matured in the season before.", "A heavy crop takes the food that would have built new shoots.", "Few mature shoots means few flowers next year, and the cycle repeats."]),
                ("What growers can do", ["Harvest on time and prune soon after harvest to start new growth.", "Feed the tree after harvest, when it is building next year's shoots.", "Thin very heavy crops on young trees.", "Keep records of each tree's yield to see the pattern."])],
      faq=[("Are some mango varieties more prone to alternate bearing?", "Yes. Many traditional varieties bear alternately more than some newer ones."),
           ("Can alternate bearing be stopped completely?", "It can be reduced, not always removed. Good care over several seasons evens out the crop.")]),
 dict(slug="sugarcane-poor-germination", crop="sugarcane", title="Sugarcane Poor Germination and Gaps: Causes and Fixes",
      h1="Sugarcane poor germination and gaps",
      desc="Why sugarcane setts fail to germinate, why young plants die, and what growers can do at planting to get an even stand.",
      answer="Poor sugarcane germination usually comes from old or damaged setts, soil that is too dry, too wet or too hard at planting, and sett rot. Tired soil with little organic matter makes every one of these worse.",
      sections=[("Common causes", ["Setts from an old or diseased crop.", "Buds damaged while cutting or transporting.", "Dry soil, or waterlogged soil, at planting.", "Hard soil with little air for new roots.", "Sett rot and termites.", "Planting too deep."]),
                ("What growers can do", ["Use fresh setts from a healthy nursery crop.", "Plant into moist, well-prepared soil.", "Treat setts as advised by your sugar factory or agriculture office.", "Fill gaps early, within the first weeks.", "Build organic matter in the soil over seasons."])],
      faq=[("How long does sugarcane take to germinate?", "Buds usually start within one to three weeks; germination continues for about six weeks depending on soil and weather."),
           ("What is a good germination rate?", "Ask your sugar factory for the local benchmark; poor fields show clear gaps along the row.")]),
 dict(slug="potato-small-tubers", crop="potato", title="Small Potato Tubers: Causes and How to Increase Tuber Size",
      h1="Why potatoes are small, or too few",
      desc="Why potato plants set few or small tubers, and how to increase potato tuber size naturally at the two stages that decide it.",
      answer="The number of potato tubers is decided at tuber initiation, around six to eight weeks after planting; their size is decided during bulking. Stress at either stage, from water, heat, weak roots or nutrient shortage, means fewer or smaller potatoes.",
      sections=[("Fewer tubers", ["Stress at tuber initiation.", "Poor or old seed tubers.", "Weak root systems in hard or salty soil."]),
                ("Small tubers", ["Dry spells or heat during bulking.", "Too many tubers on a weak plant.", "Shortage of potash and other nutrients late in the crop.", "Early leaf loss from blight or other disease."]),
                ("What growers can do", ["Use healthy seed of the right size.", "Test soil before planting and correct problems.", "Keep water steady at tuber initiation and bulking.", "Protect leaves; they feed the tubers."])],
      faq=[("Does more urea give bigger potatoes?", "Too much nitrogen gives a big leafy plant and can delay tubers. Balanced nutrition works better than more of one fertilizer.")]),
 dict(slug="citrus-dieback", crop="citrus", title="Citrus Dieback: Causes and Care for Lemon and Orange Trees",
      h1="Citrus dieback: why branches dry from the tip",
      desc="Why lemon, lime and orange branches dry from the tip back, the common causes, and how growers can save declining trees.",
      answer="Citrus dieback, where branches dry from the tip back, has several causes: root rot from poor drainage, nutrient shortages such as zinc, pests and old age. Fixing the root zone and nutrition comes before pruning dry branches.",
      sections=[("Common causes", ["Root rot and gummosis in wet soil.", "Zinc, iron and other micronutrient shortage, especially in alkaline soil.", "Pests such as bark borers.", "Old, neglected trees."]),
                ("What growers can do", ["Improve drainage; keep water off the trunk.", "Test soil and leaves for nutrient shortage.", "Prune dead wood back to healthy tissue.", "Feed the tree and build soil organic matter."])],
      faq=[("Should I cut the dry branches?", "Yes, prune back to healthy wood, but also find the cause, or the dieback will return.")]),
]

# Photo grid of the Immunity biostimulant formulas (crop specials and all-crop formulas that have a product photo), used on /guides/what-are-biostimulants
def _bio_range_tiles():
    from PIL import Image as _PI
    out = ""
    for _p in PRODUCTS:
        if _p["group"] not in ("specials", "allcrops"): continue
        _f = os.path.join(ROOT, "assets", "img", "products", "thumb", _p["slug"] + ".webp")
        if not os.path.exists(_f): continue
        _w, _h = _PI.open(_f).size
        _n = _p["name"].replace("Immunity ", "")
        out += (f'<a href="/products/{_p["slug"]}" style="display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 6px;background:#fff;border:1px solid var(--line);border-radius:var(--r);text-align:center;text-decoration:none;color:inherit;font-size:.9rem;line-height:1.25">'
                f'<img src="/assets/img/products/thumb/{_p["slug"]}.webp" alt="{_p["name"]} bottle" loading="lazy" decoding="async" width="{_w}" height="{_h}" style="height:150px;width:auto;max-width:100%;object-fit:contain"><span>{_n}</span></a>')
    return out
BIO_RANGE_TILES = _bio_range_tiles()

def _bio_granules_fig():
    from PIL import Image as _PI
    _f = os.path.join(ROOT, "assets", "media", "biostimulant-granules-range.webp")
    if not os.path.exists(_f): return ""
    _w, _h = _PI.open(_f).size
    return ('<div class="media"><img src="/assets/media/biostimulant-granules-range.webp" alt="Humic acid, seaweed, amino acid and blended biostimulant granules in pouches and jute bags on a factory table" '
            f'loading="lazy" decoding="async" width="{_w}" height="{_h}"></div>'
            '<p class="note">Illustration of the main granule forms: humic, seaweed, amino acid and blended biostimulants. It is not a specific product pack.</p>')
BIO_GRANULES_FIG = _bio_granules_fig()

GUIDES = [
 dict(slug="gravitropism-and-root-growth", title="Gravitropism and Roots: How Biostimulants Support Root Growth",
      h1="Gravitropism and root growth: how roots find their way, and how biostimulants can help",
      desc="How roots sense gravity, what goes wrong when roots are weak, and how seaweed, amino acid and humic biostimulants can support root growth.",
      answer="Roots grow downward because of gravitropism: cells in the root tip sense gravity and shift the plant hormone auxin, so the root bends toward the soil. Biostimulants do not switch this on. Selected seaweed, amino acid and humic products can support root growth, nutrient uptake and stress tolerance, but only after you find out why the roots are weak.",
      sections=[
       ("Weak roots are usually a soil or stress problem first", [
         "Hard or compacted soil that roots cannot push through.",
         "Waterlogging that leaves roots without oxygen.",
         "Salty soil or salty irrigation water that burns root tips.",
         "Low organic matter, so the soil holds little water and few nutrients.",
         "Transplanting shock, when roots are damaged or dry out at planting.",
         "Nutrient imbalance, such as too much nitrogen and too little phosphorus or potash.",
         "Root diseases and nematodes."]),
       ("How to check the roots in your own field", [
         "Pick three or four plants that look weak and three or four that look healthy. Dig them up with a spade; do not pull them.",
         "Healthy roots are mostly pale or white at the tips, with plenty of fine root hairs. Brown, black, slimy or stunted roots point to waterlogging, disease or salt.",
         "Look for roots that turn sideways or stop at a hard layer. That points to compaction.",
         "Compare the depth: weak plants usually have a shallow, short root system.",
         "Take a soil sample and test for salinity (EC), pH and nutrients before spending money on any product. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>."]),
       ("What gravitropism is, in simple words", [
         ("html", "<p>Plants have no eyes or muscles, yet a root knows which way is down. Cells in the root tip contain small starch-filled grains called amyloplasts. They settle to the lower side of the cell, and that tells the plant which way gravity points.</p>"
                  "<p>The signal changes how the growth hormone auxin is spread. In a root, more auxin on the lower side slows growth there, so the root bends downward. In a shoot, more auxin on the lower side speeds growth there, so the shoot bends upward. That is why a seed sown at any angle still sends its root down and its shoot up.</p>"
                  "<p>Side roots grow at an angle, not straight down, so the plant can search a wider volume of soil. Gravity is also not the only cue. Roots respond to water, oxygen and nutrient-rich patches as well, which is why moisture and soil condition shape the root system as much as gravity does.</p>")]),
       ("Gravitropism in the first three crop stages", [
         ("html", "__IMG__")]),
       ("What roots need at each crop stage", [
         ("html", '<div class="tablewrap"><table class="packs"><thead><tr><th>Stage</th><th>What the roots are doing</th><th>What can go wrong</th><th>What growers can check</th></tr></thead><tbody>'
                  '<tr><td>Germination</td><td>The first root (radicle) pushes down for water and anchorage</td><td>Crust, dry soil, poor seed or cold soil</td><td>Seed quality, moisture, depth of sowing</td></tr>'
                  '<tr><td>Seedling</td><td>The main root and side roots begin to branch</td><td>Transplanting shock, salt, compaction</td><td>Handling at transplant, irrigation water quality</td></tr>'
                  '<tr><td>Vegetative growth</td><td>Roots explore deeper layers for water and nutrients</td><td>Shallow roots, waterlogging, nutrient imbalance</td><td>Root depth, drainage, soil test</td></tr>'
                  '<tr><td>Flowering and fruiting</td><td>Roots must keep supplying a high demand for water and nutrients</td><td>Heat and moisture stress, root damage</td><td>Steady irrigation, root health, nutrient supply</td></tr>'
                  '<tr><td>Grain or fruit fill</td><td>Roots stay active to support filling</td><td>Early root decline, stress</td><td>Water supply and plant health late in the crop</td></tr>'
                  '</tbody></table></div>')]),
       ("What biostimulants can and cannot do", [
         ("html", "<p>A biostimulant is not a fertilizer and not a pesticide. It helps the plant use nutrients better and cope with stress. It does not replace gravity sensing, and it does not fix a hard, salty or waterlogged soil by itself. Effects depend on the active ingredient, the formulation, the crop, the soil and the weather.</p>")]),
       ("The main types and what they are used for", [
         "Seaweed extracts: contain a mixture of natural plant-growth substances. They are used to support root and shoot growth and to help crops handle stress.",
         "Amino acids and protein hydrolysates: building blocks that support plant metabolism, and are used to help crops recover from stress and take up nutrients.",
         "Humic and fulvic acid: work through the soil. They are used to support root growth and to help roots reach nutrients. See <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>.",
         "Microbial products: beneficial microorganisms that live around the roots and can help release nutrients."]),
       ("Match the problem to the approach", [
         ("html", '<div class="tablewrap"><table class="packs"><thead><tr><th>Problem in the field</th><th>Check first</th><th>Approach that may help</th></tr></thead><tbody>'
                  '<tr><td>Poor root growth</td><td>Compaction, drainage, soil test</td><td>Fix soil first; seaweed or amino acid products to support roots</td></tr>'
                  '<tr><td>Transplanting shock</td><td>Root damage, watering after transplant</td><td>Careful handling plus a stress-support product at transplant</td></tr>'
                  '<tr><td>Salinity</td><td>Soil and water EC</td><td>Better water and drainage first; products evaluated for stress tolerance can support</td></tr>'
                  '<tr><td>Poor use of fertilizer</td><td>Soil test, balance of nutrients</td><td>Balanced nutrition; humic substances and suitable microbial products can support uptake</td></tr>'
                  '<tr><td>Uneven crop establishment</td><td>Seed, sowing depth, moisture</td><td>Good seed and moisture; early-stage applications can support even growth</td></tr>'
                  '<tr><td>Heat or moisture stress</td><td>Irrigation schedule, mulch</td><td>Crop-specific stress management at sensitive stages</td></tr>'
                  '</tbody></table></div><p class="note">No single product solves every problem. Start with the cause, then choose the product.</p>')]),
       ("How to choose and use a biostimulant", [
         "In India, only biostimulants listed in Schedule VI of the Fertiliser Control Order can be sold. Ask your supplier for proof.",
         "Pick the product for the problem and the crop stage, not for the name on the pack.",
         "Keep balanced fertilizer and soil care going. A biostimulant works alongside nutrition, not instead of it.",
         "Test on a small strip first and leave a strip untreated. Compare roots and plants after two to three weeks.",
         "Follow the label for dose and timing, and check that the product mixes with what you spray.",
         "Write down what you applied and when, so you can judge the result honestly."]),
       ("From more inputs to better processes", [
         ("html", "<p>Farming has long asked only how much fertilizer to apply. A better question is whether the roots can use what is already in the soil. Is the root system growing well? Is the plant under salt or water stress? Is the soil alive and rich in organic matter? Biostimulants have a place in this thinking, when they are properly formulated, matched to the problem and tested in the field.</p>")]),
       ("How we work with farmers at Gujarat Bio Organics", [
         "Understand the plant: what the crop needs at each stage.",
         "Understand the soil: what limits the roots and nutrient uptake.",
         "Choose the right solution: a suitable product, tested in the field, with an honest expectation of results.",
         ("html", '<p>Tell us your crop, stage and what you see in the roots, and we will suggest a programme. <a href="/enquiry">Send an enquiry</a> or see <a href="/products">the Immunity range</a>.</p>')])],
      faq=[("What is gravitropism in simple words?", "It is the way plants sense gravity and grow accordingly: roots grow down and shoots grow up."),
           ("Do biostimulants make roots grow downward?", "No. Gravity decides the direction. Biostimulants may support the growth, nutrient uptake and stress tolerance of the roots, depending on the product, crop and soil."),
           ("Which biostimulant is best for root development?", "It depends on the cause. Seaweed extracts, amino acids and humic substances are commonly used to support roots, but check soil, drainage and salinity first."),
           ("How can I tell if my crop has a root problem?", "Dig up a few weak plants and a few healthy ones and compare the roots. Short, brown, slimy or shallow roots, or roots that stop at a hard layer, show a problem."),
           ("Can biostimulants replace fertilizer?", "No. They help the crop use nutrients better, but the crop still needs balanced nutrition."),
           ("How do I know a biostimulant can be sold in India?", "Only products listed in Schedule VI of the Fertiliser Control Order are allowed. Ask the supplier for proof of listing.")]),
 dict(slug="what-are-biostimulants", title="Biostimulants: What They Are, Types, Uses and Rules in India",
      h1="What are biostimulants? Meaning, types, uses and rules in India",
      desc="Biostimulants explained: meaning, the nine types in India's Schedule VI, how they differ from fertilizers, how to use them and how to check a product.",
      answer="Biostimulants are substances or microorganisms applied to seeds, plants or soil that help a crop use nutrients better, grow stronger roots and cope with stress such as heat, drought or salty soil. They are not fertilizers and not pesticides. In India they are regulated under Schedule VI of the Fertiliser (Control) Order.",
      sections=[
        ("Biostimulant meaning: what the word covers", [
          ("html", '<p>The word joins "bio" (of biological origin) and "stimulant" (something that stimulates the plant\'s own processes). You will also see it written as <em>bio stimulant</em> or <em>bio-stimulant</em>; it is the same thing. A biostimulant is defined by what it does for the plant, not by what it contains. A fertilizer is judged by the nutrients it supplies. A biostimulant is judged by whether the plant takes up nutrients more efficiently, tolerates stress better or produces better quality, even if the product itself carries little or no nutrient.</p>'
                   '<p>This is the definition most researchers use. It comes from a much-cited 2015 review by Patrick du Jardin: a plant biostimulant is any substance or microorganism applied to plants to improve nutrient-use efficiency, tolerance to non-living stress or crop quality, whatever its own nutrient content. The EU and India have formal legal definitions; countries such as the USA, China, Brazil and Mexico still classify biostimulants under broader headings such as soil amendments or plant growth regulators.</p>')]),
        ("How biostimulants work", [
          ("html", '<p>Biostimulants do not feed the crop. They act on the plant\'s own processes, and the effect depends on the product, the crop and the conditions. In general they are used to support four things:</p>'
                   '<h3>Stronger, deeper roots</h3><p>Seaweed extracts, humic substances and amino acids are the products most often used to support early root growth and a larger root system. See how this works in our guides on <a href="/guides/humic-acid-and-root-zone-development">humic acid and the root zone</a> and <a href="/guides/seaweed-extracts-and-plant-physiology">seaweed extracts and plant physiology</a>.</p>'
                   '<h3>Better use of the nutrients already there</h3><p>Some biostimulants help roots take up nutrients, and some hold nutrients near the roots so they are not washed away. This is why many growers use them to get more from the fertilizer they already apply, not to replace it. See <a href="/guides/protein-hydrolysates-and-nutrient-use-efficiency">protein hydrolysates and nutrient use efficiency</a> and <a href="/guides/reduce-chemical-fertilizer-without-yield-loss">reducing chemical fertilizer without yield loss</a>.</p>'
                   '<h3>Tolerance of stress</h3><p>Heat, cold, drought and salt put a crop under strain. Several types of biostimulant are used to help the plant protect itself and recover faster. Read more in <a href="/guides/biostimulants-for-salinity-and-drought-stress">biostimulants for salinity and drought stress</a>.</p>'
                   '<h3>Crop quality</h3><p>Growers also use them at flowering and fruit stages for even fruit set and better colour, size or sugar. How much difference you see depends on the crop, variety and season.</p>'
                   '<p class="note">An honest caution: results in trials vary. Biostimulants usually show most when the crop is under stress and is otherwise well fed and watered. They cannot fix poor soil, a nutrient shortage or a pest problem on their own.</p>')]),
        ("Biostimulant vs fertilizer, pesticide and biofertilizer", [
          ("html", '<p>These four are often confused. The table shows how they differ.</p>'
                   '<div class="tablewrap"><table class="packs"><thead><tr><th></th><th>Fertilizer</th><th>Biostimulant</th><th>Biofertilizer</th><th>Pesticide</th></tr></thead><tbody>'
                   '<tr><td>What it does</td><td>Supplies nutrients the crop is short of</td><td>Helps the plant use nutrients and handle stress</td><td>Living microbes that make nutrients available (for example nitrogen fixers, phosphate solubilisers)</td><td>Controls pests, diseases or weeds</td></tr>'
                   '<tr><td>Amount used</td><td>Kilograms per acre</td><td>Small amounts: grams or millilitres</td><td>Small amounts, often with seed or compost</td><td>As per label</td></tr>'
                   '<tr><td>If you skip it</td><td>The crop goes hungry</td><td>The crop can grow, but copes less well with stress</td><td>Soil may supply less nitrogen or phosphorus from biological sources</td><td>Pests or disease may damage the crop</td></tr>'
                   '<tr><td>Rules in India</td><td>Fertiliser Control Order</td><td>Schedule VI of the Fertiliser Control Order</td><td>Fertiliser Control Order, with its own standards</td><td>Insecticides Act, 1968</td></tr>'
                   '<tr><td>Examples</td><td>Urea, DAP, SSP, MOP, NPK grades</td><td>Seaweed extract, humic acid, amino acids</td><td>Azotobacter, Azospirillum, PSB, KMB</td><td>Fungicides, insecticides, herbicides</td></tr>'
                   '</tbody></table></div>'
                   '<p>For the biological products, see <a href="/guides/biofertilizers-what-they-can-and-cannot-do">what biofertilizers can and cannot do</a> and <a href="/guides/which-biofertilizers-to-use">which biofertilizers to use</a>.</p>')]),
        ("Types of biostimulants: the nine categories in India", [
          ("html", '<p>India\'s Fertiliser (Control) Order groups biostimulants into nine categories. Scientists sometimes sort them into two broad groups: those made from non-living material and those that contain living microorganisms.</p>'
                   '<div class="tablewrap"><table class="packs"><thead><tr><th>Category</th><th>What it is</th><th>Often used for</th></tr></thead><tbody>'
                   '<tr><td>Botanical extracts, including seaweed extracts</td><td>Extracts of plants or algae. Common seaweeds are Ascophyllum, Kappaphycus and Sargassum</td><td>Roots, flowering, fruit set and stress tolerance</td></tr>'
                   '<tr><td>Bio-chemicals</td><td>Defined compounds or molecules with a specific action on the plant</td><td>Targeted effects on growth or stress response</td></tr>'
                   '<tr><td>Protein hydrolysates and amino acids</td><td>Proteins broken into small peptides and amino acids</td><td>Recovery from stress and fast growth</td></tr>'
                   '<tr><td>Vitamins</td><td>Vitamins applied in small amounts</td><td>Listed in the Schedule as a category of their own</td></tr>'
                   '<tr><td>Cell-free microbial products</td><td>What microbes make, such as the compounds from fermentation, with the living cells removed</td><td>Plant effects without relying on live microbes surviving in the soil</td></tr>'
                   '<tr><td>Antioxidants</td><td>Compounds that help the plant handle stress-related cell damage</td><td>Heat, cold and other stress periods</td></tr>'
                   '<tr><td>Anti-transpirants</td><td>Products that reduce water loss through leaves</td><td>Dry spells and heat</td></tr>'
                   '<tr><td>Humic and fulvic acids and their derivatives</td><td>Compounds from decayed organic matter</td><td>Root zone, nutrient holding and uptake</td></tr>'
                   '<tr><td>Live micro-organisms (not biofertilisers or biopesticides)</td><td>Beneficial bacteria or fungi used for plant effects outside the biofertiliser and biopesticide classes</td><td>Root zone support; always check the label for the organism and crop</td></tr>'
                   '</tbody></table></div>'
                   + BIO_GRANULES_FIG +
                   '<p>Go deeper on the most common ones: <a href="/guides/seaweed-extracts-and-plant-physiology">seaweed extracts</a>, <a href="/guides/humic-acid-and-root-zone-development">humic acid</a>, <a href="/guides/compost-and-humic-acid">compost and humic acid</a> and <a href="/guides/protein-hydrolysates-and-nutrient-use-efficiency">protein hydrolysates and amino acids</a>.</p>')]),
        ("What biostimulants can and cannot do", [
          ("html", '<h3>What they can do</h3>'),
          "Support root growth and early establishment, especially in a crop that is otherwise well managed.",
          "Help the plant use fertilizer and soil nutrients more efficiently.",
          "Help the crop cope with and recover from heat, cold, drought, salt and other stress.",
          "Support flowering, fruit set and crop quality at the right stages.",
          ("html", '<h3>What they cannot do</h3>'),
          "Replace fertilizer: the crop still needs balanced nutrition.",
          "Kill pests or cure disease: they are not pesticides or fungicides.",
          "Fix a hard layer, bad drainage, salty water or a missing micronutrient on their own. Find the cause first; a soil test helps (<a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>).",
          "Give a guaranteed result. Outcomes depend on soil, water, weather, timing and the product. Farmers who use them tell us about their own experience; yours will depend on your field."]),
        ("Biostimulants in India: the rules farmers should know", [
          ("html", '<p>Until 2021 biostimulants had no legal category in India. According to the Ministry of Agriculture, about 30,000 products were on the market before they were brought under the law. Here is how it changed:</p>'
                   '<div class="tablewrap"><table class="packs"><thead><tr><th>When</th><th>What happened</th></tr></thead><tbody>'
                   '<tr><td>23 February 2021</td><td>Notification S.O. 882(E) brought biostimulants under the Fertiliser (Control) Order, 1985. Clause 20C lets the government regulate their quality, and Schedule VI became the list of approved products.</td></tr>'
                   '<tr><td>2021 to June 2025</td><td>Products could sell on provisional registration while they completed approval. The deadline was extended several times, finally to 16 June 2025. More than 8,000 products received provisional certificates.</td></tr>'
                   '<tr><td>17 June 2025</td><td>All provisional registrations became invalid, with no further extension.</td></tr>'
                   '<tr><td>September 2025</td><td>The government reported 146 biostimulant products included in Schedule VI.</td></tr>'
                   '<tr><td>Since then</td><td>Schedule VI has been amended further, according to trade reports, so the count changes. Check the current list rather than a number in an article.</td></tr>'
                   '</tbody></table></div>'
                   '<p><strong>What this means for you:</strong> only buy a biostimulant that matches a grade listed in Schedule VI, from a seller who can show you the listing. The current list is published by the <a href="https://agriwelfare.gov.in/" rel="noopener" target="_blank">Department of Agriculture and Farmers Welfare</a>. If a seller cannot show the listing, do not buy.</p>')]),
        ("How to use biostimulants on your farm", [
          ("html", '<h3>When to use them</h3><p>They earn their place at stress points, on a crop that is already fed and watered properly.</p>'
                   '<div class="tablewrap"><table class="packs"><thead><tr><th>Stage or situation</th><th>Check first</th><th>Types growers commonly use</th></tr></thead><tbody>'
                   '<tr><td>Sowing, transplanting, early growth</td><td>Seed quality, moisture, soil</td><td>Humic substances, seaweed extract, amino acids</td></tr>'
                   '<tr><td>Flowering and fruit set</td><td>Water, heat, pests (see <a href="/guides/flower-drop-before-fruit-set">flower drop before fruit set</a>)</td><td>Seaweed extract, amino acids</td></tr>'
                   '<tr><td>Heat, cold or dry spell</td><td>Irrigation schedule, mulch</td><td>Seaweed extract, antioxidants, anti-transpirants</td></tr>'
                   '<tr><td>Salty soil or water</td><td>Water quality, drainage (see <a href="/guides/salty-borewell-water-for-crops">salty borewell water</a>)</td><td>Humic substances, seaweed extract, as support after fixing the water</td></tr>'
                   '<tr><td>Recovery after disease or pest damage</td><td>Control the pest or disease first</td><td>Amino acids, seaweed extract</td></tr>'
                   '<tr><td>Fertilizer not giving results</td><td>Soil test, balance of nutrients</td><td>Humic substances, suitable microbial products</td></tr>'
                   '</tbody></table></div>'
                   '<h3>How to apply them</h3><p>Depending on the product, you apply a biostimulant to the soil, through drip irrigation, as a leaf spray, or as a seed or seedling treatment. Always follow the label for dose, timing and crop.</p>'),
          "Keep balanced fertilizer and soil care going. A biostimulant works alongside nutrition, not instead of it.",
          "Check that the product can be mixed with what you spray. Do a small jar test first if the label does not say.",
          "Spray in the cooler part of the day and follow the label's guidance for rain and irrigation.",
          "Test on a small strip first and leave a strip untreated. Compare roots and plants after two to three weeks.",
          "Write down what you applied and when, so you can judge the result honestly."]),
        ("Biostimulants for major crops", [
          ("html", '<p>The stress points differ by crop. Our crop guides cover them in detail:</p><ul>'
                   '<li><a href="/crops/mango">Mango</a>: flowering and fruit set (<a href="/guides/mango-flowering-care">mango flowering care</a>)</li>'
                   '<li><a href="/crops/sugarcane">Sugarcane</a>: tillering and ratoon crops (<a href="/guides/how-to-increase-sugarcane-tillers">how to increase tillers</a>, <a href="/guides/sugarcane-ratoon-management">ratoon management</a>)</li>'
                   '<li><a href="/crops/banana">Banana</a>, <a href="/crops/citrus">citrus</a> and <a href="/crops/coconut">coconut</a>: root health, flowering and fruit quality</li>'
                   '<li><a href="/crops/apple">Apple</a>: fruit set, size and finish</li>'
                   '<li><a href="/crops/potato">Potato</a> and <a href="/crops/cotton">cotton</a>: early growth and stress periods</li></ul>'
                   '<p>Tell us your crop, stage and what you see, and we will suggest a programme through the <a href="/enquiry">enquiry form</a>.</p>')]),
        ("The Immunity biostimulant range: one formula for each crop", [
          ("html", '<p>Gujarat Bio Organics makes the Immunity range of biostimulants at its own factory in Shihor, Bhavnagar. The "Special" formulas are each made for one crop; Immunity Gold is a general formula for any crop. Tap a pack to see what it is made for.</p>'
                   '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:12px;margin:1.2rem 0">' + BIO_RANGE_TILES + '</div>'
                   '<p class="note">Before you buy any pack, ask for its Schedule VI grade name. See the <a href="/products">full Immunity range</a>, or <a href="/where-to-buy">where to buy</a>.</p>')]),
        ("How to check a biostimulant before you buy", [
          "Ask for the Schedule VI grade name and check it against the label and the manufacturer's registration details.",
          "Read the composition: the active content should be stated as a percentage, not just a brand name.",
          "Look for clear use instructions for your crop and stage, and a batch number and date.",
          "For humic products, ask what the humic salt is, potassium or sodium, and how much sodium the product carries.",
          "Be careful of labels that promise a fixed yield increase or claim to cure pests and diseases. Honest suppliers talk about farmer experiences and conditions.",
          "Compare the price per useful dose, not per litre: a cheap product with a low active content can cost more per acre."]),
        ("For manufacturers, importers and brand owners", [
          ("html", '<p>If you are looking for a biostimulant manufacturer, private-label or export supply, see our business site: <a href="https://b2b.gujaratbio.com/biostimulants-manufacturer-india">biostimulants manufacturer in India</a>, <a href="https://b2b.gujaratbio.com/fco-schedule-vi-biostimulants">FCO Schedule VI biostimulants</a> and <a href="https://b2b.gujaratbio.com/resources/what-is-a-biostimulant">what is a biostimulant (technical note)</a>.</p>')])],
      faq=[("What are biostimulants in simple words?", "Biostimulants are products that help the plant, not feed it. They help the crop grow roots, use nutrients better and cope with stress such as heat, drought or salty soil."),
           ("What are examples of biostimulants?", "Seaweed extracts, humic and fulvic acids, amino acids and protein hydrolysates, and plant extracts are the most common examples in India. Some products also contain beneficial microorganisms."),
           ("Are biostimulants fertilizers?", "No. A fertilizer supplies nutrients. A biostimulant helps the plant use nutrients and handle stress. In India they fall under different parts of the Fertiliser (Control) Order."),
           ("Can biostimulants replace fertilizers?", "No. They help the crop use fertilizers better, so many growers use fertilizers more efficiently, but the crop still needs nutrients."),
           ("Are biostimulants organic?", "Many are made from natural materials such as seaweed, humus or plant protein, but not all. Check the label and the certification if you farm organically; see our guide to <a href=\"/guides/npop-allowed-restricted-prohibited-inputs\">NPOP allowed, restricted and prohibited inputs</a>."),
           ("Are biostimulants legal in India?", "Yes, when the product matches a grade listed in Schedule VI of the Fertiliser (Control) Order and the seller meets registration rules. Since 17 June 2025, provisional registrations are no longer valid."),
           ("How do I know if a biostimulant is approved?", "Ask the seller for the Schedule VI listing for that grade and check it on the Department of Agriculture and Farmers Welfare website."),
           ("When should I apply a biostimulant?", "At stress points: transplanting and early growth, flowering and fruit set, heat or cold spells, salty water, and recovery after disease or pest damage. Follow the label for each crop."),
           ("Do biostimulants really work?", "Results depend on the product, dose, crop, soil and weather. Trials show the clearest effects when a well-fed crop is under stress. Test on a small strip and leave an untreated strip to see for yourself."),
           ("What is the difference between a biostimulant and a biofertilizer?", "A biofertilizer is living microbes that help supply nutrients such as nitrogen or phosphorus. A biostimulant helps the plant use nutrients and handle stress. In India they have separate standards under the same order."),
           ("Can I mix biostimulants with pesticides or fertilizers?", "Many can be mixed, but not all. Follow the label, and do a small jar test before mixing a full tank."),
           ("Which is the best biostimulant?", "No single product is best. Choose by crop, stage and the problem you are trying to support, and make sure it is listed in Schedule VI.")]),
 dict(slug="why-yields-fall-on-old-land", title="Why Yields Fall on Old Farm Land, and How to Rebuild Soil",
      h1="Why yields fall on old land, and how to rebuild the soil",
      desc="Why the same land gives less every year even with more fertilizer, what tired soil looks like, and practical steps to rebuild soil health.",
      answer="When the same land is farmed hard for years with mostly chemical fertilizer, organic matter falls, soil life declines and the soil turns hard. Roots then struggle, and the crop uses fertilizer poorly. Adding organic matter and protecting soil life rebuilds it over seasons.",
      sections=[("Signs of tired soil", ["You need more fertilizer every year for the same yield.", "The soil is hard, cracks when dry and stays wet after rain.", "Few earthworms.", "Roots are short and shallow.", "A soil test shows low organic carbon."]),
                ("Why it happens", ["Crop residues are burned or removed, so little organic matter goes back.", "The same crop is grown year after year.", "Heavy tillage breaks soil structure.", "Salts build up from fertilizer and poor water."]),
                ("How to rebuild it", ["Return organic matter: compost, farmyard manure, crop residues and green manure.", "Rotate crops; include a legume where you can.", "Keep the soil covered with mulch or a crop.", "Use balanced fertilizer based on a soil test, not habit.", "Support soil life with organic inputs and biostimulants such as humic acid."])],
      faq=[("How long does it take to rebuild soil?", "Changes in structure and soil life start within one or two seasons; organic carbon builds slowly over several years."),
           ("What does organic carbon in a soil test mean?", "It measures organic matter in the soil. Low organic carbon usually means tired soil.")]),
 dict(slug="compost-and-humic-acid", title="Compost and Humic Acid: Why They Work Better Together",
      h1="Compost and humic acid: why they work better together",
      desc="How compost and humic acid each improve soil, why using them together helps, and how to make good compost on the farm.",
      answer="Compost feeds the soil with organic matter and living organisms. Humic acid improves soil structure and helps roots hold and take up nutrients. Together they help the soil keep water and nutrients near the roots, so fertilizer is not wasted.",
      sections=[("What compost does", ["Adds organic matter and nutrients slowly.", "Brings helpful microbes into the soil.", "Helps sandy soil hold water and heavy soil drain."]),
                ("What humic acid does", ["Helps soil particles group into crumbs, so air and water move better.", "Holds nutrients so they do not wash away.", "Helps roots take up nutrients."]),
                ("Making good compost", ["Mix green material (fresh leaves, manure) with dry material (straw, dry leaves).", "Keep the heap moist, like a squeezed sponge.", "Turn it every few weeks for air.", "It is ready when it is dark, crumbly and smells of earth."])],
      faq=[("Can I use humic acid without compost?", "Yes, but it works best in soil that also gets organic matter."),
           ("Is raw manure the same as compost?", "No. Raw manure can burn roots and spread weeds and disease; composting makes it safe and stable.")]),
 dict(slug="how-to-take-a-soil-sample", title="How to Take a Soil Sample for Testing: Step by Step",
      h1="How to take a soil sample for testing",
      desc="A step-by-step guide to taking a soil sample that gives an accurate soil test, and what to ask the lab to test.",
      answer="Take soil from 10 to 15 spots across the field at root depth, mix it well, and send about half a kilogram to a soil testing lab. A good sample gives an accurate test, and an accurate test tells you what your soil actually needs.",
      sections=[("Steps", ["Walk the field in a zig-zag and mark 10 to 15 spots. Avoid bunds, manure heaps, trees and wet patches.", "Scrape away surface litter.", "Dig a V-shaped hole to plough depth (about 15 cm; deeper for orchards).", "Take a thin slice from the side of the hole.", "Mix all slices in a clean bucket.", "Spread, remove stones and roots, and keep about half a kilogram.", "Put it in a clean bag with your name, field, crop and date."]),
                ("What to ask the lab to test", ["pH and EC (salts).", "Organic carbon.", "Nitrogen, phosphorus and potash.", "Micronutrients such as zinc, iron and boron."]),
                ("When to sample", ["Before sowing or planting, or after harvest.", "Every two to three years for the same field.", "Separately for parts of the field that look different."])],
      faq=[("Where can I get my soil tested?", "Government soil testing labs, Krishi Vigyan Kendras and private labs test soil. The Soil Health Card scheme also offers testing."),
           ("Should I sample each field separately?", "Yes. Fields with different soil, crop history or yield should be sampled separately.")]),
 dict(slug="how-to-start-composting", title="How to Start Composting: Pit, Heap or Bin, Step by Step",
      h1="How to start composting on a farm or at home: pit, heap or bin, step by step",
      desc="A simple guide to start composting: what to put in, the right mix, water and turning, how to know it is ready, and common mistakes.",
      answer="To start composting, mix dry brown material (straw, dry leaves, crop residue) with green material (kitchen waste, fresh plant waste, cow dung) in roughly two to three parts brown to one part green. Keep it as damp as a squeezed sponge, turn it every one to two weeks, and expect dark, crumbly compost in about two to three months.",
      sections=[
       ("Choose a place and a method", [
         "Heap: the easiest for a farm. Make a pile at least one metre wide and one metre high on level ground, in shade if possible.",
         "Pit: good in dry areas because it loses less water. Keep it shallow so air can still reach the material, and protect it from waterlogging in the rains.",
         "Bin or drum: suits a home or terrace. Use a container with holes for air and a lid to keep rain out.",
         "Keep any compost site away from your drinking water source and out of the path of rain runoff."]),
       ("What to put in, and what to leave out", [
         "Brown (dry, carbon-rich): straw, dry leaves, sugarcane trash, cotton stalks, sawdust in small amounts, paper and cardboard torn up.",
         "Green (fresh, nitrogen-rich): vegetable and fruit waste, fresh weeds without seeds, grass clippings, cow dung, goat or poultry manure.",
         "Leave out: meat, fish, oily food and dairy (smell and pests), diseased plants, weeds that have gone to seed, plastic, and treated wood.",
         "Chop or break big stalks into short pieces. Small pieces break down faster."]),
       ("Build the heap in layers", [
         "Start with a loose layer of coarse brown material at the bottom so air and extra water can pass.",
         "Add a layer of green material, then a layer of brown. Repeat. A rough guide is two to three parts brown to one part green by volume.",
         "Sprinkle water on each layer as you build. The material should feel as damp as a wrung-out sponge: not dripping, not dry.",
         "A few handfuls of finished compost or garden soil between layers help start the process.",
         "Cover the top with straw, a sack or a sheet so it does not dry out or get soaked by rain."]),
       ("Water and turning", [
         "Check the moisture every week. If it feels dry, sprinkle water. If it is soggy and smells sour, mix in dry brown material and turn it.",
         "Turn the heap every one to two weeks, moving the outside to the middle. This brings in air, and air is what keeps compost from turning smelly.",
         "A working heap warms up in the first week or two. If it stays cold, it usually needs more green material, more water, or a bigger pile."]),
       ("How to know it is ready", [
         "Ready compost is dark brown, crumbly and smells like fresh soil.",
         "You can no longer recognise most of what you put in, apart from a few woody bits that can go back into the next heap.",
         "The heap has stopped heating up after turning.",
         "Timing depends on the weather, the mix and how often you turn it. Two to three months is common; cold weather or a dry, unturned heap takes longer."]),
       ("Common mistakes", [
         "Too much green material: the heap turns wet and smelly. Add dry brown material.",
         "Too dry: nothing breaks down. Add water and turn.",
         "Never turning it: it rots without air and takes much longer.",
         "Adding diseased plant material or seeding weeds, which can carry problems into the field.",
         "Using half-finished compost on young seedlings. Let it mature first."]),
       ("Using finished compost", [
         "Mix it into the soil before planting, or spread it around trees and plants and cover with mulch.",
         "Use it as part of your soil plan, not instead of a soil test. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.",
         "To understand how compost and humic acid work together, read <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>.",
         "For a farm-scale, no-nonsense walkthrough, see <a href=\"/articles/the-black-gold-masterclass-a-farmer-s-no-nonsense\">how to make good compost on the farm</a>."])],
      faq=[
       ("How long does composting take?", "Often two to three months with a good mix and regular turning. It can take longer in cold weather or if the heap is dry or never turned."),
       ("Why does my compost smell bad?", "Usually it is too wet or has too much green material and not enough air. Mix in dry brown material and turn the heap."),
       ("Can I compost kitchen waste at home?", "Yes. Use vegetable and fruit waste with dry leaves or paper, keep out meat, fish, oil and dairy, and use a bin with a lid and air holes."),
       ("Is cow dung necessary?", "No. It helps as a green, nitrogen-rich ingredient, but fresh plant waste or kitchen waste can do the same job."),
       ("Can compost replace fertilizer?", "Compost adds organic matter and some nutrients slowly. How much of your crop's needs it covers depends on your soil and crop, so check with a soil test.")]),
]
