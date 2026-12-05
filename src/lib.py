"""Template helpers for the Sauna Addict static site.

Every page is plain HTML written to the repo root (e.g. corporate-sauna-copenhagen.html),
so Cloudflare Pages serves it at /corporate-sauna-copenhagen with no build step.
"""
import html, json, os

SITE = "https://saunaaddict.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN = "https://images.squarespace-cdn.com/content/v1/68fe5d0f1f44913a61236fa5/"
EMAIL = "info@saunaaddict.com"
PHONE = "+45 40 82 82 60"
PHONE_TEL = "+4540828260"
# Yellow "missing text" markers: SHOW_TODO=1 python3 src/build.py to see what is still missing.
SHOW_TODO = os.environ.get("SHOW_TODO", "0") == "1"

# Images reused from the current Squarespace site. key -> path on the Squarespace CDN.
# scripts/fetch-images downloads them to assets/img/<key>.jpg; until then the CDN is used.
IMAGES = {
    "hero-swim": "bd549cb4-b1fd-453c-bbcf-a763e29b9162/IMG_3527.jpg",
    "ladder": "ebb6a171-252e-430d-8f54-6ff58e583ed0/IMG_3529.jpg",
    "dock-sunset": "d3159039-149e-4dbc-b418-9ece467ad5c1/IMG_3526.jpg",
    "corporate-sauna": "ba1a83d4-1bd4-4b57-9d68-e3144f24a4b9/firmaaftaler+med+saunagus",
    "corporate-cph": "b9785d5f-e1c3-4935-974e-025bbec611ec/saunagus+k%C3%B8benhavn+for+virksomheder",
    "sea-dip": "8c013e15-38e0-4c20-9f03-f866dcfa8c27/havdyp-saunagus-koebenhavn.jpg",
    "sea-dip-2": "0290710e-cacd-421a-9239-e4ae3f14730a/hav+dyp+saunagus+k%C3%B8benhavn",
    "private-saunagus": "ea7a2cfb-c4bd-4fb3-a9d2-ab5c54a8517c/privat+saunagus+i+k%C3%B8benhavn",
    "teambuilding": "e89975d7-4be1-4330-b7a0-ddf049c9eed4/Teambuilding",
    "teambuilding-2": "fbe4c0e8-f9ad-4c61-87a8-8106289de6a7/Teambuilding+sauna",
    "wellbeing": "66f781af-d405-4431-b628-f7c7189c5b4e/medarbejdertrivsel+wellness+afstress",
    "wellbeing-2": "22a2a78b-98b1-4a6a-accd-c9f008344866/medarbejdertrivsel+afstress+wellness",
    "executive": "fa5a56b7-fcb0-4a66-af36-1a1bbcb770c4/medarbejdertrivsel",
    "executive-2": "2891b034-7430-48ad-9823-a7b5903e1d86/Sauna+wellness",
    "mirror": "6fb7cea4-f233-48f0-a769-986667bbf7f3/How+Sauna+Supports+Mental+Wellbeing+at+Work",
    "community": "ee7f35fe-a024-4ff4-8795-0c63959758a0/saunagus+i+k%C3%B8benhavn+for+private+og+virksomheder+book",
    "techno-gus": "608580b9-1771-48d9-a846-f73fd7c1de49/Techno+inspired+saunagus+session+in+Copenhagen",
    "heat-red": "f44107e3-d560-492c-b9c2-ca39593fc349/heat_003930.jpg",
    "heat-party": "e8007f23-7263-4aa5-ae3a-abd7413fab01/heat_003992.jpg",
    "floating": "1773372f-c957-4764-982c-cb384e92da88/Floating+sauna",
    "waterfront": "71ffed2a-d91d-45cf-a225-0cc887e2f6e2/nordic-waterfront-sauna-culture-copenhagen.jpg",
    "cold-plunge": "c0a81701-1a06-4757-a2ad-3c178722cabc/cold-plunge-copenhagen-sauna.jpg",
    "bathing": "b305176a-835c-48d7-8246-ebd7101a4f0a/nordic-bathing-traditions-copenhagen.jpg",
    "nordic-wellness": "eedccc77-c5dd-4340-ba0c-b27b2d8f5a6d/nordisk-wellness-sauna-recovery-koebenhavn.jpg",
    "social-sauna": "6b622fd6-e248-4807-b7d3-f00bd52995de/social-sauna-papiroeen-copenhagen-saunagus.jpg",
    "scandic": "c0ec7512-18e7-4a22-a842-eef787c4b555/scandic-strandpark-sauna-spa-copenhagen.jpg",
    "water-house": "bd7c43dd-1532-42e7-bddc-f7123d889a88/the-water-house-paper-island-copenhagen-sauna.jpg",
    "sauna-room": "a3633dd4-e6b0-434b-90e4-f5060fdf026c/unsplash-image-cwSKJGlHGJI.jpg",
    "sauna-sea-view": "24ba3a15-3125-4d23-8f30-98174028c8f6/Screenshot+2026-05-27+at+11.11.15.png",
    "steam-house": "6319ed48-741e-4b1e-ae78-bf4ecb4dcab3/Screenshot+2026-05-27+at+13.14.30.png",
    # shop
    "p-body-wash": "6162434c-e29c-4064-a5ab-9ed086b101a9/ChatGPT+Image+29.+jun.+2026%2C+11.45.19.png",
    "p-face-mask": "52b30bf5-9c54-4d5c-bd19-ae466ca8618f/ChatGPT+Image+29.+jun.+2026%2C+11.40.28.png",
    "p-shampoo": "6fcfd4b0-b501-40d9-a882-450d755131e8/ChatGPT+Image+29.+jun.+2026%2C+11.19.48.png",
    "p-hair-mask": "89ca3c1c-d548-49e4-a019-23fe561be246/ChatGPT+Image+29.+jun.+2026%2C+11.21.39.png",
    "p-whisk-lavender": "15183ca5-c39a-44b1-833b-7f21766a617f/Ska%CC%88rmavbild+2026-06-18+kl.+12.57.47.png",
    "p-whisk-eucalyptus": "7b4dcab2-3844-4d49-99ac-21652a89d58f/Ska%CC%88rmavbild+2026-06-18+kl.+12.57.55.png",
    "p-whisk-mixed": "14b266a7-b46c-41f2-8128-6b180af268ab/Ska%CC%88rmavbild+2026-06-18+kl.+12.33.42.png",
    "p-face-oil": "e95c2ed6-171d-4994-8810-6b6f281d9371/FACEOIL-CBD-GEBOCARE.webp",
    "p-salve": "3741cead-76f8-46a6-9830-48bb05bd0b09/salve+.webp",
}

