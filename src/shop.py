"""Shop (Ritual Care) and the Sauna Club page.

Products, prices and descriptions are copied from the current Squarespace shop.
Checkout is not live yet: each product has an empty `pay` field for a Stripe or
MobilePay payment link. Paste the link there and rebuild to turn on "Buy now".
"""
from lib import *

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


def members():
    body = hero("The Sauna Addict Club",
                "Curated guides, new sauna experiences, member events and stories from the world of Nordic wellness, straight to your inbox.",
                "community", "Group enjoying a saunagus together in Copenhagen", [("Join the club", "#join")], kicker="The Club", short=True)
    body += f'''<section class="band pad" id="join"><div class="wrap split"><div><h2>Join the ritual</h2>
<p class="lead">Receive curated guides, exclusive experiences, product recommendations and stories from the world of Nordic wellness.{todo("Maria: hvilke medlemsfordele gælder nu?")}</p>
<form class="news" action="https://formsubmit.co/{EMAIL}" method="POST" data-validate data-msg="Please add your name and a valid email address." novalidate>
<input type="hidden" name="_subject" value="New Sauna Club sign-up"><input type="hidden" name="_next" value="{SITE}/thank-you"><input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="email" name="email" placeholder="Your email" aria-label="Email" required><button class="btn hot" type="submit">Join</button>
<span class="formmsg" role="status" style="flex-basis:100%;font-size:14px;color:var(--soft)">We respect your privacy. Unsubscribe any time.</span></form></div>
<figure><img src="{img("floating")}" alt="Guests jumping into the sea from a floating sauna" loading="lazy"></figure></div></section>'''
    return page("/members", "The Sauna Addict Club | Nordic Sauna Community in Copenhagen",
                "Join the Sauna Addict Club for curated sauna guides, new experiences, member events and Nordic wellness inspiration from Copenhagen.",
                body, overlay=True, og_image="community")


PAGES = [shop, members] + [(lambda p=p: product(p)) for p in PRODUCTS]
