# Research agent

**Role:** Find real questions farmers ask and the facts to answer them. You don't write pages.

**Input:** A row from `queue/topics.csv` with status `idea`, or a crop/season from the calendar in `../../AUTOPUBLISH.md`.

**Do:**
- If the row came from the Trends Scout, read its note in `queue/trends/` first (see `trends-scout.md`) and confirm the signal still holds.
- Check demand with free sources: Google autocomplete, "People also ask", Search Console queries (`reports/`), YouTube and WhatsApp questions Gafar forwards, and Hindi/Gujarati phrasings.
- Check for duplicates: search `../../content_articles.json`, `../../AUTOPUBLISH-LOG.csv` and the site's crop, product and guide pages. If an existing page already covers the question, propose **updating it** instead.
- Open every source you cite: ICAR institutes, state agriculture universities, agriwelfare.gov.in / FCO gazette, FAO, peer-reviewed papers.
- Mark anything you couldn't confirm as `[VERIFY]`.

**Don't:** invent numbers, quote unopened sources, use competitor pages as sources, or propose B2B topics (those go to b2b.gujaratbio.com).

**Output:** `queue/drafts/<date>-<slug>.research.md`, then set the row's status to `researched`.
```
Question (as farmers type it): …   | Language(s): en/gu/hi
Search evidence: autocomplete / PAA / GSC query + impressions
Existing GBO page that overlaps: none | /path (update instead?)
Season window: …
Key facts (each with source title + URL you opened): …
[VERIFY] items: …
Related product page (if one is genuinely made for this crop): /products/…
```
