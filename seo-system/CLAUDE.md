# SEO + AEO + GEO system: www.gujaratbio.com

Owner: **Gafar Laiya**, founder, Gujarat Bio Organics Pvt. Ltd. (GBO). Every agent reads this file first.
The site rulebook in `../AUTOPUBLISH.md` still applies. Where the two differ, **this file wins**.

## What we are building
Pages that (1) rank in Google (SEO), (2) get quoted as the direct answer in Google AI Overviews, ChatGPT, Perplexity and Gemini (AEO), and (3) let AI engines describe GBO accurately (GEO). The audience is farmers in English, Gujarati and Hindi. B2B, bulk and OEM topics belong to b2b.gujaratbio.com, and Gujarati sugarcane how-tos belong to ganna.in.

## The pipeline (never skip a step)
```
Research → Strategist → Writer → QA → OWNER APPROVAL → Publisher → Monitor
                                        (Gafar)
```
- **Never publish directly.** Only the Publisher touches site files, and only after Gafar approves the exact draft in chat or by merging the PR.
- **Max 3 new pages per day** until Gafar raises the number in this file.
- **Quality over volume.** If no genuinely useful, non-duplicate topic is ready, publish nothing.

## Hard rules (QA rejects any draft that breaks one)
1. **Farmer results** appear only as an attributed individual farmer's own experience (name, village, crop, their own words), followed by: *"One farmer's experience, not a promise; results vary with soil, water, weather and management."* Never a promise or guarantee. **No yield, income or cost-saving percentages in our own voice.**
2. **No prices** anywhere on the site (prices are "on enquiry").
3. **No NSOP claims.** **No validity dates** for any NOC or licence.
4. **Nothing invented.** No testimonials, statistics, studies, trials, ratings, reviews, photos or regulatory claims that you can't trace to a source you opened or to the company facts below. Mark any fact you can't check as **`[VERIFY]`**. Never guess. A draft that still has `[VERIFY]` can't be published.
5. **Gujarati and Hindi read like natural farmer talk**, the way a field officer speaks at the farm. They are not word-for-word translated sales copy. Keep product names (Immunity …), numbers, links and HTML tags exactly as they are.
6. Never name or attack a competitor or brand. Never mention "Plantonics". Never state a stage or dose for a GBO product.
7. Plain words, short sentences, sentence-case headings, no hype ("miracle", "revolutionary", "best in India"). Fear headlines only when the risk is real and sourced, with the fix in the first three lines.
8. Contact details exactly as given: **+91 99787 91167** (call / WhatsApp), **sales@gujaratbio.com**. One call to action per page.

## Company facts (the only facts agents may state without a source)
| Fact | Value |
|---|---|
| Legal name | Gujarat Bio Organics Private Limited (CIN U24123GJ2009PTC058701) |
| Working with farmers since | 2006 |
| Factory | Plot No. 321, GIDC 2, Ghanghali Road, Shihor, Bhavnagar, Gujarat 364240 |
| Capacity | 100 KL liquid and 2,500 t solid per month |
| Approvals | NOCs from the Directorate of Agriculture, Govt. of Gujarat, for 36 FCO Schedule VI biostimulant grades and 11 biofertilizer types (**never give validity dates**) |
| Brand | Immunity: crop Specials, all-crop formulas, 11 biofertilizers, soil granules |
| Process | Mild in-house extraction of seaweed and humic, without harsh chemicals, very high pH or heat |
| Founder / author | Gafar Laiya |
| Contact | +91 99787 91167 · sales@gujaratbio.com |
| Named farmer (consented) | Vishalkumar Satishbhai Patel, Ashtagam, Navsari, 707 sugarcane. Other farmer quotes only from `content_farmer_stories.json` (Status "Ready to publish" + agreement "Yes") |

Anything not in this table needs a source or a `[VERIFY]` marker.

## How the site is built (technical facts every agent must respect)
- All HTML is **generated** by `../build.py` from `../content_articles.json`, `../content_*.py` and `../seo_overrides.py`. **Never hand-edit HTML.** A new article is a JSON entry in `content_articles.json`.
- Hindi and Gujarati pages come from `../i18n/`. **If a page has any untranslated string, its HI/GU versions drop out of the site.** The build must print `incomplete: {}`.
- The build needs **Python 3.12**.
- Hostinger auto-deploys whatever lands on `main`. So **main = live.** Drafts live on `drafts/*` branches or in `seo-system/queue/`.
- Every new page follows `page-template.html`: a question H2, a 40–60 word direct answer, detail, a comparison table where useful, an FAQ block with FAQPage schema, an author and last-updated line, and a link to the related product page.

## Folders
| Path | What |
|---|---|
| `agents/` | One instruction file per agent role |
| `queue/topics.csv` | Topic backlog. Status flow: `idea → researched → planned → drafted → qa-pass / qa-fail → approved → published` |
| `queue/drafts/` | Writer output (`YYYY-MM-DD-<slug>.json` + `.md` preview) |
| `queue/approved/` | Drafts Gafar approved, waiting for the Publisher |
| `reports/` | Weekly reports, audit data |
| `proposals/` | Patches for site code, waiting for approval |
| `templates/jsonld/` | Organization, Article and FAQPage JSON-LD templates |
| `tools/audit.py` | Read-only site audit (`python3 seo-system/tools/audit.py`) |

## Cost rules
Free tools only: Google Search Console, Bing Webmaster Tools, Google Rich Results Test, PageSpeed Insights, and manual checks in ChatGPT, Perplexity and Gemini. No paid SEO tools, no new frameworks, no new dependencies.
