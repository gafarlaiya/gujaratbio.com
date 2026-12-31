# Builds /gu/... and /hi/... versions of selected English pages from the built HTML, using the translation
# dictionaries in i18n/<lang>.json ({english inner HTML: translated inner HTML}).
# A page is published in a language only when every text unit on it has a translation (no mixed-language pages).
# Run after build.py (build.py calls it at the end).
import os, re, json, html as H, sys
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import units, inner, page_file, ROOT

SITE = "https://www.gujaratbio.com"
LANGS = {"gu": "ગુજરાતી", "hi": "हिन्दी"}
LOCALE = {"en": "en-IN", "gu": "gu-IN", "hi": "hi-IN"}

def load(lang):
    f = os.path.join(ROOT, "i18n", f"{lang}.json")
    return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}

def tr_text(d, v):
    """Translate a plain-text value (attribute, title, JSON-LD) using the HTML-keyed dictionary."""
    if v in d: return H.unescape(re.sub("<[^>]+>", "", d[v]))
    e = H.escape(v, quote=False)
    if e in d: return H.unescape(re.sub("<[^>]+>", "", d[e]))
    return None

def missing(soup, d):
    out = []
    for u in units(soup):
        h = inner(u)
        if re.search("[A-Za-z]{2}", re.sub("<[^>]+>", "", h)) and h not in d: out.append(h)
    for v in [soup.title.get_text() if soup.title else ""] + [m.get("content", "") for m in soup.find_all("meta", attrs={"name": "description"})] + \
             [i.get("alt", "") for i in soup.find_all("img") if i.get("alt")] + [x.get("aria-label") for x in soup.find_all(attrs={"aria-label": True})]:
        if v and re.search("[A-Za-z]{2}", v) and tr_text(d, v) is None: out.append(v)
    return out

# Translated titles and descriptions run longer than the English ones; keep them inside what Google and SEO tools show
# (title 65, description 160 characters). Only the brand suffix or the tail is cut; no wording changes (31 Dec 2026).
def fit_title(t, n=65):
    t = t.strip()
    while len(t) > n and " | " in t: t = t.rsplit(" | ", 1)[0].strip()
    return t
def fit_desc(t, n=160):
    t = t.strip()
    if len(t) <= n: return t
    return t[:n - 1].rsplit(" ", 1)[0].rstrip(",;:-") + "…"
def lpath(lang, p): return f"/{lang}" + ("" if p == "/" else p)

def switcher(cur, p, avail):
    items = []
    for lg, label in [("en", "English")] + list(LANGS.items()):
        href = p if lg == "en" else (lpath(lg, p) if lg in avail else lpath(lg, "/") if "/" in DONE.get(lg, set()) else None)
        if not href: continue
        a = f'<a href="{href}" hreflang="{lg}"' + (' aria-current="true"' if lg == cur else "") + f'>{label}</a>'
        items.append(a)
    return '<div class="langsw" aria-label="Language">' + "".join(items) + "</div>"

# Sugarcane: the Gujarati version lives on ganna.in (our Gujarati sugarcane site), so gujaratbio.com and ganna.in do not
# compete. hreflang gu points there and the /gu/ copy here carries a canonical to it (27 Dec 2026).
SC_GANNA = {"/crops/sugarcane": "https://ganna.in/", "/products/immunity-sugarcane-special": "https://ganna.in/products/immunity-sugarcane-special/",
            "/crop-problems/sugarcane-poor-germination": "https://ganna.in/blog/sugarcane-germination-gap/"}
def alt_url(lg, p): return SC_GANNA[p] if lg == "gu" and p in SC_GANNA else f"{SITE}{lpath(lg, p)}"
def alt_links(p, avail):
    s = f'<link rel="alternate" hreflang="en-IN" href="{SITE}{p}"><link rel="alternate" hreflang="x-default" href="{SITE}{p}">'
    for lg in avail: s += f'<link rel="alternate" hreflang="{LOCALE[lg]}" href="{alt_url(lg, p)}">'
    return s

def put_switcher(s, html):
    strip = s.select_one("div.strip div.wrap")
    el = BeautifulSoup(html, "lxml").div
    if strip and strip.find("span"): strip.find("span").replace_with(el)
    else: (s.find("header") or s.body).insert(0, el)

def ld_tr(o, d):
    if isinstance(o, dict): return {k: (ld_tr(v, d) if k not in ("@context", "@type", "@id", "url", "item", "mainEntityOfPage", "image", "logo", "sameAs") else v) for k, v in o.items()}
    if isinstance(o, list): return [ld_tr(x, d) for x in o]
    if isinstance(o, str):
        t = tr_text(d, o); return t if t is not None else o
    return o

# Optional blocks (data-xl, from content_calc.py): kept on a language page only when every line in them is translated,
# so new English sections never take a translated page offline. Their FAQ entries leave the JSON-LD with them.
try:
    sys.path.insert(0, ROOT); from content_calc import XLQ
except Exception: XLQ = set()
def prune(s, d):
    for blk in s.select("[data-xl]"):
        if missing(blk, d): blk.decompose()
    for sc in s.find_all("script", type="application/ld+json"):
        try: o = json.loads(sc.string)
        except Exception: continue
        if not isinstance(o, dict): continue
        if o.get("@type") == "FAQPage" and XLQ:
            me = [q for q in o.get("mainEntity", []) if q.get("name") not in XLQ or tr_text(d, q["name"]) is not None]
            if len(me) != len(o.get("mainEntity", [])): o["mainEntity"] = me; sc.string = json.dumps(o, ensure_ascii=False)
        if o.get("@type") == "WebApplication" and str(o.get("url", "")).endswith("#calculator") and not s.select_one(".calc"): sc.decompose()
    return s

