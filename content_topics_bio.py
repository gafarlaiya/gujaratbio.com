# Topical authority, wave 1 (Dec 2026): biofertilizer cluster on www, for farmers.
# Business and FCO detail lives on b2b (biofertilisers-manufacturer-india, resources/types-of-biofertilizers); these pages link there.
# No doses and no promised results: the label and the team on WhatsApp give the dose for each crop.
_TT = lambda rows, head: ('<div class="tablewrap"><table class="packs"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
                          + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
_WAL = '<a href="https://wa.me/919978791167">WhatsApp +91 99787 91167</a>'
_B2B = "https://b2b.gujaratbio.com"

TOPIC_BIO = [
 dict(slug="biofertilizers", date="2026-12-26", topic="biofertilizers",
      prods=["immunity-npk-consortia", "immunity-granules"],
      title="Biofertilizer: What It Is, Types, Uses and How to Apply",
      h1="Biofertilizer: what it is, the main types, and how to use it on your farm",
      desc="What a biofertilizer is, the main types (Azotobacter, Rhizobium, PSB, KMB, ZSB, mycorrhiza), how to apply them by seed, root dip, soil or drip, and the mistakes that kill the microbes.",
      answer="A biofertilizer is a product that carries living, beneficial microbes. Applied to seed, roots or soil, they fix nitrogen from the air, or free phosphorus, potash and zinc that are already in the soil but locked, so the crop can take them up. Biofertilizers work slowly and only in a living soil with organic matter and moisture. They support chemical and organic fertilizers; they do not replace a balanced feeding programme.",
      sections=[
       ("What a biofertilizer is, in simple words", [
         ("html", "<p>A chemical fertilizer is food: urea gives nitrogen, DAP gives phosphorus and nitrogen, MOP gives potash. A biofertilizer is different. It is a pack of living microbes, bacteria or fungi, kept alive in a liquid or on a powder carrier. Once they are in the soil around the roots, they do work for the plant.</p>"
                  "<p>Some take nitrogen gas from the air and turn it into a form the plant can use. Others release organic acids that free phosphorus, potash or zinc that the soil holds but the roots cannot reach. Mycorrhizal fungi grow into the root and send fine threads far into the soil, so the root system reaches more water and phosphorus.</p>"
                  "<p>In India, biofertilizers are a separate group under the Fertiliser (Control) Order, Schedule III. A product sold as a biofertilizer must meet the standard for its organism: a minimum number of live cells and limits on contamination. They are not biostimulants, which have their own list in Schedule VI. See <a href=\"/guides/what-are-biostimulants\">what biostimulants are</a> for the difference.</p>")]),
       ("The main types of biofertilizer and what each one does", [
         ("html", _TT([
           ["Nitrogen fixers, free-living", "<a href=\"/guides/azotobacter-biofertilizer\">Azotobacter</a>", "Most non-legume crops: cereals, cotton, vegetables, sugarcane"],
           ["Nitrogen fixers, root-associated", "Azospirillum", "Paddy, maize, wheat, millets, sugarcane"],
           ["Nitrogen fixers inside the plant", "Acetobacter (Gluconacetobacter)", "Sugarcane"],
           ["Nitrogen fixers with legumes", "<a href=\"/guides/rhizobium-biofertilizer\">Rhizobium</a>", "Groundnut, soybean, chana, tur, moong, urad, peas"],
           ["Phosphorus solubilisers", "<a href=\"/guides/psb-kmb-zsb-biofertilizers\">PSB</a> and PSF", "All crops"],
           ["Potash mobilisers", "<a href=\"/guides/psb-kmb-zsb-biofertilizers\">KMB (KSB)</a>", "All crops"],
           ["Zinc solubilisers", "<a href=\"/guides/psb-kmb-zsb-biofertilizers\">ZSB</a>", "All crops, especially paddy, wheat and maize"],
           ["Root fungi", "<a href=\"/guides/mycorrhiza-vam-biofertilizer\">Mycorrhiza (VAM)</a>", "Fruit trees, vegetables, field crops (not cabbage-family crops)"],
           ["Mixes", "<a href=\"/guides/liquid-biofertilizer-and-how-to-apply\">NPK consortia</a>", "All crops, one product instead of three"]],
           ["Group", "Microbe", "Crops"]) +
          f'<p class="note">The full list of FCO biofertilizer types, with examples and uses for buyers, is on our business site: <a href="{_B2B}/resources/types-of-biofertilizers">types of biofertilizers</a>.</p>')]),
       ("How to apply a biofertilizer", [
         "<strong>Seed treatment:</strong> mix with a little water or jaggery solution, coat the seed evenly, dry it in shade and sow the same day.",
         "<strong>Seedling root dip:</strong> for transplanted crops such as paddy, onion, chilli and vegetables, dip the roots in the solution just before planting.",
         "<strong>Soil application:</strong> mix with well-decomposed FYM, compost or vermicompost, keep it moist in shade overnight, and spread it in the furrow or around the plant before irrigation.",
         "<strong>Drip or drench:</strong> liquid biofertilizers can go through drip or as a drench near the roots. Run the drip clean of acid and chemicals first.",
         "<strong>Fruit trees:</strong> apply in the root zone under the canopy with compost, then irrigate.",
         "Step by step, with the order of seed treatment and what not to mix: <a href=\"/guides/liquid-biofertilizer-and-how-to-apply\">liquid vs carrier biofertilizer and how to apply</a>."]),
       ("When a biofertilizer works, and when it does not", [
         ("html", "<p>Microbes are alive. They need food, water, air and a fair temperature. They work best where the soil has organic matter, stays moist but not waterlogged, and is not too salty or too alkaline. See <a href=\"/guides/soil-microbial-activity\">the five conditions soil microbes need</a>.</p>"
                  "<p>Most failures come from how the product was handled, not from the microbe:</p>")
         ,
         "Kept in the sun or a hot shop, or used after the expiry date.",
         "Mixed directly with a chemical fungicide, copper, or strong fertilizer in the same tank.",
         "Put on dry soil and not irrigated, so the microbes dry out.",
         "Applied to soil with almost no organic matter, so the microbes have nothing to live on.",
         "Rhizobium of the wrong group used on a legume, so no nodules form.",
         "Expecting a result in days. Biofertilizers build up over weeks and seasons."]),
       ("How much nitrogen or phosphorus can a biofertilizer save?", [
         ("html", "<p>It depends on the soil, the crop and the season, so no honest supplier can give one number for every field. Research in India has reported savings of part of the nitrogen or phosphorus dose on many crops when biofertilizers are used with organic manure, but results vary widely. The safe way is to try it on one plot first, keep your usual dose on the next plot, and compare. Then reduce chemical fertilizer step by step, as explained in <a href=\"/guides/reduce-chemical-fertilizer-without-yield-loss\">how to reduce chemical fertilizer without reducing yield</a>.</p>")]),
       ("Which biofertilizer for which crop", [
         ("html", "<p>Our crop-by-crop table is in <a href=\"/guides/which-biofertilizers-to-use\">which biofertilizers to use</a>. And for an honest look at the limits, read <a href=\"/guides/biofertilizers-what-they-can-and-cannot-do\">biofertilizers: what they can and cannot do</a>.</p>"
                  "<p>Gujarat Bio Organics makes all 11 biofertilizer types covered by our licence, in liquid and carrier-based forms: <a href=\"/products/immunity-azotobacter\">Azotobacter</a>, <a href=\"/products/immunity-azospirillum\">Azospirillum</a>, <a href=\"/products/immunity-rhizobium\">Rhizobium</a>, <a href=\"/products/immunity-acetobacter\">Acetobacter</a>, <a href=\"/products/immunity-psb\">PSB</a>, <a href=\"/products/immunity-psf\">PSF</a>, <a href=\"/products/immunity-kmb\">KMB</a>, <a href=\"/products/immunity-zsb\">ZSB</a>, <a href=\"/products/immunity-mycorrhiza\">Mycorrhiza</a>, <a href=\"/products/immunity-npk-consortia\">NPK Consortia</a> and <a href=\"/products/immunity-consortia\">Consortia</a>. "
                  f"Send your crop, stage and area on {_WAL} and our team will tell you which ones fit and how to apply them.</p>")]),
      ],
      faq=[("What is a biofertilizer?", "A product that carries living, beneficial microbes. In the soil they fix nitrogen from the air, or free phosphorus, potash and zinc already in the soil, so the crop can take them up."),
           ("What are examples of biofertilizers?", "Azotobacter, Azospirillum, Acetobacter and Rhizobium (nitrogen), PSB and PSF (phosphorus), KMB (potash), ZSB (zinc), mycorrhiza (root fungi) and NPK consortia (a mix)."),
           ("Is a biofertilizer the same as an organic fertilizer?", "No. Organic fertilizer such as compost or vermicompost is decomposed organic matter that feeds the soil. A biofertilizer carries live microbes. They work well together, because microbes live on organic matter."),
           ("Can biofertilizers replace chemical fertilizers?", "Not fully, and not in one season. They can help reduce part of the chemical dose over time on a soil with good organic matter. Reduce step by step and compare with an untreated plot."),
           ("Can I mix biofertilizer with chemical fertilizer or fungicide?", "Not in the same tank or on the same seed at the same time. Treat seed with the chemical first, dry it, and apply the biofertilizer last. Keep a gap of a few days between a soil fungicide and a biofertilizer."),
           ("How long does a biofertilizer last?", "Until the expiry date on the pack, if it is stored cool and out of the sun. Liquid biofertilizers usually keep longer than carrier-based ones. Once mixed with water, use it the same day."),
           ("How do I know a biofertilizer is genuine?", "Buy a licensed product with the organism name, batch number, manufacturing and expiry date on the pack, and a bill. In India it must meet the FCO Schedule III standard for that organism.")]),

 dict(slug="azotobacter-biofertilizer", date="2026-12-26", topic="biofertilizers",
      prods=["immunity-azotobacter", "immunity-granules"],
      title="Azotobacter Biofertilizer: Uses, Crops and How to Apply",
      h1="Azotobacter biofertilizer: what it does, which crops it suits and how to apply it",
      desc="Azotobacter is a free-living bacterium that fixes nitrogen from the air for non-legume crops. How it works, which crops it suits, how to apply it, and why it fails in poor soil.",
      answer="Azotobacter is a free-living soil bacterium that fixes nitrogen from the air and makes it available to non-legume crops such as wheat, maize, cotton, vegetables and sugarcane. It also releases natural growth substances that help seeds germinate and roots grow. It needs organic matter, moisture and a pH close to neutral to work, so it is best used with compost or FYM.",
      sections=[
       ("How Azotobacter works", [
         ("html", "<p>Air is almost 80% nitrogen, but plants cannot use nitrogen gas. Azotobacter can. It lives freely in the soil around roots, not inside the plant, and uses an enzyme called nitrogenase to turn nitrogen gas into ammonia, which ends up as plant-available nitrogen.</p>"
                  "<p>Azotobacter is a heavy feeder on organic carbon. It gets the energy for fixing nitrogen by breaking down organic matter, so a soil low in organic carbon gives it little to work with. That is the main reason it performs well on one farm and poorly on another. Most Indian soils are low in organic carbon; see <a href=\"/guides/soil-organic-carbon-why-low-how-to-raise\">why soil organic carbon is low and how to raise it</a>.</p>"
                  "<p>Besides nitrogen, Azotobacter produces substances such as auxins, gibberellins and vitamins in small amounts. Farmers often notice better germination and a stronger early root system.</p>")]),
       ("Crops that suit Azotobacter", [
         "Cereals: wheat, maize, bajra, jowar, and paddy in upland or non-flooded conditions.",
         "Cotton, mustard, sunflower and other oilseeds that are not legumes.",
         "Vegetables: tomato, brinjal, chilli, cabbage, cauliflower, onion, potato.",
         "Sugarcane, alongside Acetobacter.",
         "Fruit trees and plantation crops, applied in the root zone with compost.",
         "For legumes such as groundnut, chana or soybean, use <a href=\"/guides/rhizobium-biofertilizer\">Rhizobium</a> instead. For flooded paddy, Azospirillum is usually the better choice."]),
       ("How to apply Azotobacter", [
         "<strong>Seed treatment:</strong> coat the seed evenly, dry it in shade and sow the same day.",
         "<strong>Seedling dip:</strong> dip the roots of seedlings of onion, chilli, tomato or other transplanted crops before planting.",
         "<strong>Soil application:</strong> mix with well-decomposed FYM or compost, keep it moist in shade overnight, and apply in the furrow or around the plant before irrigation.",
         "<strong>Drip:</strong> liquid Azotobacter can go through a clean drip system.",
         "Follow the dose on the label. For your crop and area, ask our team on WhatsApp."]),
       ("What helps Azotobacter, and what kills it", [
         ("html", _TT([
           ["Organic matter", "Compost, FYM or vermicompost applied with it", "Bare, low-carbon soil"],
           ["Moisture", "Moist soil, irrigation soon after", "Dry soil, or a long gap before irrigation"],
           ["pH", "Near neutral soil", "Strongly acid soil, and very alkaline soil"],
           ["Chemicals", "A gap of a few days from soil fungicides", "Mixing in the same tank with fungicides, copper or strong fertilizer"],
           ["Storage", "Cool, shaded store, used before expiry", "Hot shop or vehicle, sunlight, expired stock"],
           ["Nitrogen dose", "A balanced dose", "Very heavy urea, which reduces the bacteria's need to fix nitrogen"]],
           ["Factor", "Helps", "Harms"]))]),
       ("Will Azotobacter let me cut urea?", [
         ("html", "<p>On a soil with good organic matter, many farmers use it to reduce part of their nitrogen over time. The amount differs from field to field and season to season, so test it: use Azotobacter on one plot with a slightly lower urea dose, keep the next plot as before, and compare growth and yield. Do not stop nitrogen in one go. Read <a href=\"/guides/urea-and-potash-alternatives\">how to cut urea and potash naturally</a>.</p>")]),
       ("Azotobacter from Gujarat Bio Organics", [
         ("html", f"<p><a href=\"/products/immunity-azotobacter\">Immunity Azotobacter</a> comes in liquid and carrier-based forms. If you want nitrogen, phosphorus and potash microbes in one product, <a href=\"/products/immunity-npk-consortia\">Immunity NPK Consortia</a> includes them. Send your crop and area on {_WAL} for the dose and where to buy. More on all types in our <a href=\"/guides/biofertilizers\">biofertilizer guide</a>.</p>")]),
      ],
      faq=[("What is Azotobacter?", "A free-living soil bacterium that fixes nitrogen from the air and makes it available to non-legume crops. It also releases small amounts of natural growth substances."),
           ("Which crops is Azotobacter used for?", "Non-legume crops: wheat, maize, millets, cotton, oilseeds such as mustard, vegetables, sugarcane and fruit trees. Legumes get Rhizobium."),
           ("What is the difference between Azotobacter and Rhizobium?", "Azotobacter lives freely in the soil and serves non-legumes. Rhizobium lives in nodules on the roots of legumes and serves only the legume group it is made for."),
           ("What is the difference between Azotobacter and Azospirillum?", "Both fix nitrogen. Azospirillum lives on and around the roots of grasses and cereals and suits paddy, maize and millets well. Azotobacter is free-living and suits a wide range of non-legume crops."),
           ("Can Azotobacter be mixed with PSB?", "Yes. Nitrogen-fixing and phosphate-solubilising bacteria are often used together, and NPK consortia products carry them in one pack."),
           ("Why did Azotobacter not work in my field?", "The most common reasons are low organic matter, dry soil after application, mixing with fungicide or copper, a hot store or an expired pack.")]),

 dict(slug="mycorrhiza-vam-biofertilizer", date="2026-12-26", topic="biofertilizers",
      prods=["immunity-mycorrhiza", "immunity-granules"],
      title="Mycorrhiza (VAM) Fertilizer: Uses, Crops and How to Apply",
      h1="Mycorrhiza (VAM) biofertilizer: what it does, which crops it suits and how to apply it",
      desc="Mycorrhizal fungi grow into roots and extend them into the soil for water and phosphorus. How VAM works, which crops benefit, which do not, and how to apply it to seed, nursery, field and orchards.",
      answer="Mycorrhiza, often sold as VAM, is a group of beneficial fungi that live in partnership with plant roots. The fungus grows into the root and sends very fine threads far out into the soil, so the plant can take up more phosphorus, zinc and water. In return the plant feeds the fungus with sugars. It suits most crops and fruit trees, but not cabbage-family crops, beet or spinach, which do not form this partnership.",
      sections=[
       ("How mycorrhiza works", [
         ("html", "<p>A root can only take up what is close to it. Phosphorus and zinc move very slowly in soil, so the zone around a root is soon used up. Mycorrhizal fungi solve this. Their threads, called hyphae, are much thinner than root hairs and grow centimetres out from the root, reaching soil the root cannot.</p>"
                  "<p>The type used in farming is arbuscular mycorrhiza (AM, or VAM). Inside the root the fungus forms small tree-like structures, the arbuscules, where it trades phosphorus and water for the plant's sugars. The partnership is very old: most land plants form it.</p>"
                  "<p>Mycorrhizal threads also help bind soil particles into crumbs, which improves soil structure, and a well-colonised root system copes better with dry spells and transplanting.</p>")]),
       ("Crops that benefit, and crops that do not", [
         ("html", _TT([
           ["Fruit trees", "Mango, citrus, pomegranate, banana, papaya, guava, grapes, apple", "Strong. Use at planting and in the root zone of young trees."],
           ["Vegetables", "Tomato, chilli, brinjal, onion, garlic, cucurbits", "Good, especially through the nursery."],
           ["Field crops", "Maize, wheat, millets, cotton, groundnut, soybean, pulses, sugarcane", "Good on soils low in available phosphorus."],
           ["Plantation crops", "Coconut, arecanut, tea, coffee, spices", "Good, applied in the basin with compost."],
           ["Do not host mycorrhiza", "Cabbage, cauliflower, mustard, radish (cabbage family); beet, spinach", "Little or no benefit. Use PSB instead."]],
           ["Group", "Examples", "Response"]))]),
       ("How to apply mycorrhiza", [
         "<strong>Nursery:</strong> mix into the nursery soil or the media of pro-trays and poly bags before sowing. Seedlings go to the field already colonised.",
         "<strong>Seed:</strong> coat the seed or place it with the seed in the furrow.",
         "<strong>Field:</strong> place it close to the seed or the roots, not on the soil surface, because the fungus must touch a living root.",
         "<strong>Fruit trees:</strong> put it in the planting pit for new trees, and in the feeder-root zone under the canopy for older trees, with compost, then irrigate.",
         "<strong>Drip:</strong> a liquid mycorrhiza can go through a clean drip line.",
         "Follow the label dose. For your crop and area, ask our team on WhatsApp."]),
       ("What reduces the benefit", [
         "Very high phosphorus in the soil, or heavy DAP close to the roots: the plant then feeds the fungus less.",
         "Soil fungicides and fumigants applied at the same time.",
         "Long fallow or repeated cabbage-family crops, which leave few spores in the soil.",
         "Deep tillage every season, which breaks the fungal network.",
         "Product placed on the surface or far from the roots.",
         "A good partner is <a href=\"/guides/free-locked-phosphorus-in-soil\">freeing the phosphorus already locked in your soil</a> rather than adding more DAP."]),
       ("Mycorrhiza from Gujarat Bio Organics", [
         ("html", f"<p><a href=\"/products/immunity-mycorrhiza\">Immunity Mycorrhiza</a> is a liquid mycorrhiza for fruit trees, vegetables and field crops. For hard soil with poor roots, farmers often pair it with <a href=\"/products/immunity-granules\">Immunity Granules</a> in the soil. Send your crop and stage on {_WAL}. All biofertilizer types are explained in our <a href=\"/guides/biofertilizers\">biofertilizer guide</a>.</p>")]),
      ],
      faq=[("What is VAM fertilizer?", "VAM stands for vesicular arbuscular mycorrhiza: beneficial root fungi that extend the root system into the soil so the crop takes up more phosphorus, zinc and water."),
           ("Is mycorrhiza a fertilizer?", "It is a biofertilizer. It supplies no nutrients itself; it helps roots reach nutrients and water already in the soil."),
           ("Which crops should not get mycorrhiza?", "Cabbage-family crops such as cabbage, cauliflower, mustard and radish, and beet and spinach. They do not form the partnership."),
           ("When should I apply mycorrhiza?", "As early as possible: in the nursery, at sowing or at planting. For older fruit trees, apply in the feeder-root zone when new roots are active, with compost and irrigation."),
           ("Can mycorrhiza be used with chemical fertilizer?", "Yes, with a balanced dose. Very heavy phosphorus close to the roots reduces the benefit, and soil fungicides should not go on at the same time."),
           ("What is the difference between mycorrhiza and PSB?", "PSB are bacteria that release locked phosphorus with organic acids. Mycorrhiza is a fungus that extends the root's reach. They do different jobs and can be used together.")]),

 dict(slug="rhizobium-biofertilizer", date="2026-12-26", topic="biofertilizers",
      prods=["immunity-rhizobium", "immunity-pulses-special"],
      title="Rhizobium Biofertilizer: Crops, Seed Treatment and Nodules",
      h1="Rhizobium biofertilizer: crops, seed treatment and how to check the nodules",
      desc="Rhizobium forms nitrogen-fixing nodules on the roots of groundnut, soybean, chana, tur, moong and other legumes. Why the right group matters, how to treat seed, and how to check that nodules are working.",
      answer="Rhizobium is a bacterium that lives in small swellings, called nodules, on the roots of legumes such as groundnut, soybean, chana, tur, moong, urad and peas. Inside the nodule it fixes nitrogen from the air for the plant. Each legume needs its own group of Rhizobium, so use a product made for your crop, apply it to the seed just before sowing, and check the nodules about 30 to 45 days after sowing.",
      sections=[
       ("How Rhizobium works", [
         ("html", "<p>When a legume seed germinates, its root sends out signals. The right Rhizobium in the soil answers, enters the root hair and the plant builds a nodule around it. Inside the nodule the bacteria turn nitrogen from the air into ammonia and pass it to the plant. The plant pays with sugars.</p>"
                  "<p>That is why legumes can grow with little nitrogen fertilizer and leave some nitrogen in the soil for the next crop. It is also why a legume field where Rhizobium is missing, or where the wrong type is present, can look pale and hungry even in good soil.</p>")]),
       ("The right Rhizobium for the right legume", [
         ("html", "<p>Rhizobium strains work in groups. A strain that nodulates chana will not nodulate soybean. Make sure the pack names your crop.</p>" + _TT([
           ["Chickpea (chana)", "Chickpea group"], ["Soybean", "Soybean group (Bradyrhizobium)"], ["Groundnut, cowpea, moong, urad, tur", "Cowpea group (Bradyrhizobium)"],
           ["Pea, lentil (masoor)", "Pea group"], ["Beans (rajma)", "Bean group"], ["Berseem, lucerne and other fodder legumes", "Their own groups"]],
           ["Crop", "Rhizobium group"]) +
          '<p class="note">Fields that have grown the same legume for many years may already carry the right strain. Seed treatment still helps where nodules are few, after a long gap, on new land, or after flooding or drought.</p>')]),
       ("How to treat seed with Rhizobium", [
         ("html", "<ol><li>If the seed must be treated with a chemical fungicide or insecticide, do that first and let it dry.</li>"
                  "<li>Mix the Rhizobium with a little water, or a cooled jaggery solution that helps it stick.</li>"
                  "<li>Spread the seed in shade on a clean sheet, pour the mixture and mix gently by hand until every seed is coated. Do not break the seed coat of groundnut.</li>"
                  "<li>Dry in shade for 20 to 30 minutes. Never in the sun.</li>"
                  "<li>Sow the same day, into moist soil.</li></ol>"
                  "<p>Follow the dose on the label. A liquid Rhizobium can also be given as a soil drench along the row soon after sowing.</p>")]),
       ("How to check the nodules", [
         "About 30 to 45 days after sowing, dig out five plants with the soil around the roots. Do not pull them, or the nodules stay in the soil.",
         "Wash the roots gently in a bucket of water.",
         "Working nodules are firm and, when cut, pink or red inside. That colour comes from leghaemoglobin, a sign of active nitrogen fixation.",
         "White, green or brown nodules are not fixing much nitrogen. Very few nodules point to the wrong strain, a dry or waterlogged soil, or too much nitrogen fertilizer.",
         "Big nodules on the main root near the top are usually the most active."]),
       ("What helps nodulation", [
         "Enough phosphorus and molybdenum: both are needed to build and run nodules. See <a href=\"/micronutrients/molybdenum/molybdenum-legumes-nodules\">molybdenum and legume nodules</a>, and <a href=\"/micronutrients/cobalt/cobalt-rhizobium-nitrogen-fixation\">cobalt and Rhizobium</a>.",
         "A small starter dose of nitrogen only. Heavy urea makes the plant stop feeding the nodules.",
         "Moist, well-drained soil. Waterlogging and drought both cut nodules.",
         "Pair Rhizobium with <a href=\"/products/immunity-psb\">PSB</a> to free phosphorus for the nodules.",
         "Avoid mixing Rhizobium with copper or mercury seed treatments, which kill it."]),
       ("Rhizobium from Gujarat Bio Organics", [
         ("html", f"<p><a href=\"/products/immunity-rhizobium\">Immunity Rhizobium</a> is made for groundnut, soybean, chana, tur, moong and urad. Tell us your crop on {_WAL} so we send the right group. More on all types in our <a href=\"/guides/biofertilizers\">biofertilizer guide</a>.</p>")]),
      ],
      faq=[("What is Rhizobium biofertilizer?", "A biofertilizer carrying Rhizobium bacteria, which form nitrogen-fixing nodules on legume roots and supply the plant with nitrogen from the air."),
           ("Which crops need Rhizobium?", "Legumes: groundnut, soybean, chana, tur, moong, urad, peas, lentil, beans and fodder legumes. Each needs its own group."),
           ("Can I use Rhizobium on wheat or cotton?", "No. Rhizobium forms nodules only on legumes. For wheat, cotton and other non-legumes, use Azotobacter or Azospirillum."),
           ("Should legume crops get urea?", "Only a small starter dose, if your soil test calls for it. Heavy urea reduces nodulation and nitrogen fixation."),
           ("Why are the nodules white and not pink?", "White or green nodules are not fixing much nitrogen. Common causes are the wrong strain, very young plants, waterlogging, drought, low phosphorus or molybdenum, or heavy nitrogen."),
           ("Can Rhizobium be used with fungicide seed treatment?", "Yes, if the fungicide goes on first and dries. Never mix them together, and avoid copper and mercury seed treatments with Rhizobium.")]),

 dict(slug="psb-kmb-zsb-biofertilizers", date="2026-12-26", topic="biofertilizers",
      prods=["immunity-psb", "immunity-granules"],
      title="PSB, KMB and ZSB Biofertilizers: Uses and How to Apply",
      h1="PSB, KMB and ZSB: the biofertilizers that free phosphorus, potash and zinc in your soil",
      desc="Phosphate solubilising bacteria (PSB), potash mobilising bacteria (KMB or KSB) and zinc solubilising bacteria (ZSB): what each does, which soils need them, and how to apply them with compost.",
      answer="PSB, KMB and ZSB are bacteria that release nutrients your soil already holds but your crop cannot reach. PSB free phosphorus locked with calcium, iron or aluminium, KMB release potash held in soil minerals, and ZSB make locked zinc available. They do it mainly with organic acids. They suit all crops and work best applied with compost on soils that have received fertilizer for many years.",
      sections=[
       ("Why your soil has nutrients your crop cannot use", [
         ("html", "<p>Only a small part of the phosphorus in DAP or SSP is taken up by the crop in the year it is applied, often put at 15 to 25%. The rest stays in the soil, locked with calcium in alkaline and calcareous soils, or with iron and aluminium in acid soils. After decades of DAP, most old farms hold a large bank of this phosphorus. The same is true of potash held in soil minerals and zinc held in insoluble forms.</p>"
                  "<p>Solubilising bacteria release acids and other compounds around the root that dissolve part of these locked forms, so the root can take them up. The science of locked phosphorus is in <a href=\"/guides/free-locked-phosphorus-in-soil\">how to free locked phosphorus in soil</a>.</p>")]),
       ("What each one does", [
         ("html", _TT([
           ["PSB (phosphate solubilising bacteria)", "Phosphorus", "Bacillus and Pseudomonas species", "Old farms with heavy DAP use; calcareous and alkaline soils; poor root growth in early stages", "<a href=\"/products/immunity-psb\">Immunity PSB</a>"],
           ["PSF (phosphate solubilising fungi)", "Phosphorus", "Aspergillus and Penicillium species", "Same as PSB; fungi tolerate a wider pH", "<a href=\"/products/immunity-psf\">Immunity PSF</a>"],
           ["KMB or KSB (potash mobilising bacteria)", "Potash", "Frateuria aurantia and similar", "Potash-hungry crops: banana, potato, sugarcane, fruit trees; when MOP is short or costly", "<a href=\"/products/immunity-kmb\">Immunity KMB</a>"],
           ["ZSB (zinc solubilising bacteria)", "Zinc", "Bacillus and Pseudomonas species", "Paddy, wheat, maize and alkaline soils, where zinc deficiency is common", "<a href=\"/products/immunity-zsb\">Immunity ZSB</a>"]],
           ["Biofertilizer", "Nutrient", "Microbes", "Where it helps most", "GBO product"]))]),
       ("How to apply them", [
         "<strong>Soil, with compost:</strong> the most common way. Mix with well-decomposed FYM, compost or vermicompost, keep moist in shade overnight, and apply in the furrow or around the plant before irrigation.",
         "<strong>Seed treatment:</strong> PSB can be used on seed, alone or with Rhizobium or Azotobacter.",
         "<strong>Seedling root dip:</strong> for paddy, onion, chilli and other transplanted crops.",
         "<strong>Drip:</strong> liquid PSB, KMB and ZSB can go through a clean drip line.",
         "<strong>Fruit trees:</strong> in the feeder-root zone under the canopy, with compost, then irrigate.",
         "One product for all three nutrients: <a href=\"/products/immunity-npk-consortia\">Immunity NPK Consortia</a> carries nitrogen-fixing, phosphate-solubilising and potash-mobilising microbes together."]),
       ("What they cannot do", [
         "They cannot add phosphorus, potash or zinc that the soil does not have. On a very poor sandy soil they have little to release.",
         "They work slowly, over weeks, and best in a soil with organic matter and moisture.",
         "They will not correct a severe deficiency in a standing crop in time. For that, a direct nutrient source is needed. See <a href=\"/micronutrients/zinc/zinc-deficiency-symptoms-in-crops\">zinc deficiency symptoms</a> and <a href=\"/micronutrients/zinc/zinc-and-phosphorus-dap\">why heavy DAP can cause zinc deficiency</a>.",
         "They do not survive being mixed with fungicides, copper or strong fertilizers in the same tank."]),
       ("A sensible plan for an old farm", [
         ("html", "<p>Take a soil test first. If it shows medium or high phosphorus and you still see poor early roots, the phosphorus is likely locked: PSB with compost, and a lower DAP dose on a test plot, is a fair trial. If potash is medium and your crop is potash-hungry, add KMB. On alkaline soils with zinc deficiency signs, add ZSB. Compare with your usual practice on the next plot. See <a href=\"/guides/soil-health-card-how-to-read\">how to read a soil health card</a>.</p>"
                  f"<p>Send your soil test and crop on {_WAL} and our team will suggest a plan. More types in our <a href=\"/guides/biofertilizers\">biofertilizer guide</a>.</p>")]),
      ],
      faq=[("What does PSB fertilizer do?", "PSB (phosphate solubilising bacteria) release organic acids that dissolve part of the phosphorus locked in the soil, so the crop can take it up."),
           ("What is KMB bacteria?", "Potash mobilising bacteria, also called KSB. They release potash held in soil minerals and make it available to the crop."),
           ("What is ZSB?", "Zinc solubilising bacteria. They make zinc that is locked in the soil available to the crop, useful in paddy, wheat, maize and alkaline soils."),
           ("Can PSB replace DAP?", "Not by itself. On old farms with a large bank of locked phosphorus it can help you lower the DAP dose over time. Test it on one plot first."),
           ("Can PSB, KMB and ZSB be used together?", "Yes. They do different jobs and are often applied together with compost, or as one consortia product."),
           ("When should PSB be applied?", "At sowing or planting, as seed treatment or with compost in the furrow, and for fruit trees when new roots are active.")]),

 dict(slug="liquid-biofertilizer-and-how-to-apply", date="2026-12-26", topic="biofertilizers",
      prods=["immunity-npk-consortia", "immunity-gold"],
      title="Liquid vs Carrier Biofertilizer, NPK Consortia and How to Apply",
      h1="Liquid or carrier-based biofertilizer, NPK consortia, and how to apply them without killing the microbes",
      desc="The difference between liquid and carrier-based (powder) biofertilizers, what an NPK consortia is, and step-by-step seed treatment, root dip, soil and drip application, with what not to mix.",
      answer="Liquid and carrier-based biofertilizers carry the same kinds of microbes. Liquid forms usually keep longer and are easier to use through drip or as a drench; carrier-based powders are mixed with compost or used on seed. An NPK consortia puts nitrogen-fixing, phosphate-solubilising and potash-mobilising microbes in one pack. Whichever you use, keep it cool, never mix it in the same tank as fungicides or copper, and irrigate soon after applying.",
      sections=[
       ("Liquid vs carrier-based biofertilizer", [
         ("html", _TT([
           ["What it is", "Microbes in a liquid medium", "Microbes on a fine powder carrier such as lignite or talc"],
           ["Shelf life", "Usually longer", "Usually shorter"],
           ["Best for", "Drip, drench, seed and root dip", "Mixing with compost or FYM, seed treatment"],
           ["Handling", "Easy to measure and pour", "Needs mixing with water or compost"],
           ["Storage", "Cool and shaded", "Cool and shaded; keep the pack sealed"]],
           ["", "Liquid", "Carrier-based"]) +
          "<p>Both work if the microbe is the right one, the count is good, and you handle it well. Choose the form that suits how you apply: liquid if you have drip, carrier-based if you broadcast with compost.</p>")]),
       ("What an NPK consortia is", [
         ("html", "<p>A consortia is a mix of microbes in one product. An NPK consortia usually carries a nitrogen fixer such as <a href=\"/guides/azotobacter-biofertilizer\">Azotobacter</a>, a phosphorus solubiliser such as PSB and a potash mobiliser such as KMB. One product replaces three, it is simpler to apply, and the microbes do complementary jobs. For legumes you still need the right <a href=\"/guides/rhizobium-biofertilizer\">Rhizobium</a>, and for fruit trees you can add <a href=\"/guides/mycorrhiza-vam-biofertilizer\">mycorrhiza</a>.</p>"
                  "<p>Gujarat Bio Organics makes a liquid <a href=\"/products/immunity-npk-consortia\">Immunity NPK Consortia</a> and a carrier-based <a href=\"/products/immunity-consortia\">Immunity Consortia</a>.</p>")]),
       ("Seed treatment, step by step", [
         ("html", "<ol><li>Treat with any chemical fungicide or insecticide first, and let the seed dry. Order: fungicide, then insecticide, then biofertilizer last.</li>"
                  "<li>Mix the biofertilizer with a little water. A cooled jaggery solution helps it stick.</li>"
                  "<li>In shade, pour it over the seed on a clean sheet and mix gently until the seed is evenly coated.</li>"
                  "<li>Dry in shade, never in the sun.</li>"
                  "<li>Sow the same day into moist soil.</li></ol>")]),
       ("Root dip, soil and drip", [
         "<strong>Root dip:</strong> make a solution in a bucket or tray, dip the roots of the seedlings just before transplanting, and plant at once. Suits paddy, onion, chilli, tomato, brinjal and other transplanted crops.",
         "<strong>Soil with compost:</strong> mix the biofertilizer with well-decomposed FYM, compost or vermicompost, sprinkle water to keep it moist, cover and leave in shade overnight so the microbes multiply, then spread in the furrow, along the row or around the plant and irrigate.",
         "<strong>Drip:</strong> flush the line with clean water first. Do not inject acid, chlorine or chemicals in the same run. Inject the biofertilizer in the middle of the irrigation cycle and finish with clean water.",
         "<strong>Drench:</strong> pour the solution near the base of the plant into moist soil.",
         "<strong>Orchards:</strong> apply in the feeder-root zone at the edge of the canopy, not against the trunk."]),
       ("Do not do these", [
         "Do not mix a biofertilizer in the same tank as a fungicide, a copper product, a bactericide or strong fertilizer.",
         "Do not apply it in the hot midday sun or onto dry soil without irrigation.",
         "Do not keep the pack in a hot shop, vehicle or in sunlight, and do not use it after the expiry date.",
         "Do not keep the mixed solution for the next day. Mix only what you will use the same day.",
         "Keep a gap of a few days between a soil fungicide application and a soil biofertilizer application."]),
       ("Which biofertilizer to choose", [
         ("html", f"<p>See <a href=\"/guides/which-biofertilizers-to-use\">which biofertilizers to use, crop by crop</a>, and our <a href=\"/guides/biofertilizers\">biofertilizer guide</a> for all types. Send your crop, area and irrigation method on {_WAL} and our team will suggest the product and how to apply it.</p>")]),
      ],
      faq=[("Which is better, liquid or carrier-based biofertilizer?", "Neither is better in itself. Liquid usually keeps longer and suits drip and drench; carrier-based suits mixing with compost and broadcasting. Choose by how you apply."),
           ("What is NPK consortia?", "A biofertilizer that carries nitrogen-fixing, phosphate-solubilising and potash-mobilising microbes together in one pack."),
           ("Can biofertilizer be given through drip?", "Yes, liquid biofertilizers can. Flush the line first, inject in the middle of the cycle, finish with clean water, and do not run acid or chemicals in the same cycle."),
           ("Can I mix biofertilizer with jeevamrut or compost?", "Yes. Mixing with compost, FYM or vermicompost and keeping it moist in shade overnight is a good way to apply it."),
           ("What is the correct order of seed treatment?", "Fungicide first, then insecticide, then the biofertilizer last, each dried before the next. Never mix them together."),
           ("Can I keep mixed biofertilizer for the next day?", "No. Once mixed with water, use it the same day.")]),
]
