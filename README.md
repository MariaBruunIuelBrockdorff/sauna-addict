# Sauna Addict

Kode til den nye saunaaddict.com (statisk side, hostes gratis på Cloudflare Pages).

- Byg alle sider: `python3 src/build.py` (skriver HTML i roden + sitemap.xml, robots.txt, _redirects)
- Indhold: `src/pages.py` (hovedsider), `src/journal.py` (artikler), `src/shop.py` (shop og Sauna Club)
- Design: `assets/site.css`
- Billeder: hentes fra den nuværende Squarespace-side, indtil de ligger i `assets/img/<navn>.jpg`
- Shop: indsæt et Stripe/MobilePay-betalingslink i `pay` for et produkt i `src/shop.py` og byg igen
- Formularer sendes via FormSubmit til info@saunaaddict.com (første indsendelse skal bekræftes via mail)
- Før go-live: byg med `SHOW_TODO=0 python3 src/build.py` for at skjule de gule pladsholdere
- Audit af den gamle side: `docs/audit-2026-12.md`

Cloudflare Pages: production branch `main`, ingen build command, output directory `/`.
Ingen kundedata, adgangskoder eller API-nøgler må lægges i dette repository.
