# Impact pages under /our-impact/ (Dec 2026). Rendered by build.py after the /our-impact hub.
# Rules: every world or India figure names its source with a link; GBO facts only as already public on this site
# or confirmed by Gafar; farmer results only as that farmer's own report, never a promise.

IMPACT_BELIEF = ("I strongly believe that every human being should have clean, green, healthy, tasty and nutritious food that is free of hazardous "
                 "chemical residues, and enough of it, irrespective of colour, gender, religion, caste or social status. At the same time, we must "
                 "give clean and fertile soil to our next generation, so that generations can grow their own food without compromising any of these.")

_SOFI = ("FAO: UN report on global hunger, The State of Food Security and Nutrition in the World 2026", "https://www.fao.org/newsroom/detail/un-report--global-hunger-levels-ease-for-third-consecutive-year-as-regional-disparities-persist/en")
_SOFI25 = ("WHO: Global hunger declines, but rises in Africa and western Asia (SOFI 2025)", "https://www.who.int/news/item/28-07-2025-global-hunger-declines-but-rises-in-africa-and-western-asia-un-report")
_SOILS = ("FAO: Soils are endangered, but the degradation can be rolled back (Status of the World's Soil Resources)", "https://www.fao.org/newsroom/detail/Soils-are-endangered-but-the-degradation-can-be-rolled-back/")
_IPCC = ("IPCC Special Report on Climate Change and Land (2019): headline statements", "https://www.ipcc.ch/site/assets/uploads/2019/11/Headline-statements_Final.pdf")
_ICAR = ("ICAR: Degraded and Wastelands of India (2010)", "https://icar.org.in/sites/default/files/inline-files/Degraded-and-Wastelands.pdf")
_NAAS = ("NAAS Policy Paper 117: Rehabilitation of 26 Mha degraded lands (2022)", "https://naas.org.in/Policy%20Papers/policy%20117.pdf")
_WHO = ("WHO fact sheet: Pesticide residues in food", "https://www.who.int/News-Room/Fact-Sheets/Detail/Pesticide-Residues-in-Food")
_LS = ("Lok Sabha, unstarred question 1288 (18 December 2018): pesticide residue monitoring", "https://eparlib.nic.in/bitstream/123456789/801720/1/AU1288.pdf")
_DAM = ("PIB: Cabinet approves the Digital Agriculture Mission (2 September 2024)", "https://pib.gov.in/PressReleasePage.aspx?PRID=2050966")

_FALGUNI = ('<p><strong>Falguniben Patel, sugarcane, Nani Chovisi (Navsari):</strong> she planted in October 2025 and used Immunity Granules, '
            '<a href="/products/immunity-sugarcane-special">Immunity Sugarcane Special</a> and Immunity Gold with our schedule. In her own report she kept urea '
            'at about 2 to 2.5 bags where farmers around her might use 3 or 4, and her leaves were still green at harvest. This is one farmer\'s experience, '
            'not a promise. More in <a href="/farmer-stories">farmer stories</a>.</p>')
_WA = '<p>Send a photo of your crop or soil on WhatsApp and our team will reply in Gujarati, Hindi or English.</p>'

