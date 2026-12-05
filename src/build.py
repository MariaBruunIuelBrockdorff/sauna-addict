"""Build the whole site: python3 src/build.py

Writes every page as HTML in the repo root, plus sitemap.xml, robots.txt and _redirects.
Set SHOW_TODO=0 to hide the yellow "missing text" markers before go-live.
"""
import os, sys, datetime, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import ROOT, SITE, write
import pages, journal, shop, i18n

# Old Squarespace URLs that move. Everything else keeps its URL.
REDIRECTS = [
    ("/home", "/"),
    ("/new-page", "/"),
    ("/ultimate-sauna-destinations", "/best-sauna-destinations-copenhagen"),
    ("/saunagus-sauna-rituals-copenhagen", "/saunagus-copenhagen"),
    ("/cookie-policy", "/privacy-policy"),
    ("/terms-membership-policy", "/best-saunas-scandinavia"),
    ("/cart", "/shop"),
    ("/shop/bath-body", "/shop"),
    ("/shop/skincare", "/shop"),
    ("/shop/gift-card", "/shop"),
    ("/shop/p/cbd-serum-20-procent", "/shop"),
    ("/shop/p/shop/p/cbd-ansigtsolie-5-procent", "/shop/p/cbd-ansigtsolie-5-procent"),
    ("/shop/p//shop/p/cbd-ansigtsolie-5-procent", "/shop/p/cbd-ansigtsolie-5-procent"),
    ("/experiences", "/saunagus-copenhagen"),
    ("/corporate", "/corporate-sauna-copenhagen"),
    ("/booking", "/contact"),
    ("/members", "/best-saunas-scandinavia"),
    ("/da/klubben", "/da/bedste-saunaer-i-norden"),
    ("/retreats-events", "/sauna-events-copenhagen"),
    ("/da/retreats-og-firmaevents", "/da/saunaevents"),
]

NOINDEX = {"/thank-you", "/404"}


def main():
    written = []
    T = i18n.load()
    strings = []
    for mod in (pages, journal, shop):
        for fn in mod.PAGES:
            html = fn()
            # page() puts the canonical path in <link rel=canonical>; read it back for the sitemap
            canon = html.split('<link rel="canonical" href="')[1].split('"')[0]
            path = canon.replace(SITE, "") or "/"
            dap = i18n.da_path(path)
            if dap is None:
                write(path, html)
                written.append((path, None))
                continue
            strings += i18n.extract(html)
            write(path, i18n.finish_en(html, path))
            write(dap, i18n.to_da(html, path, T))
            written.append((path, dap))
    if "--strings" in sys.argv:
        seen, uniq = set(), []
        for s in strings:
            if s not in seen:
                seen.add(s); uniq.append(s)
        with open(os.path.join(ROOT, "src", "strings_en.json"), "w", encoding="utf-8") as f:
            json.dump(uniq, f, ensure_ascii=False, indent=0)
        print(len(uniq), "unique strings")
    if i18n.MISSING:
        print(f"WARNING: {len(i18n.MISSING)} strings without Danish translation")
    today = datetime.date.today().isoformat()
    urls = ""
    for p, d in written:
        if p in NOINDEX:
            continue
        alt = ""
        if d:
            alt = f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{p}"/><xhtml:link rel="alternate" hreflang="da" href="{SITE}{d}"/>'
        for u in ([p, d] if d else [p]):
            urls += f"<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod>{alt}</url>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(ROOT, "_redirects"), "w") as f:
        f.write("# Cloudflare Pages redirects (301) from old Squarespace URLs\n")
        f.write("".join(f"{a} {b} 301\n" for a, b in REDIRECTS))
    print(f"Built {len(written)} pages, sitemap with {urls.count('<url>')} URLs, {len(REDIRECTS)} redirects.")


if __name__ == "__main__":
    main()
