# Deeper content for pages that were too thin. Keyed by page path.
# hook: opening reality check (true, sourced where it carries a number). stats: [(figure, label)].
# add: extra sections [(heading, items)] in the same format as content_knowledge.py. faq: extra questions. sources: [(name, url)].
# Rules: no doses, no promises, results only as attributed farmer experience, no competitor names.
CSE = ("Centre for Science and Environment, Indian soils severely deficient in essential nutrients (Soil Health Card data, 2023-25)", "https://www.cseindia.org/indian-soils-severely-deficient-in-essential-nutrients-12908")
NITI = ("NITI Aayog / EPW, Fertiliser use and imbalance in India", "https://www.niti.gov.in/sites/default/files/2021-08/4_EPW_Article_Fertiliser_Use_and_Imbalance_in_India.pdf")

DEEP = {
"/crop-problems/mango-fruit-drop": dict(
  hook="In one study of Indian mango varieties, about half of the young fruit fell in the first 15 days after set, and Alphonso lost close to 90% of its set fruit before harvest. Most growers think they have a disease problem. Usually they have a stress and reserves problem.",
  stats=[("~50%", "of young fruit can drop in the first 15 days"), ("~90%", "of set fruit lost in Alphonso in one study"), ("45 days", "the main drop period after fruit set")],
  add=[("The three waves of drop, and what each one tells you", [
         "<strong>Wave 1, flowers and pinhead fruit (first 1 to 2 weeks):</strong> mostly unfertilised flowers. This is normal and you cannot stop it. Poor pollination in cloudy, wet or very cold weather makes it heavier.",
         "<strong>Wave 2, pea to marble size (2 to 6 weeks):</strong> the tree drops fruit it cannot feed. This is where water stress, hot winds, hoppers and a hungry tree show up. This is the drop you can reduce.",
         "<strong>Wave 3, near-mature fruit (April to May):</strong> heat waves, sudden heavy irrigation after a dry spell, fruit fly and stem-end problems. Losses here hurt most, because the fruit is almost ready."]),
       ("A 10-minute field check before you spray anything", [
         "Shake a few panicles over a white cloth. Many small jumping insects means hoppers, not a nutrient problem.",
         "Look at the dropped fruit: a black, shrivelled stalk end points to disease; a clean break at the stalk points to stress.",
         "Dig a hand-deep hole in the basin. Dry, cracked soil during fruit set is the most common cause we see in Saurashtra and Kutch orchards.",
         "Compare trees: if only the trees that carried a heavy crop last year are dropping, the cause is low reserves, not weather.",
         "Note the date and weather. Drop that follows two or three days of hot, dry wind is weather stress."]),
       ("Mistakes that make drop worse", [
         "Flooding the basin after a long dry gap. The sudden swing shocks the tree and fruit falls within days.",
         "Spraying mixtures of several chemicals during full bloom, which can harm flowers and pollinating insects.",
         "Feeding the tree only when fruit is already falling. Reserves are built after harvest, months earlier.",
         "Ignoring the basin: bare, hot soil loses water fast. A mulch of dry leaves or straw keeps roots cooler."]),
       ("What some growers tell us", [
         ("html", "<p>Mango growers who switched from irregular to light, regular watering at fruit set, and who fed their trees soon after harvest, have told us they saw less drop the following season. That is their experience, in their orchards; soil, variety, weather and care decide the result in yours.</p>")])],
  faq=[("Is 90% fruit drop normal in mango?", "Losing most of the flowers and pinhead fruit is normal. Losing most fruit at marble size or later is not, and usually points to water stress, heat, pests or a weak tree."),
       ("Do hormone sprays stop mango fruit drop?", "Some plant growth regulators are used under expert advice, but they cannot make up for a dry, hungry or pest-hit tree. Fix water, pests and nutrition first, and follow your local horticulture office on any spray.")],
  sources=[("Studies on fruit drop in mango varieties, Journal of Tropical Agriculture (Kerala Agricultural University)", "https://jtropag.kau.in/index.php/ojs2/article/view/93")]),

"/crop-problems/mango-alternate-bearing": dict(
  hook="A mango tree that gives you a bumper crop this year is quietly spending next year's crop. That is why so many orchards swing between a rich year and a poor one. The cycle can be softened, but only by acting in the months after harvest, when most growers have stopped looking at the tree.",
  add=[("Why the 'on' year steals from the 'off' year", [
         ("html", "<p>Mango flowers form on shoots that grew and matured in the previous season. Those shoots need food: sugars and starch made by the leaves and stored in the branches and roots. In an 'on' year, the fruit pulls almost all of that food. The tree makes few new shoots, those shoots do not mature in time, and next season there is little to flower on.</p>"
                  "<p>Varieties differ. Many traditional varieties, including Alphonso, Kesar, Langra and Dashehari, are known for strong alternate bearing. Some newer hybrids, such as Amrapali, were bred partly to bear more regularly.</p>")]),
       ("The after-harvest calendar that decides next year", [
         "<strong>Within a month of harvest:</strong> remove dead, crossing and inward-growing branches so light reaches the canopy, and clear the basin.",
         "<strong>Early monsoon:</strong> this is when the tree builds new shoots. Balanced feeding and healthy soil now matter more than any spray at flowering.",
         "<strong>Through the monsoon:</strong> keep drainage open. Waterlogged roots cannot feed the new flush.",
         "<strong>Before flowering:</strong> the new shoots must mature, turning from soft and bronze to hard and dark green. Avoid heavy nitrogen late in the season, which pushes fresh soft growth instead.",
         "<strong>At flowering and fruit set:</strong> protect the panicles from hoppers and keep soil moisture steady."]),
       ("Signs your tree is heading into an 'off' year", [
         "Very few new shoots after harvest, or shoots that stay short.",
         "Leaves that are pale, small or fall early.",
         "A crop last season that bent the branches.",
         "Trees on the same farm flowering well while one block stays green."]),
       ("What about chemical flower inducers?", [
         ("html", "<p>Growth-retarding chemicals are used in some regions to force flowering. They are not a substitute for a well-fed tree, and wrong use can harm trees and leave residues. Use them only on the advice of your state horticulture department or a mango research station, and never on weak or young trees.</p>")])],
  faq=[("Can alternate bearing be stopped completely?", "Rarely in strongly alternate varieties, but good after-harvest care and thinning of very heavy crops can make the swings much smaller."),
       ("Which mango variety bears every year?", "Some hybrids, such as Amrapali, bear more regularly than many traditional varieties. Ask your local mango research station which suits your area.")],
  sources=[]),

"/crop-problems/citrus-dieback": dict(
  hook="In the 2000s the orange belt around Nagpur lost half its orange area in under ten years, and trees that once lived 65 to 70 years started dying at 30. Root rot, pests, heat and tired soil did it together. Dieback at the branch tip is the first warning that the roots are in trouble.",
  stats=[("50%", "of Nagpur division's orange area lost, 1995 to 2004"), ("30-35 yrs", "orchard life, down from 65-70 years"), ("46°C+", "the 2010 heat that killed lakhs of trees")],
  add=[("Read the tree from the bottom up", [
         "<strong>Collar and trunk:</strong> gum oozing from cracked bark near soil level means gummosis (Phytophthora). Scrape the bark gently: brown, wet tissue below is a bad sign.",
         "<strong>Feeder roots:</strong> scratch the soil under the canopy edge. Healthy feeder roots are white or cream and firm. Brown roots that slip their skin are rotting.",
         "<strong>Leaves:</strong> yellow patches between veins on new leaves point to zinc or iron shortage; blotchy, uneven yellowing on one side of the tree needs an expert check for greening disease.",
         "<strong>Twigs:</strong> small holes and sawdust on branches mean bark borer. Dieback from the tip with no other signs often follows a root problem."]),
       ("Why alkaline and salty soils make it worse", [
         ("html", "<p>Much of western and central India has alkaline, calcareous soil. In such soil, zinc and iron are present but locked in forms the roots cannot take up. A citrus tree on weak roots in alkaline soil runs short of exactly the nutrients it needs to make new leaves, so branches thin out and die back. Salty irrigation water adds to the damage by burning the fine roots.</p>")]),
       ("A practical rescue plan", [
         "Stop water touching the trunk: use a double-ring basin so the area around the trunk stays dry.",
         "Open drainage before the monsoon; standing water for even a few days damages roots.",
         "Get an expert to confirm gummosis or greening before you spend on sprays. Greening has no cure, and infected trees spread it.",
         "Test soil and irrigation water. Fix pH and salinity issues you can fix, and feed micronutrients the tree is short of.",
         "Prune dead wood back to healthy tissue after the cause is known, and seal large cuts.",
         "Rebuild organic matter in the basin every season."])],
  faq=[("What causes dieback in citrus?", "Dieback is a symptom with several causes. Twig dieback (anthracnose) is caused by the fungus Colletotrichum gloeosporioides. Root and collar rot come from Phytophthora. Greening is caused by a bacterium spread by the citrus psyllid. Zinc or iron shortage, waterlogging and salty water add to it."),
       ("Is dieback in lemon the same as in orange?", "Yes. Lemon, lime, orange and mosambi show the same tip dieback, and the causes and checks are the same."),
       ("Is citrus dieback contagious?", "Dieback itself is a symptom. Some causes, such as Phytophthora and greening disease, do spread, so find the cause early."),
       ("Can an old declining lemon tree be saved?", "If the collar and a good part of the roots are healthy, yes, often. If the trunk is girdled by rot or the tree has greening, replanting with healthy nursery stock is usually wiser.")],
  sources=[("Down To Earth, Orange tumbles (2012)", "https://www.downtoearth.org.in/environment/orange-tumbles-37976"),
           ("ICAR-Central Citrus Research Institute, Nagpur", "https://ccri.icar.gov.in/")]),

"/crop-problems/potato-small-tubers": dict(
  hook="India harvests roughly half as many tonnes of potato per hectare as the Netherlands or the USA, on average. A big part of that gap is decided in two short windows of the crop that many growers miss: tuber initiation and bulking.",
  stats=[("28-30 t/ha", "average Indian potato yield"), ("about 2x", "yield in the Netherlands and the USA"), ("25-30%", "share of Indian growers using quality seed")],
  add=[("Two windows that decide your harvest", [
         "<strong>Tuber initiation (about 5 to 8 weeks after planting, depending on variety):</strong> stolons swell and the plant decides how many tubers to carry. Dry soil, heat, or a big push of nitrogen at this time means fewer tubers.",
         "<strong>Bulking (the next 6 to 8 weeks):</strong> the leaves send sugars down and tubers grow fast. Every day of water stress or leaf loss now means smaller potatoes. Healthy leaves are your factory."]),
       ("Seed is half the story", [
         ("html", "<p>Only about a quarter to a third of Indian potato growers use quality-assured seed; the rest plant tubers saved from the last crop. Saved seed carries viruses that build up year after year, giving weak plants that set few, small tubers. Buying certified or well-tested seed every two or three seasons is one of the cheapest yield fixes available.</p>")]),
       ("A quick dig test", [
         "Around 45 days after planting, carefully dig two plants from a good patch and two from a weak patch.",
         "Count the swelling stolon tips. Few tips on the weak plants points to stress at initiation.",
         "Check the roots: brown, short roots point to hard or salty soil, or waterlogging.",
         "Look at the lower leaves: early yellowing or blight spots mean the leaf factory is closing early."]),
       ("Common mistakes", [
         "Heavy urea late in the crop. The plant grows leaves, not potatoes.",
         "Long gaps between irrigations during bulking, then heavy watering. This can cause cracks and hollow heart.",
         "Ignoring potash. Potato needs plenty of it for tuber filling and quality.",
         "Waiting for blight before protecting leaves in cold, foggy weather."])],
  faq=[("At what stage do potatoes grow fastest?", "During bulking, after tuber initiation. Steady water and healthy leaves at this stage decide tuber size."),
       ("Why are my potatoes many but small?", "A plant that sets many tubers but cannot feed them gives small potatoes. Weak leaves, water stress or low potash during bulking are the usual causes.")],
  sources=[("FreshPlaza, India's potato yield gap linked to seed system weaknesses (Aug 2026)", "https://www.freshplaza.com/asia/article/9863197/india-s-potato-yield-gap-linked-to-seed-system-weaknesses/"),
           ("ICAR-Central Potato Research Institute", "https://cpri.icar.gov.in/")]),

"/crop-problems/sugarcane-poor-germination": dict(
  hook="Every gap in a sugarcane row is a clump that never pays you back, for the plant crop and every ratoon after it. Gaps are cheapest to prevent on planting day and most expensive to ignore.",
  add=[("Why a gap costs more than it looks", [
         ("html", "<p>Sugarcane is a long crop, and a ratoon grows back from the same stubble. A gap in the plant crop stays a gap in the first and second ratoon unless it is filled early. Neighbouring clumps do send out more tillers into the space, but rarely enough to make up the loss, and late tillers often die before harvest.</p>")]),
       ("Planting-day checklist", [  # table since 27 Dec 2026 (sugarcane funnel); row texts keep their translations
         ("html", '<div class="tablewrap"><table class="packs"><thead><tr><th>Check</th><th>What to do on planting day</th></tr></thead><tbody><tr><td>Seed cane</td><td>Take setts from a healthy nursery crop that is about 8 to 10 months old. Old, mature cane germinates more slowly.</td></tr><tr><td>Cutting to planting</td><td>Plant within a day of cutting; setts that dry in the sun lose buds.</td></tr><tr><td>Buds</td><td>Check buds before planting: plump, firm buds with no damage. Discard setts with dried, split or red-rotted tissue.</td></tr><tr><td>Soil moisture</td><td>Plant into soil that is moist but not muddy; irrigate lightly soon after if the soil is dry.</td></tr><tr><td>Planting depth</td><td>Do not plant too deep; a light soil cover is enough.</td></tr><tr><td>Sett treatment</td><td>Treat setts as recommended by your sugar factory or agriculture office against sett rot and termites.</td></tr><tr><td>Immunity from planting</td><td>Immunity Granules 1 bag (8 kg) per vigha with every fertilizer dose, mixed with the fertilizer; Immunity Sugarcane Special 500 ml per vigha near the root zone, right after planting or as soon as possible.</td></tr></tbody></table></div>')]),
       ("Newer planting methods worth asking about", [
         ("html", "<p>Single-bud setts and nursery-raised seedlings (settlings) are used more widely now. They need less seed cane, and transplanting healthy seedlings gives a more even stand. Ask your sugar factory's cane department whether they supply seedlings in your area.</p>")]),
       ("Gap filling: the 30-day rule", [
         "Walk the field three to four weeks after planting and mark gaps longer than about a foot.",
         "Fill gaps with pre-sprouted setts or seedlings raised at the same time as the main planting.",
         "Gaps filled after about 45 days rarely catch up with the crop around them."])],
  faq=[("Why do sugarcane setts rot instead of sprouting?", "Usually waterlogged or very wet soil, damaged setts, or setts taken from a diseased crop. Sett treatment and good drainage lower the risk."),
       ("Does soaking setts help germination?", "Soaking setts in water for some hours before planting is a common practice, especially when the cane is a little old or dry. Follow your sugar factory's advice on any treatment added to the water.")],
  sources=[("ICAR-Sugarcane Breeding Institute, Coimbatore", "https://sugarcane.icar.gov.in/")]),

"/crop-problems/apple-root-rot": None,
}

