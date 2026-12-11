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
]

DEEP["/guides/humic-acid"] = dict(sources=[
    ("PIB: Regulation of Biostimulant Products under FCO, 1985 (9 September 2025)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2165081"),
    ("Canellas et al. (2015), Humic and fulvic acids as biostimulants in horticulture. Scientia Horticulturae 196:15-27", "https://doi.org/10.1016/j.scienta.2015.09.013"),
    ("Canellas et al. (2002), Humic acids from earthworm compost enhance root elongation in maize. Plant Physiology 130:1951-1957", "https://doi.org/10.1104/pp.007088"),
    ("du Jardin (2015), Plant biostimulants: definition, concept, main categories and regulation. Scientia Horticulturae 196:3-14", "https://orbi.uliege.be/bitstream/2268/187492/1/PduJardin2015_Plant-Biostimulants_InPress.pdf")])
