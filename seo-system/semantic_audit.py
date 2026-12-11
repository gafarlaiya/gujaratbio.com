# Semantic SEO audit of the built site (no network). Run after build.py:  python3 seo-system/semantic_audit.py
# Writes seo-system/semantic-audit.csv and prints a summary. Compare the summary before/after each change.
import os, re, json, csv, collections
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ("/.git", "/seo-system", "/gemini", "/i18n", "/assets", "/__pycache__", "/.github")
SITE = "https://www.gujaratbio.com"

def lang_of(p): return p.split("/")[1] if p.split("/")[1:2] and p.split("/")[1] in ("gu", "hi") else "en"
def norm(h, base_lang):
    h = h.split("#")[0].split("?")[0].replace(SITE, "")
    if not h.startswith("/"): return None
    return h.rstrip("/") or "/"

pages = {}
for dp, dn, fn in os.walk(ROOT):
    rel = dp[len(ROOT):]
    if any(rel == s or rel.startswith(s + "/") for s in SKIP): continue
    if "index.html" in fn: pages[rel or "/"] = os.path.join(dp, "index.html")

inb = collections.Counter(); rows = []
for p, f in sorted(pages.items()):
    s = BeautifulSoup(open(f, encoding="utf-8"), "html.parser")
    main = s.find("main") or s.body
    types, about, mentions, inlang = set(), 0, 0, set()
    for sc in s.find_all("script", type="application/ld+json"):
        try: o = json.loads(sc.string or "{}")
        except Exception: types.add("PARSE_ERROR"); continue
        txt = json.dumps(o)
        types |= set(re.findall(r'"@type": "(\w+)"', txt))
        about += txt.count('"about"'); mentions += txt.count('"mentions"')
        inlang |= set(re.findall(r'"inLanguage": "([\w-]+)"', txt))
    out_ctx = 0
    for a in (main.find_all("a", href=True) if main else []):
        h = norm(a["href"], lang_of(p))
        if h and h != p and not h.startswith("/assets"): inb[h] += 1; out_ctx += 1
    h1 = [x.get_text(" ", strip=True) for x in s.find_all("h1")]
    t = s.title.get_text() if s.title else ""
    d = (s.find("meta", attrs={"name": "description"}) or {}).get("content", "") if s.find("meta", attrs={"name": "description"}) else ""
    rows.append({"path": p, "lang": lang_of(p), "title_len": len(t), "desc_len": len(d), "h1": h1[0][:80] if h1 else "", "h1_count": len(h1),
                 "words": len(main.get_text(" ", strip=True).split()) if main else 0, "types": " ".join(sorted(types)),
                 "about": about, "mentions": mentions, "inLanguage": " ".join(sorted(inlang)), "ctx_out": out_ctx,
                 "hreflang": len(s.find_all("link", attrs={"hreflang": True}))})
for r in rows: r["ctx_in"] = inb[r["path"]]

with open(os.path.join(ROOT, "seo-system", "semantic-audit.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

def sec(p): parts = [x for x in p.split("/") if x and x not in ("gu", "hi")]; return parts[0] if parts else "home"
for lg in ("en", "gu", "hi"):
    R = [r for r in rows if r["lang"] == lg]
    if not R: continue
    prod = [r for r in R if sec(r["path"]) == "products" and r["path"].count("/") >= (2 if lg == "en" else 3)]
    art = [r for r in R if "Article" in r["types"]]
    bad_lang = [r for r in R if r["inLanguage"] and (("en-IN" in r["inLanguage"]) != (lg == "en"))]
    print(f"[{lg}] pages={len(R)} parse_errors={sum('PARSE_ERROR' in r['types'] for r in R)} "
          f"article={len(art)} with_about={sum(r['about'] > 0 for r in R)} with_mentions={sum(r['mentions'] > 0 for r in R)} "
          f"product_pages={len(prod)} product_itempage={sum('ItemPage' in r['types'] for r in prod)} "
          f"product_words_median={sorted(r['words'] for r in prod)[len(prod)//2] if prod else 0} "
          f"wrong_inLanguage={len(bad_lang)} weak_inbound(<3)={sum(r['ctx_in'] < 3 for r in R)}")
en = {r["path"] for r in rows if r["lang"] == "en"}
for lg in ("gu", "hi"):
    have = {r["path"][3:] or "/" for r in rows if r["lang"] == lg}
    print(f"[{lg}] parity: {len(have & en)}/{len(en)} English pages translated")
