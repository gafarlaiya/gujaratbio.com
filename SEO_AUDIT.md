# SEO / AEO / GEO audit: www.gujaratbio.com

*Audit date: 13 Nov 2026. Repo: `gafarlaiya/gujaratbio.com` @ `a2f45f2`. Read-only: no site file was changed.*
*Re-run any time: `python3 seo-system/tools/audit.py` (raw data in `seo-system/reports/audit-data.json`).*

## How this site is built (read this first)

- **Every HTML page is generated.** `build.py` (plus `content_*.py`, `content_articles.json`, `seo_overrides.py`, and `i18n/` for Hindi and Gujarati) writes all 506 pages, `sitemap.xml`, `robots.txt` and `llms.txt`. **Never hand-edit the HTML files. The next build overwrites them.** All fixes below change the generator or the content files.
- **The Hindi and Gujarati pages drop out if any English string on them has no translation.** Any fix that adds *visible English text* (for example a "Last updated" line) needs a translation step, or those pages disappear from the site.
- **The build needs Python 3.12.** This Mac only has Python 3.9, so I couldn't test-build here. GitHub Actions uses 3.12.
- **Hosting:** Hostinger runs `server.js`, which auto-deploys from `main`.

## Overall verdict

The technical base is already strong. All 506 pages have a unique `<title>`, a meta description, exactly one H1 and a canonical tag. 447 pages carry EN/GU/HI hreflang. The JSON-LD is valid on every page. There are no broken internal links, no missing alt text, and no prices, NSOP claims or licence validity dates anywhere. `sitemap.xml`, `robots.txt` (which allows the AI crawlers) and `llms.txt` all exist. Contact details and "since 2006" are consistent everywhere.

The real problems are in three areas:
1. **Process.** A daily robot publishes up to 10 articles straight to the live site with no human approval. That breaks your new rules.
2. **Old imported articles.** 43 legacy articles carry unattributed yield and income claims, have no date, and 25 of them have titles that cut off with "...".
3. **AEO/GEO signals.** Most product, crop and micronutrient pages have no visible author, no "last updated" date, and no 40–60 word direct answer.

## Scorecard

| Check | Result | Pages affected |
|---|---|---|
| Missing `<title>` / description / H1 / canonical | ✅ none | 0 |
| Duplicate titles | ⚠️ | 5 (A5) |
| Titles cut off with "..." | ❌ | 25 (A2) |
| Titles > 65 chars (GU/HI) | ⚠️ | 9 (A3) |
| Descriptions > 160 chars (GU/HI) | ⚠️ | 52 (A4) |
| hreflang EN/GU/HI present | ✅ 447 · ⚠️ 59 without (A6; mostly English-only articles, which is acceptable) | 59 |
| Thin pages (< 300 words) | ⚠️ utility pages only, already accepted in `THIN-PAGES.md` | 22 (A7) |
| Orphan pages (no internal link in) | ⚠️ `404.html` (fine), `gu/sugarcane-meeting/index.html` | 2 |
| Broken internal links | ✅ none | 0 |
| Invalid JSON-LD | ✅ none | 0 |
| Organization schema | ⚠️ only on home + about (3 langs). Article `publisher` points to `#org`, which isn't defined on those pages | 500 |
| Article schema missing `datePublished`/`dateModified` | ❌ | 137 |
| FAQPage schema | ✅ 406 pages | — |
| Product schema | ℹ️ none, **on purpose** (`build.py:477`: no prices or reviews means Google flags it as invalid). I agree: keep it off | 111 |
| BreadcrumbList | ✅ 502 | — |
| Images without alt | ✅ none | 0 |
| Images > 300 KB | ⚠️ `assets/media/crop-tea-hero.webp` (355 KB), `assets/media/crop-mango-hero.webp` (336 KB) | 6 |
| sitemap.xml | ✅ 505 URLs · ⚠️ no hreflang alternates · ⚠️ `lastmod` = build day for every English page (Google learns to ignore it) · GU/HI URLs have no `lastmod` | — |
| robots.txt | ✅ allows Google, Bing and all major AI crawlers | — |
| llms.txt | ✅ exists, facts correct · ⚠️ no founder/author line, no "updated" date | — |
| AEO: 40–60 word answer box *or* question-H2 + 40–60 word answer | ❌ only 143 + 48 pages pass | 238 content pages fail (A8) |
| GEO: visible author (Gafar Laiya) | ❌ | 299 content pages (A9) |
| GEO: visible "last updated" | ❌ | ~330 pages |
| GEO: consistent company facts | ✅ phone `+91 99787 91167`, `sales@gujaratbio.com`, "since 2006", GIDC Shihor on every page | 0 |
| Prices / NSOP / NOC validity dates | ✅ none found | 0 |
| Yield/income % claims in own voice or unattributed | ❌ | 6 articles (H2) |

---

## HIGH (fix first)

### H1. A robot publishes up to 10 pages a day to the live site with no approval
- **Files:** `.github/workflows/gemini-autopub.yml`, `gemini/autopub.py`, `AUTOPUBLISH.md`
- **What happens:** Every day at 21:53 UTC (03:23 IST) GitHub Actions runs Gemini. It writes up to 10 articles, then runs `git add -A`, commits and pushes to `main`. Hostinger deploys straight away.
- **Why it's High:** This breaks two of your new rules: "Writer → QA → my approval → Publisher" and "max 3 new pages/day". Gemini's checks are automatic. No human sees a page before it goes live.
- **Fix (in the Step 2 diff):** Turn off the daily schedule, or keep it but have it push to a `drafts/…` branch instead of `main`, and set the default count to 3. A page goes live only when you merge it.

### H2. Old imported articles make claims your rules forbid
These 6 articles state yield or income gains in the site's own voice, or credit them to unnamed people:

| File | Problem sentence (shortened) |
|---|---|
| `articles/unlocking-profitability-the-power-of-compost-and-humic-acid/index.html` | "...reduce your chemical fertilizer application by 30-50% over time, without sacrificing yield." Own-voice promise. Its meta description is also hype ("unlocks your profits"). |
| `articles/sugarcane-production-in-india-current-scenario-and-way-ahead/index.html` | "Minimum 50% reduction in chemical fertilizers… 10% to 70% increase in production." Own-voice promise. |
| `articles/india-s-organic-market-is-growing-20-per-year/index.html` | "this farmer… experienced a 40% increase in income". Unnamed farmer, no source. |
| `articles/inside-the-lab-breakthroughs-in-biofertilizers-and-bio-pesticides/index.html` | "a cooperative of farmers in Punjab reported a remarkable 30% increase in wheat yields". No source. |
| `articles/eye-opening-statistics-on-organic-farming-in-india-you/index.html` | Several statistics ("80% of conventional yields", "up to 30% more organic carbon", "50% more species") with no sources linked. |
| `articles/maximizing-potato-tuber-production-understanding-causes-and-solutions/index.html` | "a study conducted in North America showed…". The study isn't named or linked. |

- **Source to edit:** the `body` of each slug in `content_articles.json`.
- **Fix:** Delete the sentences, or rewrite them with a named, opened source. Mark any fact we can't check `[VERIFY]` and keep it off the live site. Until then, set these 6 to `noindex`. All 43 legacy articles (A1) should get a QA pass, because they were written before the current rules.

### H3. Article schema has no dates on 137 pages, and most pages show no visible date
- **Files:** every page in A1 (43 legacy articles), plus `crops/*/index.html`, `crop-problems/*`, `knowledge/*` and `guides/*` (20 + 6 + 4 + 4 pages, ×3 languages for the first three).
- **Why:** Google and AI answer engines use `dateModified` to judge freshness, and pages with no date look stale.
- **Source:** `build.py:315` `article_ld()` adds dates only when the content has a `date` field.
- **Fix (in the Step 2 diff):** When no date is given, take it from git: first commit = published, latest commit = modified. `build.py` already does this for videos (`build.py:216`). This is invisible schema only, so the translation risk is low.

### H4. Organization schema only on the home and about pages
- **Files:** every page except `index.html`, `gu/index.html`, `hi/index.html` and `about/`.
- **Why:** 320 Article blocks say `"publisher": {"@id": ".../#org"}`, but `#org` isn't defined on those pages. AI engines read one page at a time, so the company facts (since 2006, Bhavnagar, CIN, address) are missing where they matter.
- **Source:** `build.py:229` `ld = [ORG] if path == "/" else []`
- **Fix (in the Step 2 diff):** Output the Organization block on every page. It adds about 1 KB per page.

