#!/usr/bin/env python3
"""Read-only SEO / AEO / GEO audit for the www.gujaratbio.com static build.

Usage (from the repo root):  python3 seo-system/tools/audit.py
Writes:  seo-system/reports/audit-data.json   (raw per-page facts)
Prints:  a short summary.  SEO_AUDIT.md is written from this data.

Standard library only. Never modifies site files.
"""
import json, os, re, sys
from html.parser import HTMLParser
from collections import defaultdict, Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE = "https://www.gujaratbio.com"
SKIP_DIRS = {".git", "node_modules", "__pycache__", "seo-system", "gemini", "i18n", ".github"}
BIG_IMAGE = 300 * 1024           # bytes
THIN_WORDS = 300
QUESTION_RE = re.compile(r"\?\s*$|^(what|why|how|when|which|who|where|can|does|do|is|are|should|will)\b", re.I)
# Gujarati / Hindi question words (kya, kaise, kyon, kab / shu, kem, kyare, ketlu)
QUESTION_RE_IN = re.compile(r"\?|क्या|कैसे|क्यों|कब|कितना|કેમ|શું|ક્યારે|કેટલું|કઈ|કયો")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None; self._in_title = False
        self.lang = None
        self.metas = {}; self.canonical = []; self.hreflang = {}
        self.h1 = []; self.headings = []  # (tag, text)
        self._hstack = None; self._htext = []
        self.jsonld_raw = []; self._in_ld = False; self._ld = []
        self.links = []; self.imgs = []
        self._skip = 0  # inside script/style/nav/footer/header
        self._skip_tags = []
        self.main_text = []; self._in_main = 0; self.has_main = False
        self.all_text = []
        self.blocks = []  # sequence of ("h2", text) / ("p", text) in reading order
        self._ptext = None; self._pcls = ""; self.answer_box = None

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "html": self.lang = a.get("lang")
        elif tag == "title": self._in_title = True; self.title = ""
        elif tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k: self.metas[k] = a.get("content", "")
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            if rel == "canonical": self.canonical.append(a.get("href", ""))
            if rel == "alternate" and a.get("hreflang"): self.hreflang[a["hreflang"]] = a.get("href", "")
        elif tag == "script":
            if (a.get("type") or "") == "application/ld+json": self._in_ld = True; self._ld = []
            else: self._skip += 1; self._skip_tags.append(tag)
        elif tag in ("style", "noscript", "svg"): self._skip += 1; self._skip_tags.append(tag)
        elif tag == "main": self._in_main += 1; self.has_main = True
        elif tag in ("h1", "h2", "h3"): self._hstack = tag; self._htext = []
        elif tag in ("p", "li"): self._ptext = []; self._pcls = a.get("class") or ""
        elif tag == "a" and a.get("href"): self.links.append(a["href"])
        elif tag == "img": self.imgs.append((a.get("src") or a.get("data-src") or "", a.get("alt")))
        elif tag == "source" and a.get("srcset"): pass

    def handle_endtag(self, tag):
        if tag == "title": self._in_title = False
        elif tag == "script" and self._in_ld:
            self._in_ld = False; self.jsonld_raw.append("".join(self._ld))
        elif self._skip_tags and tag == self._skip_tags[-1]:
            self._skip_tags.pop(); self._skip -= 1
        elif tag == "main": self._in_main -= 1
        elif tag == self._hstack:
            t = re.sub(r"\s+", " ", "".join(self._htext)).strip()
            if tag == "h1": self.h1.append(t)
            self.headings.append((tag, t))
            if self._in_main or not self.has_main: self.blocks.append((tag, t))
            self._hstack = None
        elif tag in ("p", "li") and self._ptext is not None:
            t = re.sub(r"\s+", " ", "".join(self._ptext)).strip()
            if t and (self._in_main or not self.has_main): self.blocks.append(("p", t))
            if t and "answer" in self._pcls.split() and self.answer_box is None and not t.startswith(("See also", "New:")): self.answer_box = t
            self._ptext = None

    def handle_data(self, d):
        if self._in_title: self.title += d
        if self._in_ld: self._ld.append(d); return
        if self._skip: return
        if self._hstack: self._htext.append(d)
        if self._ptext is not None: self._ptext.append(d)
        self.all_text.append(d)
        if self._in_main: self.main_text.append(d)


