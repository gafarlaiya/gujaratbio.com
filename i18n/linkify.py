# Internal links from the first plain-text mention of a topic to its own page (Ahrefs "Internal link opportunities", 31 Dec 2026).
# Runs after the translated pages are written, so it never changes a translation unit. Only adds <a> tags; text stays the same.
import os, re, glob
from bs4 import BeautifulSoup, NavigableString
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DV = "\u0900-\u097F"
def hw(w): return re.compile(rf"(?<![{DV}]){w}(?![{DV}])")
MN, MO = hw("मैंगनीज़?"), hw("मोलिब्डेनम")
SEB, FASAL, LAV = hw("सेब"), hw("फ़सल"), hw("लवणीय")
CHEM, CITRUS = re.compile(r"\bchemical farming\b", re.I), re.compile(r"\bcitrus dieback\b", re.I)
# Humic acid cluster (2 Jan 2027, owner's yes): every page that talks about humic acid links its first plain mention to the main guide.
GV = "\u0A80-\u0AFF"
HUMIC_EN, HUMIC_HI, HUMIC_GU = re.compile(r"\bhumic (?:acids?|substances)\b", re.I), hw("ह्यूमिक (?:एसिड|पदार्थ)"), re.compile(rf"(?<![{GV}])હ્યુમિક (?:એસિડ|પદાર્થ)")
HUMIC_SKIP = {"/guides/humic-acid"}
# Immunity Humic Acid product page (2 Jan 2027): the brand name links to its own product page before the humic acid rule runs.
IHA_EN, IHA_HI, IHA_GU = re.compile(r"\bImmunity Humic Acid\b"), hw("इम्युनिटी ह्यूमिक एसिड"), re.compile(rf"(?<![{GV}])ઇમ્યુનિટી હ્યુમિક એસિડ(?![{GV}])")
APPLE_SRC = {"/crop-problems/apple-root-rot", "/products/immunity-apple-special", "/gu/crop-problems/apple-root-rot", "/gu/products/immunity-apple-special"}
CHEM_SRC = {"/articles/the-failings-of-organic-policy-a-closer-look-at", "/articles/organic-inputs-vs-chemicals-insights-from-5-years-of", "/guides/natural-farming"}
def rules(p):
    r = []
    if p.startswith("/hi/"): r += [(MN, "/hi/micronutrients/manganese"), (MO, "/hi/micronutrients/molybdenum")]
    if p == "/hi/guides/soil-health-card-how-to-read": r.append((LAV, "/hi/guides/saline-soil-white-crust-salt-affected"))
    if p in APPLE_SRC: r.append((SEB, "/hi/crops/apple"))
    if p == "/articles/soil-detox-slow-poison-hindi": r.append((FASAL, "/hi/crops"))
    if p in CHEM_SRC: r.append((CHEM, "/articles/the-cost-of-yield-how-chemical-farming-is-bankrupting"))
    if p == "/guides": r.append((CITRUS, "/crop-problems/citrus-dieback"))
    base = re.sub(r"^/(hi|gu)(?=/|$)", "", p) or "/"
    if base != "/products/immunity-humic-acid":
        if p.startswith("/hi/"): r.append((IHA_HI, "/hi/products/immunity-humic-acid"))
        elif p.startswith("/gu/"): r.append((IHA_GU, "/gu/products/immunity-humic-acid"))
        elif p not in ("/hi", "/gu"): r.append((IHA_EN, "/products/immunity-humic-acid"))
    if base not in HUMIC_SKIP:
        if p.startswith("/hi/"): r.append((HUMIC_HI, "/hi/guides/humic-acid"))
        elif p.startswith("/gu/"): r.append((HUMIC_GU, "/gu/guides/humic-acid"))
        elif p not in ("/hi", "/gu"): r.append((HUMIC_EN, "/guides/humic-acid"))
    return r
SKIP = {"a", "h1", "h2", "h3", "h4", "h5", "h6", "script", "style", "button", "label", "title", "option", "summary", "nav", "svg"}
def ok(node):
    for a in node.parents:
        if a.name in SKIP: return False
        if a.name == "main": return True
        if "byline" in (a.get("class") or []) or "crumbs" in (a.get("class") or []): return False
    return False
def link_page(p, f):
    rs = rules(p)
    if not rs: return 0
    s = BeautifulSoup(open(f, encoding="utf-8").read(), "lxml")
    main = s.find("main")
    if not main: return 0
    n = 0
    for rx, tgt in rs:
        if p.rstrip("/") == tgt or main.find("a", href=re.compile("^" + re.escape(tgt) + r"(#|$)")): continue
        for t in main.find_all(string=rx):
            if not isinstance(t, NavigableString) or not ok(t): continue
            m = rx.search(t)
            a = s.new_tag("a", href=tgt); a.string = m.group(0)
            t.replace_with(NavigableString(t[:m.start()]), a, NavigableString(t[m.end():]))
            n += 1; break
    if n: open(f, "w", encoding="utf-8").write(str(s))
    return n
def run():
    tot, pages = 0, 0
    for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True):
        rel = os.path.relpath(os.path.dirname(f), ROOT)
        if rel.split(os.sep)[0] in ("assets", "node_modules", ".git", "seo-system"): continue
        p = "/" if rel == "." else "/" + rel.replace(os.sep, "/")
        k = link_page(p, f)
        if k: tot += k; pages += 1
    print("internal links added:", tot, "on", pages, "pages")
run()
