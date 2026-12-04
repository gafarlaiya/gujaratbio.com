# Search Console read (property: sc-domain:gujaratbio.com, last 90 days, run 2026-11-14)

Overview: ~1,622 web clicks over the period shown; 468 pages indexed, 248 not indexed. Clicks trending up in Oct-Nov.

## Top queries (clicks / impressions / CTR / position)
- Brand queries dominate: gujarat bio organics (p) ltd 43/97, gujarat bio organics 25/49, gujarat bio insecticides pvt ltd 16/60, gujarat organics ltd 15/138 (pos 8.1), gujarat organics 6/29.
- Non-brand with real impressions but weak position:
  - gujarat organic fertilizer: 348 impr, pos 27.9, 7 clicks
  - onion special fertilizer: 169 impr, pos 8.6, 2 clicks (page-1, CTR 1.2%: title/snippet fix)
  - immunity gold: 145 impr, pos 4.2, CTR 2.1%
  - fertilizer company in gujarat: 124 impr, pos 9.8
  - bhavnagar company list: 112 impr (junk intent)
  - bio fertilizer manufacturers in gujarat: 101 impr, pos 4.6, CTR 6.9%
  - organic fertilizer company in gujarat: 83 impr, pos 16.1
  - organic fertilizer manufacturer: 66 impr, pos 13.2
  - humic acid 1.5 granules: 31 impr, pos 8.3

## Read
1. Demand today is mostly people looking for the company by name; discovery for crop/problem topics is near zero. That matches Trends: our traffic is brand + "manufacturer in Gujarat".
2. Best quick wins are page-1/page-2 commercial terms: onion special fertilizer, fertilizer/bio fertilizer manufacturers in Gujarat, immunity gold (product page title/meta/FAQ).
3. Brand confusion: "gujarat organics ltd" and "gujarat bio insecticides" are other companies. Organization schema + consistent name helps; do not try to rank for those.
4. Gujarati/Hindi crop queries are not showing up yet; track them after the Phase 1 changes.

## Next
- Send 5-6 of these as title/description rewrites to the Technical SEO agent.
- 248 not-indexed pages: open Pages report and sort reasons (expected: redirects, held noindex articles, duplicates).

## Page indexing (248 not indexed)
- Discovered - currently not indexed: 190 (Google found the URLs but has not crawled them: thin internal linking / low perceived value; biggest issue)
- Page with redirect: 20 (validation Failed)
- Crawled - currently not indexed: 18
- Duplicate, Google chose a different canonical: 15
- Not found (404): 2; Server error (5xx): 1; noindex: 1; alternate with canonical: 1
Action: link the 190 undiscovered pages from hubs/related-links, keep sitemap clean (done in PR #2), then request validation on redirects after deploy. Check the 5xx and two 404s.
