# MRP per pack from the owner's price list "GBO PRICE LIST MRP OCT 25 V1.0", which he sent for the product pages on 31 Dec 2026.
# Shown as MRP only; the selling price stays on enquiry. Not used for Immunity Sugarcane Special (owner's 27 Dec prices and
# "250/500 ml price on WhatsApp" stand) or Immunity Granules (owner's 27 Dec prices: MRP Rs 1,240, our price Rs 940, offer Rs 790).
# Biofertilizers other than Mycorrhiza are not on the list, so they stay on enquiry. Do not change without the owner.
def _l4(a, b, c, d): return {"250 mL": a, "500 mL": b, "1 L": c, "5 L": d}
MRP = {
    "immunity-gold": _l4(470, 890, 1680, 7900),
    "immunity-cotton-special": _l4(360, 670, 1240, 5700),
    "immunity-fruit-special": _l4(410, 770, 1440, 6700),
    "immunity-onion-special": _l4(360, 670, 1240, 5700),
    "immunity-vegetable-special": _l4(350, 645, 1190, 5450),
    "immunity-mango-special": {"500 mL": 670, "1 L": 1240, "5 L": 5700},   # the mango page lists 500 ml, 1 L and 5 L packs (list also has 250 ml at Rs 360)
    "immunity-mungfali-special": _l4(350, 645, 1190, 5450),
    "immunity-banana-special": _l4(410, 770, 1440, 6700),
    "immunity-potato-special": _l4(410, 770, 1440, 6700),
    "immunity-cumin-special": _l4(410, 775, 1450, 6750),
    "immunity-citrus-special": _l4(410, 785, 1470, 6850),
    "immunity-tea-special": _l4(410, 785, 1470, 6850),
    "immunity-pomegranate-special": _l4(440, 830, 1560, 7300),
    "immunity-apple-special": _l4(470, 890, 1680, 7900),
    "immunity-chilli-special": _l4(355, 660, 1220, 5600),
    "immunity-coconut-special": _l4(385, 720, 1330, 6150),
    "immunity-eleven": _l4(415, 780, 1470, 6850),
    "immunity-spices-mix": _l4(410, 770, 1440, 6700),
    "immunity-dhanya-special": _l4(350, 645, 1190, 5450),
    "immunity-pulses-special": _l4(350, 645, 1190, 5450),
    "immunity-paddy-special": _l4(350, 645, 1190, 5450),
    "immunity-maize-special": _l4(350, 645, 1190, 5450),
    "immunity-finisher": {"1 L": 1130},
    "immunity-mycorrhiza": {"500 mL": 940},
}
GRANULES_PRICE = "8 kg bag Rs 940, offer Rs 790 while stock lasts (MRP Rs 1,240)"   # owner, 27 Dec 2026 (same words as the /products card)
def mrp_inner(slug):
    m = MRP.get(slug)
    if not m: return ""
    return "<b>MRP:</b> " + " · ".join(f"{pk} Rs {v:,}" for pk, v in m.items())
def price_lines(slug):
    if slug in MRP: return f"<p>{mrp_inner(slug)}</p>"
    if slug == "immunity-granules": return f"<p><b>Our price:</b> {GRANULES_PRICE}</p>"
    return ""
def offers_for(slug, url):
    """Offer markup only for prices shown on the page itself."""
    if slug in MRP:
        return [{"@type": "Offer", "name": pk, "price": str(v), "priceCurrency": "INR", "availability": "https://schema.org/InStock", "url": url, "seller": {"@id": SITE + "/#org"},
                 "priceSpecification": {"@type": "UnitPriceSpecification", "priceType": "https://schema.org/ListPrice", "price": str(v), "priceCurrency": "INR"}} for pk, v in MRP[slug].items()]
    if slug == "immunity-granules":
        return [{"@type": "Offer", "name": "8 kg bag", "price": "940", "priceCurrency": "INR", "availability": "https://schema.org/InStock", "url": url, "seller": {"@id": SITE + "/#org"},
                 "priceSpecification": [{"@type": "UnitPriceSpecification", "price": "940", "priceCurrency": "INR"},
                                        {"@type": "UnitPriceSpecification", "priceType": "https://schema.org/ListPrice", "price": "1240", "priceCurrency": "INR"}]}]
    return []
def mrp_text(slug):
    m = MRP.get(slug)
    return " · ".join(f"{pk} Rs {v:,}" for pk, v in m.items()) if m else ""