def url_for(rel):
    rel = rel.replace(os.sep, "/")
    if rel == "index.html": return "/"
    if rel.endswith("/index.html"): return "/" + rel[: -len("/index.html")]
    return "/" + rel[:-5] if rel.endswith(".html") else "/" + rel


def words(text):
    return len(re.findall(r"[\wऀ-ॿ઀-૿]+", text))


def norm_link(href, here):
    href = href.split("#")[0].split("?")[0]
    if not href or href.startswith(("mailto:", "tel:", "javascript:", "data:", "whatsapp:", "sms:")): return None
    if href.startswith(("https://www.gujaratbio.com", "http://www.gujaratbio.com", "https://gujaratbio.com")):
        href = re.sub(r"^https?://(www\.)?gujaratbio\.com", "", href) or "/"
    elif href.startswith(("http://", "https://", "//")): return None
    elif not href.startswith("/"):
        base = here if here.endswith("/") else here.rsplit("/", 1)[0] + "/"
        href = os.path.normpath(base + href).replace(os.sep, "/")
    if href != "/" and href.endswith("/"): href = href[:-1]
    if href.endswith("/index.html"): href = href[: -len("/index.html")] or "/"
    return href


def ld_types(raw_list):
    types, errors = [], []
    for raw in raw_list:
        try: data = json.loads(raw)
        except Exception as e: errors.append(str(e)[:80]); continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, list): stack.extend(x)
            elif isinstance(x, dict):
                t = x.get("@type")
                if t: types.extend(t if isinstance(t, list) else [t])
                stack.extend(v for v in x.values() if isinstance(v, (dict, list)))
    return types, errors, raw_list