### H5. 25 article titles are cut off with "..."
- **Files:** listed in A2, for example `articles/ai-meets-agriculture-can-data-driven-organic-farming-increase/index.html`.
- **Why:** A cut-off title in Google gets fewer clicks, and these titles don't state the question the page answers.
- **Source:** `seo_overrides.py` (`SEO` dict). Add a rewritten title and description for each.
- **Fix (in the Step 2 diff):** 25 new titles of 65 characters or less, plain and question-led, no hype. The 4 Hindi articles get Hindi titles.

### H6. Most product, crop and micronutrient pages lack the AEO/GEO basics
- **Files:** A8 (238 pages) and A9 (299 pages). The worst sections are `products/*` (111 pages: no visible author, no date, and only 12 have a 40–60 word answer), `micronutrients/*` (150), and `crops/*` (63).
- **Why:** Answer engines quote a short, direct answer under a question heading, and they prefer pages with a named author and a visible date.
- **Fix:** Add a standard byline ("By Gafar Laiya, founder · Last updated DD Mon YYYY") and one 40–60 word answer box to the product, crop and micronutrient templates in `build.py`. **This needs Hindi and Gujarati translations of the new strings in the same commit**, so it's a separate, guided step (not in the first diff).

## MEDIUM

- **M1. Sitemap.** Add `xhtml:link` hreflang alternates, and use real `lastmod` dates from git instead of the build day for everything. Source: `build.py:971` and `i18n/build_lang.py`.
- **M2. Duplicate titles.** `hi/products/index.html` has the English title (same as `products/index.html`). `products/immunity-psb`, `gu/products/immunity-psb` and `hi/products/immunity-psb` all share one English title. Fix in `i18n/tr/*.tsv` or the title string.
- **M3. Long GU/HI titles and descriptions.** 9 titles over 65 characters (A3) and 52 descriptions over 160 (A4). The English truncation in `render()` doesn't apply to translations. Add the same cap in `i18n/build_lang.py`.
- **M4. llms.txt.** Add a founder and author line, an "updated" date, the farmer-results policy (results are individual experiences, not promises), and the Plant Science Series. Source: `build.py:975`.
- **M5. Legacy articles have no FAQ block.** 39 English + 7 Hindi articles (most of A1). Add 3–5 FAQs each when they get their QA pass (H2).
- **M6. Heavy hero images.** Re-compress `assets/media/crop-tea-hero.webp` (355 KB) and `assets/media/crop-mango-hero.webp` (336 KB) to under 200 KB. Free tool: squoosh.app.

## LOW

- **L1.** `gu/sugarcane-meeting/index.html` is an orphan page that is still indexable. It's an event page: link it from `/gu` while the event is current, then set it to `noindex`.
- **L2.** `404.html` has `index,follow`. Use `noindex` (`build.py` `render("/404"…)`).
- **L3.** 7 Hindi articles live under `/articles/*-hindi` with no English twin. That's fine. Leave them as they are.
- **L4.** Utility pages under 300 words (A7: contact, terms, privacy, calculator, enquiry). That's correct for their purpose, as `THIN-PAGES.md` already notes. No action.
- **L5.** Product schema stays off on purpose (no prices, no reviews). If you ever want product rich results, the only rule-compliant route is real, consented farmer reviews. Don't add fake offers.

---

## Appendices: exact file lists

### A1. Legacy articles with no date (no datePublished/dateModified, no visible 'Updated') (43)

- `articles/ai-meets-agriculture-can-data-driven-organic-farming-increase/index.html`
- `articles/balanced-nutrition-in-agriculture-hindi/index.html`
- `articles/beyond-n-p-k-why-feeding-your-farm-chemicals/index.html`
- `articles/can-organic-farming-be-a-job-creator-in-rural/index.html`
- `articles/cotton-5-mistakes-hindi/index.html`
- `articles/debunking-the-myth-organic-farming-and-yields-the-truth/index.html`
- `articles/eye-opening-statistics-on-organic-farming-in-india-you/index.html`
- `articles/india-s-organic-market-is-growing-20-per-year/index.html`
- `articles/inside-the-lab-breakthroughs-in-biofertilizers-and-bio-pesticides/index.html`
- `articles/is-poor-soil-making-banana-farming-harder-than-it/index.html`
- `articles/is-your-fertilizer-a-waste-of-money/index.html`
- `articles/is-your-fertilizer-wasted-hindi/index.html`
- `articles/mastering-neem-optimal-dosage-timing-and-application-techniques-for/index.html`
- `articles/maximizing-potato-tuber-production-understanding-causes-and-solutions/index.html`
- `articles/npk-junk-food-compost-thali-hindi/index.html`
- `articles/organic-inputs-vs-chemicals-insights-from-5-years-of/index.html`
- `articles/right-fertilizer-not-more-hindi/index.html`
- `articles/soil-detox-slow-poison-hindi/index.html`
- `articles/soil-first-food-later-the-overlooked-link-between-soil/index.html`
- `articles/stop-creating-dead-zones-how-bio-stimulants-like-humic/index.html`
- `articles/sugarcane-planting-nutrition-hindi/index.html`
- `articles/sugarcane-production-in-india-current-scenario-and-way-ahead/index.html`
- `articles/the-adverse-effects-of-root-rot-in-apple-orchards/index.html`
- `articles/the-black-gold-masterclass-a-farmer-s-no-nonsense/index.html`
- `articles/the-cost-of-yield-how-chemical-farming-is-bankrupting/index.html`
- `articles/the-crucial-role-of-soil-in-agriculture-building-a/index.html`
- `articles/the-drought-proof-farm-how-your-compost-is-a/index.html`
- `articles/the-end-of-an-era-composting-as-your-only/index.html`
- `articles/the-failings-of-organic-policy-a-closer-look-at/index.html`
- `articles/the-functioning-power-of-neem-disabling-pests-with-plant/index.html`
- `articles/the-great-fertilizer-fallacy-rethinking-sustainable-farming-practices/index.html`
- `articles/the-heavy-burden-of-apple-root-rot-a-warning/index.html`
- `articles/the-hidden-universe-beneath-our-feet-the-importance-of/index.html`
- `articles/the-real-carbon-sink-how-organic-farms-could-save/index.html`
- `articles/the-real-cost-of-cheap-food-who-pays-for/index.html`
- `articles/the-silent-revolution-how-organic-farming-is-reshaping-global/index.html`
- `articles/traditional-wisdom-meets-modern-science-rediscovering-ancient-organic-practices/index.html`
- `articles/understanding-the-factors-affecting-banana-yield-nutrition-gaps-and/index.html`
- `articles/unlocking-plant-potential-the-role-of-bio-stimulants-in/index.html`
- `articles/unlocking-profitability-the-power-of-compost-and-humic-acid/index.html`
- `articles/unmasking-the-culprits-what-really-causes-apple-root-rot/index.html`
- `articles/what-s-really-in-your-food-hidden-residues-in/index.html`
- `articles/why-the-green-revolution-turned-brown-the-other-side/index.html`

### A2. Titles cut off with '...' (25)

