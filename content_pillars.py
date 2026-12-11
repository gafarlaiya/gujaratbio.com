# Phase 4 pillar guides (see seo-system/topical-map.md). Loaded by build.py after SERIES_GUIDES.
# Rules: no doses, no promises, no invented GBO figures, no competitor names, farmer language.
def _tb(head, rows):
    return ("html", '<div class="tablewrap"><table class="packs"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
def _p(t): return ("html", f"<p>{t}</p>")

PILLAR_GUIDES = [
 dict(slug="humic-acid", date="2026-12-11",
      title="Humic Acid for Plants: Uses, Benefits and How to Choose",
      h1="Humic acid for plants: what it is, uses, benefits and how to choose",
      desc="Humic acid explained for farmers: what it is, where it comes from, potassium vs sodium humate, what '98%' means, how to use it and its limits.",
      answer="Humic acid is the dark, stable part of decayed organic matter. Farmers use it to help soil hold nutrients and water and to support root growth. It is not a fertilizer. Results depend on the source, the soil and how well the crop is already fed and watered.",
      sections=[
       ("What is humic acid?", [
         _p("Humic acid is a natural material that forms when plants, animals and microbes decay in soil over a very long time. It is the dark colour you see in rich soil. Scientists group these materials as <em>humic substances</em> and split them into three parts by how they dissolve:"),
         _tb(["Part", "Dissolves in", "Where it is mostly used"],
             [["Humic acid", "Alkaline water, not in strong acid", "Soil application; works mainly in the soil"],
              ["Fulvic acid", "Water at any pH", "Drip and leaf spray, because it moves easily"],
              ["Humin", "Does not dissolve", "Stays in soil as stable organic matter"]]),
         _p("Humic and fulvic acids are listed as one of the nine biostimulant categories in India's Fertiliser (Control) Order, Schedule VI. They are not fertilizers: they do not supply meaningful nitrogen, phosphorus or potash. See <a href=\"/guides/what-are-biostimulants\">what are biostimulants</a> and <a href=\"/guides/humic-acid-and-root-zone-development\">how humic acid works at the root zone</a>.")]),
       ("What does humic acid do for plants?", [
         "In soil it can help hold nutrients near the roots so they are not washed out, and it can improve soil structure and water holding, especially in sandy and low-organic-matter soils.",
         "At the root, studies on crops such as maize report more side roots and better root growth at early stages.",
         "It can help the crop take up nutrients already in the soil, which is why growers use it alongside, not instead of, their fertilizer.",
         _p("An honest caution: trial results vary. Humic acid usually shows most on tired, low-organic-matter soils and when the rest of the crop programme is sound. It cannot fix a pest problem, a missing nutrient or a waterlogged field.")]),
       ("Where does humic acid come from?", [
         _tb(["Source", "What it is", "Note"],
             [["Leonardite", "Highly oxidised lignite (soft brown coal)", "The most common raw material for humic products"],
              ["Lignite and brown coal", "Younger coal-like material", "Content and quality vary by deposit"],
              ["Peat", "Partly decayed plant matter from wetlands", "Used in some products"],
              ["Compost and vermicompost", "Decomposed farm waste and manure", "Contains humic substances, but much less concentrated"]]),
         _p("No source is best on paper. Two products from the same raw material can behave differently because of how they are extracted and tested. Ask for a lab report, not only a source name.")]),
       ("Potassium humate vs sodium humate", [
         _p("Humic acid is not very soluble in water, so factories extract it with an alkali. With potassium hydroxide you get <strong>potassium humate</strong>. With sodium hydroxide you get <strong>sodium humate</strong>. Both are sold as black flakes, powder, granules or liquid."),
         _tb(["", "Potassium humate", "Sodium humate"],
             [["Extracted with", "Potassium hydroxide (KOH)", "Sodium hydroxide (NaOH)"],
              ["What it adds besides humic material", "Some potassium, which crops use", "Sodium, which crops do not need"],
              ["On saline or sodic soil", "Preferred choice", "Adds more sodium to a soil that already has too much; avoid"],
              ["Cost", "Usually higher", "Usually lower"],
              ["Good to ask", "Which alkali was used?", "Which alkali was used?"]]),
         _p("If your soil has a white salt crust or poor water drainage, read <a href=\"/guides/saline-soil-white-crust-salt-affected\">saline soil</a> and <a href=\"/guides/sodic-soil-gypsum-reclamation\">sodic soil</a> first, and choose the potassium form.")]),
       ("What does '98% humic acid' on a label mean?", [
         _p("The number on a bag is easy to misread. A label like \"98% humic acid\" or \"humic acid 98%\" may describe the dry powder, may include fulvic acid or other humic salts, or may not say how it was measured. It does not tell you how much active humic material reaches your field per acre, how much is water-soluble, or how much is ash, sand or moisture."),
         "Ask the supplier: is the percentage on a dry-matter basis, and by which test method?",
         "Ask for the percentage of humic acid and fulvic acid separately, and the water-soluble part.",
         "Ask for pH, moisture and ash, and for a recent lab report for the batch.",
         "Compare cost per acre of active humic material, not price per kilo of black powder. A black colour is not proof of quality."]),
       ("How and when growers use humic acid", [
         _tb(["Stage or situation", "How it is usually used", "Why"],
             [["Before sowing or planting", "Granules or powder mixed into the soil with compost or basal fertilizer, as the label says", "Gets it into the root zone early"],
              ["Drip-irrigated orchards and vegetables", "Soluble or liquid form through the drip line, as the label says", "Reaches the roots evenly with the water"],
              ["Tired, low-organic-matter soil", "Together with compost or manure", "Humic acid does not replace organic matter; see <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>"],
              ["After transplanting or a stress period", "Drench or drip, as the label says", "To support root recovery"]]),
         _p("Follow the label for amount and timing. We do not give a dose here because it depends on the product's strength, the soil and the crop. For field advice, <a href=\"/enquiry\">send us your crop, stage and soil</a>.")]),
       ("Can I mix humic acid with fertilizer or sprays?", [
         "Humic acid is commonly used along with fertilizer, because it is meant to support uptake, not replace nutrients.",
         "Strong acids and very hard water (high calcium or magnesium) can make humic material clump or settle out. In a small bucket, mix a little of each and wait 30 minutes before you mix a full tank.",
         "Do not mix more products into the tank than you need. When in doubt, apply separately."]),
       ("Humic acid: limits and disadvantages", [
         "It is not a fertilizer. A crop short of nitrogen, zinc or boron stays short of it.",
         "More is not better. Extra product costs money and gives no extra benefit once the soil and roots are supplied.",
         "Sodium-based products can add to a salt problem.",
         "Quality varies a lot. Cheap products can contain a lot of ash or very little active material.",
         "Do not expect an overnight change. Soil effects build over a few seasons."]),
       ("Humic acid for your crop", [
         _p("Growers use humic products across field and orchard crops. For crop-specific nutrition see <a href=\"/crops/mango\">mango</a>, <a href=\"/crops/sugarcane\">sugarcane</a>, <a href=\"/crops/potato\">potato</a>, <a href=\"/crops/banana\">banana</a> and <a href=\"/crops/vegetables\">vegetables</a>. If you are a business buyer, a blender or a brand owner looking for bulk humic material, see our business site: <a href=\"https://b2b.gujaratbio.com/humic-acid-manufacturer-india\">humic acid manufacturer in India</a>.")]),
      ],
      faq=[("What is humic acid in simple words?", "It is the dark, stable material formed when organic matter decays for a long time. Farmers use it to condition soil and support roots."),
           ("When should I apply humic acid?", "Most growers apply it at sowing or planting, or at early crop stages through the soil or drip line, as the product label says. It is also used after transplanting or after a stress period."),
           ("Which is better, NPK or humic acid?", "They do different jobs. NPK feeds the crop. Humic acid helps the soil and roots use nutrients. Humic acid does not replace NPK."),
           ("Can you apply too much humic acid?", "Extra product does not give extra benefit and adds cost. Follow the label for the amount and timing."),
           ("What are the disadvantages of humic acid?", "It is not a fertilizer, quality varies widely between products, sodium-based types can add to salt problems, and results are most visible on tired, low-organic-matter soils."),
           ("Can I mix humic acid with fertilizer?", "Usually yes with common fertilizers, but strong acids and very hard water can make it clump. Test a small amount in a bucket first."),
           ("Humic acid or fulvic acid: which should I use?", "Humic acid works mainly in the soil and suits basal use. Fulvic acid moves easily and suits drip and leaf use. Many products contain both. See our guide on fulvic acid for the difference."),
           ("Is humic acid allowed in India?", "Humic and fulvic acids are a listed biostimulant category in Schedule VI of the Fertiliser (Control) Order. Ask the supplier for proof that the product is listed, and check with your state agriculture department for any state rule.")]),
 dict(slug="biofertilizers", date="2026-12-11",
      title="Biofertilizers: Types, Uses, Benefits and How to Choose",
      h1="Biofertilizers: types, uses, benefits and how to choose",
      desc="Biofertilizers explained for farmers: what they are, the main types (Rhizobium, Azotobacter, PSB, KMB, mycorrhiza), how to apply them and why they fail.",
      answer="Biofertilizers are living microbes, such as bacteria and fungi, packed in a carrier or liquid. Applied to seed, roots or soil, they help the crop get nitrogen, phosphorus, potash, zinc or water. They are not manure and not chemical fertilizer. They work only if the microbes are alive and the soil suits them.",
      sections=[
       ("What is a biofertilizer?", [
         _p("A biofertilizer is a product that carries live, useful microbes. Once these settle around the seed, root or soil, they make nutrients available to the plant. Some pull nitrogen out of the air. Some free phosphorus, potash or zinc that is locked in the soil. Some fungi extend the root system so it reaches more water and phosphorus."),
         _p("Biofertilizers are different from the other things in the shop. <strong>Manure and compost</strong> feed the soil with organic matter and some nutrients. <strong>Chemical fertilizers</strong> supply nutrients directly. <strong>Biostimulants</strong> such as seaweed extract and humic acid are mostly non-living; see <a href=\"/guides/what-are-biostimulants\">what are biostimulants</a>. A biofertilizer is alive, so its quality depends on how many live cells are still in the packet.")]),
       ("Types of biofertilizers and what each one does", [
         _tb(["Biofertilizer", "What it does", "Usually suits"],
             [["Rhizobium", "Fixes nitrogen inside root nodules", "Pulses and groundnut (gram, tur, moong, urad, soybean)"],
              ["Azotobacter", "Fixes nitrogen around the roots", "Wheat, cotton, vegetables and many non-legumes"],
              ["Azospirillum", "Fixes nitrogen and supports root growth", "Maize, sorghum, millets, paddy"],
              ["Acetobacter", "Fixes nitrogen inside the plant", "Sugarcane"],
              ["PSB and PSF (phosphate solubilisers)", "Free phosphorus locked in the soil", "All crops"],
              ["KMB (potash mobiliser)", "Frees potash from soil minerals", "All crops"],
              ["ZSB (zinc solubiliser)", "Frees locked zinc", "All crops, especially on high pH soil"],
              ["Mycorrhiza", "Extends roots to reach water and phosphorus", "Fruit trees, vegetables and many field crops"],
              ["Consortia", "Several of the above in one product", "Where one product is easier than many"]]),
         _p("Go to the organism pages: <a href=\"/products/immunity-rhizobium\">Rhizobium</a>, <a href=\"/products/immunity-azotobacter\">Azotobacter</a>, <a href=\"/products/immunity-azospirillum\">Azospirillum</a>, <a href=\"/products/immunity-acetobacter\">Acetobacter</a>, <a href=\"/products/immunity-psb\">PSB</a>, <a href=\"/products/immunity-psf\">PSF</a>, <a href=\"/products/immunity-kmb\">KMB</a>, <a href=\"/products/immunity-zsb\">ZSB</a>, <a href=\"/products/immunity-mycorrhiza\">mycorrhiza</a>, <a href=\"/products/immunity-npk-consortia\">NPK consortia</a> and <a href=\"/products/immunity-consortia\">consortia</a>.")]),
       ("How to apply biofertilizers", [
         _tb(["Method", "How it is done", "Good to know"],
             [["Seed treatment", "Coat the seed just before sowing; sow within a few hours", "Keep away from fungicide-treated seed unless the label says it is safe"],
              ["Seedling root dip", "Dip the roots of transplants before planting", "Common for vegetables and paddy"],
              ["Soil application", "Mix with well-rotted compost or farmyard manure and place in the root zone", "Compost gives the microbes food"],
              ["Drip", "Some liquid products can go through drip", "Follow the label"]]),
         _p("Always follow the amount and method on the label. We do not give doses here because they depend on the product and its count.")]),
       ("Why biofertilizers sometimes fail", [
         "Old or badly stored product. Heat, sun and age kill the microbes. Buy from a shop that keeps packets cool and shaded, and check the manufacture and expiry dates.",
         "Mixed with chemical seed treatment or fungicide at the same time. Apply separately.",
         "Dry soil. Microbes need moisture to settle in.",
         "Soil with almost no organic matter, where they have nothing to live on. See <a href=\"/guides/soil-microbial-activity\">soil microbial activity</a>.",
         "Wrong match, such as Rhizobium on a crop that is not a legume.",
         "A nutrient the soil does not have. A phosphate solubiliser can release phosphorus that is in the soil; it cannot add zinc or boron that are missing."]),
       ("How to check a biofertilizer packet", [
         _p("Biofertilizer standards in India are set in Schedule III of the Fertiliser (Control) Order. For most bacterial products they ask for a minimum live count when the product is made, and they set lab tests for what each organism must do. These are lab tests, not a promise for your field. When you buy:"),
         "Look for the batch number, manufacture date and expiry date.",
         "Look for the live count printed on the packet, and ask how it is tested.",
         "Ask whether the product is approved under the Fertiliser (Control) Order, and for proof.",
         "Do not buy a packet that has sat in sunlight or a hot vehicle.",
         _p("Read more in <a href=\"/guides/biofertilizers-what-they-can-and-cannot-do\">what biofertilizers can and cannot do</a> and <a href=\"/guides/which-biofertilizers-to-use\">which biofertilizers to use</a>.")]),
       ("Biofertilizers in organic farming", [
         _p("Bacterial preparations are listed as permitted in India's organic standards (NPOP), but a certification body checks each commercial product before approval. If you are certified, ask your certifier first. See <a href=\"/guides/npop-allowed-restricted-prohibited-inputs\">NPOP allowed, restricted and prohibited inputs</a>.")]),
       ("What to expect", [
         "Biofertilizers support nutrient supply and root health over a season. They can let many growers reduce chemical fertilizer step by step.",
         "They do not replace all fertilizer at once. Results build over seasons, along with organic matter in the soil.",
         "Test your soil before you buy anything. See <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.",
         _p("We make biofertilizers in our own plant at GIDC Shihor, Bhavnagar, and hold Gujarat NOCs for 11 biofertiliser types. For a crop-wise suggestion, <a href=\"/enquiry\">send us your crop, stage and soil</a>.")]),
      ],
      faq=[("What are biofertilizers in simple words?", "They are living microbes in a packet or bottle. Used on seed, roots or soil, they help the crop get nitrogen, phosphorus, potash, zinc or water."),
           ("How do biofertilizers work?", "Some fix nitrogen from the air, some free phosphorus, potash or zinc locked in the soil, and some fungi extend the roots so they reach more water and nutrients."),
           ("What are the main types of biofertilizers?", "Nitrogen fixers (Rhizobium, Azotobacter, Azospirillum, Acetobacter), nutrient solubilisers (PSB, PSF, KMB, ZSB), root fungi (mycorrhiza), and consortia that combine several."),
           ("Are biofertilizers and manure the same?", "No. Manure and compost are organic matter that feed the soil. Biofertilizers are live microbes that are added in small amounts."),
           ("Which biofertilizer is best?", "There is no single best. Choose by crop and job: Rhizobium for pulses, Azotobacter or Azospirillum for cereals and vegetables, Acetobacter for sugarcane, PSB for phosphorus, KMB for potash, ZSB for zinc."),
           ("Can biofertilizers replace chemical fertilizers?", "Not fully and not at once. They help the crop use nutrients and can let many growers reduce chemical fertilizer step by step."),
           ("Why did my biofertilizer not work?", "Common reasons are an old or badly stored packet, mixing with fungicide, dry soil, soil with very little organic matter, or the wrong organism for the crop."),
           ("How should I store biofertilizers?", "Keep packets in a cool, shaded place, never in the sun or a hot vehicle, and use before the expiry date.")]),
 dict(slug="fulvic-acid", date="2026-12-11",
      title="Fulvic Acid for Plants: Humic vs Fulvic, Uses and Benefits",
      h1="Fulvic acid for plants: humic vs fulvic acid, uses and benefits",
      desc="Fulvic acid explained for farmers: how it differs from humic acid, where it is used (drip and leaf spray), what it can and cannot do, and how to choose.",
      answer="Fulvic acid is the smallest part of the humic family. It dissolves in water at any pH, so it moves easily through drip lines and into leaves. Growers use it to support roots and nutrient uptake. It is not a fertilizer, and results depend on the product, crop and soil.",
      sections=[
       ("What is fulvic acid?", [
         _p("Fulvic acid forms together with humic acid when organic matter decays in soil for a very long time. Scientists call the whole family <em>humic substances</em>. Fulvic acid is the part with the smallest molecules. Because it stays dissolved in water whether the water is acidic or alkaline, it is easy to put through a drip system or a sprayer."),
         _p("Fulvic acid is part of the humic and fulvic category in Schedule VI of India's Fertiliser (Control) Order. It is not a fertilizer, and it does not supply meaningful nitrogen, phosphorus or potash. See <a href=\"/guides/what-are-biostimulants\">what are biostimulants</a>.")]),
       ("Humic acid vs fulvic acid: the difference", [
         _tb(["", "Humic acid", "Fulvic acid"],
             [["Molecule size", "Larger", "Smaller"],
              ["Dissolves in", "Alkaline water; not in strong acid", "Water at any pH"],
              ["Mostly works", "In the soil, as a soil conditioner", "Moves easily; suits drip and leaf use"],
              ["Common use", "Basal: mixed in soil before or at sowing", "Drip, drench or foliar spray during the crop"],
              ["Speed", "Builds over seasons", "Faster to move, but not a quick fix"]]),
         _p("Many products contain both. Read the label to see how much of each. For the humic side, see <a href=\"/guides/humic-acid\">humic acid for plants</a> and <a href=\"/guides/humic-acid-and-root-zone-development\">humic acid and root-zone development</a>.")]),
       ("What does fulvic acid do for plants?", [
         "It can help roots take up nutrients, because its small molecules move easily to the root surface.",
         "Growers use it with micronutrients such as zinc and iron, because it can help keep them in a form the plant can use. Check the product label for what it is mixed with.",
         "It is used after transplanting or a stress period to support root recovery.",
         _p("An honest caution: studies report mixed results. It helps most when the crop is otherwise well fed and watered, and it cannot fix a pest problem, a missing nutrient or a waterlogged field.")]),
       ("Where growers use fulvic acid", [
         _tb(["Situation", "How it is usually used", "Note"],
             [["Drip-irrigated orchards and vegetables", "Through the drip line, as the label says", "Flush the line after use; follow the label"],
              ["Leaf spray", "In the sprayer tank, as the label says", "Test on a few plants first"],
              ["After transplanting", "Drench or drip", "To support root recovery"],
              ["With micronutrients", "As the product label says", "Do not mix extra products into the tank without a bucket test"]]),
         _p("Follow the label for the amount and timing. We do not give a dose here because it depends on the product's strength, the crop and the soil.")]),
       ("How to choose a fulvic acid product", [
         "Ask for the percentage of fulvic acid and of humic acid separately, and the test method used.",
         "Ask for the source and how it was extracted. Harsh extraction can damage the active compounds.",
         "Ask for pH, solubility and a recent lab report for the batch.",
         "Ask whether the product is listed under Schedule VI of the Fertiliser (Control) Order, and for proof.",
         "Compare cost per acre of active material, not price per litre or kilo.",
         "Beware of claims such as \"cures\" or \"doubles the yield\". No biostimulant can promise that."]),
       ("Limits of fulvic acid", [
         "It is not a fertilizer and does not replace NPK or micronutrients.",
         "Quality varies a lot between products.",
         "More is not better; extra product only adds cost.",
         "It is not a medicine. Fulvic acid sold as a human supplement is a separate matter and not covered here."]),
       ("Humic or fulvic acid: which should you use?", [
         _p("If you are applying to the soil before sowing or planting, humic acid is the usual choice. If you use drip or want a leaf spray, fulvic acid is easier to use. Many growers use a product with both. If your soil is tired and low in organic matter, add compost first; see <a href=\"/guides/compost-and-humic-acid\">compost and humic acid</a>."),
         _p("For a suggestion for your crop, <a href=\"/enquiry\">send us your crop, stage and soil</a>. For bulk material, see our business site: <a href=\"https://b2b.gujaratbio.com/humic-acid-manufacturer-india\">humic and fulvic acid manufacturer in India</a>.")]),
      ],
      faq=[("What is the difference between humic and fulvic acid?", "Both come from decayed organic matter. Humic acid has larger molecules and works mainly in the soil. Fulvic acid has smaller molecules, dissolves at any pH and moves easily, so it suits drip and leaf use."),
           ("What are the benefits of fulvic acid for plants?", "Growers use it to support root growth and nutrient uptake, and with micronutrients. Results vary with the product, crop and soil."),
           ("Can I use fulvic acid through drip?", "Yes, many fulvic products are made for drip. Follow the label, and test a small amount in a bucket with your water first."),
           ("Can I spray fulvic acid on leaves?", "Many products allow it. Follow the label and test on a few plants first."),
           ("Is fulvic acid a fertilizer?", "No. It does not supply meaningful nitrogen, phosphorus or potash. It is used with fertilizer, not in place of it."),
           ("Which is better, humic acid or fulvic acid?", "Neither is better in every case. Humic acid suits soil use before sowing. Fulvic acid suits drip and leaf use. Many products combine both."),
           ("What is the best source of fulvic acid?", "No source is best on paper. Leonardite, lignite and compost are common sources. Ask for a lab report and the extraction method, not only the source name."),
           ("Is fulvic acid allowed in India?", "Humic and fulvic acids are a listed biostimulant category in Schedule VI of the Fertiliser (Control) Order. Ask the supplier for proof of listing, and check with your state agriculture department for any state rule.")]),
 dict(slug="seaweed-extract-for-crops", date="2026-12-11",
      title="Seaweed Extract for Crops: Uses, Benefits and How to Choose",
      h1="Seaweed extract for crops: what it is, uses, benefits and how to choose",
      desc="Seaweed extract and seaweed fertilizer explained for farmers: types of seaweed, what is inside, when to spray, what it cannot do and how to check quality.",
      answer="Seaweed extract is a liquid or powder made from brown or red seaweed. It contains natural sugars, small amounts of plant-growth compounds and minerals. Growers use it to support roots, flowering, fruit set and stress tolerance. It is a biostimulant, not a fertilizer, and it does not replace NPK.",
      sections=[
       ("What is seaweed extract?", [
         _p("Seaweed extract is made by breaking seaweed down in water and separating the liquid from the solids. The result is sold as a liquid, a powder or flakes, and is also used in granules. People often call it \"seaweed fertilizer\", but it supplies very little nitrogen, phosphorus or potash. It is a <a href=\"/guides/what-are-biostimulants\">biostimulant</a>: it is used in small amounts to support how the plant grows and copes with stress."),
         _p("Botanical extracts, including seaweed extracts, are the first of the nine biostimulant categories in India's Fertiliser (Control) Order, Schedule VI.")]),
       ("Types of seaweed used in India", [
         _tb(["Seaweed", "Kind", "Notes"],
             [["Ascophyllum", "Brown seaweed", "Widely used in biostimulants worldwide"],
              ["Sargassum", "Brown seaweed", "A brown seaweed also used in biostimulants"],
              ["Kappaphycus", "Red seaweed", "Farmed along the coast, mainly as a source of carrageenan"]]),
         _p("No species is best on paper. Studies report benefits from all three in different crops. Choose by crop, stage, purpose and extraction method, and test on your own farm. Details: <a href=\"/articles/ascophyllum-sargassum-kappaphycus-difference\">Ascophyllum, Sargassum, Kappaphycus: what is the difference?</a>")]),
       ("What is inside a seaweed extract", [
         _tb(["Component", "What it is", "Why it matters"],
             [["Polysaccharides", "Seaweed sugars such as alginate, laminarin, fucoidan and carrageenan", "Reported to act as signals for defence and stress responses, and to help bind water"],
              ["Plant-growth substances", "Trace amounts of natural cytokinin-like and auxin-like compounds", "May influence root growth, cell division and flowering"],
              ["Osmolytes", "Betaines and similar protective molecules", "Help cells hold water under salt and drought stress"],
              ["Minerals", "Potassium, magnesium, calcium and trace elements in small amounts", "A small supporting supply, not a replacement for fertilizer"]]),
         _p("How the seaweed is extracted changes what ends up in the bottle. Mild, controlled extraction is generally preferred to harsh extraction with strong chemicals, very high pH or heat. Read more in <a href=\"/articles/mild-vs-harsh-seaweed-extraction\">mild vs harsh seaweed extraction</a> and <a href=\"/guides/seaweed-extracts-and-plant-physiology\">how seaweed extracts influence plant physiology</a>.")]),
       ("What seaweed extract does for crops", [
         "Studies report more root growth and more side roots in the early crop stages.",
         "It may help crops handle stress such as heat, cold, drought and salt when used before or during the stress.",
         "Growers use it at flowering and fruit set to support set and fruit quality in some crops.",
         _p("An honest caution: not every trial shows a benefit. Results vary with the seaweed, the amount, the crop, the soil and the weather. It works best on a crop that is already fed and watered well.")]),
       ("When growers use seaweed extract", [
         _tb(["Stage or problem", "Why it is considered", "How it is usually applied"],
             [["Early roots and transplanting", "To support rooting and recovery from shock", "Soil drench, drip or root dip, as the label says"],
              ["Vegetative growth", "To support growth and nutrient uptake", "Leaf spray or drip"],
              ["Flowering and fruit set", "To support flowering and set under stress", "Leaf spray at the right stage"],
              ["Before heat, cold, salt or dry spells", "To help the plant prepare for the stress", "Leaf spray or drip before the stress, where it can be predicted"]]),
         _p("Follow the label for amount and timing. We do not give a dose here. For stage-wise timing, read <a href=\"/articles/when-to-spray-seaweed-extract\">when to spray seaweed extract</a>.")]),
       ("Seaweed extract vs NPK: which is better?", [
         _p("They do different jobs. NPK feeds the crop; the crop needs it in kilograms per acre. Seaweed extract is used in small amounts to support roots and stress tolerance. Skipping NPK and relying on seaweed will not feed the crop. Using both is common.")]),
       ("How to check the quality of seaweed extract", [
         "Ask which seaweed species is used and how it is extracted.",
         "Ask for the concentration or dry-matter content and a recent lab report for the batch.",
         "Ask for proof that the product is listed under Schedule VI of the Fertiliser (Control) Order.",
         "Ask whether it can be mixed with the sprays and fertilizers you already use, and test a small amount in a bucket first.",
         "Ask how to store it and how long it keeps.",
         "Be careful of cheap powders sold only on a low price per kilo. Compare cost per acre of active material.",
         _p("Test it yourself: treat half of one uniform plot, leave the other half untreated with the same fertilizer and water, and compare roots after two to three weeks and the yield at the end of the season.")]),
       ("Limits and cautions", [
         "It is not a fertilizer, and it does not fix pests, diseases or waterlogging.",
         "More is not better. Follow the label, especially on seedlings and young plants.",
         "Products vary a lot in quality.",
         "Results build with good management; do not expect a miracle from one spray."]),
       ("Our seaweed extracts and where to buy in bulk", [
         _p("We make seaweed extracts in our own plant at GIDC Shihor, Bhavnagar, using mild in-house extraction. For crop and stage advice, <a href=\"/enquiry\">send us your crop, stage and soil</a>. For bulk liquid, granules or private label, see our business site: <a href=\"https://b2b.gujaratbio.com/seaweed-extract-manufacturer-india\">seaweed extract manufacturer in India</a>.")]),
      ],
      faq=[("What is seaweed extract in simple words?", "It is a liquid or powder made from seaweed. It carries natural sugars, small amounts of plant-growth compounds and minerals, and is used to support roots, flowering and stress tolerance."),
           ("Is seaweed extract a fertilizer?", "No. It supplies very little nitrogen, phosphorus or potash. It is a biostimulant used in small amounts alongside fertilizer."),
           ("Which plants like seaweed extract?", "Studies report benefits across many field, vegetable and fruit crops. The effect depends on the crop, stage and conditions, so test on your own farm."),
           ("How do I use seaweed extract?", "As a leaf spray, drip, drench or root dip at the stage on the label. Follow the amount and timing on the product label."),
           ("Which is better, NPK or seaweed extract?", "They do different jobs. NPK feeds the crop. Seaweed extract supports roots and stress tolerance. It does not replace NPK."),
           ("Which seaweed is best: Ascophyllum, Sargassum or Kappaphycus?", "No species is best on paper. Choose by crop, stage, purpose and extraction method, and test on your farm."),
           ("Can I mix seaweed extract with other sprays?", "Often yes, but not always. Check the label and test a small amount in a bucket first."),
           ("Is seaweed extract allowed in India?", "Seaweed extracts are in the botanical extracts category of Schedule VI of the Fertiliser (Control) Order. Ask the supplier for proof of listing, and check with your state agriculture department for any state rule.")]),
 dict(slug="organic-fertilizer", date="2026-12-11",
      title="Organic Fertilizer for Plants: Types, Uses and How to Choose",
      h1="Organic fertilizer for plants: types, uses and how to choose",
      desc="Organic fertilizer explained for farmers: manure, compost, vermicompost, oilcakes and green manure, how they differ from biofertilizers and biostimulants, and how to choose.",
      answer="Organic fertilizer is plant or animal material that feeds the soil and the crop as it breaks down. Manure, compost, vermicompost, oilcakes and green manure are common types. They release nutrients slowly and improve soil structure, but they hold fewer nutrients per kilo than chemical fertilizer, so quality and quantity matter.",
      sections=[
       ("What is organic fertilizer?", [
         _p("Organic fertilizer comes from living things: animal dung, crop residue, kitchen and farm waste, oil-seed cake, or plants grown to be ploughed in. Soil microbes break it down and release the nutrients over weeks or months. As it breaks down it also adds organic matter, which helps the soil hold water and nutrients."),
         _p("Many farmers use the word for several different things. This guide separates them so you can see what each one is for.")]),
       ("Types of organic fertilizer", [
         _tb(["Type", "What it is", "Good to know"],
             [["Farmyard manure (FYM)", "Cattle dung and urine mixed with bedding, rotted", "Use well-rotted manure; fresh manure can burn roots and carry weed seed"],
              ["Compost", "Farm and crop waste decomposed under controlled conditions", "See <a href=\"/guides/how-to-start-composting\">how to start composting</a>"],
              ["Vermicompost", "Waste digested by earthworms", "Usually finer and more even than FYM"],
              ["Oilcakes (neem, castor, groundnut)", "Press residue left after oil is taken out", "Add nutrients; neem cake may also help against some soil pests"],
              ["Poultry manure", "Droppings from poultry", "Strong; must be composted first"],
              ["Green manure", "Dhaincha, sunhemp or similar grown and ploughed in", "Adds organic matter and, for legumes, some nitrogen"],
              ["Bone meal and rock phosphate based products", "Phosphorus-rich organic sources", "Slow to release; work better in acid soil"]]),
         _p("Another group is sold as \"organic fertilizer\" in bags and bottles. These can be enriched manures, compost granules or liquid products. Check the label and the FCO approval; see below.")]),
       ("Organic fertilizer vs biofertilizer vs biostimulant", [
         _tb(["", "Organic fertilizer", "Biofertilizer", "Biostimulant"],
             [["What it is", "Manure, compost and similar material", "Live microbes", "Seaweed extract, humic acid, amino acids and similar"],
              ["What it does", "Feeds the soil and the crop; adds organic matter", "Helps the crop get nitrogen, phosphorus, potash or zinc", "Supports roots, uptake and stress tolerance"],
              ["How much is used", "Tonnes or large bags per acre", "Small packets", "Small amounts"],
              ["Read more", "This page", "<a href=\"/guides/biofertilizers\">Biofertilizers guide</a>", "<a href=\"/guides/what-are-biostimulants\">What are biostimulants</a>"]]),
         _p("They work best together: organic matter gives microbes food, microbes release nutrients, and biostimulants help the roots use them.")]),
       ("Benefits of organic fertilizer", [
         "It adds organic matter, which helps the soil hold water and nutrients and stay loose.",
         "It feeds soil life, which is part of how nutrients become available to the crop.",
         "It releases nutrients slowly, so there is less loss than from a single heavy dose of soluble fertilizer.",
         "It can help rebuild tired soil over several seasons. See <a href=\"/guides/soil-organic-carbon-why-low-how-to-raise\">why soil organic carbon is low and how to raise it</a>."]),
       ("Limits of organic fertilizer", [
         "Low nutrient content per kilo. Manure and compost carry far fewer nutrients than chemical fertilizer, so large quantities are needed for the same nutrient supply.",
         "Slow release. A crop with a short, heavy demand may still need a fast nutrient source at key stages.",
         "Variable quality. Raw or half-rotted material can harm seedlings and bring weeds, pests or disease.",
         "Not a complete answer. A specific shortage such as zinc or boron may need a targeted fix; see <a href=\"/guides/can-farm-inputs-fix-zinc-boron-molybdenum\">can compost and manure fix zinc, boron or molybdenum shortage?</a>"]),
       ("How to choose and use organic fertilizer", [
         "Use well-rotted material. Fresh dung is not ready.",
         "Mix it into the soil before sowing or planting, as part of land preparation.",
         "For packed products, ask for the FCO approval or registration number, the batch number and a lab report for nutrients and moisture.",
         "Compare cost per kilo of the nutrient you need, not price per bag.",
         "Do not use only organic fertilizer on a high-demand crop without checking the soil. Get a soil test first; see <a href=\"/guides/how-to-take-a-soil-sample\">how to take a soil sample</a>.",
         "If you want to cut chemical fertilizer, do it step by step; see <a href=\"/guides/reduce-chemical-fertilizer-without-yield-loss\">reduce chemical fertilizer without yield loss</a>."]),
       ("Organic fertilizer and organic certification", [
         _p("Products used on a certified organic farm must be allowed under India's organic standards, and a certification body decides on commercial products. Read <a href=\"/guides/npop-allowed-restricted-prohibited-inputs\">NPOP allowed, restricted and prohibited inputs</a> and <a href=\"/guides/organic-certification-india-npop-pgs-jaivik-bharat\">organic certification in India</a> before you buy.")]),
       ("Organic fertilizer for your crop", [
         _p("See crop-wise pages for <a href=\"/crops/vegetables\">vegetables</a>, <a href=\"/crops/mango\">mango</a>, <a href=\"/crops/sugarcane\">sugarcane</a> and <a href=\"/crops/cotton\">cotton</a>. For advice on your soil and crop, <a href=\"/enquiry\">send us your crop, stage and soil</a>. If you are looking for a bulk or contract manufacturer of organic fertilizer, see our business site: <a href=\"https://b2b.gujaratbio.com/\">b2b.gujaratbio.com</a>.")]),
      ],
      faq=[("What is organic fertilizer in simple words?", "It is plant or animal material, such as manure, compost, vermicompost or oilcake, that feeds the soil and the crop as it breaks down."),
           ("What are the types of organic fertilizer?", "Farmyard manure, compost, vermicompost, oilcakes, poultry manure, green manure, and bone meal or rock phosphate based products."),
           ("Is organic fertilizer better than chemical fertilizer?", "They do different things. Organic fertilizer builds the soil and releases nutrients slowly but carries fewer nutrients per kilo. Chemical fertilizer supplies nutrients quickly. Many growers use both and cut chemical fertilizer step by step."),
           ("Are organic fertilizer and biofertilizer the same?", "No. Organic fertilizer is material such as manure and compost. A biofertilizer is a packet of live microbes."),
           ("When should I apply organic fertilizer?", "Usually before sowing or planting, mixed into the soil as part of land preparation. Use well-rotted material."),
           ("Can fresh cow dung be used directly on crops?", "It is better not to. Fresh dung can burn roots and carry weed seed and disease. Let it rot or compost it first."),
           ("Can organic fertilizer replace NPK completely?", "On some crops and soils over several seasons it can cover much of the need, but the low nutrient content and slow release mean many crops still need extra nutrients at key stages. Test your soil."),
           ("How do I check an organic fertilizer product?", "Ask for the FCO approval or registration, the batch number and a lab report for nutrient content and moisture, and compare the cost per kilo of the nutrient.")]),
]

DEEP["/guides/humic-acid"] = dict(sources=[
    ("PIB: Regulation of Biostimulant Products under FCO, 1985 (9 September 2025)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2165081"),
    ("Canellas et al. (2015), Humic and fulvic acids as biostimulants in horticulture. Scientia Horticulturae 196:15-27", "https://doi.org/10.1016/j.scienta.2015.09.013"),
    ("Canellas et al. (2002), Humic acids from earthworm compost enhance root elongation in maize. Plant Physiology 130:1951-1957", "https://doi.org/10.1104/pp.007088"),
    ("du Jardin (2015), Plant biostimulants: definition, concept, main categories and regulation. Scientia Horticulturae 196:3-14", "https://orbi.uliege.be/bitstream/2268/187492/1/PduJardin2015_Plant-Biostimulants_InPress.pdf")])

DEEP["/guides/biofertilizers"] = dict(sources=[
    ("Department of Agriculture and Farmers Welfare, Fertiliser (Control) Order (Schedule III, biofertilizer standards)", "https://agriwelfare.gov.in/"),
    ("National Centre for Organic and Natural Farming, biofertilizers", "https://ncof.dacnet.nic.in/"),
    ("PIB: Regulation of Biostimulant Products under FCO, 1985 (9 September 2025)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2165081")])

DEEP["/guides/fulvic-acid"] = dict(sources=[
    ("PIB: Regulation of Biostimulant Products under FCO, 1985 (9 September 2025)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2165081"),
    ("Canellas et al. (2015), Humic and fulvic acids as biostimulants in horticulture. Scientia Horticulturae 196:15-27", "https://doi.org/10.1016/j.scienta.2015.09.013"),
    ("du Jardin (2015), Plant biostimulants: definition, concept, main categories and regulation. Scientia Horticulturae 196:3-14", "https://orbi.uliege.be/bitstream/2268/187492/1/PduJardin2015_Plant-Biostimulants_InPress.pdf")])

DEEP["/guides/seaweed-extract-for-crops"] = dict(sources=[
    ("PIB: Regulation of Biostimulant Products under FCO, 1985 (9 September 2025)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2165081"),
    ("du Jardin (2015), Plant biostimulants: definition, concept, main categories and regulation. Scientia Horticulturae 196:3-14", "https://orbi.uliege.be/bitstream/2268/187492/1/PduJardin2015_Plant-Biostimulants_InPress.pdf"),
    ("Yakhin et al. (2017), Biostimulants in plant science: a global perspective. Frontiers in Plant Science", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5266735")])

DEEP["/guides/organic-fertilizer"] = dict(sources=[
    ("Department of Agriculture and Farmers Welfare, Fertiliser (Control) Order", "https://agriwelfare.gov.in/"),
    ("National Centre for Organic and Natural Farming", "https://ncof.dacnet.nic.in/"),
    ("PIB: Regulation of Biostimulant Products under FCO, 1985 (9 September 2025)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2165081")])
