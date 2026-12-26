# Topic hubs at /topics/<slug> (Dec 2026). Data in content_topics.py. Exec'd from build.py after the guide pages.
TOPIC_CHIPS = sec('<div class="chips">' + "".join(f'<a href="/topics/{k}">{esc(cap(v["h1"]))}</a>' for k, v in TOPICS.items())
                  + '<a href="/articles/topic/organic">Organic farming</a></div>', "Browse by topic")
for _k, _v in TOPICS.items():
    _p = f"/topics/{_k}"
    start(_p)
    _b = hero(_v["h1"], _v["lead"], [("Knowledge", "/knowledge"), (_v["h1"], None)])
    _b += sec(f'<p class="prose">{esc(_v["intro"])}</p>', _v["intro_h"])
    _b += sec('<div class="grid">' + "".join(card(u, n, d, "Product" if u.startswith("/products/") else "Guide", "See the product" if u.startswith("/products/") else "Read the full guide") for u, n, d in _v["start"]) + "</div>", "Start here", tint=True)
    _b += sec('<ul class="prose">' + "".join(f'<li><a href="{esc(u)}">{esc(n)}</a></li>' for u, n in _v["more"]) + "</ul>", "Also useful")
    _b += TOPIC_CHIPS + enquiry_box(topic=_v["name"])
    _ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": _v["h1"], "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": (u if u.startswith("http") else SITE + u), "name": n} for i, (u, n, d) in enumerate(_v["start"])]}]
    render(_p, _v["title"], _v["desc"], _b, _ld, [("Knowledge", "/knowledge"), (_v["h1"], None)], "0.8")