- `articles/ai-meets-agriculture-can-data-driven-organic-farming-increase/index.html — AI Meets Agriculture: Can Data-Driven Organic Farming Increase...`
- `articles/cotton-5-mistakes-hindi/index.html — अपनी कपास की फसल को बर्बाद होने से बचाएं: 5 गलतियाँ जो हर...`
- `articles/debunking-the-myth-organic-farming-and-yields-the-truth/index.html — Debunking the Myth: Organic Farming and Yields – The Truth...`
- `articles/eye-opening-statistics-on-organic-farming-in-india-you/index.html — Eye-Opening Statistics on Organic Farming in India You Were...`
- `articles/india-s-organic-market-is-growing-20-per-year/index.html — India's Organic Market is Growing 20% Per Year — Are Farmers...`
- `articles/maximizing-potato-tuber-production-understanding-causes-and-solutions/index.html — Maximizing Potato Tuber Production: Understanding Causes and...`
- `articles/npk-junk-food-compost-thali-hindi/index.html — N-P-K का धोखा: क्यों रासायनिक खाद जंक फ़ूड है और कम्पोस्ट एक...`
- `articles/right-fertilizer-not-more-hindi/index.html — उर्वरक का भ्रम टूटा: ‘ज्यादा’ से नहीं, ‘सही’ से बढ़ेगी पैदावार...`
- `articles/soil-detox-slow-poison-hindi/index.html — ज़मीन में जमा हुआ 'धीमा ज़हर'...                          क्या...`
- `articles/soil-first-food-later-the-overlooked-link-between-soil/index.html — Soil First, Food Later: The Overlooked Link Between Soil...`
- `articles/stop-creating-dead-zones-how-bio-stimulants-like-humic/index.html — Stop Creating Dead Zones: How Bio-Stimulants Like Humic Acid &...`
- `articles/the-adverse-effects-of-root-rot-in-apple-orchards/index.html — The Adverse Effects of Root Rot in Apple Orchards: A...`
- `articles/the-black-gold-masterclass-a-farmer-s-no-nonsense/index.html — The Black Gold Masterclass: A Farmer’s No-Nonsense Guide to...`
- `articles/the-cost-of-yield-how-chemical-farming-is-bankrupting/index.html — The Cost of Yield: How Chemical Farming is Bankrupting Indian...`
- `articles/the-crucial-role-of-soil-in-agriculture-building-a/index.html — The Crucial Role of Soil in Agriculture: Building a...`
- `articles/the-drought-proof-farm-how-your-compost-is-a/index.html — The Drought-Proof Farm: How Your Compost is a 1.5 Lakh Litre...`
- `articles/the-end-of-an-era-composting-as-your-only/index.html — The End of an Era: Composting as Your Only Path to...`
- `articles/the-failings-of-organic-policy-a-closer-look-at/index.html — The Failings of Organic Policy: A Closer Look at India's...`
- `articles/the-great-fertilizer-fallacy-rethinking-sustainable-farming-practices/index.html — The Great Fertilizer Fallacy: Rethinking Sustainable Farming...`
- `articles/the-hidden-universe-beneath-our-feet-the-importance-of/index.html — The Hidden Universe Beneath Our Feet: The Importance of Soil...`
- `articles/the-silent-revolution-how-organic-farming-is-reshaping-global/index.html — The Silent Revolution: How Organic Farming is Reshaping Global...`
- `articles/traditional-wisdom-meets-modern-science-rediscovering-ancient-organic-practices/index.html — Traditional Wisdom Meets Modern Science: Rediscovering Ancient...`
- `articles/understanding-the-factors-affecting-banana-yield-nutrition-gaps-and/index.html — Understanding the Factors Affecting Banana Yield: Nutrition...`
- `articles/unlocking-plant-potential-the-role-of-bio-stimulants-in/index.html — Unlocking Plant Potential: The Role of Bio Stimulants in...`
- `articles/unlocking-profitability-the-power-of-compost-and-humic-acid/index.html — Unlocking Profitability: The Power of Compost and Humic Acid...`

### A3. Titles over 65 characters (9)

- `gu/articles/apple-leaf-fall-before-dormancy/index.html (70)`
- `gu/articles/mild-vs-harsh-seaweed-extraction/index.html (68)`
- `gu/crop-problems/citrus-dieback/index.html (69)`
- `gu/knowledge/soil-fertility/index.html (69)`
- `hi/articles/mild-vs-harsh-seaweed-extraction/index.html (72)`
- `hi/crop-problems/citrus-dieback/index.html (70)`
- `hi/micronutrients/cobalt/cobalt-rhizobium-nitrogen-fixation/index.html (66)`
- `hi/micronutrients/iron/iron-chlorosis-calcareous-soil/index.html (72)`
- `hi/micronutrients/nickel/nickel-and-urea/index.html (68)`

### A4. Meta descriptions over 160 characters (build.py truncates with '...') (52)

- `gu/articles/grapes-after-october-pruning-first-45-days/index.html (174)`
- `gu/crop-problems/index.html (162)`
- `gu/crops/coconut/index.html (163)`
- `gu/crops/groundnut/index.html (165)`
- `gu/crops/index.html (163)`
- `gu/micronutrients/calcium/calcium-disorders-when-soil-has-calcium/index.html (175)`
- `gu/micronutrients/deficiency-symptoms/index.html (162)`
- `gu/our-websites/index.html (167)`
- `gu/plant-science-series/index.html (162)`
- `gu/products/immunity-mungfali-special/index.html (161)`
- `gu/products/immunity-mycorrhiza/index.html (162)`
- `gu/products/immunity-npk-consortia/index.html (182)`
- `gu/products/immunity-spices-mix/index.html (163)`
- `gu/products/immunity-sugarcane-special/index.html (163)`
- `gu/products/immunity-vegetable-special/index.html (162)`
- `gu/shipping-and-returns/index.html (168)`
- `gu/terms/index.html (168)`
- `hi/articles/grapes-after-october-pruning-first-45-days/index.html (165)`
- `hi/crops/citrus/index.html (163)`
- `hi/crops/coconut/index.html (184)`
- `hi/crops/groundnut/index.html (164)`
- `hi/micronutrients/boron/index.html (174)`
- `hi/micronutrients/calcium/calcium-disorders-when-soil-has-calcium/index.html (176)`
- `hi/micronutrients/calcium/index.html (177)`
- `hi/micronutrients/chlorine/index.html (176)`
- `hi/micronutrients/cobalt/index.html (176)`
- `hi/micronutrients/copper/index.html (173)`
- `hi/micronutrients/guides/index.html (161)`
- `hi/micronutrients/guides/why-more-urea-does-not-fix-yellow-leaves/index.html (161)`
- `hi/micronutrients/iron/index.html (173)`
- `hi/micronutrients/magnesium/index.html (179)`
- `hi/micronutrients/magnesium/potash-magnesium-calcium-balance/index.html (166)`
- `hi/micronutrients/manganese/index.html (176)`
- `hi/micronutrients/molybdenum/index.html (179)`
- `hi/micronutrients/molybdenum/molybdenum-legumes-nodules/index.html (166)`
- `hi/micronutrients/nickel/index.html (173)`
- `hi/micronutrients/nutrient-interactions/index.html (164)`
- `hi/micronutrients/silicon/index.html (176)`
- `hi/micronutrients/sulphur/index.html (174)`
- `hi/micronutrients/zinc/index.html (173)`
- `hi/our-websites/index.html (170)`
- `hi/privacy-policy/index.html (165)`
- `hi/products/immunity-apple-special/index.html (165)`
- `hi/products/immunity-finisher/index.html (162)`
- `hi/products/immunity-gold/index.html (164)`
- `hi/products/immunity-granules/index.html (174)`
- `hi/products/immunity-mycorrhiza/index.html (167)`
- `hi/products/immunity-npk-consortia/index.html (188)`
- `hi/products/immunity-spices-mix/index.html (164)`
- `hi/products/immunity-vegetable-special/index.html (166)`
- `hi/shipping-and-returns/index.html (173)`
- `hi/terms/index.html (177)`

### A5. Duplicate titles (5)

- `gu/products/immunity-psb/index.html — Immunity PSB (Phosphate Solubilising Bacteria) | GBO`
- `hi/products/immunity-psb/index.html — Immunity PSB (Phosphate Solubilising Bacteria) | GBO`
- `hi/products/index.html — Immunity Products: 36 Crop Formulas & Biofertilizers | GBO`
- `products/immunity-psb/index.html — Immunity PSB (Phosphate Solubilising Bacteria) | GBO`
- `products/index.html — Immunity Products: 36 Crop Formulas & Biofertilizers | GBO`

### A6. Pages without hreflang (59)

