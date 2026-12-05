"""Shop (Ritual Care) and the Sauna Club page.

Products, prices and descriptions are copied from the current Squarespace shop.
Checkout is not live yet: each product has an empty `pay` field for a Stripe or
MobilePay payment link. Paste the link there and rebuild to turn on "Buy now".
"""
from lib import *
import json, os

PRODUCTS = [
    dict(slug="leave-on-sauna-face-mask", name="Leave On Sauna Face Mask – Niacinamide & Sea Algae", price="219.00", image="p-face-mask", cat="Skincare",
         desc="A lightweight leave-on face mask designed specifically for sauna sessions. Enriched with 5% niacinamide and mineral-rich sea algae to soothe, hydrate and protect the skin during heat exposure.", pay=""),
    dict(slug="cbd-ansigtsolie-5-procent", name="Face Oil (5% CBD)", price="520.00", image="p-face-oil", cat="Skincare",
         desc="A face oil that forms a protective layer on the skin, nourishing and balancing it. The CBD content protects the skin against external stress and supports a lasting, healthy glow throughout the day.", pay=""),
    dict(slug="sauna-addict-skincare", name="Salve (10% CBD)", price="410.00", image="p-salve", cat="Skincare",
         desc="A multi-purpose salve developed for intensive care and deep hydration, ideal for skin that needs extra attention. The high CBD content soothes and protects while nourishing and restoring the skin's balance.", pay=""),
    dict(slug="nordic-sauna-shampoo", name="Sauna Repairing Shampoo", price="219.00", image="p-shampoo", cat="Bath & body",
         desc="A nourishing shampoo developed for the sauna ritual. Formulated to gently cleanse and restore hair and scalp after exposure to heat, steam and repeated sauna sessions. Rich in moisturising and strengthening ingredients that help maintain balance, softness and shine while supporting a healthy scalp.", pay=""),
    dict(slug="hydrating-sauna-hairmask", name="Nordic Sauna Hair Mask", price="229.00", image="p-hair-mask", cat="Bath & body",
         desc="A deeply nourishing hair mask developed for the sauna ritual. Designed to restore moisture, softness and strength after exposure to heat, steam and frequent sauna sessions. Rich in conditioning ingredients that help repair dry hair, reduce frizz and support a healthy scalp.", pay=""),
    dict(slug="forest-bathing-body-wash", name="Forest Bathing Body Wash", price="219.00", image="p-body-wash", cat="Bath & body",
         desc="", pay=""),
    dict(slug="banya-whisk-lavender", name="Banya Whisk Lavender", price="495.00", image="p-whisk-lavender", cat="Banya whisks",
         desc="Expertly handcrafted and locally produced. Pesticide-free sauna whisks provide aromatherapy in its purest and freshest form. They help improve blood circulation and are simple to use, delivering an authentic and deeply relaxing sauna experience.", pay=""),
    dict(slug="eucalyptus-banya-whisk", name="Eucalyptus Banya Whisk", price="595.00", image="p-whisk-eucalyptus", cat="Banya whisks",
         desc="Expertly handcrafted to the highest standards. Locally produced and pesticide-free, our sauna whisks provide aromatherapy in its purest and freshest form, delivering an authentic and deeply relaxing sauna experience.", pay=""),
    dict(slug="rosemary-banya-whisk", name="Mixed Aromatic Banya Whisk", price="325.00", image="p-whisk-mixed", cat="Banya whisks",
         desc="A handcrafted local bundle of fragrant herbs and foliage inspired by traditional banya rituals. Available during the spring and summer season. Eucalyptus is included in every whisk for its refreshing and invigorating aroma.", pay=""),
]


def price(p):
    return "DKK " + p.replace(".00", "")


def shop():
    items = "".join(
        f'<a href="/shop/p/{p["slug"]}"><img src="{img(p["image"], 750)}" alt="{e(p["name"])}" loading="lazy"><b>{e(p["name"])}</b><span>{price(p["price"])}</span></a>'
        for p in PRODUCTS)
    body = pagehead("Ritual care", "Skincare, banya whisks and recovery essentials for life before, during and after sauna.")
    body += f'<section class="band pad"><div class="wrap"><div class="products">{items}</div><p class="notice" style="margin-top:40px">The online shop opens soon. Until then, write to <a href="mailto:{EMAIL}">{EMAIL}</a> to order.</p></div></section>'
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/shop/p/{p['slug']}"} for i, p in enumerate(PRODUCTS)]}
    return page("/shop", "Sauna Products, Skincare & Banya Whisks | Sauna Addict Shop",
                "Sauna skincare, hair care and handcrafted banya whisks for before, during and after the sauna. Ritual care from Sauna Addict, Copenhagen.",
                body, og_image="p-face-mask", schema=[ld])