GUIDE_DEEP = {
"/guides/compost-and-humic-acid": dict(
  hook="Soil Health Card tests of about 1.3 crore samples in 2023-25 found almost half of India's farm soils low in organic carbon. Soil without organic matter holds less water, holds fewer nutrients and lets more of your fertilizer wash away.",
  stats=[("48.5%", "of tested soils low in organic carbon"), ("64%", "low in nitrogen"), ("1.3 crore", "soil samples tested, 2023-25")],
  add=[("Compost and humic acid are not the same thing", [
         "<strong>Compost</strong> is decomposed farm waste. It adds organic matter, food for soil life and small amounts of many nutrients. You need tonnes of it per acre to change soil, and it works over seasons.",
         "<strong>Humic acid</strong> is a concentrated part of organic matter, extracted from sources such as leonardite or lignite. It is used in much smaller amounts and mainly helps the soil hold and release nutrients and supports root growth.",
         "Neither replaces the other. Compost builds the soil body; humic substances help the root zone work better while that body is being built."]),
       ("How to make compost that is actually ready", [
         "Mix green material (fresh crop waste, dung) with brown material (dry leaves, straw).",
         "Keep the heap moist like a squeezed sponge, not wet.",
         "Turn it every two to three weeks so air reaches the middle.",
         "Ready compost is dark, crumbly, smells like soil and is no longer hot. Half-made compost can rob nitrogen from your crop."]),
       ("When humic acid makes sense", [
         "Sandy soils that hold little water and lose nutrients fast.",
         "Old, heavily cropped land where organic matter is very low.",
         "Crops at transplanting or root-building stages.",
         "Alongside fertilizers, to help more of what you apply stay in the root zone. Check the product's FCO grade and label before buying."])],
  faq=[("Can humic acid replace compost?", "No. Humic acid is used in small amounts and supports the root zone; compost adds bulk organic matter and soil life. They work best together."),
       ("How do I know if my soil is low in organic carbon?", "A soil test reports organic carbon. Many Indian soil labs class values below about 0.5% as low.")],
  sources=[CSE]),

"/guides/how-to-take-a-soil-sample": dict(
  hook="A soil test is only as good as the sample. A spoonful taken from one corner, near the dung heap or under a tree can give a report that is wrong for the whole field, and you spend a season fertilizing the wrong way.",
  add=[("Step by step, the right way", [
         "Divide the farm into blocks that look and behave alike: same soil colour, same crop history, same slope.",
         "In each block, take soil from 8 to 10 spots in a zig-zag walk.",
         "At each spot, scrape away grass and leaves, dig a V-shaped pit about 15 cm (6 inches) deep for field crops, and slice a thin layer from one side.",
         "For orchards, sample deeper, as advised by your lab, and from the area under the canopy edge where feeder roots are.",
         "Mix all the slices in a clean bucket, remove stones and roots, and keep about half a kilo.",
         "Dry it in shade, put it in a clean cloth or plastic bag, and label it with your name, field, crop and date."]),
       ("Where not to sample", [
         "Near bunds, channels, trees, compost or dung heaps, or where fertilizer was just applied.",
         "Wet, waterlogged patches, unless you want to test that patch separately.",
         "Using a rusty tool or a fertilizer bag, which can change the result."]),
       ("When to sample", [
         "After harvest and before the next sowing, when the field is empty.",
         "At least two months after the last fertilizer or manure application.",
         "Every two to three years, and the same time of year, so you can compare reports."]),
       ("Reading the report", [
         ("html", "<p>The main numbers are pH, EC (salt), organic carbon, nitrogen, phosphorus, potash and micronutrients such as zinc, iron and boron. The Soil Health Card scheme gives free tests through government labs. Ask the lab or your agriculture officer to explain the recommendation for your crop, and keep the old reports.</p>")])],
  faq=[("How deep should I take a soil sample?", "For most field crops, about 15 cm (6 inches). For orchards and deep-rooted crops, ask your lab; deeper samples are common."),
       ("Can I mix samples from two different fields?", "Only if they have the same soil, crop history and management. Otherwise send separate samples.")],
  sources=[("Soil Health Card scheme, Government of India", "https://soilhealth.dac.gov.in/")]),

"/guides/why-yields-fall-on-old-land": dict(
  hook="Many farmers now put more fertilizer on the same field than their fathers did and harvest no more. The soil is not lazy. It is short of what the fertilizer bag does not contain.",
  stats=[("8.2:3.2:1", "India's N:P:K use in 2012-13"), ("4:2:1", "the long-used reference ratio"), ("48.5%", "of tested soils low in organic carbon")],
  add=[("Five reasons old land gives less", [
         "<strong>Imbalanced feeding:</strong> India uses far more nitrogen than potash. Urea makes plants green, but without enough potash, phosphorus, sulphur and micronutrients the extra nitrogen is wasted.",
         "<strong>Hidden hunger:</strong> zinc, boron, sulphur and iron are taken out with every harvest and rarely put back. Shortage shows as weak yields long before it shows on the leaves.",
         "<strong>Falling organic matter:</strong> crop residue burnt or removed, little compost added. The soil holds less water and fewer nutrients.",
         "<strong>Hard soil:</strong> repeated tillage at the same depth makes a hard layer that roots cannot cross.",
         "<strong>Salt build-up:</strong> salty borewell water and poor drainage slowly push salt into the root zone."]),
       ("How to tell which problem is yours", [
         "Get a soil test that includes organic carbon, EC and micronutrients, not just NPK.",
         "Test your irrigation water once; salty water explains many 'unexplained' yield falls.",
         "Dig a pit and look for a hard layer and where roots stop.",
         "Compare your best and worst patches; the difference is usually soil, not seed."]),
       ("Bringing old land back", [
         "Feed by soil test, with potash, sulphur and micronutrients where needed.",
         "Return crop residue to the soil and add compost or farmyard manure every season.",
         "Rotate with a pulse or green manure crop.",
         "Break hard layers with deeper tillage once every few years.",
         "Manage salty water with drainage and, where advised, gypsum."])],
  faq=[("Why does more urea not increase my yield?", "Because the crop is limited by something else, often potash, sulphur, zinc or poor roots. Adding more of what is not short does not help."),
       ("How long does it take to revive tired soil?", "Some changes, such as correcting a micronutrient shortage, show in one crop. Building organic matter takes several seasons of steady effort.")],
  sources=[NITI, CSE]),

"/guides/what-are-biostimulants": dict(
  hook="Until 2021, there was no legal category for biostimulants in India, and about 30,000 products were on the market under that name. Today a biostimulant has to be listed in Schedule VI of the Fertiliser (Control) Order to be sold legally. Many farmers still do not know to check.",
  stats=[("2021", "biostimulants brought under the Fertiliser Control Order"), ("9", "product categories in Schedule VI"), ("17 June 2025", "provisional registrations ended")],
  sources=[("Ministry of Agriculture and Farmers Welfare (PIB): Regulation of Biostimulant Products under FCO, 1985 (9 September 2025)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2165081"),
           ("Department of Agriculture and Farmers Welfare, Fertiliser (Control) Order", "https://agriwelfare.gov.in/"),
           ("du Jardin P. (2015), Plant biostimulants: definition, concept, main categories and regulation. Scientia Horticulturae", "https://orbi.uliege.be/bitstream/2268/187492/1/PduJardin2015_Plant-Biostimulants_InPress.pdf"),
           ("Yakhin et al. (2017), Biostimulants in plant science: a global perspective. Frontiers in Plant Science", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5266735"),
           ("AHDB: Biostimulants basics for growers", "https://ahdb.org.uk/news/ahdb-outlines-biostimulants-basics"),
           ("AgroSpectrum India: From thirty thousand to 146, who still sells biostimulants", "https://agrospectrumindia.com/features/43/35172/from-thirty-thousand-to-146-who-still-sells-biostimulants.html")]),
}

DEEP = {k: v for k, v in DEEP.items() if v}
DEEP.update(GUIDE_DEEP)

# ---------------- Batch 2: crop pages and hubs
DEEP.update({
"/crops/chilli": dict(
  hook="India grows more chilli than any other country, yet one tiny insect can wipe out a field: thrips and whiteflies carry leaf curl, and once a plant is curled it rarely bears well again. In chilli, the battle is won in the nursery, weeks before the first flower.",
  add=[("Where chilli growers lose money", [
         "<strong>Leaf curl:</strong> spread by thrips, whitefly and mites. Infected plants stay stunted and drop flowers. Prevention is the only cure.",
         "<strong>Flower drop in heat:</strong> above about 35°C, or when watering is irregular, chilli drops flowers in large numbers.",
         "<strong>Plants that stop early:</strong> chilli is picked for months. A plant not fed after each picking runs out of strength and the late pickings, often the best paid, are lost.",
         "<strong>Fruit rot and die-back:</strong> follow rain and humid weather; dead twig tips and spotted fruit are the warning."]),
       ("A simple weekly routine in the field", [
         "Turn over a few leaves each week and look underneath for thrips and whitefly; act early, before numbers explode.",
         "Remove and destroy the first curled plants you see; they spread the virus.",
         "Keep yellow and blue sticky traps around the field to see what is flying in.",
         "Water lightly and regularly; avoid long dry gaps followed by flooding.",
         "Feed after every picking so the next flush of flowers has food."])],
  faq=[("Can a chilli plant with leaf curl recover?", "Mild curl from mites can recover after control, but virus leaf curl does not. Remove infected plants early and control the insects that spread it."),
       ("Why do chilli plants stop fruiting after a few pickings?", "Usually the plant runs short of food and roots after heavy cropping, often with heat or water stress. Feeding after each picking and steady water keep it bearing longer.")],
  sources=[("Spices Board India, chilli", "https://www.indianspices.com/")]),

"/crops/maize": dict(
  hook="In 2018 a new pest arrived in Karnataka and spread across India in about a year: the fall armyworm. It feeds deep inside the maize whorl, where sprays struggle to reach. Fields that are not checked in the first 30 days can lose the crop before the farmer notices.",
  stats=[("2018", "fall armyworm first reported in India"), ("first 30 days", "when whorl damage is easiest to catch"), ("1 week", "the silking window that decides grain set")],
  add=[("The two weeks that decide your cob", [
         ("html", "<p>Maize tassels shed pollen and the silks catch it over only a few days. Each silk leads to one grain. If the plant is short of water, heat-stressed or the silks come late, many grains never form, and you see cobs with gaps and bare tips. Missing silking water costs more than missing water at almost any other stage.</p>")]),
       ("How to scout for fall armyworm", [
         "Walk the field in a W pattern twice a week for the first month.",
         "Look into the whorl for ragged holes in leaves and wet, sawdust-like droppings.",
         "Young larvae have a pale inverted Y on the head; older ones hide deep in the whorl.",
         "Act on the advice of your agriculture office when you find damage on a fair share of plants; early action is cheaper.",
         "Sow neighbouring fields at about the same time so the pest does not move from older to younger crops."])],
  faq=[("Why does my maize cob have an empty tip?", "Usually stress at silking or poor pollination: water shortage, heat, or silks emerging after pollen shed. Steady water around tasselling and silking helps most."),
       ("Is fall armyworm only a maize pest?", "It prefers maize but also attacks sorghum, other cereals and some vegetables.")],
  sources=[("ICAR-National Bureau of Agricultural Insect Resources (fall armyworm in India)", "https://www.nbair.res.in/")]),

"/crops/pulses": dict(
  hook="India is the world's biggest grower of pulses and still imports them every year. A pulse plant can make its own nitrogen fertilizer for free, through root nodules, but in tired or salty soil those nodules often never form, and the farmer pays for urea the plant could have made itself.",
  add=[("Read your roots: the nodule test", [
         "At 4 to 5 weeks, dig (do not pull) three plants with a spade and wash the roots gently.",
         "Count the nodules: a healthy plant has many, mostly on the main root.",
         "Cut a few open. Pink or red inside means they are fixing nitrogen. White, green or brown inside means they are not working.",
         "Few or dead nodules point to no Rhizobium on the seed, waterlogging, salty or very acidic soil, or heavy nitrogen fertilizer at sowing."]),
       ("Why flowers drop in pulses", [
         "Pulses make far more flowers than they can carry; some drop is normal.",
         "Heavy drop follows dry soil, hot winds, cloudy wet weather or pod borer attack.",
         "Too much nitrogen makes leafy plants that set fewer pods.",
         "Light irrigation at flowering, where water is available, and early borer control help most."])],
  faq=[("Do pulses need urea?", "Only a small starter amount, if any. A crop with healthy nodules makes most of its own nitrogen; heavy urea can actually reduce nodulation."),
       ("Why are my nodules white inside?", "They are not fixing nitrogen. Common reasons are wrong or no Rhizobium, waterlogging, drought or salty soil.")],
  sources=[("ICAR-Indian Institute of Pulses Research", "https://iipr.icar.gov.in/")]),

"/crops/cereals": dict(
  hook="A global study found that every 1°C rise in temperature cuts world wheat yield by about 6%. In much of India, a hot spell in March during grain filling, called terminal heat, quietly shrinks the grain just weeks before harvest.",
  stats=[("~6%", "wheat yield lost per 1°C of warming (global estimate)"), ("CRI", "crown root irrigation, about 3 weeks after sowing"), ("March", "the month terminal heat usually hits")],
  add=[("Three moments you cannot miss in wheat", [
         "<strong>Crown root initiation (about 20 to 25 days):</strong> the first irrigation now builds the root system and tillers. Missing it costs the most.",
         "<strong>Flowering:</strong> stress now means fewer grains per ear.",
         "<strong>Grain filling:</strong> hot, dry winds shrivel the grain. Timely sowing is the best protection, because late-sown wheat fills in the hottest weeks."]),
       ("Hidden hunger in cereal fields", [
         "Zinc shortage is common in Indian soils, especially alkaline and sandy ones; it shows as stunted plants with pale stripes or brown spots.",
         "Sulphur shortage looks like nitrogen shortage but starts on young leaves.",
         "Fields that grew wheat after rice or bajra for many years often need a soil test for micronutrients, not just more urea."])],
  faq=[("Why is my wheat grain shrivelled?", "Usually heat or water stress during grain filling, late sowing, rust disease or lodging. Sowing on time is the strongest protection."),
       ("When should wheat get its first irrigation?", "At crown root initiation, about three weeks after sowing, unless your local agriculture office advises otherwise for your area and variety.")],
  sources=[("Asseng et al., Rising temperatures reduce global wheat production, Nature Climate Change (2015)", "https://www.nature.com/articles/nclimate2470"),
           ("ICAR-Indian Institute of Wheat and Barley Research", "https://iiwbr.icar.gov.in/")]),

"/crops/cumin": dict(
  hook="Gujarat and Rajasthan grow almost all of India's cumin, and India grows most of the world's. It is also one of the riskiest crops a farmer can sow: two or three cloudy, humid days at flowering can bring blight that turns a green field brown within a week.",
  add=[("The two diseases that decide your cumin crop", [
         "<strong>Wilt:</strong> plants yellow, droop and dry, often in patches, usually in fields where cumin was grown recently. The fungus lives in the soil for years, so rotation matters.",
         "<strong>Blight:</strong> brown spots on leaves and stems after cloudy or foggy weather, spreading fast. Watch the forecast at flowering and act on your agriculture office's advice before it spreads."]),
       ("Low-cost habits that protect cumin", [
         "Rotate: avoid cumin in the same field more often than once in three years.",
         "Sow on time; late-sown cumin flowers in riskier weather.",
         "Irrigate lightly; cumin hates wet soil and standing water.",
         "Do not sow too thick; crowded plants stay humid and blight spreads faster.",
         "Use clean, treated seed from a healthy crop."])],
  faq=[("Why does my cumin field dry in patches?", "Patchy drying is usually wilt from soil-borne fungus, made worse by heavy irrigation and repeated cumin in the same field."),
       ("How often should cumin be irrigated?", "Lightly and only as needed; heavy or frequent irrigation raises the risk of wilt and blight. Follow your local agriculture office for your soil.")],
  sources=[("Spices Board India, cumin", "https://www.indianspices.com/")]),

"/crops/paddy": dict(
  hook="In parts of India, transplanted paddy turns rusty brown and stops growing a few weeks after transplanting. Farmers call it khaira. It is not a disease at all: it is zinc hunger, and the standing water of a paddy field is part of the cause.",
  add=[("Why paddy soils run short of zinc", [
         ("html", "<p>When a field is flooded, the soil loses oxygen and its chemistry changes. Zinc becomes harder for roots to take up, especially in alkaline, calcareous or high-phosphorus soils. The result is khaira: rusty spots on older leaves, stunted hills and poor tillering two to four weeks after transplanting.</p>")]),
       ("Checks that save a paddy crop", [
         "Count tillers per hill at mid-tillering; few tillers early means fewer panicles later.",
         "Look for rusty brown spots on older leaves after transplanting; get a zinc check if they appear.",
         "Do not keep fields flooded deeper than the stage needs; brief drying in the tillering stage, where advised, helps roots.",
         "Watch for stem borer dead hearts and leaf folder in the vegetative stage.",
         "At flowering, keep water steady; stress now gives chaffy, empty grain."])],
  faq=[("What is khaira disease in paddy?", "It is zinc deficiency, not an infection. It shows as rusty brown leaves and stunted plants a few weeks after transplanting, mostly on alkaline or calcareous soils."),
       ("Why is my paddy grain chaffy?", "Chaffy grain usually follows stress at flowering: heat, cold, drought, pests or disease at that stage.")],
  sources=[("ICAR-National Rice Research Institute", "https://icar-nrri.in/")]),

"/crops/pomegranate": dict(
  hook="In the 2000s, bacterial blight, which farmers call telya, swept through pomegranate orchards in Maharashtra and Karnataka and forced many growers to uproot. The lesson for every grower: in pomegranate, clean orchard habits matter as much as fertilizer.",
  add=[("Why fruit cracks", [
         ("html", "<p>The skin of a growing pomegranate hardens as it matures. If the soil stays dry for a while and then gets heavy water, or heavy rain, the inside swells faster than the skin can stretch, and it cracks. Steady, light watering through fruit growth, mulching, and enough calcium and boron in the plant all lower the risk.</p>")]),
       ("Orchard hygiene against telya", [
         "Collect and destroy fallen infected leaves, fruit and pruned twigs; do not leave them in the orchard.",
         "Disinfect pruning tools between plants.",
         "Avoid taking a bahar in the rainy season in blight-prone areas; choose the bahar your local research station advises.",
         "Plant only healthy, disease-free nursery plants.",
         "Watch for oily, water-soaked spots on leaves and fruit, and act early on expert advice."])],
  faq=[("What is telya in pomegranate?", "Telya is bacterial blight. It shows as oily, dark spots on leaves, stems and fruit, and spreads fast in warm, humid weather."),
       ("Which bahar is best for pomegranate?", "It depends on your area's rainfall and disease pressure. Many growers in blight-prone areas avoid the monsoon bahar; ask your local research station.")],
  sources=[("ICAR-National Research Centre on Pomegranate, Solapur", "https://nrcpomegranate.icar.gov.in/")]),

"/crops/coconut": dict(
  hook="The coconut you harvest today was decided more than three years ago. A coconut flower bunch starts forming inside the palm long before it opens, and the nut then takes about a year to mature. That is why feeding a palm only when yield falls never seems to work.",
  stats=[("~1 a month", "new leaf and flower bunch on a healthy palm"), ("~12 months", "from flower opening to mature nut"), ("3+ years", "from bunch formation to harvest")],
  add=[("Feeding for the long cycle", [
         "Feed every year, split over the monsoon and post-monsoon, not just once.",
         "Apply in a circular basin around the palm, where feeder roots are, not against the trunk.",
         "Potash matters a lot in coconut: low potash shows as yellowing older fronds and small nuts.",
         "Mulch the basin with husks or fronds to hold moisture in summer.",
         "Coconut is long-term: expect improvements in yield over seasons, not weeks."]),
       ("Pests to check every few months", [
         "Rhinoceros beetle: V-shaped cuts in fronds and holes at the crown.",
         "Red palm weevil: oozing brown liquid and holes on the trunk, a wilting crown. Act fast; it kills palms.",
         "Eriophyid mite: brown, cracked, scarred nuts.",
         "Keep the crown clean and remove dead palms and rotting material where beetles breed."])],
  faq=[("How long until coconut yield improves after better care?", "Because a nut takes more than three years from bunch formation to harvest, steady care usually shows over two to three years, though nut drop can reduce sooner."),
       ("Where should fertilizer go for a coconut palm?", "In a basin about 1.5 to 2 metres from the trunk, where feeder roots are, mixed into the soil and followed by water.")],
  sources=[("ICAR-Central Plantation Crops Research Institute, Kasaragod", "https://cpcri.icar.gov.in/")]),

"/crops/groundnut": dict(
  hook="Gujarat grows more groundnut than any other state. Yet many Saurashtra farmers break open pods at harvest and find them empty. The reason is surprising: groundnut pods take calcium straight from the soil around them, not through the roots, so a plant can look healthy above ground while its pods starve.",
  add=[("Why pods stay empty", [
         ("html", "<p>After flowering, the groundnut plant pushes a peg into the soil, and the pod forms at its tip. The developing pod absorbs calcium directly from the soil water around it. If the top few inches of soil are low in calcium, dry, or hard, pods form but do not fill: you get pops (empty pods) and shrivelled kernels. That is why gypsum is applied to the pegging zone in many areas, and why moisture at pod filling matters so much.</p>")]),
       ("Season checklist", [
         "Sow Rhizobium-treated seed for better nodules.",
         "Keep the soil loose at flowering so pegs can enter easily; avoid deep hoeing that damages pegs after pegging starts.",
         "Apply gypsum in the pegging zone where your agriculture office advises.",
         "Avoid water stress at pegging and pod filling.",
         "Pale yellow young leaves on alkaline soil often mean iron shortage; get it checked.",
         "Harvest when most pods show dark veins inside the shell."])],
  faq=[("Why are groundnut pods empty at harvest?", "Usually calcium shortage in the pod zone, water stress at pod filling, or hard soil at pegging. Gypsum and steady moisture help in many fields."),
       ("Why are young groundnut leaves pale yellow?", "On alkaline, calcareous soils this is often iron deficiency. Older leaves turning yellow points more to nitrogen or weak nodules.")],
  sources=[("ICAR-Directorate of Groundnut Research, Junagadh", "https://dgr.icar.gov.in/")]),

"/crops": dict(
  hook="Most crop losses are not caused by one big disaster. They come from small problems noticed late: a dry week at flowering, a hungry tree after harvest, a hidden zinc shortage. Each guide below is built to help you notice early.",
  add=[("How to use these crop guides", [
         "Start with your crop's stage-by-stage section and find where your crop is today.",
         "Check the 'What to check first' list before buying any product.",
         "Read the linked crop-problem pages if you see a specific symptom.",
         "Get a soil and water test once every two to three years; most of our advice depends on it.",
         "Send us a photo on WhatsApp if you are unsure; our team will tell you what to check."])]),

"/crops/fruits": dict(
  hook="An orchard is a ten to forty year investment, and almost every fruit tree decides next year's crop in the months after this year's harvest. Growers who stop caring for the tree once the fruit is sold usually see it in the next season.",
  add=[("Four habits shared by productive orchards", [
         "Feed and prune after harvest, when the tree builds the shoots that will flower next.",
         "Keep basins and drainage right: wet roots and collar rot kill more fruit trees than any pest.",
         "Water lightly and steadily at fruit set and growth; sudden swings cause drop and cracking.",
         "Keep records per tree or per block, so you can see alternate bearing and weak patches."])]),

"/crops/vegetables": dict(
  hook="Vegetables are the fastest money on a farm, and the fastest way to lose it. A short crop leaves no time to recover: one missed week of pest control or water in a 90-day crop can decide the season.",
  add=[("What separates good vegetable growers", [
         "Healthy nursery seedlings raised under insect-proof net.",
         "Weekly field walks, turning leaves to look for pests early.",
         "Small, regular feeding instead of one big dose.",
         "Steady drip or light irrigation, especially at flowering and fruiting.",
         "Rotation between vegetable families so soil diseases do not build up."])]),

"/crop-problems": dict(
  hook="When a crop looks sick, the first instinct is to spray. But many problems farmers bring us, such as fruit drop, small tubers, dieback and poor germination, start in the soil, the roots or the weather, where no spray reaches. Finding the real cause first saves money.",
  add=[("Before you spray, check these five things", [
         "Is the soil too dry, too wet or hard? Dig a hand-deep hole and look.",
         "Are the roots white and firm, or brown and soft?",
         "Are insects present? Turn leaves and shake flowers over a white cloth.",
         "What was the weather in the last week: heat, cold, fog, heavy rain?",
         "Is it the whole field or patches? Patches point to soil, drainage or disease spots."])]),
})

# ---------------- Batch 3: trust and buying pages
VAJ = ("Vajiram & Ravi, Biostimulants under central scrutiny for plant growth claims (July 2025)", "https://vajiramias.com/article/biostimulants-under-central-scrutiny-for-plant-growth-claims/68806dda4f1b743ecd684797")
DEEP.update({
"/quality": dict(
  hook="For years, nearly 30,000 biostimulant products were sold in India without proper checks. After the rules were tightened, only about 650 were still on the market by July 2025. If a product cannot tell you its Schedule VI grade, it may be one of the ones that should not be sold.",
  stats=[("~30,000", "biostimulant products once sold without checks"), ("~650", "still in the market by July 2025"), ("2021", "the year biostimulants came under the Fertiliser Control Order")],
  add=[("Five checks before you buy any biostimulant", [
         "Ask for the Schedule VI grade name, exactly as it is written in the Fertiliser Control Order.",
         "Check the label for the manufacturer's name and address, batch number, and manufacturing and expiry dates.",
         "Ask for proof of the approval or certificate behind the product.",
         "Be careful with labels that promise a fixed yield increase or say the product 'cures' disease.",
         "Buy from a seller who will still answer your call after the sale."]),
       ("What happens to every batch at our factory", [
         "Raw materials are checked when they arrive, before they go into production.",
         "Each batch is made to the grade's specification and given its own batch number.",
         "Samples from every batch are checked in-house before filling.",
         "Bulk buyers can ask for third-party testing of their lot."])],
  faq=[("How do I know a biostimulant is legal in India?", "It must match a grade listed in Schedule VI of the Fertiliser Control Order, and the label must show the grade, manufacturer, batch number and dates. Ask the seller for the approval behind it."),
       ("Can I get a test report for my batch?", "Bulk buyers can ask for third-party testing of their lot. Farmers can ask us about the batch number printed on their pack.")],
  sources=[VAJ]),

"/factory-and-rd": dict(
  hook="When you buy a biostimulant, ask one simple question: who actually made it? Many products are made by one company and sold under another name. Every Immunity product is made in our own factory in Shihor, Bhavnagar, by the same team that visits farms.",
  stats=[("100 KL", "liquid production capacity per month"), ("2,500 t", "solid and granule capacity per month"), ("since 2006", "working with farmers")],
  add=[("From field problem to finished product", [
         "<strong>The field:</strong> a problem farmers keep bringing us, such as sugarcane gaps, apple tree losses or small potatoes.",
         "<strong>The formula:</strong> our team works out which approved grades and nutrients address it.",
         "<strong>Field trials:</strong> the formula is tried on growers' farms across seasons before it is sold.",
         "<strong>Production:</strong> made in batches at our Shihor plant, with gentle extraction that avoids harsh chemicals, very high pH and heat.",
         "<strong>Checks and dispatch:</strong> every batch is checked, packed with its batch number and dispatched across India and abroad."]),
       ("Why gentle extraction matters", [
         ("html", "<p>Seaweed, humic and amino acid extracts carry natural compounds that can break down under very strong alkali, acid or high heat. Harsh processing is faster and cheaper, but it can leave a dark liquid with less of what the plant actually responds to. We extract without harsh chemicals, very high pH or heat, which takes longer but keeps more of the raw material's value.</p>")])],
  faq=[("Where is your factory?", "Plot No. 321, GIDC 2, Ghanghali Road, Shihor, Bhavnagar, Gujarat 364240."),
       ("Can bulk buyers visit the factory?", "Bulk, OEM and dealer partners can ask to visit; contact us to arrange a time.")]),

"/our-story": dict(
  hook="Most fertilizer companies start with a product and look for farmers to sell it to. We started the other way round, in 2006, in farmers' fields around Bhavnagar, with problems no product on the shelf was solving.",
  add=[("What nearly 20 years on farms taught us", [
         "<strong>The soil is usually the real problem.</strong> Most yield falls we see trace back to tired soil, salty water or weak roots, not a missing spray.",
         "<strong>Farmers trust what they see.</strong> That is why we work through field visits, demonstrations and other farmers' own words.",
         "<strong>Honesty sells longer than promises.</strong> We never promise a yield; we share what growers report and what to check first.",
         "<strong>One crop, one formula.</strong> A mango tree and a sugarcane field do not need the same thing, so the Immunity range is built crop by crop.",
         "<strong>Answer the phone after the sale.</strong> Our team stays on WhatsApp and phone through the season."]),
       ("Where we are going", [
         ("html", "<p>Today the Immunity range covers 20 crops, with 36 biostimulant grades and 11 biofertilizer types under Gujarat NOCs, made at our own factory in Shihor. The next step is the same as the first: more time in farmers' fields, more crop guides in Hindi and Gujarati, and more growers telling their own stories.</p>")])]),

"/where-to-buy": dict(
  hook="Fake and unapproved farm inputs are a real problem in rural India, and the farmer pays twice: once for the bottle, and again in the lost crop. Buying Immunity from a known dealer or directly from us is the simplest protection.",
  add=[("How ordering works", [
         "<strong>Step 1:</strong> send your village, district, crop and the problem on WhatsApp, or call.",
         "<strong>Step 2:</strong> our team suggests the right product and pack size for your crop and area.",
         "<strong>Step 3:</strong> we connect you to the nearest dealer, or supply direct by courier or transport where there is no dealer.",
         "<strong>Step 4:</strong> after delivery, our team stays available on WhatsApp to answer questions through the season."]),
       ("How to check that your pack is genuine", [
         "Look for Gujarat Bio Organics Pvt. Ltd. and our Shihor, Bhavnagar factory address on the label.",
         "Check the batch number and the manufacturing and expiry dates.",
         "Check that the seal is intact.",
         "If anything looks wrong, send us a photo of the label on WhatsApp before using it."])],
  faq=[("Do you deliver to villages?", "Yes. Where there is no dealer near you, we deliver across India by courier or transport."),
       ("Can I become the dealer for my area?", "Yes. See the dealer page or send us an enquiry with your shop and district.")],
  sources=[("Krishi Jagran, strict action on uncertified biostimulants and spurious inputs (2025)", "https://krishijagran.com/news/strict-action-initiated-on-uncertified-bio-stimulants-spurious-fertilizers-seeds-and-pesticides-shivraj-singh-chouhan")]),

"/bulk-buyers": dict(
  hook="For an FPO, plantation or sugar factory, the real cost of a farm input is not the price per litre. It is the cost of a product that does not work across hundreds of acres, or arrives late in the season. Buying direct from the maker removes most of that risk.",
  add=[("How a bulk programme works", [
         "<strong>Share your crop, acreage and problem:</strong> what you grow, where, and what is holding yields back.",
         "<strong>We propose a programme:</strong> which products, at which crop stages, and in which pack sizes.",
         "<strong>Trial first if you wish:</strong> many buyers start with a block or a group of growers before scaling up.",
         "<strong>Supply and support:</strong> factory dispatch, crop leaflets for your growers, and field visits where needed."]),
       ("What to prepare for a quick quote", [
         "Crop and approximate acreage or number of growers.",
         "District and state for dispatch.",
         "Preferred pack sizes.",
         "When in the season you need the material.",
         "Any testing or documentation your organisation needs."])],
  faq=[("Do you supply FPOs and sugar factories?", "Yes. We supply farmer producer organisations, cooperatives, sugar factories for their growers, plantations and institutional buyers."),
       ("Can we get our own crop programme?", "Yes. Tell us your crop, area and the problem; we suggest products, stages and pack sizes, and support your field team.")]),

"/oem-private-label": dict(
  hook="Building a biostimulant brand in India is now harder than it looks: since the rules were tightened, products must match an approved Schedule VI grade, and most of the products once on the market have gone. A manufacturer with approved grades is the fastest legal route to your own label.",
  add=[("From enquiry to your branded product", [
         "<strong>1. Choose grades:</strong> pick from our 36 Schedule VI biostimulant grades and 11 biofertilizer types, in liquid, powder or granule.",
         "<strong>2. Specification and samples:</strong> we share specifications and samples for your evaluation.",
         "<strong>3. Packaging and label:</strong> your brand, our manufacturing details as required by the rules, packs from 250 mL bottles to 1000 L IBC tanks.",
         "<strong>4. Production and checks:</strong> batch production with in-house checks and batch numbers.",
         "<strong>5. Dispatch:</strong> across India, or export by sea from Indian ports."]),
       ("Questions to ask any OEM manufacturer", [
         "Which Schedule VI grades are you approved for, and can I see the certificates?",
         "Do you make the product yourselves, or buy it in?",
         "How do you keep batches consistent?",
         "What happens if a batch has a problem?",
         "Can you support my sales team with crop information?"])],
  faq=[("Can you make products under our brand?", "Yes. We formulate, manufacture, fill and label under your brand, from approved grades."),
       ("Do you export private-label products?", "Yes. We export by sea from Indian ports; full terms are on our business site.")],
  sources=[VAJ]),

"/dealers": dict(
  hook="A dealer's reputation in the village is only as good as the last product he sold. A product that does not work, or a supplier who disappears after the sale, costs a dealer customers for years. That is why we support dealers in the field, not just at billing.",
  add=[("How to become an Immunity dealer", [
         "<strong>1.</strong> Send an enquiry with your shop name, district and the crops grown around you.",
         "<strong>2.</strong> Our team calls you to discuss the range, pack sizes, prices and margins.",
         "<strong>3.</strong> Start with the products for your area's main crops.",
         "<strong>4.</strong> We support you with posters, leaflets, farmer meetings and demonstration plots."])],
  faq=[("Do I need a licence to sell biostimulants?", "Fertilizer and biostimulant sellers usually need the dealer authorisation required by their state. Check with your district agriculture office; we can guide you on documents."),
       ("Is there a minimum order for dealers?", "Terms are shared when you enquire, based on your area and the products you choose.")]),

"/farmer-stories": dict(
  hook="Farmers trust other farmers more than any advertisement, and they are right to. That is why every story here is told in the grower's own words, with their name and place, and why we never turn their results into a promise.",
  add=[("How to read these stories", [
         "Each story is one grower's experience on their own farm, in their own season.",
         "Soil, water, weather, variety and care all change results; your result can be different.",
         "Look at what the grower changed, not just the result: often it is the timing, the water or the soil care that made the difference.",
         "If a story sounds like your problem, send us your crop photos and we will tell you what to check first."]),
       ("Share your own story", [
         "Send a short video or photos on WhatsApp: your crop before, during and after the season.",
         "Tell us your crop, village and what you changed.",
         "With your permission, we share it here and on our other pages, with your name and place."])])
})

# ---------------- Batch 4: biofertiliser product pages
NUE = ("GST Times / PIB, Nutrient use efficiency in India remains low (Rajya Sabha reply, March 2026)", "https://www.gstimes.in/nutrient-use-efficiency-in-india-remains-low-government-data")
NUE_STATS = [("30-45%", "of applied nitrogen used by crops"), ("15-25%", "of applied phosphorus used"), ("50-60%", "of applied potash used")]
BIO_RULES = ("Handling rules: biofertilizers are alive", [
    "Store in a cool, shaded place; never leave packs in the sun or a hot vehicle.",
    "Use before the expiry date on the pack; old packs carry fewer live microbes.",
    "Do not mix directly with chemical fungicides, bactericides or strong fertilizer solutions; keep a gap of a few days, or ask us.",
    "Apply to moist soil, seed or roots, ideally in the evening; dry, hot soil kills microbes fast.",
    "Add organic matter such as compost or FYM; microbes need food to multiply.",
    "Follow the dose and method on the label."])
BIO_FAQ = ("Can I mix a biofertilizer with chemical fertilizers?", "Do not mix them in the same tank or solution, and keep chemical fungicides away from treated seed. They can be used in the same season; apply them separately, as the label advises.")
def _bio(hook, how, faq, stats=None):
    return dict(hook=hook, stats=stats, add=[("How it works", [("html", how)]), BIO_RULES], faq=[faq, BIO_FAQ], sources=[NUE])
DEEP.update({
"/products/immunity-psb": _bio(
  "Government figures show that crops use only about 15 to 25% of the phosphorus farmers apply. Most of the rest gets locked in the soil, bound to calcium, iron or aluminium, where roots cannot reach it. That locked phosphorus is already paid for.",
  "<p>Phosphate solubilising bacteria (PSB) live around the roots and release organic acids that dissolve some of this locked phosphorus, turning it back into a form the roots can take up. Phosphorus drives root growth, flowering and seed formation, so freeing more of it matters most in the early weeks of a crop. PSB works best alongside your normal phosphorus fertilizer, not as a full replacement.</p>",
  ("Can PSB replace DAP?", "No. PSB helps the crop use more of the phosphorus already in the soil and from fertilizer. It works best with balanced fertilizer, guided by a soil test."), NUE_STATS),
"/products/immunity-psf": _bio(
  "Most farmers have heard of phosphate solubilising bacteria. Fewer know that some soil fungi do the same job, and in acidic or dry conditions they can keep working where bacteria slow down. Phosphorus locked in the soil is already paid for; these fungi help unlock it.",
  "<p>Phosphate solubilising fungi (PSF), such as certain Aspergillus and Penicillium species, release organic acids that dissolve phosphorus bound to calcium, iron and aluminium. Their fine threads spread through the soil, reaching phosphorus around the root zone. Using PSF with compost and balanced fertilizer helps the crop make better use of the phosphorus it already has.</p>",
  ("What is the difference between PSB and PSF?", "Both free locked phosphorus. PSB are bacteria; PSF are fungi. Fungi spread through soil with fine threads and tolerate some conditions differently, so both are used depending on soil and crop."), NUE_STATS),
"/products/immunity-kmb": _bio(
  "Indian soils often contain plenty of potash, but much of it is locked inside soil minerals, out of reach of roots. Meanwhile, the potash farmers buy is almost entirely imported. Freeing even part of the potash already in the soil is money saved.",
  "<p>Potash mobilising bacteria (KMB) release organic acids and other compounds that slowly free potassium from soil minerals such as mica and feldspar. Potash strengthens stems, helps the plant handle drought and disease, and is essential for filling fruit, tubers and grain. KMB supports the crop's potash supply; it works best with a balanced fertilizer programme.</p>",
  ("Does KMB replace MOP (potash fertilizer)?", "No. KMB helps the crop use more of the potash in the soil. On soils that are low in potash, fertilizer is still needed; a soil test tells you how much.")),
"/products/immunity-zsb": _bio(
  "Zinc shortage is one of the most common hidden hungers in Indian fields, behind khaira in paddy, stunted wheat and small leaves in fruit trees. Often the zinc is in the soil, but locked in forms roots cannot use, especially in alkaline soils.",
  "<p>Zinc solubilising bacteria (ZSB) produce organic acids that dissolve zinc compounds in the soil, making zinc available around the roots. Zinc is needed for plant hormones, leaf growth and grain filling. ZSB helps crops make better use of soil zinc and applied zinc fertilizer, which matters most on alkaline, calcareous and intensively cropped soils.</p>",
  ("Which crops benefit most from ZSB?", "Crops that suffer most from zinc shortage, such as paddy, wheat and maize, and fruit trees on alkaline soils.")),
"/products/immunity-azotobacter": _bio(
  "Government figures show crops use only about 30 to 45% of the nitrogen farmers apply; the rest is lost to air and water. Azotobacter is a free-living soil bacterium that does something urea cannot: it takes nitrogen from the air and feeds it to the crop.",
  "<p>Azotobacter lives freely in the soil around the roots of non-legume crops. It fixes nitrogen from the air and also produces growth-promoting substances that help roots. It does not form nodules, so it suits cereals, vegetables, cotton, sugarcane and most non-legume crops. It works best in soil with good organic matter and is a supplement to, not a replacement for, balanced fertilizer.</p>",
  ("Can Azotobacter replace urea?", "No. It adds some nitrogen and supports root growth, which can help reduce dependence on urea over time, but balanced fertilizer is still needed."), NUE_STATS),
"/products/immunity-azospirillum": _bio(
  "Paddy, maize, wheat, millets and sugarcane are grasses, and grasses have a special partner: Azospirillum, a bacterium that lives on and inside their roots and fixes nitrogen from the air. Government figures show crops use only 30 to 45% of applied nitrogen; this partner helps close the gap.",
  "<p>Azospirillum colonises the root surface and the inside of roots of cereals and grasses. Besides fixing nitrogen, it produces plant hormones that increase root hairs and branching, so the crop explores more soil for water and nutrients. It is used for seed, seedling root dip or soil application, as the label advises.</p>",
  ("Which crops is Azospirillum for?", "Cereals and grasses: paddy, maize, wheat, millets and sugarcane."), NUE_STATS),
"/products/immunity-rhizobium": _bio(
  "A pulse or groundnut crop can make most of its own nitrogen, free, through pink nodules on its roots. But nodules form only when the right Rhizobium bacteria are present. In tired soils, or fields new to a legume, they often are not.",
  "<p>Rhizobium bacteria enter the roots of legumes and form nodules, where they turn nitrogen from the air into a form the plant uses. Each legume has its own matching Rhizobium group, so seed is treated with the right strain just before sowing. Dig a plant at 4 to 5 weeks: nodules that are pink inside are working.</p>",
  ("How do I know Rhizobium is working?", "Dig (do not pull) a plant at 4 to 5 weeks and cut a nodule open. Pink or red inside means it is fixing nitrogen; white or green means it is not.")),
"/products/immunity-acetobacter": _bio(
  "Sugarcane is one of the hungriest crops for nitrogen, and one of the biggest users of urea. Yet researchers in Brazil found bacteria living inside the cane plant itself that fix nitrogen from the air. Acetobacter is one of them.",
  "<p>Acetobacter (Gluconacetobacter diazotrophicus) lives inside the stems, roots and leaves of sugarcane, tolerates the high sugar content there, and fixes nitrogen from the air. It also produces growth-promoting substances. It is applied to setts or the soil at planting, as the label advises, and supports, but does not replace, a balanced fertilizer programme.</p>",
  ("Why is Acetobacter used in sugarcane?", "Because it can live inside the cane plant, where sugar is high, and fix nitrogen there. It supports the crop's nitrogen supply alongside fertilizer.")),
"/products/immunity-mycorrhiza": _bio(
  "Most crop plants on earth live in partnership with a soil fungus. Its threads reach far beyond the roots, like an extra root system, bringing back water and phosphorus. Heavy tillage, long fallows and chemical-heavy farming can leave fields with few of these partners.",
  "<p>Mycorrhizal fungi colonise the roots and send fine threads (hyphae) out into the soil, reaching water and nutrients, especially phosphorus and zinc, that roots alone cannot. In return the plant feeds the fungus with sugars. Mycorrhiza is most useful at planting or transplanting, so the partnership starts early, and in orchards, nurseries and dry areas.</p>",
  ("When should mycorrhiza be applied?", "As early as possible: at sowing, in the nursery, or at transplanting, close to the roots, so the fungus colonises young roots.")),
"/products/immunity-npk-consortia": _bio(
  "Government figures show crops use only 30 to 45% of applied nitrogen, 15 to 25% of phosphorus and 50 to 60% of potash. The rest is lost or locked away. A consortium puts nitrogen-fixing, phosphate-solubilising and potash-mobilising microbes to work together in one pack.",
  "<p>An NPK consortium combines microbes that fix nitrogen from the air, free locked phosphorus, and mobilise potash from soil minerals. Together they improve the supply of all three major nutrients around the roots. The liquid form is easy to apply through drip, soil drench or seed treatment, as the label advises.</p>",
  ("Is a consortium better than single biofertilizers?", "It is more convenient, covering N, P and K microbes in one pack. Single products are used when one nutrient is the main problem, for example Rhizobium for legumes."), NUE_STATS),
"/products/immunity-consortia": _bio(
  "A spoonful of healthy soil holds billions of microbes. In tired, chemical-heavy soils, the useful ones become scarce, and the crop loses partners that help feed it. A carrier-based consortium is a simple way to put several of them back at once.",
  "<p>This carrier-based mix combines beneficial microbes that support nitrogen, phosphorus and potash supply around the roots. The carrier (a fine powder base) protects the microbes and makes mixing with compost, FYM or seed easy. Mixing it with well-decomposed compost before application gives the microbes food and a home.</p>",
  ("How do I use a carrier-based consortium?", "It is usually mixed with compost or FYM and applied to moist soil, or used for seed treatment. Follow the label for the method and dose.")),
})

# ---------------- Batch 5: Immunity product pages, built mostly from crop-guide content already written and translated
def _esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
_g = {}
exec(open(__file__.replace("content_deepen.py", "content_crops.py"), encoding="utf-8").read(), _g)
exec(open(__file__.replace("content_deepen.py", "content_crops2.py"), encoding="utf-8").read(), _g)
exec(open(__file__.replace("content_deepen.py", "content_products.py"), encoding="utf-8").read(), _g)
_CBY = {c["slug"]: c for c in _g["CROPS"]}
BEST = ("Getting the best results", [
    "Start with a soil and water test, so you know what the crop is really short of.",
    "Use it at the crop stages shown on the label or in the schedule we send you, not only when a problem appears.",
    "Keep water steady at flowering and fruit or grain filling; no product works well on a thirsty crop.",
    "Do not mix with other products in the same tank unless the label or our team says it is safe.",
    "Keep a simple record: date, stage, weather and what you saw. It helps you and us plan the next season."])
ASK = ("Send us a photo", [
    "Take a clear photo of the whole plant, the problem close up, and the roots if you can dig one out.",
    "Send it on WhatsApp with your crop, its age, your village and district.",
    "Our team replies with what to check first and how the product fits your field."])
HOOK_NEW = {
 "apple": "An apple tree lost to root rot is not a one-season loss. A replacement tree needs several years before it bears a full crop, so every tree saved in the orchard is years of income saved.",
 "banana": "A banana plant gives one bunch and is then cut. Every plant lost to wilt, or weakened before shooting, is a whole bunch gone, with no second chance that season. In banana, the first months decide the bunch.",
 "cotton": "Cotton sheds a large share of its squares, flowers and young bolls, and in a stressed crop the losses climb. Every shed square is a boll that will never be picked. Most of that shedding follows stress the grower can see coming: dry spells, heat, cloudy weather and pests.",
 "onion": "An onion bulb is built from its leaves: roughly each green leaf becomes a ring of the bulb. A plant that has not made enough healthy leaves when bulbing starts will give a small onion, whatever you do later.",
 "tea": "Every plucking round takes nutrients out of a tea garden, week after week, year after year. Gardens that are plucked hard but fed lightly slowly wear out, and tired bushes give a slow, thin flush.",
}
_HOOK_FROM = {"sugarcane": "/crop-problems/sugarcane-poor-germination", "potato": "/crop-problems/potato-small-tubers", "mango": "/crop-problems/mango-fruit-drop",
              "citrus": "/crop-problems/citrus-dieback", "groundnut": "/crops/groundnut"}
for _p in _g["PRODUCTS"]:
    _c = _CBY.get(_p["crop"])
    if not _c: continue
    _hk = HOOK_NEW.get(_c["slug"]) or DEEP.get(_HOOK_FROM.get(_c["slug"], f"/crops/{_c['slug']}"), {}).get("hook")
    _st = '<ol class="stages">' + "".join(f'<li><h3>{_esc(n)}</h3><div class="when">{_esc(w)}</div><p>{_esc(t)}</p></li>' for n, w, t in _c["stages"]) + "</ol>"
    _cd = DEEP.get(f"/crops/{_c['slug']}", {})
    # Nov 2026 (scaled-content review): product pages keep only text that is unique to them, plus one link to the crop guide.
    # Stage lists, checks, FAQs and checklists already live on the crop pages, so repeating them here made 25 near-identical pages.
    DEEP[f"/products/{_p['slug']}"] = dict(hook=HOOK_NEW.get(_c["slug"]),
        add=[("Where it fits in the season", [("html", f'<p><a href="/crops/{_c["slug"]}">Read the full {_esc(_c["name"].lower())} guide</a></p>')])])

GEN = {
 "immunity-gold": "Most crops, whatever they are, hit the same few stress points: establishment, the switch to flowering, fruit or grain filling, and spells of heat, cold or dry weather. A general formula is built for these moments, for growers who do not have a crop-specific one.",
 "immunity-eleven": "Not every field needs a crop-special formula. For many crops and mixed farms, one well-chosen formula used at the right stages is simpler and cheaper. Ask us which crops and stages it suits on your farm.",
 "immunity-spices-mix": "Spice crops such as cumin, coriander, fennel and fenugreek are short, delicate and easily set back by stress at flowering. Immunity Spices Mix is made for all spice crops and for medicinal plants.",
 "immunity-finisher": "The last weeks of a crop decide how well grain, fruit or tubers fill, and how they look and store. Yet this is when many growers stop paying attention. Immunity Finisher goes in with the second-last and the last irrigation, by drip, drench or flood irrigation.",
 "immunity-granules": "Soil Health Card tests of about 1.3 crore samples found almost half of India's farm soils low in organic carbon. Soil-applied granules work where most problems start: in the soil, around the roots.",
}
for _s, _h in GEN.items():
    DEEP[f"/products/{_s}"] = dict(hook=_h, sources=[CSE] if _s == "immunity-granules" else None)

# Dec 2026 ranking push (Gafar's yes, Dec 19): /crops/mango sits at 11-16 for "mango farming"; /hi/crops/cotton at 8 for "kapas ki kheti".
# Mango facts reuse the mango pillar guide (content_mango.py). Cotton pest facts from ICAR's pink bollworm strategy (2019).
DEEP["/crops/mango"] = dict(
  add=[("Starting a mango farm", [
         "Mango grows best in deep, well-drained soil with a pH of about 5.5 to 7.5, and it needs a cool, dry spell in winter to flower. Test the soil before you plant.",
         "Plant grafted trees of a variety that sells in your market, from a nursery you trust. Kesar suits Gujarat, Alphonso the Konkan, and Dasheri, Langra and Chausa the north.",
         "In most of India the best planting time is the start of the monsoon, July to August, so young plants settle in without heat stress.",
         "Traditional orchards use wide spacing. High density orchards plant closer, about 160 Kesar trees per acre at 5 x 5 m, and need pruning every year.",
         "Grafted trees usually begin to bear in about three to five years. Full cropping takes longer, and depends on variety, spacing and care.",
         ("html", '<p>Everything from planting to harvest is in our <a href="/guides/mango-farming-in-india">complete mango farming guide</a>, and the <a href="/guides/high-density-kesar-mango">high density Kesar guide</a> covers close planting.</p>')])],
  faq=[("How do I start mango farming?", "Test the soil, choose grafted plants of a variety that sells in your market, and plant at the start of the monsoon. Water young trees little and often for the first two to three years, and train them to a strong frame before they carry fruit."),
       ("How many years does a mango tree take to give fruit?", "Grafted mango trees usually begin to bear in about three to five years. Full cropping takes longer and depends on variety, spacing and care.")])
DEEP["/crops/cotton"] = dict(hook=HOOK_NEW["cotton"],
  add=[("Cotton farming through the season", [
         "Before sowing: test the soil and choose a hybrid or variety recommended for your district. Sowing at the same time as your neighbours, with an early-maturing hybrid, helps the crop escape pink bollworm.",
         "Early growth: strong roots in the first month carry the crop later. Avoid waterlogging, and walk the field every week to look for sucking pests such as whitefly, jassids and thrips under the leaves.",
         "Squaring and flowering: this is when the crop sheds most. Keep water steady, avoid a long dry gap followed by flooding, and do not let the crop go hungry.",
         "Boll development: bolls fill and open. Steady moisture and potash matter most. Pick clean and on time."]),
       ("Watching for pink bollworm", [
         "From about 45 days after sowing, use pheromone traps to watch moth numbers. ICAR advises 5 traps per hectare, and action when the traps catch 8 moths each for 3 days in a row.",
         "Look for rosette flowers, flowers that stay twisted shut, and remove and destroy them. Action is advised when about 10% of flowers are damaged.",
         "From boll stage, pick 20 green bolls at random across the field and open them. If 2 or more have larvae or exit holes, it is time to act, with advice from your KVK or agriculture department.",
         "End the crop on time. ICAR advises not to extend cotton beyond January in central and south India (October in the north), and to clear old stalks and half-open bolls from the field."]),
       ASK],
  faq=[("How do I start cotton farming?", "Test the soil, choose a hybrid or variety recommended for your district, sow on time along with your neighbours, and plan water for the flowering months, when the crop sheds most. Ask your KVK which hybrids suit your area."),
       ("How do I control pink bollworm in cotton?", "Sow on time with an early-maturing hybrid, watch moths with pheromone traps from about 45 days, remove rosette flowers, check green bolls, and end the crop on time so the pest has nothing left to feed on. Follow your state agriculture department on any spray.")],
  sources=[("ICAR: Pink bollworm management strategies (2019)", "https://icar.org.in/sites/default/files/Circulars/PBW-Management-strategies-2019.pdf")])

# Small top-ups for pages just under the bar, reusing text already written and translated
for _path, _hk in {"/crops/citrus": DEEP["/crop-problems/citrus-dieback"]["hook"], "/crops/onion": HOOK_NEW["onion"],
                   "/crops/cotton": HOOK_NEW["cotton"], "/crop-problems/apple-root-rot": HOOK_NEW["apple"]}.items():
    DEEP.setdefault(_path, dict(hook=_hk, add=[ASK]))

# November 2026 season guides (DAP shortage, potato blight, mango flowering, high density Kesar) and potato tuber size top-up
DEEP.update({
"/guides/dap-shortage-what-to-use-instead": dict(
  hook="India imports most of what goes into a bag of DAP. When ships are late, the queue starts at your dealer before sunrise. But your wheat does not need DAP. It needs 23 kg of phosphorus at sowing, and other bags can give it.",
  stats=[("23 kg", "phosphorus (P2O5) in one 50 kg DAP bag"), ("3 bags", "of SSP give the same phosphorus"), ("₹1,350", "printed price of a DAP bag; do not pay more")],
  sources=[("The Tribune: PAU urges growers to use DAP alternatives", "https://www.tribuneindia.com/news/punjab/pau-urges-growers-to-use-dap-alternatives/amp"),
           ("The Tribune: Use TSP, SSP, NPK as an alternative to DAP", "https://tribuneindia.com/news/use-tsp-ssp-npk-as-an-alternative-to-dap-official"),
           ("Fertilizer Daily: India DAP shortage, rabi 2026 (October 2026)", "https://www.fertilizerdaily.com/20261022-india-dap-shortage-haryana-ipl-suspension/")]),
"/guides/potato-early-blight-vs-late-blight": dict(
  hook="Late blight is the disease that caused the Irish famine. It still moves the same way: a few foggy nights, and a green field turns black within a week. By the time you see it everywhere, it is too late to save those leaves.",
  stats=[("7-10 days", "for late blight to collapse an unprotected field in foggy weather"), ("Dec-Jan", "the high-risk window in Gujarat's potato belt")],
  sources=[("ICAR-Central Potato Research Institute", "https://cpri.icar.gov.in/"),
           ("NIPHM: Integrated pest management packages", "https://niphm.gov.in/")]),
"/guides/mango-flowering-care": dict(
  hook="One glass of water too many in December can cost you a whole season of mangoes. A Kesar tree that gets water and nitrogen in winter often grows new leaves instead of flowers, and that choice cannot be undone until next year.",
  stats=[("Nov-Feb", "the window that decides this year's crop"), ("0", "sprays at full bloom; bees and flies need the flowers")],
  sources=[("NIPHM: IPM package for mango", "https://niphm.gov.in/IPMPackages/Mango.pdf"),
           ("Junagadh Agricultural University: horticulture recommendations (February 2026)", "https://www.jau.in/storage/document/dynamic_document//recommendationshorticulture_20260204_1136.pdf")]),
"/guides/high-density-kesar-mango": dict(
  hook="Planting twice the trees does not give twice the mangoes. Without yearly pruning, close-planted Kesar crowds itself out, and researchers in Gujarat have seen exactly that happen.",
  stats=[("160", "Kesar trees per acre at 5 x 5 m"), ("First half of July", "best pruning window in an NAU study")],
  sources=[("Navsari Agricultural University: experiment on close spacing in mango (2025-2030)", "https://aems.nau.in/Main/view_experiment/2192"),
           ("Solanki and Shah, NAU: time and intensity of pruning in high density Kesar", "https://krishi.icar.gov.in/ohs-2.3.1/index.php/record/view/228496")]),
})
DEEP["/crop-problems/potato-small-tubers"]["add"].insert(1, ("How to increase potato tuber size naturally", [
  "Plant healthy, certified seed of a suitable size, so every plant starts strong.",
  "Earth up on time, so stolons stay in loose, dark soil and tubers have room to swell.",
  "Keep soil moisture steady through bulking: light, regular irrigation, never long dry gaps.",
  "Give enough potash at planting; potato uses it to fill tubers.",
  "Stop heavy nitrogen after tuber initiation, so the plant fills tubers instead of growing leaves.",
  "Protect the leaves from blight in foggy weather; see <a href=\"/guides/potato-early-blight-vs-late-blight\">early vs late blight</a>.",
  "Build the soil with compost and keep roots healthy; a bigger root system feeds bigger tubers."]))
DEEP["/crop-problems/potato-small-tubers"]["faq"].append(("How can I increase potato tuber size naturally?", "Use healthy seed, earth up on time, keep soil moisture steady during bulking, give enough potash, avoid late nitrogen and protect leaves from blight. Compost and healthy roots help the plant fill its tubers."))

# November 2026, batch 2: sugarcane ratoon and tillers, salty borewell water; keyword sections on existing guides (#44-50)
DEEP.update({
"/guides/sugarcane-ratoon-management": dict(
  hook="A ratoon is the cheapest sugarcane you will ever grow: no setts, no planting. But the stubble does not care about your savings. Leave it high, burn the trash and wait a month to irrigate, and the cheap crop becomes the poor one.",
  stats=[("45 days", "the window after harvest that sets the ratoon"), ("0", "fires: trash belongs between the rows")],
  sources=[("TNAU Agritech: sugarcane ratoon management", "https://agritech.tnau.ac.in/expert_system/sugar/ratoon.html"),
           ("ICAR-Sugarcane Breeding Institute", "https://sugarcane.icar.gov.in/")]),
"/guides/how-to-increase-sugarcane-tillers": dict(
  hook="A sugarcane clump can push out far more tillers than will ever reach the mill. Many die quietly in the shade. The yield is decided not by how many tillers you see in month three, but by how many strong ones are still standing at harvest.",
  stats=[("3-4 months", "when tillering peaks"), ("1", "earthing up, after tillering, not before")],
  sources=[("TNAU Agritech: sugarcane expert system", "https://agritech.tnau.ac.in/expert_system/sugar/"),
           ("ICAR-Indian Institute of Sugarcane Research", "https://iisr.icar.gov.in/")]),
"/guides/salty-borewell-water-for-crops": dict(
  hook="Your field can be wet and your crop still thirsty. When borewell water is salty, the salt holds the water back from the roots, and every irrigation leaves a little more salt behind.",
  stats=[("0.7 dS/m", "below this, water is safe for most crops"), ("3 dS/m", "above this, severe restriction")],
  sources=[("FAO: Water quality for agriculture (Irrigation and Drainage Paper 29)", "https://www.fao.org/4/t0234e/t0234e00.htm"),
           ("ICAR-Central Soil Salinity Research Institute", "https://cssri.res.in/")]),
})

_T = lambda rows, head: ('<div class="tablewrap"><table class="packs"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
                         + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
def _addsec(path, sec, faq):
    d = DEEP.setdefault(path, {})
    d.setdefault("add", []).append(sec)
    d.setdefault("faq", []).extend(faq)

_addsec("/guides/compost-and-humic-acid", ("How to increase organic carbon in soil", [
    "Return crop residues to the field instead of burning them; chop and mix, or mulch.",
    "Add compost or well-rotted farmyard manure every season, even in small amounts.",
    "Grow a green manure crop such as dhaincha or sunhemp and turn it in before flowering.",
    "Include a legume in the rotation, and keep the soil covered between crops where you can.",
    "Till less. Every deep ploughing burns off some of the organic matter.",
    "Test again after two or three seasons. Organic carbon rises slowly; a small rise is real progress."]),
  [("How can I increase organic carbon in my soil?", "Return crop residues, add compost or farmyard manure every season, grow green manure, rotate with legumes, keep the soil covered and till less. It rises slowly, over seasons.")])
_addsec("/guides/how-to-take-a-soil-sample", ("How to read a soil health card", [
    ("html", "<p>The card lists each test with a rating, usually low, medium or high, and a fertilizer suggestion for your crop. Read it in this order:</p>" + _T([
      ["pH", "Below 6 is acidic; 6 to 8.5 suits most crops; above 8.5 points to alkaline or sodic soil"],
      ["EC (salt)", "Below 1 is normal; 1 to 2 can hurt germination; above 4 harms most crops"],
      ["Organic carbon", "Below 0.5% is low; 0.5 to 0.75% medium; above 0.75% high"],
      ["N, P, K", "Look at the rating printed next to each. A high rating means you can cut that fertilizer"],
      ["S, Zn, Fe, Mn, Cu, B", "Deficient or sufficient. A deficient zinc or boron is often the hidden reason for poor yield"]],
      ["Test", "How to read it"]) +
     '<p class="note">Rating bands differ slightly between labs and states; go by the rating printed on your card. Keep every card, and compare the same field over the years.</p>')]),
  [("How do I read my soil health card?", "Check pH and EC first, then organic carbon, then the low, medium or high rating for N, P and K, then micronutrients. Use the card's own ratings and fertilizer suggestion for your crop.")])
_addsec("/guides/humic-acid-and-root-zone-development", ("Humic acid vs fulvic acid: which is better?", [
    ("html", _T([
      ["Size", "Large molecules", "Small molecules"],
      ["Where it works", "Mainly in the soil", "Soil, drip and leaf"],
      ["Best for", "Soil structure, holding water and nutrients, root zone", "Quick uptake, carrying nutrients into the plant, foliar and drip"],
      ["Typical use", "Soil application, with basal fertilizer or through drip", "Drip and foliar, mixed with nutrients"]],
      ["", "Humic acid", "Fulvic acid"]) +
     "<p>Neither is better in general. For tired, sandy or low-organic soil, humic acid does more. For quick foliar or drip feeding, fulvic acid fits better. Many good products contain both. Check the FCO grade and the actual content on the label.</p>")]),
  [("Which is better, humic acid or fulvic acid?", "Neither in general. Humic acid works mainly in the soil and suits soil building; fulvic acid is smaller and suits drip and foliar use. Many products contain both.")])
_addsec("/guides/seaweed-extracts-and-plant-physiology", ("Seaweed extract benefits for crops, in plain words", [
    "Stronger early roots, which studies report most consistently.",
    "Better tolerance of stress such as heat, cold, salt and dry spells.",
    "Support at flowering and fruit set, where many growers use it.",
    "More even crop growth, when used on a crop that is fed and watered well.",
    "Benefits depend on the seaweed source, how it is extracted, the dose and the crop. It is not a fertilizer and does not replace one."]),
  [("What are the benefits of seaweed extract for crops?", "Studies most often report stronger roots and better tolerance of heat, cold, salt and drought stress, with support at flowering and fruit set. Results depend on the product, dose and crop.")])
_addsec("/guides/why-yields-fall-on-old-land", ("Why is yield decreasing every year in the same field?", [
    "Organic carbon has fallen, so the soil holds less water and fewer nutrients.",
    "A hidden shortage, often zinc, sulphur or boron, that NPK alone never fixes.",
    "Salt building up from borewell water; see <a href=\"/guides/salty-borewell-water-for-crops\">salty borewell water</a>.",
    "A hard layer under the plough depth that stops roots.",
    "The same crop every year, which builds up its pests, diseases and nematodes.",
    "Saved seed that has lost vigour over the years."]),
  [("Why is my yield decreasing every year in the same field?", "Usually falling organic carbon, a hidden micronutrient shortage, salt from irrigation water, a hard layer below the plough, the same crop every year, or tired seed. A soil and water test shows which.")])

# Farmer questions batch (19 Nov 2026)
DEEP.update({
"/guides/yellow-leaves-despite-fertilizer": dict(
  hook="Another bag of urea is the most common answer to yellow leaves, and often the wrong one. If the roots are drowning, or the soil is locking iron, the crop stays yellow while you pay for fertilizer it cannot use.",
  sources=[("ICAR-Indian Institute of Soil Science", "https://iiss.icar.gov.in/")]),
"/guides/flower-drop-before-fruit-set": dict(
  hook="A field full of flowers is not a field full of fruit. Heat, thirst, too much urea or a few thrips inside the flowers can empty the plant in a week, and the spray most farmers reach for fixes none of them.",
  sources=[("ICAR-National Centre for Integrated Pest Management", "https://ncipm.icar.gov.in/")]),
"/guides/hard-compact-soil": dict(
  hook="Your crop's roots may be stopping at the same depth your plough stops. Below that line sits a hard layer that no fertilizer can soften, and every season of ploughing at the same depth makes it harder.",
  sources=[("New Mexico State University: Soil Biological Processes (A-153)", "https://pubs.nmsu.edu/_a/A153/index.html"),
           ("FAO: Physical factors affecting soil organisms", "https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en"),
           ("ICAR-Indian Institute of Soil Science", "https://iiss.icar.gov.in/"),
           ("ICAR-Central Soil Salinity Research Institute (sodic soils)", "https://cssri.res.in/")]),
"/guides/soil-microbial-activity": dict(
  hook="A crop feeds on soil life only when that life has air, food, the right pH, a workable temperature and moisture. If one of the five is missing, the rest cannot make up for it.",
  sources=[("New Mexico State University: Soil Biological Processes (A-153)", "https://pubs.nmsu.edu/_a/A153/index.html"),
           ("FAO: Physical factors affecting soil organisms", "https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en"),
           ("NRCS: Soil respiration", "https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf"),
           ("ICAR-IISS", "https://iiss.icar.gov.in/")]),
"/guides/which-biofertilizers-to-use": dict(
  hook="A biofertilizer is alive. Leave it in a hot shop or mix it with fungicide-treated seed, and you are paying for a packet of dead microbes.",
  sources=[("National Centre for Organic and Natural Farming", "https://ncof.dacnet.nic.in/")]),
"/guides/reduce-chemical-fertilizer-without-yield-loss": dict(
  hook="Many farms in Gujarat apply phosphorus every year to soil already rich in it. Cutting chemical fertilizer starts with cutting what the crop never uses, not what it needs.",
  sources=[("Soil Health Card, Government of India", "https://soilhealth.dac.gov.in/")]),
"/guides/what-is-organic-farming": dict(
  hook="Many farmers think organic means 'just stop spraying'. The definition asks for more: living soil, healthy people, fair dealings and care for the future, with records to prove it.",
  sources=[("IFOAM: Definition of organic agriculture", "https://www.ifoam.bio/why-organic/organic-landmarks/definition-organic"),
           ("IFOAM: The four principles of organic agriculture", "https://www.ifoam.bio/why-organic/shaping-agriculture/four-principles-organic"),
           ("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf")]),
"/guides/four-principles-of-organic-agriculture": dict(
  hook="The principles are not slogans. They are four questions you can ask of any input, any practice and any buyer.",
  sources=[("IFOAM: Principle of Health", "https://www.ifoam.bio/why-organic/principles-organic-agriculture/principle-health"),
           ("IFOAM: Principle of Ecology", "https://www.ifoam.bio/why-organic/principles-organic-agriculture/principle-ecology"),
           ("IFOAM: Principle of Fairness", "https://www.ifoam.bio/why-organic/principles-organic-agriculture/principle-fairness"),
           ("IFOAM: Principle of Care", "https://www.ifoam.bio/why-organic/principles-organic-agriculture/principle-care"),
           ("IFOAM: Principles of Organic Agriculture in Hindi (PDF)", "https://www.ifoam.bio/sites/default/files/2020-05/poa_hindi_web.pdf")]),
"/guides/organic-farming-myths": dict(
  hook="Half-true ideas about organic farming send farmers the wrong way, towards either giving up or cutting corners.",
  sources=[("IFOAM: Definition of organic agriculture", "https://www.ifoam.bio/why-organic/organic-landmarks/definition-organic"),
           ("IFOAM: The four principles", "https://www.ifoam.bio/why-organic/shaping-agriculture/four-principles-organic"),
           ("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf")]),
"/guides/soil-health-card-how-to-read": dict(
  hook="A Soil Health Card has twelve numbers. Most farmers look at the fertilizer advice at the bottom and skip the numbers that explain it.",
  sources=[("PIB: Celebrating a decade of Soil Health Cards", "https://pib.gov.in/PressReleasePage.aspx?PRID=2104403"),
           ("PIB factsheet: Soil Health Card", "https://pib.gov.in/FactsheetDetails.aspx?Id=148602"),
           ("India.gov.in: Soil Health Card", "https://www.india.gov.in/spotlight/soil-health-card"),
           ("ICAR-IISS: Soil Health Card parameters and critical limits", "https://iiss.icar.gov.in/eMagazine/v4i1/12.pdf")]),
"/guides/soil-organic-carbon-why-low-how-to-raise": dict(
  hook="Organic carbon is the number on a soil test that decides how much food your soil life gets. Most fields are short, and you cannot buy your way out of it in one season.",
  sources=[("UC Davis Soil Health: Low organic matter", "https://soilhealth.ucdavis.edu/soil-challenges/low-organic-matter"),
           ("The Tribune: ICAR paper on loss of soil organic carbon", "https://www.tribuneindia.com/news/punjab/agri-soils-have-lost-30-75-inherent-organic-carbon-pool-icar-paper-479151"),
           ("Journal of the Indian Society of Soil Science: Soil carbon in agro-ecosystems of India", "https://epubs.icar.org.in/index.php/JISSS/article/view/180202"),
           ("University of Arizona Extension: Nutrient dynamics in desert soil", "https://extension.arizona.edu/publication/understanding-nutrient-dynamics-desert-soil")]),
"/guides/high-ph-soil-alkaline-calcareous": dict(
  hook="On alkaline soil the nutrient may be in the ground and still out of the crop's reach. Adding more of it can make the problem worse.",
  sources=[("FAO: Calcareous soils", "https://www.fao.org/soils-portal/soil-management/management-of-some-problem-soils/calcareous-soils/zh"),
           ("University of Florida IFAS: Citrus fertilizer management on calcareous soils", "https://ask.ifas.ufl.edu/ch086"),
           ("University of Arizona Extension: Nutrient dynamics in desert soil", "https://extension.arizona.edu/publication/understanding-nutrient-dynamics-desert-soil")]),
"/guides/saline-soil-white-crust-salt-affected": dict(
  hook="A salty field can be wet and still leave the crop short of water. The fix is washing salt out, and that needs somewhere for the water to go.",
  sources=[("FAO: Saline soils and their management", "https://www.fao.org/4/x5871e/x5871e04.htm"),
           ("ICAR-CSSRI: Reclamation and management (Bharuch manual)", "https://krishi.icar.gov.in/jspui/bitstream/123456789/10792/1/Reclamation%20and%20Management.pdf"),
           ("ICAR-CSSRI: Training manual on problem soils, 2025", "https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf")]),
"/guides/sodic-soil-gypsum-reclamation": dict(
  hook="Sodic soil is not about visible salt. It is sodium on the clay, and gypsum works by swapping it for calcium.",
  sources=[("FAO: Sodic soils and their management", "https://www.fao.org/4/x5871e/x5871e05.htm"),
           ("ICAR-CSSRI: Reclamation and management (Bharuch manual)", "https://krishi.icar.gov.in/jspui/bitstream/123456789/10792/1/Reclamation%20and%20Management.pdf"),
           ("ICAR-CSSRI: Training manual on problem soils, 2025", "https://cssri.res.in/PSSU/Publications/Folder%20and%20Bulletins/2025/Training%20Manual%20-%20Reclamation%20and%20Management%20of%20Problem%20Soils.pdf"),
           ("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf")]),
"/guides/npop-allowed-restricted-prohibited-inputs": dict(
  hook="Restricted does not mean banned. It means your certification body sets the conditions. Here is the whole list in two tables.",
  sources=[("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf")]),
"/guides/converting-to-organic-farming-transition-years": dict(
  hook="Two years before sowing, three for perennials, and no organic label meanwhile. What do Indian studies say about the yields and soil in those years?",
  sources=[("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf"),
           ("ICAR-IISS: Constraints in organic farming (Indian Farming 2019)", "https://epubs.icar.org.in/index.php/IndFarm/article/download/94467/37896/243371"),
           ("UAS Dharwad: Organic farming and long-term trials (Indian Farming 2021)", "https://epubs.icar.org.in/index.php/IndFarm/article/download/118187/45622/308865"),
           ("ICAR-CRIDA: ten-year organic and integrated trial, Frontiers in Nutrition 2023", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10206170"),
           ("Nicolaysen: interview study of Indian organic farmers", "https://orgprints.org/24434/1/24434.pdf")]),
"/guides/organic-certification-india-npop-pgs-jaivik-bharat": dict(
  hook="Two routes, one logo, and some rules that have changed. Here is what the official pages say, and what we could not confirm.",
  sources=[("PGS-India: Frequently asked questions", "https://pgsindia-ncof.gov.in/faqs"),
           ("FSSAI: Jaivik Bharat portal", "https://jaivikbharat.fssai.gov.in/"),
           ("FSSAI newsletter on PGS, Sept 2019", "https://www.fssai.gov.in/upload/media/FSSAI_NEws_PGS_Express_25_09_2019.pdf"),
           ("BusinessLine via FSSAI: certification norms for small producers, April 2019", "https://fssai.gov.in/upload/media/FSSAI_News_Organic_BusinessLine_08_04_2019.pdf")]),
"/guides/organic-food-labels-india-fssai-rules": dict(
  hook="What the law says about the word organic on a pack, the in-conversion wording, and small producers. Read from the regulation text itself.",
  sources=[("FSSAI: Organic Foods Regulations compendium, 22 Oct 2021", "https://fssai.gov.in/upload/uploadfiles/files/Compendium_Organic_Food_26_10_2021.pdf")]),
"/guides/hybrid-and-high-yield-crops-nutrient-demand": dict(
  hook="A hybrid has more grain to feed. But the trials say timing and balance matter more than simply adding more.",
  sources=[("Indian Journal of Agricultural Sciences 2010: scheduling nitrogen in single-cross maize", "https://epubs.icar.org.in/index.php/IJAgS/article/download/295/277/621"),
           ("Frontiers in Plant Science 2024: hybrid and inbred indica rice, post-heading uptake", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11422115/"),
           ("Scientific Reports 2020: inbred and hybrid rice under dense planting and reduced nitrogen", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7260172"),
           ("Frontiers in Plant Science 2020: macronutrient management in hybrid maize", "https://www.frontiersin.org/articles/10.3389/fpls.2020.01307/full")]),
"/guides/what-organic-manures-supply-fym-compost-vermicompost": dict(
  hook="A tonne of manure carries a few kilograms of nitrogen, and only part of it reaches the first crop. Here are the published numbers and their limits.",
  sources=[("TNAU: Organic manures", "https://agritech.tnau.ac.in/org_farm/orgfarm_manure.html"),
           ("ICAR IJAgS: supplementary nutrient content tables", "https://epubs.icar.org.in/index.php/IJAgS/article/download/141500/61654/481141"),
           ("University of Nebraska CropWatch: N substitution values of organic materials", "https://cropwatch.unl.edu/2018/fertilizer-n-substitution-values-land-applied-organic-materials"),
           ("University of Maryland Extension: mineralization rates of organic sources", "https://extension.umd.edu/sites/extension.umd.edu/files/2021-04/Mineralization_rates_organic_sources_04_19%20update_final.pdf")]),
"/guides/how-much-do-crops-remove-nutrients-per-tonne": dict(
  hook='Every harvest takes nutrients out. Here is how much, per tonne, from published Indian and FAO sources, and why the basis matters.',
  sources=[('Gangwar et al., Indian Journal of Fertilisers 2013', 'https://krishi.icar.gov.in/jspui/bitstream/123456789/34944/1/IJF%20April%2013%20-%20B%20Gangwar.pdf'), ('FAO: Plant nutrition for food security, chapter 8', 'https://fao.org/docrep/pdf/009/a0443e/a0443e04.pdf'), ('FAO: Fertilizer use by crop in India', 'https://www.fao.org/4/a0257e/a0257e05.htm'), ('ICAR IJAgS 2019: nutrient management in maize-wheat, Punjab', 'https://epubs.icar.org.in/index.php/IJAgS/article/download/94583/37935/243667')]),
"/guides/organic-vs-conventional-yields-what-studies-find": dict(
  hook='The biggest studies find organic yields lower on average, but the gap moves a lot with rotation, polyculture and nitrogen. Here is what each paper says.',
  sources=[('Ponisio et al. 2015: diversification practices and the yield gap', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4286047'), ('Knapp and van der Heijden 2018: yield stability', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6128901'), ('Seufert et al. 2012: comparing yields (abstract)', 'https://research.vu.nl/en/publications/comparing-the-yields-of-organic-and-conventional-agriculture/'), ('UAS Dharwad: organic farming and long-term trials', 'https://epubs.icar.org.in/index.php/IndFarm/article/download/118187/45622/308865'), ('ICAR-IISS: constraints in organic farming', 'https://epubs.icar.org.in/index.php/IndFarm/article/download/94467/37896/243371')]),
"/guides/soil-degradation-in-india-how-much-and-what-kind": dict(
  hook="From 96 to 147 million hectares: why estimates of India's degraded land differ, and what sits inside them.",
  sources=[('ICAR: Degraded and Wastelands of India (2010)', 'https://icar.org.in/sites/default/files/inline-files/Degraded-and-Wastelands.pdf'), ('TERI: Reversing land degradation (2019)', 'https://www.teriin.org/sites/default/files/2019-07/reversing-land-degradation-bg-paper.pdf'), ('NAAS Policy Paper 117: Rehabilitation of 26 Mha degraded lands (2022)', 'https://naas.org.in/Policy%20Papers/policy%20117.pdf')]),
"/guides/forest-vs-farm-nutrient-cycles": dict(
  hook='A forest returns most of the nitrogen it takes up through litter, and still loses some. A farm sends the harvest away every year.',
  sources=[('US Forest Service: whole-tree harvesting and soil productivity review', 'https://www.fs.usda.gov/eng/pubs/pdf/09201803.pdf'), ('Miller et al.: nutrient cycling in the Douglas-fir type', 'https://andrewsforest.oregonstate.edu/pubs/pdf/pub1926.pdf'), ('Parolari and Porporato: forest soil carbon and nitrogen under harvest', 'https://core.ac.uk/download/213085622.pdf')]),
"/guides/can-farm-inputs-fix-zinc-boron-molybdenum": dict(
  hook="Manure can only return what the feed carried in. When the soil is short of zinc, boron or molybdenum, where does the missing nutrient come from?",
  sources=[("ICAR-IISS: Best micronutrient management practices (Indian Farming 2019)", "https://epubs.icar.org.in/index.php/IndFarm/article/download/90058/36760/231105"),
           ("Indian Journal of Agricultural Sciences 2025: zinc-enriched manures in maize", "https://epubs.icar.org.in/index.php/IJAgS/article/download/147887/62658/490071"),
           ("Asian Journal of Soil Science 2017: zinc and boron in paddy", "https://krishi.icar.gov.in/jspui/bitstream/123456789/35692/1/AJSS%20paper.pdf"),
           ("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf")]),
"/guides/micronutrients-in-organic-farming": dict(
  hook="Organic farming does not ban trace elements. It asks you to show the need, use them last and get approval first.",
  sources=[("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf"),
           ("IFOAM: Definition of organic agriculture", "https://www.ifoam.bio/why-organic/organic-landmarks/definition-organic")]),
"/guides/soil-temperature-mulching": dict(
  hook="Bare soil in summer sun is a hot, dry place for soil life. A layer of cover changes that, if you use the right amount.",
  sources=[("University of Minnesota Extension: Mulching for soil and garden health", "https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/mulching-for-soil-and-garden-health"),
           ("Unger 1978: Straw mulch effects on soil temperatures (FAO AGRIS)", "https://agris.fao.org/search/en/records/65de45b24c5aef494fdb5ba7"),
           ("NRCS: Soil respiration", "https://www.nrcs.usda.gov/sites/default/files/2022-10/soil_respiration.pdf")]),
"/guides/soil-moisture-and-soil-life": dict(
  hook="Too little water stops soil life. Too much water stops it too. The skill is the water in between.",
  sources=[("University of Minnesota Extension: Basics of irrigation scheduling", "https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/basics-of-irrigation-scheduling"),
           ("Oregon State University Extension: Soil-plant-water relationships (EM 9544)", "https://extension.oregonstate.edu/catalog/em-9544-soil-plant-water-relationships"),
           ("FAO: Physical factors affecting soil organisms", "https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/soil-organisms/physical-factors-affecting-soil-organisms/en")]),
"/guides/biofertilizers-what-they-can-and-cannot-do": dict(
  hook="A biofertilizer is only as good as the number of live cells left in the packet and the soil it lands in.",
  sources=[("Fertiliser Control Order, Schedule III (biofertilizers)", "https://www.agri.goa.gov.in/Upload/Acts%20And%20Rules/Schedule%20III%20of%20FCO.pdf"),
           ("NPOP Regulation, 8th edition 2024 (APEDA)", "https://npop.apeda.gov.in/sites/default/files/2024-10/NPOP_Eight_Edition_2024.pdf")]),
"/guides/organic-vs-natural-farming": dict(
  hook="Organic and natural farming both say no to chemicals, but they are not the same. One can earn a certified price premium; the other aims to cut what you buy. Choosing the wrong one for your market costs years.",
  sources=[("National Mission on Natural Farming", "https://naturalfarming.dac.gov.in/"),
           ("PGS-India", "https://pgsindia-ncof.gov.in/"),
           ("APEDA: National Programme for Organic Production", "https://apeda.gov.in/")]),
"/guides/biological-pest-and-disease-control": dict(
  hook="A single Trichogramma card holds thousands of tiny wasps that hunt borer eggs before they hatch. Biological control is not weaker than chemicals; it is earlier.",
  sources=[("ICAR-National Centre for Integrated Pest Management", "https://ncipm.icar.gov.in/"),
           ("Central Insecticides Board and Registration Committee", "https://ppqs.gov.in/")]),
})

# 1 Jan 2027: point the older humic guides to the new main humic acid guide.
for _hp in ("/guides/compost-and-humic-acid", "/guides/humic-acid-and-root-zone-development"):
    DEEP.setdefault(_hp, {}).setdefault("add", []).append(("Start here: humic acid explained", [("html", "<p>New to humic acid? Read <a href=\"/guides/humic-acid\">humic acid for plants: what it is, the types, what 98% means and why sodium matters</a>.</p>")]))