- `404.html`
- `articles/ai-meets-agriculture-can-data-driven-organic-farming-increase/index.html`
- `articles/balanced-nutrition-in-agriculture-hindi/index.html`
- `articles/beyond-n-p-k-why-feeding-your-farm-chemicals/index.html`
- `articles/can-organic-farming-be-a-job-creator-in-rural/index.html`
- `articles/cotton-5-mistakes-hindi/index.html`
- `articles/debunking-the-myth-organic-farming-and-yields-the-truth/index.html`
- `articles/eye-opening-statistics-on-organic-farming-in-india-you/index.html`
- `articles/index.html`
- `articles/india-s-organic-market-is-growing-20-per-year/index.html`
- `articles/inside-the-lab-breakthroughs-in-biofertilizers-and-bio-pesticides/index.html`
- `articles/is-poor-soil-making-banana-farming-harder-than-it/index.html`
- `articles/is-your-fertilizer-a-waste-of-money/index.html`
- `articles/is-your-fertilizer-wasted-hindi/index.html`
- `articles/mastering-neem-optimal-dosage-timing-and-application-techniques-for/index.html`
- `articles/maximizing-potato-tuber-production-understanding-causes-and-solutions/index.html`
- `articles/npk-junk-food-compost-thali-hindi/index.html`
- `articles/organic-inputs-vs-chemicals-insights-from-5-years-of/index.html`
- `articles/right-fertilizer-not-more-hindi/index.html`
- `articles/soil-detox-slow-poison-hindi/index.html`
- `articles/soil-first-food-later-the-overlooked-link-between-soil/index.html`
- `articles/stop-creating-dead-zones-how-bio-stimulants-like-humic/index.html`
- `articles/sugarcane-planting-nutrition-hindi/index.html`
- `articles/sugarcane-production-in-india-current-scenario-and-way-ahead/index.html`
- `articles/the-adverse-effects-of-root-rot-in-apple-orchards/index.html`
- `articles/the-black-gold-masterclass-a-farmer-s-no-nonsense/index.html`
- `articles/the-cost-of-yield-how-chemical-farming-is-bankrupting/index.html`
- `articles/the-crucial-role-of-soil-in-agriculture-building-a/index.html`
- `articles/the-drought-proof-farm-how-your-compost-is-a/index.html`
- `articles/the-end-of-an-era-composting-as-your-only/index.html`
- `articles/the-failings-of-organic-policy-a-closer-look-at/index.html`
- `articles/the-functioning-power-of-neem-disabling-pests-with-plant/index.html`
- `articles/the-great-fertilizer-fallacy-rethinking-sustainable-farming-practices/index.html`
- `articles/the-heavy-burden-of-apple-root-rot-a-warning/index.html`
- `articles/the-hidden-universe-beneath-our-feet-the-importance-of/index.html`
- `articles/the-real-carbon-sink-how-organic-farms-could-save/index.html`
- `articles/the-real-cost-of-cheap-food-who-pays-for/index.html`
- `articles/the-silent-revolution-how-organic-farming-is-reshaping-global/index.html`
- `articles/topic/organic/index.html`
- `articles/topic/soil/index.html`
- `articles/traditional-wisdom-meets-modern-science-rediscovering-ancient-organic-practices/index.html`
- `articles/understanding-the-factors-affecting-banana-yield-nutrition-gaps-and/index.html`
- `articles/unlocking-plant-potential-the-role-of-bio-stimulants-in/index.html`
- `articles/unlocking-profitability-the-power-of-compost-and-humic-acid/index.html`
- `articles/unmasking-the-culprits-what-really-causes-apple-root-rot/index.html`
- `articles/what-s-really-in-your-food-hidden-residues-in/index.html`
- `articles/why-the-green-revolution-turned-brown-the-other-side/index.html`
- `guides/auxin-master-regulator-of-growth/index.html`
- `guides/biostimulants-for-salinity-and-drought-stress/index.html`
- `guides/compost-and-humic-acid/index.html`
- `guides/gravitropism-and-root-growth/index.html`
- `guides/how-to-take-a-soil-sample/index.html`
- `guides/humic-acid-and-root-zone-development/index.html`
- `guides/index.html`
- `guides/protein-hydrolysates-and-nutrient-use-efficiency/index.html`
- `guides/seaweed-extracts-and-plant-physiology/index.html`
- `guides/what-are-biostimulants/index.html`
- `guides/why-yields-fall-on-old-land/index.html`
- `sugarcane-meeting/index.html`

### A7. Thin pages (<300 words in <main>) (22)

- `404.html (194 words)`
- `contact/index.html (99 words)`
- `enquiry/index.html (280 words)`
- `gu/contact/index.html (105 words)`
- `gu/enquiry/index.html (285 words)`
- `gu/our-websites/index.html (125 words)`
- `gu/privacy-policy/index.html (165 words)`
- `gu/shipping-and-returns/index.html (144 words)`
- `gu/terms/index.html (182 words)`
- `gu/tools/fertilizer-dose-calculator/index.html (203 words)`
- `hi/contact/index.html (112 words)`
- `hi/our-websites/index.html (137 words)`
- `hi/privacy-policy/index.html (181 words)`
- `hi/shipping-and-returns/index.html (156 words)`
- `hi/terms/index.html (202 words)`
- `hi/tools/fertilizer-dose-calculator/index.html (228 words)`
- `our-websites/index.html (122 words)`
- `privacy-policy/index.html (156 words)`
- `shipping-and-returns/index.html (143 words)`
- `sugarcane-meeting/index.html (267 words)`
- `terms/index.html (182 words)`
- `tools/fertilizer-dose-calculator/index.html (218 words)`

### A8. Pages with no 40–60 word answer box and no question-H2 + 40–60 word answer (content pages only) (238)