def product(p):
    path = f"/shop/p/{p['slug']}"
    if p["pay"]:
        buy = f'<a class="btn hot" href="{e(p["pay"])}">Buy now</a>'
    else:
        buy = f'<a class="btn hot" href="mailto:{EMAIL}?subject={e(p["name"])}">Order by email</a><p class="notice">Online checkout opens soon.</p>'
    desc = f"<p>{e(p['desc'])}</p>" if p["desc"] else todo("Produkttekst mangler")
    body = f'''<section class="band pad"><div class="wrap"><div class="crumbs" style="color:var(--soft)"><a href="/shop">Shop</a> / {e(p["cat"])}</div>
<div class="pdp"><img src="{img(p["image"], 1500)}" alt="{e(p["name"])}"><div><h1 style="font-size:clamp(34px,4vw,52px)">{e(p["name"])}</h1><div class="price">{price(p["price"])}</div>{desc}<div class="acts">{buy}</div></div></div></div></section>'''
    others = [x for x in PRODUCTS if x is not p][:4]
    body += '<section class="band pad warm"><div class="wrap"><h2 style="margin-bottom:32px">More ritual care</h2><div class="products">' + "".join(
        f'<a href="/shop/p/{x["slug"]}"><img src="{img(x["image"], 750)}" alt="{e(x["name"])}" loading="lazy"><b>{e(x["name"])}</b><span>{price(x["price"])}</span></a>' for x in others) + "</div></div></section>"
    im = img(p["image"])
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "description": p["desc"] or p["name"],
          "image": im if im.startswith("http") else SITE + im, "brand": {"@type": "Brand", "name": "Sauna Addict"},
          "offers": {"@type": "Offer", "priceCurrency": "DKK", "price": p["price"], "url": SITE + path,
                     "availability": "https://schema.org/InStock" if p["pay"] else "https://schema.org/PreOrder"}}
    return page(path, f"{p['name']} | Sauna Addict", (p["desc"] or p["name"])[:155], body, og_image=p["image"], schema=[ld])


# Nordic sauna guide (the Sauna Addict Club). Add a spot to SPOTS to grow the guide;
# set "article" to the path of a journal article once Maria has written about the place.
SPOTS = [
    ("Finland", [
        dict(name="Löyly", place="Helsinki", article="",
             text="A sculptural timber sauna on the Hernesaari waterfront, designed by Avanto Architects. Wood-burning and smoke saunas, with the Baltic Sea as your cold plunge."),
        dict(name="Allas Sea Pool", place="Helsinki", article="",
             text="Saunas and outdoor pools floating in the harbour next to Market Square, with a seawater pool for the cold dip and views over the city."),
        dict(name="Kulttuurisauna", place="Helsinki", article="",
             text="A small, quiet public sauna by the sea in Merihaka, created by two architects as a tribute to the Finnish bathing tradition. Soft, wood-fired heat and a calm, almost meditative mood."),
        dict(name="Rajaportti Sauna", place="Tampere", article="",
             text="Finland's oldest public sauna still in use, opened in 1906. A wood-heated neighbourhood sauna that shows how the Finns have bathed for generations."),
    ]),
    ("Sweden", [
        dict(name="Arctic Bath", place="Harads, Swedish Lapland", article="",
             text="A floating spa and hotel on the Lule River, built in a ring of timber around an open cold bath. In winter the river freezes around it."),
        dict(name="Lithium Crystal Sauna", place="Skellefteå, northern Sweden", article="",
             text="A pink, mirror-clad sauna shaped like a lithium crystal by artists Bigert & Bergström, opened in 2026 in a new climate park on former industrial land. Battery-powered, bookable for private groups."),
        dict(name="Solar Egg", place="Kiruna, Swedish Lapland", article="",
             text="A golden, egg-shaped sauna by Bigert & Bergström, made as a symbol of Kiruna's move. Back in Kiruna at Tuollavaara, with a heart-shaped wood stove inside. Bookable as a public sauna."),
        dict(name="Ribersborgs Kallbadhus", place="Malmö", article="",
             text="A historic cold bath house on a pier out in the Øresund, dating from 1898. Wood-fired saunas and a ladder straight into the sea, all year round."),
    ]),
    ("Norway", [
        dict(name="SALT", place="Oslo", article="",
             text="An art and culture venue on the Oslo waterfront, with several saunas, concerts and the fjord right outside."),
        dict(name="Pust", place="Tromsø", article="",
             text="A floating sauna in Tromsø harbour, far north of the Arctic Circle. In winter you can sit in the heat and look for the northern lights."),
    ]),
    ("Iceland", [
        dict(name="Sky Lagoon", place="Kópavogur, near Reykjavík", article="",
             text="A geothermal lagoon with an infinity edge facing the North Atlantic, and a sauna with a large window out to the ocean as part of its bathing ritual."),
        dict(name="Fontana", place="Laugarvatn, Golden Circle", article="",
             text="Steam baths built over natural hot springs by Lake Laugarvatn, so the steam rising from the ground heats the rooms. Warm pools and the lake for a cold swim."),
    ]),
]