e = html.escape


def img(key, w=1500):
    """URL for an image: the local copy if downloaded, else the Squarespace CDN."""
    for ext in ("jpg", "webp", "png"):
        if os.path.exists(os.path.join(ROOT, "assets", "img", f"{key}.{ext}")):
            return f"/assets/img/{key}.{ext}"
    return f"{CDN}{IMAGES[key]}?format={w}w"


def todo(text):
    return f' <span class="todo">{e(text)}</span>' if SHOW_TODO else ""


NAV = [
    ("/corporate-sauna-copenhagen", "Corporate Wellness"),
    ("/saunagus-copenhagen", "Private Sauna Experiences"),
    ("/brand-activations", "Brand Activations"),
    ("/sauna-events-copenhagen", "Events"),
    ("/hospitality-partnerships", "Hospitality Partnerships"),
    ("/shop", "Shop"),
    ("/about-us", "About"),
]


def header(path, overlay):
    links = "".join(
        f'<a href="{h}"{" aria-current=page" if h == path else ""}>{e(t)}</a>' for h, t in NAV
    )
    cls = "top pad" + ("" if overlay else " solid")
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="{cls}">
  <div class="wrap">
    <a class="logo" href="/">Sauna Addict</a>
    <nav class="nav" id="nav" aria-label="Main">{links}<a class="cta" href="/contact">Contact &amp; Booking</a></nav>
    <button class="menu" id="menuBtn" aria-expanded="false" aria-controls="nav">Menu</button>
  </div>
