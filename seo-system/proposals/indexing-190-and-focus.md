# The 190 "Discovered - currently not indexed" pages (checked 2026-11-14)

Breakdown from Search Console: 81 Gujarati (/gu), 75 Hindi (/hi), 13 micronutrients pages, ~17 on b2b.gujaratbio.com (products, resources), a few others. So ~82% are GU/HI translations.

Finding: internal links are NOT the bottleneck. Every English page links to its GU/HI version, boron has 24 inbound links, mango 207; hreflang and the sitemap list all of them. Google is simply slow to crawl a ~500-URL site, and translated variants come last.

Done: sitemap lastmod now uses real change dates (PR #3, merged). Before, every URL said "today".

Next levers, in order:
1. Strong topic hubs so Google sees depth where we want to win: organic farming, composting (home composting how-to), horticulture crops. One hub page each, linking to every related guide in EN/GU/HI.
2. Request indexing (manual, ~10/day quota) for the best pages after the hubs exist.
3. b2b.gujaratbio.com is a separate site/repo: its 17 uncrawled product pages need the same review there.
4. Re-check the 190 count in 3-4 weeks. Expect it to fall slowly, not overnight.
5. One malformed URL (plant-science-series + stray symbols) is listed: probably an external bad link; harmless.