SPOT_KEYS = {"Löyly": "loyly", "Allas Sea Pool": "allas", "Kulttuurisauna": "kulttuurisauna", "Rajaportti Sauna": "rajaportti",
             "Arctic Bath": "arcticbath", "Lithium Crystal Sauna": "lithium", "Solar Egg": "solaregg", "Ribersborgs Kallbadhus": "ribersborg",
             "SALT": "salt", "Pust": "pust", "Sky Lagoon": "skylagoon", "Fontana": "fontana"}
with open(os.path.join(ROOT, "src", "photo_credits.json"), encoding="utf-8") as _f:
    CREDITS = json.load(_f)


def members():
    p = "/best-saunas-scandinavia"
    body = hero("The best saunas in Scandinavia",
                "Over the years we have found the most beautiful, wildest and best saunas in the Nordics. Explore our guide, or let us arrange a guided saunagus for your company or private event in a unique sauna in Denmark or the Nordics.",
                "community", "Group enjoying a saunagus together in Copenhagen",
                [("Get a proposal", "/contact#form"), ("Explore the guide", "#guide")], kicker="The Sauna Addict Club", short=True)
    body += '''<section class="band pad"><div class="wrap split"><div><h2>Handpicked by Sauna Addict</h2>
<p class="lead">Sauna is how we travel. On family trips and business travel across the Nordics, we seek out the saunas worth the journey: by the sea, on rivers, in harbours and far north under the northern lights.</p>
<p>Every spot in this guide is chosen for the experience: the setting, the heat, the cold water and the culture around it. We add new places and in-depth articles as we visit them.</p><a class="btn hot" href="/most-scenic-saunas-scandinavia" style="margin-top:12px">Read: the 12 wildest saunas in the Nordics</a></div>
<figure><img src="''' + img("floating") + '''" alt="Guests jumping into the sea from a floating sauna" loading="lazy"></figure></div></section>'''
    sections = ""
    n = 0
    items = []
    for country, spots in SPOTS:
        arts = ""
        for s in spots:
            n += 1
            key = SPOT_KEYS[s["name"]]
            href = s["article"] or f"/most-scenic-saunas-scandinavia#{key}"
            cr = CREDITS.get(key)
            if cr:
                pic = f'<a class="spotimg" href="{href}"><img src="{img("spot-" + key, 960)}" alt="{e(s["name"])}, {e(s["place"])}" loading="lazy"></a><p class="credit">Photo: <a href="{cr["page"]}" rel="nofollow noopener" target="_blank">{e(cr["artist"])}, {e(cr["license"])}</a></p>'
            else:
                pic = f'<a class="spotimg noimg" href="{href}"><span>{e(s["name"])}</span></a>'
            arts += f'<article>{pic}<span class="spotno">{n:02d}</span><h3><a href="{href}">{e(s["name"])}</a></h3><p class="spotplace">{e(s["place"])}</p><p>{e(s["text"])}</p><a class="more" href="{href}">Read more →</a></article>'
            items.append({"@type": "ListItem", "position": n, "item": {"@type": "TouristAttraction", "name": s["name"], "address": s["place"]}})
        sections += f'<div class="spotgroup"><h3 class="country">{e(country)}</h3><div class="cards two spots">{arts}</div></div>'
    body += f'''<section class="band pad warm" id="guide"><div class="wrap"><div class="head"><h2>Our Nordic sauna guide</h2><p>The most beautiful, wildest and best saunas in Finland, Sweden, Norway and Iceland.</p></div>{sections}</div></section>'''
    body += cta_band()
    body += f'''<section class="band pad" id="join"><div class="wrap split"><div><h2>Join the club</h2>
<p class="lead">Get new sauna spots, travel articles and stories from the world of Nordic wellness straight to your inbox.</p>
<form class="news" action="https://formsubmit.co/{EMAIL}" method="POST" data-validate data-msg="Please add your name and a valid email address." novalidate>
<input type="hidden" name="_subject" value="New Sauna Club sign-up"><input type="hidden" name="_next" value="{SITE}/thank-you"><input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="email" name="email" placeholder="Your email" aria-label="Email" required><button class="btn hot" type="submit">Join</button>
<span class="formmsg" role="status" style="flex-basis:100%;font-size:14px;color:var(--soft)">We respect your privacy. Unsubscribe any time.</span></form></div>
<figure><img src="{img("cold-plunge")}" alt="Cold plunge after the sauna" loading="lazy"></figure></div></section>'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "The best saunas in Scandinavia", "itemListElement": items}
    return page(p, "The Best Saunas in Scandinavia & the Nordics | Sauna Addict Guide",
                "Our guide to the most beautiful and wildest saunas in Scandinavia: Finland, Sweden, Norway and Iceland. Handpicked sauna spots by Sauna Addict.",
                body, overlay=True, og_image="floating", schema=[ld])


PAGES = [shop, members] + [(lambda p=p: product(p)) for p in PRODUCTS]
