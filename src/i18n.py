"""Danish version of the site.

The English pages are built first. Each Danish page is the English page with every
visible text, alt text and meta text swapped for its Danish translation from
src/da.json, and every internal link pointed at the Danish URL. English keeps the
original Squarespace URLs; Danish lives under /da/ with Danish keyword slugs.
"""
import json, os, re
from bs4 import BeautifulSoup, NavigableString, Comment
from lib import SITE, ROOT

DA_PATHS = {
    "/": "/da",
    "/corporate-sauna-copenhagen": "/da/saunagus-for-virksomheder",
    "/team-building-sauna-copenhagen": "/da/teambuilding-saunagus",
    "/employee-wellbeing": "/da/medarbejdertrivsel",
    "/executive-wellness-copenhagen": "/da/ledelse-og-executive-wellness",
    "/saunagus-copenhagen": "/da/privat-saunagus-koebenhavn",
    "/brand-activations": "/da/brand-activations",
    "/sauna-events-copenhagen": "/da/saunaevents",
    "/hospitality-partnerships": "/da/hospitality-partnerskaber",
    "/about-us": "/da/om-os",
    "/contact": "/da/kontakt",
    "/thank-you": "/da/tak",
    "/privacy-policy": "/da/privatlivspolitik",
    "/best-saunas-scandinavia": "/da/bedste-saunaer-i-norden",
    "/shop": "/da/shop",
    "/sauna-guide": "/da/saunaguide",
    "/most-scenic-saunas-scandinavia": "/da/de-vildeste-saunaer-i-norden",
    "/sauna-culture": "/da/nordisk-saunakultur",
    "/wellness-recovery": "/da/wellness-og-restitution",
    "/worldwide-sauna-culture": "/da/saunakultur-i-hele-verden",
    "/best-sauna-destinations-copenhagen": "/da/bedste-saunaer-i-koebenhavn",
    "/why-copenhagen-became-europes-sauna-capital": "/da/koebenhavn-europas-saunahovedstad",
    "/the-rise-of-nordic-recovery-culture": "/da/nordisk-restitutionskultur",
    "/why-young-people-are-obsessed-with-saunagus": "/da/unge-og-saunagus",
    "/the-hottest-sauna-sessions-in-copenhagen-right-now": "/da/hotteste-saunagus-i-koebenhavn",
}

ATTRS = ("alt", "placeholder", "aria-label", "data-msg")
META = ("description", "og:title", "og:description")
SKIP = ("script", "style")
DA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "da.json")


def da_path(p):
    if p in DA_PATHS:
        return DA_PATHS[p]
    if p.startswith("/shop/p/"):
        return "/da" + p
    return None


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def _texts(soup):
    for node in soup.find_all(string=True):
        if isinstance(node, Comment) or node.parent.name in SKIP:
            continue
        if node.parent.get("class") and "todo" in node.parent.get("class"):
            continue
        if norm(node):
            yield node


def extract(html):
    soup = BeautifulSoup(html, "lxml")
    out = [norm(n) for n in _texts(soup)]
    for a in ATTRS:
        out += [norm(t[a]) for t in soup.find_all(attrs={a: True}) if norm(t[a])]
    for m in soup.find_all("meta"):
        if (m.get("name") in META or m.get("property") in META) and m.get("content"):
            out.append(norm(m["content"]))
    for i in soup.find_all("input", attrs={"name": "_subject"}):
        out.append(norm(i["value"]))
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        _walk(json.loads(s.string), lambda v: out.append(norm(v)) or v)
    return out


def _walk(obj, fn):
    if isinstance(obj, dict):
        return {k: (_walk(v, fn) if k not in ("@context", "@type", "@id", "url", "item", "image", "mainEntityOfPage", "sameAs", "email", "telephone", "priceCurrency", "price", "availability") else v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_walk(v, fn) for v in obj]
    if isinstance(obj, str):
        return fn(obj)
    return obj


def load():
    if os.path.exists(DA_FILE):
        with open(DA_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}


MISSING = set()


def tr(T, s):
    k = norm(s)
    if k in T and T[k]:
        lead = s[: len(s) - len(s.lstrip())]
        trail = s[len(s.rstrip()):]
        return lead + T[k] + trail
    if re.search(r"[A-Za-z]{3}", k):
        MISSING.add(k)
    return s


def _maplink(href):
    if not href or not href.startswith("/") or href.startswith("/assets/"):
        return href
    path, _, frag = href.partition("#")
    d = da_path(path) if path else None
    if path and d is None:
        return href
    return (d or "") + ("#" + frag if frag else "")


def alternates(soup, en, da, lang):
    head = soup.head
    for hl, p in (("en", en), ("da", da), ("x-default", en)):
        if p is None:
            continue
        head.append(soup.new_tag("link", rel="alternate", hreflang=hl, href=SITE + p))
    nav = soup.find("nav", id="nav")
    other = da if lang == "en" else en
    if nav and other:
        a = soup.new_tag("a", href=other, attrs={"class": "langsw", "hreflang": "da" if lang == "en" else "en",
                                                 "lang": "da" if lang == "en" else "en"})
        a.string = "Dansk" if lang == "en" else "English"
        nav.insert(0, a)


def finish_en(html, en):
    soup = BeautifulSoup(html, "lxml")
    alternates(soup, en, da_path(en), "en")
    return "<!doctype html>\n" + str(soup.html)


def to_da(html, en, T):
    da = da_path(en)
    soup = BeautifulSoup(html, "lxml")
    soup.html["lang"] = "da"
    for n in list(_texts(soup)):
        n.replace_with(NavigableString(tr(T, str(n))))
    for a in ATTRS:
        for t in soup.find_all(attrs={a: True}):
            t[a] = tr(T, t[a])
    for m in soup.find_all("meta"):
        if (m.get("name") in META or m.get("property") in META) and m.get("content"):
            m["content"] = tr(T, m["content"])
    for i in soup.find_all("input", attrs={"name": "_subject"}):
        i["value"] = tr(T, i["value"])
    for i in soup.find_all("input", attrs={"name": "_next"}):
        i["value"] = SITE + "/da/tak"
    for t in soup.find_all(href=True):
        if t.name == "a" or (t.name == "link" and t.get("rel") == ["canonical"]):
            if t["href"].startswith(SITE):
                t["href"] = SITE + (_maplink(t["href"][len(SITE):] or "/") or "")
            else:
                t["href"] = _maplink(t["href"])
    for m in soup.find_all("meta", attrs={"property": "og:url"}):
        m["content"] = SITE + da
    loc = soup.new_tag("meta", property="og:locale", content="da_DK")
    soup.head.append(loc)
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        data = _walk(json.loads(s.string), lambda v: tr(T, v))
        txt = json.dumps(data, ensure_ascii=False)
        for k, v in sorted(DA_PATHS.items(), key=lambda kv: -len(kv[0])):
            if k != "/":
                txt = txt.replace(f'"{SITE}{k}"', f'"{SITE}{v}"')
        txt = txt.replace(f'"{SITE}/"', f'"{SITE}/da"').replace(f'{SITE}/shop/p/', f'{SITE}/da/shop/p/')
        s.string = txt
    alternates(soup, en, da, "da")
    return "<!doctype html>\n" + str(soup.html)