</header>'''


FOOTER = f'''<footer class="band pad">
  <div class="wrap">
    <div><a class="logo" href="/">Sauna Addict</a><p style="margin-top:12px">Bringing people together through heat. Curated sauna rituals, corporate wellness experiences and brand activations in Copenhagen.</p></div>
    <div><b>Experiences</b><a href="/corporate-sauna-copenhagen">Corporate wellness</a><a href="/team-building-sauna-copenhagen">Team building</a><a href="/executive-wellness-copenhagen">Executive wellness</a><a href="/saunagus-copenhagen">Private saunagus</a><a href="/brand-activations">Brand activations</a><a href="/sauna-events-copenhagen">Events</a></div>
    <div><b>Sauna Addict</b><a href="/about-us">About</a><a href="/hospitality-partnerships">Hospitality partnerships</a><a href="/sauna-guide">Sauna guide</a><a href="/shop">Shop</a><a href="/best-saunas-scandinavia">Nordic sauna guide</a></div>
    <div><b>Contact</b><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{PHONE_TEL}">{PHONE}</a><a href="https://www.instagram.com/sauna.addict/">Instagram</a><a href="https://www.youtube.com/@Certifiedsaunaaddict">YouTube</a><a href="https://dk.pinterest.com/infosaunaaddict/">Pinterest</a></div>
    <div class="legal"><span>© Sauna Addict, Copenhagen</span><a href="/privacy-policy">Privacy &amp; cookies</a><a href="/contact">Contact &amp; booking</a></div>
  </div>
</footer>'''

SCRIPT = '''<script>
{const b=document.getElementById('menuBtn'),n=document.getElementById('nav');
b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}});
document.querySelectorAll('form[data-validate]').forEach(f=>f.addEventListener('submit',ev=>{const m=f.querySelector('[name=email]'),nm=f.querySelector('[name=name]'),s=f.querySelector('.formmsg');
if((nm&&!nm.value.trim())||(m&&!/^\\S+@\\S+\\.\\S+$/.test(m.value.trim()))){ev.preventDefault();if(s)s.textContent=f.dataset.msg;(nm&&!nm.value.trim()?nm:m).focus()}}));}
</script>'''


def page(path, title, desc, body, overlay=False, schema=None, og_image="hero-swim", noindex=False):
    canonical = SITE + ("/" if path == "/" else path)
    ld = ""
    for s in schema or []:
        ld += f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>\n'
    og = img(og_image)
    og = og if og.startswith("http") else SITE + og
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sauna Addict">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
{ld}</head>
<body>
{header(path, overlay)}
<main id="main">
{body}
</main>
{FOOTER}
{SCRIPT}
</body>
</html>
'''


# ---------- section builders ----------

def hero(title, sub, image, alt, ctas, kicker="", short=False):
    btns = "".join(
        f'<a class="btn {"hot" if i == 0 else "ghost"}" href="{h}">{e(t)}</a>' for i, (t, h) in enumerate(ctas)
    )
    k = f'<div class="kicker">{e(kicker)}</div>' if kicker else ""
    return f'''<section class="hero pad{" short" if short else ""}">
  <img src="{img(image, 2500)}" alt="{e(alt)}" fetchpriority="high">
  <div class="wrap split2">
    <div>{k}<h1>{e(title)}</h1><p>{sub}</p></div>
    <div class="acts">{btns}</div>
  </div>
</section>'''


def pagehead(title, sub, crumbs=None):
    c = ""
    if crumbs:
        c = '<div class="crumbs">' + " / ".join(f'<a href="{h}">{e(t)}</a>' for t, h in crumbs) + "</div>"
    return f'''<section class="pagehead band pad"><div class="wrap">{c}<h1>{e(title)}</h1><p class="lead" style="margin-top:20px;color:#c9d4d2">{sub}</p></div></section>'''