- `articles/ai-meets-agriculture-can-data-driven-organic-farming-increase/index.html (answer box 0 words)`
- `articles/balanced-nutrition-in-agriculture-hindi/index.html (answer box 0 words)`
- `articles/beyond-n-p-k-why-feeding-your-farm-chemicals/index.html (answer box 0 words)`
- `articles/can-organic-farming-be-a-job-creator-in-rural/index.html (answer box 0 words)`
- `articles/cotton-5-mistakes-hindi/index.html (answer box 0 words)`
- `articles/debunking-the-myth-organic-farming-and-yields-the-truth/index.html (answer box 0 words)`
- `articles/eye-opening-statistics-on-organic-farming-in-india-you/index.html (answer box 0 words)`
- `articles/india-s-organic-market-is-growing-20-per-year/index.html (answer box 0 words)`
- `articles/inside-the-lab-breakthroughs-in-biofertilizers-and-bio-pesticides/index.html (answer box 0 words)`
- `articles/is-poor-soil-making-banana-farming-harder-than-it/index.html (answer box 0 words)`
- `articles/is-your-fertilizer-a-waste-of-money/index.html (answer box 0 words)`
- `articles/is-your-fertilizer-wasted-hindi/index.html (answer box 0 words)`
- `articles/mastering-neem-optimal-dosage-timing-and-application-techniques-for/index.html (answer box 0 words)`
- `articles/maximizing-potato-tuber-production-understanding-causes-and-solutions/index.html (answer box 0 words)`
- `articles/npk-junk-food-compost-thali-hindi/index.html (answer box 0 words)`
- `articles/organic-inputs-vs-chemicals-insights-from-5-years-of/index.html (answer box 0 words)`
- `articles/right-fertilizer-not-more-hindi/index.html (answer box 0 words)`
- `articles/soil-detox-slow-poison-hindi/index.html (answer box 0 words)`
- `articles/soil-first-food-later-the-overlooked-link-between-soil/index.html (answer box 0 words)`
- `articles/stop-creating-dead-zones-how-bio-stimulants-like-humic/index.html (answer box 0 words)`
- `articles/sugarcane-planting-nutrition-hindi/index.html (answer box 0 words)`
- `articles/sugarcane-production-in-india-current-scenario-and-way-ahead/index.html (answer box 0 words)`
- `articles/the-adverse-effects-of-root-rot-in-apple-orchards/index.html (answer box 0 words)`
- `articles/the-black-gold-masterclass-a-farmer-s-no-nonsense/index.html (answer box 0 words)`
- `articles/the-cost-of-yield-how-chemical-farming-is-bankrupting/index.html (answer box 0 words)`
- `articles/the-crucial-role-of-soil-in-agriculture-building-a/index.html (answer box 0 words)`
- `articles/the-drought-proof-farm-how-your-compost-is-a/index.html (answer box 0 words)`
- `articles/the-end-of-an-era-composting-as-your-only/index.html (answer box 0 words)`
- `articles/the-failings-of-organic-policy-a-closer-look-at/index.html (answer box 0 words)`
- `articles/the-functioning-power-of-neem-disabling-pests-with-plant/index.html (answer box 0 words)`
- `articles/the-great-fertilizer-fallacy-rethinking-sustainable-farming-practices/index.html (answer box 0 words)`
- `articles/the-heavy-burden-of-apple-root-rot-a-warning/index.html (answer box 0 words)`
- `articles/the-hidden-universe-beneath-our-feet-the-importance-of/index.html (answer box 0 words)`
- `articles/the-real-carbon-sink-how-organic-farms-could-save/index.html (answer box 0 words)`
- `articles/the-real-cost-of-cheap-food-who-pays-for/index.html (answer box 0 words)`
- `articles/the-silent-revolution-how-organic-farming-is-reshaping-global/index.html (answer box 0 words)`
- `articles/traditional-wisdom-meets-modern-science-rediscovering-ancient-organic-practices/index.html (answer box 0 words)`
- `articles/understanding-the-factors-affecting-banana-yield-nutrition-gaps-and/index.html (answer box 0 words)`
- `articles/unlocking-plant-potential-the-role-of-bio-stimulants-in/index.html (answer box 0 words)`
- `articles/unlocking-profitability-the-power-of-compost-and-humic-acid/index.html (answer box 0 words)`
- `articles/unmasking-the-culprits-what-really-causes-apple-root-rot/index.html (answer box 0 words)`
- `articles/what-s-really-in-your-food-hidden-residues-in/index.html (answer box 0 words)`
- `articles/why-the-green-revolution-turned-brown-the-other-side/index.html (answer box 0 words)`
- `crop-problems/citrus-dieback/index.html (answer box 37 words)`
- `crops/apple/index.html (answer box 35 words)`
- `crops/banana/index.html (answer box 33 words)`
- `crops/cereals/index.html (answer box 33 words)`
- `crops/chilli/index.html (answer box 32 words)`
- `crops/citrus/index.html (answer box 34 words)`
- `crops/coconut/index.html (answer box 31 words)`
- `crops/cotton/index.html (answer box 27 words)`
- `crops/cumin/index.html (answer box 28 words)`
- `crops/fruits/index.html (answer box 32 words)`
- `crops/groundnut/index.html (answer box 29 words)`
- `crops/maize/index.html (answer box 21 words)`
- `crops/onion/index.html (answer box 34 words)`
- `crops/pulses/index.html (answer box 33 words)`
- `crops/tea/index.html (answer box 27 words)`
- `crops/vegetables/index.html (answer box 33 words)`
- `gu/crop-problems/citrus-dieback/index.html (answer box 31 words)`
- `gu/crops/cereals/index.html (answer box 37 words)`
- `gu/crops/chilli/index.html (answer box 37 words)`
- `gu/crops/citrus/index.html (answer box 31 words)`
- `gu/crops/coconut/index.html (answer box 32 words)`
- `gu/crops/cotton/index.html (answer box 29 words)`
- `gu/crops/cumin/index.html (answer box 30 words)`
- `gu/crops/fruits/index.html (answer box 37 words)`
- `gu/crops/groundnut/index.html (answer box 35 words)`
- `gu/crops/maize/index.html (answer box 27 words)`
- `gu/crops/onion/index.html (answer box 37 words)`
- `gu/crops/pulses/index.html (answer box 38 words)`
- `gu/crops/tea/index.html (answer box 34 words)`
- `gu/crops/vegetables/index.html (answer box 36 words)`
- `gu/knowledge/soil-fertility/index.html (answer box 35 words)`
- `gu/knowledge/sustainability/index.html (answer box 36 words)`
- `gu/micronutrients/boron/index.html (answer box 67 words)`
- `gu/micronutrients/calcium/index.html (answer box 73 words)`
- `gu/micronutrients/chlorine/index.html (answer box 62 words)`
- `gu/micronutrients/cobalt/index.html (answer box 65 words)`
- `gu/micronutrients/copper/index.html (answer box 69 words)`
- `gu/micronutrients/deficiency-symptoms/index.html (answer box 61 words)`
- `gu/micronutrients/guides/micronutrients-for-fruit-size-quality-brix/index.html (answer box 66 words)`
- `gu/micronutrients/guides/types-of-micronutrient-fertilizers/index.html (answer box 70 words)`
- `gu/micronutrients/guides/why-more-urea-does-not-fix-yellow-leaves/index.html (answer box 66 words)`
- `gu/micronutrients/guides/why-pesticide-spray-wont-fix-a-nutrient-problem/index.html (answer box 65 words)`
- `gu/micronutrients/molybdenum/index.html (answer box 63 words)`
- `gu/micronutrients/nutrient-interactions/index.html (answer box 66 words)`
- `gu/micronutrients/silicon/index.html (answer box 74 words)`
- `gu/products/immunity-acetobacter/index.html (answer box 0 words)`
- `gu/products/immunity-apple-special/index.html (answer box 0 words)`
- `gu/products/immunity-azospirillum/index.html (answer box 0 words)`
- `gu/products/immunity-azotobacter/index.html (answer box 0 words)`
- `gu/products/immunity-banana-special/index.html (answer box 0 words)`
- `gu/products/immunity-chilli-special/index.html (answer box 0 words)`
- `gu/products/immunity-citrus-special/index.html (answer box 0 words)`
- `gu/products/immunity-coconut-special/index.html (answer box 0 words)`
- `gu/products/immunity-consortia/index.html (answer box 0 words)`
- `gu/products/immunity-cotton-special/index.html (answer box 0 words)`
- `gu/products/immunity-cumin-special/index.html (answer box 0 words)`
- `gu/products/immunity-dhanya-special/index.html (answer box 0 words)`
- `gu/products/immunity-eleven/index.html (answer box 0 words)`
- `gu/products/immunity-finisher/index.html (answer box 0 words)`
- `gu/products/immunity-fruit-special/index.html (answer box 0 words)`
- `gu/products/immunity-gold/index.html (answer box 0 words)`
- `gu/products/immunity-granules/index.html (answer box 0 words)`
- `gu/products/immunity-kmb/index.html (answer box 0 words)`
- `gu/products/immunity-maize-special/index.html (answer box 0 words)`
- `gu/products/immunity-mango-special/index.html (answer box 0 words)`
- `gu/products/immunity-mungfali-special/index.html (answer box 0 words)`
- `gu/products/immunity-mycorrhiza/index.html (answer box 0 words)`
- `gu/products/immunity-npk-consortia/index.html (answer box 0 words)`
- `gu/products/immunity-onion-special/index.html (answer box 0 words)`
- `gu/products/immunity-paddy-special/index.html (answer box 0 words)`
- `gu/products/immunity-pomegranate-special/index.html (answer box 0 words)`
- `gu/products/immunity-potato-special/index.html (answer box 0 words)`
- `gu/products/immunity-psb/index.html (answer box 0 words)`
- `gu/products/immunity-psf/index.html (answer box 0 words)`
- `gu/products/immunity-pulses-special/index.html (answer box 0 words)`
- `gu/products/immunity-rhizobium/index.html (answer box 0 words)`
- `gu/products/immunity-spices-mix/index.html (answer box 0 words)`
- `gu/products/immunity-sugarcane-special/index.html (answer box 0 words)`
- `gu/products/immunity-tea-special/index.html (answer box 0 words)`
- `gu/products/immunity-vegetable-special/index.html (answer box 0 words)`
- `gu/products/immunity-zsb/index.html (answer box 0 words)`
- `guides/protein-hydrolysates-and-nutrient-use-efficiency/index.html (answer box 62 words)`
- `hi/articles/apple-leaf-fall-before-dormancy/index.html (answer box 63 words)`
- `hi/articles/ascophyllum-sargassum-kappaphycus-difference/index.html (answer box 69 words)`
- `hi/articles/cumin-sowing-seed-rate-spacing-first-irrigation/index.html (answer box 62 words)`
- `hi/articles/mango-before-flowering-next-30-days/index.html (answer box 70 words)`
- `hi/articles/potato-bulking-stage-water-and-care/index.html (answer box 65 words)`
- `hi/articles/when-to-spray-seaweed-extract/index.html (answer box 78 words)`
- `hi/crop-problems/citrus-dieback/index.html (answer box 38 words)`
- `hi/crops/citrus/index.html (answer box 35 words)`
- `hi/crops/coconut/index.html (answer box 38 words)`
- `hi/crops/cotton/index.html (answer box 32 words)`
- `hi/crops/cumin/index.html (answer box 34 words)`
- `hi/crops/fruits/index.html (answer box 39 words)`
- `hi/crops/maize/index.html (answer box 30 words)`
- `hi/crops/pulses/index.html (answer box 39 words)`
- `hi/crops/tea/index.html (answer box 38 words)`
- `hi/micronutrients/boron/index.html (answer box 87 words)`
- `hi/micronutrients/calcium/index.html (answer box 90 words)`
- `hi/micronutrients/chlorine/index.html (answer box 79 words)`
- `hi/micronutrients/cobalt/index.html (answer box 78 words)`
- `hi/micronutrients/consequences-of-micronutrient-deficiency/index.html (answer box 64 words)`
- `hi/micronutrients/copper/index.html (answer box 87 words)`
- `hi/micronutrients/deficiency-symptoms/index.html (answer box 64 words)`
- `hi/micronutrients/guides/micronutrients-for-fruit-size-quality-brix/index.html (answer box 77 words)`
- `hi/micronutrients/guides/micronutrients-soil-health-sustainable-farming/index.html (answer box 71 words)`
- `hi/micronutrients/guides/types-of-micronutrient-fertilizers/index.html (answer box 76 words)`
- `hi/micronutrients/guides/why-more-urea-does-not-fix-yellow-leaves/index.html (answer box 74 words)`
- `hi/micronutrients/guides/why-pesticide-spray-wont-fix-a-nutrient-problem/index.html (answer box 75 words)`
- `hi/micronutrients/iron/index.html (answer box 75 words)`
- `hi/micronutrients/magnesium/index.html (answer box 76 words)`
- `hi/micronutrients/manganese/index.html (answer box 77 words)`
- `hi/micronutrients/molybdenum/index.html (answer box 80 words)`
- `hi/micronutrients/nickel/index.html (answer box 76 words)`
- `hi/micronutrients/nutrient-interactions/index.html (answer box 83 words)`
- `hi/micronutrients/silicon/index.html (answer box 88 words)`
- `hi/micronutrients/sulphur/index.html (answer box 75 words)`
- `hi/products/immunity-acetobacter/index.html (answer box 0 words)`
- `hi/products/immunity-apple-special/index.html (answer box 0 words)`
- `hi/products/immunity-azotobacter/index.html (answer box 0 words)`
- `hi/products/immunity-banana-special/index.html (answer box 0 words)`
- `hi/products/immunity-chilli-special/index.html (answer box 0 words)`
- `hi/products/immunity-citrus-special/index.html (answer box 0 words)`
- `hi/products/immunity-coconut-special/index.html (answer box 0 words)`
- `hi/products/immunity-consortia/index.html (answer box 0 words)`
- `hi/products/immunity-cotton-special/index.html (answer box 0 words)`
- `hi/products/immunity-cumin-special/index.html (answer box 0 words)`
- `hi/products/immunity-dhanya-special/index.html (answer box 0 words)`
- `hi/products/immunity-eleven/index.html (answer box 0 words)`
- `hi/products/immunity-finisher/index.html (answer box 0 words)`
- `hi/products/immunity-fruit-special/index.html (answer box 0 words)`
- `hi/products/immunity-gold/index.html (answer box 0 words)`
- `hi/products/immunity-granules/index.html (answer box 0 words)`
- `hi/products/immunity-kmb/index.html (answer box 0 words)`
- `hi/products/immunity-maize-special/index.html (answer box 0 words)`
- `hi/products/immunity-mango-special/index.html (answer box 0 words)`
- `hi/products/immunity-mungfali-special/index.html (answer box 0 words)`
- `hi/products/immunity-onion-special/index.html (answer box 0 words)`
- `hi/products/immunity-paddy-special/index.html (answer box 0 words)`
- `hi/products/immunity-pomegranate-special/index.html (answer box 0 words)`
- `hi/products/immunity-potato-special/index.html (answer box 0 words)`
- `hi/products/immunity-psb/index.html (answer box 0 words)`
- `hi/products/immunity-psf/index.html (answer box 0 words)`
- `hi/products/immunity-pulses-special/index.html (answer box 0 words)`
- `hi/products/immunity-rhizobium/index.html (answer box 0 words)`
- `hi/products/immunity-spices-mix/index.html (answer box 0 words)`
- `hi/products/immunity-sugarcane-special/index.html (answer box 0 words)`
- `hi/products/immunity-tea-special/index.html (answer box 0 words)`
- `hi/products/immunity-vegetable-special/index.html (answer box 0 words)`
- `hi/products/immunity-zsb/index.html (answer box 0 words)`
- `micronutrients/boron/index.html (answer box 72 words)`
- `micronutrients/calcium/index.html (answer box 75 words)`
- `micronutrients/chlorine/index.html (answer box 62 words)`
- `micronutrients/cobalt/index.html (answer box 65 words)`
- `micronutrients/copper/index.html (answer box 71 words)`
- `micronutrients/deficiency-symptoms/index.html (answer box 64 words)`
- `micronutrients/guides/micronutrients-for-fruit-size-quality-brix/index.html (answer box 65 words)`
- `micronutrients/guides/types-of-micronutrient-fertilizers/index.html (answer box 67 words)`
- `micronutrients/guides/why-more-urea-does-not-fix-yellow-leaves/index.html (answer box 63 words)`
- `micronutrients/guides/why-pesticide-spray-wont-fix-a-nutrient-problem/index.html (answer box 71 words)`
- `micronutrients/iron/index.html (answer box 63 words)`
- `micronutrients/magnesium/index.html (answer box 66 words)`
- `micronutrients/manganese/index.html (answer box 65 words)`
- `micronutrients/molybdenum/index.html (answer box 65 words)`
- `micronutrients/nickel/index.html (answer box 63 words)`
- `micronutrients/nutrient-interactions/index.html (answer box 67 words)`
- `micronutrients/silicon/index.html (answer box 67 words)`
- `micronutrients/sulphur/index.html (answer box 63 words)`
- `products/immunity-apple-special/index.html (answer box 0 words)`
- `products/immunity-azotobacter/index.html (answer box 0 words)`
- `products/immunity-banana-special/index.html (answer box 0 words)`
- `products/immunity-chilli-special/index.html (answer box 0 words)`
- `products/immunity-citrus-special/index.html (answer box 0 words)`
- `products/immunity-coconut-special/index.html (answer box 0 words)`
- `products/immunity-cotton-special/index.html (answer box 0 words)`
- `products/immunity-cumin-special/index.html (answer box 0 words)`
- `products/immunity-dhanya-special/index.html (answer box 0 words)`
- `products/immunity-eleven/index.html (answer box 0 words)`
- `products/immunity-finisher/index.html (answer box 0 words)`
- `products/immunity-fruit-special/index.html (answer box 0 words)`
- `products/immunity-gold/index.html (answer box 0 words)`
- `products/immunity-granules/index.html (answer box 0 words)`
- `products/immunity-maize-special/index.html (answer box 0 words)`
- `products/immunity-mango-special/index.html (answer box 0 words)`
- `products/immunity-mungfali-special/index.html (answer box 0 words)`
- `products/immunity-onion-special/index.html (answer box 0 words)`
- `products/immunity-paddy-special/index.html (answer box 0 words)`
- `products/immunity-pomegranate-special/index.html (answer box 0 words)`
- `products/immunity-potato-special/index.html (answer box 0 words)`
- `products/immunity-psb/index.html (answer box 0 words)`
- `products/immunity-pulses-special/index.html (answer box 0 words)`
- `products/immunity-spices-mix/index.html (answer box 0 words)`
- `products/immunity-sugarcane-special/index.html (answer box 0 words)`
- `products/immunity-tea-special/index.html (answer box 0 words)`
- `products/immunity-vegetable-special/index.html (answer box 0 words)`