IMPACT = [
 dict(slug="sustainability", card="Sustainability at Gujarat Bio Organics",
      title="Sustainability at Gujarat Bio Organics | Our Impact",
      h1="Sustainability at Gujarat Bio Organics",
      lead="How we make farm inputs that work with living soil, and what sustainable farming means on a real farm.",
      desc="What sustainability means at Gujarat Bio Organics: our own factory in Shihor, gentle extraction, approved biostimulants and biofertilizers, and the 5 Rs on the farm.",
      answer="For us, sustainable farming means growing enough good food this year without taking fertility away from next year. We make biostimulants and biofertilizers that work with soil life, at our own factory in Shihor, Bhavnagar, and we help farmers lower their dependence on hazardous chemicals step by step.",
      sections=[
        ("What sustainability means to us", [("html", "<p>Our founder's belief sums it up: clean, nutritious food for every person, and clean, fertile soil for the next generation. A farm is sustainable when it can keep doing both, season after season, and still pay the farmer.</p>")]),
        ("How we make our products", [("html", "<p>Everything we sell is made at our own <a href=\"/factory-and-rd\">factory in Shihor, Bhavnagar</a>. We extract humic substances and seaweed in-house without harsh chemicals, very high pH or heat, because the helpful substances in them are fragile. The same team that makes the formulas walks farmers' fields, so what we see on farms goes back into the formulas.</p>")]),
        ("What we make instead of hazardous inputs", [
          "Biostimulants: the Directorate of Agriculture, Government of Gujarat has issued us No Objection Certificates for 36 grades listed in Schedule VI of the Fertiliser Control Order.",
          "Biofertilizers: 11 types, from nitrogen fixers to phosphate, potash and zinc solubilisers and mycorrhiza.",
          "Immunity crop formulas for 20 crops, made around the problems growers of each crop brought to us.",
          ("html", "<p>See <a href=\"/quality\">quality and approvals</a> for the NOCs and how we check every batch.</p>")]),
        ("How a farmer can practise it", [("html", "<p>Sustainable farming is a set of habits more than a product. Our guide to <a href=\"/knowledge/sustainability\">sustainable farming and the 5 Rs</a> explains them: reduce what you do not need, reuse farm waste, recycle it into compost, rebuild soil life and rethink the plan for each field. A soil test every two or three years shows whether it is working.</p>")]),
      ],
      voice=_FALGUNI,
      faq=[("Is Gujarat Bio Organics an organic farming company?", "We are a manufacturer of biostimulants, biofertilizers and organic fertilizers. Farmers use our products in organic, natural and conventional farming; the choice of system is the farmer's."),
           ("Do I have to stop all chemical fertilizer at once?", "No. Most farmers we work with lower chemical fertilizer step by step while soil life recovers, guided by a soil test and by how the crop responds."),
           ("Where are your products made?", "At our own factory in Shihor, Bhavnagar, Gujarat.")],
      sources=[_SOILS]),

 dict(slug="ending-hunger", card="Ending hunger starts with soil",
      title="Ending Hunger Starts With Soil | Gujarat Bio Organics",
      h1="Ending hunger starts with soil",
      lead="Hundreds of millions of people still go hungry. More food has to come from the land we already farm, and that depends on soil.",
      desc="Why ending hunger depends on healthy soil: the latest UN figures on world hunger, and how Gujarat Bio Organics works with farmers to keep land productive.",
      answer="The UN's 2026 hunger report says 7.8 percent of the world's people, about 645 million, faced hunger in 2025. Most new food has to come from land that is already farmed, so keeping that soil fertile is one of the most practical ways to fight hunger.",
      sections=[
        ("The world picture", [("html", "<p>The State of Food Security and Nutrition in the World, published every year by FAO, IFAD, UNICEF, WFP and WHO, reports that <a href=\"https://www.fao.org/newsroom/detail/un-report--global-hunger-levels-ease-for-third-consecutive-year-as-regional-disparities-persist/en\" rel=\"noopener\">7.8 percent of the global population faced hunger in 2025</a>, down from 8.1 percent in 2024. That is still about 645 million people. In Asia alone the report counts about 292 million people facing hunger.</p>"
                                "<p>Ending hunger by 2030 is the second of the UN Sustainable Development Goals.</p>")]),
        ("Why soil decides how much food we grow", [("html", "<p>FAO's review of the world's soils found that <a href=\"https://www.fao.org/newsroom/detail/Soils-are-endangered-but-the-degradation-can-be-rolled-back/\" rel=\"noopener\">33 percent of land is moderately to highly degraded</a>, through erosion, salinisation, compaction, acidification and chemical pollution. Tired soil grows less food for more money. A farmer who has to spend more every season for the same harvest eventually stops farming that land well, and the food it could grow is lost.</p>")]),
        ("Our part", [("html", "<p>Since 2006 our team has worked on farms from the apple orchards of Kashmir to the coconut and cardamom farms of the south, across the 20 crops of the Immunity range. Many of our formulas began with growers who were no longer breaking even, such as sugarcane growers in South Gujarat whose land had grown sugarcane for about five decades. Our work is to help that same land keep producing, by rebuilding soil life and helping crops use nutrients well. The <a href=\"/our-impact#reach\">regions and crops we serve</a> are listed on our impact page.</p>")]),
        ("What a farmer can do", [
          "Test the soil before deciding doses, so money goes where the field needs it.",
          "Return crop residue and farm waste to the soil as compost instead of burning it.",
          "Use biofertilizers and biostimulants to help the crop use the nutrients already there.",
          ("html", "<p>Our <a href=\"/knowledge/soil-health\">soil health guide</a> explains each step.</p>")]),
      ],
      voice="",
      faq=[("How many people face hunger in the world?", "The UN's 2026 report says 7.8 percent of the world's population, about 645 million people, faced hunger in 2025."),
           ("How is soil linked to hunger?", "Most of our food is grown in soil. FAO finds a third of land moderately to highly degraded, and degraded land grows less food at higher cost."),
           ("Can one company end hunger?", "No. Our part is small and practical: helping farmers keep their land productive and their farming profitable.")],
      sources=[_SOFI, _SOFI25, _SOILS]),

 dict(slug="climate-change", card="Climate change and farming",
      title="Climate Change and Farming in India | Gujarat Bio Organics",
      h1="Climate change and farming",
      lead="Farmers are among the first to feel climate change, and soil is one of the best tools they have to cope with it.",
      desc="How climate change affects farming, how much of the world's emissions come from land and food, and why soil carbon and soil water matter to Indian farmers.",
      answer="The IPCC says climate change, including more frequent and intense extremes, has already harmed food security. Agriculture, forestry and other land use cause about 23 percent of human greenhouse gas emissions, and soil that holds more organic matter stores more carbon and more water for the crop.",
      sections=[
        ("How climate change reaches the farm", [("html", "<p>The IPCC's special report on climate change and land states that <a href=\"https://www.ipcc.ch/site/assets/uploads/2019/11/Headline-statements_Final.pdf\" rel=\"noopener\">climate change, including increases in frequency and intensity of extremes, has adversely impacted food security</a>. For a farmer this means heat at flowering, rain that comes too early, too late or all at once, and longer dry spells.</p>")]),
        ("Farming's share of emissions", [("html", "<p>The same report puts agriculture, forestry and other land use at <a href=\"https://www.ipcc.ch/site/assets/uploads/2019/11/Headline-statements_Final.pdf\" rel=\"noopener\">23 percent of total net human greenhouse gas emissions</a> (2007 to 2016), and 21 to 37 percent when the whole food system, including what happens before and after the farm, is counted. These activities account for about 81 percent of nitrous oxide emissions, a gas that comes mostly from soils given nitrogen fertilizer and manure.</p>")]),
        ("Soil as a store of carbon and water", [("html", "<p>The IPCC notes that reducing and reversing land degradation can increase carbon storage in soils and biomass. Soil rich in organic matter also holds more water, so the crop lasts longer between rains or irrigations. Our guide to <a href=\"/guides/soil-organic-carbon-why-low-how-to-raise\">soil organic carbon</a> explains why it is low in most Indian soils and how to raise it.</p>")]),
        ("Our part", [("html", "<p>Our biofertilizers and biostimulants help crops use nutrients more efficiently and support the soil life that builds organic matter. Many farmers we work with report using less chemical fertilizer, especially nitrogen, as their soil improves. We do not publish a carbon or emissions figure for our products because we have not measured one; when we do, it will be here with its method.</p>")]),
        ("What a farmer can do", [
          "Do not burn crop residue; mulch it or compost it.",
          "Match nitrogen to the soil test and the crop stage, instead of adding extra bags for safety.",
          "Add compost, farmyard manure or vermicompost to raise organic matter year by year.",
          "Keep soil covered in the hottest months to protect soil life and moisture."]),
      ],
      voice="",
      faq=[("How much of the world's greenhouse gas comes from farming?", "The IPCC puts agriculture, forestry and other land use at about 23 percent of total net human emissions, and the whole food system at 21 to 37 percent."),
           ("Can soil help against climate change?", "Yes. The IPCC notes that reversing land degradation increases carbon stored in soils, and soil with more organic matter also holds more water for crops."),
           ("Do your products reduce emissions?", "We have not measured an emissions figure for our products, so we do not claim one. Many farmers report using less nitrogen fertilizer as their soil improves.")],
      sources=[_IPCC]),

 dict(slug="soil-for-next-generation", card="Fertile soil for the next generation",
      title="Fertile Soil for the Next Generation | Gujarat Bio Organics",
      h1="Fertile soil for the next generation",
      lead="We farm on soil our grandparents handed to us. Our job is to hand it on in better shape.",
      desc="Why soil is a legacy: how much land is degraded in the world and in India, how South Gujarat's sugarcane soil led to our work, and what farmers can do.",
      answer="FAO finds a third of the world's land moderately to highly degraded, and Indian estimates of degraded land run from about 96 to 147 million hectares. Soil forms very slowly, so the fertility we lose in our lifetime is fertility our children will not have unless we rebuild it.",
      sections=[
        ("The world picture", [("html", "<p>FAO's Status of the World's Soil Resources found that <a href=\"https://www.fao.org/newsroom/detail/Soils-are-endangered-but-the-degradation-can-be-rolled-back/\" rel=\"noopener\">33 percent of land is moderately to highly degraded</a>, mainly by erosion, salinisation, compaction, acidification and chemical pollution. As FAO puts it, the degradation can be rolled back.</p>")]),
        ("The India picture", [("html", "<p>Estimates of degraded land in India run from about 96 million hectares (ISRO, 2011 to 2013) to 147 million hectares (NBSS&amp;LUP), and a harmonised ICAR figure is about 114 to 120 million hectares, mostly from water erosion. NAAS proposes restoring <a href=\"https://naas.org.in/Policy%20Papers/policy%20117.pdf\" rel=\"noopener\">26 million hectares by 2030</a>. Our guide on <a href=\"/guides/soil-degradation-in-india-how-much-and-what-kind\">soil degradation in India</a> shows who measured what.</p>")]),
        ("Where our work started", [("html", "<p>In South Gujarat we met sugarcane growers whose land had grown sugarcane for about five decades. The soil was exhausted, chemical use kept rising, and many growers were no longer breaking even. Working with them led to <a href=\"/products/immunity-sugarcane-special\">Immunity Sugarcane Special</a>, used with Immunity Granules and biofertilizers to bring life back to the soil. <a href=\"/our-story\">Our story</a> tells how the other crop formulas came the same way.</p>")]),
        ("How we help rebuild soil", [
          "Biofertilizers add helpful microbes that fix nitrogen and free up phosphorus, potash and zinc.",
          "Humic and fulvic substances and Immunity Granules support soil structure and the root zone.",
          "Our guides teach composting, mulching and soil testing, so the farmer owns the method."]),
        ("What a farmer can do", [
          ("html", "<p>Get a soil test and keep the report, so you can see organic carbon change over the years. Start <a href=\"/guides/how-to-start-composting\">composting</a>, keep residue on the field, rotate crops where you can, and cut back the chemical dose step by step as the soil responds.</p>")]),
      ],
      voice=_FALGUNI,
      faq=[("How much of the world's soil is degraded?", "FAO's Status of the World's Soil Resources found 33 percent of land moderately to highly degraded."),
           ("How much land is degraded in India?", "Estimates range from about 96 million hectares (ISRO) to 147 million hectares (NBSS&LUP); a harmonised ICAR figure is about 114 to 120 million hectares."),
           ("How do I know if my soil is improving?", "Test it every two or three years and compare organic carbon, and watch for softer soil, more earthworms and better water holding.")],
      sources=[_SOILS, _ICAR, _NAAS]),

 dict(slug="clean-food", card="Clean, residue-free food",
      title="Clean, Residue-Free Food: What We Stand For | GBO",
      h1="Clean, residue-free food: the agriculture we stand for",
      lead="Food should nourish the people who eat it and the soil that grows it. Here is what that means in practice, and what can honestly be claimed.",
      desc="What clean, residue-free food means, what India's pesticide residue monitoring has found, and how Gujarat Bio Organics helps farmers depend less on hazardous chemicals.",
      answer="Clean food means food grown with as few hazardous chemicals as possible, with any residues well within safe limits. Our aim is healthier crops on healthier soil, so farmers need fewer rescue sprays in the first place.",
      sections=[
        ("Why residues matter", [("html", "<p>The WHO notes that pesticides are potentially toxic to humans, and that large exposures can cause acute poisoning or long-term effects. To protect people who eat food, governments set <a href=\"https://www.who.int/News-Room/Fact-Sheets/Detail/Pesticide-Residues-in-Food\" rel=\"noopener\">maximum residue limits</a> based on safe lifetime intake.</p>")]),
        ("What India's monitoring has found", [("html", "<p>India tests food for pesticide residues under a national monitoring scheme. In a <a href=\"https://eparlib.nic.in/bitstream/123456789/801720/1/AU1288.pdf\" rel=\"noopener\">Lok Sabha answer on 18 December 2018</a>, the Ministry of Agriculture reported that 2,878 of 1,21,944 samples tested from 2012 to 2018, about 2.4 percent, were above the FSSAI limit. Most samples were within limits, but every sample above the limit is food someone may eat.</p>")]),
        ("Our approach since 2006", [
          "Field first: formulas come from problems we see on farms, one crop at a time.",
          "Healthier plants: biostimulants and biofertilizers help crops handle stress, so farmers report needing fewer rescue sprays.",
          "Approved inputs: 36 Schedule VI biostimulant grades and 11 biofertilizer types under NOCs from the Directorate of Agriculture, Gujarat.",
          ("html", "<p>See <a href=\"/quality\">quality and approvals</a> for how we check every batch.</p>")]),
        ("What we can and cannot claim", [("html", "<p>Our products are inputs for the soil and the crop; they do not remove residues already in food. Whether a harvest is residue-free depends on everything the farmer sprays, and only a laboratory test of the produce can show it. We do not call any harvest residue-free unless such a test says so.</p>")]),
      ],
      voice="",
      faq=[("Are your products pesticides?", "No. We make biostimulants, biofertilizers and organic fertilizers. They feed the soil and the crop; they are not pesticides."),
           ("Will using Immunity make my crop residue-free?", "Not by itself. Residues come from what is sprayed on the crop. Healthier crops may need fewer sprays, and only a lab test of the harvest can show it is residue-free."),
           ("How much Indian food is above pesticide limits?", "In a 2018 Lok Sabha answer, the government reported about 2.4 percent of 1,21,944 samples tested from 2012 to 2018 above the FSSAI limit.")],
      sources=[_WHO, _LS]),

 dict(slug="ai-in-farming", card="AI in farming at Gujarat Bio Organics",
      title="AI in Farming at Gujarat Bio Organics | Our Impact",
      h1="AI in farming at Gujarat Bio Organics",
      lead="Good crop advice should reach every farmer, in their own language, when they need it. That is what we use AI for.",
      desc="How Gujarat Bio Organics uses AI for farmers: the free mango orchard check, crop help on WhatsApp in Gujarati, and an AI orchard sprayer in development.",
      answer="We use AI to bring crop advice to farmers faster and in their own language, not to replace the people who know their fields. Our free mango orchard check is live, crop help on WhatsApp is answered by our team, and an AI orchard sprayer is in development.",
      sections=[
        ("Why AI matters for small farmers", [("html", "<p>Most farmers cannot wait days for an expert visit when a pest or a deficiency appears. A phone in the pocket can carry a photo to an expert in minutes. India's government is building the same foundations: the <a href=\"https://pib.gov.in/PressReleasePage.aspx?PRID=2050966\" rel=\"noopener\">Digital Agriculture Mission</a>, approved in September 2024 with an outlay of Rs 2,817 crore, includes farmer and crop registries, a decision support system that combines crop, soil and weather data, and detailed soil maps.</p>")]),
        ("What we have built", [
          ("html", "<p><strong>Free mango orchard check:</strong> on <a href=\"https://mangofarming.in/\" rel=\"noopener\">mangofarming.in</a> a grower answers a few questions about tree age, variety and what they see, and gets a plan for this month, in Gujarati, Hindi or English.</p>"),
          ("html", "<p><strong>Crop help on WhatsApp:</strong> farmers send a photo and a question and our team replies in Gujarati, Hindi or English. We are building AI help that answers common crop questions in Gujarati, with our team always behind it.</p>"),
          ("html", "<p><strong>AI orchard sprayer (in development):</strong> a sprayer that detects each tree and sprays only where the canopy is, to cut waste in mango, citrus, coconut, chikoo and apple orchards.</p>")]),
        ("The people behind the AI", [
          "Our rule for AI help: it never makes up a dose. If it does not have the right answer, it hands the farmer to our team.",
          "Product advice is given only for the farmer's own crop and stage, and results are always described as other farmers' own reports.",
          ("html", "<p>How we handle the messages and photos farmers send is set out in our <a href=\"/privacy-policy\">privacy policy</a>.</p>")]),
      ],
      voice="",
      faq=[("Is the mango orchard check free?", "Yes. It is free on mangofarming.in and works in Gujarati, Hindi and English."),
           ("Will a machine replace your field team?", "No. AI helps us answer faster; our team still answers on WhatsApp and visits fields."),
           ("When will the AI sprayer be available?", "It is in development. We will share it here when it is ready for farms.")],
      sources=[_DAM]),
]