def paras(ps):
    return "".join(p if p.startswith("<") else f"<p>{p}</p>" for p in ps)


def split(h2, ps, image, alt, flip=False, cls="", btn=None, lead=None):
    b = f'<a class="btn hot" href="{btn[1]}" style="margin-top:12px">{e(btn[0])}</a>' if btn else ""
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''<section class="band pad {cls}">
  <div class="wrap split{" flip" if flip else ""}">
    <div><h2>{e(h2)}</h2>{l}{paras(ps)}{b}</div>
    <figure><img src="{img(image)}" alt="{e(alt)}" loading="lazy"></figure>
  </div>
</section>'''


def cards(h2, intro, items, cls="", two=False, anchor=""):
    arts = ""
    for it in items:
        t, txt, link = it[0], it[1], (it[2] if len(it) > 2 else None)
        aid = f' id="{it[3]}"' if len(it) > 3 else ""
        more = f'<a class="more" href="{link[1]}">{e(link[0])} →</a>' if link else ""
        arts += f"<article{aid}><h3>{e(t)}</h3><p>{txt}</p>{more}</article>"
    a = f' id="{anchor}"' if anchor else ""
    return f'''<section class="band pad {cls}"{a}>
  <div class="wrap">
    <div class="head"><h2>{e(h2)}</h2><p>{intro}</p></div>
    <div class="cards{" two" if two else ""}">{arts}</div>
  </div>
</section>'''


def steps(h2, intro, items, cls="warm"):
    s = "".join(f"<div><h3>{e(t)}</h3><p>{x}</p></div>" for t, x in items)
    return f'''<section class="band pad {cls}">
  <div class="wrap">
    <div class="head"><h2>{e(h2)}</h2><p>{intro}</p></div>
    <div class="steps">{s}</div>
  </div>
</section>'''


def includes(h2, lead, items, image, alt, cls="cold", btn=None):
    li = "".join(f"<li><div><b>{e(t)}</b>{x}</div></li>" for t, x in items)
    b = f'<div class="acts"><a class="btn hot" href="{btn[1]}">{e(btn[0])}</a></div>' if btn else ""
    return f'''<section class="band pad {cls}">
  <div class="wrap inc">
    <img src="{img(image)}" alt="{e(alt)}" loading="lazy">
    <div><h2>{e(h2)}</h2><p class="lead" style="margin-top:20px">{lead}</p><ul class="checks">{li}</ul>{b}</div>
  </div>