### A9. Content pages with no visible author line (299)

- `articles/topic/organic/index.html`
- `articles/topic/soil/index.html`
- `crops/apple/index.html`
- `crops/banana/index.html`
- `crops/cereals/index.html`
- `crops/chilli/index.html`
- `crops/citrus/index.html`
- `crops/coconut/index.html`
- `crops/cotton/index.html`
- `crops/cumin/index.html`
- `crops/fruits/index.html`
- `crops/groundnut/index.html`
- `crops/maize/index.html`
- `crops/mango/index.html`
- `crops/onion/index.html`
- `crops/paddy/index.html`
- `crops/pomegranate/index.html`
- `crops/potato/index.html`
- `crops/pulses/index.html`
- `crops/sugarcane/index.html`
- `crops/tea/index.html`
- `crops/vegetables/index.html`
- `gu/articles/apple-leaf-fall-before-dormancy/index.html`
- `gu/articles/ascophyllum-sargassum-kappaphycus-difference/index.html`
- `gu/articles/cumin-sowing-seed-rate-spacing-first-irrigation/index.html`
- `gu/articles/frost-potato-cumin-what-to-do/index.html`
- `gu/articles/grapes-after-october-pruning-first-45-days/index.html`
- `gu/articles/mango-before-flowering-next-30-days/index.html`
- `gu/articles/mild-vs-harsh-seaweed-extraction/index.html`
- `gu/articles/potato-bulking-stage-water-and-care/index.html`
- `gu/articles/read-irrigation-water-test-before-rabi/index.html`
- `gu/articles/when-to-spray-seaweed-extract/index.html`
- `gu/crop-problems/apple-root-rot/index.html`
- `gu/crop-problems/citrus-dieback/index.html`
- `gu/crop-problems/mango-alternate-bearing/index.html`
- `gu/crop-problems/mango-fruit-drop/index.html`
- `gu/crop-problems/potato-small-tubers/index.html`
- `gu/crop-problems/sugarcane-poor-germination/index.html`
- `gu/crops/apple/index.html`
- `gu/crops/banana/index.html`
- `gu/crops/cereals/index.html`
- `gu/crops/chilli/index.html`
- `gu/crops/citrus/index.html`
- `gu/crops/coconut/index.html`
- `gu/crops/cotton/index.html`
- `gu/crops/cumin/index.html`
- `gu/crops/fruits/index.html`
- `gu/crops/groundnut/index.html`
- `gu/crops/maize/index.html`
- `gu/crops/mango/index.html`
- `gu/crops/onion/index.html`
- `gu/crops/paddy/index.html`
- `gu/crops/pomegranate/index.html`
- `gu/crops/potato/index.html`
- `gu/crops/pulses/index.html`
- `gu/crops/sugarcane/index.html`
- `gu/crops/tea/index.html`
- `gu/crops/vegetables/index.html`
- `gu/knowledge/potato-fertilizer-schedule/index.html`
- `gu/knowledge/soil-fertility/index.html`
- `gu/knowledge/soil-health/index.html`
- `gu/knowledge/sustainability/index.html`
- `gu/micronutrients/boron/boron-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/boron/boron-flowering-fruit-set/index.html`
- `gu/micronutrients/boron/index.html`
- `gu/micronutrients/calcium/calcium-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/calcium/calcium-disorders-when-soil-has-calcium/index.html`
- `gu/micronutrients/calcium/index.html`
- `gu/micronutrients/chlorine/chloride-deficiency-and-toxicity/index.html`
- `gu/micronutrients/chlorine/chloride-sensitive-crops-mop/index.html`
- `gu/micronutrients/chlorine/index.html`
- `gu/micronutrients/cobalt/cobalt-deficiency-legumes-fodder/index.html`
- `gu/micronutrients/cobalt/cobalt-rhizobium-nitrogen-fixation/index.html`
- `gu/micronutrients/cobalt/index.html`
- `gu/micronutrients/consequences-of-micronutrient-deficiency/index.html`
- `gu/micronutrients/copper/copper-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/copper/copper-too-little-too-much/index.html`
- `gu/micronutrients/copper/index.html`
- `gu/micronutrients/deficiency-symptoms/index.html`
- `gu/micronutrients/guides/index.html`
- `gu/micronutrients/guides/micronutrients-for-fruit-size-quality-brix/index.html`
- `gu/micronutrients/guides/micronutrients-soil-health-sustainable-farming/index.html`
- `gu/micronutrients/guides/types-of-micronutrient-fertilizers/index.html`
- `gu/micronutrients/guides/why-more-urea-does-not-fix-yellow-leaves/index.html`
- `gu/micronutrients/guides/why-pesticide-spray-wont-fix-a-nutrient-problem/index.html`
- `gu/micronutrients/how-to-diagnose-and-correct/index.html`
- `gu/micronutrients/iron/index.html`
- `gu/micronutrients/iron/iron-chlorosis-calcareous-soil/index.html`
- `gu/micronutrients/iron/iron-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/magnesium/index.html`
- `gu/micronutrients/magnesium/magnesium-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/magnesium/potash-magnesium-calcium-balance/index.html`
- `gu/micronutrients/manganese/index.html`
- `gu/micronutrients/manganese/manganese-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/manganese/manganese-deficiency-wheat-after-paddy/index.html`
- `gu/micronutrients/molybdenum/index.html`
- `gu/micronutrients/molybdenum/molybdenum-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/molybdenum/molybdenum-legumes-nodules/index.html`
- `gu/micronutrients/nickel/index.html`
- `gu/micronutrients/nickel/nickel-and-urea/index.html`
- `gu/micronutrients/nickel/nickel-deficiency-symptoms/index.html`
- `gu/micronutrients/nutrient-interactions/index.html`
- `gu/micronutrients/silicon/index.html`
- `gu/micronutrients/silicon/silicon-deficiency-signs/index.html`
- `gu/micronutrients/silicon/silicon-rice-sugarcane/index.html`
- `gu/micronutrients/sulphur/index.html`
- `gu/micronutrients/sulphur/sulphur-deficiency-symptoms-in-crops/index.html`
- `gu/micronutrients/sulphur/sulphur-oilseeds-pulses/index.html`
- `gu/micronutrients/zinc/index.html`
- `gu/micronutrients/zinc/zinc-and-phosphorus-dap/index.html`
- `gu/micronutrients/zinc/zinc-deficiency-symptoms-in-crops/index.html`
- `gu/products/immunity-acetobacter/index.html`
- `gu/products/immunity-apple-special/index.html`
- `gu/products/immunity-azospirillum/index.html`
- `gu/products/immunity-azotobacter/index.html`
- `gu/products/immunity-banana-special/index.html`
- `gu/products/immunity-chilli-special/index.html`
- `gu/products/immunity-citrus-special/index.html`
- `gu/products/immunity-coconut-special/index.html`
- `gu/products/immunity-consortia/index.html`
- `gu/products/immunity-cotton-special/index.html`
- `gu/products/immunity-cumin-special/index.html`
- `gu/products/immunity-dhanya-special/index.html`
- `gu/products/immunity-eleven/index.html`
- `gu/products/immunity-finisher/index.html`
- `gu/products/immunity-fruit-special/index.html`
- `gu/products/immunity-gold/index.html`
- `gu/products/immunity-granules/index.html`
- `gu/products/immunity-kmb/index.html`
- `gu/products/immunity-maize-special/index.html`
- `gu/products/immunity-mango-special/index.html`
- `gu/products/immunity-mungfali-special/index.html`
- `gu/products/immunity-mycorrhiza/index.html`
- `gu/products/immunity-npk-consortia/index.html`
- `gu/products/immunity-onion-special/index.html`
- `gu/products/immunity-paddy-special/index.html`
- `gu/products/immunity-pomegranate-special/index.html`
- `gu/products/immunity-potato-special/index.html`
- `gu/products/immunity-psb/index.html`
- `gu/products/immunity-psf/index.html`
- `gu/products/immunity-pulses-special/index.html`
- `gu/products/immunity-rhizobium/index.html`
- `gu/products/immunity-spices-mix/index.html`
- `gu/products/immunity-sugarcane-special/index.html`
- `gu/products/immunity-tea-special/index.html`
- `gu/products/immunity-vegetable-special/index.html`
- `gu/products/immunity-zsb/index.html`
- `hi/crop-problems/apple-root-rot/index.html`
- `hi/crop-problems/citrus-dieback/index.html`
- `hi/crop-problems/mango-alternate-bearing/index.html`
- `hi/crop-problems/mango-fruit-drop/index.html`
- `hi/crop-problems/potato-small-tubers/index.html`
- `hi/crop-problems/sugarcane-poor-germination/index.html`
- `hi/crops/apple/index.html`
- `hi/crops/banana/index.html`
- `hi/crops/cereals/index.html`
- `hi/crops/chilli/index.html`
- `hi/crops/citrus/index.html`
- `hi/crops/coconut/index.html`
- `hi/crops/cotton/index.html`
- `hi/crops/cumin/index.html`
- `hi/crops/fruits/index.html`
- `hi/crops/groundnut/index.html`
- `hi/crops/maize/index.html`
- `hi/crops/mango/index.html`
- `hi/crops/onion/index.html`
- `hi/crops/paddy/index.html`
- `hi/crops/pomegranate/index.html`
- `hi/crops/potato/index.html`
- `hi/crops/pulses/index.html`
- `hi/crops/sugarcane/index.html`
- `hi/crops/tea/index.html`
- `hi/crops/vegetables/index.html`
- `hi/knowledge/potato-fertilizer-schedule/index.html`
- `hi/knowledge/soil-fertility/index.html`
- `hi/knowledge/soil-health/index.html`
- `hi/knowledge/sustainability/index.html`
- `hi/micronutrients/boron/boron-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/boron/boron-flowering-fruit-set/index.html`
- `hi/micronutrients/boron/index.html`
- `hi/micronutrients/calcium/calcium-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/calcium/calcium-disorders-when-soil-has-calcium/index.html`
- `hi/micronutrients/calcium/index.html`
- `hi/micronutrients/chlorine/chloride-deficiency-and-toxicity/index.html`
- `hi/micronutrients/chlorine/chloride-sensitive-crops-mop/index.html`
- `hi/micronutrients/chlorine/index.html`
- `hi/micronutrients/cobalt/cobalt-deficiency-legumes-fodder/index.html`
- `hi/micronutrients/cobalt/cobalt-rhizobium-nitrogen-fixation/index.html`
- `hi/micronutrients/cobalt/index.html`
- `hi/micronutrients/consequences-of-micronutrient-deficiency/index.html`
- `hi/micronutrients/copper/copper-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/copper/copper-too-little-too-much/index.html`
- `hi/micronutrients/copper/index.html`
- `hi/micronutrients/deficiency-symptoms/index.html`
- `hi/micronutrients/guides/index.html`
- `hi/micronutrients/guides/micronutrients-for-fruit-size-quality-brix/index.html`
- `hi/micronutrients/guides/micronutrients-soil-health-sustainable-farming/index.html`
- `hi/micronutrients/guides/types-of-micronutrient-fertilizers/index.html`
- `hi/micronutrients/guides/why-more-urea-does-not-fix-yellow-leaves/index.html`
- `hi/micronutrients/guides/why-pesticide-spray-wont-fix-a-nutrient-problem/index.html`
- `hi/micronutrients/how-to-diagnose-and-correct/index.html`
- `hi/micronutrients/iron/index.html`
- `hi/micronutrients/iron/iron-chlorosis-calcareous-soil/index.html`
- `hi/micronutrients/iron/iron-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/magnesium/index.html`
- `hi/micronutrients/magnesium/magnesium-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/magnesium/potash-magnesium-calcium-balance/index.html`
- `hi/micronutrients/manganese/index.html`
- `hi/micronutrients/manganese/manganese-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/manganese/manganese-deficiency-wheat-after-paddy/index.html`
- `hi/micronutrients/molybdenum/index.html`
- `hi/micronutrients/molybdenum/molybdenum-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/molybdenum/molybdenum-legumes-nodules/index.html`
- `hi/micronutrients/nickel/index.html`
- `hi/micronutrients/nickel/nickel-and-urea/index.html`
- `hi/micronutrients/nickel/nickel-deficiency-symptoms/index.html`
- `hi/micronutrients/nutrient-interactions/index.html`
- `hi/micronutrients/silicon/index.html`
- `hi/micronutrients/silicon/silicon-deficiency-signs/index.html`
- `hi/micronutrients/silicon/silicon-rice-sugarcane/index.html`
- `hi/micronutrients/sulphur/index.html`
- `hi/micronutrients/sulphur/sulphur-deficiency-symptoms-in-crops/index.html`
- `hi/micronutrients/sulphur/sulphur-oilseeds-pulses/index.html`
- `hi/micronutrients/zinc/index.html`
- `hi/micronutrients/zinc/zinc-and-phosphorus-dap/index.html`
- `hi/micronutrients/zinc/zinc-deficiency-symptoms-in-crops/index.html`
- `hi/products/immunity-acetobacter/index.html`
- `hi/products/immunity-apple-special/index.html`
- `hi/products/immunity-azospirillum/index.html`
- `hi/products/immunity-azotobacter/index.html`
- `hi/products/immunity-banana-special/index.html`
- `hi/products/immunity-chilli-special/index.html`
- `hi/products/immunity-citrus-special/index.html`
- `hi/products/immunity-coconut-special/index.html`
- `hi/products/immunity-consortia/index.html`
- `hi/products/immunity-cotton-special/index.html`
- `hi/products/immunity-cumin-special/index.html`
- `hi/products/immunity-dhanya-special/index.html`
- `hi/products/immunity-eleven/index.html`
- `hi/products/immunity-finisher/index.html`
- `hi/products/immunity-fruit-special/index.html`
- `hi/products/immunity-gold/index.html`
- `hi/products/immunity-granules/index.html`
- `hi/products/immunity-kmb/index.html`
- `hi/products/immunity-maize-special/index.html`
- `hi/products/immunity-mango-special/index.html`
- `hi/products/immunity-mungfali-special/index.html`
- `hi/products/immunity-mycorrhiza/index.html`
- `hi/products/immunity-npk-consortia/index.html`
- `hi/products/immunity-onion-special/index.html`
- `hi/products/immunity-paddy-special/index.html`
- `hi/products/immunity-pomegranate-special/index.html`
- `hi/products/immunity-potato-special/index.html`
- `hi/products/immunity-psb/index.html`
- `hi/products/immunity-psf/index.html`
- `hi/products/immunity-pulses-special/index.html`
- `hi/products/immunity-rhizobium/index.html`
- `hi/products/immunity-spices-mix/index.html`
- `hi/products/immunity-sugarcane-special/index.html`
- `hi/products/immunity-tea-special/index.html`
- `hi/products/immunity-vegetable-special/index.html`
- `hi/products/immunity-zsb/index.html`
- `micronutrients/guides/index.html`
- `products/immunity-acetobacter/index.html`
- `products/immunity-apple-special/index.html`
- `products/immunity-azospirillum/index.html`
- `products/immunity-azotobacter/index.html`
- `products/immunity-banana-special/index.html`
- `products/immunity-chilli-special/index.html`
- `products/immunity-citrus-special/index.html`
- `products/immunity-coconut-special/index.html`
- `products/immunity-consortia/index.html`
- `products/immunity-cotton-special/index.html`
- `products/immunity-cumin-special/index.html`
- `products/immunity-dhanya-special/index.html`
- `products/immunity-eleven/index.html`
- `products/immunity-finisher/index.html`
- `products/immunity-fruit-special/index.html`
- `products/immunity-gold/index.html`
- `products/immunity-granules/index.html`
- `products/immunity-kmb/index.html`
- `products/immunity-maize-special/index.html`
- `products/immunity-mango-special/index.html`
- `products/immunity-mungfali-special/index.html`
- `products/immunity-mycorrhiza/index.html`
- `products/immunity-npk-consortia/index.html`
- `products/immunity-onion-special/index.html`
- `products/immunity-paddy-special/index.html`
- `products/immunity-pomegranate-special/index.html`
- `products/immunity-potato-special/index.html`
- `products/immunity-psb/index.html`
- `products/immunity-psf/index.html`
- `products/immunity-pulses-special/index.html`
- `products/immunity-rhizobium/index.html`
- `products/immunity-spices-mix/index.html`
- `products/immunity-sugarcane-special/index.html`
- `products/immunity-tea-special/index.html`
- `products/immunity-vegetable-special/index.html`
- `products/immunity-zsb/index.html`
