"""Build the whole site: python3 src/build.py

Writes every page as HTML in the repo root, plus sitemap.xml, robots.txt and _redirects.
Set SHOW_TODO=0 to hide the yellow "missing text" markers before go-live.
"""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import ROOT, SITE, write
import pages, journal, shop

# Old Squarespace URLs that move. Everything else keeps its URL.
REDIRECTS = [
    ("/home", "/"),
    ("/new-page", "/"),
    ("/ultimate-sauna-destinations", "/best-sauna-destinations-copenhagen"),
    ("/saunagus-sauna-rituals-copenhagen", "/saunagus-copenhagen"),
    ("/cookie-policy", "/privacy-policy"),
    ("/terms-membership-policy", "/members"),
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
]

NOINDEX = {"/thank-you", "/404"}


def main():
    written = []
    for mod in (pages, journal, shop):
        for fn in mod.PAGES:
            html = fn()
            # page() puts the canonical path in <link rel=canonical>; read it back for the sitemap
            canon = html.split('<link rel="canonical" href="')[1].split('"')[0]
            path = canon.replace(SITE, "") or "/"
            written.append((path, write(path, html)))
    today = datetime.date.today().isoformat()
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n" for p, _ in written if p not in NOINDEX)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(ROOT, "_redirects"), "w") as f:
        f.write("# Cloudflare Pages redirects (301) from old Squarespace URLs\n")
        f.write("".join(f"{a} {b} 301\n" for a, b in REDIRECTS))
    print(f"Built {len(written)} pages, sitemap with {urls.count('<url>')} URLs, {len(REDIRECTS)} redirects.")


if __name__ == "__main__":
    main()