def main():
    pages = {}
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in fns:
            if not fn.endswith(".html"): continue
            rel = os.path.relpath(os.path.join(dp, fn), ROOT)
            if rel.startswith("assets"): continue
            with open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace") as f: html = f.read()
            p = Page(); p.feed(html)
            url = url_for(rel)
            types, ld_err, ld_raw = ld_types(p.jsonld_raw)
            text_main = " ".join(p.main_text) if p.has_main else " ".join(p.all_text)
            flat = re.sub(r"\s+", " ", " ".join(p.all_text))
            # AEO: question-style H2 followed by a 40-60 word paragraph (first paragraph after it)
            aeo_hits = 0; q_h2 = 0
            for i, (tag, t) in enumerate(p.blocks):
                if tag == "h2" and (QUESTION_RE.search(t) or QUESTION_RE_IN.search(t)):
                    q_h2 += 1
                    nxt = next((b for b in p.blocks[i + 1:] if b[0] == "p"), None)
                    if nxt and 40 <= words(nxt[1]) <= 60: aeo_hits += 1
            # Lead answer box: first paragraph of main 40-60 words
            first_p = next((b[1] for b in p.blocks if b[0] == "p"), "")
            lang = (p.lang or "").split("-")[0]
            pages[url] = dict(
                file=rel, lang=lang, title=(p.title or "").strip(), desc=p.metas.get("description", "").strip(),
                robots=p.metas.get("robots", ""), h1=p.h1, canonical=p.canonical, hreflang=p.hreflang,
                ld_types=types, ld_errors=ld_err,
                ld_has_date_modified=any('"dateModified"' in r for r in ld_raw),
                ld_has_date_published=any('"datePublished"' in r for r in ld_raw),
                words=words(text_main), has_main=p.has_main,
                links=[l for l in (norm_link(h, url) for h in p.links) if l],
                imgs=p.imgs, q_h2=q_h2, aeo_q_answer=aeo_hits,
                first_p_words=words(first_p), answer_words=words(p.answer_box or ""),
                author_visible=bool(re.search(r"Gafar\s+Laiya", flat)),
                author_ld=any("Gafar Laiya" in r for r in ld_raw),
                updated_visible=bool(re.search(r"(Last updated|Updated|Reviewed)\b|अपडेट|અપડેટ", flat, re.I)),
                phones=sorted(set(re.findall(r"(?:\+?91[\s-]?)?9978[\s-]?79[\s-]?1167|\+?91[\s-]?\d{5}[\s-]?\d{5}|\b[6-9]\d{4}[\s-]?\d{5}\b", flat))),
                emails=sorted(set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", flat))),
                since=sorted(set(re.findall(r"(?:since|established in|founded in|from)\s+(19\d\d|20\d\d)", flat, re.I))),
                price_hits=re.findall(r"(?:₹|Rs\.?|INR)\s?\d[\d,]*", flat)[:5],
                nsop_hits=len(re.findall(r"\bNSOP\b|National Standards? for Organic Production", flat, re.I)),
                yield_pct=re.findall(r"[^.]{0,60}\b\d{1,3}\s?%[^.]{0,40}(?:yield|production|income|more)[^.]{0,20}", flat, re.I)[:3],
                validity=re.findall(r"(?:valid (?:till|until|up ?to)|validity)[^.]{0,40}", flat, re.I)[:3],
                guarantee=re.findall(r"[^.]{0,40}\b(guarantee[ds]?|100% result|assured yield|sure result)[^.]{0,30}", flat, re.I)[:3],
            )

    # ---- site-wide checks
    exists = set(pages)
    inbound = defaultdict(set)
    broken = defaultdict(list)
    asset_exts = (".png", ".jpg", ".jpeg", ".webp", ".svg", ".pdf", ".mp4", ".css", ".js", ".txt", ".xml", ".ico", ".json", ".woff2")
    redirects = {}
    try: redirects = json.load(open(os.path.join(ROOT, "redirects.json")))
    except Exception: pass
    for u, d in pages.items():
        for l in d["links"]:
            if l.lower().endswith(asset_exts):
                if not os.path.exists(os.path.join(ROOT, l.lstrip("/"))): broken[u].append(l)
                continue
            if l in exists:
                if l != u: inbound[l].add(u)
            elif l in redirects:
                broken[u].append(l + "  (redirects -> " + str(redirects[l]) + ")")
            else:
                broken[u].append(l)
    for u, d in pages.items():
        d["inbound"] = len(inbound.get(u, ()))
        d["broken"] = sorted(set(broken.get(u, [])))
        big = []
        for src, alt in d["imgs"]:
            s = src.split("?")[0]
            if s.startswith(SITE): s = s[len(SITE):]
            fp = os.path.join(ROOT, s.lstrip("/")) if s.startswith("/") else None
            if fp and os.path.isfile(fp) and os.path.getsize(fp) > BIG_IMAGE: big.append((s, os.path.getsize(fp) // 1024))
        d["big_imgs"] = big
        d["no_alt"] = [s for s, a in d["imgs"] if a is None]
        d["empty_alt"] = [s for s, a in d["imgs"] if a is not None and not a.strip()]

    titles = Counter(d["title"] for d in pages.values() if d["title"])
    descs = Counter(d["desc"] for d in pages.values() if d["desc"])
    for d in pages.values():
        d["dup_title"] = titles[d["title"]] > 1 if d["title"] else False
        d["dup_desc"] = descs[d["desc"]] > 1 if d["desc"] else False

    # Sitemap coverage
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "sitemap.xml")) else ""
    sm_urls = set(re.sub(r"^https://www\.gujaratbio\.com", "", x) or "/" for x in re.findall(r"<loc>([^<]+)</loc>", sm))
    site = dict(
        n_pages=len(pages),
        files={f: os.path.exists(os.path.join(ROOT, f)) for f in ("sitemap.xml", "robots.txt", "llms.txt", "llms-full.txt")},
        sitemap_urls=len(sm_urls), sitemap_hreflang=sm.count("xhtml:link"), sitemap_lastmod=sm.count("<lastmod>"),
        not_in_sitemap=sorted(u for u, d in pages.items() if u not in sm_urls and "noindex" not in d["robots"] and u != "/404"),
        in_sitemap_missing=sorted(u for u in sm_urls if u not in exists),
    )
    out = os.path.join(ROOT, "seo-system", "reports", "audit-data.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(dict(site=site, pages=pages), open(out, "w"), ensure_ascii=False, indent=1)
    print(f"pages={len(pages)}  written: {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