# Language-only blocks (data-only="hi"): kept on that language's page only, removed from English and the others (28 Dec 2026).
def only(s, lg):
    for blk in s.select("[data-only]"):
        if blk.get("data-only") != lg: blk.decompose()
    return s

PAGES = json.load(open(os.path.join(ROOT, "i18n", "pages.json")))
DICT = {lg: load(lg) for lg in LANGS}
DONE = {lg: set() for lg in LANGS}
REPORT = {}
for lg in LANGS:
    for p in PAGES:
        s = prune(only(BeautifulSoup(open(page_file(p), encoding="utf-8").read(), "lxml"), lg), DICT[lg])
        m = missing(s, DICT[lg])
        if m:
            REPORT.setdefault(lg, {})[p] = len(m)
            if os.environ.get("I18N_DEBUG"): print("MISSING", lg, p, json.dumps(m, ensure_ascii=False) if os.environ.get("I18N_ALL") else m[:4])
        else: DONE[lg].add(p)

for lg in LANGS:
    d = DICT[lg]
    for p in sorted(DONE[lg]):
        s = prune(only(BeautifulSoup(open(page_file(p), encoding="utf-8").read(), "lxml"), lg), d)
        for u in units(s):
            h = inner(u)
            if h in d:
                u.clear(); u.append(BeautifulSoup(d[h], "lxml").body or "")
                if u.body: u.body.unwrap()
        for sv in s.find_all("svg"):          # buttons with an icon: translate the text next to the icon
            par = sv.parent
            for t in list(par.children):
                if isinstance(t, str) and t.strip() and t.strip() in d:
                    t.replace_with(t.replace(t.strip(), d[t.strip()]))
        for el in s.find_all(["img"]):
            if el.get("alt"): el["alt"] = tr_text(d, el["alt"]) or el["alt"]
        for el in s.find_all(attrs={"aria-label": True}):
            el["aria-label"] = tr_text(d, el["aria-label"]) or el["aria-label"]
        if s.title: s.title.string = fit_title(tr_text(d, s.title.get_text()) or s.title.get_text())
        for m in s.find_all("meta"):
            if m.get("name") == "description" or m.get("property") in ("og:title", "og:description"):
                m["content"] = tr_text(d, m["content"]) or m["content"]
                m["content"] = fit_title(m["content"]) if m.get("property") == "og:title" else fit_desc(m["content"])
            if m.get("property") == "og:url": m["content"] = SITE + lpath(lg, p)
        for c in s.find_all("link", rel="canonical"): c["href"] = alt_url(lg, p)
        for sc in s.find_all("script", type="application/ld+json"):
            try: sc.string = json.dumps(ld_tr(json.loads(sc.string), d), ensure_ascii=False).replace('"inLanguage": "en-IN"', f'"inLanguage": "{LOCALE[lg]}"')
            except Exception: pass
        # internal links to pages that exist in this language
        for a in s.find_all("a", href=True):
            hr = a["href"]
            if hr.startswith("/") and not hr.startswith("/assets") and not hr.startswith(f"/{lg}/"):
                base, frag = (hr.split("#", 1) + [""])[:2]
                base = base.rstrip("/") or "/"
                if base in DONE[lg]: a["href"] = lpath(lg, base) + (f"#{frag}" if frag else "")
        s.html["lang"] = lg
        avail = [x for x in LANGS if p in DONE[x]]
        s.head.append(BeautifulSoup(alt_links(p, avail), "lxml").head)
        if s.head.head: s.head.head.unwrap()
        put_switcher(s, switcher(lg, p, avail))
        out = os.path.join(ROOT, lg, p.strip("/"), "index.html") if p != "/" else os.path.join(ROOT, lg, "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(str(s))

# English pages: add hreflang and the switcher where a translation exists
for p in PAGES:
    avail = [x for x in LANGS if p in DONE[x]]
    f = page_file(p); s = BeautifulSoup(open(f, encoding="utf-8").read(), "lxml")
    if s.select("[data-only]"):
        only(s, "en")
        if not avail: open(f, "w", encoding="utf-8").write(str(s))
    if not avail: continue
    s.head.append(BeautifulSoup(alt_links(p, avail), "lxml").head)
    if s.head.head: s.head.head.unwrap()
    put_switcher(s, switcher("en", p, avail))
    open(f, "w", encoding="utf-8").write(str(s))

# sitemap
sm_f = os.path.join(ROOT, "sitemap.xml")
if os.path.exists(sm_f) and any(DONE.values()):
    sm = open(sm_f, encoding="utf-8").read()
    _lm = dict(re.findall(r"<loc>" + re.escape(SITE) + r"([^<]*)</loc><lastmod>([^<]+)</lastmod>", sm))  # translated page = its English page's last change
    add = "".join(f'<url><loc>{SITE}{lpath(lg, p)}</loc>' + (f'<lastmod>{_lm[p or "/"]}</lastmod>' if _lm.get(p or "/") else "") + '<priority>0.6</priority></url>\n' for lg in LANGS for p in sorted(DONE[lg]) if alt_url(lg, p).startswith(SITE))
    sm = sm.replace("</urlset>", add + "</urlset>")
    open(sm_f, "w", encoding="utf-8").write(sm)
print("languages:", {lg: len(DONE[lg]) for lg in LANGS}, "incomplete:", {lg: len(v) for lg, v in REPORT.items()})
