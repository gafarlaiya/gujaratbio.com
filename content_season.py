# Season guides (November 2026): DAP shortage, potato blight, mango flowering, high density Kesar.
# Kept separate so the seasonal set is easy to review. Doses here are fertilizer nutrient arithmetic
# (published by Punjab Agricultural University), never product doses.
_T = lambda rows, head: ('<div class="tablewrap"><table class="packs"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
                         + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

SEASON_GUIDES = [
 dict(slug="dap-shortage-what-to-use-instead", date="2026-11-18",
      title="DAP Shortage: What to Use Instead of DAP for Wheat and Potato",
      h1="DAP shortage: what to use instead of DAP for wheat, potato and other rabi crops",
      desc="No DAP at the shop? How many bags of SSP, 12:32:16 or 10:26:26 equal one DAP bag, how to adjust urea and potash, and how to need less DAP every year.",
      answer="If DAP is not available, the crop needs the same phosphorus from another bag. About 3 bags of SSP, 1.5 bags of NPK 12:32:16 or 1.8 bags of NPK 10:26:26 give the phosphorus of one 50 kg DAP bag. With SSP or TSP, add about 20 kg of urea for the nitrogen DAP would have given. Put the phosphorus in at sowing, near the seed.",
      sections=[
       ("What one bag of DAP actually gives your crop", [
         ("html", "<p>DAP is 18% nitrogen and 46% phosphorus (as P<sub>2</sub>O<sub>5</sub>). So one 50 kg bag gives about 9 kg of nitrogen and 23 kg of phosphorus. The crop does not need DAP; it needs those 23 kg of phosphorus at sowing and the nitrogen over the season. Any bag that supplies them does the same job.</p>")]),
       ("How many bags equal one DAP bag", [
         ("html", _T([
           ["SSP (single super phosphate, 16% P)", "About 3 bags (around 145 kg)", "Add about 20 kg urea for the missing nitrogen. SSP also gives sulphur and calcium, which oilseeds, pulses and potato use well."],
           ["NPK 12:32:16", "About 1.5 bags (around 72 kg)", "Nitrogen is almost the same as DAP. It also gives about 11 kg potash, so reduce MOP by about 20 kg."],
           ["NPK 10:26:26", "About 1.8 bags (around 88 kg)", "Nitrogen is almost the same. It also gives about 23 kg potash, so reduce MOP by about 38 kg."],
           ["TSP (triple super phosphate, 46% P)", "1 bag", "No nitrogen. Add about 20 kg urea. Often hard to find."],
           ["20:20:0:13 (ammonium phosphate sulphate)", "About 2.3 bags (around 115 kg)", "Gives much more nitrogen than DAP (about 23 kg). Cut your later urea by about 30 kg. Also gives sulphur."]],
           ["Instead of 1 bag DAP", "How much", "What to change"]) +
          '<p class="note">Phosphorus figures and bag counts as published by Punjab Agricultural University; urea and potash adjustments are simple arithmetic from the grade on the bag (urea 46% N, MOP 60% K<sub>2</sub>O). Your crop\'s total need still comes from a soil test or your crop recommendation.</p>')]),
       ("Rules that matter more than the bag", [
         "Apply phosphorus at sowing or planting, in the furrow or near the seed. Phosphorus barely moves in soil; spread on top later, most of it never reaches the roots.",
         "Do not cut phosphorus to zero on soil that tested low. Wheat roots and young potato plants need it in the first weeks.",
         "If you switch to NPK grades, count the potash and nitrogen in them so you do not pay twice for the same nutrient.",
         "SSP is bulky. Three bags per DAP bag means more carrying cost, but SSP is often available when DAP is not.",
         "Mixing SSP with urea just before application is fine; do not store the mixture for days, it becomes sticky."]),
       ("How to need less DAP every year", [
         "Get a soil test. Many fields in Gujarat already have medium to high phosphorus from years of DAP; such fields often need far less. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.",
         "Place, do not broadcast. Phosphorus placed near the seed is used better than the same amount spread over the field.",
         "Feed the soil. Compost and well-rotted farmyard manure release phosphorus slowly and keep it in a form roots can use. See <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>.",
         "Use phosphate solubilising bacteria (PSB). They free phosphorus that is already locked in your soil. They work alongside fertilizer, not as a full replacement. See <a href=\"/products/immunity-psb\">Immunity PSB</a>.",
         "Keep the roots strong. A crop with a large, healthy root system reaches more of the phosphorus in the soil. See <a href=\"/guides/humic-acid-and-root-zone-development\">humic acid and the root zone</a>."]),
       ("Crop notes for this rabi", [
         "<strong>Wheat:</strong> SSP or 12:32:16 at sowing works well; keep the first urea dose at crown root stage as usual. See the <a href=\"/crops/cereals\">wheat and cereals guide</a>.",
         "<strong>Potato:</strong> potato needs a lot of phosphorus and potash at planting, so 12:32:16 or 10:26:26 often suits it better than SSP alone. See the <a href=\"/knowledge/potato-fertilizer-schedule\">potato fertilizer schedule</a>.",
         "<strong>Gram, mustard and other oilseeds and pulses:</strong> SSP is a good choice because of its sulphur. Rhizobium on gram seed adds nitrogen from the air. See <a href=\"/crops/pulses\">pulses</a>.",
         "<strong>Cumin:</strong> keep the basal dose moderate and balanced; heavy nitrogen makes cumin soft and wilt-prone. See <a href=\"/crops/cumin\">cumin</a>."]),
       ("Do not pay more than the printed price", [
         "The maximum retail price is printed on every subsidised bag. For DAP it is ₹1,350 per 50 kg bag.",
         "Always take a bill. Without a bill you cannot complain, and you cannot be sure the bag is genuine.",
         "If a dealer refuses to sell without a bill, asks above the printed price, or forces you to buy another product with DAP, report it to your taluka or district agriculture officer.",
         "Buy only what you need for this season. Panic buying is what empties the shops for your neighbours."])],
      faq=[("What can I use instead of DAP for wheat?", "About 3 bags of SSP plus about 20 kg of urea, or about 1.5 bags of NPK 12:32:16, give the phosphorus and nitrogen of one bag of DAP. Apply it at sowing."),
           ("How many bags of SSP equal one bag of DAP?", "About 3 bags of SSP give the phosphorus of one bag of DAP. SSP has no nitrogen, so add about 20 kg of urea."),
           ("Is SSP better than DAP?", "For phosphorus alone, DAP is more concentrated. SSP also gives sulphur and calcium, which helps oilseeds, pulses and potato. For the crop, the right amount of phosphorus matters more than which bag it came from."),
           ("Can I use NPK 12:32:16 instead of DAP?", "Yes. About 1.5 bags of 12:32:16 give the phosphorus of one DAP bag and nearly the same nitrogen. It also gives potash, so reduce your MOP."),
           ("Can I skip phosphorus this year?", "Only if a soil test shows your field is high in phosphorus. On low or medium soils, skipping it usually costs yield."),
           ("Can PSB replace DAP completely?", "No. PSB frees phosphorus that is already in the soil and helps the crop use fertilizer better, so many growers can use less. It does not add new phosphorus."),
           ("What is the price of DAP in 2026?", "The printed maximum retail price for a 50 kg bag of DAP is ₹1,350. Do not pay more, and always take a bill.")]),

 dict(slug="potato-early-blight-vs-late-blight", date="2026-11-18",
      title="Potato Early Blight vs Late Blight: How to Tell Them Apart",
      h1="Potato early blight vs late blight: how to tell them apart and what to do",
      desc="How to tell early blight from late blight on potato leaves, the weather that brings each one, and why late blight needs action before you see it.",
      answer="Early blight makes dry brown spots with rings like a target, first on old lower leaves, and spreads slowly in warm weather. Late blight makes dark, wet-looking patches with white mould underneath, can start anywhere on the plant, and can kill a field within a week in cool, foggy, humid weather. Late blight must be prevented before it appears.",
      sections=[
       ("The difference at a glance", [
         ("html", _T([
           ["Cause", "A fungus (Alternaria solani)", "A water mould (Phytophthora infestans)"],
           ["Where it starts", "Old, lower leaves first", "Any leaf, often the top and middle"],
           ["What the spot looks like", "Dry, brown to black, with rings like a target, often with a yellow edge", "Pale green to dark brown, wet-looking, spreads without a clear border"],
           ["Under the leaf", "No white growth", "White, cottony mould at the edge of the spot on humid mornings"],
           ["Weather", "Warm days, dew, and plants under stress", "Cool, cloudy, foggy, humid weather, light rain"],
           ["Speed", "Slow, over weeks", "Fast: a field can collapse in 7 to 10 days"],
           ["Stems and tubers", "Stems rarely; tubers get small dark sunken spots", "Dark stem lesions; tubers get reddish-brown rot under the skin"],
           ["Smell", "None", "A rotten smell in a badly hit field"]],
           ["", "Early blight", "Late blight"]))]),
       ("Why late blight is the one to fear in Gujarat", [
         ("html", "<p>In north Gujarat and other potato belts, late blight comes with the cold, foggy spells of December and January, when nights are cool and leaves stay wet for long hours. It is the disease behind the Irish famine of the 1840s, and it is still the most damaging potato disease in the world. Once you see the spots on many plants, the field has already been infected for days.</p>")]),
       ("What to do about late blight", [
         "Plant healthy, certified seed. Infected seed tubers carry the disease into the field.",
         "Watch the weather. When cool, foggy or drizzly days are forecast, protect the crop before the spell, not after. Ask your agriculture department or KVK for blight forecasts in your district.",
         "Protective sprays must cover the leaves before infection. Use only products recommended for potato late blight by your state university, at the label dose, and rotate groups as advised.",
         "Avoid evening irrigation in foggy weather, so leaves do not stay wet all night.",
         "Earth up well so tubers stay covered and spores washing down do not reach them.",
         "Remove and bury the first infected plants you find; do not leave them in the field or on the bund.",
         "If the haulm is badly hit late in the season, cut it and wait about two weeks before digging, so tubers are not infected at harvest."]),
       ("What to do about early blight", [
         "Early blight attacks weak plants. Balanced nutrition, enough potash and steady irrigation keep it in check.",
         "Remove the lowest infected leaves where practical, and keep the field free of potato and tomato volunteers.",
         "Spray only when spots climb from the lower leaves to the middle of the plant, with a product recommended for potato by your state university, at the label dose.",
         "Rotate potato with wheat or other non-host crops; do not follow potato with tomato or brinjal."]),
       ("Healthy leaves mean bigger potatoes", [
         ("html", '<p>Leaves are the factory that fills the tubers. Every leaf lost to blight during bulking means smaller potatoes. See <a href="/crop-problems/potato-small-tubers">why potatoes are small, or too few</a> and the <a href="/crops/potato">potato crop guide</a>.</p>')])],
      faq=[("How can I tell early blight from late blight?", "Early blight makes dry brown spots with target-like rings on older leaves. Late blight makes dark, wet-looking patches with white mould under the leaf in humid weather, and spreads very fast."),
           ("Which is more dangerous, early or late blight?", "Late blight. In cool, foggy weather it can destroy a field in about a week. Early blight spreads slowly and mostly hits stressed plants."),
           ("When does late blight attack potato in Gujarat?", "Mostly during cold, foggy, humid spells in December and January, when leaves stay wet for long hours."),
           ("Can late blight be cured after it appears?", "Infected leaves cannot be cured. Sprays protect the healthy leaves, which is why they must go on before or at the very start of an outbreak."),
           ("Does blight affect the tubers?", "Late blight causes a reddish-brown rot in tubers, and infected tubers rot in storage. Early blight causes small dark sunken spots.")]),

 dict(slug="mango-flowering-care", date="2026-11-18",
      title="Mango Flowering Spray Schedule and Care: Kesar, Nov to Fruit Set",
      h1="Mango flowering care and spray schedule: more flowers, protected, from November to fruit set",
      desc="A stage-by-stage mango flowering spray schedule for Kesar: what to do from November to fruit set, hopper and mildew timing, and paclobutrazol facts.",
      answer="A mango tree flowers on shoots that matured after the last harvest, after a dry, cool spell. From November, hold back irrigation and nitrogen, keep the canopy open, and watch for hoppers. When panicles appear, protect them from hoppers and powdery mildew before the flowers open. Do not spray at full bloom, so that bees and flies can pollinate.",
      sections=[
       ("How a mango tree decides to flower", [
         ("html", "<p>Flowers come at the tips of shoots that grew after harvest and have had time to mature, usually several months. In winter, cool nights and dry soil stop new leafy growth and tell those mature tips to make flowers instead. If the tree gets water and nitrogen now, it often pushes new leaves instead of flowers, and the season is lost. This is why the work for flowering really starts at harvest, with pruning and feeding in June and July, and why a heavy crop one year often means few flowers the next. See <a href=\"/crop-problems/mango-alternate-bearing\">alternate bearing in mango</a>.</p>")]),
       ("Month by month, November to fruit set", [
         ("html", _T([
           ["November", "Mature shoots, no new flush", "Stop or reduce irrigation. No nitrogen. Clear weeds. Check bark and leaves for hoppers."],
           ["December", "Buds swell; in south Gujarat panicles may begin", "Prune dense, crossing branches lightly to open the canopy. Keep the soil dry. Watch for hoppers on new panicles."],
           ["Panicle emergence (Dec to Feb)", "Panicles push out and lengthen", "First protection against hoppers and powdery mildew, before flowers open."],
           ["About 2 to 3 weeks later", "Panicles fully grown, flowers about to open", "Second protection, if hoppers or mildew are present."],
           ["Full bloom", "Flowers open", "No sprays. Let bees and flies work."],
           ["Fruit set (pea size)", "Small fruits hold", "Restart light, regular irrigation. Watch for hoppers again. See fruit drop."]],
           ["When", "What the tree is doing", "What growers do"]) +
          '<p class="note">Timing shifts with location and weather: south Gujarat often flowers earlier than Saurashtra and Kutch, and a warm winter delays flowering.</p>')]),
       ("Mango flowering spray schedule, stage by stage", [
         ("html", "<p>There is no single magic flowering spray. Each stage has one job, and most orchards need only two or three well-timed rounds. The options below are those listed in the Government of India's integrated pest management package for mango.</p>" + _T([
           ["November to December, before panicles", "Mature the shoots, stop leafy flush", "Usually no spray is needed. Correct zinc or boron only if a leaf or soil test shows a shortage (zinc sulphate, borax)."],
           ["Panicle emergence", "Protect from hoppers and powdery mildew", "Hoppers: imidacloprid, buprofezin, lambda-cyhalothrin or deltamethrin; biological: Beauveria bassiana or Metarhizium anisopliae. Powdery mildew: wettable sulphur, hexaconazole, penconazole or azoxystrobin."],
           ["Cloudy, humid or drizzly spell", "Protect panicles from blossom blight (anthracnose)", "Copper oxychloride or azoxystrobin."],
           ["2 to 3 weeks later, before flowers open", "Second round, only if hoppers or mildew are present", "Use a different chemical group from the first round."],
           ["Full bloom", "Pollination", "No sprays."],
           ["Pea stage", "Hold fruit, prevent black tip", "Borax at pea stage, as in the IPM package; water at regular intervals. Ask your KVK before any fruit-drop growth regulator."]],
           ["Stage", "Job", "Options listed for mango"]) +
          '<p class="note">We do not print doses for the sprays in this table. The right dose depends on the product\'s strength, its formulation and the size of the tree, and doses copied from the internet are often wrong. Use the dose on the label of the product you buy, registered for mango, or your state agricultural university\'s recommendation.</p>'),
         "Spray in the early morning or evening, never in the midday heat.",
         "Mix at most one insecticide and one fungicide in a tank, and only if the labels say they mix.",
         "Rotate chemical groups between rounds so hoppers and mildew do not become resistant.",
         "Cover the whole panicle and the inner canopy; hoppers hide inside."]),
       ("Does potassium nitrate increase mango flowering?", [
         ("html", "<p>Potassium nitrate sprays are best known from warm tropical mango areas, where winters are not cold enough to trigger flowering. In Gujarat, where cool winter nights already do that job, results are mixed, and it is not part of the national IPM package for mango. It cannot make immature shoots flower. If you want to try it, follow your state university's recommendation, spray a few trees, and keep a few unsprayed to compare.</p>")]),
       ("Mango hoppers: the biggest threat at flowering", [
         "Hoppers are small, wedge-shaped insects that jump with a clicking sound when you tap a branch. They suck sap from panicles, so flowers dry and drop.",
         "Their sticky honeydew grows black sooty mould on leaves and panicles.",
         "Before panicles appear, they hide in bark cracks and the dense canopy. An open canopy and clean orchard floor reduce them.",
         "Protect at panicle emergence and again before the flowers open, with a product recommended for mango by your state university, at the label dose. Mixing many chemicals in one tank does not work better.",
         "Biological options include Beauveria bassiana or Metarhizium anisopliae, as listed in the government IPM package for mango.",
         ("html", '<p>To check panicles quickly, see the shake test in <a href="/crop-problems/mango-fruit-drop">mango fruit drop</a>.</p>')]),
       ("Powdery mildew on mango flowers", [
         "A white, powdery coating on panicles, flowers and young fruit. Affected flowers dry and fall.",
         "It spreads in cool nights with mist, fog or light rain during flowering, exactly the weather of many Gujarat winters.",
         "Protect at panicle emergence, before the coating appears, with a sulphur-based or other product recommended for mango powdery mildew, at the label dose.",
         "Remove malformed and badly infected panicles; the fungus survives in dormant buds and old infected tissue."]),
       ("Paclobutrazol: an honest look", [
         ("html", "<p>Paclobutrazol is a growth regulator applied to the soil to slow leafy growth and bring flowering in a year the tree would otherwise rest. Many orchards use it, and it can work. But it is not a tonic, and it does not replace a healthy tree.</p>"),
         "It stays in the soil for a long time. Repeated, heavy yearly use can build up residues.",
         "Growers and studies report over-compact panicles, very short shoots and small leaves where it is overused, and trees that weaken over years.",
         "It only redirects the tree's reserves. A tree that is underfed or carrying a disease load will flower, then struggle to hold fruit.",
         "If you use it, follow your state university's recommendation for dose and timing, base the dose on canopy size, and do not use it every year on young or weak trees."]),
       ("Mistakes that cost flowers", [
         "Irrigating in November and December. The tree flushes leaves instead of flowers.",
         "Urea or other nitrogen before flowering. Same result.",
         "Spraying at full bloom. It drives away pollinators and can burn flowers.",
         "Waiting for hoppers to be everywhere before acting.",
         "Heavy pruning in winter. Heavy pruning belongs right after harvest; winter pruning should be light.",
         "Expecting a young, shaded or crowded tree to flower like a mature, open one."]),
       ("Where biostimulants fit", [
         ("html", '<p>Seaweed and amino acid based products are used at panicle emergence and fruit set to help trees cope with cold, fog and heat stress. They work alongside good water, nutrition and protection, not instead of them. <a href="/products/immunity-mango-special">Immunity Mango Special</a> is made for mango; ask us which stage suits your orchard. See also the full <a href="/crops/mango">mango crop guide</a>.</p>')])],
      faq=[("What is the best spray for mango flowering?", "There is no single best spray. At panicle emergence, protect against hoppers and powdery mildew, repeat only if needed before flowers open, and do not spray at full bloom. Use products registered for mango at the label dose."),
           ("Does potassium nitrate spray increase mango flowering?", "It is best known from warm tropical areas. In Gujarat's cooler winters results are mixed. It cannot make immature shoots flower. Test it on a few trees first."),
           ("Can I spray mango trees during flowering?", "Not at full bloom. Spray at panicle emergence and before flowers open. Spraying open flowers harms bees and flies and can burn the flowers."),
           ("Why is my mango tree not flowering?", "Common causes are shoots that came too late to mature, water or nitrogen in winter, a warm winter, a heavy crop last year, or a young, shaded or crowded tree."),
           ("How can I increase flowering in Kesar mango?", "Prune and feed the tree right after harvest so new shoots mature, then keep it dry and without nitrogen from November until panicles appear. A healthy, unstressed tree with mature shoots flowers best."),
           ("Should I irrigate mango trees before flowering?", "No. Hold back irrigation from about November until panicles have emerged. Water now pushes new leaves instead of flowers. Restart light irrigation from fruit set."),
           ("When should I spray mango before flowering?", "At panicle emergence, against hoppers and powdery mildew, and if needed again about 2 to 3 weeks later before the flowers open. Never at full bloom."),
           ("How do I control mango hoppers during flowering?", "Keep the canopy open and the orchard clean, protect panicles at emergence and before flowers open with a recommended product, and do not spray at full bloom."),
           ("What causes white powder on mango flowers?", "Powdery mildew, a fungus that spreads in cool nights with fog or mist. Protect panicles at emergence, before the powder appears."),
           ("Is paclobutrazol harmful to mango trees?", "Used at the recommended dose it can help an off-year tree flower. Heavy, repeated yearly use can leave soil residues and weaken trees. It does not replace good feeding and care."),
           ("Why is my mango tree giving new leaves instead of flowers?", "Usually water, nitrogen or warm weather during winter. It can also mean the shoots were too young to flower.")]),

 dict(slug="high-density-kesar-mango", date="2026-11-18",
      title="High Density Kesar Mango: Spacing, Pruning and Planning",
      h1="High density Kesar mango: spacing, pruning and what to plan before you plant",
      desc="Common spacings for high density Kesar mango in Gujarat, why close planting fails without yearly pruning, and the July pruning window.",
      answer="Most new Kesar orchards in Gujarat are planted at 5 x 5 m, and some at 5 x 2.5 m. Closer spacing gives more fruit per acre in the early years, but only if you prune every year to keep each tree small. Without that commitment, close-planted Kesar becomes crowded and yields fall.",
      sections=[
       ("Common spacings", [
         ("html", _T([
           ["10 x 10 m (traditional)", "About 40", "Large trees, slow to full yield, little pruning"],
           ["5 x 5 m (high density)", "About 160", "The common choice for new Kesar orchards"],
           ["5 x 2.5 m (closer)", "About 320", "Needs yearly pruning without fail"],
           ["3 x 2 m (ultra high density)", "About 670", "Under research for Kesar; no university recommendation yet"]],
           ["Spacing", "Trees per acre", "What it means"]) +
          '<p class="note">Trees per acre are rounded arithmetic (1 acre = about 4,047 m<sup>2</sup>). Navsari Agricultural University began a trial of very close spacing with Kesar in 2025; results are not yet out.</p>')]),
       ("Why close planting fails for many growers", [
         "Kesar is a vigorous tree. Left alone, neighbouring canopies touch within a few years.",
         "Crowded trees shade each other, flower less inside the canopy, and hold hoppers and mildew.",
         "Heavy pruning to recover a crowded orchard then cuts yield for a season or more.",
         "Researchers at Navsari Agricultural University note that earlier attempts at closer Kesar planting failed from overcrowding and excess pruning; growers who succeed commit to pruning every year."]),
       ("The yearly pruning window", [
         ("html", "<p>Prune right after harvest, so new shoots have time to mature before winter. A Navsari Agricultural University study on high density Kesar found that pruning in the first fortnight of July, cutting back about 25 cm of the shoots, gave better fruit set and yield than later pruning or no pruning. Pruning in winter, close to flowering, removes the shoots that would have flowered.</p>")]),
       ("What to plan before planting", [
         "Water: drip irrigation is close to essential for high density, to control water before flowering and feed through the season.",
         "Labour: yearly pruning of every tree, plus closer spraying and harvesting work.",
         "Soil: deep, well-drained land. Kesar does poorly where water stands after rain.",
         "Plants: grafts from a known, healthy mother orchard.",
         "Training: shape each young tree with a short trunk and open centre from the first year.",
         "Patience: high density brings fruit per acre earlier, but no spacing makes an unfed tree productive."]),
       ("Related guides", [
         ("html", '<p><a href="/guides/mango-flowering-care">Mango flowering care</a>, <a href="/crop-problems/mango-alternate-bearing">alternate bearing</a>, <a href="/crop-problems/mango-fruit-drop">fruit drop</a> and the <a href="/crops/mango">mango crop guide</a>.</p>')])],
      faq=[("What is the best spacing for high density Kesar mango?", "5 x 5 m is the most common for new Kesar orchards in Gujarat. 5 x 2.5 m is used by growers who prune every year. Closer spacings are still being researched."),
           ("How many Kesar mango plants per acre in high density?", "About 160 at 5 x 5 m and about 320 at 5 x 2.5 m."),
           ("When should I prune high density mango?", "Right after harvest. A Navsari Agricultural University study found the first fortnight of July best for high density Kesar."),
           ("Is high density mango profitable?", "It can bring fruit per acre earlier, but only with drip irrigation and yearly pruning. Without them, crowded trees yield less.")]),
]

SEASON_GUIDES += [
 dict(slug="sugarcane-ratoon-management", date="2026-11-18",
      title="Sugarcane Ratoon Management After Harvest: Step by Step",
      h1="Sugarcane ratoon management after harvest: the first 45 days decide the crop",
      desc="What to do in the weeks after cutting sugarcane so the ratoon sprouts evenly: stubble shaving, trash, gap filling, loosening the soil, water and feeding.",
      answer="A good ratoon is made in the first four to six weeks after harvest. Cut stubble at ground level, spread the trash between rows instead of burning it, loosen the soil beside the rows, irrigate, fill gaps early with pre-sprouted settlings, and feed the ratoon a little more nitrogen than the plant crop got.",
      sections=[
       ("Why ratoons fall behind", [
         "Stubble left high sprouts from upper buds, which give weak, shallow-rooted shoots that lodge later.",
         "Gaps from the plant crop stay gaps, and grow with every ratoon.",
         "The soil between rows is hard and packed after a year of traffic and harvest.",
         "Burnt trash leaves the soil bare, dry and short of organic matter.",
         "Cane cut in the coldest weeks sprouts slowly; buds wait for warmth."]),
       ("Step by step after the last cane is cut", [
         ("html", _T([
           ["Day 0 to 3", "Stubble shaving", "Cut any stubble left above ground with a sharp tool, at or just below soil level, so new shoots come from the lower buds."],
           ["Day 0 to 7", "Trash, not fire", "Spread the dry leaves between the rows as mulch. Pull it off the row itself so shoots are not smothered."],
           ["Week 1", "Loosen the sides (off-barring)", "Loosen the soil on both sides of the row with a plough or cultivator. This cuts old roots and lets new roots and water in."],
           ["Week 1", "First irrigation", "Irrigate soon after shaving and loosening. Dry soil after harvest is a common reason for poor sprouting."],
           ["Week 1 to 2", "Basal feeding", "Apply the basal dose for the ratoon near the row. Ratoons need more nitrogen than the plant crop."],
           ["Week 3 to 5", "Gap filling", "Walk the rows. Fill gaps longer than about 60 cm with pre-sprouted settlings from a nursery or polybags, and water them in."],
           ["Day 45 onward", "Second feeding and weeding", "Second nitrogen dose and weeding; then follow your normal tillering-stage care."]],
           ["When", "Job", "How"]) +
          '<p class="note">Timings are a general guide; follow your state university or sugar factory recommendation for doses.</p>')]),
       ("Why trash is worth more than the fire", [
         ("html", "<p>A hectare of sugarcane leaves several tonnes of dry trash. Burnt, it is gone in an hour. Spread between rows, it keeps moisture in, keeps weeds down, protects soil life, and slowly returns organic matter. Many growers speed it up with a trash decomposer culture and a little water. If you must remove some trash, do not burn the rest on the field.</p>")]),
       ("Feeding the ratoon", [
         "A ratoon grows from an old root system in packed soil, so it needs more nitrogen than the plant crop. Follow the ratoon dose in your state or factory recommendation.",
         "Put fertilizer close to the row after loosening the soil, not on top of the trash.",
         "Acetobacter and other nitrogen-fixing bacteria can support the ratoon's nitrogen supply alongside fertilizer. See <a href=\"/products/immunity-acetobacter\">Immunity Acetobacter</a>.",
         "Organic matter and a living soil help the old stubble root again. See <a href=\"/products/immunity-sugarcane-special\">Immunity Sugarcane Special</a> and the <a href=\"/crops/sugarcane\">sugarcane crop guide</a>."]),
       ("How many ratoons to keep", [
         "Keep a ratoon only when the plant crop was healthy and gaps are few.",
         "If more than about a fifth of the row is gaps, or red rot, wilt or smut was serious, replant instead.",
         "Most growers in Gujarat keep one or two ratoons. Each ratoon is cheaper to grow but usually yields less, unless managed well."]),
       ("Related", [
         ("html", '<p><a href="/guides/how-to-increase-sugarcane-tillers">How to increase sugarcane tillers</a> and <a href="/crop-problems/sugarcane-poor-germination">sugarcane poor germination and gaps</a>.</p>')])],
      faq=[("What should I do after harvesting sugarcane for a ratoon?", "Shave stubble to ground level, spread the trash between rows, loosen the soil beside the rows, irrigate, apply the ratoon basal dose, and fill gaps within about a month."),
           ("Should I burn sugarcane trash?", "No. Spread it between rows as mulch. It keeps moisture, controls weeds and returns organic matter. Burning wastes it and leaves the soil bare."),
           ("When should gaps be filled in a ratoon?", "Within about three to five weeks of harvest, with pre-sprouted settlings, so they keep pace with the ratoon."),
           ("Does a ratoon need more fertilizer?", "It needs more nitrogen than the plant crop, because it grows from an old root system in packed soil. Follow your state or factory recommendation."),
           ("Why is my ratoon sprouting poorly?", "Common reasons are high stubble, dry soil after harvest, hard packed soil, burnt trash, cold weather at harvest, or gaps left from the plant crop.")]),

 dict(slug="how-to-increase-sugarcane-tillers", date="2026-11-18",
      title="How to Increase Sugarcane Tillers, and Keep Them Alive",
      h1="Sugarcane tillers: how to increase them, and why only some become cane",
      desc="When sugarcane tillers form, what makes a clump tiller well, why many tillers die before harvest, and what growers can do to end up with more millable cane.",
      answer="Sugarcane tillers form mostly in the first three to four months after planting or ratooning. Light reaching the base of the plant, steady moisture, enough nitrogen and loose, airy soil make more tillers. Many tillers die later; the aim is not the most tillers but the most strong tillers that survive to harvest.",
      sections=[
       ("How tillering works", [
         ("html", "<p>Each bud that sprouts gives a mother shoot. From its underground nodes come the tillers, then tillers of tillers. Tillering peaks around three to four months after planting. After that the canopy closes, the clump competes for light, and the weakest, latest tillers die. Only the earlier, thicker tillers usually grow into millable cane.</p>")]),
       ("What makes a clump tiller well", [
         "Light at the base. Wide rows and early weed control let light reach the soil, which wakes up tiller buds.",
         "Steady moisture. Long dry gaps in the tillering months cut tiller numbers.",
         "Nitrogen on time. Split nitrogen so enough is there during the tillering months, not all at once.",
         "Loose, airy soil around the clump. Hard or waterlogged soil gives few, weak tillers.",
         "Healthy setts and an even start. Gaps and late shoots never catch up."]),
       ("What to avoid", [
         "Earthing up too early. Full earthing up stops new tillers, so it is done after tillering, not during it.",
         "Weeds in the first three months, which steal light and nitrogen exactly when tillers form.",
         "Heavy late nitrogen after tillering, which pushes late tillers that die anyway.",
         "Very close planting, which shades the base and raises tiller death."]),
       ("Count your tillers", [
         "Around 90 to 100 days, count shoots per clump on a few metres of row in good and weak patches.",
         "A low count in one patch usually points to gaps, dry or hard soil, or weeds there.",
         "Record it in your farm diary, so you can compare this crop with the next. The Hariyo app has a tiller count for each field.",
         "If counts are low across the field, ask us with photos and your planting date."]),
       ("Where biological inputs fit", [
         ("html", '<p>Nitrogen-fixing bacteria such as Acetobacter and a living, organic soil support steady growth in the tillering months, alongside fertilizer. See <a href="/products/immunity-sugarcane-special">Immunity Sugarcane Special</a>, <a href="/guides/sugarcane-ratoon-management">sugarcane ratoon management</a> and the <a href="/crops/sugarcane">sugarcane crop guide</a>.</p>')])],
      faq=[("When does sugarcane tillering happen?", "Mostly in the first three to four months after planting or ratooning, peaking around three to four months."),
           ("How can I increase tillers in sugarcane?", "Control weeds early, keep moisture steady, give nitrogen on time during the tillering months, keep the soil loose and let light reach the base. Do not earth up fully until tillering is over."),
           ("Why do sugarcane tillers die?", "After the canopy closes, late and weak tillers lose the competition for light, water and nutrients. Some tiller death is normal."),
           ("Does earthing up stop tillering?", "Yes. Full earthing up covers the tiller buds, so it is done after the tillering phase.")]),

 dict(slug="salty-borewell-water-for-crops", date="2026-11-18",
      title="Salty Borewell Water: Effect on Crops and What to Do",
      h1="Salty borewell water: how it hurts crops, how to test it, and how to farm with it",
      desc="How salty borewell water affects crops, what EC and TDS numbers mean, which crops tolerate it, and practical ways to keep farming with salty water.",
      answer="Salty borewell water leaves salt in the root zone, so roots struggle to take up water even in wet soil. Leaf edges burn, germination is poor and yields fall. Test the water's EC once. Below about 0.7 dS/m it is generally safe; above about 3 dS/m it needs careful management, salt-tolerant crops and good drainage.",
      sections=[
       ("What salt does to a crop", [
         "Salt in the soil water holds water back from the roots, so the crop shows thirst even after irrigation.",
         "Leaf tips and edges dry and burn, starting on older leaves.",
         "Germination falls and seedlings die, because salt collects near the surface where the seed is.",
         "Some waters also carry a lot of sodium or bicarbonate. Over years this makes the soil hard, sticky and slow to drain."]),
       ("Test the water, once a year", [
         ("html", "<p>Take a clean bottle of water after the pump has run for a few minutes and ask a soil and water testing lab for EC, pH, and RSC (residual sodium carbonate). Many labs also report TDS; as a rough guide, TDS in mg/L is about EC in dS/m multiplied by 640.</p>" + _T([
           ["Below 0.7", "Below about 450", "No restriction for most crops"],
           ["0.7 to 3.0", "About 450 to 2,000", "Slight to moderate restriction: choose crops and manage carefully"],
           ["Above 3.0", "Above about 2,000", "Severe restriction: tolerant crops, good drainage and blending only"]],
           ["EC (dS/m)", "TDS (mg/L)", "What it means"]) +
          '<p class="note">Bands from the FAO guidelines on water quality for agriculture. Soil type, rainfall and drainage change how much a given water hurts; light soils with good rain cope better than heavy, poorly drained soils.</p>')]),
       ("Which crops cope better", [
         ("html", _T([
           ["More tolerant", "Barley, cotton, sugar beet, date palm"],
           ["Moderately tolerant", "Wheat, mustard, sorghum"],
           ["Moderately sensitive", "Sugarcane, groundnut, maize, tomato, chilli, potato"],
           ["Sensitive", "Onion, beans and most pulses, mango, citrus, carrot"]],
           ["Group", "Examples"]) +
          '<p class="note">Varieties differ; ask your KVK for salt-tolerant varieties of your crop. Seedlings are more sensitive than established plants.</p>')]),
       ("How to keep farming with salty water", [
         "Blend or alternate: use canal or rain-harvested water for germination and early growth, and the borewell later.",
         "Irrigate lightly and more often. Letting the soil dry out concentrates salt around the roots.",
         "Use drip where you can. It keeps the root zone moist and pushes salt to the edge of the wetted area.",
         "On ridges and beds, sow on the side of the ridge, not the top, where salt collects.",
         "Let the monsoon flush salt down: keep fields level and bunded so rain soaks in, and keep drains open.",
         "Add organic matter: compost and crop residues improve structure so salt can be washed below the roots.",
         "Gypsum helps where the problem is sodium or high RSC, not plain salt. Use it on a lab's advice.",
         "Mulch the soil surface to cut evaporation, which pulls salt up."]),
       ("Where biostimulants fit", [
         ("html", '<p>Some seaweed, amino acid and humic products are used to help crops cope with salt stress. They do not remove salt, and they work only alongside the water and soil steps above. See <a href="/guides/biostimulants-for-salinity-and-drought-stress">biostimulants for salinity and drought stress</a> and <a href="/guides/why-yields-fall-on-old-land">why yields fall on old land</a>.</p>')])],
      faq=[("How do I know if my borewell water is salty?", "Test it for EC in a soil and water testing lab. Burnt leaf edges, white crust on the soil and poor germination are signs, but only a test tells you how salty."),
           ("What EC of water is good for irrigation?", "Below about 0.7 dS/m is safe for most crops. From 0.7 to 3 dS/m needs care; above 3 dS/m is severe."),
           ("What is a safe TDS for irrigation water?", "Below about 450 mg/L is generally safe. Above about 2,000 mg/L severely limits most crops."),
           ("Can salty water be used for drip irrigation?", "Yes, often more safely than flood irrigation, because drip keeps the root zone moist. Flush the lines and let the monsoon wash salt down."),
           ("Does gypsum remove salt from water?", "No. Gypsum helps where the water or soil has too much sodium or bicarbonate. It does not remove ordinary salt."),
           ("Which crops grow well with salty water?", "Barley, cotton and sugar beet are among the more tolerant; wheat and mustard moderately. Onion, pulses, mango and citrus are sensitive.")]),
]

# Farmer questions batch (19 Nov 2026): top farmer questions in soil health, crop problems and organic farming
SEASON_GUIDES += [
 dict(slug="yellow-leaves-despite-fertilizer", date="2026-11-19",
      title="Leaves Turning Yellow Even After Fertilizer: Causes and Fixes",
      h1="Why leaves turn yellow even after you apply fertilizer, and how to find the real cause",
      desc="Leaves still yellow after urea or NPK? Read which leaves turn yellow first, and check roots, water, pH and micronutrients before buying another bag.",
      answer="If leaves stay yellow after fertilizer, the crop is usually not short of that fertilizer. Either the roots cannot take it up (waterlogging, dry soil, root disease, salt, high pH), or the shortage is a different nutrient such as magnesium, sulphur, iron or zinc. Which leaves turn yellow first tells you where to look.",
      sections=[
       ("Step 1: which leaves are yellow?", [
         ("html", _T([
           ["Old, lower leaves, whole leaf pale", "Nitrogen", "Common after heavy rain or waterlogging, which washes away or locks nitrogen"],
           ["Old leaves, yellow between green veins", "Magnesium", "Often on sandy soils, or where much potash is used"],
           ["Old leaves, yellow or burnt edges", "Potash", "Edges dry first, then the whole leaf"],
           ["Young, top leaves, whole leaf pale", "Sulphur", "Looks like nitrogen shortage but on new leaves"],
           ["Young leaves, yellow between green veins", "Iron or manganese", "Very common on high pH, calcareous soils of Gujarat"],
           ["Young leaves small, crowded, mottled", "Zinc", "Short internodes, small narrow leaves"],
           ["Patches in the field, plants wilt at midday", "Roots", "Root rot, nematodes, termites or waterlogging; dig a plant"]],
           ["What you see", "Likely shortage", "Notes"]) +
          '<p class="note">These patterns are a guide. Several shortages can show together, and a leaf or soil test confirms them. See <a href="/micronutrients/deficiency-symptoms">deficiency symptoms with photos</a>.</p>')]),
       ("Step 2: check the roots before the bag", [
         "Pull out one yellow plant and one green plant. Compare the roots: white and many is healthy; brown, few, rotten or knotted is a root problem.",
         "Waterlogged soil for even two or three days suffocates roots. Fertilizer cannot help until the soil drains.",
         "Very dry soil also stops uptake. Fertilizer on dry soil sits unused.",
         "Salty water or soil makes leaves yellow and burnt at the edges; see <a href=\"/guides/salty-borewell-water-for-crops\">salty borewell water</a>.",
         "Cold nights in winter can make leaves pale for a while; they recover as days warm."]),
       ("Step 3: is the soil locking nutrients?", [
         "On soils with pH above about 8, iron, zinc and manganese are present but locked. Adding more to the soil often fails; foliar sprays or chelated forms work better.",
         "Too much phosphorus can lock zinc. Too much potash can lock magnesium.",
         "Low organic matter means nutrients wash away or get locked quickly. See <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>."]),
       ("What to do", [
         "Fix drainage or irrigation first, if roots are the problem.",
         "Get a soil test, and a leaf test if you can, before adding more NPK.",
         "Correct the specific shortage the pattern and test show, at the label dose.",
         "Keep roots strong with organic matter; a healthy root system takes up more of what is already there.",
         "Ask us with a photo of the whole plant, a close-up of the leaf, and the roots."])],
      faq=[("Why are leaves yellow even after applying urea?", "The crop may not be short of nitrogen. Waterlogging, dry soil, root damage, salt, high pH or a shortage of magnesium, sulphur, iron or zinc can all cause yellowing that urea does not fix."),
           ("Which deficiency causes yellow leaves between green veins?", "On old leaves, usually magnesium. On young leaves, usually iron or manganese, common on high pH soils."),
           ("Can too much water make leaves yellow?", "Yes. Waterlogged roots cannot breathe or take up nutrients, so leaves turn yellow even with plenty of fertilizer."),
           ("Should I spray or add more fertilizer to the soil?", "Find the cause first. Locked micronutrients on high pH soil respond better to foliar sprays; root and water problems need fixing before any fertilizer works.")]),

 dict(slug="flower-drop-before-fruit-set", date="2026-11-19",
      title="Why Flowers Drop Before Fruit Set, and What Helps",
      h1="Why flowers drop before fruit set in vegetables, cotton and fruit crops, and what helps",
      desc="Why tomato, chilli, brinjal, cotton, pomegranate and mango shed flowers before fruit set: heat, water, nitrogen, pests, pollination and boron, and what helps.",
      answer="Every crop sheds some flowers; that is normal. Heavy flower drop is usually caused by heat or cold, a dry or waterlogged root zone, too much nitrogen, sucking pests such as thrips and mites, poor pollination, or a shortage of boron. Find which one applies before you spray anything.",
      sections=[
       ("Normal drop and problem drop", [
         ("html", "<p>A plant makes more flowers than it can carry. Cotton sheds many of its squares and young bolls, and a mango panicle keeps only a few fruits out of hundreds of flowers. It becomes a problem when the drop is sudden, most flowers fall, or the plant keeps flowering and setting nothing.</p>")]),
       ("The common causes", [
         ("html", _T([
           ["Heat", "Very hot days and hot winds dry pollen; tomato and chilli drop flowers in heat waves", "Irrigate in the evening, mulch, use shade nets in nurseries"],
           ["Cold and fog", "Pollen does not work well on cold nights; mango and vegetables set poorly in long foggy spells", "Wait for warmer days; protect flowers from mildew"],
           ["Water stress", "Dry spells, or a sudden flood after a dry spell", "Light, regular irrigation; drip where possible"],
           ["Too much nitrogen", "The plant grows leaves instead of holding flowers", "Cut nitrogen at flowering; balance with potash"],
           ["Thrips, mites, hoppers", "They feed on flower parts and buds", "Check the inside of flowers with a white paper; act early"],
           ["Poor pollination", "Few bees and insects, often after sprays at bloom", "Do not spray open flowers; spray morning or evening"],
           ["Boron shortage", "Pollen tubes do not grow; flowers fall or fruit is misshapen", "Correct only if a soil or leaf test, or clear symptoms, show it"]],
           ["Cause", "What happens", "What helps"]))]),
       ("Crop notes", [
         "<strong>Tomato, chilli, brinjal:</strong> heat, thrips and mites, and too much nitrogen are the usual causes. See <a href=\"/crops/chilli\">chilli</a> and <a href=\"/crops/vegetables\">vegetables</a>.",
         "<strong>Cotton:</strong> squares and young bolls fall with water stress, cloudy wet spells, excess nitrogen and sucking pests. See <a href=\"/crops/cotton\">cotton</a>.",
         "<strong>Pomegranate:</strong> male flowers always fall; that is normal. Watch for heat and irregular water. See <a href=\"/crops/pomegranate\">pomegranate</a>.",
         "<strong>Mango:</strong> see <a href=\"/crop-problems/mango-fruit-drop\">mango flower and fruit drop</a> and <a href=\"/guides/mango-flowering-care\">mango flowering care</a>."]),
       ("Before you spray", [
         "Look at the dropped flowers: a clean break with no damage points to stress; brown, chewed or scarred flowers point to pests or disease.",
         "Check soil moisture with your hand at root depth.",
         "Think back over the last week: heat wave, cold spell, heavy rain, a big urea dose or a spray at bloom?",
         "Growth regulators are sold for flower drop. Use them only on your state university's or KVK's advice, at the label dose."]),
       ("Where biostimulants fit", [
         ("html", '<p>Seaweed and amino acid based products are used before and during flowering to help plants cope with heat and cold stress. They support a crop that is watered and fed well; they do not fix a pest or water problem. See <a href="/guides/what-are-biostimulants">what biostimulants are</a> and <a href="/micronutrients/boron">boron</a>.</p>')])],
      faq=[("Why are my flowers dropping before fruit set?", "Usually heat or cold, water stress, too much nitrogen, sucking pests like thrips and mites, poor pollination or boron shortage. Some flower drop is normal in every crop."),
           ("Why do tomato and chilli flowers fall?", "Most often heat waves and hot winds, thrips and mites, irregular water or too much nitrogen."),
           ("Does boron stop flower drop?", "Only where boron is short. Boron helps pollen grow and fruit set. Adding it where it is not short does not help, and too much is harmful."),
           ("Should I spray a hormone to stop flower drop?", "Only on your state university's or KVK's advice, at the label dose, after you have ruled out water, heat and pests.")]),

 dict(slug="hard-compact-soil", date="2026-11-19",
      title="Hard, Compact Soil: Why It Happens and How to Fix It",
      h1="Why soil becomes hard, compact and less productive, and how to bring it back",
      desc="Why farm soil turns hard and compact, how to check for a plough pan or sodic soil, and practical steps to loosen it and keep it loose.",
      answer="Soil turns hard when organic matter falls, when it is ploughed or driven on while wet, when the same depth is tilled every year (a plough pan), or when sodium builds up from irrigation water. Roots then stay shallow, water runs off or stands, and yields fall. Organic matter, the right tillage at the right moisture, and gypsum where sodium is the cause bring it back.",
      sections=[
       ("Why soil becomes hard", [
         "Organic matter has fallen. Organic matter is the glue that keeps soil crumbly.",
         "Ploughing or running a tractor on wet soil smears and packs it.",
         "Tilling to the same depth every year forms a hard layer, a plough pan, just below.",
         "Bare soil under heavy rain or flood irrigation forms a crust on top.",
         "Sodium from irrigation water makes clay soils sticky when wet and hard as stone when dry."]),
       ("Check your soil in 10 minutes", [
         "Push a steel rod into moist soil. If it stops suddenly at 15 to 25 cm, there is a plough pan.",
         "Dig a pit 45 cm deep. Roots turning sideways at one level show the hard layer.",
         "Drop a dry clod in a glass of water. A healthy clod holds together; a clod that melts into mud has poor structure; cloudy water that does not settle can point to sodium.",
         "Watch after irrigation: water standing for a day, or running off, shows poor infiltration.",
         ("html", '<p>A soil test with pH, EC and, where needed, exchangeable sodium confirms a sodic soil. See <a href="/guides/how-to-take-a-soil-sample">how to take a soil sample</a>.</p>')]),
       ("How to loosen it", [
         "Break a plough pan once with a chisel plough or subsoiler, when the soil is dry enough to crack, not wet.",
         "Then keep it open: grow deep-rooted crops, green manure such as dhaincha or sunhemp, and return crop residues.",
         "Add compost or farmyard manure every season. See <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>.",
         "Do not plough or drive on wet soil.",
         "Mulch or keep the soil covered, so rain does not crust it.",
         "Use gypsum only where a soil or water test shows sodium is the problem, on a lab's advice."]),
       ("Why hard soil also starves soil life", [
         ("html", f'<p>Packed or waterlogged soil has little air in its pores. Most soil microbes use oxygen, and <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">saturated soil drives air out of the pores</a>. FAO notes that <a href="https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en" rel="noopener">wet soil reduces oxygen diffusion, so anaerobic conditions can follow</a>. New Mexico State University also warns that standing water favours nitrogen loss by denitrification, and that <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">up to 20 percent of applied nitrogen can be lost</a> this way.</p>'),
         ("html", '<p>So loosening the soil and keeping it open helps roots, water and the microbes that feed the crop. Air is the first of five conditions; see <a href="/guides/soil-microbial-activity">why soil microbes do not grow: the five conditions</a>.</p>')]),
       ("Related", [
         ("html", '<p><a href="/guides/why-yields-fall-on-old-land">Why yields fall on old land</a>, <a href="/guides/soil-microbial-activity">soil microbial activity</a> and <a href="/knowledge/soil-health">soil health</a>.</p>')])],
      faq=[("Why is my soil becoming hard?", "Usually falling organic matter, ploughing or driving on wet soil, a plough pan from tilling the same depth every year, crusting from heavy rain, or sodium from irrigation water."),
           ("How do I know if I have a plough pan?", "Push a steel rod into moist soil. If it stops suddenly at about 15 to 25 cm, or roots turn sideways at one level in a pit, there is a hard layer."),
           ("Does gypsum soften hard soil?", "Only where sodium causes the hardness. On ordinary compact soil, organic matter and correct tillage help; gypsum does not."),
           ("Does hard soil affect soil microbes?", "Yes. Packed or waterlogged soil has little oxygen, and most soil microbes need it, so activity slows."),
           ("How long does it take to improve compact soil?", "Breaking a plough pan works at once, but the soil packs again unless organic matter and good practice keep it open. Real improvement takes a few seasons.")]),

 dict(slug="soil-microbial-activity", date="2026-11-19",
      title="Why Soil Microbes Don't Grow: The Five Conditions",
      h1="Why soil microbes do not grow well in your field: the five conditions",
      desc="Soil microbes need air, food (carbon), the right pH, the right temperature and moisture. How to check each in your field and what to fix first.",
      answer="Soil microbes need five things together: air (oxygen), food in the form of carbon, a suitable pH, a workable temperature and the right moisture. If one is missing, adding more microbes from a bag will not help. Check each condition in your field before you buy a biofertilizer.",
      sections=[
       ("The five conditions at a glance", [
         ("html", _T([
           ["1. Air (oxygen)", "Most soil microbes breathe oxygen. Packed or waterlogged soil has little.", "Loosen hard layers, avoid working wet soil, keep drainage open."],
           ["2. Food (carbon)", "Microbes eat organic matter. Without it they stay few and slow.", "Return residues, add compost and manure, keep living roots in the soil."],
           ["3. pH", "Each group of microbes has a pH range it prefers.", "Test pH. Correct sodic or acid soils on a lab's advice."],
           ["4. Temperature", "Activity rises with warmth to a point, then falls.", "Mulch and cover the soil, especially in summer."],
           ["5. Moisture", "Dry soil stops activity. Soaked soil stops oxygen.", "Irrigate to keep soil moist, not saturated."]],
           ["Condition", "Why it matters", "What to do"])),
         "Think of it as a house with five rooms that all need to be open at once. Adding microbes to a soil that fails on one of these is like moving a family into a house with no door."]),
       ("1. Air: most soil microbes breathe oxygen", [
         ("html", f'<p>An extension guide from New Mexico State University notes that most soil microbes use oxygen, and that aerobic microbes break down organic matter most efficiently. It also says <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">saturated soil drives air out of the pores</a>. FAO explains the same point from the other side: <a href="https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en" rel="noopener">wet soil reduces oxygen diffusion, so anaerobic conditions can follow</a>.</p>'),
         ("html", '<p>That is why hard, packed or waterlogged soil is a biological problem as well as a physical one. See <a href="/guides/hard-compact-soil">why soil becomes hard and how to bring it back</a>.</p>')]),
       ("2. Food: carbon is what microbes eat", [
         ("html", f'<p>The US Natural Resources Conservation Service says that under favourable temperature and moisture, <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">microbial activity is generally limited by the supply of soil organic matter</a>. Soil with little organic matter has little to feed on.</p>'),
         ("html", f'<p>What you add also matters. New Mexico State University lists carbon to nitrogen ratios of about <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">75:1 for straw and 20:1 for compost</a>, and notes that very high ratios make microbes lock up nitrogen while they break the material down. Well-made compost is a more balanced food than fresh straw ploughed in at the last minute.</p>'),
         ("html", '<p>Start with <a href="/guides/how-to-start-composting">how to start composting</a> and <a href="/guides/compost-and-humic-acid">compost and humic acid</a>. For what the carbon number means, see <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a>.</p>')]),
       ("3. pH: different microbes prefer different pH", [
         ("html", f'<p>One extension table lists bacteria as active from pH 5 to 9 with an optimum near 7, fungi from pH 2 to 7 with an optimum near 5, and actinomycetes from pH 6.5 to 9.5 with an optimum near 8 (<a href="https://stormwater.pca.state.mn.us/Soil_biologic_properties_and_processes" rel="noopener">Minnesota Stormwater Manual</a>, a page its authors say is under revision). So a strongly alkaline or strongly acid soil favours some groups and holds back others.</p>'),
         ("html", f'<p>Indian research shows what high pH can do. In a long-term study by ICAR-CSSRI, irrigating a sandy loam with alkali water raised soil pH from 8.46 to 9.76, and bacterial counts fell by 18 to 51 percent, fungal counts by 38 to 59 percent and microbial biomass carbon by 16 to 36 percent (<a href="https://fao.org/fileadmin/user_upload/GSP/GSOIL4N/GSOIL4N-Posters/ID_144.pdf" rel="noopener">FAO poster ID 144</a>). The poster does not separate pH from salts as the cause, so read it as a warning, not a rule.</p>'),
         ("html", '<p>Get your pH measured. See <a href="/guides/how-to-take-a-soil-sample">how to take a soil sample</a>. For alkaline soils, see <a href="/guides/high-ph-soil-alkaline-calcareous">high pH soil</a> and <a href="/micronutrients/iron/iron-chlorosis-calcareous-soil">iron chlorosis in calcareous soil</a>.</p>')]),
       ("4. Temperature: warm, but not too hot", [
         ("html", f'<p>New Mexico State University puts the best growth of fungi and bacteria at <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">about 25 to 30 degrees Celsius</a>, with growth falling quickly above 30. The NRCS says microbial respiration <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">more than doubles for every 10 degrees rise up to an optimum of about 35 to 40 degrees, and virtually stops below about 5 degrees</a>.</p>'),
         "A bare soil surface in summer sun can be much hotter than the air above it, so covering the soil with a crop, mulch or residue helps keep it in a workable range. Hot spells and unusual weather make this more important.",
         ("html", '<p>See <a href="/guides/soil-temperature-mulching">soil temperature and mulching</a>.</p>')]),
       ("5. Moisture: enough water, with air", [
         ("html", f'<p>FAO says water is needed for the enzymes and metabolism of soil organisms, and that very dry soil limits them. The NRCS adds that activity rises with moisture <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">until low oxygen becomes the limit</a>, and reports an optimum of up to about 60 percent water-filled pore space at some sites. In plain words, the best soil is moist and crumbly, neither dust nor mud. See <a href="/guides/soil-moisture-and-soil-life">soil moisture and soil life</a>.</p>')]),
       ("What I see in the field", [
         "In my field visits, I find that roughly 75 to 80 percent of the soils I look at are hard and short of air, and that at least 70 to 80 percent are low in carbon. These are my own observations, not a survey, and your field may differ. Test yours before you act. - Gafar Laiya"]),
       ("Signs of a living soil", [
         "Earthworms and their casts after rain.",
         "A sweet, earthy smell when you dig.",
         "Crumbly soil that holds together in a ball but breaks easily.",
         "Crop residues that disappear within a season instead of lying for a year.",
         "Water that soaks in quickly after irrigation."]),
       ("Where biofertilizers fit", [
         ("html", '<p>Biofertilizers add specific useful microbes, such as nitrogen fixers or phosphate solubilisers. They can only work if the five conditions above are met, so fix those first. See <a href="/guides/biofertilizers-what-they-can-and-cannot-do">what biofertilizers can and cannot do</a>. Under India\'s organic standard, bacterial biofertilizers are marked permitted (see <a href="/guides/organic-farming-myths">the organic farming myths</a>). See <a href="/guides/which-biofertilizers-to-use">which biofertilizers to use</a> and <a href="/products/immunity-consortia">Immunity Consortia</a>. We make inputs. Test your soil before you buy anything, from us or anyone.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">New Mexico State University guide A-153</a>, the <a href="https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en" rel="noopener">FAO page on physical factors affecting soil organisms</a>, the <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">NRCS soil respiration note</a>, the <a href="https://stormwater.pca.state.mn.us/Soil_biologic_properties_and_processes" rel="noopener">Minnesota Stormwater Manual page</a> and the <a href="https://fao.org/fileadmin/user_upload/GSP/GSOIL4N/GSOIL4N-Posters/ID_144.pdf" rel="noopener">ICAR-CSSRI poster on FAO\'s site</a> on 30 November 2026. Temperatures and pH ranges differ by organism and soil, so treat them as guides.</p>')])],
      faq=[("Why are microbes not growing in my soil?", "Usually one of five conditions is missing: air, carbon food, a suitable pH, a workable temperature or the right moisture. Check each before adding more microbes."),
           ("What do soil microbes need to grow?", "Oxygen, organic matter as food, a suitable pH, a workable temperature and enough moisture, all at once."),
           ("What temperature is best for soil microbes?", "An extension guide puts the best growth of bacteria and fungi at about 25 to 30 degrees Celsius. Activity falls sharply in cold soil and above about 35 to 40 degrees."),
           ("Does high soil pH reduce microbial activity?", "It can. Different microbes prefer different pH, and an ICAR study found fewer bacteria and fungi in soil irrigated with alkali water, though salts also played a part."),
           ("Will a biofertilizer fix a soil with few microbes?", "Not on its own. A biofertilizer survives only where air, food, pH, temperature and moisture suit it.")]),
 dict(slug="which-biofertilizers-to-use", date="2026-11-19",
      title="Which Biofertilizers to Use: A Crop-by-Crop Guide",
      h1="Which biofertilizers to use for your crop, and how to make them work",
      desc="Rhizobium, Azotobacter, Azospirillum, Acetobacter, PSB, KMB, ZSB and mycorrhiza explained: what each does, which crops it suits and how to apply it well.",
      answer="Choose biofertilizers by the job: Rhizobium for pulses and groundnut, Azotobacter or Azospirillum for cereals, vegetables and cotton, Acetobacter for sugarcane, PSB for phosphorus, KMB for potash, ZSB for zinc, and mycorrhiza for roots. They are living products, so freshness, storage and soil organic matter decide whether they work.",
      sections=[
       ("What each one does", [
         ("html", _T([
           ['<a href="/products/immunity-rhizobium">Rhizobium</a>', "Fixes nitrogen in root nodules", "Gram, tur, moong, urad, soybean, groundnut"],
           ['<a href="/products/immunity-azotobacter">Azotobacter</a>', "Fixes nitrogen around roots", "Wheat, cotton, vegetables, many non-legumes"],
           ['<a href="/products/immunity-azospirillum">Azospirillum</a>', "Fixes nitrogen, supports root growth", "Maize, sorghum, millets, paddy"],
           ['<a href="/products/immunity-acetobacter">Acetobacter</a>', "Fixes nitrogen inside the plant", "Sugarcane"],
           ['<a href="/products/immunity-psb">PSB</a> and <a href="/products/immunity-psf">PSF</a>', "Free locked phosphorus", "All crops"],
           ['<a href="/products/immunity-kmb">KMB</a>', "Free potash from soil minerals", "All crops"],
           ['<a href="/products/immunity-zsb">ZSB</a>', "Free locked zinc", "All crops, especially on high pH soils"],
           ['<a href="/products/immunity-mycorrhiza">Mycorrhiza</a>', "Extends roots to reach water and phosphorus", "Fruit trees, vegetables, many field crops"],
           ['<a href="/products/immunity-consortia">Consortia</a>', "Several of the above together", "Where one product is easier than many"]],
           ["Biofertilizer", "What it does", "Suits"]))]),
       ("How to apply them", [
         "Seed treatment: coat seed just before sowing and sow within a few hours.",
         "Seedling dip: dip roots of transplants before planting.",
         "Soil: mix with well-rotted compost or farmyard manure and apply in the root zone.",
         "Drip: some liquid products can go through drip; follow the label.",
         "Always at the dose and method on the label."]),
       ("Why biofertilizers sometimes fail", [
         "Old or badly stored product. Keep packs in a cool, shaded place, never in the sun or a hot vehicle, and use before expiry.",
         "Mixed with chemical seed treatment or fungicide at the same time. Apply them separately.",
         "Dry soil. Microbes need moisture to settle in.",
         "Soil with almost no organic matter, where they have nothing to live on.",
         "Wrong match: Rhizobium on a non-legume does nothing."]),
       ("What to expect", [
         ("html", '<p>Biofertilizers support nutrient supply and root health over a season, and can let many growers reduce chemical fertilizer. They do not replace all fertilizer at once, and results build over seasons with organic matter. Use products approved under the Fertiliser Control Order. See <a href="/guides/soil-microbial-activity">soil microbial activity</a> and <a href="/guides/reduce-chemical-fertilizer-without-yield-loss">reduce chemical fertilizer without losing yield</a>.</p>')])],
      faq=[("Which biofertilizer is best?", "There is no single best. Choose by crop and job: Rhizobium for pulses, Azotobacter or Azospirillum for cereals and vegetables, Acetobacter for sugarcane, PSB for phosphorus, KMB for potash, ZSB for zinc."),
           ("Can biofertilizers replace chemical fertilizers?", "Not fully at once. They help the crop get more from soil and fertilizer, so many growers can reduce chemical use step by step."),
           ("Can I mix biofertilizer with fungicide seed treatment?", "Not at the same time. Apply them separately, as the label says, because fungicides can kill the microbes."),
           ("How should biofertilizers be stored?", "In a cool, shaded place, away from sun and heat, and used before the expiry date.")]),

 dict(slug="reduce-chemical-fertilizer-without-yield-loss", date="2026-11-19",
      title="How to Reduce Chemical Fertilizer Without Reducing Yield",
      h1="How to reduce chemical fertilizer without losing yield: a step-by-step path",
      desc="A practical, step-by-step way to cut chemical fertilizer use without a yield drop: soil testing, better placement, organic matter and biofertilizers.",
      answer="Cut waste first, not the crop's food. Test the soil to stop applying what is already there, place and split fertilizer so more reaches the roots, build organic matter, and add biofertilizers. Reduce in steps over seasons, comparing a strip of the field each time, rather than stopping all fertilizer at once.",
      sections=[
       ("Why cutting all at once fails", [
         ("html", "<p>A field used to high chemical doses, with low organic matter, cannot feed a crop on its own in one season. Growers who stop suddenly often lose yield and go back. Growers who reduce step by step, while building the soil, usually keep their yield and lower their cost.</p>")]),
       ("The path, step by step", [
         ("html", _T([
           ["Season 1", "Soil test; stop applying nutrients the test shows are high; place fertilizer near roots; split nitrogen"],
           ["Season 1 onward", "Add compost or farmyard manure; return crop residues; add biofertilizers suited to the crop"],
           ["Season 2", "Reduce chemical NPK by a modest share on one test strip; compare yield with the rest of the field"],
           ["Season 3 onward", "If the test strip held its yield, extend the reduction; test the soil again"]],
           ["When", "What to do"]))]),
       ("Where most fertilizer is wasted", [
         "Applying phosphorus every year on soils already high in it.",
         "Broadcasting on the surface instead of placing near roots.",
         "Giving all the nitrogen at once, much of it lost before the crop can use it.",
         "Fertilizer on dry soil, or just before heavy rain.",
         "Ignoring zinc, sulphur or boron, so the NPK cannot do its job."]),
       ("Tools that help", [
         "Soil and leaf tests. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.",
         "Compost and humic substances. See <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>.",
         "Biofertilizers. See <a href=\"/guides/which-biofertilizers-to-use\">which biofertilizers to use</a>.",
         "Legumes and green manure in the rotation.",
         "Drip fertigation, which puts small amounts where the roots are.",
         "When DAP is short: <a href=\"/guides/dap-shortage-what-to-use-instead\">what to use instead of DAP</a>."])],
      faq=[("How can I reduce chemical fertilizer without losing yield?", "Test the soil, stop applying what is already high, place and split fertilizer, build organic matter, add biofertilizers, and reduce in steps on a test strip before the whole field."),
           ("Can I stop chemical fertilizer completely?", "Stopping suddenly usually lowers yield. Reducing step by step over seasons, while building organic matter, is safer."),
           ("How much fertilizer can I save?", "It depends on your soil and how much was being wasted. A soil test and a test strip in your own field are the honest way to find out.")]),

 dict(slug="organic-vs-natural-farming", date="2026-11-19",
      title="Organic Farming vs Natural Farming: What Is the Difference?",
      h1="Organic farming vs natural farming: the difference, the rules and which suits you",
      desc="The difference between organic and natural farming in India: inputs allowed, certification, the conversion period, markets, and how to choose.",
      answer="Both avoid synthetic chemicals. Organic farming allows bought organic inputs such as compost, manures, biofertilizers and approved products, and can be certified (NPOP for export, PGS-India for the domestic market) after a conversion period. Natural farming relies mainly on on-farm inputs such as cow dung and urine preparations, mulching and mixed cropping, with minimal bought inputs, and is promoted by the government's National Mission on Natural Farming.",
      sections=[
       ("Side by side", [
         ("html", _T([
           ["Synthetic fertilizers and pesticides", "Not allowed", "Not allowed"],
           ["Bought inputs", "Allowed if approved for organic use: compost, manures, biofertilizers, bio-pesticides", "Kept to a minimum; mostly made on the farm"],
           ["Typical inputs", "Compost, vermicompost, FYM, biofertilizers, green manure", "Jeevamrut, beejamrut, mulch, mixed crops, desi cow based preparations"],
           ["Certification", "NPOP (third party, for export) or PGS-India (group based, domestic)", "Not required; some states support group recognition"],
           ["Conversion period", "Usually 2 years for seasonal crops and 3 years for perennial crops before certified sale", "No formal period"],
           ["Market", "Certified organic price premium where buyers exist", "Mostly local and direct sales"]],
           ["", "Organic farming", "Natural farming"]))]),
       ("What both share", [
         "Building soil organic matter and soil life.",
         "Mulching and keeping soil covered.",
         "Crop rotation, intercropping and legumes.",
         "Biological pest management.",
         "Patience: yields often dip in the first seasons and recover as the soil improves."]),
       ("How to choose", [
         "If you want to sell certified produce, especially for export, choose organic and plan certification from the start.",
         "If you want to cut input cost and sell locally, natural farming practices can fit.",
         "Many growers start with one plot, not the whole farm, and expand what works.",
         "Either way, keep records of what you apply and what you harvest."]),
       ("Related", [
         ("html", '<p><a href="/guides/reduce-chemical-fertilizer-without-yield-loss">Reduce chemical fertilizer without losing yield</a>, <a href="/guides/which-biofertilizers-to-use">which biofertilizers to use</a> and <a href="/guides/biological-pest-and-disease-control">biological pest and disease control</a>.</p>')])],
      faq=[("What is the difference between organic and natural farming?", "Organic farming allows bought organic inputs and can be certified. Natural farming relies mainly on on-farm preparations and mulching with minimal bought inputs, and usually is not certified."),
           ("Is natural farming the same as zero budget natural farming?", "Natural farming in India grew out of what was called zero budget natural farming. The government now promotes it under the National Mission on Natural Farming."),
           ("How long does organic certification take?", "Usually a 2 year conversion period for seasonal crops and 3 years for perennial crops before produce can be sold as certified organic."),
           ("Can I use biofertilizers in natural farming?", "Natural farming keeps bought inputs to a minimum, but many growers use biofertilizers during the change. In certified organic farming, approved biofertilizers are allowed.")]),

 dict(slug="biological-pest-and-disease-control", date="2026-11-19",
      title="Biological Pest and Disease Control: A Farmer's Guide",
      h1="Biological pest and disease control: what works, and how to use it well",
      desc="Trichoderma, Pseudomonas, Beauveria, Metarhizium, NPV, Trichogramma, traps and neem: what each controls, how to use them, and why timing matters.",
      answer="Biological control uses living organisms and natural products to keep pests and diseases below damaging levels: beneficial fungi and bacteria such as Trichoderma, Pseudomonas, Beauveria and Metarhizium, viruses such as NPV, parasitoids such as Trichogramma, and traps and neem. They work best early and preventively, as part of integrated pest management, not as a last rescue.",
      sections=[
       ("The main tools", [
         ("html", _T([
           ["Trichoderma", "Soil fungus", "Root rot, wilt, damping off; seed and soil treatment"],
           ["Pseudomonas fluorescens", "Bacterium", "Several leaf and root diseases; seed, soil and spray"],
           ["Beauveria bassiana", "Insect-killing fungus", "Hoppers, whitefly, borers, beetles"],
           ["Metarhizium anisopliae", "Insect-killing fungus", "White grub, termites, hoppers"],
           ["NPV (nuclear polyhedrosis virus)", "Virus specific to one pest", "Helicoverpa and Spodoptera caterpillars"],
           ["Trichogramma cards", "Tiny wasp that kills pest eggs", "Borers in sugarcane, cotton bollworms"],
           ["Pheromone traps", "Lure male moths", "Monitoring and mass trapping of bollworms, fruit fly, borers"],
           ["Yellow and blue sticky traps", "Catch flying insects", "Whitefly, aphids, thrips"],
           ["Neem products", "Plant extract", "Feeding deterrent and growth disruptor for many sucking and chewing pests"]],
           ["Tool", "What it is", "Used against"]))]),
       ("Rules that make them work", [
         "Start early. Biologicals prevent and slow pests; they rarely rescue a crop that is already badly hit.",
         "Fungal products need humidity; spray in the evening.",
         "Do not mix live fungal or bacterial products with chemical fungicides in the same tank.",
         "Use fresh product from a registered source, stored cool, before expiry. Bio-pesticides must be registered with the Central Insecticides Board.",
         "Count pests with traps and field checks, so you act at the right time.",
         "Protect natural enemies: ladybirds, spiders and lacewings are free pest control. Avoid broad-spectrum sprays where you can."]),
       ("Prevention first", [
         "Healthy seed and seed treatment.",
         "Crop rotation, and removing infected plants and residues.",
         "Balanced nutrition: too much nitrogen invites sucking pests.",
         "Good drainage and spacing so leaves dry quickly.",
         "Strong roots and healthy soil; see <a href=\"/guides/soil-microbial-activity\">soil microbial activity</a>."]),
       ("When to use chemicals", [
         ("html", '<p>When pests cross the level that causes economic loss and biological options cannot hold them, a registered chemical at the label dose may be needed. Choose the most specific product, and leave a gap before returning to biologicals. See <a href="/guides/mango-flowering-care">mango flowering care</a> and <a href="/guides/potato-early-blight-vs-late-blight">potato blight</a> for crop examples.</p>')])],
      faq=[("What is biological pest control?", "Using living organisms and natural products, such as beneficial fungi, bacteria, viruses, parasitic wasps, traps and neem, to keep pests and diseases below damaging levels."),
           ("Does Trichoderma control root rot?", "Trichoderma is widely used as a seed and soil treatment to protect roots against root rot, wilt and damping off. It works best as prevention."),
           ("Can I mix bio-pesticides with chemical fungicides?", "Do not mix live fungal or bacterial products with chemical fungicides in the same tank; the fungicide can kill them."),
           ("Do biological controls work as fast as chemicals?", "Usually slower. They work best early and as prevention, combined with traps, monitoring and good crop care.")]),

 dict(slug="what-is-organic-farming", date="2026-11-30",
      title="What Is Organic Farming? Principles and What It Is Not",
      h1="What is organic farming? The four principles, and what organic farming is not",
      desc="Organic farming is more than 'no chemicals'. The IFOAM definition, the four principles, what India's NPOP standard says about inputs, and where to start.",
      answer="Organic farming is a production system that sustains the health of soils, ecosystems and people. It works with ecological processes, biodiversity and local cycles instead of harmful inputs, and it combines tradition, innovation and science. It is not simply 'no chemicals': it is judged by four principles, health, ecology, fairness and care.",
      sections=[
       ("The official definition", [
         "IFOAM, the international organic movement, defines it this way: \"Organic Agriculture is a production system that sustains the health of soils, ecosystems, and people.\" The rest of the definition says the system relies on ecological processes, biodiversity and cycles suited to local conditions rather than on inputs with harmful effects, and that it blends tradition, innovation and science for a shared environment, fair relationships and a good quality of life for everyone involved.",
         "That text was adopted by the IFOAM General Assembly in 2008. Notice what it puts at the centre: soil, ecosystems and people. A list of banned products is not the definition.",
         ("html", '<p>IFOAM \u2013 Organics International is a worldwide federation of organic organisations. <a href="https://ifoam.bio/celebrating-decades-of-success" rel="noopener">By its own history</a>, it began with a meeting of organic pioneers in Versailles, France, in 1972.</p>')]),
       ("The four principles, in farm terms", [
         ("html", _T([
           ["Health", "Sustain and enhance the health of soil, plant, animal, human and planet as one and indivisible.", "Feed soil life, not only the crop. Keep what you grow clean for the people who eat it and the people who work the field."],
           ["Ecology", "Be based on living ecological systems and cycles.", "Rotate crops, keep soil covered, return crop residues, keep hedges and flowering strips for pollinators and natural enemies of pests."],
           ["Fairness", "Build relationships marked by \"equity, respect, justice and stewardship of the shared world\".", "Treat workers fairly, price honestly, label truthfully, and think about the neighbours who share your water and land."],
           ["Care", "Manage in a precautionary and responsible way to protect current and future generations and the environment.", "Test a new input on a small plot first. Avoid what you do not understand. Think about the soil your children will farm."]],
           ["Principle", "What it says", "What it can mean on your farm"]))]),
       ("What organic farming is not", [
         "It is not only 'no chemicals'. A field left bare and unmanaged is not organic; the point is to build soil and a healthy farm system.",
         "It is not swapping a bag of chemical fertilizer for a bag of organic fertilizer and changing nothing else. That is input substitution, and it often fails because the soil has not changed.",
         "It is not the same as natural farming. The two share many practices but have different rules and markets. See <a href=\"/guides/organic-vs-natural-farming\">organic farming vs natural farming</a>.",
         "It is not a label you can print. Certified organic produce meets a written standard, with records and inspection.",
         "It is not against science. Soil tests, microscopes and trials are part of good organic farming."]),
       ("What India's organic standard says about inputs", [
         "Under the National Programme for Organic Production (NPOP, 8th edition 2024), all synthetic nitrogen fertilizers are prohibited, and synthetic herbicides, fungicides, insecticides and other pesticides are prohibited.",
         "Mineral fertilizers may be used only in a supporting role to carbon-based materials such as compost and manure, and permission is given only when other fertility management practices have been optimized or exhausted.",
         "A short list in the standard's Annex 3(1) marks some mineral inputs as \"restricted\", meaning conditions apply. It includes trace elements (boron, iron, manganese, molybdenum, zinc), low-chloride mineral potash such as sulphate of potash, rock phosphate and sulphur. Commercial products are evaluated by the certification body before they can be used.",
         "So the honest answer to 'can any mineral input be used in organic farming?' is: a few, under conditions, with your certifier's approval, and never as a shortcut. A soil or leaf test is the sensible way to show that a need is real; ask your certification body what evidence it wants.",
         "Conversion takes time. The standard asks for at least two years of organic management before sowing for annual crops, and three years of organic management before the first certified harvest for perennial crops. The certification body may lengthen or shorten this depending on the land's past use."]),
       ("Where to start on your farm", [
         "Take a soil sample and test it. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.",
         "Build organic matter: <a href=\"/guides/how-to-start-composting\">start composting</a> and see <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>.",
         "Add biological pest control and prevention: <a href=\"/guides/biological-pest-and-disease-control\">biological pest and disease control</a>.",
         "Change one plot first, not the whole farm, and keep a written record of every input, date and result.",
         "Decide your route early: certified organic (NPOP or PGS-India) if you plan to sell with a certified label, or natural farming practices if you mainly want to cut input cost.",
         "Keep reading: <a href=\"/articles/topic/organic\">organic and sustainable farming</a> and <a href=\"/articles/topic/soil\">soil health</a>, our start-here pages with guides and articles."]),
       ("What we can and cannot tell you", [
         ("html", '<p>Gujarat Bio Organics has made organic fertilizers, biofertilizers and biostimulants in Shihor, Bhavnagar, and worked with farmers since 2006. Whether a particular bought input is accepted depends on your standard and your certification body, so ask them before you buy anything, including from us. We are happy to send composition details for any product we make. Call or WhatsApp <a href="tel:+919978791167">+91 99787 91167</a> or write to <a href="mailto:sales@gujaratbio.com">sales@gujaratbio.com</a>.</p>')])],
      faq=[("What is organic farming in simple words?", "A way of farming that looks after soil, plants, animals, people and the environment together, using natural cycles, biodiversity and tested knowledge instead of harmful inputs."),
           ("Is organic farming only about not using chemicals?", "No. Not using synthetic fertilizers and pesticides is part of it, but the definition is about the health of soils, ecosystems and people, and about fairness and care."),
           ("What are the four principles of organic agriculture?", "Health, ecology, fairness and care, set out by IFOAM, the international organic movement."),
           ("Can any chemicals be used in organic farming?", "Synthetic nitrogen fertilizers and synthetic pesticides are prohibited under India's NPOP standard. A short list of mineral inputs, such as some trace elements, low-chloride potash and rock phosphate, is marked restricted and can be used only under conditions set by the certification body."),
           ("How long is the conversion period?", "NPOP asks for at least two years of organic management before sowing for annual crops and three years before the first certified harvest for perennial crops. The certification body may change this depending on the land's history."),
           ("Is organic farming the same as natural farming?", "No. They share practices such as mulching and crop rotation, but the rules, certification and markets differ.")]),

 dict(slug="four-principles-of-organic-agriculture", date="2026-11-30",
      title="The Four Principles of Organic Agriculture, Explained",
      h1="The four principles of organic agriculture, explained for Indian farmers",
      desc="Health, ecology, fairness and care: what each IFOAM principle says, what it can mean in your fields, and a simple four-question test for any new practice.",
      answer="The four principles of organic agriculture, set out by IFOAM, are health, ecology, fairness and care. Health means the wholeness of soil, plants, animals and people together. Ecology means working with living systems and cycles. Fairness means equity and respect for everyone involved. Care means acting with precaution and responsibility, using science and traditional knowledge together.",
      sections=[
       ("Where the principles come from", [
         "IFOAM calls the four principles the roots from which organic agriculture grows and develops. They are inter-connected ethical principles meant to inspire the whole organic movement, and they guide IFOAM's own positions, programs and standards. IFOAM's page notes that they build on Lady Eve Balfour's idea that the health of soils, plants, animals and humans is one and indivisible.",
         "IFOAM also lists translations of the principles, including Hindi and Kannada, as PDFs on its website.",
         ("html", '<p>IFOAM \u2013 Organics International is a worldwide federation of organic organisations. <a href="https://ifoam.bio/celebrating-decades-of-success" rel="noopener">By its own history</a>, it began with a meeting of organic pioneers in Versailles, France, in 1972.</p>')]),
       ("Health", [
         "Healthy soils produce healthy crops, which support the health of animals and people. IFOAM describes health as the wholeness and integrity of living systems, not just the absence of illness. It includes physical, mental, social and ecological well-being, with immunity, resilience and regeneration as its key characteristics.",
         "Organic production should give high-quality, nutritious food, and for that reason should avoid fertilizers, pesticides, animal drugs and food additives that may have adverse health effects.",
         "On your farm: feed the soil life and not only the crop, keep records of what you apply, and think about the people who eat what you grow and the people who work in the field."]),
       ("Ecology", [
         "Organic agriculture should be based on living ecological systems and cycles, work with them, emulate them and help sustain them. For crops, the source of nourishment is the living soil.",
         "Natural cycles are universal, but how they work is specific to each place, so management has to fit local conditions, ecology, culture and scale. Inputs should be reduced through reuse, recycling and efficient use of materials and energy. Balance comes from designing the farming system, creating habitats and keeping genetic and farm diversity.",
         "On your farm: rotate crops, mulch and cover the soil, return crop residues, grow flowering borders for pollinators and for the natural enemies of pests, and protect water and trees."]),
       ("Fairness", [
         "Fairness is described as equity, respect, justice and stewardship of the shared world, both among people and in relation to other living beings.",
         "It applies at every level and to every party: farmers, workers, processors, distributors, traders and consumers should all have a good quality of life. Animals should have conditions that suit their natural behaviour. Natural resources should be managed in a socially and ecologically fair way and held in trust for future generations. Trade should be open and should account for real environmental and social costs.",
         "On your farm: pay and treat workers fairly, price honestly, label truthfully, and share water, land and knowledge responsibly with your neighbours."]),
       ("Care", [
         "Organic agriculture should be managed in a precautionary and responsible way to protect the health and well-being of current and future generations and the environment. It is a living and dynamic system that responds to changing conditions.",
         "Farmers can raise efficiency and productivity, but not at the risk of health and well-being. New technologies should be assessed and existing methods reviewed, because our understanding of ecosystems and agriculture is incomplete.",
         "Science is needed, but it is not enough alone. Practical experience, accumulated wisdom, and traditional and indigenous knowledge also offer valid, time-tested solutions. Decisions should be open and should reflect the needs and values of everyone who might be affected.",
         "On your farm: try a new input on a small plot first, avoid what you do not understand, and write down what you see."]),
       ("A four-question test for any new input or practice", [
         "Health: could this harm soil life, my workers or the people who eat the crop?",
         "Ecology: does it work with the farm's natural cycles, or does it replace them with a purchase?",
         "Fairness: is it fair to workers, buyers and neighbours, and is the claim on the label honest?",
         "Care: do I understand it well enough, and have I tried it on a small plot first?",
         ("html", '<p>For the standard that decides what certified farms may actually use, see <a href="/guides/what-is-organic-farming">what is organic farming</a>. For common wrong ideas, see <a href="/guides/organic-farming-myths">nine organic farming myths</a>.</p>')])],
      faq=[("What are the four principles of organic agriculture?", "Health, ecology, fairness and care, set out by IFOAM, the international organic movement."),
           ("Who wrote the principles of organic agriculture?", "They were developed through IFOAM, the international organic movement, which also publishes the definition of organic agriculture."),
           ("Do the principles allow traditional knowledge?", "Yes. The principle of care says science alone is not enough and that practical experience and traditional and indigenous knowledge also offer valid, time-tested solutions."),
           ("Are the principles the same as the certification rules?", "No. The principles are the values behind organic agriculture. Certification rules such as India's NPOP are written standards with lists of allowed and prohibited inputs.")]),

  dict(slug="organic-farming-myths", date="2026-11-30",
      title="9 Organic Farming Myths: What Is True and What Is Not",
      h1="Nine organic farming myths, and what is actually true",
      desc="Is organic farming just 'no chemicals'? Can biofertilizers, trace elements or bought inputs be used? Nine common myths checked against IFOAM and India's NPOP.",
      answer="Many ideas about organic farming are only half true. It is not simply 'no chemicals', it does not reject science, some mineral inputs are allowed under conditions, biofertilizers are permitted, and natural sprays are not automatically harmless. Here are nine common myths, each checked against the IFOAM definition and India's NPOP standard, with the source linked in the sentence.",
      sections=[
       ("Myth 1: Organic farming means no chemicals", [
         ("html", '<p>Synthetic nitrogen fertilizers are prohibited (<a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP section 3.1.9</a>), so the avoidance is real. But IFOAM defines organic agriculture as <a href="https://www.ifoam.bio/why-organic/organic-landmarks/definition-organic" rel="noopener">a production system that sustains the health of soils, ecosystems and people</a>. The goal is a living, healthy farm system; leaving out chemicals is one part of it.</p>')]),
       ("Myth 2: Organic and natural farming are the same", [
         ("html", '<p>They share practices such as mulching and crop rotation, but the rules, certification and markets differ. See <a href="/guides/organic-vs-natural-farming">organic farming vs natural farming</a>.</p>')]),
       ("Myth 3: Organic farming rejects science", [
         ("html", '<p>IFOAM\'s definition says organic agriculture <a href="https://www.ifoam.bio/why-organic/organic-landmarks/definition-organic" rel="noopener">combines tradition, innovation and science</a>. The <a href="https://www.ifoam.bio/why-organic/principles-organic-agriculture/principle-care" rel="noopener">principle of care</a> adds that science alone is not enough, and that practical experience and traditional and indigenous knowledge also offer valid, time-tested solutions. Soil tests, trials and careful records belong in an organic farm.</p>')]),
       ("Myth 4: No mineral input can ever be used", [
         ("html", '<p>NPOP\'s <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">Annex 3(1)</a> lists some mineral inputs as restricted, which means conditions apply. They include trace elements (boron, iron, manganese, molybdenum, zinc), low-chloride mineral potash, rock phosphate and sulphur. Mineral fertilizers may only be used <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">in a supplementary role to carbon-based materials (section 3.1.9)</a>, permission is given only when other fertility practices are optimized or exhausted, and the certification body decides. A soil or leaf test is the sensible way to show that a need is real; NPOP does not itself say a test is compulsory, so ask your certification body what evidence it wants.</p>')]),
       ("Myth 5: Biofertilizers are not allowed", [
         ("html", '<p>Bacterial preparations, which means biofertilizers, are marked permitted in <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP Annex 3(1)</a>. Commercial products must still be <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">evaluated by the certification body before approval (section 3.1.10)</a>, so check any product with it first.</p>')]),
       ("Myth 6: Natural sprays are always harmless", [
         ("html", '<p>Not always. <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP Annex 3(2)</a> marks copper salts and sulphur as restricted; copper is allowed as a fungicide depending on the crop and under the supervision of the certification body. The principle of care asks you to act with precaution: read the label, use the smallest effective amount and keep records.</p>')]),
       ("Myth 7: You can switch the whole farm and sell as organic next season", [
         ("html", '<p>NPOP asks for <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">at least two years of organic management before sowing for annual crops and three years before the first certified harvest for perennial crops (section 3.1.3)</a>, and the certification body may lengthen or shorten this. Many growers convert one plot first and expand what works.</p>')]),
       ("Myth 8: Organic farming is only about the field", [
         ("html", '<p>IFOAM\'s <a href="https://www.ifoam.bio/why-organic/principles-organic-agriculture/principle-fairness" rel="noopener">principle of fairness</a> covers farmers, workers, processors, traders and consumers, and asks for fair relationships, honest trade and care for future generations. Worker conditions, fair prices and truthful labels are part of organic farming.</p>')]),
       ("Myth 9: Anything from outside the farm is forbidden", [
         ("html", '<p>The <a href="https://www.ifoam.bio/why-organic/principles-organic-agriculture/principle-ecology" rel="noopener">principle of ecology</a> asks you to reduce outside inputs through reuse and recycling. That is a direction, not a ban. NPOP says material produced on organic farms <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">should form the basis of nutrient management</a>, and brought-in biofertilizers and non-synthetic minerals are <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">supplementary, not a replacement for nutrient recycling (section 3.1.9)</a>. Annex 3(1) then lists which bought inputs are permitted or restricted, and the certification programme may limit the total amount brought onto a farm. A closed loop is the aim; approved inputs are allowed where the farm cannot supply what a crop needs.</p>'),
         ("html", '<p>We make inputs. Test your soil before you buy anything, from us or anyone.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read the <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP Regulation, 8th edition 2024 (APEDA)</a>, sections 3.1.3, 3.1.9 and 3.1.10 and Annexes 3(1) and 3(2), and the IFOAM <a href="https://www.ifoam.bio/why-organic/organic-landmarks/definition-organic" rel="noopener">definition</a> and four principle pages, on 30 November 2026. Where a rule can differ between standards or countries, ask your certification body. Start with the <a href="/guides/what-is-organic-farming">meaning of organic farming</a> and the <a href="/guides/four-principles-of-organic-agriculture">four principles</a>.</p>')])],
      faq=[("Is organic farming just not using chemicals?", "No. Synthetic fertilizers and pesticides are prohibited, but the definition is about the health of soils, ecosystems and people, with fairness and care."),
           ("Can trace elements be used in organic farming?", "Under NPOP, trace elements such as boron, iron, manganese, molybdenum and zinc are marked restricted, so they can be used only under conditions and with the certification body's approval."),
           ("Are biofertilizers allowed in organic farming?", "Yes. NPOP lists bacterial preparations (biofertilizers) as permitted. Commercial products are evaluated by the certification body before use."),
           ("Can I buy inputs from outside the farm in organic farming?", "Yes, within limits. NPOP treats brought-in inputs as supplementary to recycling on the farm, and Annex 3(1) lists which are permitted or restricted.")]),
 dict(slug="soil-health-card-how-to-read", date="2026-11-30",
      title="Soil Health Card: How to Read It and What to Do",
      h1="Soil Health Card: what the 12 numbers mean and what to do with them",
      desc="What a Soil Health Card reports, how to read each of the 12 values against ICAR limits, how to get one, and what to do when a value is low.",
      answer="A Soil Health Card reports 12 values for your field: nitrogen, phosphorus, potash, sulphur, zinc, iron, copper, manganese, boron, pH, EC and organic carbon. Each is rated against a limit. A low or deficient value is a reason to act on that nutrient, not to buy more of everything.",
      sections=[
       ("What the Soil Health Card is", [
         ("html", f'<p>The Soil Health Card scheme of the Government of India was <a href="https://pib.gov.in/PressReleasePage.aspx?PRID=2104403" rel="noopener">launched on 19 February 2015 at Suratgarh, Rajasthan</a>. It is run by the Department of Agriculture and Farmers Welfare and delivered through state agriculture departments. The card gives the nutrient status of your soil along with fertilizer recommendations and soil amendments.</p>'),
         ("html", f'<p>It reports <a href="https://pib.gov.in/FactsheetDetails.aspx?Id=148602" rel="noopener">12 parameters</a>: nitrogen, phosphorus and potash (macronutrients), sulphur (secondary), zinc, iron, copper, manganese and boron (micronutrients), and pH, EC and organic carbon.</p>')]),
       ("How to read the 12 values", [
         ("html", f'<p>ICAR-IISS publishes the <a href="https://iiss.icar.gov.in/eMagazine/v4i1/12.pdf" rel="noopener">critical limits used for Soil Health Card parameters</a>. Check the limits printed on your own card, because states and labs can differ.</p>'),
         ("html", _T([
           ["pH (1:2)", "Below 6.5 acidic; 6.5 to 7.0 neutral; above 7.0 alkaline", "Sets which nutrients the crop can reach"],
           ["EC (1:2)", "Below 4.0 normal; above 4.0 saline", "Salt level"],
           ["Organic carbon (%)", "Below 0.50 low; 0.50 to 0.75 medium; above 0.75 high", "Food for soil life; read with the microbe guide"],
           ["Nitrogen (kg/ha)", "Below 280 low; 280 to 560 medium; above 560 high", "Needed in large amounts"],
           ["Phosphorus (kg/ha)", "Below 10 low; 10 to 25 medium; above 25 high", "Many fields already have enough"],
           ["Potash (kg/ha)", "Below 120 low; 120 to 280 medium; above 280 high", "Fruit quality and water balance"],
           ["Sulphur (mg/kg)", "Below 10 deficient", "Short in many Indian soils"],
           ["Zinc (mg/kg)", "Below 0.6 deficient", "Often short in Indian soils"],
           ["Copper (mg/kg)", "Below 0.2 deficient", "Less often short"],
           ["Iron (mg/kg)", "Below 4.5 deficient", "Common on alkaline soils"],
           ["Manganese (mg/kg)", "Below 2.0 deficient", "Often hidden"],
           ["Boron (mg/kg)", "Below 0.5 deficient", "Flowering and fruit set"]],
           ["Value", "Limit", "Why it matters"])),
         "These limits come from one source; other agencies publish slightly different bands, so a value close to a limit is a reason to ask your agriculture officer, not to panic."]),
       ("What to do with the card", [
         "Start with pH and EC. A wrong pH or high salt changes what the crop can take up from every nutrient, so fix those first.",
         ("html", '<p>Look at organic carbon next. Low carbon means little food for soil life. See <a href="/guides/soil-microbial-activity">why soil microbes do not grow: the five conditions</a> and <a href="/guides/how-to-start-composting">how to start composting</a>.</p>'),
         "Then read each nutrient marked low or deficient and act on that nutrient only. If phosphorus is already medium or high, more phosphorus is a waste.",
         ("html", '<p>For micronutrients, see the <a href="/micronutrients/zinc">zinc</a>, <a href="/micronutrients/boron">boron</a>, <a href="/micronutrients/iron">iron</a> and <a href="/micronutrients/manganese">manganese</a> guides, and the <a href="/micronutrients/how-to-diagnose-and-correct">guide to diagnosing and correcting</a> a shortage.</p>'),
         "Compare the card with the crop in the field. A card tells you what the soil holds. The leaves, roots and growth tell you whether the crop is getting it.",
         ("html", '<p>Doses depend on the crop and soil; take them from the card, the product label or your local agriculture officer or KVK, not from this page. If you farm organically, see <a href="/guides/organic-farming-myths">what organic standards allow</a>.</p>')]),
       ("How the card is made and how to get one", [
         ("html", f'<p>Samples are generally taken <a href="https://www.india.gov.in/spotlight/soil-health-card" rel="noopener">twice a year, after the rabi and kharif harvests</a>, from a grid of 2.5 hectares for irrigated land and 10 hectares for rain-fed land, at 15 to 20 cm depth. How often a card is issued is not stated the same way everywhere: government pages say every two years in some places and every three years in others, so ask your block agriculture office.</p>'),
         ("html", f'<p>The national portal is <a href="https://pib.gov.in/PressReleasePage.aspx?PRID=2104403" rel="noopener">soilhealth.dac.gov.in</a>, and a mobile app was rolled out in April 2023. For your own card, ask the agriculture office or KVK near you. If you want a test on your own schedule, see <a href="/guides/how-to-take-a-soil-sample">how to take a soil sample</a>.</p>')]),
       ("What a card cannot tell you", [
         "It is one sample taken at one time, usually for a grid area. It does not see a patch that differs from the rest of the field.",
         "Soil life, structure and water movement are not on it. A soil can show enough nutrients and still grow a poor crop if it is hard, dry or waterlogged.",
         ("html", '<p>We make inputs. Test your soil before you buy anything, from us or anyone. To discuss a card, call or WhatsApp <a href="tel:+919978791167">+91 99787 91167</a> or write to <a href="mailto:sales@gujaratbio.com">sales@gujaratbio.com</a>.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://pib.gov.in/PressReleasePage.aspx?PRID=2104403" rel="noopener">PIB release on ten years of Soil Health Cards</a>, the <a href="https://pib.gov.in/FactsheetDetails.aspx?Id=148602" rel="noopener">PIB factsheet</a>, the <a href="https://www.india.gov.in/spotlight/soil-health-card" rel="noopener">India.gov.in Soil Health Card page</a> and the <a href="https://iiss.icar.gov.in/eMagazine/v4i1/12.pdf" rel="noopener">ICAR-IISS article with critical limits</a> on 30 November 2026. The Soil Health Card portal itself would not open for us, so we did not copy anything from it.</p>')])],
      faq=[("What is a Soil Health Card?", "A card issued under a Government of India scheme that reports the nutrient status of your soil on 12 parameters and gives fertilizer recommendations."),
           ("What are the 12 parameters on a Soil Health Card?", "Nitrogen, phosphorus, potash, sulphur, zinc, iron, copper, manganese, boron, pH, EC and organic carbon."),
           ("How often is a Soil Health Card issued?", "Government pages differ: some say every two years, others every three. Ask your block agriculture office."),
           ("How do I get a Soil Health Card?", "Ask your local agriculture department or KVK. The national portal is soilhealth.dac.gov.in."),
           ("What does low organic carbon on my card mean?", "ICAR-IISS lists organic carbon below 0.50 percent as low. It means little food for soil life, so adding compost and returning residues helps."),
           ("Should I apply what the card recommends?", "Take doses from the card, product label or your agriculture officer. Act on nutrients marked low or deficient, and avoid adding nutrients already rated medium or high.")]),
 dict(slug="soil-organic-carbon-why-low-how-to-raise", date="2026-11-30",
      title="Soil Organic Carbon: Why It Is Low and How to Raise It",
      h1="Soil organic carbon: what it is, why Indian soils run low and how to raise it",
      desc="What soil organic carbon and organic matter are, what the number on a soil test means, why fields lose it, and the practices that rebuild it.",
      answer="Soil organic carbon is the carbon held in the living and dead organic material in soil. It feeds soil microbes, holds water and helps build crumb structure. Fields lose it through frequent tillage, burning or removing residues and hot, dry conditions. It is rebuilt by returning residues, adding compost or manure, keeping roots and cover in the soil, and reducing tillage.",
      sections=[
       ("What soil organic carbon is", [
         ("html", f'<p>Soil organic matter is the dead and living material in the soil, from roots and residues to microbes and humus. Soil organic carbon is the carbon inside it. A soil health portal at UC Davis gives a rough rule: <a href="https://soilhealth.ucdavis.edu/soil-challenges/low-organic-matter" rel="noopener">multiply the percent carbon by two to estimate percent organic matter</a>. That is an estimate, and labs may use other factors, so compare numbers from the same lab.</p>'),
         ("html", f'<p>On a Soil Health Card, ICAR-IISS lists organic carbon below 0.50 percent as low, 0.50 to 0.75 as medium and above 0.75 as high (<a href="https://iiss.icar.gov.in/eMagazine/v4i1/12.pdf" rel="noopener">critical limits</a>). See <a href="/guides/soil-health-card-how-to-read">how to read your Soil Health Card</a>.</p>')]),
       ("What carbon does in the soil", [
         ("html", f'<p>UC Davis lists what organic matter does: <a href="https://soilhealth.ucdavis.edu/soil-challenges/low-organic-matter" rel="noopener">it raises water-holding capacity, nutrient-holding capacity, fertility, microbial diversity and soil structure, and it improves infiltration while reducing erosion and runoff</a>. For soil life it is food. See <a href="/guides/soil-microbial-activity">why soil microbes do not grow: the five conditions</a>.</p>')]),
       ("Why fields lose carbon", [
         ("html", f'<p>An ICAR technical review reported in the press says agricultural soils have lost <a href="https://www.tribuneindia.com/news/punjab/agri-soils-have-lost-30-75-inherent-organic-carbon-pool-icar-paper-479151" rel="noopener">about 30 to 75 percent of their inherent soil organic carbon pool</a>. It names frequent cultivation, residue removal, burning of biomass, low-biomass crop varieties, land degradation and deforestation as causes.</p>'),
         ("html", f'<p>UC Davis adds that tillage aerates soil and speeds decomposition, and that removing biomass after harvest, erosion and burning all lower soil carbon. A University of Arizona guide notes that <a href="https://extension.arizona.edu/publication/understanding-nutrient-dynamics-desert-soil" rel="noopener">dry soils hold little organic matter because plants grow less and microbes break material down quickly in warm soil</a>. Rattan Lal\'s 2026 review of Indian soils says a large share of Indian agro-ecosystem soils are <a href="https://epubs.icar.org.in/index.php/JISSS/article/view/180202" rel="noopener">degraded and depleted of soil organic carbon</a>.</p>')]),
       ("What I see in the field", [
         "In my field visits, at least 70 to 80 percent of the soils I look at are low in carbon. This is my own observation, not a survey, and your field may differ. A soil test is the way to know. - Gafar Laiya"]),
       ("How carbon is rebuilt", [
         ("html", f'<p>UC Davis lists the practices that raise organic matter: <a href="https://soilhealth.ucdavis.edu/soil-challenges/low-organic-matter" rel="noopener">adding manure or compost, returning crop residues instead of burning them, growing cover crops and perennial deep-rooted crops, reducing tillage, controlling erosion and rotating crops</a>. Lal\'s review also names ending in-field burning and controlled grazing.</p>'),
         "Start with the easiest: stop burning residues, return them to the field and keep roots or mulch on the soil for as much of the year as you can.",
         ("html", '<p>Add compost or farmyard manure each season. See <a href="/guides/how-to-start-composting">how to start composting</a> and <a href="/guides/compost-and-humic-acid">compost and humic acid</a>.</p>'),
         ("html", f'<p>Do not overdo it. UC Davis warns that <a href="https://soilhealth.ucdavis.edu/soil-challenges/low-organic-matter" rel="noopener">too much manure in one year can cause nutrient loss and salt build-up</a>. The sources we read give no timescale for how fast carbon rises, so test every year at the same lab and watch the trend.</p>')]),
       ("Carbon and nutrients work together", [
         ("html", '<p>Carbon feeds the soil, but it does not replace a missing nutrient. A field can have good carbon and still be short of zinc or boron. See <a href="/micronutrients">the micronutrient guides</a> and <a href="/guides/organic-farming-myths">what organic standards allow</a>. We make inputs. Test your soil before you buy anything, from us or anyone.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://soilhealth.ucdavis.edu/soil-challenges/low-organic-matter" rel="noopener">UC Davis Soil Health page on low organic matter</a>, the <a href="https://www.tribuneindia.com/news/punjab/agri-soils-have-lost-30-75-inherent-organic-carbon-pool-icar-paper-479151" rel="noopener">Tribune report on the ICAR review</a>, the <a href="https://epubs.icar.org.in/index.php/JISSS/article/view/180202" rel="noopener">abstract of Lal\'s review in the Journal of the Indian Society of Soil Science</a>, the <a href="https://extension.arizona.edu/publication/understanding-nutrient-dynamics-desert-soil" rel="noopener">University of Arizona nutrient guide</a> and the <a href="https://iiss.icar.gov.in/eMagazine/v4i1/12.pdf" rel="noopener">ICAR-IISS article with Soil Health Card limits</a> on 30 November 2026. A Western Australia page we tried to read did not load, so we did not use it.</p>')])],
      faq=[("What is soil organic carbon?", "The carbon held in the living and dead organic material in soil, such as roots, residues, microbes and humus."),
           ("What is the difference between soil organic carbon and organic matter?", "Organic matter is the whole material; organic carbon is the carbon in it. UC Davis gives a rough estimate of multiplying percent carbon by two to get percent organic matter."),
           ("What is a good organic carbon level?", "ICAR-IISS lists Soil Health Card organic carbon above 0.75 percent as high, 0.50 to 0.75 as medium and below 0.50 as low."),
           ("Why is organic carbon low in my soil?", "Common causes are frequent tillage, removing or burning residues, erosion, low-biomass crops and warm, dry conditions."),
           ("How can I increase soil organic carbon?", "Return crop residues, add compost or manure, keep cover or living roots on the soil, rotate crops and reduce tillage, and test every year to track change.")]),

 dict(slug="high-ph-soil-alkaline-calcareous", date="2026-11-30",
      title="High pH Soil: Alkaline and Calcareous Soil Problems",
      h1="High pH soil: why alkaline and calcareous soils lock up nutrients and what to do",
      desc="Why alkaline and calcareous soils make zinc, iron, manganese and phosphorus hard to reach, how it slows soil life, and what growers do about it.",
      answer="In alkaline and calcareous soils, zinc, iron, manganese and phosphorus become hard for crops to take up, and soil microbes can also be affected. The soil may hold the nutrient yet the crop cannot reach it. Test pH first, add organic matter, use the right form of each nutrient and ask a lab before trying to lower pH.",
      sections=[
       ("What high pH soil is", [
         ("html", f'<p>FAO describes calcareous soils as soils with <a href="https://www.fao.org/soils-portal/soil-management/management-of-some-problem-soils/calcareous-soils/zh" rel="noopener">more than 15 percent calcium carbonate</a>. They are often low in organic matter and short of nitrogen, phosphorus, zinc and iron. A University of Arizona guide says calcite pushes pH to 8.2 or above in desert soils.</p>'),
         ("html", f'<p>On a Soil Health Card, ICAR-IISS treats pH above 7.0 as alkaline (<a href="https://iiss.icar.gov.in/eMagazine/v4i1/12.pdf" rel="noopener">limits</a>). See <a href="/guides/soil-health-card-how-to-read">how to read your card</a>.</p>')]),
       ("Which nutrients become hard to reach", [
         ("html", f'<p>A Florida extension guide to calcareous soils explains the chemistry: <a href="https://ask.ifas.ufl.edu/ch086" rel="noopener">zinc and manganese form low-solubility compounds at high pH, iron is far less soluble at pH 8, bicarbonate disturbs iron uptake, and applied phosphorus fixes with calcium</a>. The University of Arizona guide lists copper, iron, zinc and manganese as hard to take up at high pH and phosphorus as bound by calcium and magnesium.</p>'),
         ("html", f'<p>FAO adds that <a href="https://www.fao.org/soils-portal/soil-management/management-of-some-problem-soils/calcareous-soils/zh" rel="noopener">too much phosphorus can bring on zinc or iron deficiency</a>. So more phosphate is not the cure for a weak crop on alkaline soil.</p>'),
         ("html", '<p>For crop signs and fixes, see <a href="/micronutrients/iron/iron-chlorosis-calcareous-soil">iron chlorosis in calcareous soil</a>, <a href="/micronutrients/zinc">zinc</a> and <a href="/micronutrients/manganese">manganese</a>.</p>')]),
       ("What it does to soil life", [
         ("html", '<p>Microbes prefer different pH ranges, and an ICAR-CSSRI study found fewer bacteria and fungi in soil whose pH was raised by alkali irrigation water. See <a href="/guides/soil-microbial-activity">why soil microbes do not grow: the five conditions</a>.</p>')]),
       ("What growers do", [
         ("html", f'<p>FAO says heavy manure helps prevent iron and zinc deficiency, zinc sulphate corrects zinc, and urea or ammonia should not be left on the surface because <a href="https://www.fao.org/soils-portal/soil-management/management-of-some-problem-soils/calcareous-soils/zh" rel="noopener">ammonia can be lost to the air</a>. Phosphorus should be water-soluble and banded.</p>'),
         ("html", f'<p>The Florida guide recommends foliar zinc and manganese in place of soil application, chelated iron chosen for the pH (<a href="https://ask.ifas.ufl.edu/ch086" rel="noopener">DTPA at 7.5 or below, EDDHA above 7.5</a>), and notes that elemental sulphur is the most effective acidifying material pound for pound. How much a soil needs depends on its calcium carbonate, so take the amount from a lab, not from a rule of thumb.</p>'),
         ("html", f'<p>The Arizona guide stresses testing soil, plant tissue and irrigation water, using gypsum or elemental sulphur where sodium is the problem, and keeping organic matter because it <a href="https://extension.arizona.edu/publication/understanding-nutrient-dynamics-desert-soil" rel="noopener">binds salts</a>. Boron can be short in low-organic-matter soils, while molybdenum is highly available at high pH. See <a href="/guides/hard-compact-soil">hard soil</a> and <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a>.</p>')]),
       ("If you farm organically", [
         ("html", '<p>Under India\'s organic standard, zinc, iron, manganese and sulphur are listed as restricted inputs and gypsum as permitted, so your certification body decides what you may use. See <a href="/guides/organic-farming-myths">the organic farming myths</a>. We make inputs. Test your soil before you buy anything, from us or anyone.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://www.fao.org/soils-portal/soil-management/management-of-some-problem-soils/calcareous-soils/zh" rel="noopener">FAO page on calcareous soils</a>, the <a href="https://ask.ifas.ufl.edu/ch086" rel="noopener">University of Florida IFAS guide on calcareous soils</a>, the <a href="https://extension.arizona.edu/publication/understanding-nutrient-dynamics-desert-soil" rel="noopener">University of Arizona desert soil guide</a> and the <a href="https://iiss.icar.gov.in/eMagazine/v4i1/12.pdf" rel="noopener">ICAR-IISS article with Soil Health Card limits</a> on 30 November 2026. The Florida guide is written for citrus, so use it for the chemistry, and ask your local lab or KVK for doses for your crop.</p>')])],
      faq=[("What is high pH soil?", "Soil with a pH above 7, called alkaline. Calcareous soils contain more than 15 percent calcium carbonate, according to FAO, and are usually alkaline."),
           ("Which nutrients are hard to get in alkaline soil?", "Zinc, iron, manganese, copper and phosphorus are the main ones, because they form less soluble compounds at high pH."),
           ("Does adding more phosphorus help alkaline soil?", "Not necessarily. Phosphorus fixes with calcium, and too much can bring on zinc or iron deficiency, according to FAO."),
           ("How can I manage alkaline soil?", "Test pH, add organic matter, use the right form of each nutrient, consider foliar zinc or manganese, and ask a lab before trying to lower pH."),
           ("Can sulphur lower soil pH?", "Elemental sulphur is described as the most effective acidifier pound for pound, but the amount depends on the soil's calcium carbonate, so use a lab recommendation.")]),
 dict(slug="saline-soil-white-crust-salt-affected", date="2026-11-30",
      title="Saline Soil: Why Salt Stops Crops and How It Is Washed Out",
      h1="Saline soil: why salt stops crops growing and how growers wash it out",
      desc="What makes a soil saline, why salt keeps water from roots, how leaching and drainage remove it, and why gypsum is not the answer for every salty soil.",
      answer="A saline soil has enough soluble salt in the root zone that plants struggle to take up water, even when the soil is wet. FAO says leaching with good water, backed by drainage, is the most effective way to remove it. Test electrical conductivity first, because salty soil and sodic soil need different treatment.",
      sections=[
       ("What makes a soil saline", [
         ("html", '<p>FAO describes saline soils as those with <a href="https://www.fao.org/4/x5871e/x5871e04.htm" rel="noopener">an electrical conductivity of the saturation extract above 4 dS/m</a> and a paste pH below 8.2, often near neutral. ICAR-CSSRI uses the same limits for India: ECe 4 dS/m or more, pH below 8.2 and exchangeable sodium below 15 percent. Some soil scientists now use 2 dS/m as the boundary, FAO notes.</p>'),
         ("html", '<p>ICAR says about <a href="https://icar.org.in/node/4602" rel="noopener">6.73 million hectares, 2.1 percent of India</a> is salt affected. In the ICAR-CSSRI Bharuch manual, <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/10792/1/Reclamation%20and%20Management.pdf" rel="noopener">Gujarat is listed with about 2.2 million hectares</a>, most of it saline.</p>')]),
       ("Why salt stops crops", [
         ("html", '<p>FAO explains that the main effect is <a href="https://www.fao.org/4/x5871e/x5871e04.htm" rel="noopener">less water available to plants</a>: the more salt in the soil water, the harder the root must pull to take water in. A salty soil can be wet and still leave the crop short of water. Individual ions can also be toxic.</p>'),
         "So wilting in a wet field, a white crust on the surface, patchy germination and stunted patches can all point to salt. Only a test can tell salt from other causes.",
         ("html", '<p>Salt also affects soil life. See <a href="/guides/soil-microbial-activity">why soil microbes do not grow: the five conditions</a> and <a href="/guides/high-ph-soil-alkaline-calcareous">high pH soil</a>.</p>')]),
       ("How salt is removed", [
         ("html", '<p>FAO says <a href="https://www.fao.org/4/x5871e/x5871e04.htm" rel="noopener">leaching, by ponding fresh water so it soaks through, is by far the most effective way</a> to remove salt from the root zone. As a rule of thumb it quotes that a depth of water equal to the soil depth removes nearly 80 percent of the salt. That is a general rule, not a prescription for your field.</p>'),
         ("html", '<p>Leaching only works if the salty water can leave. FAO says <a href="https://www.fao.org/4/x5871e/x5871e04.htm" rel="noopener">drainage is the only way to control the water table</a>, which should be kept below about 1.5 to 3 metres. ICAR-CSSRI describes <a href="https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf" rel="noopener">sub-surface drainage as an efficient answer to the twin problems of waterlogging and salinity</a>.</p>'),
         ("html", '<p>FAO adds that an amendment such as gypsum <a href="https://www.fao.org/4/x5871e/x5871e04.htm" rel="noopener">may not be needed</a> for saline soils, because the problem is salt, not sodium on the clay. If your test shows high sodium too, see <a href="/guides/sodic-soil-gypsum-reclamation">sodic soil and gypsum</a>.</p>')]),
       ("What you can do on your farm", [
         "Get the soil and the irrigation water tested for electrical conductivity before spending money. Ask the lab for pH and sodium too.",
         ("html", '<p>Add carbon steadily and keep the soil covered. See <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a> and <a href="/guides/soil-temperature-mulching">soil temperature and mulching</a>. These help soil life; they do not remove salt.</p>'),
         "Ask your local agriculture university or ICAR centre which crops and varieties tolerate salt in your district.",
         ("html", '<p>As FAO says, leaching works only with drainage, so plan where the salty water will go before you flood a field.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://www.fao.org/4/x5871e/x5871e04.htm" rel="noopener">FAO: Saline soils and their management</a>, <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/10792/1/Reclamation%20and%20Management.pdf" rel="noopener">the ICAR-CSSRI Bharuch technical manual</a>, <a href="https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf" rel="noopener">the ICAR-CSSRI 2025 training manual</a> and <a href="https://icar.org.in/node/4602" rel="noopener">an ICAR news item</a> on 30 November 2026. FAO and CSSRI figures differ slightly in places; we give the source beside each number. We did not find a source for the crop-by-crop salt tolerance list, so we leave it to your agriculture university.</p>')])],
      faq=[("What is saline soil?", "Soil with a saturation-extract electrical conductivity above 4 dS/m, a pH below 8.2 and low exchangeable sodium, according to FAO and ICAR-CSSRI."),
           ("Why does salt stop plants growing in wet soil?", "Salt makes less water available to roots. FAO explains that the salty soil water holds on to water, so the crop can wilt even when the soil is wet."),
           ("How is saline soil reclaimed?", "FAO calls leaching with good water, backed by drainage, the most effective method. Without drainage the salt can come back up."),
           ("Does gypsum fix saline soil?", "Not by itself. FAO says an amendment may not be needed for saline soils; gypsum is for sodic soils where sodium sits on the clay."),
           ("How much of India has salt-affected soil?", "ICAR says about 6.73 million hectares, 2.1 percent of the country's area.")]),
 dict(slug="sodic-soil-gypsum-reclamation", date="2026-11-30",
      title="Sodic Soil and Gypsum: How Calcium Replaces Sodium",
      h1="Sodic soil and gypsum: how calcium pushes sodium off the clay",
      desc="What sodic (alkali) soil is, why it turns hard and crusts, how gypsum works, why the amount must come from a soil test, and where organic matter helps.",
      answer="A sodic soil carries too much sodium on its clay, so it seals, crusts and drains badly. Gypsum supplies soluble calcium that replaces the sodium, and the sodium is then washed out. The amount depends on a soil test. Gypsum is listed as permitted under India's organic standard.",
      sections=[
       ("What a sodic soil is", [
         ("html", '<p>FAO defines sodic soils by <a href="https://www.fao.org/4/x5871e/x5871e05.htm" rel="noopener">an exchangeable sodium percentage above 15</a>, with a saturated-paste pH of 8.2 or more and in extreme cases above 10.5. Their electrical conductivity is often below 4 dS/m, so the soil may show no salt crust at all. ICAR-CSSRI says <a href="https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf" rel="noopener">pH 8.2 is a more realistic boundary than 8.5</a>.</p>'),
         ("html", '<p>ICAR-CSSRI lists about <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/10792/1/Reclamation%20and%20Management.pdf" rel="noopener">3.77 million hectares of India as sodic</a>. Another ICAR page gives a different figure, so treat the area numbers as approximate. For soil that is both salty and sodic, see <a href="/guides/saline-soil-white-crust-salt-affected">saline soil</a>.</p>')]),
       ("What it does to the field", [
         ("html", '<p>In sodic soil the harm comes mostly from poor soil structure: it <a href="https://www.fao.org/4/x5871e/x5871e05.htm" rel="noopener">disperses, seals and drains slowly</a>. FAO also lists sodium, molybdenum and boron among elements that can be toxic in sodic soils. Hard, sealed ground also starves soil life of air. See <a href="/guides/hard-compact-soil">hard soil</a> and <a href="/guides/high-ph-soil-alkaline-calcareous">high pH soil</a>.</p>')]),
       ("How gypsum works", [
         ("html", '<p>FAO says reclaiming a sodic soil <a href="https://www.fao.org/4/x5871e/x5871e05.htm" rel="noopener">requires removing part or most of the exchangeable sodium and replacing it with calcium</a>. Gypsum is <a href="https://www.fao.org/4/x5871e/x5871e05.htm" rel="noopener">a direct source of soluble calcium</a> and the most widely used amendment because it is the cheapest and most abundant. The calcium takes the sodium\'s place on the clay and the sodium is then leached down with water.</p>'),
         ("html", '<p>ICAR-CSSRI says gypsum is applied at <a href="https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf" rel="noopener">50 percent of the gypsum requirement</a> for traditional rice and wheat varieties, mixed into the top 15 cm. The requirement comes from a soil test. FAO\'s worked example gives about 1.96 tonnes per hectare for one set of numbers, which is only an example. Do not copy a rate from a page; get your soil tested.</p>'),
         ("html", '<p>CSSRI also notes that gypsum is <a href="https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf" rel="noopener">used as an ameliorant and as a source of calcium and sulphur</a>. Sulphur and pyrite work too but, FAO says, more slowly.</p>')]),
       ("Where organic matter helps", [
         ("html", '<p>FAO says straw, farmyard manure and green manure help dissolve calcium compounds in the soil, <a href="https://www.fao.org/4/x5871e/x5871e05.htm" rel="noopener">but this is a slow process</a>. In one barley trial it reports, gypsum gave 3.10 t/ha while farmyard manure alone gave 0.29 t/ha. CSSRI reports that <a href="https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf" rel="noopener">municipal solid waste compost together with gypsum can work better than either alone</a>. This is a result from published trials, not a promise for your field.</p>'),
         ("html", '<p>For carbon, see <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a>.</p>')]),
       ("If you farm organically", [
         ("html", '<p>Under India\'s organic standard, gypsum is listed as permitted and sulphur as restricted. Your certification body has the final word. See <a href="/guides/micronutrients-in-organic-farming">micronutrients in organic farming</a> and <a href="/guides/organic-farming-myths">the organic farming myths</a>.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://www.fao.org/4/x5871e/x5871e05.htm" rel="noopener">FAO: Sodic soils and their management</a>, <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/10792/1/Reclamation%20and%20Management.pdf" rel="noopener">the ICAR-CSSRI Bharuch manual</a>, <a href="https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf" rel="noopener">the ICAR-CSSRI 2025 training manual</a> and the NPOP 8th edition on 30 November 2026. The Bharuch manual itself gives pH 8.2 in one table and 8.5 in its text, so we quote the boundary the training manual prefers. We do not give a field rate.</p>')])],
      faq=[("What is sodic soil?", "Soil with an exchangeable sodium percentage above 15 and a pH of 8.2 or more, according to FAO and ICAR-CSSRI. It seals, crusts and drains slowly."),
           ("How does gypsum fix sodic soil?", "Gypsum supplies soluble calcium that replaces sodium on the clay. The sodium is then washed down with water."),
           ("How much gypsum should I use?", "The amount comes from a soil test (the gypsum requirement). ICAR-CSSRI suggests 50 percent of it for traditional rice and wheat varieties, mixed into the top 15 cm."),
           ("Can manure alone reclaim sodic soil?", "FAO says organic matter helps but is slow. In one barley trial it reports, farmyard manure alone did far less than gypsum."),
           ("Is gypsum allowed in organic farming?", "Gypsum is listed as permitted in India's NPOP standard. Check with your certification body.")]),
 dict(slug="npop-allowed-restricted-prohibited-inputs", date="2026-11-30",
      title="NPOP Inputs List: Permitted, Restricted and Prohibited",
      h1="What inputs does India's organic standard allow, restrict or prohibit?",
      desc="Annex 3 of India's NPOP organic standard explained as two tables: fertilisers and soil conditioners, and pest and disease control, with the rules that sit behind them.",
      answer="India's NPOP standard (8th edition, 2024) sorts inputs into permitted, restricted and prohibited. Restricted does not mean banned: it means use only under conditions your certification body sets. Synthetic nitrogen fertilisers are prohibited. Trace elements, sulphur, rock phosphate and low-chloride potash are restricted. Gypsum and Epsom salt are permitted.",
      sections=[
       ("How to read the list", [
         ("html", '<p>NPOP Annex 3 marks every input as permitted, restricted or prohibited. The annex defines restricted as meaning <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">the conditions and procedure for use are subject to conditions</a>. In practice your certification body decides whether, when and how much.</p>'),
         ("html", '<p>Two rules sit behind the list. Section 3.1.9 says permission to use restricted fertilisers <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">shall only be given when other fertility management practices have been optimized or exhausted</a>. And the standard says all synthetic nitrogenous fertilizers are prohibited. This page is our reading of a long document, so check the annex itself before you act.</p>')]),
       ("Fertilisers and soil conditioners (Annex 3(1))", [
         ("html", '<p>Based on <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">Annex 3(1), Products for use in fertilising and soil conditioning</a>:</p>'),
         _T([
           ["Permitted", "Farm-made manure, poultry manure, slurry and cow urine (after controlled fermentation and dilution); crop residues and green manure; straw and other mulches; compost from plant residues; untreated sawdust and wood shavings; natural calcium carbonate (chalk, limestone); gypsum (calcium sulphate); Epsom salt (magnesium sulphate); clay (bentonite, perlite, zeolite); calcium chloride; sodium chloride; egg shells from the organic farm; bacterial preparations (biofertilizers); biochar; panchagavya; plant preparations and botanical extracts"],
           ["Restricted", "Bought-in manure, slurry and cow urine (factory-farming sources not permitted); compost from carbon-based residues; blood, meat, bone, fish, feather and similar meals; vermicompost; seaweed and algae products; sewage sludge and urban compost from monitored sources; basic slag; rock phosphate and other natural phosphates; pulverised rock and stone meal; calcareous and magnesium rock; low-chloride potash and potassium sulphate; sulphur; the trace elements boron, iron, manganese, molybdenum and zinc; wood ash from untreated wood"],
           ["Prohibited", "All synthetic nitrogenous fertilizers; human excrement"]],
           ["Status", "Examples listed in the annex"]),
         ("html", '<p>We left out peat because the table, as we could read it, gave two different statuses. Check it in the printed annex. See <a href="/guides/micronutrients-in-organic-farming">micronutrients in organic farming</a> and <a href="/guides/sodic-soil-gypsum-reclamation">sodic soil and gypsum</a> for how some of these items are used.</p>')]),
       ("Pest and disease control (Annex 3(2))", [
         ("html", '<p>Based on <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">Annex 3(2), Products for plant pest and disease control</a>, which says these products should only be used when absolutely necessary:</p>'),
         _T([
           ["Permitted", "Neem preparations; plant extracts such as garlic; soft soap (potassium soap); Trichoderma and Bacillus preparations; viral preparations; release of parasites, predators and sterilised insects; pheromones in traps; sticky and mechanical traps; homeopathic and Ayurvedic preparations; fatty acids and several plant oils (not for use as herbicides)"],
           ["Restricted", "Neem oil; pyrethrins; copper salts such as Bordeaux mixture, as a fungicide under the certification body's supervision; sulphur and lime sulphur; diatomaceous earth; lecithin; vinegar; sodium and potassium bicarbonate; kaolin; carbon dioxide"],
           ["Prohibited", "Tobacco tea and tobacco extracts; ethyl alcohol; mineral powders such as stone meal; all synthetic herbicides, fungicides, insecticides and other pesticides; ethylene oxide; genetically engineered organisms"]],
           ["Status", "Examples listed in the annex"]),
         "Notice that stone meal appears as restricted for fertilising but prohibited for pest control. The same material can have different status depending on the use."]),
       ("Commercial products need approval", [
         ("html", '<p>Section 3.1.10 says <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">commercial products used as inputs shall be evaluated by the certification body under Annex 3(3) before approval</a>. Annex 3(3) says an input must meet all six requirements: necessity, nature and way of production, environment, human health and quality, ethical aspects and socio-economic aspects. Producers must also keep documents showing why a pest-control product was needed.</p>')]),
       ("What this means when you buy", [
         "Being on the list does not make a particular bag acceptable. Ask your certification body, in writing, before you buy or apply any input, and keep the bill, label and your records.",
         ("html", '<p>We make inputs. We do not claim any of our products is approved for NPOP use; that decision belongs to your certification body. Test your soil first: see <a href="/guides/soil-health-card-how-to-read">how to read your Soil Health Card</a>, and for the bigger picture <a href="/guides/organic-farming-myths">the organic farming myths</a>.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">the NPOP Regulation, 8th edition 2024</a>, covering sections 3.1.7 to 3.1.12 and Annexes 3(1) to 3(3), on 30 November 2026. The tables were read from a PDF text layer, so row groupings may be imperfect. Where the annex printed a condition we kept it; where it printed none we did not invent one.</p>')])],
      faq=[("What does restricted mean in NPOP?", "The annex says restricted means the conditions and procedure for use are subject to conditions. In practice the certification body decides."),
           ("Are synthetic nitrogen fertilisers allowed in organic farming in India?", "No. NPOP section 3.1.9 says all synthetic nitrogenous fertilizers are prohibited."),
           ("Is gypsum permitted under NPOP?", "Yes, calcium sulphate (gypsum) and natural calcium carbonate are listed as permitted in Annex 3(1)."),
           ("Are zinc and boron allowed in organic farming?", "They are listed as restricted trace elements, along with iron, manganese and molybdenum. Use needs the certification body's approval."),
           ("Can I use any commercial product if it is on the list?", "No. NPOP says commercial products must be evaluated by the certification body under Annex 3(3) before use.")]),
 dict(slug="converting-to-organic-farming-transition-years", date="2026-11-30",
      title="Converting to Organic Farming: The Transition Years",
      h1="Converting to organic farming: what the conversion period is and how to plan the transition years",
      desc="What India's NPOP standard requires during conversion, what Indian studies report about yields and soil in the transition years, and a soil-first checklist.",
      answer="Under India's NPOP standard, annual crops need at least two years of organic management before sowing, and perennials three years before the first organic harvest. Produce from these years cannot be sold as organic. Indian reviews report that yields often dip at first and recover after some years, but results differ by crop, water and soil. Plan money and soil together.",
      sections=[
       ("What the conversion period is", [
         ("html", '<p>NPOP says establishing an organic system and building soil fertility <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">requires an interim period, known as the Conversion Period</a>. For annual and biennial crops the standard asks for <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">at least two years of organic management before sowing</a>. For perennials, <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">the first harvest may be certified as organic after at least three years</a>. The certification body can extend or shorten the period depending on the land\'s past use and conditions.</p>'),
         ("html", '<p>All the organic requirements apply from the start. The standard says the period <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">may be calculated from the date of the first inspection</a> by the certification body. In-conversion years are called IC 1, IC 2 and, for perennials, IC 3.</p>'),
         ("html", '<p>Produce from these years has a rule that matters for your income: <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">organic products in conversion shall not be sold as organic</a>, and the Indian organic logo cannot be used on them. There are narrow exceptions, such as single-crop food or feed after 12 months of conversion. A shorter period is possible as an exception where there is documentary proof, for example land under PGS for three continuous years, or untreated hilly land in the notified Himalayan states, and the final decision rests with the NAB sub-committee.</p>')]),
       ("What Indian studies report about the transition years", [
         ("html", '<p>An ICAR-IISS review says <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/94467/37896/243371" rel="noopener">productivity on average dips by 6.7 percent in the first year</a>, notes farmers\' claims of up to 30 percent drop, and says recovery comes <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/94467/37896/243371" rel="noopener">after 4 to 5 years</a> on irrigated farms. It adds that a time lag of three years is the major constraint for small landholders.</p>'),
         ("html", '<p>A UAS Dharwad review of long-term trials says that at the network centres yields <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/118187/45622/308865" rel="noopener">were noted lower in the initial years and attained comparable outputs by the 4th and 5th years</a>. The same review reports organic yields 5 to 12 percent lower under irrigation and 7 to 15 percent higher in rainfed, water-deficit conditions.</p>'),
         ("html", '<p>It is not one story. In a ten-year ICAR-CRIDA trial in Telangana, pigeonpea yield was <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10206170" rel="noopener">similar under organic and chemical systems from the first year</a>, while greengram declined from the fourth year and sunflower from the eighth. An interview study of farmers in Punjab and Uttarakhand found <a href="https://orgprints.org/24434/1/24434.pdf" rel="noopener">about three years of lowered yield in Punjab</a>, but low-input farms in Uttarakhand often saw an immediate increase.</p>'),
         "These are published results for particular crops, places and farming systems. They are not a forecast for your field, and we promise none."]),
       ("A soil-first plan", [
         ("html", '<p>NPOP asks that soil fertility be kept up through <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">legumes or deep-rooted plants, green manures, crop rotation and organic inputs</a>, and that bought-in biofertilizers be <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">supplementary, not a replacement for nutrient recycling</a>. The Dharwad review also stresses frequent return of organic matter and rotations that count the nitrogen from legumes.</p>'),
         ("html", '<p>Our reading of this: the conversion years are for rebuilding what the soil needs. Check each condition in turn: <a href="/guides/soil-health-card-how-to-read">read your Soil Health Card</a>, raise <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a>, fix <a href="/guides/hard-compact-soil">hard soil</a>, keep soil <a href="/guides/soil-temperature-mulching">covered</a> and <a href="/guides/soil-moisture-and-soil-life">at the right moisture</a>, and understand <a href="/guides/biofertilizers-what-they-can-and-cannot-do">what biofertilizers can and cannot do</a>. Any trace-element shortage still needs a decision: see <a href="/guides/can-farm-inputs-fix-zinc-boron-molybdenum">can farm inputs fix zinc, boron or molybdenum</a>.</p>')]),
       ("Questions to settle before you start", [
         "Which inputs will your certification body accept? Read the <a href=\"/guides/npop-allowed-restricted-prohibited-inputs\">list of allowed, restricted and prohibited inputs</a>, then ask in writing.",
         ("html", '<p>Can you convert part of the farm first? We found no crop-specific rule on partial conversion in the sections we read, but the standard does require <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">physical barriers to prevent co-mingling and contamination</a> between organic and conventional parts. Ask your certification body.</p>'),
         ("html", '<p>How will you cover the income gap? The ICAR-IISS review says it found no empirical Indian studies comparing the economic returns of organic and conventional farms, so plan your cash flow on your own numbers, not on a promise.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP Regulation, 8th edition 2024, sections 3.1.1 to 3.1.5</a>, <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/94467/37896/243371" rel="noopener">the ICAR-IISS review on constraints in organic farming</a>, <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/118187/45622/308865" rel="noopener">the UAS Dharwad review on organic farming and long-term trials</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10206170" rel="noopener">the ICAR-CRIDA ten-year trial</a> and <a href="https://orgprints.org/24434/1/24434.pdf" rel="noopener">an interview study of Indian organic farmers</a> on 30 November 2026. The ICAR-IISS and UAS Dharwad papers are reviews, not trials, and the figures differ between studies, so we name each source. We give no yield prediction.</p>')])],
      faq=[("How long is the conversion period under NPOP?", "At least two years of organic management before sowing for annual crops, and three years before the first organic harvest for perennials. The certification body can extend or reduce it."),
           ("Can I sell produce from the conversion years as organic?", "No. NPOP says organic products in conversion shall not be sold as organic, and the Indian organic logo cannot be used on them."),
           ("Do yields fall when you convert to organic?", "Indian reviews report that yields often dip in the first years and recover after about four or five years, but a ten-year ICAR trial found pigeonpea similar from the first year. Results vary by crop, water and soil."),
           ("Can I convert part of my farm?", "We found no crop-specific partial conversion rule in the sections we read. NPOP requires physical barriers between organic and conventional parts, so ask your certification body."),
           ("Is the conversion period always two years?", "No. It can be longer or shorter depending on the past use of the land, and NPOP allows documented exceptions such as three years under PGS or untreated hilly land.")]),
 dict(slug="organic-certification-india-npop-pgs-jaivik-bharat", date="2026-11-30",
      title="Organic Certification in India: NPOP, PGS-India and Jaivik Bharat",
      h1="Organic certification in India: NPOP, PGS-India and the Jaivik Bharat logo explained",
      desc="The two routes to organic certification in India, how they differ, what the Jaivik Bharat logo and FSSAI rules say, and what we could not confirm.",
      answer="India has two routes to certify organic food: NPOP, a third-party system run through accredited certification bodies, and PGS-India, a government peer-verification system for the local market. The FSSAI Organic Foods Regulations 2017 are based on both, and the Jaivik Bharat logo is the unified mark. Check the current FSSAI rules before you sell or label anything.",
      sections=[
       ("Two routes", [
         ("html", '<p>The Jaivik Bharat portal says <a href="https://jaivikbharat.fssai.gov.in/" rel="noopener">organic foods may be certified under NPOP or PGS</a>. It lists 28 accredited certification bodies under NPOP. The Food Safety and Standards (Organic Foods) Regulations, 2017 are, the portal says, <a href="https://jaivikbharat.fssai.gov.in/" rel="noopener">based on the standards of NPOP and PGS-India</a>.</p>'),
         _T([
           ["How it works", "Third-party certification by an accredited certification body", "Peer verification by a local group of farmers, run as a government programme"],
           ["Market", "The PGS-India FAQ describes third-party systems as meant for processed produce for international markets", "The FAQ says PGS-India is applicable for the local and domestic market, and PGS products cannot be exported as organic"],
           ["Who can join", "Operators who apply to an accredited certification body", "Groups of at least 5 farmers in the same or nearby villages; individuals only as an interim arrangement of up to 2 years"],
           ["Cost", "The FAQ calls third-party certification cost intensive", "The FAQ says PGS needs no third party and is low cost, and gives no per-farmer fee"]],
           ["", "NPOP (third-party)", "PGS-India"]),
         ("html", '<p>Both rows about market and cost come from the <a href="https://pgsindia-ncof.gov.in/faqs" rel="noopener">PGS-India FAQ</a>, which is written by the PGS side, so check the NPOP side with an accredited certification body.</p>')]),
       ("How PGS-India verification works", [
         ("html", '<p>According to the <a href="https://pgsindia-ncof.gov.in/faqs" rel="noopener">PGS-India FAQ</a>, farmers in a similar area inspect and verify each other\'s practices. The local group meets at least six times a year, each member attends at least three of those meetings, and members cannot review each other in turn. A group\'s land should not be dominated by one member: no member may hold more than one third of the group\'s land. Regional Councils act as the appeal authority, and the government runs surveillance and random residue testing.</p>'),
         ("html", '<p>PGS-Green is the status for land in its conversion period, <a href="https://pgsindia-ncof.gov.in/faqs" rel="noopener">not a diluted version of organic</a>. See <a href="/guides/converting-to-organic-farming-transition-years">converting to organic farming</a>.</p>'),
         ("html", '<p>An FSSAI newsletter quoting its chairperson says PGS <a href="https://www.fssai.gov.in/upload/media/FSSAI_NEws_PGS_Express_25_09_2019.pdf" rel="noopener">ensures traceability until the product is in the custody of the group, which makes it ideal for local direct sales</a>.</p>')]),
       ("The Jaivik Bharat logo", [
         ("html", '<p>The portal describes the unified logo as <a href="https://jaivikbharat.fssai.gov.in/" rel="noopener">an identity mark to distinguish organic products from non-organic ones</a> and says every certified organic food container shall carry it. It also notes that use of the logo takes effect once it is notified in the Gazette of India. A news report says the regulations were notified in December 2017, with businesses given until 1 July 2018 to comply.</p>'),
         "NPOP separately says organic products still in conversion cannot be sold as organic and cannot carry the Indian organic logo."]),
       ("What we could not confirm", [
         ("html", '<p>A 2019 news report says FSSAI relaxed the rules until 1 April 2020 so that <a href="https://fssai.gov.in/upload/media/FSSAI_News_Organic_BusinessLine_08_04_2019.pdf" rel="noopener">small original producers with organic turnover up to Rs 12 lakh could sell directly to consumers without certification</a>, and aggregators up to Rs 50 lakh, but not under the logo. That date has passed and we could not find an extension in the pages we read. Do not rely on it. Check the current FSSAI rules.</p>'),
         "The FSSAI pages that give the exact labelling wording would not load for us, so this page does not say when the word organic can appear on a label. We also could not confirm whether PGS-India and NPOP products carry different logos."]),
       ("Questions to ask before you choose", [
         "Where will you sell: your village and city, or other states and export? That decides the route more than anything else.",
         "Can you form or join a group of five or more nearby farmers, or do you need to certify alone?",
         ("html", '<p>Which inputs will the body accept? See <a href="/guides/npop-allowed-restricted-prohibited-inputs">the list of allowed, restricted and prohibited inputs</a>, and plan <a href="/guides/converting-to-organic-farming-transition-years">your transition years</a>. We make inputs and do not certify anyone. Ask the certification body or your PGS regional council, in writing.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read <a href="https://pgsindia-ncof.gov.in/faqs" rel="noopener">the PGS-India FAQ</a>, <a href="https://jaivikbharat.fssai.gov.in/" rel="noopener">the Jaivik Bharat portal</a>, <a href="https://www.fssai.gov.in/upload/media/FSSAI_NEws_PGS_Express_25_09_2019.pdf" rel="noopener">an FSSAI newsletter on PGS</a> and <a href="https://fssai.gov.in/upload/media/FSSAI_News_Organic_BusinessLine_08_04_2019.pdf" rel="noopener">a 2019 BusinessLine report</a> on 30 November 2026. The two news items are secondary reports, not regulations. The FSSAI organic food pages returned no text to us, so the Organic Foods Regulations themselves were not read.</p>')])],
      faq=[("What are the routes to organic certification in India?", "NPOP, a third-party system run through accredited certification bodies, and PGS-India, a government peer-verification programme. The Jaivik Bharat portal says organic foods may be certified under either."),
           ("Can PGS-India produce be exported as organic?", "No. The PGS-India FAQ says PGS products cannot be exported to other countries as organic; it is for the local and domestic market."),
           ("How many farmers do you need for PGS-India?", "A group of at least five, in the same or nearby villages, according to the PGS-India FAQ. Individual registration is an interim arrangement."),
           ("What is the Jaivik Bharat logo?", "The unified identity mark meant to distinguish organic from non-organic products under the FSSAI Organic Foods Regulations 2017."),
           ("Can small farmers sell organic without certification?", "A 2019 report says FSSAI relaxed this until April 2020 for small producers selling directly. We could not confirm it still applies, so check the current FSSAI rules.")]),
 dict(slug="hybrid-and-high-yield-crops-nutrient-demand", date="2026-11-30",
      title="Hybrid and High-Yield Crops: Right Nutrient, Form and Time",
      h1="Hybrid and high-yield crops: why the right nutrient at the right time matters more than the most nutrient",
      desc="What Indian and Asian trials say about when hybrid maize and rice take up nutrients, why split timing matters, and why more fertiliser is not always better.",
      answer="Studies of hybrid maize and rice show that timing and balance matter. In a Rajasthan maize trial, spreading nitrogen over five splits beat the usual three-split schedule. In rice, hybrids mainly improved nitrogen and phosphorus uptake after heading. But more fertiliser was not always better, and one study found inbred rice did as well or better under reduced nitrogen.",
      sections=[
       ("What the trials compare", [
         "A hybrid or a high-yielding variety moves more grain, so it has more to feed. That is the idea behind this page, and it is why we ask three questions of any crop plan: which nutrient, in what form and at what time.",
         ("html", '<p>The trials below are not about organic farming. They are fertiliser trials on hybrid maize in Rajasthan and West Bengal and on rice in China, and we use them only to learn how high-yield crops take up nutrients. They do not tell you what an organic source can supply; that is a separate question we have not measured.</p>')]),
       ("Timing matters", [
         ("html", '<p>In a trial on a single-cross maize hybrid at Udaipur, a schedule that split nitrogen as 10:30:30:20:10 across five stages gave <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/295/277/621" rel="noopener">3.93 tonnes per hectare against 3.31 for the control three-split schedule</a>, about 19 percent more by our arithmetic. The author credits <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/295/277/621" rel="noopener">the availability of nitrogen from the early stage to the grain-filling stage</a>. This is one hybrid, two seasons, on one soil.</p>'),
         ("html", '<p>In a Guangzhou study of hybrid and inbred indica rice, hybrids averaged <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11422115/" rel="noopener">8.07 and 7.22 tonnes per hectare in early and late seasons, 12.29 and 13.75 percent above inbred rice</a>. The authors write that hybrid rice <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11422115/" rel="noopener">mainly improved post-heading nitrogen and phosphorus uptake and transport, while not total nitrogen and phosphorus uptake</a>, and call the period from heading to maturity critical.</p>'),
         ("html", '<p>In a West Bengal trial on three modern maize hybrids, nitrogen was applied as 40 percent at sowing and two 30 percent top-dressings, with phosphorus and potash at sowing. We could read only part of that paper, so we do not quote its uptake figures.</p>')]),
       ("More is not automatically better", [
         ("html", '<p>The same West Bengal trial found that <a href="https://www.frontiersin.org/articles/10.3389/fpls.2020.01307/full" rel="noopener">75 percent of the recommended dose was sufficient to achieve the attainable yield at the study location</a>, with total phosphorus and potash accumulation highest at 125 percent. The authors also report that the three hybrids did not differ significantly in yield.</p>'),
         ("html", '<p>A two-site rice trial reached a harder conclusion: <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7260172" rel="noopener">inbred varieties showed higher nitrogen absorption efficiency, recovery efficiency and partial factor productivity than hybrids, regardless of nitrogen input level</a>. Hybrids had more biomass but did not beat inbreds on yield or nitrogen-use efficiency under dense planting.</p>'),
         "So a hybrid is not a reason by itself to pour on more. The studies point to a plan matched to the crop, soil and season."]),
       ("Balance and form", [
         "None of these trials compared forms of a nutrient, such as nitrate against ammonium or quick against slow release. They used urea, single superphosphate and muriate of potash. So we cannot say from them which form is best.",
         ("html", '<p>For micronutrients, the form and the soil decide whether the crop can reach them. See <a href="/guides/high-ph-soil-alkaline-calcareous">high pH soil</a>, <a href="/guides/micronutrients-in-organic-farming">micronutrients in organic farming</a> and <a href="/micronutrients">our micronutrient guides</a>. For how soil life helps release what is already in the soil, see <a href="/guides/biofertilizers-what-they-can-and-cannot-do">what biofertilizers can and cannot do</a>.</p>')]),
       ("What to do in your field", [
         ("html", '<p>Start with the soil: <a href="/guides/soil-health-card-how-to-read">read your Soil Health Card</a>. Ask your agriculture university or KVK for the split schedule for your hybrid and district, and apply by stage rather than all at once. Keep records of what you applied and when, so you can compare seasons.</p>'),
         "We do not promise a yield from any input, ours or anyone's."]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/295/277/621" rel="noopener">the Udaipur maize nitrogen scheduling note (Indian Journal of Agricultural Sciences 2010)</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11422115/" rel="noopener">the Guangzhou hybrid and inbred rice study (Frontiers in Plant Science 2024)</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7260172" rel="noopener">the two-site rice study (Scientific Reports 2020)</a> and <a href="https://www.frontiersin.org/articles/10.3389/fpls.2020.01307/full" rel="noopener">the West Bengal hybrid maize trial (Frontiers in Plant Science 2020)</a> on 30 November 2026. Parts of the second, third and fourth papers were summarised by the reading tool, so we quote only text we could read in full and give no uptake figures from the rest. A fifth paper would not open. We found no Indian study here that measures daily nutrient uptake rates, so we do not give them.</p>')])],
      faq=[("Do hybrid crops need more fertiliser?", "Not automatically. In a West Bengal maize trial 75 percent of the recommended dose was enough for the attainable yield, and in a two-site rice trial inbred varieties used nitrogen as efficiently or better than hybrids."),
           ("Does the timing of nitrogen matter for hybrid maize?", "In one Rajasthan trial a five-split nitrogen schedule gave 3.93 t/ha against 3.31 t/ha for the three-split control, one hybrid over two seasons."),
           ("When do hybrid rice plants take up more nutrients?", "A Guangzhou study found hybrid rice mainly improved nitrogen and phosphorus uptake after heading, not total uptake over the whole season."),
           ("Which nutrient form is best for hybrids?", "The trials we read did not compare forms, so we cannot say. They used urea, single superphosphate and muriate of potash."),
           ("Can organic sources feed a hybrid crop?", "These trials do not test that. We have not measured it and make no claim.")]),
 dict(slug="what-organic-manures-supply-fym-compost-vermicompost", date="2026-11-30",
      title="What Organic Manures Supply: FYM, Compost, Vermicompost",
      h1="What do farmyard manure, compost, vermicompost and poultry manure actually supply?",
      desc="Nutrient content of common organic manures from ICAR and TNAU, how much reaches the first crop, and why the numbers vary so much from one heap to the next.",
      answer="Organic manures carry nutrients in small percentages: farmyard manure has well under 1 percent nitrogen, vermicompost about 1.6 percent and poultry manure a few percent, according to an ICAR table. TNAU says only about 30 percent of FYM nitrogen is available to the first crop. Values vary by source, so a lab test of your own manure is worth more than any table.",
      sections=[
       ("What the tables say", [
         ("html", '<p>An <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/141500/61654/481141" rel="noopener">ICAR Indian Journal of Agricultural Sciences supplementary table</a> lists total nutrient content for some common sources. TNAU gives its own, different, average values for FYM and poultry manure. We show both and do not average them.</p>'),
         _T([
           ["Farmyard manure", "0.7", "0.35", "0.56", "0.5 / 0.2 / 0.5"],
           ["Farm compost", "0.94", "0.44", "0.46", "not given"],
           ["Vermicompost", "1.6", "0.36", "0.52", "not given"],
           ["Poultry manure", "3.9", "0.92", "1.42", "3.03 / 2.63 / 1.4"],
           ["Neem cake powder", "3.6", "0.84", "1.38", "not given"]],
           ["Source (percent)", "N (ICAR)", "P2O5 (ICAR)", "K2O (ICAR)", "TNAU: N / P2O5 / K2O"]),
         ("html", '<p>Neither page says whether the values are for fresh or dry material, and neither gives a range. We could not find values for green manures, rock phosphate or the groundnut, castor and mustard cakes (the TNAU oil-cake table would not display), so we give none. We also found no micronutrient or heavy-metal figures for these manures in the pages we read; one published table does list zinc, covered in <a href="/guides/can-farm-inputs-fix-zinc-boron-molybdenum">can farm inputs fix zinc, boron or molybdenum</a>.</p>')]),
       ("How much reaches the first crop", [
         ("html", '<p>TNAU says that of the nutrients in farmyard manure, <a href="https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html" rel="noopener">about 30 percent of nitrogen, 60 to 70 percent of phosphorus and 70 percent of potassium are available to the first crop</a>, and that <a href="https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html" rel="noopener">the entire amount is not available immediately</a>. It describes organic fertilizers as <a href="https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html" rel="noopener">relatively slow acting, but supplying available nitrogen for a longer period</a>. For oil cakes it says nutrients are made available <a href="https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html" rel="noopener">7 to 10 days after application</a>.</p>'),
         ("html", '<p>Poultry manure ferments quickly. TNAU says that if left exposed, <a href="https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html" rel="noopener">50 percent of its nitrogen is lost within 30 days</a>. It also warns that manure left in small heaps in the field loses nutrients, and that FYM should go on <a href="https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html" rel="noopener">at least 15 days in advance to avoid immobilization of nitrogen</a>.</p>'),
         ("html", '<p>Release depends on the material. A University of Nebraska table gives first-season organic nitrogen availability of <a href="https://cropwatch.unl.edu/2018/fertilizer-n-substitution-values-land-applied-organic-materials" rel="noopener">25 percent for beef and dairy solid manure, 30 percent for poultry solid and 15 percent for compost</a>, and says release varies with the C:N ratio, weather, soil and management. A University of Maryland table gives <a href="https://extension.umd.edu/sites/extension.umd.edu/files/2021-04/Mineralization_rates_organic_sources_04_19%20update_final.pdf" rel="noopener">35 percent of cattle manure nitrogen in the year of application and 5 percent for compost</a>. These are US figures for US materials. They show the pattern, not your heap.</p>')]),
       ("A scale illustration, not a recommendation", [
         ("html", '<p>TNAU says 10 to 20 tonnes per hectare of FYM is commonly applied. Using TNAU\'s own figures, 10 tonnes at 0.5 percent nitrogen carries about 50 kg of nitrogen, and 30 percent of that is about 15 kg available to the first crop. In a West Bengal hybrid maize trial, the full recommended dose was <a href="https://www.frontiersin.org/articles/10.3389/fpls.2020.01307/full" rel="noopener">200 kg of nitrogen per hectare</a>. This is our own arithmetic on one source\'s averages, and it ignores nutrients released in later years and the carbon the manure adds. It shows why manure alone and fertiliser are not comparable on nitrogen content alone. See <a href="/guides/hybrid-and-high-yield-crops-nutrient-demand">hybrid and high-yield crops</a>.</p>'),
         "The sum also says nothing about what the soil biology does with that carbon. That is why we keep nutrient content and soil life as two separate questions."]),
       ("Cautions", [
         ("html", '<p>The Nebraska authors note that <a href="https://cropwatch.unl.edu/2018/fertilizer-n-substitution-values-land-applied-organic-materials" rel="noopener">uncertainty about the nitrogen an organic material releases leads to over-application of fertilizer</a>. If you bring in manure, have it tested. Under India\'s organic standard, bought-in manure and vermicompost are restricted inputs, and manure from factory-farming sources is not permitted: see <a href="/guides/npop-allowed-restricted-prohibited-inputs">the list of allowed, restricted and prohibited inputs</a>.</p>'),
         ("html", '<p>Where the manure helps most is the soil itself: <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a> and <a href="/guides/soil-microbial-activity">the five conditions soil microbes need</a>.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html" rel="noopener">the TNAU organic manures page</a>, <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/141500/61654/481141" rel="noopener">the ICAR supplementary nutrient tables</a>, <a href="https://cropwatch.unl.edu/2018/fertilizer-n-substitution-values-land-applied-organic-materials" rel="noopener">the University of Nebraska CropWatch note</a> and <a href="https://extension.umd.edu/sites/extension.umd.edu/files/2021-04/Mineralization_rates_organic_sources_04_19%20update_final.pdf" rel="noopener">the University of Maryland mineralization table</a> on 30 November 2026. The ICAR table and TNAU differ for the same manures. We could not tell from either whether values are fresh or dry weight, so treat them as indicative. The two US sources are for US materials.</p>')])],
      faq=[("How much nitrogen is in farmyard manure?", "TNAU gives about 0.5 percent nitrogen for well-decomposed FYM, and an ICAR table gives 0.7 percent. The two sources differ, and neither states a range."),
           ("How much of the manure nitrogen does the first crop get?", "TNAU says about 30 percent of FYM nitrogen, 60 to 70 percent of phosphorus and 70 percent of potassium are available to the first crop."),
           ("Is vermicompost richer than FYM?", "An ICAR table lists 1.6 percent nitrogen for vermicompost against 0.7 percent for FYM, with similar phosphorus and potassium. The two sources differ for FYM."),
           ("Does poultry manure lose nitrogen quickly?", "TNAU says that if left exposed, about half of its nitrogen is lost within 30 days."),
           ("Can manure replace fertiliser on nitrogen content alone?", "Not on the numbers in these tables. 10 tonnes of FYM at TNAU's 0.5 percent nitrogen carries about 50 kg of nitrogen, about 15 kg of it available to the first crop. Manure also adds carbon and feeds soil life.")]),
 dict(slug="how-much-do-crops-remove-nutrients-per-tonne", date="2026-11-30",
      title="How Much Nutrient Does a Crop Remove? Per Tonne Figures",
      h1="How much nitrogen, phosphorus and potassium does a crop take out of the field?",
      desc="Published nutrient uptake and removal per tonne of wheat, rice, maize, groundnut, mustard and soybean, with the basis for each number and what India's fertiliser use looks like beside it.",
      answer="A tonne of wheat grain takes about 25 kg nitrogen, 9 kg phosphorus and 33 kg potassium out of the field, according to an ICAR paper. Rice takes up about 20 kg N, 11 kg P2O5 and 30 kg K2O per tonne of paddy, according to FAO. The numbers differ by crop, yield, variety and whether straw is counted, so always check the basis.",
      sections=[
       ("Read the basis before the number", [
         "Two different things are quoted as nutrient removal. Uptake is what the whole plant absorbs, grain and straw together. Removal is what leaves the field in the harvested product. A farm that returns the straw loses less than a farm that burns or sells it.",
         "Phosphorus and potassium are quoted either as the element (P, K) or as the oxide (P2O5, K2O). The two are not the same number. We copy each source's own unit."]),
       ("Per tonne figures from published sources", [
         _T([
           ["Wheat, per tonne grain", "25 N, 9 P, 33 K, 3.7 S", "Removal in harvested grain (ICAR)"],
           ["Wheat and maize, per tonne grain, Punjab trial", "Maize 23 N, 6 P, 10 K; wheat 30.6 N, 5.2 P, 10 K", "Total uptake, grain and straw (ICAR paper)"],
           ["Rice, per tonne paddy", "20 N, 11 P2O5, 30 K2O, 3 S", "Total uptake (FAO)"],
           ["Groundnut, north India, per tonne", "58.1 N, 19.6 P2O5, 30.1 K2O, 7.9 S", "Removal in economic produce (FAO)"],
           ["Mustard, north India, per tonne seed", "32.8 N, 16.4 P2O5, 41.8 K2O, 17.3 S", "Removal in seed (FAO)"],
           ["Soybean, per tonne grain", "146 N, 25 P2O5, 53 K2O, 5 S", "Total uptake (FAO)"]],
           ["Crop", "kg per tonne", "Basis and source"]),
         ("html", '<p>The sources: <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/34944/1/IJF%20April%2013%20-%20B%20Gangwar.pdf" rel="noopener">Gangwar and colleagues in the Indian Journal of Fertilisers</a>, <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/94583/37935/243667" rel="noopener">a Punjab floodplain maize-wheat paper</a> and <a href="https://fao.org/docrep/pdf/009/a0443e/a0443e04.pdf" rel="noopener">FAO Plant nutrition for food security, chapter 8</a>. We found no verbatim values for banana or mango, so we give none.</p>'),
         ("html", '<p>The same FAO chapter says nutrient uptake by rice <a href="https://fao.org/docrep/pdf/009/a0443e/a0443e04.pdf" rel="noopener">is influenced strongly by the variety, season and the yield level</a>. For wheat in subtropical India it gives, for 4.6 tonnes of grain and 6.9 tonnes of straw per hectare, <a href="https://fao.org/docrep/pdf/009/a0443e/a0443e04.pdf" rel="noopener">128 kg N, 46 kg P2O5 and 219 kg K2O absorbed</a>, with about 70 percent of the nitrogen and phosphorus ending up in the grain but only 20 to 25 percent of the potassium.</p>')]),
       ("Beside what is applied", [
         ("html", '<p>FAO reports average fertiliser use by Indian crops for 2003/04. For wheat it was <a href="https://www.fao.org/4/a0257e/a0257e05.htm" rel="noopener">99.6 kg N, 30.2 kg P2O5 and 6.9 kg K2O per hectare</a>. Set beside the 219 kg of potassium oxide absorbed in the example above, the potassium figures look far apart. This is our own comparison of two different sources, places and years, and much of the potassium sits in straw, so it is only a pointer.</p>'),
         ("html", '<p>The Gangwar paper says N deficiency is now universal across Indian soils, phosphorus is deficient in 65 to 70 percent of soils and potassium is low or medium in more than 50 percent. A Punjab paper adds that harvested crops are <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/94583/37935/243667" rel="noopener">removing an extra 9 to 10 million tonnes of N, P2O5 and K2O a year over what fertilisers add</a>, citing a 1995 source. We found no verbatim kilogram-per-hectare-per-year deficit for any region.</p>')]),
       ("What this means for an organic plan", [
         ("html", '<p>Every harvest takes nutrients away, organic or not. For what manures can return, see <a href="/guides/what-organic-manures-supply-fym-compost-vermicompost">what organic manures supply</a>. For micronutrients, see <a href="/guides/can-farm-inputs-fix-zinc-boron-molybdenum">can farm inputs fix zinc, boron or molybdenum</a>. For high-yield crops, see <a href="/guides/hybrid-and-high-yield-crops-nutrient-demand">hybrid and high-yield crops</a>. A soil test shows what your field has, which these averages cannot.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/34944/1/IJF%20April%2013%20-%20B%20Gangwar.pdf" rel="noopener">the Gangwar paper</a>, <a href="https://fao.org/docrep/pdf/009/a0443e/a0443e04.pdf" rel="noopener">FAO chapter 8</a>, <a href="https://www.fao.org/4/a0257e/a0257e05.htm" rel="noopener">FAO fertilizer use by crop in India</a> and <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/94583/37935/243667" rel="noopener">the Punjab maize-wheat paper</a> on 30 November 2026. Part of the FAO chapter and the Gangwar paper were read only in summary, and we use only figures from the text we read in full. Sources do not agree on units, so each row names its own.</p>')])],
      faq=[("How much nitrogen does wheat remove per tonne of grain?", "An ICAR paper gives 25 kg N, 9 kg P and 33 kg K removed per tonne of wheat grain. A Punjab paper gives about 30.6 kg N per tonne as total uptake including straw."),
           ("How much does rice take up per tonne of paddy?", "FAO gives about 20 kg N, 11 kg P2O5 and 30 kg K2O per tonne, and says it depends strongly on variety, season and yield."),
           ("What is the difference between uptake and removal?", "Uptake is what the whole plant absorbs. Removal is what leaves the field in the harvested product. Returning straw cuts the loss."),
           ("Is Indian soil losing nutrients?", "ICAR papers say N deficiency is universal and phosphorus and potassium are short in many soils, and cite harvested crops removing more than fertilisers add. We found no region-wise annual deficit in the sources we read."),
           ("Why do the numbers differ between sources?", "Crop, yield, variety, whether straw is counted and whether P and K are given as elements or oxides all change the number.")]),

 dict(slug="organic-vs-conventional-yields-what-studies-find", date="2026-11-30",
      title="Organic vs Conventional Yields: What the Studies Find",
      h1="Organic vs conventional yields: what the big studies find and where the gap shrinks",
      desc="A fair reading of the major meta-analyses of organic and conventional yields, where the gap is smaller, what Indian reviews report, and what the studies cannot tell you.",
      answer="The largest meta-analysis found organic yields 19.2 percent lower on average than conventional, with a 95 percent credible interval of 15.5 to 22.9 percent. The gap was smaller with crop rotation, polyculture and similar nitrogen input. Another review found it ranged from 5 to 34 percent. Indian reviews report results that depend on irrigation and crop.",
      sections=[
       ("The big picture", [
         ("html", '<p>Ponisio and colleagues combined <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4286047" rel="noopener">115 studies and 1,071 comparisons from 38 countries</a>. They found <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4286047" rel="noopener">organic yields were 19.2 percent lower than conventional yields, with a 95 percent credible interval of 15.5 to 22.9 percent</a>. A 2012 Nature meta-analysis by Seufert and colleagues found <a href="https://research.vu.nl/en/publications/comparing-the-yields-of-organic-and-conventional-agriculture/" rel="noopener">gaps from 5 percent lower to 34 percent lower</a>, depending on the comparison, with the smallest for rain-fed legumes and perennials.</p>'),
         "These are averages across many crops and countries. They are not a forecast for your field."]),
       ("Where the gap shrinks", [
         ("html", '<p>In the Ponisio analysis, the gap was <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4286047" rel="noopener">about 9 percent for organic polyculture against conventional monoculture, about 8 percent where organic had more rotations, and about 9 percent where nitrogen input was similar</a>, against 20 percent where rotations were similar. When conventional used more nitrogen the gap was 30 percent. The authors note that polyculture and rotation overlap, so one practice may be driving most of the effect. They conclude that investment in agroecological research <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4286047" rel="noopener">could greatly reduce or eliminate the yield gap for some crops or regions</a>.</p>'),
         ("html", '<p>They also note limits. Cereals make up over half the comparisons, results may lean toward studies reporting higher conventional yields, and modern varieties are bred for conventional inputs. They found no significant difference between developed and developing countries, and the text gives no India-specific breakdown.</p>')]),
       ("Stability", [
         ("html", '<p>A 2018 Nature Communications analysis by Knapp and van der Heijden looked at year-to-year variation. It put the mean organic yield gap at <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC6128901" rel="noopener">16 percent in its subset</a> and found conventional yields were <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC6128901" rel="noopener">15 percent higher in relative stability</a>. With similar nitrogen input the stability difference was not significant. The authors say their data are field-scale and many records are short, and call for long-term experiments.</p>')]),
       ("What Indian reviews say", [
         ("html", '<p>A UAS Dharwad review says organic yields may be <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/118187/45622/308865" rel="noopener">5 to 12 percent lower under irrigation and 7 to 15 percent higher in rainfed conditions</a>, and that long-term trial centres saw lower yields initially and comparable ones by the fourth or fifth year. An ICAR-IISS review reports a <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/94467/37896/243371" rel="noopener">6.7 percent average dip in the first year</a>. A ten-year ICAR-CRIDA trial in Telangana found pigeonpea <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10206170" rel="noopener">similar under organic and chemical systems from the first year</a>, while greengram declined from year four. See <a href="/guides/converting-to-organic-farming-transition-years">converting to organic farming</a>.</p>')]),
       ("What the studies cannot tell you", [
         "None of them tells you what your soil, crop, water and management will give. Yield is also not the only measure: cost of inputs, price and soil health matter, and the studies we read do not settle those.",
         ("html", '<p>We make inputs and we do not promise a yield. For what a soil needs first, see <a href="/guides/soil-microbial-activity">the five conditions soil microbes need</a>.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4286047" rel="noopener">Ponisio et al. 2015</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC6128901" rel="noopener">Knapp and van der Heijden 2018</a>, the abstract of <a href="https://research.vu.nl/en/publications/comparing-the-yields-of-organic-and-conventional-agriculture/" rel="noopener">Seufert, Ramankutty and Foley 2012</a>, <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/118187/45622/308865" rel="noopener">the Dharwad review</a>, <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/94467/37896/243371" rel="noopener">the ICAR-IISS review</a> and <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10206170" rel="noopener">the CRIDA trial</a> on 30 November 2026. We read only the abstract of the Nature paper, and one further meta-analysis would not open. This topic is contested; we report what each paper says and give no verdict.</p>')])],
      faq=[("Are organic yields lower than conventional?", "On average yes. A meta-analysis of 1,071 comparisons found 19.2 percent lower, with a 95 percent credible interval of 15.5 to 22.9 percent. The gap varies a great deal by crop and practice."),
           ("When is the organic yield gap smaller?", "In that analysis the gap was about 8 to 9 percent for organic polyculture, organic systems with more rotations, or similar nitrogen input, against 20 percent where rotations were similar and 30 percent where conventional used more nitrogen."),
           ("Do organic yields do better in dry-land farming?", "A Dharwad review reports organic yields 7 to 15 percent higher in rainfed, water-deficit conditions and 5 to 12 percent lower under irrigation."),
           ("Do yields drop in the first years?", "Indian reviews report a dip in the first years with recovery after about four or five years, but a ten-year CRIDA trial found pigeonpea similar from the first year."),
           ("Is there one study for India?", "We did not find an India-wide meta-analysis. The studies we read give no India-specific breakdown, and an ICAR-IISS review says there are no empirical Indian studies of the full economics.")]),

 dict(slug="soil-degradation-in-india-how-much-and-what-kind", date="2026-11-30",
      title="Soil Degradation in India: How Much Land and What Kind",
      h1="Soil degradation in India: how much land is degraded, what kinds, and why the estimates differ",
      desc="Estimates of degraded land in India range from about 96 to over 147 million hectares. Here is who measured what, the breakdown by type, the cost estimates and what experts recommend.",
      answer="Estimates of degraded land in India run from about 96 million hectares (ISRO, 2011-13) to 147 million hectares (NBSS&LUP), and NAAS says estimates vary from 100 to 300 million hectares depending on method. A harmonised ICAR figure is about 120 million hectares, mostly water erosion. The differences come from definitions and methods, not only from the land.",
      sections=[
       ("Why the numbers differ", [
         ("html", '<p>NAAS says <a href="https://naas.org.in/Policy%20Papers/policy%20117.pdf" rel="noopener">estimates of land degradation vary from 100 to 300 Mha, depending on the methodology and criteria employed</a>. An ICAR-NBSS&LUP book lists estimates from 53 to 188 million hectares over the years. Different bodies define degradation, scale and classes differently, and a 2019 TERI paper notes that ISRO\'s classes are not directly comparable with the older wasteland system.</p>'),
         _T([
           ["NBSS&LUP (revised 2004)", "146.82", "ICAR 2010 book"],
           ["ICAR harmonised, preliminary", "114.01 (text also says 120.4)", "ICAR 2010 book"],
           ["NAAS 2022, from a 2008 harmonisation", "121 (105 arable, 16 open forest)", "NAAS policy paper"],
           ["ISRO Space Applications Centre, 2011-13", "96.40", "Cited by TERI and NAAS"]],
           ["Source", "Million hectares", "Where we read it"]),
         ("html", '<p>Sources: <a href="https://icar.org.in/sites/default/files/inline-files/Degraded-and-Wastelands.pdf" rel="noopener">ICAR Degraded and Wastelands of India (2010)</a>, <a href="https://naas.org.in/Policy%20Papers/policy%20117.pdf" rel="noopener">NAAS Policy Paper 117 (2022)</a> and <a href="https://www.teriin.org/sites/default/files/2019-07/reversing-land-degradation-bg-paper.pdf" rel="noopener">a TERI background paper (2019)</a>.</p>')]),
       ("What kind of degradation", [
         ("html", '<p>In the ICAR harmonised table (total 114.01 million hectares) the main items are <a href="https://icar.org.in/sites/default/files/inline-files/Degraded-and-Wastelands.pdf" rel="noopener">vegetal degradation with water erosion 40.16, water erosion 23.62, acidity 16.03, wind erosion 8.89, salt-affected soils 6.73 and waterlogging 6.41</a>, in million hectares. NAAS summarises the 147 million hectare NBSS&LUP figure as <a href="https://naas.org.in/Policy%20Papers/policy%20117.pdf" rel="noopener">83 Mha water erosion, 25 Mha chemical degradation, 12 Mha wind erosion, 1.1 Mha physical degradation and 7 Mha salinity or alkalinity</a>.</p>'),
         ("html", '<p>For the salt-affected part, see <a href="/guides/saline-soil-white-crust-salt-affected">saline soil</a> and <a href="/guides/sodic-soil-gypsum-reclamation">sodic soil and gypsum</a>. For acidity and carbon, see <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a>.</p>')]),
       ("Erosion and cost", [
         ("html", '<p>ICAR counts water erosion above 10 tonnes per hectare per year as degradation. TERI quotes that <a href="https://www.teriin.org/sites/default/files/2019-07/reversing-land-degradation-bg-paper.pdf" rel="noopener">5.3 billion tonnes of soil is eroded each year</a>, with no year given. On cost, the ICAR book cites a study putting the loss <a href="https://icar.org.in/sites/default/files/inline-files/Degraded-and-Wastelands.pdf" rel="noopener">above Rs 285,000 million, about 12 percent of the value of output</a>, and NAAS cites a 2018 news report of <a href="https://naas.org.in/Policy%20Papers/policy%20117.pdf" rel="noopener">Rs 3.17 lakh crore in 2014-15, 2.5 percent of GDP</a>. These are estimates with their own methods, and the two are about a decade apart.</p>'),
         "We did not find a verbatim national figure for soil organic carbon loss or nutrient depletion in the sources we opened, so we give none. NAAS and TERI both list loss of soil organic carbon as a problem without a number."]),
       ("What the experts recommend", [
         ("html", '<p>NAAS proposes restoring <a href="https://naas.org.in/Policy%20Papers/policy%20117.pdf" rel="noopener">26 Mha by 2030</a>, including 10 Mha of water-eroded land, 2 Mha of acid soils, 2 Mha of saline soils and 2 to 3 Mha for soil fertility and organic matter. It also suggests <a href="https://naas.org.in/Policy%20Papers/policy%20117.pdf" rel="noopener">incentivising and rewarding farmers who successfully build soil organic carbon</a>. TERI urges <a href="https://www.teriin.org/sites/default/files/2019-07/reversing-land-degradation-bg-paper.pdf" rel="noopener">agro-ecology based agricultural practices</a> and says perverse incentives such as free power for groundwater pumping and nitrogen subsidies can add to degradation.</p>'),
         ("html", '<p>On your own farm, start with the soil: <a href="/guides/soil-health-card-how-to-read">read your Soil Health Card</a> and <a href="/guides/hard-compact-soil">check for hard soil</a>.</p>')]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://icar.org.in/sites/default/files/inline-files/Degraded-and-Wastelands.pdf" rel="noopener">the ICAR 2010 book</a>, <a href="https://www.teriin.org/sites/default/files/2019-07/reversing-land-degradation-bg-paper.pdf" rel="noopener">the TERI paper</a> and <a href="https://naas.org.in/Policy%20Papers/policy%20117.pdf" rel="noopener">the NAAS policy paper</a> on 30 November 2026. The ICAR book is long and parts were read only in summary, so we use its numbers only where the text was read. An ICAR erosion map PDF would not open. Totals from different institutions are not directly comparable, so we show them side by side and do not pick one.</p>')])],
      faq=[("How much land is degraded in India?", "Estimates range from about 96 million hectares (ISRO, 2011-13) to 147 million hectares (NBSS&LUP). A harmonised ICAR figure is about 114 to 120 million hectares."),
           ("Why do the estimates differ so much?", "Institutions use different definitions, scales and methods. NAAS says estimates vary from 100 to 300 million hectares depending on method."),
           ("What is the main type of land degradation in India?", "Water erosion. NAAS gives 83 of 147 million hectares to water erosion in the NBSS&LUP estimate."),
           ("What does soil degradation cost India?", "An ICAR book cites over Rs 285,000 million, about 12 percent of output value, and NAAS cites Rs 3.17 lakh crore in 2014-15. Both are estimates from different methods."),
           ("What does NAAS recommend?", "Restoring 26 million hectares by 2030 and rewarding farmers who build soil organic carbon, among other measures.")]),

 dict(slug="forest-vs-farm-nutrient-cycles", date="2026-11-30",
      title="Forest vs Farm: How Nutrients Cycle and Where They Leave",
      h1="Forest vs farm: how nutrients cycle in a forest, and where they leave a harvested field",
      desc="Measured figures from forest studies on litterfall return, nutrient stocks and harvest losses, set against what a harvested crop takes from a field.",
      answer="In forest studies, much of the nitrogen a stand needs each year comes back through litter. One table shows 57 of 70 kg N per hectare absorbed by a deciduous forest returned in litterfall. Forests lose nutrients too, through leaching and timber harvest. A farm differs because the harvested crop leaves each year, so what returns has to be planned.",
      sections=[
       ("What a forest does", [
         ("html", '<p>A US Forest Service literature review says <a href="https://www.fs.usda.gov/eng/pubs/pdf/09201803.pdf" rel="noopener">the major route of plant nutrient return to the soil is through litterfall</a>, and that decomposition turns the nutrients back into inorganic forms that plants take in through roots and mycorrhizae. Its table, adapted from Cole and Rapp, gives per hectare per year for a deciduous forest: nitrogen requirement 94 kg, uptake 70 kg and return in litter 57 kg. For a coniferous forest the values are 39, 39 and 30 kg. By our arithmetic that is roughly 60 to 77 percent of the nitrogen requirement returned through litter.</p>'),
         "Those are US and temperate forest figures. We found no verbatim Indian forest values, so we do not give any."]),
       ("What a forest loses", [
         ("html", '<p>Forests are not closed loops. The same review notes that <a href="https://www.fs.usda.gov/eng/pubs/pdf/09201803.pdf" rel="noopener">soluble inorganic nutrients are easily leached</a>, in the order K, P, N, Ca. A Douglas-fir study found about <a href="https://andrewsforest.oregonstate.edu/pubs/pdf/pub1926.pdf" rel="noopener">1 kg of nitrogen per hectare per year arrives in rainfall</a>, and that harvesting boles and bark of an old stand would remove <a href="https://andrewsforest.oregonstate.edu/pubs/pdf/pub1926.pdf" rel="noopener">242 kg N per hectare, 4.9 percent of the nitrogen in the ecosystem</a>, because most of the nitrogen sits in the soil. Soil stocks in commercial forests, it says, range from <a href="https://andrewsforest.oregonstate.edu/pubs/pdf/pub1926.pdf" rel="noopener">2,000 to more than 20,000 kg N per hectare</a>.</p>'),
         ("html", '<p>A model paper reports that a meta-analysis of 432 studies found harvesting <a href="https://core.ac.uk/download/213085622.pdf" rel="noopener">decreased forest floor carbon by 30 percent on average</a>, and that full recovery of carbon storage is common after several decades. The Douglas-fir study says nitrogen mineralisation in agricultural soils is less than 5 percent a year, against about 1 percent in the forest example it cites.</p>')]),
       ("What a farm changes", [
         ("html", '<p>On a farm the harvested crop leaves every year. The size of that loss is on <a href="/guides/how-much-do-crops-remove-nutrients-per-tonne">how much a crop removes per tonne</a>. What can be returned is on <a href="/guides/what-organic-manures-supply-fym-compost-vermicompost">what organic manures supply</a>. A forest returns its own litter without being asked; a farmer has to arrange the return, from crop residues, manure, green manure, mulch and the roots and soil life that hold it together.</p>'),
         ("html", '<p>That is why our guides treat nutrients and soil conditions separately: see <a href="/guides/soil-microbial-activity">the five conditions soil microbes need</a>, <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a> and <a href="/guides/can-farm-inputs-fix-zinc-boron-molybdenum">micronutrient balance</a>.</p>')]),
       ("What this does not show", [
         "A forest is not a model to copy field by field. These studies are about timber forests in temperate climates, and they say nothing about how much a farm can recycle. They show the principle: return is large when the cycle is kept, and loss is real when material is taken out.",
         "We make no yield claim from them."]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read <a href="https://www.fs.usda.gov/eng/pubs/pdf/09201803.pdf" rel="noopener">the US Forest Service review of whole-tree harvesting and soil productivity</a>, <a href="https://andrewsforest.oregonstate.edu/pubs/pdf/pub1926.pdf" rel="noopener">the Douglas-fir nutrient cycling report from Oregon State</a> and <a href="https://core.ac.uk/download/213085622.pdf" rel="noopener">a forest carbon and nitrogen modelling paper</a> on 30 November 2026. Parts of each were read only in summary, so we use only numbers from text we read in full. We found no source giving the share of a tree\'s requirement met by litter, so the 60 to 77 percent is our own arithmetic on one table.</p>')])],
      faq=[("Do forests recycle most of their nutrients?", "In one US table, a deciduous forest returned 57 kg N per hectare in litterfall against 70 kg absorbed, and a coniferous forest returned 30 of 39 kg. These are temperate forest figures."),
           ("Do forests lose nutrients?", "Yes, through leaching and timber harvest. In a Douglas-fir study, harvesting boles and bark of an old stand removed 242 kg N per hectare, 4.9 percent of the ecosystem's nitrogen."),
           ("How is a farm different from a forest?", "On a farm the harvested crop leaves each year, so the return of nutrients has to be arranged through residues, manure, green manure and mulch."),
           ("Are there Indian forest figures here?", "No. The sources we read gave no Indian forest values, so we give none."),
           ("Does harvesting reduce forest soil carbon?", "A meta-analysis cited in a modelling paper found forest floor carbon fell by 30 percent on average after harvest, with recovery common after several decades.")]),
 dict(slug="organic-food-labels-india-fssai-rules", date="2026-11-30",
      title="Organic Food Labels in India: What the FSSAI Rules Say",
      h1="Organic food labels in India: what the FSSAI Organic Foods Regulations say",
      desc="What the FSSAI Organic Foods Regulations say about organic labels, the Jaivik Bharat logo, in-conversion products and small producers selling directly.",
      answer="Under the FSSAI Organic Foods Regulations 2017, organic food sold in India must comply with NPOP or PGS-India, and its label must give full and accurate information on its organic status. The compendium we read (version of 22 October 2021) also sets in-conversion wording and says in-conversion products do not carry the FSSAI organic logo. It exempts direct sales by small original producers, as determined by FSSAI. Check the current FSSAI text before you print a label.",
      sections=[
       ("Who needs to follow the rules", [
         ("html", '<p>The compendium says that <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">no person shall manufacture, pack, sell, offer for sale, market or otherwise distribute or import any organic food</a> without complying with the regulations. Organic food offered or promoted for sale must also comply with one of the following systems: NPOP, PGS-India, or any other system the Food Authority notifies.</p>'),
         ("html", '<p>So the word organic on a pack is tied to a certification system. It is not a free-choice description. For the two systems, see <a href="/guides/organic-certification-india-npop-pgs-jaivik-bharat">our guide on NPOP, PGS-India and the Jaivik Bharat logo</a>.</p>')]),
       ("What must be on the label", [
         ("html", '<p>Regulation 5 says that <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">labelling on the package of organic food shall convey full and accurate information on the organic status of the product</a>. Such a product may carry a certification or quality assurance mark of one of the systems, in addition to the FSSAI organic logo.</p>'),
         ("html", '<p>It adds that <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">all organic foods shall comply with the Packaging and Labelling Regulations, 2011</a>, in addition to the labelling requirements of the system used. Traceability must be established up to the producer level.</p>')]),
       ("In-conversion products", [
         ("html", '<p>An amendment in force from 14 October 2021, with businesses to comply by 1 May 2022, says that <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">in-conversion products under PGS-India may be labelled as PGS-Green and may also be labelled In-conversion to organic</a>. Conversion products under NPOP may be labelled In-conversion to organic and must mention the year of conversion.</p>'),
         ("html", '<p>The same amendment says in-conversion products <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">shall not carry the FSSAI organic logo</a>. If you are in your first years, read our guide on <a href="/guides/converting-to-organic-farming-transition-years">the transition years</a>.</p>')]),
       ("Small producers selling directly", [
         ("html", '<p>The compendium says organic food <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">marketed through direct sales by the small original producer or producer organisation, as determined by the Food Authority from time to time, to the end consumer is exempted</a> from the certification systems. The amendment adds that aggregators or intermediaries who collect from small producers and sell to the end consumer directly are also exempted. They must keep traceability records, and their organic food shall not carry the FSSAI organic logo.</p>'),
         "The compendium does not say who counts as small or what the limits are, because that is determined by FSSAI from time to time. We have not found the current limit, so do not assume one. Ask FSSAI or your state food authority in writing."]),
       ("Residues and shop display", [
         ("html", '<p>Regulation 7 says organic food must meet the contaminants and residues regulations, <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">except that the limit for insecticide residues is 5 percent of the prescribed maximum or the level of quantification, whichever is higher</a>. Regulation 8 says sellers must display organic food in a manner distinguishable from non-organic food.</p>')]),
       ("What we could not confirm", [
         "This is a compendium dated 22 October 2021. It does not tell us whether later amendments exist. It also does not address words such as natural, chemical-free or residue-free. We did not find them in this text, so we make no claim about them. Ask FSSAI before using such words on a label.",
         "We make inputs and do not certify anyone or give legal advice. Check the current regulations or ask a certification body."]),
       ("How we checked this", [
         ("html", '<p>The Gujarat Bio Organics team read the whole of <a href="https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf" rel="noopener">the FSSAI compendium of the Food Safety and Standards (Organic Foods) Regulations, 2017, version of 22 October 2021</a>, on 30 November 2026. Everything on this page comes from that four-page text.</p>')])],
      faq=[("Can I write organic on my label without certification?", "The compendium says organic food offered for sale must comply with NPOP or PGS-India. Direct sales by small original producers to the end consumer are exempt, as determined by FSSAI. Check the current rules."),
           ("What can an in-conversion product say?", "Under PGS-India, PGS-Green or In-conversion to organic. Under NPOP, In-conversion to organic with the year of conversion. In-conversion products do not carry the FSSAI organic logo."),
           ("Is there a limit for small producers?", "The compendium leaves it to FSSAI to determine from time to time. We have not found the current limit, so ask FSSAI."),
           ("Does the label rule cover words like natural or residue-free?", "Not in the text we read. We make no claim about those words.")]),
 dict(slug="can-farm-inputs-fix-zinc-boron-molybdenum", date="2026-11-30",
      title="Can On-Farm Inputs Fix Zinc, Boron or Molybdenum?",
      h1="Can compost and manure alone fix a zinc, boron or molybdenum shortage?",
      desc="A balance-sheet look at micronutrients: what crops take, what manure carries, and why research on zinc, boron and molybdenum combines manure with the nutrient.",
      answer="Compost and manure help, and Indian research says regular farmyard manure eases micronutrient shortages over time. But a manure can only return what the feed and bedding carried in. On a soil short of zinc, boron or molybdenum, trials usually combine manure with the nutrient itself. Test the soil, then decide.",
      sections=[
       ("Think of a balance sheet", [
         "Every harvest takes nutrients out of the field. Whatever you sell does not come back. For the farm to stay healthy, something must put those nutrients back in.",
         "Manure and compost made from the farm's own residues return only part of what was taken. They move nutrients around the farm; they cannot create a nutrient the soil never had. Nutrients enter a farm from outside through rain, irrigation water, weathering of the soil's minerals, and bought or brought-in inputs.",
         "That is a matter of simple accounting. The rest of this page puts numbers on the question from published trials."]),
       ("What crops take up", [
         ("html", f'<p>In a rice trial on a sandy loam soil, plots with no added zinc or boron took up about <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/35692/1/AJSS%20paper.pdf" rel="noopener">107 g zinc per hectare in the grain and 148 g in the straw, and about 12 g and 9.5 g of boron</a>. In a maize trial on a zinc-deficient calcareous soil, <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/147887/62658/490071" rel="noopener">grain zinc uptake was 167 g per hectare with no added zinc, and about 407 g per hectare</a> where zinc sulphate and vermicompost were both applied.</p>'),
         "These are single trials on particular soils. Your crop, soil and yield will differ. They show the scale: grams per hectare, not kilograms."]),
       ("What manure carries", [
         ("html", f'<p>One published table of manures used in trials from 2012 to 2016 lists <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7527329/table/Tab2" rel="noopener">72.8 mg of zinc per kg in farmyard manure and 384.2 mg per kg in vermicompost</a>. At that zinc content, 10 tonnes of farmyard manure would carry about 728 g of zinc, so manure can carry a useful amount. This is our own arithmetic on one set of values; manures vary widely.</p>'),
         "We found no published values for boron or molybdenum in manures in the sources we could open, so we cannot give you numbers for them.",
         "The question that matters is where the manure got its zinc. Manure from animals fed on fodder grown on your own soil can only return the zinc that fodder took up. This is reasoning, not a measured result: we did not find a study that measures manure zinc against the zinc status of the soil that grew the feed."]),
       ("What Indian research recommends", [
         ("html", f'<p>An ICAR-IISS review says regular farmyard manure at 10 to 15 tonnes per hectare <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/90058/36760/231105" rel="noopener">helps mitigate deficiencies of all the micronutrients in the long run</a>, and that organic manures raise the efficiency of soil-applied zinc, which seldom exceeds 5 percent. In a Vertisol trial with soybean and wheat, <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/90058/36760/231105" rel="noopener">4 tonnes of farmyard manure plus 2.5 kg of zinc per hectare matched 5 kg of zinc alone</a>.</p>'),
         ("html", f'<p>Doses it gives for deficient soils include 5 kg zinc per hectare for cereals, 1.0 to 1.5 kg boron for cereals and 0.4 to 0.5 kg molybdenum in molybdenum-deficient red acid soils. Those are fertilizer rates for deficient soils, not removal figures, and your own soil test and agriculture officer should decide the dose.</p>'),
         ("html", f'<p>Availability also depends on the soil. According to an IPNI article, <a href="https://www.researchgate.net/profile/Sanjib-Kumar-Behera/publication/334193243_Importance_of_Micronutrients_in_Indian_Agriculture/links/5d1c4c97a6fdcc2462bae625/Importance-of-Micronutrients-in-Indian-Agriculture.pdf" rel="noopener">molybdenum is strongly adsorbed below soil pH 6</a> and boron availability depends on soil pH, calcium carbonate and organic matter. See <a href="/guides/high-ph-soil-alkaline-calcareous">high pH soil</a>.</p>')]),
       ("What this means for an organic farm", [
         "Build carbon and keep returning residues: it improves how well every nutrient works. See the guide to soil organic carbon below.",
         "If a soil or leaf test shows a real shortage, a closed loop of on-farm material may not close the gap in a season or two. The sensible next step is a restricted mineral input, with your certification body's approval.",
         ("html", f'<p>NPOP Annex 3(1) marks <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">boron, iron, manganese, molybdenum and zinc as restricted</a> inputs. It also says brought-in minerals are <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">supplementary and not a replacement for nutrient recycling (section 3.1.9)</a>. See <a href="/guides/micronutrients-in-organic-farming">micronutrients in organic farming</a> and <a href="/guides/organic-farming-myths">the organic farming myths</a>.</p>'),
         ("html", '<p>We make inputs. Test your soil before you buy anything, from us or anyone. See <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a>, <a href="/micronutrients/zinc">zinc</a>, <a href="/micronutrients/boron">boron</a> and <a href="/micronutrients/molybdenum">molybdenum</a>.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://epubs.icar.org.in/index.php/IndFarm/article/download/90058/36760/231105" rel="noopener">ICAR-IISS review in Indian Farming (2019)</a>, the <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7527329/table/Tab2" rel="noopener">manure composition table</a>, the <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/147887/62658/490071" rel="noopener">2025 maize trial in the Indian Journal of Agricultural Sciences</a>, the <a href="https://krishi.icar.gov.in/jspui/bitstream/123456789/35692/1/AJSS%20paper.pdf" rel="noopener">rice zinc and boron trial in the Asian Journal of Soil Science (2017)</a>, the <a href="https://www.researchgate.net/profile/Sanjib-Kumar-Behera/publication/334193243_Importance_of_Micronutrients_in_Indian_Agriculture/links/5d1c4c97a6fdcc2462bae625/Importance-of-Micronutrients-in-Indian-Agriculture.pdf" rel="noopener">IPNI micronutrient article</a> and the <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP 8th edition</a> on 30 November 2026. Values come from individual trials and vary with soil, crop and manure. The parent paper of the manure table could not be identified, so treat those values as indicative.</p>')])],
      faq=[("Can compost fix zinc deficiency?", "Manure and compost help over time and raise the efficiency of zinc fertilizer, but on a soil short of zinc, ICAR-IISS trials usually combine manure with a zinc source."),
           ("How much zinc is in farmyard manure?", "One published trial table lists 72.8 mg per kg in farmyard manure and 384.2 mg per kg in vermicompost. Values vary with the manure."),
           ("How much zinc does a crop take from the soil?", "In one rice trial, about 107 g per hectare went into the grain and 148 g into the straw. Your crop, soil and yield will differ."),
           ("Why not just add more manure?", "Too much manure in one year can cause nutrient loss and salt build-up, and manure can return only what the feed carried in."),
           ("Is zinc allowed in organic farming?", "NPOP lists zinc, boron, iron, manganese and molybdenum as restricted inputs, so the certification body decides when they can be used.")]),

 dict(slug="micronutrients-in-organic-farming", date="2026-11-30",
      title="Micronutrients in Organic Farming: What Is Allowed",
      h1="Micronutrients in organic farming: what India's standard allows and where to read more",
      desc="Which micronutrients are restricted or permitted under NPOP, how to show a need, and links to every micronutrient guide on this site.",
      answer="Under India's NPOP standard, zinc, boron, iron, manganese, molybdenum and sulphur are restricted inputs, and magnesium sulphate, gypsum and natural calcium carbonate are permitted. Restricted means the certification body decides, usually after other fertility practices have been used. A soil or leaf test is the sensible way to show a need.",
      sections=[
       ("The rule in one table", [
         ("html", _T([
           ['<a href="/micronutrients/zinc">Zinc</a>', "Restricted", "Certification body approval"],
           ['<a href="/micronutrients/boron">Boron</a>', "Restricted", "Certification body approval"],
           ['<a href="/micronutrients/iron">Iron</a>', "Restricted", "Certification body approval"],
           ['<a href="/micronutrients/manganese">Manganese</a>', "Restricted", "Certification body approval"],
           ['<a href="/micronutrients/molybdenum">Molybdenum</a>', "Restricted", "Certification body approval"],
           ['<a href="/micronutrients/sulphur">Sulphur</a>', "Restricted", "Certification body approval"],
           ['<a href="/micronutrients/magnesium">Magnesium</a> (Epsom salt)', "Permitted", "Listed as permitted"],
           ['<a href="/micronutrients/calcium">Calcium</a> (gypsum, natural calcium carbonate)', "Permitted", "Listed as permitted"]],
           ["Nutrient", "NPOP Annex 3(1)", "What it means"])),
         ("html", f'<p>These entries are in <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP Annex 3(1)</a>. We did not find copper in that fertilizer list; copper salts appear in Annex 3(2) as a restricted fungicide used under certification body supervision. Ask your certifier about any copper product.</p>')]),
       ("What restricted means", [
         ("html", f'<p>NPOP says mineral fertilizers are used <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">only in a supplementary role to carbon-based materials, and only when other fertility practices are optimized or exhausted (section 3.1.9)</a>. Commercial products must be <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">evaluated by the certification body before approval (section 3.1.10)</a>.</p>'),
         "NPOP does not itself say a soil or leaf test is compulsory. A test is the sensible way to show that the need is real, so ask your certifier what evidence it wants."]),
       ("A simple order of work", [
         ("html", '<p>1. Test the soil and, for standing crops, the leaf. See <a href="/guides/how-to-take-a-soil-sample">how to take a soil sample</a> and <a href="/guides/soil-health-card-how-to-read">how to read your Soil Health Card</a>.</p>'),
         ("html", '<p>2. Fix the conditions that lock nutrients: pH, hard soil and low carbon. See <a href="/guides/high-ph-soil-alkaline-calcareous">high pH soil</a> and <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a>.</p>'),
         ("html", '<p>3. Use compost and manure. Then ask whether they close the gap: <a href="/guides/can-farm-inputs-fix-zinc-boron-molybdenum">can compost and manure alone fix zinc, boron or molybdenum?</a></p>'),
         "4. If the shortage is real, ask your certification body which restricted input and which product it will approve.",
         "5. Keep records of the test, the decision and the dose."]),
       ("Read more on this site", [
         ("html", '<p><a href="/micronutrients/deficiency-symptoms">Deficiency symptoms</a> to read the leaves. <a href="/micronutrients/how-to-diagnose-and-correct">How to diagnose and correct</a> a shortage. <a href="/micronutrients/nutrient-interactions">Nutrient interactions</a>. <a href="/micronutrients/consequences-of-micronutrient-deficiency">What an unmanaged shortage costs</a>. <a href="/micronutrients/guides/types-of-micronutrient-fertilizers">Types of micronutrient fertilizers</a>. <a href="/micronutrients/guides/micronutrients-soil-health-sustainable-farming">Micronutrients, soil health and sustainable farming</a>.</p>'),
         ("html", '<p>For the wider picture, start with <a href="/guides/what-is-organic-farming">what is organic farming</a> and the <a href="/guides/organic-farming-myths">organic farming myths</a>.</p>'),
         ("html", '<p>We make inputs. Test your soil before you buy anything, from us or anyone. Call or WhatsApp <a href="tel:+919978791167">+91 99787 91167</a> or write to <a href="mailto:sales@gujaratbio.com">sales@gujaratbio.com</a>.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP Regulation, 8th edition 2024 (APEDA)</a>, sections 3.1.9 and 3.1.10 and Annexes 3(1) and 3(2), on 30 November 2026. Rules can change and differ between standards, so confirm with your certification body.</p>')])],
      faq=[("Can I use zinc in organic farming?", "Zinc is listed as a restricted input in NPOP Annex 3(1), so the certification body decides, normally when other fertility practices have been optimized or exhausted."),
           ("Is Epsom salt allowed in organic farming?", "Magnesium sulphate (Epsom salt) is listed as permitted in NPOP Annex 3(1)."),
           ("Is gypsum allowed in organic farming?", "Calcium sulphate (gypsum) is listed as permitted in NPOP Annex 3(1)."),
           ("Do I need a soil test to use restricted inputs?", "NPOP does not state a test as compulsory, but a soil or leaf test is the sensible way to show the need. Ask your certification body what evidence it wants."),
           ("Is sulphur allowed in organic farming?", "Sulphur is listed as restricted in NPOP Annex 3(1), and as a restricted fungicide in Annex 3(2).")]),
 dict(slug="soil-temperature-mulching", date="2026-11-30",
      title="Soil Temperature and Mulching: Keep Soil Life Working",
      h1="Soil temperature and mulching: how a covered soil keeps its microbes working",
      desc="What temperature range soil microbes work in, what mulch does to soil temperature and moisture, and how to mulch without harming the crop.",
      answer="Soil microbes work best in a moderate range, roughly 25 to 30 degrees Celsius, and slow sharply in cold or very hot soil. Mulch insulates the soil surface, lowers peak summer soil temperature and reduces evaporation. Apply it at the right depth, keep it off stems, and use it with care at sowing time.",
      sections=[
       ("The range soil life works in", [
         ("html", f'<p>An extension guide puts the best growth of bacteria and fungi at <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">about 25 to 30 degrees Celsius</a>. The US NRCS says microbial respiration <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">more than doubles for every 10 degrees rise up to about 35 to 40 degrees, and virtually stops below about 5 degrees</a>. FAO notes that activity rises with temperature up to an optimum and then cell damage follows.</p>'),
         ("html", '<p>This is the fourth of five conditions. See <a href="/guides/soil-microbial-activity">why soil microbes do not grow: the five conditions</a>.</p>')]),
       ("What mulch does", [
         ("html", f'<p>The University of Minnesota Extension says <a href="https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/mulching-for-soil-and-garden-health" rel="noopener">mulch insulates the soil surface, reducing temperature fluctuations, and lowers peak warm-season soil temperatures</a>. It also reduces evaporation and helps soil hold water, and blocks light that weeds need.</p>'),
         ("html", f'<p>Field evidence agrees. In a 1978 study on a clay loam in the US Southern Great Plains, <a href="https://agris.fao.org/search/en/records/65de45b24c5aef494fdb5ba7" rel="noopener">more wheat straw on the surface lowered mean, maximum and minimum soil temperatures</a>. The effect per tonne was largest at the lowest rate, 1 tonne per hectare, and became smaller as the rate rose.</p>')]),
       ("When mulch can hurt", [
         ("html", f'<p>The same study found that heavy straw rates <a href="https://agris.fao.org/search/en/records/65de45b24c5aef494fdb5ba7" rel="noopener">delayed the time when soil reached favourable temperatures and slowed early growth</a>, although later, when soil water limited growth, the heavily mulched plots grew better because they held more water. Germination itself was not affected.</p>'),
         ("html", f'<p>Minnesota Extension advises <a href="https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/mulching-for-soil-and-garden-health" rel="noopener">a depth of 2 to 4 inches, mulch kept clear of stems and a 6-inch mulch-free ring around trees</a>. Straw should be weed-free, thick grass clippings can mat and restrict oxygen, and stone or gravel may increase soil temperature.</p>'),
         "In cool seasons, mulch can hold soil cooler for longer. If you sow in cold soil, keep mulch thin until the seedlings are up."]),
       ("A simple plan", [
         "Keep the soil covered with a crop, residues or mulch, especially through summer.",
         "Put thicker mulch around established plants and thinner mulch where seed is germinating.",
         "Use mulch together with enough water; it saves water but does not replace irrigation.",
         ("html", '<p>Mulch becomes organic matter as it breaks down. See <a href="/guides/soil-organic-carbon-why-low-how-to-raise">soil organic carbon</a> and <a href="/guides/soil-moisture-and-soil-life">soil moisture and soil life</a>. We make inputs. Test your soil before you buy anything, from us or anyone.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/mulching-for-soil-and-garden-health" rel="noopener">University of Minnesota Extension mulching guide</a>, the <a href="https://agris.fao.org/search/en/records/65de45b24c5aef494fdb5ba7" rel="noopener">1978 straw mulch study record (Unger, Agronomy Journal) on FAO AGRIS</a>, the <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">NRCS soil respiration note</a>, the <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">New Mexico State University guide</a> and the <a href="https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en" rel="noopener">FAO page on physical factors</a> on 30 November 2026. Mulch effects depend on the material, rate, climate and soil, so try it on one plot first. A third mulch paper we tried to read did not open, so we did not use it.</p>')])],
      faq=[("What temperature is best for soil microbes?", "An extension guide puts it at about 25 to 30 degrees Celsius for bacteria and fungi, with activity falling quickly above 30."),
           ("Does mulch lower soil temperature?", "Yes. Minnesota Extension says mulch lowers peak warm-season soil temperatures, and a straw mulch study found higher rates lowered mean, maximum and minimum soil temperatures."),
           ("Does mulch save water?", "Mulch reduces evaporation and helps soil hold water, according to Minnesota Extension."),
           ("How thick should mulch be?", "Minnesota Extension suggests 2 to 4 inches for garden beds, kept off stems and tree trunks. Field crops need lower rates, so try one plot first."),
           ("Can mulch harm seedlings?", "Heavy straw rates delayed warming and slowed early growth in one study, so use thin mulch at sowing.")]),

 dict(slug="soil-moisture-and-soil-life", date="2026-11-30",
      title="Soil Moisture and Soil Life: Not Dry, Not Waterlogged",
      h1="Soil moisture and soil life: how much water is right, and why waterlogging hurts",
      desc="Why dry soil stops soil microbes and waterlogged soil starves them of air, what field capacity and available water mean, and how to decide when to irrigate.",
      answer="Soil microbes need water for their enzymes and metabolism, so very dry soil stops them. But wet soil cuts oxygen, so waterlogging slows them too. The aim is moist, crumbly soil. Field capacity, available water and allowable depletion are the three ideas that tell you how much water the soil holds and when to irrigate.",
      sections=[
       ("Two ways water goes wrong", [
         ("html", f'<p>FAO says water is needed for the enzyme activity and metabolism of soil organisms and that very dry soil limits them, while <a href="https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en" rel="noopener">wet soil reduces oxygen diffusion, so anaerobic conditions can follow</a>. The NRCS adds that microbial respiration rises with moisture <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">until low oxygen becomes the limit</a>, and that extremely wet soils can produce methane or sulphides.</p>'),
         ("html", f'<p>New Mexico State University warns that standing water favours nitrogen loss by denitrification, and that <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">up to 20 percent of applied nitrogen can be lost</a>, so it is critical not to over-irrigate or compact the soil.</p>')]),
       ("Three ideas that make irrigation easier", [
         ("html", f'<p>Field capacity is the water a soil holds after extra water has drained. The University of Minnesota Extension says <a href="https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/basics-of-irrigation-scheduling" rel="noopener">sandy soils reach it about 24 hours after saturation and heavier soils take two to three days</a>.</p>'),
         ("html", f'<p>Available water is what a crop can use, the water between field capacity and the permanent wilting point. The same guide shows how much soils hold, in inches of water per foot of soil: <a href="https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/basics-of-irrigation-scheduling" rel="noopener">about 0.1 to 0.4 for sand, 1.9 to 2.2 for loam, 2.3 to 2.5 for silt loam and clay loam, and 1.7 to 1.9 for clay</a> (about 8 to 33, 160 to 183, 190 to 208 and 142 to 158 millimetres per metre). An Oregon State guide gives somewhat different bands for some textures, so treat these as approximate.</p>'),
         ("html", f'<p>Allowable depletion is how much of that available water the crop can use before you irrigate. Minnesota Extension says <a href="https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/basics-of-irrigation-scheduling" rel="noopener">irrigation has historically kept the deficit below 50 percent of available water</a> and suggests different limits by crop and stage, for example 30 to 40 percent for potato during tuber formation and bulking. It advises refilling to field capacity, leaving room for rain, and checking at least twice a week.</p>')]),
       ("What this means in your field", [
         "A sandy soil holds little water, so it needs lighter and more frequent irrigation. A silt loam or clay loam holds much more.",
         "Do not irrigate to stand water on the surface. Standing water drives out air and can waste nitrogen.",
         "Keep the soil covered. See <a href=\"/guides/soil-temperature-mulching\">soil temperature and mulching</a> and <a href=\"/guides/soil-organic-carbon-why-low-how-to-raise\">soil organic carbon</a>, which raises water-holding capacity.",
         ("html", '<p>Waterlogged soil is often also hard soil. See <a href="/guides/hard-compact-soil">why soil becomes hard and how to bring it back</a>. We make inputs. Test your soil before you buy anything, from us or anyone.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read the <a href="https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en" rel="noopener">FAO page on physical factors</a>, the <a href="https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf" rel="noopener">NRCS soil respiration note</a>, the <a href="https://pubs.nmsu.edu/_a/A153/index.html" rel="noopener">New Mexico State University guide</a>, the <a href="https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/basics-of-irrigation-scheduling" rel="noopener">University of Minnesota Extension irrigation scheduling guide</a> and the <a href="https://extension.oregonstate.edu/catalog/em-9544-soil-plant-water-relationships" rel="noopener">Oregon State University guide on soil-plant-water relationships</a> on 30 November 2026. These guides come from the United States, so use their figures to understand the idea and ask your KVK for crop-wise irrigation advice for your region. Millimetre values are our conversions.</p>')])],
      faq=[("Why does dry soil stop soil microbes?", "Water is needed for the enzymes and metabolism of soil organisms, so very dry soil limits their activity."),
           ("Why does waterlogging harm soil life?", "Wet soil reduces oxygen diffusion, so air-breathing microbes slow down and anaerobic conditions can follow."),
           ("What is field capacity?", "The water a soil holds after excess water has drained away. Sandy soils reach it in about a day and heavier soils in two to three days, according to Minnesota Extension."),
           ("When should I irrigate?", "When the crop has used a set share of the available water. Minnesota Extension notes the share is often kept below 50 percent and varies by crop and stage."),
           ("Does over-irrigation waste nitrogen?", "Standing water favours denitrification, and up to 20 percent of applied nitrogen can be lost, according to New Mexico State University.")]),

 dict(slug="biofertilizers-what-they-can-and-cannot-do", date="2026-11-30",
      title="Biofertilizers: What They Can and Cannot Do",
      h1="Biofertilizers: what they can do, what they cannot do and how to check a packet",
      desc="What Indian biofertilizer standards test for, why live counts matter, why a biofertilizer cannot fix a soil that fails the five conditions, and where it fits in organic farming.",
      answer="A biofertilizer is a live product: Rhizobium, Azotobacter, phosphate-solubilizing bacteria and others. India's Fertiliser Control Order sets minimum live counts and lab efficacy tests. A biofertilizer cannot create air, carbon, the right pH, temperature or moisture, and it cannot supply a nutrient the soil lacks. It is permitted under NPOP.",
      sections=[
       ("What the Indian standard tests", [
         ("html", f'<p>Schedule III of the Fertiliser Control Order covers Rhizobium, Azotobacter, Azospirillum, phosphate-solubilizing, potassium-mobilizing and zinc-solubilizing bacteria and mycorrhiza. For most bacterial products it asks for a <a href="https://www.agri.goa.gov.in/Upload/Acts%20And%20Rules/Schedule%20III%20of%20FCO.pdf" rel="noopener">minimum viable count of 5 x 10^7 cells per gram of carrier or 1 x 10^8 per millilitre of liquid</a> when made, with no contamination at a stated dilution.</p>'),
         ("html", f'<p>It sets lab tests for the job each does. Rhizobium must show <a href="https://www.agri.goa.gov.in/Upload/Acts%20And%20Rules/Schedule%20III%20of%20FCO.pdf" rel="noopener">effective nodulation on the listed crops</a>, Azotobacter must fix at least 10 mg of nitrogen per gram of sucrose used, and phosphate-solubilizing bacteria must show at least 30 percent solubilisation or a clear zone of at least 5 mm. These are lab tests, not field guarantees.</p>'),
         ("html", f'<p>The standard\'s tolerance limit asks for a total viable count of at least <a href="https://www.agri.goa.gov.in/Upload/Acts%20And%20Rules/Schedule%20III%20of%20FCO.pdf" rel="noopener">10^7 cells per gram of carrier or 5 x 10^7 per millilitre of liquid during the entire shelf life</a>. Samples are to be drawn from packets kept away from dampness, air, light and dust.</p>')]),
       ("What that means when you buy", [
         "A live product loses count with heat, sun and age. Buy from a shop that stores packets cool and shaded, and check the manufacture and expiry dates.",
         "Ask the supplier for the batch number and the viable count printed on the packet.",
         "Apply as the label says, and keep live products away from chemical seed or soil treatments unless the label says it is safe.",
         ("html", '<p>For crop-wise choices, see <a href="/guides/which-biofertilizers-to-use">which biofertilizers to use</a>.</p>')]),
       ("What a biofertilizer cannot do", [
         ("html", '<p>It cannot create the conditions microbes need. Air, food, pH, temperature and moisture decide whether the microbes live. See <a href="/guides/soil-microbial-activity">why soil microbes do not grow: the five conditions</a>.</p>'),
         ("html", '<p>It cannot supply a nutrient the soil does not have. A phosphate-solubilizing bacterium can release phosphorus that is in the soil; it cannot add zinc, boron or molybdenum that are missing. See <a href="/guides/can-farm-inputs-fix-zinc-boron-molybdenum">can compost and manure alone fix a zinc, boron or molybdenum shortage?</a></p>'),
         "It does not replace a soil test. A product that works in one field may do little in another, and the lab tests above say nothing about your soil."]),
       ("In organic farming", [
         ("html", f'<p>Bacterial preparations (biofertilizers) are marked permitted in <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP Annex 3(1)</a>, but commercial products are <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">evaluated by the certification body before approval (section 3.1.10)</a>. See <a href="/guides/organic-farming-myths">the organic farming myths</a>.</p>'),
         ("html", '<p>We make biofertilizers, including <a href="/products/immunity-consortia">Immunity Consortia</a>. Test your soil before you buy anything, from us or anyone.</p>')]),
       ("How we checked this", [
         ("html", f'<p>The Gujarat Bio Organics team read <a href="https://www.agri.goa.gov.in/Upload/Acts%20And%20Rules/Schedule%20III%20of%20FCO.pdf" rel="noopener">Schedule III of the Fertiliser Control Order (biofertilizer standards)</a> and the <a href="https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf" rel="noopener">NPOP 8th edition</a> on 30 November 2026. The schedule does not state shelf life in months in the text we read, and a PGS-India biofertilizer guide we tried to open did not load, so we did not use it.</p>')])],
      faq=[("What is a biofertilizer?", "A live product containing useful microbes, such as Rhizobium, Azotobacter or phosphate-solubilizing bacteria, that supports crop nutrition."),
           ("How many live bacteria should a biofertilizer have?", "The Fertiliser Control Order asks for at least 5 x 10^7 cells per gram of carrier at manufacture and at least 10^7 per gram during shelf life for most bacterial products."),
           ("Are biofertilizers allowed in organic farming?", "Yes. NPOP lists bacterial preparations as permitted, and the certification body evaluates commercial products."),
           ("Can a biofertilizer replace fertilizer?", "No. It can make better use of nutrients that are in the soil but cannot supply a nutrient the soil lacks."),
           ("Why did my biofertilizer not work?", "Common reasons are dead or old stock and a soil that fails on air, carbon, pH, temperature or moisture. Check dates and the five conditions.")]),
]