</section>'''


def grid4(h2, intro, items, cls="warm", anchor=""):
    d = "".join(f"<div><b>{e(t)}</b><span>{x}</span></div>" for t, x in items)
    a = f' id="{anchor}"' if anchor else ""
    return f'''<section class="band pad {cls}"{a}><div class="wrap"><div class="head"><h2>{e(h2)}</h2><p>{intro}</p></div><div class="grid4">{d}</div></div></section>'''


def teasers(h2, intro, items, cls=""):
    t = "".join(
        f'<a href="{h}"><img src="{img(i, 1000)}" alt="" loading="lazy"><b>{e(ti)}</b><span>{e(x)}</span></a>'
        for ti, x, h, i in items
    )
    return f'''<section class="band pad {cls}"><div class="wrap"><div class="head"><h2>{e(h2)}</h2><p>{intro}</p></div><div class="teasers">{t}</div></div></section>'''


TYPES = ["Corporate wellness (recurring sessions)", "Team building", "Corporate recovery day",
         "Leadership & executive session", "Brand activation / PR event / product launch",
         "Group booking or event", "Hospitality partnership", "Private saunagus", "Other"]


WHERE = ["One of your partner saunas in Copenhagen", "Close to our office or address", "Not sure yet, please recommend"]


LEAD = "Tell us how many you are, when you would like a gus and what kind of event it is. You can book a sauna in your own area: we recommend the one that suits you best and come back with a proposal for price, location and facilities."


def enquiry(h2="Get a proposal for your gus", lead=LEAD, preselect=None, anchor="contact"):
    opts = "".join(f'<option{" selected" if t == preselect else ""}>{e(t)}</option>' for t in TYPES)
    return f'''<section class="band pad cold" id="{anchor}">
  <div class="wrap contact">
    <div>
      <h2>{e(h2)}</h2>
      <p class="lead" style="margin-top:20px">{lead}</p>
      <p class="direct"><b>Anywhere in Denmark or the Nordics.</b> Tell us your area, and we recommend the best sauna near you.</p>
      <p class="direct">Free and non-binding. We reply within two working days.</p>
      <p class="direct">Prefer to write or call?<br><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
    </div>
    <form class="enq" action="https://formsubmit.co/{EMAIL}" method="POST" data-validate data-msg="Please add your name and a valid email address." novalidate>
      <input type="hidden" name="_subject" value="New enquiry from saunaaddict.com">
      <input type="hidden" name="_next" value="{SITE}/thank-you">
      <input type="hidden" name="_template" value="table">
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label class="full">Type of event<select name="type">{opts}</select></label>
      <label>Approx. number of people<input name="group_size" inputmode="numeric" placeholder="e.g. 12"></label>
      <label>When would you like your gus?<input name="when" placeholder="e.g. a Friday afternoon in March"></label>
      <label class="full">Area / city<input name="area" placeholder="e.g. Aarhus, North Zealand, Gothenburg"></label>
      <label>Name<input name="name" autocomplete="name" required></label>
      <label>Company<input name="company" autocomplete="organization" placeholder="Optional"></label>
      <label>Email<input name="email" type="email" autocomplete="email" required></label>
      <label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
      <label class="full">Anything else?<textarea name="message" placeholder="Wishes for location, the same gus master every time, budget or anything else"></textarea></label>
      <label class="chk full"><input type="checkbox" name="consent" value="yes" required> I agree that Sauna Addict may use my details to answer this enquiry. See our <a href="/privacy-policy">privacy policy</a>.</label>
      <div class="formfoot"><button class="btn hot" type="submit">Get a proposal</button><span class="formnote formmsg" role="status">Free and non-binding.</span></div>
    </form>
  </div>
</section>'''


CTA_H = "Book a saunagus for your team or event in a unique sauna"
CTA_P = "We book the sauna and the gus master for you. Guided saunagus for companies and private events in unique saunas in Denmark and across the Nordics, or in a sauna near you. Tell us how many you are and when, and we come back with a proposal."


def cta_box():
    return f'<aside class="ctabox"><b>{e(CTA_H)}</b><p>{e(CTA_P)}</p><a class="btn hot" href="/contact#form">Get a proposal</a></aside>'


def cta_band():
    return f'''<section class="band pad cold"><div class="wrap split" style="align-items:center"><div><h2>{e(CTA_H)}</h2><p class="lead">{e(CTA_P)}</p></div><div><a class="btn hot" href="/contact#form">Get a proposal</a> <a class="btn ghost" href="/corporate-sauna-copenhagen">Corporate wellness</a></div></div></section>'''


def guide_strip(cls="warm"):
    return f'''<section class="band pad {cls}"><div class="wrap split" style="align-items:center"><div><h2>We know the best saunas in Denmark and the Nordics</h2><p class="lead">Over the years we have found the most beautiful and unique saunas across the Nordics. That knowledge is what we bring to every booking: we find the right sauna for your group and book it, together with the gus master.</p></div><div><a class="btn hot" href="/contact#form">Get a proposal</a> <a class="btn ghost" href="/best-saunas-scandinavia">See our sauna guide</a></div></div></section>'''


def related(items, h2="Related reading", cls="warm"):
    return teasers(h2, "More from the Sauna Addict journal.", items, cls)


def write(path, content):
    fn = "index.html" if path == "/" else path.strip("/") + ".html"
    full = os.path.join(ROOT, fn)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return fn
