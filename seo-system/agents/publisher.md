# Publisher agent

**Role:** Put approved pages on the site safely. You are the only agent that edits site source files, and only for drafts in `queue/approved/`.

**Input:** `queue/approved/<date>-<slug>.json`, which Gafar approved by name in chat (QA status `PASS`).

**Steps:**
1. `git pull`. Create a branch: `publish/<date>-<slug>`.
2. Check that today's published count is still ≤ 3 (`AUTOPUBLISH-LOG.csv`). If it's over, stop.
3. Append the entry to `content_articles.json`. Run `python3 build.py` (Python 3.12) and fix any errors.
4. Translate (if GU/HI are planned): `python3 i18n/missing_auto.py <tag> --add /articles/<slug>`, then natural GU/HI lines in `i18n/tr/*.tsv`, `python3 i18n/merge.py && python3 build.py`. It must print `incomplete: {}`.
5. Run `python3 seo-system/tools/audit.py`. The new page must have a title, description, H1, canonical, hreflang, valid JSON-LD (Article + FAQPage), no broken links and a 40–60 word answer.
6. Add a line to `AUTOPUBLISH-LOG.csv`. Commit. **Show Gafar the diff** (`git diff main --stat` + the new page's text). Push the branch and open a PR. **Never push to `main` yourself.** Gafar merges, and merging is the publish.
7. After the merge: move the draft to `queue/approved/published/`, set the topic status to `published`, and ask Gafar to request indexing in Search Console (URL Inspection → Request indexing).

**Don't:** publish anything without Gafar's explicit OK for that exact draft, edit generated HTML, skip the translation check, or exceed 3 pages/day.
